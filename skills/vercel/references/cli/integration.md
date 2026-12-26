# vercel integration

Manage marketplace integrations: provision resources, discover integrations, manage installations, and control individual resources.

## Signature / Usage

```bash
vercel integration add neon
vercel integration add acme/acme-redis --name my-db --billing-plan pro
vercel integration list
vercel integration accept-terms neon
vercel integration installations
vercel integration categories
vercel integration discover postgres --category storage
vercel integration update neon --projects all
vercel integration guide neon --framework nextjs
vercel integration balance neon
vercel integration open neon my-database
vercel integration remove neon --confirm-name neon --json
vercel integration resource secrets rotate my-database --delay-old-secrets-expiration 1h
vercel integration resource connect my-database my-project
vercel integration resource disconnect my-database my-project --confirm-name my-database --json
vercel integration resource delete my-cache --confirm-name my-cache --scope my-team --json
vercel integration resource create-threshold my-database 50 100 2000 --yes
vercel integration resource claim my-stripe-sandbox
vercel integration resource inspect my-database --json
vercel integration resource token acme-database/my-database
vercel integration resource token acme-database/my-database --role readonly
vercel integration resource token acme-database/my-database --claims branch=feature-1
vercel integration resource token acme-database/my-database --project my-project
vercel integration resource token acme-database/my-database --json
vercel integration list --scope my-team
vercel integration add neon --environment staging
```

## Options / Props

### integration add

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--name` | | Custom resource name (auto-generated if omitted) |
| `--meta` | | Metadata as `KEY=VALUE` (repeatable) |
| `--billing-plan` | | Billing plan ID to use for the resource |
| `--environment` | `-e` | Environments to connect: `production`, `preview`, `development`, or a Custom Environment slug or ID from the linked project (repeatable, default: all three built-in) |
| `--prefix` | | Prefix for env var names: starts with an uppercase letter; uppercase letters, digits, and single underscores. A trailing underscore is removed because the API adds the separator (`--prefix NEON2` creates `NEON2_DATABASE_URL`) |
| `--credential-types` | | Credential types, such as `static,oidc` (comma-separated or repeated) |
| `--json` | | Output as JSON |
| `--no-connect` | | Skip connecting to the current project (also skips env pull) |
| `--no-env-pull` | | Skip running `vercel env pull` after provisioning |
| `--installation` | | Installation ID when multiple installations exist for the same integration |
| `--claim`, `--no-claim` | | `--claim` claims a sandbox resource immediately after provisioning; `--no-claim` skips the claim offer and prints a hint. With neither, in a terminal without `--json`, it asks |

### integration accept-terms

Argument: `<integration>` (slug or ID).

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--yes` | `-y` | Accept the terms without a confirmation prompt; only supported for the `neon` integration |
| `--json` | | Output as JSON |

### integration list (alias: `ls`)

Argument: `[project]` (project name; uses the linked project if omitted).

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--integration` | | Filter resources to a specific integration |
| `--all` | `-a` | List all resources regardless of project; cannot be used with `[project]` |
| `--json` | | Output as JSON |

### integration installations (alias: `installation`)

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--integration` | | Limit to installations of this integration (slug or ID) |
| `--json` | | Output as JSON |

### integration discover / categories

`discover [query]` filters by substring against integration slug, product slug, name, or description.

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--category` (discover) | | Filter by category; repeatable (matches any), e.g. `--category storage --category ai`; valid values from `vercel integration categories` |
| `--json` | | Output as JSON |

### integration guide

Argument: `<integration-name>` or `<integration>/<product>`.

| Name | Description |
|------|-------------|
| `--framework` | Select a framework guide without prompts (e.g. `nextjs`, `remix`, `astro`, `nuxtjs`, `sveltekit`) |

### integration balance / open

`balance <integration-name>` shows balances and thresholds (including prepayment). `open <integration-name> [resource-name]` opens the provider dashboard via SSO.

| Name | Description |
|------|-------------|
| `--json` | `balance`: output as JSON. `open`: output the SSO link as JSON |

### integration update

Argument: `<integration>` (slug or ID).

| Name | Description |
|------|-------------|
| `--billing-plan` | Billing plan ID for integrations with installation-level billing plans |
| `--authorization` | Billing authorization ID when the platform requires it for plan changes |
| `--projects` | Project ID allowed to use this installation; `all` for all projects; repeatable |
| `--installation` | Configuration ID when multiple installations exist for this integration |
| `--json` | Output as JSON |

### integration remove

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--installation` | | Select an installation by ID if the team has more than one |
| `--confirm-name` | | Confirm removal with the integration slug |
| `--yes` | `-y` | Deprecated; agents must use `--confirm-name` |
| `--json` | | Output as JSON |

