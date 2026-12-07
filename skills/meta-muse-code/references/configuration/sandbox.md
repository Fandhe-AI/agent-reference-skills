---
source: https://dev.meta.ai/docs/muse-code/permissions#sandbox
---

# Run inside the sandbox

Shell commands run inside a filesystem and network policy that the operating system enforces.

## Signature / Usage

A write outside the allowed roots fails at the OS level:

Adapted (not in the official docs): the redirect target is quoted as `"${HOME}/notes.txt"`.

```
$ echo data > "${HOME}/notes.txt"
/bin/bash: line 1: /home/you/notes.txt: Read-only file system
```

Control network access:

```bash
--sandbox-network <mode>
```

## Options / Props

| `--sandbox-network` value | Description |
|---------------------------|-------------|
| `proxy-only` (default) | Muse Code approves outbound connections per destination. The first connection to a new host, port, or protocol stops for review, like a shell command |
| `restricted` | No network access |
| `unrestricted` | Full network access. The earlier name, `enabled`, still works but is deprecated |

## Notes

- Adapted from the official docs: the example quotes `"${HOME}/notes.txt"`; the source writes `$HOME/notes.txt` unquoted, which fails with `ambiguous redirect` when the home directory path contains spaces.
- On macOS the policy uses Seatbelt. On Linux it uses a bundled bubblewrap helper. On Windows it uses a Windows sandbox that can request administrator approval (a UAC prompt) the first time it initializes; normal use does not require running as administrator.
- The policy grants write access to the workspace and a temp directory, and keeps the rest of the filesystem read-only. Inside the writable workspace, the `.git`, `.muse`, and `.agents` directories stay read-only, so the agent can't rewrite its own history, configuration, or memory.
- Muse Code refuses to run a shell command when it can't confirm that the sandbox is active. On Linux, Muse Code checks the sandbox helper first. A host without a working bubblewrap fails every shell command as an environment error, as does a musl build that ships without the helper. On macOS, Muse Code verifies Seatbelt once, at session startup.
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-07)

## Related

- [Run without guardrails](./run-without-guardrails.md)
- [Permissions overview](./permissions-overview.md)
