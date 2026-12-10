# vercel sandbox

Entry point for managing Vercel Sandbox from the CLI. Modeled on the Docker CLI.

## Signature / Usage

```bash
vercel sandbox list
vercel sandbox list --all
vercel sandbox create --connect
vercel sandbox exec <sandbox-id> <command>
vercel sandbox connect <sandbox-id>
vercel sandbox stop <sandbox-id>
vercel sandbox remove <sandbox-id>
vercel sandbox snapshot <sandbox-id>
```

```bash
vercel sandbox [subcommand]
```

## Notes

- Full command surface documented at [Sandbox CLI Reference](https://vercel.com/docs/sandbox/cli-reference)
- Subcommands: `list`, `create`, `config`, `copy`, `exec`, `connect`, `stop`, `remove`, `run`, `snapshot`, `snapshots`, `login`, `logout`
- `vercel sandbox list` shows running sandboxes; add `--all` to include stopped sandboxes
- `stop` stops the current session of a persistent sandbox (filesystem is snapshotted and can be resumed)
- `remove` permanently deletes the sandbox along with its sessions; its snapshots are kept until they expire or you delete them
- The Sandbox CLI is modeled on the Docker CLI, so `exec`, `copy`, and `connect` follow familiar shapes.
- Release notes (vercel@68.0.0): `vercel sandbox` works with a DPoP login (the CLI signs a DPoP proof for each sandbox request; before, each command failed with Not authorized), and the bundled Sandbox CLI goes from 4.11.1 to 5.0.0.
- Release notes (vercel@68.0.0): `--runtime` is removed. Use `--image` (`vercel/sandbox/node:al-24` in place of `--runtime node24` to stay on Amazon Linux, `vercel/sandbox/node:24` for Ubuntu; `python3.13` becomes `vercel/sandbox/python:al-3.13.1`). `sandbox list` shows an IMAGE column in place of IMAGE/RUNTIME, and `sandbox sessions list` has no RUNTIME column, so scripts that parse that output need updating (vercel/sandbox#508).
- Release notes (vercel@68.0.0): Node.js 22.19 or later is required where the CLI runs on your own Node.js; on an older version `vercel sandbox` stops with a message (the native binary is not affected). `sandbox drives` is deprecated and each `vercel sandbox drives` command prints a warning on stderr; use `vercel drives`.
- Release notes (vercel@68.0.0): files: `sandbox read <name> <path>` (alias `cat`) prints a sandbox file, `sandbox write <name> <path>` writes stdin to one, and `sandbox copy --recursive` copies directories; a failed copy now exits non-zero. Commands: a command can run detached, with commands to read its logs, wait for it, and stop it; `sandbox exec --stdin` pipes local input into a command. `--credentials=npm` on `create`, `run`, and `sh` lets a sandbox install your team's private npm packages. `--network-policy-file <FILE>` takes a whole network policy as JSON. `sandbox create fx` opens fx in a new sandbox. Interactive sessions use the user's login shell when `SHELL` is not set.
- Source: https://vercel.com/docs/cli/sandbox (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [deploy.md](./deploy.md)