### integration resource connect / disconnect

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--environment` | `-e` | Environments to connect (repeatable; also accepts a Custom Environment slug or ID from the target project); `connect` only |
| `--prefix` | | Env var name prefix (`connect` only) |
| `--all` | | Disconnect all projects from the resource (`disconnect` only) |
| `--yes` | `-y` | Skip confirmation prompt; `--json` on `connect` requires `--yes`. Deprecated on `disconnect` |
| `--confirm-name` | | `disconnect`: confirm with the resource name |
| `--effects-digest` | | `disconnect`: with `--all`, limit approval to the projects in the preview; required for agents using `--all` |
| `--json` | | Output as JSON |

### integration resource delete (alias: `rm`)

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--disconnect-all` | | Disconnect all projects from the resource before deletion |
| `--confirm-name` | | Confirm deletion with the resource name (its ID if the name contains spaces or symbols) |
| `--effects-digest` | | With `--disconnect-all`, limit approval to the projects in the preview; required for agents using `--disconnect-all` |
| `--yes` | `-y` | Deprecated; agents cannot approve deletion with it |
| `--json` | | Output as JSON |

### integration resource create-threshold

Arguments: `<resource-name> <minimum> <spend> <limit>` (dollar amounts, decimals supported). Option: `--yes` / `-y` skips the confirmation prompt.

### integration resource claim

Argument: `[resource-name]`.

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--yes` | `-y` | With exactly one sandbox resource and no name, skip the confirmation prompt; does not affect the multi-resource picker |
| `--no-wait` | | Print the claim URL and exit without opening the browser or polling |
| `--json` | | Output as JSON |

### integration resource token

Argument: `<resource>` — a resource ID, `<product-alias>/<resource-name>`, or `<product-alias>/<provider-resource-id>`. Private Beta, available to all plans.

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--role` | | One of the roles the resource defines; defaults to the resource's default role |
| `--claims <KEY=VALUE>` | | A claim to set on the token, if the resource's provider lets you; repeat it to set more than one. Can't be used with `--project` |
| `--project` | `-p` | Get the token that this project's Development environment receives, instead of a token as you (project name or ID; the resource must be connected to that environment) |
| `--json` | | Output `token`, `tokenType`, `expiresIn` (seconds until it expires), and `expiresAt` (milliseconds since the epoch) |

### integration resource secrets rotate

Argument: `<resource>`. Replaces the resource's credentials.

| Name | Description |
|------|-------------|
| `--credential-types <TYPES>` | Credential types (comma-separated or repeated) |
| `--delay-old-secrets-expiration <DURATION>` | Keep old secrets valid for a whole number of hours; default `1h` or the provider's maximum if shorter; `0` expires them immediately |
| `--message <MESSAGE>` | Reason for the rotation |
| `--confirm-name <NAME>` | Confirm the resource name (required from agents; `--yes` is rejected) |
| `--json` | Print the result as JSON |

### integration resource inspect

Argument: `<resource-name>`. Option: `--json` (output as JSON).

## Notes

