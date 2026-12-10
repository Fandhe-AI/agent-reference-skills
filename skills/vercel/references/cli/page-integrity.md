# vercel page-integrity

Manage Page Integrity for a project from the terminal. Page Integrity records the scripts, security headers, and outgoing connections your pages load, notifies you when they change, and can block new or changed ones until you approve them. It requires a Priority project.

## Signature / Usage

```bash
# Show Page Integrity status for the linked project
vercel page-integrity

# Start monitoring everything under /checkout
vercel page-integrity enable --path "/checkout/:path*"
```

```bash
# Show status for a specific project as JSON
vercel page-integrity status --project storefront --json

# Monitor exact pages
vercel page-integrity enable --exact /checkout --exact /cart

# Monitor paths that match a regular expression
vercel page-integrity enable --regex '^/(checkout|cart)(/.*)?$'

# Turn off Page Integrity for the linked project
vercel page-integrity disable

# Turn it off for a specific project without a prompt
vercel page-integrity disable --project storefront --yes

# List scripts for the linked project
vercel page-integrity scripts list

# Include auto-approved scripts
vercel page-integrity scripts list --all

# Inspect a script by the URL that list prints
vercel page-integrity scripts inspect https://js.stripe.com/v3/

# Inspect a header by name (case-insensitive)
vercel page-integrity headers inspect content-security-policy

# Inspect a connection
vercel page-integrity connections inspect https://api.example.com/v1/events
```

## Options / Props

| Subcommand | Aliases | Description |
|------------|---------|-------------|
| `status` | None | Show monitoring, blocking, and what needs review. Default subcommand |
| `enable` | None | Start monitoring paths in report-only mode |
| `disable` | None | Stop monitoring and turn off blocking |
| `scripts` | `script` | List and inspect the scripts your pages load |
| `headers` | `header` | List and inspect the security headers your pages return |
| `connections` | `connection` | List and inspect the outgoing connections your pages make |

Every subcommand accepts `-p, --project` (project other than the linked one) and `--json`.

### enable

| Option | Description |
|--------|-------------|
| `--path <PATTERN>` | Path pattern to monitor, such as `/checkout/:path*`. Repeatable |
| `--exact <PATH>` | Exact path to monitor. Repeatable |
| `--regex <REGEX>` | Regular expression for paths to monitor. Repeatable |
| `-y, --yes` | Reuse the saved paths without asking |
| `-p, --project` | Project name or ID. Defaults to the linked project |
| `--json` | Print the result as JSON |

### disable

| Option | Description |
|--------|-------------|
| `-y, --yes` | Skip the confirmation prompt |
| `-p, --project` | Project name or ID. Defaults to the linked project |
| `--json` | Print the result as JSON |

### list (scripts, headers, connections)

| Option | Description |
|--------|-------------|
| `-n, --limit` | Results per page. Default 20, maximum 100 |
| `--next <CURSOR>` | Next page, using the cursor from the previous output |
| `-a, --all` | Include auto-approved entries (`scripts` and `connections` only) |
| `-p, --project` | Project name or ID. Defaults to the linked project |
| `--json` | Print the result as JSON |

`inspect` accepts `-p, --project` and `--json`.

## Notes

- `enable` starts in report-only mode: Vercel records and alerts on changes but blocks nothing. To block unapproved scripts, enable blocking from the dashboard (https://vercel.com/docs/vercel-firewall/page-integrity#enabling-blocking).
- The first time you enable monitoring on a project, pass at least one path. Disabling keeps the paths, recorded entries, and approvals; `vercel page-integrity enable` without path options turns monitoring back on for the saved paths after a confirmation prompt. In a script or other non-interactive terminal, `--yes` is required to reuse saved paths.
- `enable` does not change the paths of an already monitored project: if monitoring is on and you pass different paths, it fails without changing anything. On a project that is not a Priority project, it fails and suggests `vercel project priority enable`.
- Disabling monitoring also turns off blocking.
- `scripts list` and `connections list` hide auto-approved entries unless `--all` is passed. For `headers list`, `--limit` counts header groups; each value and status prints as a separate row.
- Release notes (vercel@68.1.0): the `vercel project priority` group is deprecated (`enable` no longer buys anything and names the buy command); the new commands are `vercel project buy priority <name>` and `vercel project cancel priority <name>`. The docs page above still names `vercel project priority enable` for upgrading to Priority.
- Source: https://vercel.com/docs/cli/page-integrity (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [project.md](./project.md)
- [firewall.md](./firewall.md)
