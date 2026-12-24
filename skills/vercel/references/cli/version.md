# vercel version

See which copy of Vercel CLI your shell runs, how it was installed, and whether automatic updates are on; list and switch releases. To print only the version number, use `vercel --version`.

## Signature / Usage

```bash
vercel version --json
vercel version list --json
```

```bash
vercel version use latest
```

```bash
vercel version deploy-without-command status --json
```

## Options / Props

| Command | Description |
| --- | --- |
| `vercel version` | Show the active version, runtime, and update settings (`--json` for structured output) |
| `vercel version list` / `ls` | Show up to 20 releases (`--json` for the full list and current version) |
| `vercel version installed` | List the versions the standalone installer keeps on your machine |
| `vercel version use <version>` | Install and activate a release by version number or `latest`. Requires the standalone installer |
| `vercel version update` | Install the latest release with the standalone installer; for other installation methods use `vercel upgrade` |
| `vercel version check` | Check for native CLI updates in the background |
| `vercel version autoupdate [action]` | `enable` or `disable` automatic updates; the default action is `status` |
| `vercel version deploy-without-command [action]` | Whether bare `vercel` deploys without asking (`enable`) or shows help (`disable`); default `status`; all accept `--json` |

## Notes

- `use` and `update` require the standalone installer (see overview.md)
- If no preference is saved, `deploy-without-command status --json` reports `deployWithoutCommand` as `null`
- Global options: `--cwd`, `--debug`, `--global-config`, `--help`, `--local-config`, `--no-color`, `--no-retry`, `--non-interactive`, `--scope`, `--token`, `--version`
- Release notes (vercel@69.5.0): agents can read the cached update status with `vercel version --json`
- Source: https://vercel.com/docs/cli/version (fetched 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [upgrade.md](./upgrade.md)
- [overview.md](./overview.md)
