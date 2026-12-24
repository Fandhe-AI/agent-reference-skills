# vercel list

List recent deployments for the currently-linked Vercel Project. Alias: `vercel ls`.

## Signature / Usage

```bash
vercel list
vercel list [project-name]
vercel list --status READY,BUILDING
vercel list [project-name] --policy errored=6m
vercel list --policy canceled=6m --policy errored=6m --policy preview=6m --policy production=6m
vercel list --meta key1=value1 --meta key2=value2
vercel list --environment production
vercel list --next 1584722256178
vercel list --meta githubCommitSha=de8b89f
vercel list my-app --environment=staging
vercel list --all
vercel list --limit 100
vercel list --json
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--meta` | `-m` | Filter by deployment metadata `KEY=value` (repeatable) |
| `--policy` | `-p` | Show expiration per deployment retention policy `type=duration` (repeatable) |
| `--yes` | | Deprecated, no effect (see Notes) |
| `--status` | `-s` | Filter by status: `BUILDING`, `ERROR`, `INITIALIZING`, `QUEUED`, `READY`, `CANCELED`, `BLOCKED` (comma-separated) |
| `--environment` | | Filter by environment: `production`, `preview`, or custom environment name |
| `--next` | | Pagination cursor (ms timestamp from previous response) |
| `--prod` | | Show only production deployments |
| `--all` | | List deployments across all projects in the current scope, even when the directory is linked |
| `--limit` | | Number of deployments to list; default `20`, maximum `100` |
| `--json` | | Output the list as JSON; when more remain, `pagination.next` holds the cursor for `--next` |

## Notes

- `vercel ls` is the short form of `vercel list`
- When the current directory is not linked to a project, the command lists deployments across all projects in the current scope
- `--prod` is not mentioned on the current official page (not confirmed in official docs); `--environment production` is the documented way to list production deployments
- Release notes (vercel@68.9.0): `--yes` on `vercel list` is deprecated and has no effect. It still works with a warning until the next major. Its old alias `--confirm` gets the same warning, in place of the one that asked for `--yes`. With `--format json`, the warning goes in the result's `warnings`
- When more deployments remain, the output ends with the command for the next page, which passes a cursor to `--next`
- `BLOCKED` = deployments that Vercel blocked from building
- Metadata filtering useful for finding deployments by Git commit SHA; repeat `--meta` for multiple key/value pairs. To see a deployment's meta values, use `GET /deployments/{idOrUrl}` in the REST API
- Release notes (vercel@69.8.0): `vercel list` marks the deployment that production serves with `(Current)`, and `--json` adds `current` to each deployment when listing one project.
- Source: https://vercel.com/docs/cli/list (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [deploy.md](./deploy.md)
- [inspect.md](./inspect.md)
- [remove.md](./remove.md)
