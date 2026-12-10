# vercel redirects

Manage project-level redirects that apply to all deployments and environments without requiring a new deployment.

## Signature / Usage

```bash
vercel redirects list
vercel redirects list-versions
vercel redirects add
vercel redirects add /old-path /new-path
vercel redirects add /old-path /new-path --status 301 --case-sensitive --preserve-query-params --name "My redirect"
vercel redirects add /old-path /new-path --yes
vercel redirects add /old /new --status 301
vercel redirects import redirects.json
vercel redirects import redirects.csv --yes
vercel redirects import redirects.csv --force
vercel redirects promote <version-id>
vercel redirects restore <version-id>
vercel redirects remove /old-path
vercel redirects list --query "/old-path"
vercel redirects list --limit 25 --next 2
vercel redirects list --redirects-version ver_abc123
vercel redirects list --staging
```

## Options / Props

### list

| Name | Description |
|------|-------------|
| `--next <CURSOR>` | Show the next page, using the cursor the CLI prints with the previous page |
| `--limit <NUMBER>` | Redirects per page (default: 50) |
| `-q, --query <TEXT>` | Search by source or destination |
| `--staging` | List redirects from the staging version |
| `--redirects-version <VERSION_ID>` | List redirects from a specific version ID |

### add

| Name | Description |
|------|-------------|
| `--case-sensitive` | Make redirect case-sensitive |
| `--name <NAME>` | Version name for this redirect (max 256 chars) |
| `--preserve-query-params` | Preserve query parameters when redirecting |
| `--status <CODE>` | HTTP status code: 301, 302, 307, or 308 |
| `-y, --yes` | Skip prompts and use defaults |

### import

| Name | Description |
|------|-------------|
| `--force` | Replace all existing redirects |
| `-y, --yes` | Skip confirmation prompt |

### remove / promote / restore

Each subcommand uses the linked project unless the global `--project` option is passed with a project name or ID.

| Name | Description |
|------|-------------|
| `-y, --yes` | Skip confirmation prompt (docs page). For `remove` and `restore`, deprecated as of vercel@68.9.0 in favor of `--confirm-name <PROJECT>` (see Notes) |
| `--confirm-name <PROJECT>` | vercel@68.9.0 (`remove`, `restore`): approval that names the project |
| `--effects-digest <DIGEST>` | vercel@68.9.0 (`remove`, `restore`): digest from the preview, which agents must pass together with `--confirm-name` |

## Notes

- Subcommands: `list`, `list-versions`, `add`, `import`, `remove`, `promote <version-id>`, `restore <version-id>`
- `import` accepts a CSV or JSON file. CSV header: `source,destination,statusCode,caseSensitive,preserveQueryParams`; JSON is an array of objects with the same keys (`statusCode` is a number, the other two are booleans)
- `upload` and `--overwrite` (older names) and the `--page` / `--per-page` / `-s, --search` / `--version` list flags are not in the current official page; use `import` / `--force` / `--next` / `--limit` / `-q, --query` / `--redirects-version`
- Changes take effect immediately after being created and promoted to production; no new deployment needed
- Redirects can also be defined in `vercel.json`
- `list-versions` lists all versions of redirects for the current project. `promote <version-id>` promotes a staged redirects version to production; `restore <version-id>` restores a previous redirects version
- Release notes (vercel@68.9.0): `vercel redirects remove` and `vercel redirects restore` now take an approval that names the project, `--confirm-name <PROJECT>`, in place of `--yes`. A redirect's source and destination are free text, so the approval names the project and an effects digest ties it to what the preview showed: the redirect being removed, or the version being restored, the live version it replaces, and its changes. Agents can no longer remove or restore with `--yes`. Without `--confirm-name` and `--effects-digest` they get `confirmation_required` (exit 2), with the preview in `data.effects` and the command to run once the user approves. A digest that no longer matches gets `effects_changed` (exit 1) and nothing changes. People and scripts keep today's exit codes, the `action_required` JSON with exit 1 without an approval, and piped answers, and `--yes` still works for them with a deprecation warning until the next major. With `--yes` in non-interactive mode, the remove result now has a `warnings` entry for the deprecation
- Release notes (vercel@68.9.0), other changes to `remove`: it looks for the redirect across every page of results, so a redirect past the first 50 is no longer reported as not found, and a page that fails stops the command before it asks. It checks for other staged changes after the approval, not before. After removing, it still offers people to promote when this is the only staged change, but never offers it to an agent. A person who answers yes isn't asked to confirm again
- Release notes (vercel@68.9.0), other changes to `restore`: it picks a version by exact ID before trying names; for agents, it refuses a version whose ID isn't safe to put in a command. It reads every page of the version's changes, and counts edited redirects too, so "Makes N changes" and the digest cover the whole restore (before, it read only the first 100 rows of the diff); if a page can't be read, it stops before asking and restores nothing
- Release notes (vercel@68.9.0): the suggested commands when an argument is missing no longer add `--yes`. Redirect sources, destinations and version names from the API are shown as remote text
- Source: https://vercel.com/docs/cli/redirects (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [routes.md](./routes.md)
