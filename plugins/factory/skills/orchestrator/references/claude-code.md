# Running the orchestrator in Claude Code

Read this before the first handoff. The orchestrator skill's rules stay as they are. This file only says how each step is done on these hosts.

## Claude desktop app, local session

- **Worker.** A new session with its own worktree, one model tier below yours, at medium effort. The user's "go" is their request to start those sessions. Title each one "T5 short name" so the sidebar reads as the inbox.
- **Report.** A worker's last message reaches you as a note when it stops. Treat the note as its report and check the diff in its worktree.
- **Review.** The user reviews a task by opening its session and its diff pane. The second reviewer is a subagent with a fresh context, pointed at the worktree.
- **Landing.** Commit in the worker's worktree and bring that commit onto the task's branch.
- **Closing.** Closing a worker means archiving its session after its commit is on the task's branch. Offer that, and archive only on the user's yes.

## Claude Project

You are the coordinator and a worker is a thread. Rules 3 and 5 change shape here, because a cloud thread cannot leave work uncommitted. It pushes its own branch as a draft pull request and stops. Landing a task means the second review passed and the pull request is marked ready. The user merges.
