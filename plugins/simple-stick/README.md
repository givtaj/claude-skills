# Simple Stick

Simple Stick helps Claude keep its own work simple: code, plans, writing, UI and answers. It combines two ideas:

- **Steve Jobs' simplicity rule.** Simple can be harder than complex, so the simple version takes more thinking, not less.
- **Ken Segall's "Simple Stick".** In *Insanely Simple* (2012), Segall describes how Jobs pushed back whenever complexity crept into a project and sent the work back until it was clear.

The skill turns these ideas into a short workflow. Claude states what the work is for in one sentence, then finds the simple version before building. Before handing the work over, it cuts anything nobody would miss. It also checks for warning signs such as "just in case" options, wrappers with only one caller and caveats that outnumber the points.

## Install

Add the marketplace once, then install the plugin:

```text
/plugin marketplace add givtaj/claude-skills
/plugin install simple-stick@givtaj-skills
```

Start a new session after installing. The command is `/simple-stick:simple-stick`. Claude also applies the skill on its own when a request matches its description, for example when it is about to build or plan something, or when you say a result is too complex.

Some ways to use it:

- **On a draft.** "Hit this plan with the Simple Stick."
- **While building.** "Add a retry to the upload client. Keep it simple."
- **As a habit.** Add a line to your `CLAUDE.md` asking Claude to follow `/simple-stick:simple-stick` for all work.

## Example

You ask for a function that counts business days between two dates, with weekends excluded and no holidays. An overbuilt answer might add a holiday-calendar parameter, a configurable weekend and a new date library. The skill aims for one short function that uses the standard library. The reply ends with one line:

> I left out holiday support because you said weekends only. It's easy to add later.

## What it won't do

Simple doesn't mean doing less than you asked for. Requirements you state always override the Stick. The skill tells Claude to keep error handling at real boundaries, input validation, security checks and tests. It also tells Claude to suggest cuts to code nobody asked it to change, rather than making them.

## Requirements and limits

Version `0.1.0` is a preview written for this repository. It has no Codex counterpart yet. It includes no executable code, service or external integration.

See the [evaluation cases and validation status](evals/README.md).
