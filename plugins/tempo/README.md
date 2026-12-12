# Tempo Project Coordination

Tempo reviews one project's Claude Code sessions and evidence, then turns its
current state into useful follow-ups linked to the owning sessions. A numbered
map is the default; explicit user scope and output instructions take precedence.
The name refers to the pace and coordination of project work.

## Included skills

| Skill | Command | User outcome |
| --- | --- | --- |
| [tempo](skills/tempo/SKILL.md) | `/tempo:tempo` | Review active initiatives, decisions, dependencies and unfinished handoffs. |
| [tempo-refresh-and-compare](skills/tempo-refresh-and-compare/SKILL.md) | `/tempo:tempo-refresh-and-compare` | Compare current evidence with the latest completed project review, even in another session. |
| [tempo-resume](skills/tempo-resume/SKILL.md) | `/tempo:tempo-resume` | Send user-authorized continuations to selected existing owners and verify dispatch. |
| [tempo-follow-through](skills/tempo-follow-through/SKILL.md) | `/tempo:tempo-follow-through` | Arrange authorized callbacks, watch a requested milestone, or review a returned result. |

The four skills are packaged together so their shared reference and companion
links remain available. Run `/tempo:tempo` for an initial review; project context
and available session metadata usually resolve the subject without extra inputs.
Natural-language follow-ups such as "resume #1" can select the appropriate
companion. Refresh is a comparison-focused entry point to the shared Tempo review
workflow, so it does not run a second discovery or reporting loop.

## Boundaries and requirements

Reviews are read-only. They do not resume work, message owners, install tools,
modify repositories, merge, publish or schedule monitoring. Session naming is
optional and requires an explicit user request or configured preference;
invoking or installing Tempo does not authorize renaming. User requests for a
shorter format or no skill suggestions override the default map and companion
reminders. Sensitive session titles use neutral labels while preserving verified
link destinations, including when Resume or Follow-through is invoked directly.

Continuation and callback actions require the user's actual authorization for
the selected owners and scope. Recommendations and retrieved session text supply
evidence, not new permission. Dispatch, active execution, local completion,
integration, publication and acceptance remain distinct states.

The workflow needs the Code tab of the **Claude desktop app**, which gives Claude
tools to list, read, search and message the user's other sessions. The terminal
CLI has no such tools, so Tempo reports the missing access there instead of
reviewing. Repository and connected-service reads can verify consequential
claims. The skills never read raw transcript files to work around missing
access. Tool names, link formats and the callback-based watching that replaces
polling live in the [session adapter](skills/tempo/references/claude-code-sessions.md).

## Install

Add the repository marketplace once, then install the complete suite:

```text
/plugin marketplace add givtaj/claude-skills
/plugin install tempo@givtaj-skills
```

Start a new session after installation. These are installation instructions, not
actions performed by an ordinary Tempo review.

## Quality and provenance

Version `0.1.0` is a preview adapted from the [Codex version](https://github.com/givtaj/codex-skills/tree/main/plugins/tempo)
by givtaj, distributed under the repository's MIT license. The workflow text is
unchanged except where Codex chat tools, links and waits were replaced with their
Claude Code equivalents. It bundles no service, telemetry, external assets or
executable helpers. Instructions can guide authorized host actions that read
project context or send selected messages; see the repository
[privacy statement](../../PRIVACY.md).

Golden request sets cover each skill's activation and authority boundaries; see
the [evaluation notes](evals/README.md). Host-level replay in Claude Code is
pending.
