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
