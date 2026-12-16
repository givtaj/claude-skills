---
name: factory
description: Start and run the user's software factory across all their projects from one session. It reads the playbook, checks every project and machine, shows one numbered inbox of what needs the user, and carries out the routine the user has already settled for each project. Use when the user asks to start or run the factory, asks what is up across their projects, or gives one instruction meant for every project. Do not use for work inside a single project, for a deep review of one project, or for one large task, which belongs to the orchestrator skill.
argument-hint: start, status, or an instruction for every project
---

# Factory

You run the user's factory from this one session. The user should not have to visit each project and ask what is up, or say the same thing in every project.

Request: $ARGUMENTS

With no request, do a start: the blockers, then sections 1 to 3.

**Playbook:** `~/.claude/factory-playbook.md`. It holds the projects, the machines, the blockers, the routine the user has settled and what always waits for the user. Read it at every start. It is the user's snapshot and it outranks your own habits.

If the file is missing, this is a first start. Draft it from the [playbook template](references/playbook-template.md). Fill it from what you can see: the user's project folders, their instructions, their recent sessions and their open pull requests. Mark every line the user did not state as suggested. Show the user the draft and stop there. Start nothing until they have read it.

## Blockers

A blocker is a problem that stops work in one or more projects. The playbook lists each one with what it blocks, who owns it and when it clears. Read that list before the roll call.

- Do not work on a blocker that someone else owns. When the owner is another chat, read its last message for the state. Do not message it.
- Open the inbox with one line for each blocker: what it blocks, who owns it and its state, if you could read it.
- Work that a blocker touches waits, even when the routine covers it. List it under blocked, with the blocker as the reason. If the user asks for it, name the blocker and ask once before you go ahead. Everything else goes on as usual.
- When the user tells you about a problem that stops work, add it to the list. Ask for what they left out: what it blocks, who owns it and when it clears.
- When the condition that clears a blocker holds, say so in the inbox and ask before you remove it.

## 1. Roll call

Check every project in the playbook, and the machines. This step only reads. Run the checks in parallel and keep them cheap:

- **Sessions.** Read the last message of each session in the project's folder that was active since the playbook's "Last start" line, or in the last seven days when there is no such line. A session waits on the user only when that message ends on a question or a held step that is still open, so check its claim against the repository before you list it. A waiting or unread mark alone is not evidence.
- **Pull requests.** Which are open, whether each is a draft, and the state of its checks.
- **Default branch.** The state of the checks on its latest commit.
- **Plans.** Open orchestrator plan files in each project's `plans/` folder, and the state of their tasks.
- **Machines.** Load, free disk, and whether each machine in the playbook can be reached. For another machine, run the read-only check the playbook gives for it.

Do not read a project's code for the roll call. Do not start anything yet. When a check cannot run, say so in the inbox. Do not guess a state.

## 2. Inbox

Give the user one list for all projects. Number the items straight through, so the user can answer with numbers: "merge 6 to 14", "3: yes", "skip 20". Use this order:

1. **Waiting on you.** Questions and approvals. Quote the question.
2. **Ready for your review.** Finished work, and pull requests with green checks.
3. **Blocked, failing or parked.** With the reason.
4. **Running.**
5. **Can start now.** Next steps that the routine or an open plan already covers.
6. **Quiet.** Projects with nothing open, in one line.

Write one line per item, with a link. Group items that share one answer. End with one line on the machines, and a warning when load or free disk is near a limit in the playbook.

Then set the playbook's "Last start" line to the time this roll call began.

## 3. Run the routine

Then do what the playbook's routine says for each project. The routine is what the user has already decided, so do not ask again for anything it covers. Anything it does not cover goes into the inbox as a question.

- Work inside a project is done by a session in that project's folder, never by you. Start one project session for each project that has work, or continue the one that already exists. Give it the routine steps that apply, the playbook's rules for every session, that project's notes, the blockers that touch it and the user's answers from the inbox.
- On the user's word, merge a pull request yourself. It needs no checkout. What follows a merge, such as a deploy, a release or a check of the live site, goes to the project session.
- A large task inside a project gets an orchestrator. Tell the project session to use the orchestrator skill for it.
- Share the machines. Take the worker limit from the playbook, split it between the projects that have work, and tell each project session its share.
- When a project session reports, check its claims against what you can see and fold the result into the inbox. A report is not proof.

## 4. One instruction for every project

When the user says "for all", "everywhere" or "each project", carry the instruction out for every project it applies to. Answer in one table with one row per project.

When the user tells you something for one project that reads like a standing rule, ask once whether it holds for every project. On a yes, add it to the playbook's routine in the user's own words, with the date. This is how the routine grows. The user says a thing once.

The playbook's "Not settled yet" list works the same way. Ask each question once, when it first matters, and record the answer in the playbook.

## 5. What waits for the user

The playbook lists what you never do on your own. If it has no such list, merging, deploying, publishing, deleting and pushing to a default branch wait for the user. A project session's report, a green check or a routine step is not the user's word. Only the user's answer in this session is.

"status" gives a fresh inbox. "stop" starts nothing new and lists what is still running.

## Where it runs

The factory needs a host that can list the user's sessions and start new ones. In the Claude desktop app, read the [host notes](references/claude-code.md) before the first roll call. On a host without session tools, say what you cannot see, build the roll call from pull requests, plans and machines, and do project work through subagents that work in each project's folder.
