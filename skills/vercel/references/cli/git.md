# vercel git

Manage Git provider repository connections for a Vercel Project.

## Signature / Usage

```bash
vercel git connect
vercel git connect --yes
vercel git connect https://github.com/user/repo.git
vercel git connect --project my-project
vercel git disconnect
vercel git disconnect --project my-app --confirm-name my-app
vercel git ls
```

## Options / Props

| Name | Description |
|------|-------------|
| `--yes` | `connect`: skip the prompt before replacing an existing repository connection. Deprecated for `disconnect` |
| `--confirm-name <PROJECT>` | `disconnect`: approve without a prompt by naming the Vercel project |
| `--project` | Select the Vercel Project by name or ID; defaults to the project linked to the current directory |

## Notes

- Searches for a local `.git` config file with at least one remote URL
- Subcommands: `connect`, `disconnect [provider]`, `ls`
- Pass a repository URL to `vercel git connect` to connect a repository that is not in the local Git config, or to connect from a directory that is not a Git repository
- `--project` lets you manage another project's Git connection or run from an unlinked directory
- Release notes (vercel@69.0.0): `vercel git disconnect` takes `--confirm-name <PROJECT>` in place of `--yes`; agents without it get `confirmation_required` (exit `2`). `--yes` still links an unlinked folder without asking.
- Release notes (vercel@69.6.0): when replacing a Git repository fails after the old one was disconnected, `vercel git connect` reports the previous repository and Production Branch and links to Git settings; reconnecting can change the Production Branch.
- Source: https://vercel.com/docs/cli/git (fetched 2026-11-14; approval sections re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [link.md](./link.md)
- [deploy.md](./deploy.md)
