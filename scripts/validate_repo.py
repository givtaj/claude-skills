#!/usr/bin/env python3
"""Validate the claude-skills repository structure.

Checks the marketplace and plugin manifests, skill frontmatter, golden request
sets, relative Markdown links and anchors, and public-content hygiene.
Standard library only. Exit code 0 means every check passed.

Usage: python3 scripts/validate_repo.py [repo_root]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
EVAL_KINDS = {"direct", "indirect", "incomplete", "follow_up", "boundary", "negative", "edge"}
ACTIVATIONS = {"activate", "do_not_activate", "activate_if_context_supplies_subject"}
MAX_NAME = 64
MAX_DESCRIPTION = 1024
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.M)
FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
PERSONAL_PATH_RE = re.compile(r"(/Users/[A-Za-z0-9._-]+|/home/[A-Za-z0-9._-]+|[A-Z]:\\Users\\)")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ALLOWED_EMAIL_SUFFIXES = ("@users.noreply.github.com", "@example.com", "@example.org")
SECRET_RE = re.compile(
    r"(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"
)
TEXT_SUFFIXES = {".md", ".json", ".py", ".yml", ".yaml", ".txt"}


def slug(heading: str) -> str:
    """GitHub-style anchor for a Markdown heading."""
    text = re.sub(r"[`*_]", "", heading.strip().lower())
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(path: Path) -> set[str]:
    text = FENCE_RE.sub("", path.read_text(encoding="utf-8"))
    return {slug(h) for h in HEADING_RE.findall(text)}


def frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        key, sep, value = line.partition(":")
        if sep:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[key.strip()] = value
    return fields


class Validator:
    def __init__(self, root: Path):
        self.root = root.resolve()
        self.errors: list[str] = []

    def error(self, path: Path | str, message: str) -> None:
        rel = path.relative_to(self.root) if isinstance(path, Path) and path.is_absolute() else path
        self.errors.append(f"{rel}: {message}")

    def load_json(self, path: Path):
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            self.error(path, "missing")
        except json.JSONDecodeError as exc:
            self.error(path, f"invalid JSON: {exc}")
        return None

    def run(self) -> list[str]:
        plugins = self.check_marketplace()
        for name, (directory, version) in plugins.items():
            self.check_plugin(name, directory, version)
        self.check_orphan_plugins(plugins)
        self.check_links()
        self.check_public_content()
        return self.errors

    # Marketplace -------------------------------------------------------
    def check_marketplace(self) -> dict[str, tuple[Path, str | None]]:
        path = self.root / ".claude-plugin" / "marketplace.json"
        data = self.load_json(path)
        found: dict[str, tuple[Path, str | None]] = {}
        if not isinstance(data, dict):
            return found
        for key in ("name", "owner", "plugins"):
            if key not in data:
                self.error(path, f"missing required field '{key}'")
        if isinstance(data.get("name"), str) and not NAME_RE.match(data["name"]):
            self.error(path, f"marketplace name '{data['name']}' is not kebab-case")
        if not isinstance(data.get("owner"), dict) or not data["owner"].get("name"):
            self.error(path, "owner.name is required")
        entries = data.get("plugins")
        if not isinstance(entries, list) or not entries:
            self.error(path, "plugins must be a non-empty list")
            return found
        for index, entry in enumerate(entries):
            where = f"plugins[{index}]"
            if not isinstance(entry, dict):
                self.error(path, f"{where} must be an object")
                continue
            name = entry.get("name")
            if not isinstance(name, str) or not NAME_RE.match(name):
                self.error(path, f"{where} name {name!r} is not kebab-case")
                continue
            if name in found:
                self.error(path, f"duplicate plugin '{name}'")
            source = entry.get("source")
            if not isinstance(source, str) or not source.startswith("./"):
                self.error(path, f"{name}: source must be a relative path starting with './'")
                continue
            directory = (self.root / source).resolve()
            if self.root not in directory.parents or not directory.is_dir():
                self.error(path, f"{name}: source '{source}' is not a directory in the repository")
                continue
            if directory.name != name:
                self.error(path, f"{name}: source folder '{directory.name}' must match the plugin name")
            if not entry.get("description"):
                self.error(path, f"{name}: description is required")
            version = entry.get("version")
            if version is not None and not SEMVER_RE.match(str(version)):
                self.error(path, f"{name}: version '{version}' is not semantic")
            found[name] = (directory, version)
        return found

    def check_orphan_plugins(self, listed: dict[str, tuple[Path, str | None]]) -> None:
        plugins_dir = self.root / "plugins"
        if not plugins_dir.is_dir():
            return
        listed_dirs = {directory for directory, _ in listed.values()}
        for child in sorted(plugins_dir.iterdir()):
            if child.is_dir() and child.resolve() not in listed_dirs:
                self.error(child, "plugin folder is not listed in the marketplace")

    # Plugins -----------------------------------------------------------
    def check_plugin(self, name: str, directory: Path, listed_version: str | None) -> None:
        manifest_path = directory / ".claude-plugin" / "plugin.json"
        manifest = self.load_json(manifest_path)
        if isinstance(manifest, dict):
            if manifest.get("name") != name:
                self.error(manifest_path, f"name {manifest.get('name')!r} must equal marketplace name '{name}'")
            version = manifest.get("version")
            if not isinstance(version, str) or not SEMVER_RE.match(version):
                self.error(manifest_path, f"version {version!r} is not semantic")
            elif listed_version is not None and version != listed_version:
                self.error(manifest_path, f"version {version} differs from marketplace version {listed_version}")
            if not manifest.get("description"):
                self.error(manifest_path, "description is required")
        if not (directory / "README.md").is_file():
            self.error(directory, "plugin README.md is missing")
        skills_dir = directory / "skills"
        skills = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
        if not skills:
            self.error(directory, "plugin has no skills under skills/")
        for skill in skills:
            self.check_skill(skill)
            self.check_evals(directory / "evals" / f"{skill.name}.json", skill.name)
        evals_dir = directory / "evals"
        if evals_dir.is_dir():
            names = {s.name for s in skills}
            for extra in sorted(evals_dir.glob("*.json")):
                if extra.stem not in names:
                    self.error(extra, "evaluation file does not match a packaged skill")

    def check_skill(self, skill: Path) -> None:
        path = skill / "SKILL.md"
        if not path.is_file():
            self.error(skill, "SKILL.md is missing")
            return
        fields = frontmatter(path.read_text(encoding="utf-8"))
        if fields is None:
            self.error(path, "missing YAML frontmatter")
            return
        name = fields.get("name", "")
        if name != skill.name:
            self.error(path, f"frontmatter name {name!r} must equal folder name '{skill.name}'")
        if not NAME_RE.match(name) or len(name) > MAX_NAME:
            self.error(path, f"name {name!r} must be kebab-case and at most {MAX_NAME} characters")
        description = fields.get("description", "")
        if not description:
            self.error(path, "description is required")
        elif len(description) > MAX_DESCRIPTION:
            self.error(path, f"description is {len(description)} characters; limit is {MAX_DESCRIPTION}")

    def check_evals(self, path: Path, skill: str) -> None:
        data = self.load_json(path)
        if not isinstance(data, dict):
            return
        if data.get("skill") != skill:
            self.error(path, f"skill {data.get('skill')!r} must be '{skill}'")
        if data.get("schema_version") != 1:
            self.error(path, "schema_version must be 1")
        cases = data.get("cases")
        if not isinstance(cases, list) or not cases:
            self.error(path, "cases must be a non-empty list")
            return
        seen_ids: set[str] = set()
        kinds: set[str] = set()
        for index, case in enumerate(cases):
            where = f"cases[{index}]"
            if not isinstance(case, dict):
                self.error(path, f"{where} must be an object")
                continue
            case_id = case.get("id")
            if not isinstance(case_id, str) or not case_id:
                self.error(path, f"{where} id is required")
            elif case_id in seen_ids:
                self.error(path, f"duplicate case id '{case_id}'")
            else:
                seen_ids.add(case_id)
            kind = case.get("kind")
            if kind not in EVAL_KINDS:
                self.error(path, f"{where} kind {kind!r} is not one of {sorted(EVAL_KINDS)}")
            else:
                kinds.add(kind)
            if case.get("expected_activation") not in ACTIVATIONS:
                self.error(path, f"{where} expected_activation {case.get('expected_activation')!r} is invalid")
            if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
                self.error(path, f"{where} prompt is required")
            behavior = case.get("expected_behavior")
            if not isinstance(behavior, list) or not behavior or not all(isinstance(b, str) and b for b in behavior):
                self.error(path, f"{where} expected_behavior must be a non-empty list of strings")
        missing = EVAL_KINDS - kinds
        if missing:
            self.error(path, f"missing case kinds: {', '.join(sorted(missing))}")

    # Links and content -------------------------------------------------
    def markdown_files(self) -> list[Path]:
        return sorted(p for p in self.root.rglob("*.md") if ".git" not in p.parts)

    def check_links(self) -> None:
        cache: dict[Path, set[str]] = {}
        for md in self.markdown_files():
            text = FENCE_RE.sub("", md.read_text(encoding="utf-8"))
            text = re.sub(r"`[^`\n]*`", "", text)
            for target in LINK_RE.findall(text):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                    continue  # external URL or other scheme
                path_part, _, anchor = target.partition("#")
                destination = (md.parent / path_part).resolve() if path_part else md
                if self.root not in destination.parents and destination != self.root:
                    self.error(md, f"link '{target}' leaves the repository")
                    continue
                if not destination.exists():
                    self.error(md, f"broken link '{target}'")
                    continue
                if anchor and destination.suffix == ".md":
                    if destination not in cache:
                        cache[destination] = anchors(destination)
                    if anchor not in cache[destination]:
                        self.error(md, f"link '{target}' points to a missing section")

    def check_public_content(self) -> None:
        for path in sorted(self.root.rglob("*")):
            if ".git" in path.parts or not path.is_file() or path.suffix not in TEXT_SUFFIXES:
                continue
            if path.resolve() == Path(__file__).resolve():
                continue  # this file contains the patterns themselves
            text = path.read_text(encoding="utf-8", errors="replace")
            if PERSONAL_PATH_RE.search(text):
                self.error(path, "contains a personal absolute path")
            if SECRET_RE.search(text):
                self.error(path, "contains what looks like a credential")
            for email in EMAIL_RE.findall(text):
                if not email.lower().endswith(ALLOWED_EMAIL_SUFFIXES):
                    self.error(path, f"contains a direct email address ({email.split('@')[-1]} domain)")


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    errors = Validator(root).run()
    for message in errors:
        print(f"ERROR {message}")
    if errors:
        print(f"{len(errors)} problem(s) found")
        return 1
    print("Repository validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
