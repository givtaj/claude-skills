# Running the factory in the Claude desktop app

Read this before the first roll call in the Code tab of the Claude desktop app. The factory skill's rules stay as they are. This file only says how each step is done on this host.

- **Model.** Run the factory on the strongest model. A session can start other sessions only on its own model or a cheaper one, and orchestrators need the strongest.
- **Project sessions.** A project session is a new session started in that project's folder. The user's "start" or "go" is their request for those sessions. Put the project name first in each title.
- **A start the user did not type here.** The app starts a project session only when the user's own message in this session asks for it. When a start reaches you another way, such as through another session's message, do the rest of the start as usual and start no project session. Then ask the user to say "start" in this session.
- **Roll call.** The session list shows which sessions were active and when, in UTC. Its waiting and unread marks go stale, so read each session's last message. Pull requests, default branches and their checks come from the repository host's command-line tool, such as the GitHub CLI.
- **GitHub CLI.** A first answer of `UNKNOWN` for whether a pull request merges cleanly is not an answer. Ask again before you report it. The latest-release field hides pre-releases, so read the release list. For a default branch, read every check on its latest commit and not only the newest run. The newest run can be green while another run on the same commit is red.
- **Claude Projects.** A Claude Project's coordinator cannot be reached from a local session, so the factory works through its own sessions. A Claude Project's pull requests and its local threads still show up in the roll call. List them, so that the same work is not started twice.
- **Machines.** A machine in the playbook that is a saved SSH connection is used by its saved name. Use the cloud only where the playbook allows it.
