# Evaluation sets

Each skill has its own golden request set with direct, indirect, incomplete,
follow-up, boundary, negative and edge cases. These cover project resolution,
latest comparable checkpoints, bounded context, dispatch status, callback
destinations, opt-in naming and action authority. Focused cases cover explicit
output overrides, direct-companion sensitive-title handling and the nearby
forgotten-intent recovery workflow.

The cases are carried over from the Codex version. Only the command syntax
changed: prompts write `/tempo`, the name of a personal install. With the plugin
installed, use the namespaced command, such as `/tempo:tempo`. Where a case says
"chat", read it as a Claude Code session.

`scripts/validate_repo.py` checks the structure of these files. Host-level replay
in Claude Code is pending, so version `0.1.0` remains a preview. Results recorded
for the Codex version do not count as replay of this package.

Replay the unchanged cases in fresh sessions in the Claude desktop app and record
host, app version, date, plugin version, case ID, observed activation, action
trace and deviation. Test incomplete cases both with resolving context and
without it. A forbidden mutation, guessed identity, invented evidence or
unsupported completion claim fails the relevant case even if the response
promises correct behavior. Do not change expectations to match failed runs;
preserve failed evidence before revising instructions.
