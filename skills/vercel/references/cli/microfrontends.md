# vercel microfrontends

Manage Vercel Microfrontends: create groups, add/remove projects, pull configuration for local development. Alias: `vercel mf` (deprecated since Vercel CLI 65.2.0).

## Signature / Usage

```bash
vercel microfrontends create-group
vercel microfrontends create-group --name="My Group" --project=web --project=docs --default-app=web --project-default-route=docs=/docs --yes
vercel microfrontends add-to-group
vercel microfrontends add-to-group --group="My Group" --default-route=/docs
vercel microfrontends remove-from-group
vercel microfrontends remove-from-group --confirm-name my-app
vercel microfrontends delete-group
vercel microfrontends delete-group --group my-group --confirm-name my-group --scope my-team
vercel microfrontends inspect-group
vercel microfrontends inspect-group --group="My Group" --json
vercel microfrontends inspect-group --group="My Group" --config-file-name=microfrontends.jsonc --json
vercel microfrontends pull
vercel microfrontends pull --deployment dpl_123xyz
```

## Options / Props

### create-group

| Name | Description |
|------|-------------|
| `--name` | Name of the microfrontends group |
| `--project` | Project name to include (repeatable) |
| `--default-app` | Project name for the default application |
| `--default-route` | Default route for the default application |
| `--project-default-route` | Default route for a non-default project: `<project>=<route>` (repeatable) |
| `-y, --yes` | Skip creation confirmation |

### add-to-group

| Name | Description |
|------|-------------|
| `--group` | Group name to add the current project to |
| `--default-route` | Default route for this project (e.g. `/docs`) |

### remove-from-group

| Name | Description |
|------|-------------|
| `--confirm-name` | Approve the removal by naming the project being removed (Vercel CLI 69.2.0 or newer) |
| `-y, --yes` | Deprecated; still skips prompts for interactive runs and scripts, but does not approve the removal for agents |

### delete-group

| Name | Description |
|------|-------------|
| `--group` | Name or ID of the group to delete |
| `--confirm-name` | Confirm deletion with the group name (group ID if the name contains spaces or symbols) |
| `--effects-digest` | Ties the approval to the group ID in the preview; required for agents |
| `-y, --yes` | Deprecated; agents cannot approve deletion with it |

### inspect-group

| Name | Description |
|------|-------------|
| `--group` | Name, slug, or ID of the group to inspect; required in non-interactive environments |
| `--config-file-name` | Custom config file path/name relative to the default app root (must end with `.json` or `.jsonc`) |
| `--json` | Output the group and project metadata as JSON |

### pull

| Name | Description |
|------|-------------|
| `-y, --yes` | Skip confirmation when linking is required |
| `--deployment` | Deployment ID to pull configuration from |

## Notes

- `create-group` creates the group in the current team; if the current scope is not a team it exits with an error. Subcommands are interactive when options are omitted
- To set the default application use `create-group --default-app` or the dashboard (`add-to-group` adds a child application)
- `delete-group` deletes the group and all its settings and is not reversible
- Renamed since the previous fetch: `--format=json` / `-F` is now `--json` (`inspect-group`), and `--dpl` is now `--deployment` (`pull`); the old names are not mentioned on the current official page (not confirmed to still work)
- Release notes (vercel@69.2.0): `delete-group` and `remove-from-group` take `--confirm-name` in place of `--yes`; agents without it get `confirmation_required` (exit `2`). An agent selects the group with `--group`, runs `remove-from-group` in a linked directory, and names the team for `delete-group` without a terminal.
- Source: https://vercel.com/docs/cli/microfrontends (fetched 2026-12-10; `remove-from-group` and `delete-group` sections re-checked 2026-12-24)
- Default application cannot be removed from a group via CLI; use the dashboard or `delete-group`
- `pull` requires Vercel CLI 44.2.2 or newer; the `--deployment` option requires Vercel CLI 65.0.0 or newer
- The `vercel mf` alias still works but prints a deprecation warning that names `vercel microfrontends`
- `remove-from-group` removes the current project from its group; `inspect-group` is useful for setup automation and scripts, and in non-interactive environments `--group` must be passed
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [link.md](./link.md)
- [deploy.md](./deploy.md)
