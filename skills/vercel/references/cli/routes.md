# vercel routes

Manage project-level routing rules (rewrites, redirects, header transforms) that apply to all deployments. Changes are staged until published.

## Signature / Usage

```bash
vercel routes list
vercel routes add --ai "Rewrite /api/* to https://backend.internal/*" --yes
vercel routes add "API Proxy" \
  --src "/api/:path*" --src-syntax path-to-regexp \
  --action rewrite --dest "https://api.example.com/:path*" --yes
vercel routes update "API Proxy" --dest "https://new-api.example.com/:path*"
vercel routes remove "Old Route" --confirm-name abc123
vercel routes publish --yes
vercel routes list --diff
vercel routes list-versions --limit 50
vercel routes inspect "API Proxy" --diff
vercel routes enable "API Proxy"
vercel routes disable "API Proxy"
vercel routes restore version-id --confirm-name my-app --effects-digest "$EFFECTS_DIGEST"
vercel routes move "API Proxy" --position 3
vercel routes export --output ts
vercel routes list --type rewrite --query "api"
vercel routes discard-staging
vercel routes list --query "api"
vercel routes list --production
vercel routes list --expand
vercel routes inspect "API Proxy"
vercel routes inspect abc123
vercel routes add
vercel routes add "Old Blog" \
  --src "/blog" --src-syntax equals \
  --action redirect --dest "/articles" --status 301 --yes
vercel routes add "CORS" \
  --src "^/api/.*$" \
  --set-response-header "Access-Control-Allow-Origin=*" \
  --set-response-header "Access-Control-Allow-Methods=GET,POST,PUT,DELETE" --yes
vercel routes add "Block Admin" \
  --src "^/admin/.*$" \
  --action set-status --status 403 --yes
vercel routes add "Auth Required" \
  --src "/protected/:path*" --src-syntax path-to-regexp \
  --action redirect --dest "/login" --status 307 \
  --missing "cookie:session" --yes
vercel routes update "API Proxy"
vercel routes update "API Proxy" --ai "Add a Cache-Control header set to no-store"
vercel routes update "Old Route" --action redirect --dest "/new" --status 301
vercel routes update "My Route" \
  --set-response-header "Cache-Control=public, max-age=3600"
vercel routes update "My Route" --clear-conditions --has "header:Authorization"
vercel routes remove "Route A" "Route B"
vercel routes move "Catch All" --first
vercel routes move "API Proxy" --position after:route-id-123
vercel routes move "API Proxy"
vercel routes export
vercel routes export "API Proxy"
vercel routes export > routes.json
vercel routes publish
vercel routes restore version-id
vercel routes discard-staging --confirm-name my-app --effects-digest "$EFFECTS_DIGEST"
```

## Options / Props

### list

| Name | Description |
|------|-------------|
| `-q, --query <TEXT>` | Search by name, description, source, or destination |
| `--type <TYPE>` | Filter by type: `rewrite`, `redirect`, `set_status`, `transform` |
| `--production` | List routes from the live production version |
| `--routes-version <VERSION>` | List routes from a specific version ID (supports prefix matching) |
| `--diff` | Compare staged changes against production; use with `--routes-version` to compare a specific version |
| `--expand` | Show expanded details for each route |

### add / update

| Name | Description |
|------|-------------|
| `--ai <PROMPT>` | Generate/modify route from natural language |
| `--src <PATTERN>` | Path pattern to match |
| `--src-syntax <SYNTAX>` | Pattern syntax: `regex` (default), `path-to-regexp`, `equals` |
| `--action <TYPE>` | Action: `rewrite`, `redirect`, `set-status` |
| `--dest <URL>` | Destination URL for rewrite or redirect |
| `--status <CODE>` | HTTP status code (301, 302, 303, 307, 308 for redirects, or any valid code for set-status) |
| `--has <CONDITION>` | Condition that must match (repeatable): `type:key`, `type:key:value`, `type:key:op=value` |
| `--missing <CONDITION>` | Condition that must NOT match (repeatable) |
| `--set-response-header <KEY=VALUE>` | Set response header (repeatable) |
| `--append-response-header <KEY=VALUE>` | Append to response header (repeatable) |
| `--delete-response-header <KEY>` | Delete response header (repeatable) |
| `--set-request-header <KEY=VALUE>` | Set request header (repeatable) |
| `--append-request-header <KEY=VALUE>` | Append to request header (repeatable) |
| `--delete-request-header <KEY>` | Delete request header (repeatable) |
| `--set-request-query <KEY=VALUE>` | Set query parameter (repeatable) |
| `--append-request-query <KEY=VALUE>` | Append to query parameter (repeatable) |
| `--delete-request-query <KEY>` | Delete query parameter (repeatable) |
| `--description <TEXT>` | Route description (max 1024 chars) |
| `--no-enable` | (add) Create the route in a disabled state; enable later with `vercel routes enable` |
| `--name <NAME>` | (update) Change the route name |
| `--no-dest` / `--no-status` | (update) Remove the destination / status code |
| `--clear-conditions` | (update) Remove all conditions |
| `--clear-headers` | (update) Remove all response headers |
| `--clear-transforms` | (update) Remove all request header and query transforms |
| `--position <POSITION>` | Position: `start`, `end`, `before:<id>`, `after:<id>` |
| `-y, --yes` | Skip confirmation |

