# Factory

Factory lets you run all your projects from one Claude Code session. You start it once and it tells you what needs you in every project. You stop opening each project to ask what is up, and you stop repeating the same instruction in each one.

## Included skills

| Skill | Command | What you get |
| --- | --- | --- |
| [factory](skills/factory/SKILL.md) | `/factory:factory` | One start for all projects: a read-only roll call, one numbered inbox, then the routine you have already settled for each project. |
| [orchestrator](skills/orchestrator/SKILL.md) | `/factory:orchestrator <task>` | One large task run as numbered, review-sized tasks with parallel workers. |

The two skills are packaged together because the factory hands a large task inside a project to an orchestrator. Each also works on its own.

## How it works

There are three levels:

1. **Factory.** One session for all projects. It never works inside a project itself.
2. **Project session.** One for each project that has work, started by the factory. A large task gets an orchestrator.
3. **Workers.** One for each task, in its own worktree, on a cheaper model.

State lives in files, so a new day starts from the files. The factory has its playbook, and each orchestrator has one plan file.

### The playbook

The playbook is one file that you own, at `~/.claude/factory-playbook.md`. It lists your projects, your machines, the routine you want at every start and what always waits for you. On a first start the factory drafts it from a [template](skills/factory/references/playbook-template.md), marks every line you did not state yourself as suggested, and stops so that you can correct it.

The playbook also lists your blockers. A blocker is a problem that stops work in one or more projects, and it has an owner. The factory reads the blockers before anything else. It leaves each one to its owner, shows it first in the inbox and holds the work it touches.

The playbook grows as you work. When you tell the factory something for one project that sounds like a standing rule, it asks once whether the rule holds for every project and records your answer. You say a thing once.

### The inbox

The inbox is one list for all projects. Items are numbered straight through, so you answer with numbers: "merge 6 to 14", "3: yes", "skip 20".

### The orchestrator's gate

The orchestrator writes a plan of numbered tasks, each small enough for one person to review in one sitting. You steer by task ID: "accept T5", "reject T7: reason", "status".

Workers never commit. On "accept T5", a fresh agent that has not seen the worker's reasoning tries to find what is wrong with the diff. The task is committed to its branch only when that review passes.

## Boundaries

- The roll call only reads.
- Merging, deploying, publishing, deleting and pushing to a default branch wait for your word. A green check or a session's report does not count as your word.
- The orchestrator pushes nothing and opens no pull request without your word.
- The orchestrator does not delete a worktree, a branch or a file to tidy up. It lists what could go and asks.

## Requirements and limits

- The skills are written for the Code tab of the **Claude desktop app**, where a session can list and start other sessions. On other hosts they fall back to subagents, and the factory sees your pull requests, plans and machines but not your sessions.
- A Claude Project's coordinator cannot be reached from another session. The factory works through its own sessions beside your Projects, and lists their pull requests so that the same work is not started twice.
- The app starts a project session only when your own message in the factory's session asks for it. A start that another session passes on runs up to the inbox, and the factory then asks you to say "start" there.
- Pull requests, default branches and their checks come from the repository host's command-line tool, such as the GitHub CLI.
- The host notes for [the factory](skills/factory/references/claude-code.md) and [the orchestrator](skills/orchestrator/references/claude-code.md) hold the details.

## Install

Add the marketplace once, then install the plugin:

```text
/plugin marketplace add givtaj/claude-skills
/plugin install factory@givtaj-skills
```

Start a new session after installing. Run `/factory:factory` on the strongest model you have, because a session can start other sessions only on its own model or a cheaper one.

## Status

Version `0.1.1` is a preview written for this repository. It has no Codex counterpart. It includes no executable code, service or telemetry. See the repository [privacy statement](../../PRIVACY.md).

The orchestrator loop ran once in a throwaway repository. The factory's roll call and inbox ran three times on real projects, and what the second and third runs found is in this version. The third run followed the blockers rule as written in the skill. These parts have not been tried yet: the factory starting project sessions, a start from a schedule, the orchestrator with sessions as workers, the fallback on hosts without session tools, and the orchestrator inside a Claude Project. See the [evaluation notes](evals/README.md).
