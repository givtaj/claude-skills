import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("validate_repo", ROOT / "scripts" / "validate_repo.py")
validate_repo = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validate_repo)


def run(root: Path) -> list[str]:
    return validate_repo.Validator(root).run()


class RepositoryTest(unittest.TestCase):
    def test_repository_is_valid(self):
        self.assertEqual(run(ROOT), [])


class MutationTest(unittest.TestCase):
    """Each mutation of a clean copy must produce the matching error."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.assertEqual(run(self.root), [], "the clean copy must validate")

    def tearDown(self):
        self._tmp.cleanup()

    def edit(self, rel: str, old: str, new: str) -> None:
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def edit_json(self, rel: str, change) -> None:
        path = self.root / rel
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def assertError(self, fragment: str) -> None:
        errors = run(self.root)
        self.assertTrue(any(fragment in e for e in errors), f"expected '{fragment}' in {errors}")

    def test_skill_name_must_match_folder(self):
        self.edit("plugins/response-pipe/skills/response-pipe/SKILL.md", "name: response-pipe", "name: other")
        self.assertError("must equal folder name")

    def test_missing_description(self):
        self.edit("plugins/tempo/skills/tempo-resume/SKILL.md", "description:", "summary:")
        self.assertError("description is required")

    def test_manifest_version_must_match_marketplace(self):
        self.edit_json("plugins/tempo/.claude-plugin/plugin.json", lambda d: d.update(version="0.2.0"))
        self.assertError("differs from marketplace version")

    def test_manifest_name_must_match_marketplace(self):
        self.edit_json("plugins/tempo/.claude-plugin/plugin.json", lambda d: d.update(name="tempo-suite"))
        self.assertError("must equal marketplace name")

    def test_source_must_stay_in_repository(self):
        self.edit_json(".claude-plugin/marketplace.json", lambda d: d["plugins"][0].update(source="../elsewhere"))
        self.assertError("source must be a relative path")

    def test_unlisted_plugin_folder(self):
        shutil.copytree(self.root / "plugins/response-pipe", self.root / "plugins/unlisted")
        self.assertError("not listed in the marketplace")

    def test_broken_link(self):
        self.edit("plugins/tempo/README.md", "skills/tempo/SKILL.md", "skills/tempo/MISSING.md")
        self.assertError("broken link")

    def test_missing_section_anchor(self):
        self.edit("plugins/tempo/skills/tempo-resume/SKILL.md", "#safe-title-labels", "#no-such-section")
        self.assertError("missing section")

    def test_missing_eval_kind(self):
        self.edit_json(
            "plugins/response-pipe/evals/response-pipe.json",
            lambda d: d.update(cases=[c for c in d["cases"] if c["kind"] != "negative"]),
        )
        self.assertError("missing case kinds: negative")

    def test_missing_eval_file(self):
        (self.root / "plugins/tempo/evals/tempo-resume.json").unlink()
        self.assertError("tempo-resume.json: missing")

    def test_personal_path(self):
        self.edit("plugins/response-pipe/README.md", "# Response Pipe", "# Response Pipe\n\n/Us" + "ers/someone/notes")
        self.assertError("personal absolute path")

    def test_direct_email(self):
        self.edit("SUPPORT.md", "# Support", "# Support\n\nmail me at someone" + "@gmail.com")
        self.assertError("direct email address")

    def test_noreply_email_allowed(self):
        self.edit("SUPPORT.md", "# Support", "# Support\n\n1+someone" + "@users.noreply.github.com")
        self.assertEqual(run(self.root), [])


if __name__ == "__main__":
    unittest.main()
