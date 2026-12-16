# givtaj Claude Skills

A public collection of focused, independently installable skills for Claude Code. Each skill set is packaged as a Claude Code plugin and listed in one GitHub-backed plugin marketplace.

This is the Claude Code counterpart of [givtaj/codex-skills](https://github.com/givtaj/codex-skills). Skills keep their workflow and safety rules; host-specific tools, links and commands are rewritten for Claude Code.

## Install

Add the marketplace once from a Claude Code session:

```text
/plugin marketplace add givtaj/claude-skills
```

Then install a plugin:

```text
/plugin install tempo@givtaj-skills
/plugin install response-pipe@givtaj-skills
/plugin install simple-stick@givtaj-skills
/plugin install factory@givtaj-skills
```

Start a new session after installation so the new skills are loaded. Plugin skills are namespaced as `/<plugin>:<skill>`, for example `/tempo:tempo-resume`. Claude can also select a skill on its own when a request matches its description.

## Catalog

| Plugin | Category | Maturity | What it does |
| --- | --- | --- | --- |
| [`tempo`](./plugins/tempo/) | Productivity · Project operations | Preview `0.1.0` | Reviews project work across sessions, refreshes comparisons, resumes selected work, and follows through on authorized handoffs. Needs the Claude desktop app. |
| [`response-pipe`](./plugins/response-pipe/) | Productivity | Preview `0.1.0` | Ends replies with the current plan item and linked next steps so you can resume in the same session. |
| [`simple-stick`](./plugins/simple-stick/) | Productivity | Preview `0.1.0` | Applies Steve Jobs' simplicity rule and Ken Segall's Simple Stick to code, plans, writing and designs: find the simple version first, then cut what nobody would miss. |
| [`factory`](./plugins/factory/) | Productivity · Project operations | Preview `0.1.0` | Runs all your projects from one session: one start and one numbered inbox across projects, and an orchestrator that runs a large task as review-sized tasks with parallel workers. Written for the Claude desktop app. |

The `tempo` plugin bundles `tempo`, `tempo-refresh-and-compare`, `tempo-resume` and `tempo-follow-through` so companion links resolve within one package. The `factory` plugin bundles `factory` and `orchestrator`, because the factory hands a large task to an orchestrator.

## Maturity model

- **Preview:** Listed in `.claude-plugin/marketplace.json`, structurally validated, independently installable, and awaiting complete host-level replay of its request set.
- **Stable:** Published and validated against its labelled direct, indirect, incomplete, follow-up, boundary, negative and edge request set in Claude Code.

## Repository layout

```text
.claude-plugin/marketplace.json   Marketplace catalog
plugins/<plugin>/                 Published, independently installable plugins
scripts/validate_repo.py          Repository validation
tests/                            Validator tests
CONTRIBUTING.md                   Skill import and quality standard
```

Each plugin owns its manifest, skills and evaluation cases:

```text
plugins/<plugin>/
├── .claude-plugin/plugin.json
├── README.md
├── evals/<skill>.json            Golden request set per skill
└── skills/<skill>/
    ├── SKILL.md
    └── references/               Optional host-specific details
```

## Add a skill

1. Follow the naming and durable-language import gate in [`CONTRIBUTING.md`](./CONTRIBUTING.md).
2. Package an independent workflow as its own plugin under `plugins/<plugin-name>/`.
3. Add a labelled direct, indirect, incomplete, follow-up, boundary, negative and edge request set under `plugins/<plugin-name>/evals/`.
4. Add one marketplace entry using `./plugins/<plugin-name>` as its source and update the catalog and changelog.
5. Run the repository tests and validator.
6. Install from a local marketplace (`/plugin marketplace add ./`) and replay the request set before promoting a preview to stable.

## Verify a checkout

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_repo.py
```

## Update

Refresh the marketplace and installed plugins:

```text
/plugin marketplace update givtaj-skills
```

## License

[MIT](./LICENSE)

See also [Privacy](./PRIVACY.md), [Security](./SECURITY.md), [Support](./SUPPORT.md) and [Changelog](./CHANGELOG.md).
