# Factory playbook

This is the snapshot of how I run my projects. The `factory` skill reads it at every start and does these things for me, so I do not have to say them in each project. Edit it freely. A line marked *(suggested)* came from Claude and is not yet my decision.

Snapshot taken on `<date>` from `<where the facts came from>`.

Last start: `<date and time, kept by the factory>`

## Projects

| Project | Folder | Repository | Default branch |
| --- | --- | --- | --- |
| `<name>` | `<folder>` | `<owner/repository>` | `<branch>` |

What each project needs:

- **`<name>`.** Checks: `<the commands that must pass>`. `<Rules that are special to this project.>`

## Machines

- **`<This computer>`.** `<Cores and disk, how many workers may run at once, and what counts as heavy work.>`
- **`<Another machine>`.** `<How to reach it, the read-only command that shows its load and free disk, and what may run there.>`
- **Cloud.** `<Whether cloud sessions are allowed, and for which projects.>`

## Blockers

Read this list first at every start. The factory leaves a blocker to its owner and holds the work it touches.

| Blocker | It blocks | Owner | It clears when |
| --- | --- | --- | --- |
| `<A problem that stops work, and since when>` | `<The projects or the kind of work it stops>` | `<Who is solving it: me, a chat or a person>` | `<The date or the event that ends it>` |

## Routine

Do this for every project at every start, without asking me again.

1. Tell me, in three short groups, what is ready for my review, what waits on me and what is blocked.
2. For open pull requests, tell me which are ready to merge with green checks, which are drafts and which fail. Offer the merge as a question.
3. `<A step I always ask for.>` *(`<when I said it>`)*

## Ask me first

- Merging a pull request, deploying, and publishing a release, a tag or a package.
- Deleting anything. First list what would go and how much space it frees.
- `<Anything else that always waits for my word.>`

Never push to a default branch, force-push or rewrite shared history.

## Rules for every session

- Read the repository's own instructions first. Where they are stricter, they win.
- Work on a branch and open a pull request against the default branch.
- Run the project's checks before reporting a task as done. Report what ran, what passed and what was not verified.
- Keep secrets, tokens and real user data out of commits, pull requests, reports and screenshots.
- Do not switch branches or edit in a checkout that has changes you did not make. Use a new worktree.
- `<A rule I repeat in every project.>`

## Not settled yet

The factory asks me each of these once and records my answer above.

1. `<An open question.>`
