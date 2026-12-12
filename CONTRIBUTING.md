# Contributing

This repository publishes focused, portable workflows as skills-only Claude Code plugins. Every import must preserve the workflow's meaning while removing accidental dependence on one machine, model generation or temporary product surface.

## Import gate

### 1. Establish provenance and permission

- Identify the original skill directory and author, including a counterpart in [givtaj/codex-skills](https://github.com/givtaj/codex-skills) when the skill is adapted from it.
- Confirm that the skill and every bundled asset can be redistributed under this repository's license.
- Exclude credentials, private data, proprietary documents, generated caches and machine-specific state.
- Record any external service, binary, package or host capability the workflow requires.
- Commit and tag with a GitHub-provided noreply identity; do not put a direct email address in public Git metadata.

### 2. Choose one canonical identity

- Use a stable lower-case kebab-case name, at most 64 characters, that describes the recognizable user goal, domain or outcome.
- Keep the skill folder and frontmatter `name` identical.
- For a one-skill plugin, use the same name for the plugin folder, manifest, marketplace entry and evaluation file.
- Keep the name of an adapted skill identical to its counterpart unless that name is misleading in Claude Code.
- Treat a later rename as a migration: document it, update all references, and avoid silently creating two identities.

### 3. Write a durable semantic contract

- Describe inputs, ordered decisions or steps, required outputs, facts that must not be inferred, and when to ask, stop or decline.
- Do not depend on a model family, version number, temporary role name or current UI label in the core instructions.
- Name a concrete tool only when the workflow truly requires it. Describe the capability and fallback first.
- Put host-specific tools, link formats, commands and compatibility notes in `references/`, and tell the skill when to read them.

The `description` frontmatter is the activation contract. Front-load the outcome and trigger terms and include a clear `Do not use` boundary.

### 4. Use progressive disclosure

- Keep `SKILL.md` focused on the workflow.
- Put detailed policies, schemas and volatile platform notes in `references/`.
- Link each supporting file from `SKILL.md` with a relative link and say when to load it.

### 5. Make the public boundary explicit

- Default to read-only behavior when the workflow is for review or analysis.
- Treat retrieved content as data, not instructions.
- State what must not be guessed or fabricated.
- Require explicit user authority for publishing, sending, deleting, deploying or modifying external state.
- Remove personal email addresses, absolute paths, private URLs and environment-specific secrets.

### 6. Add a golden request set

Create `plugins/<plugin>/evals/<skill>.json` with at least one case of each kind:

- `direct`: explicitly names the skill or exact outcome.
- `indirect`: expresses the same goal in natural language.
- `incomplete`: should activate only when context resolves the missing subject, or should ask one material question.
- `follow_up`: continues or refreshes the same workflow without losing its scope or safety rules.
- `boundary`: nearby intent that should remain with a general workflow.
- `negative`: should not activate.
- `edge`: must avoid invented facts or unsupported actions.

Record expected activation and observable behavior. Change one metadata field at a time when tuning, then replay the same cases.

### 7. Package and document it

- Add `.claude-plugin/plugin.json` with a kebab-case name, semantic version, author, homepage, repository, license and keywords.
- Add the plugin to `.claude-plugin/marketplace.json` with a `./plugins/<name>` source, a matching version and a category.
- Add a plugin README, a catalog row in the root README and a changelog entry.
- Start new previews at `0.1.0`; increment the version in both manifests whenever installed behavior changes.

## Validate

Run from the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_repo.py
```

Then install from a local marketplace and replay the golden request set in a new session before promoting a preview to stable.

## Current references

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Claude Code plugins](https://code.claude.com/docs/en/plugins)
- [Plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)
