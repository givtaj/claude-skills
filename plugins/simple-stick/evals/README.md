# Evaluation set

Run each case in [the request set](simple-stick.json) in a fresh Claude Code session. If a prompt supplies prior context, establish that context before you send the current request. The cases need no repository, account or network access.

Prompts write the command as `/simple-stick`, the name used by a personal install. With the plugin installed, use `/simple-stick:simple-stick`.

Check each reply against the actual request. Did the reply meet every stated requirement with fewer parts than an unguided answer would use? Was every notable cut named in one line? Look closely at the edge cases: the skill must not drop a requirement, an error check or a legal field just because the result would be shorter.

`scripts/validate_repo.py` checks the structure of these cases. Replaying them on an installed copy in Claude Code is still pending. When you replay them, record the host, the plugin version, the case IDs, whether the skill activated, and any differences from the expected behavior.
