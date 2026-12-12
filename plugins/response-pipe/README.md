# Response Pipe

When you come back to the same session after working on something else, the last lines tell you which plan item finished and what you can do next. Add Response Pipe to a request to format the ending, or run it by itself for a quick recap.

## Install

Add the marketplace once, then install the plugin:

```text
/plugin marketplace add givtaj/claude-skills
/plugin install response-pipe@givtaj-skills
```

Start a new session after installing. Plugin skills are namespaced, so the command is `/response-pipe:response-pipe`. Claude can also apply the skill on its own when a request matches its description.

Use it in the session where your work lives:

- **One reply.** “Review this draft and end with /response-pipe:response-pipe.”
- **Every work reply in a session.** “Use Response Pipe throughout this session.”
- **Returning to existing work.** Run `/response-pipe:response-pipe` by itself in the session with the plan or last result.

## Example

Suppose you’re writing an installation guide in this session. You approved the outline yesterday. Today, run the skill by itself and the reply can be as short as this:

> **Where we left off**
>
> We approved S1, the outline for the installation guide. [Guide checklist](#guide-checklist)
>
> **What’s next**
>
> Continue with S2 here. Draft the install, verify and uninstall example. [S2 · Installation example](#s2--installation-example)

You can reply **“Continue with S2”** in the same session. Claude can use the existing plan and start drafting.

### Guide checklist

- **S1 · Outline** — approved.

#### S2 · Installation example

Draft a short example using the install, verify and uninstall commands from the outline.

## Requirements and limits

Version `0.1.0` is a preview adapted from the [Codex version](https://github.com/givtaj/codex-skills/tree/main/plugins/response-pipe) under the MIT license. It needs only the relevant conversation or supplied work notes. It includes no executable, service or external integration. [Conversation links](skills/response-pipe/references/conversation-links.md) use the Claude desktop app's session routes when the host exposes them, and plain words otherwise.

See the [evaluation cases and validation status](evals/README.md).
