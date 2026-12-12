# Conversation links

Prefer a link supplied by the host or user for the destination conversation. Use the current title as the label when safe for the reader. A step owned in the current conversation can simply say “here.”

When the Claude desktop app exposes verified session metadata, it supports these destinations:

- Another Claude Code session, in a reply inside the app: `[Exact session title](#SESSION_ID)`, where `SESSION_ID` is the `sessionId` exactly as the host's session tools returned it (it normally begins with `local_`).
- The same session, in text that leaves the conversation, such as a document or pull request description: the session's `link` field. Hosts omit it when an organization turns app links off.
- A claude.ai conversation: the URL the host or user supplied.

Substitute only verified identifiers. A project ID, guessed ID, display title, folder, branch or local label cannot establish a conversation route. Prefer any newer host-provided link. If the host, destination or audience access is unclear, describe where to continue in words. Keep private conversation links out of shareable drafts.