### move

| Name | Description |
|------|-------------|
| `--position <POSITION>` | Target position: number (1-based), `start`, `end`, `before:<id>`, `after:<id>` |
| `--first` | Move to first position |
| `--last` | Move to last position |
| `--confirm-name <route-id>` | Confirm the route ID |

### list-versions / inspect / restore / remove / publish / discard-staging

| Name | Description |
|------|-------------|
| `list-versions -n, --limit <NUMBER>` | Number of versions to fetch (default: 20, max: 100) |
| `inspect <name-or-id> --diff` | Compare this route's staged changes against production |
| `restore <version-id> --confirm-name <project>` | Restore a previous version to production; takes effect immediately |
| `remove <name-or-id...> --confirm-name <route-id>` | Remove routes; repeat `--confirm-name` for each route |
| `publish -y, --yes` | Skip the confirmation prompt |
| `discard-staging --confirm-name <project>` | Discard all staged changes |
| `restore` / `discard-staging --effects-digest <digest>` | Agents must include the digest from the approved preview |

### export

| Name | Description |
|------|-------------|
| `-o, --output <FORMAT>` | Output file format: `json` (default) or `ts` |

## Notes

- Staging workflow: changes are staged → review with `vercel routes list --diff` → `vercel routes publish`
- `vercel routes discard-staging` cancels staged changes
- `enable <name-or-id>` re-enables a disabled route; `disable <name-or-id>` keeps the route in configuration but stops it affecting traffic
- `--routes-version` on `list` supports prefix matching; `--action` is required with `--dest` or `--status` (and when switching types on `update`)
- Every subcommand uses the linked project unless the global `--project` option is passed with a project name or ID
- `remove` accepts multiple names or IDs: `vercel routes remove "Route A" "Route B"`; `publish` takes `-y, --yes`, while `remove`, `discard-staging`, `restore` take `--confirm-name` (see the table above)
- Condition operators for `--has` / `--missing`: `eq`, `contains`, `re`, `exists`
- Routes are evaluated in order, so `move` position affects which route matches first
- The earlier subcommand and flag names `edit`, `delete`, `reorder`, `diff`, `-s/--search`, `-f/--filter`, `--version-id`, `--count`, `--format`, `--disabled` are not in the current official page; it documents `update`, `remove`, `move`, `list --diff`, `-q/--query`, `--type`, `--routes-version`, `--limit`, `--output`, `--no-enable`
- Condition types for `--has` / `--missing`: `header`, `cookie`, `query`, `host`
- Can also define routes in source control via `vercel.json` or `vercel.ts`; `vercel routes export` outputs routes in those formats
- Release notes (vercel@68.0.0): `vercel routes remove` and `vercel routes move` now take an approval that names each route by its ID, `--confirm-name <ID>`, in place of `--yes` (`remove` takes it once for each route). Agents can no longer stage these changes with `--yes`. Without `--confirm-name` they get `confirmation_required` (exit 2), with what would be staged in `data.effects` and the command to run once the user approves. People and scripts keep today's prompt, exit codes, JSON and piped answers, and `--yes` still works for them with a deprecation warning until the next major. The offer to promote a staged change to production is now only made in a terminal; without one, `vercel routes enable` and `vercel routes disable` stage the change and no longer exit 1 on the prompt they could not show.
- Release notes (vercel@68.7.0): `vercel routes discard-staging` and `vercel routes restore` now take an approval that names the project, `--confirm-name <PROJECT>`, in place of `--yes`. Before they ask, they show how many staged changes are discarded, or which version replaces the live routing rules and how many changes that makes. Agents can no longer discard or restore with `--yes`. Without `--confirm-name` they get `confirmation_required` (exit 2), with the preview in `data.effects`, a digest in `data.effectsDigest`, and the command to run once the user approves, which also passes the new `--effects-digest`. If the staged changes, or the changes a restore makes or the live version it replaces, differ from the preview by then, the run fails with `effects_changed` (exit 1) and changes nothing. People and scripts keep today's exit codes and piped answers (without an approval in non-interactive mode it is still `confirmation_required` with exit 1, now naming `--confirm-name` instead of `--yes`; answering no still exits 0), and `--yes` still works for them with a deprecation warning on stderr until the next major. The prompts now read "Discard staged routing changes for project my-app?" and "Restore routing version <ID> for project my-app?". After a failed request the suggested retry is `routes discard-staging` or `routes restore <ID>` with the full version ID, without `--yes`; `routes restore` refuses a version whose ID is not safe to put in a command (exit 1). After a person answers yes, both commands read the routing rules again and, if someone staged or published in the meantime, change nothing and exit 1.
- Source: https://vercel.com/docs/cli/routes (fetched 2026-12-10; approval examples and `remove` / `move` / `restore` / `discard-staging` options re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [redirects.md](./redirects.md)
- [firewall.md](./firewall.md)
