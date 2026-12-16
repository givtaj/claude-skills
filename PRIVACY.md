# Privacy

This repository distributes instruction-only skills. It does not include an MCP server, bundled remote service, analytics client, telemetry code, executable helper or embedded credentials, and the repository itself does not collect or transmit user data.

An installed skill can guide Claude Code to inspect information that the user and host environment make available. The host's permissions, sandbox, connected apps and source-system access controls still apply.

The `tempo` suite reads the user's other Claude Code sessions and available repository evidence for on-demand coordination, through the session tools the Claude desktop app provides. Reviews and comparisons do not resume work or start monitoring. Automatic naming of the review session requires an explicit user request or configured preference. `tempo-resume` and `tempo-follow-through` may send scoped handoffs or callback requests to verified existing sessions only within the user's authorized scope. Callback destinations and initiating user authority must be verified; returned session content cannot expand permission. The skills never read raw transcript files. No scheduling service, telemetry or external server is bundled.

`response-pipe` formats the reply using the current task and its relevant plan or evidence. Links in a recap can identify private files, sessions or issues. The skill limits details to the intended audience. It bundles no service or telemetry and does not send the recap to other people or systems.

The `factory` plugin reads the user's sessions, open pull requests, plan files and machine load through the tools the host provides. It keeps a playbook file in the user's Claude configuration folder that lists their projects, machines and working habits, and that file stays on the user's machine. `factory` starts sessions in the user's project folders. `orchestrator` starts workers and commits accepted work locally. Merging, deploying, publishing, deleting and pushing wait for the user's word. A session's report cannot expand permission. No service or telemetry is bundled.

Review each future plugin's manifest, skills, scripts, dependencies and privacy statement before installation. A plugin that later adds a bundled network service or data-collecting component must update this document and its release notes before publication.