- `vercel install` and `vercel i` are aliases for `vercel integration add`
- `<integration-name>` is the integration's URL slug (e.g. `neon` for `https://vercel.com/marketplace/neon`); multi-product integrations use slash syntax `integration/product` (e.g. `aws/aws-dynamodb`)
- `vercel integration-resource <subcommand>` and `vc ir <subcommand>` are backward-compatible aliases (not mentioned on the current official page; not confirmed)
- Renamed since the previous fetch (2026-10-16): `--format` / `-F json` is now `--json`; `--metadata` is `--meta`; `--plan` is `--billing-plan`; `--installation-id` is `--installation`; `--authorization-id` is `--authorization`; `integration resource remove` is `integration resource delete` (alias `rm`). The shorthands `-n`, `-m`, `-p`, `-i`, `-c` are not listed on the current page. Whether the old names still work is not confirmed in official docs
- `integration list` in a directory with no linked project lists every resource in the team (for example `vercel integration list --scope my-team`); with a linked project it lists that project's resources. Unclaimed sandbox resources also show a hint below the table with how many can be claimed (see `claim`)
- `integration resource token <resource>` prints only a short-lived access token (expires after 15 minutes) that tools and scripts can use as, for example, a database password instead of a long-lived secret. By default it gets a token as you (works for resources not connected to any project; you need to view the resource's secrets in the Vercel dashboard, and locked resources also need permission to unlock them); as yourself you can get up to 5 tokens for the same resource, and 20 in total, every 5 minutes, so reuse a token while it's valid. Vercel may ask you to authenticate again (for example when your login is more than a day old): a terminal prompts for login; in non-interactive mode run `vercel login` and rerun. Not every marketplace integration supports access tokens; otherwise get connection details with `vercel env pull`
- Release notes (vercel@68.7.0): `vercel integration resource token <resource>` prints a short-lived access token for a marketplace resource; `--project <project>` mints the token that project's Development environment receives, and `--role` picks one of the roles the resource defines
- Release notes (vercel@66.0.0): `vercel integration list` lists every Marketplace resource in the team when it runs in a directory with no linked project, for example `vercel integration list --scope my-team`; before, it failed with `No project linked` unless you passed `--all` or a project name
- Removing an integration requires deleting all its resources first (`integration resource delete`)
- Unclaimed sandbox resources show a yellow `[SANDBOX]` tag in the Status column of `vercel integration list`; with `--json` each sandbox resource has `claim_status: "sandbox"`
- `accept-terms` accepts an integration's legal terms and installs it on the team without provisioning a resource; requires an interactive terminal and human confirmation (only `neon` accepts `--yes`) and does not replace integrations that require a browser flow or device attestation
- `update` changes the billing plan or the set of projects with access; it does not handle install, remove or connect flows (use `add`, `remove`, `integration resource` / `env pull`)
- Post-provisioning behavior of `add`: prints a dashboard link to the resource, connects it to the linked project (unless `--no-connect`), then runs `vercel env pull` (unless `--no-env-pull` or `--no-connect`)
- `connect` fails with an error naming the variable, project, and environments if an env var name already exists; use `--prefix` or `vercel env remove`
- `disconnect` exits with code 1 if the project is not connected to the resource
- With `disconnect --all` or `delete --disconnect-all`, review the projects in `data.effects` before approving the suggested command. If the connected projects change, the CLI returns `effects_changed` and disconnects (and deletes) nothing
- `create-threshold` sets auto-recharge for a prepaid resource (applies to all resources of an installation with installation-level billing). Rules: amounts non-negative, `minimum <= spend`, `minimum <= limit`, `limit >= spend`, and `spend` within the billing plan's allowed range
- `claim` with no name: 0 sandbox resources prints a message and exits 0; 1 prompts for confirmation; 2 or more shows a picker. It polls up to five minutes; Ctrl-C exits with code 130
- Release notes (vercel@69.1.0): `vercel integration add` and `vercel install` take `--credential-types` (`static`, `oidc`, or both) for integrations that offer the choice; `vercel integration resource secrets rotate <resource>` rotates a resource's secrets, and `resource inspect` shows its credential types and pending changes.
- Release notes (vercel@69.8.0): `resource token` no longer accepts a name or provider resource ID without a product alias, because they can repeat across products. This supersedes the earlier forms: a bare name or ID (68.7.0, when the command was added) and a bare provider resource ID (69.6.0).
- Release notes (vercel@69.5.0): `vercel integration` and `vercel integration resource` resolve the linked project's team scope, matching `vercel whoami` and `vercel deploy`.
- Release notes (vercel@69.9.0): `resource token` takes `--claims KEY=VALUE` to set claims on the token, for example to connect to one branch of a database. The resource's provider decides which claims you can set; if you set one it doesn't allow, the command shows the claims you can set. It works only when you get the token as yourself.
- Coding-agent walkthrough: install the `vercel-cli` skill (`vercel setup skills`), have the agent wait for approval of the resource and charges before `add` (e.g. `vercel integration add neon --name calendar-db --environment development --no-env-pull --json`), check `"connected": true`, then `vercel env pull` (`env pull --json` is not supported)
- Source: https://vercel.com/docs/cli/integration (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [install.md](./install.md)
- [env.md](./env.md)
- [project.md](./project.md)
