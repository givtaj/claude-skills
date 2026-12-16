# Changelog

All notable changes to published plugins are recorded here. Versions follow semantic versioning.

## Unreleased

### Added

- Claude Code plugin marketplace `givtaj-skills`, repository validator and tests, and CI validation.
- Contribution, privacy, security and support policies adapted from givtaj/codex-skills.

## tempo 0.1.0 - Unreleased

### Added

- Claude Code preview of the Tempo suite from givtaj/codex-skills: `tempo`, `tempo-refresh-and-compare`, `tempo-resume` and `tempo-follow-through`.
- Session adapter for the Claude desktop app, replacing the Codex chat adapter: session discovery, transcript reads, status snapshots, `SendMessage` handoffs, `#SESSION_ID` links and namespaced companion commands.
- Callback-based watching in place of timed waits, which Claude Code does not allow.

### Validation status

- Structural validation only; host-level replay in Claude Code is pending.

## response-pipe 0.1.0 - Unreleased

### Added

- Claude Code preview of Response Pipe from givtaj/codex-skills. The ending shows where work stopped, where to find the relevant plan item, and which action comes next.
- Conversation links for Claude Code sessions in place of Codex and ChatGPT routes.

### Validation status

- Structural validation only; host-level replay in Claude Code is pending.

## simple-stick 0.1.0 - Unreleased

### Added

- Preview of Simple Stick, written for this repository. It applies Steve Jobs' simplicity rule and Ken Segall's Simple Stick from *Insanely Simple* to an agent's own work: state the purpose in one sentence, find the simple version before building, cut what nobody would miss, and report notable cuts in one line.
- Guardrails: stated requirements override the Stick, error handling, validation, security checks and tests stay, and cuts to code nobody asked to change are suggested rather than made.

### Validation status

- Structural validation only; host-level replay in Claude Code is pending.

## factory 0.1.0 - Unreleased

### Added

- Preview of the Factory suite, written for this repository: `factory` and `orchestrator`.
- `factory` gives one start for all of a user's projects. It reads a playbook the user owns, checks every project and machine without changing anything, shows one numbered inbox, and then carries out the routine the user has settled. A first start drafts the playbook from a template and stops for the user's corrections.
- `factory` reads the playbook's blockers before each start. A blocker has an owner. The factory leaves it to that owner, shows it first in the inbox and holds the work it touches.
- `orchestrator` runs one large task as numbered tasks that are each small enough for one person to review. Workers leave their changes uncommitted, the user accepts by task ID, and a second agent reviews adversarially before anything is committed. Nothing is pushed without the user's word.
- Host notes for the Claude desktop app and Claude Projects.

### Validation status

- Structural validation. The orchestrator loop ran once in a throwaway repository with subagents as workers. The factory's roll call and inbox ran twice on real projects, and the second run's findings are in this version. The blockers list was used once from a playbook, before the rule was written into the skill. Replay of the request sets in Claude Code is pending.

## factory 0.1.1 - Unreleased

### Changed

- `factory` also reads the checks on the latest commit of each project's default branch in the roll call. A project with a red default branch and no open pull request no longer looks quiet.
- Host notes for the Claude desktop app: a start that reaches the factory through another session's message starts no project session, and the factory asks the user to say "start" in its own session. On GitHub, the factory reads every check on the default branch's latest commit, because the newest run can be green while another run on the same commit is red.

### Validation status

- Structural validation. Both changes come from a third run of the roll call and inbox on real projects, which also followed the blockers rule as written in the skill. The changed text has not run in a start. Replay of the request sets in Claude Code is pending.
