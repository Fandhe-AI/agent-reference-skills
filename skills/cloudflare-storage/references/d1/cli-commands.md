---
source: https://developers.cloudflare.com/d1/cli-commands/
---

# D1 CLI commands

D1 commands in the Cloudflare CLI (`cf d1 ...`) and Wrangler (`wrangler d1 ...`). General Wrangler usage and configuration belong to the cloudflare-wrangler skill.

## Signature / Usage

### Cloudflare CLI (`cf`)

Unlike Wrangler, `cf d1` commands identify databases by their UUID (returned by `cf d1 create` or `cf d1 list`) rather than by name or binding, and operate on your remote Cloudflare database by default. Pass `--local` where supported (such as `cf d1 raw` and `cf d1 migrations`) to target local development state instead. `cf d1` does not yet include dedicated bulk `export` or `import` commands; use Wrangler (`wrangler d1 export` / `execute --file`) or the D1 REST API import and export guide.

```sh
cf d1 create [options]
cf d1 delete <database-id>
cf d1 edit <database-id> [options]
cf d1 get <database-id> [options]
cf d1 insights databases [options]
cf d1 insights queries [options]
cf d1 insights recommendations [options]
cf d1 insights settings get
cf d1 insights settings update [options]
cf d1 list [options]
cf d1 migrations apply <database>
cf d1 migrations create <message>
cf d1 migrations list <database>
cf d1 query <database-id> [options]
cf d1 raw <database-id> [options]
cf d1 time-travel get-bookmark <database-id> [options]
cf d1 time-travel restore <database-id> [options]
cf d1 undelete <database-id> [options]
```

Examples from the official pages:

```sh
cf d1 get <DATABASE_ID> --fields version
cf d1 query <DATABASE_ID> --sql "SELECT * FROM Customers"
cf d1 time-travel get-bookmark <DATABASE_ID>
cf d1 time-travel restore <DATABASE_ID> --bookmark <BOOKMARK>
```

### Wrangler

```sh
npx wrangler d1 create <NAME>
npx wrangler d1 info <NAME>
npx wrangler d1 list
npx wrangler d1 delete <NAME>
npx wrangler d1 execute <DATABASE>
npx wrangler d1 export <NAME>
npx wrangler d1 time-travel info <DATABASE>
npx wrangler d1 time-travel restore <DATABASE>
npx wrangler d1 migrations create <DATABASE> <MESSAGE>
npx wrangler d1 migrations list <DATABASE>
npx wrangler d1 migrations apply <DATABASE>
npx wrangler d1 insights <NAME>
```

## Options / Props

### `cf` commands and flags

All `cf` commands also accept `--dry-run` (validate and show what would happen without executing); commands that take a request body accept `--body` (raw JSON). Full per-flag descriptions: https://developers.cloudflare.com/d1/cli-commands/

| Command | Flags |
|---------|-------|
| `cf d1 create` | `--jurisdiction`, `--name` (required), `--primary-location-hint`, `--read-replication-mode` |
| `cf d1 delete <database-id>` | `--force` |
| `cf d1 edit <database-id>` | `--read-replication-mode` |
| `cf d1 get <database-id>` | `--fields` |
| `cf d1 insights databases` | `--order-by`, `--database-name`, `--exact`, `--since`, `--until`, `--limit` |
| `cf d1 insights queries` | `--order-by`, `--database-id`, `--since`, `--until`, `--limit` |
| `cf d1 insights recommendations` | `--database-id`, `--limit`, `--cursor` |
| `cf d1 insights settings get` | none |
| `cf d1 insights settings update` | `--ai-enabled` (required) |
| `cf d1 list` | `--name`, `--page`, `--per-page`, `--fields` |
| `cf d1 migrations apply <database>` | `--dir`, `--pattern`, `--table` |
| `cf d1 migrations create <message>` | `--dir`, `--pattern` |
| `cf d1 migrations list <database>` | `--dir`, `--pattern`, `--table` |
| `cf d1 query <database-id>` | `--params`, `--sql`, `--batch` |
| `cf d1 raw <database-id>` | `--params`, `--sql`, `--batch` |
| `cf d1 time-travel get-bookmark <database-id>` | `--timestamp` |
| `cf d1 time-travel restore <database-id>` | `--bookmark`, `--timestamp`, `--force` |
| `cf d1 undelete <database-id>` | `--new-name`, `--force` |

### Wrangler commands

### `d1 create`

Creates a new D1 database and provides the binding and UUID for your config file. Acts on remote D1 databases.

| Name | Type | Description |
|------|------|-------------|
| `<NAME>` | string, required | The name of the new D1 database |
| `--location` | string | A hint for the primary location of the new DB. Options: `weur` Western Europe, `eeur` Eastern Europe, `apac` Asia Pacific, `oc` Oceania, `wnam` Western North America, `enam` Eastern North America |
| `--jurisdiction` | string | Restrict the database to run and store data within a jurisdiction. If set, the location hint is ignored. Options: `eu` European Union, `fedramp` FedRAMP-compliant data centers, `us` United States |
| `--use-remote` | boolean | Use a remote binding when adding the newly created resource to your config |
| `--update-config` | boolean | Automatically update your config file with the newly added resource |
| `--binding` | string | The binding name of this resource in your Worker |

### `d1 info`

Get information about a D1 database, including the current database size and state. Acts on remote D1 databases.

| Name | Type | Description |
|------|------|-------------|
| `<NAME>` | string, required | The name of the DB |
| `--json` | boolean (default false) | Return output as JSON |

### `d1 list`

List all D1 databases in your account. Acts on remote D1 databases.

| Name | Type | Description |
|------|------|-------------|
| `--json` | boolean (default false) | Return output as JSON |

### `d1 delete`

Delete a D1 database. Acts on remote D1 databases.

| Name | Type | Description |
|------|------|-------------|
| `<NAME>` | string, required | The name or binding of the DB |
| `--skip-confirmation` (alias `--y`) | boolean (default false) | Skip confirmation |

### `d1 execute`

Execute a command or SQL file. You must provide either `--command` or `--file`.

| Name | Type | Description |
|------|------|-------------|
| `<DATABASE>` | string, required | The name or binding of the DB |
| `--command` | string | The SQL query you wish to execute, or multiple queries separated by ';' |
| `--file` | string | A .sql file to ingest |
| `--yes` (alias `--y`) | boolean | Answer "yes" to any prompts |
| `--local` | boolean | Execute against a local DB for use with `wrangler dev` |
| `--remote` | boolean | Execute against a remote D1 database for use with remote bindings or your deployed Worker |
| `--persist-to` | string | Directory to use for local persistence (for use with `--local`) |
| `--json` | boolean (default false) | Return output as JSON |
| `--preview` | boolean (default false) | Execute against a preview D1 database |

### `d1 export`

Export the contents or schema of your database as a .sql file.

| Name | Type | Description |
|------|------|-------------|
| `<NAME>` | string, required | The name of the D1 database to export |
| `--local` | boolean | Export from your local DB you use with `wrangler dev` |
| `--remote` | boolean | Export from a remote D1 database |
| `--skip-confirmation` (alias `--y`) | boolean (default false) | Skip confirmation |
| `--output` | string, required | Path to the SQL file for your export |
| `--table` | string | Which tables to include in export |
| `--no-schema` | boolean | Only output table contents, not the DB schema |
| `--no-data` | boolean | Only output table schema, not the contents |
| `--compatibility` | string | Dump format. `sqlite3_cli_only` matches the output of the sqlite3 .dump command, including virtual tables, but cannot be imported into D1 |

### `d1 time-travel info`

Retrieve information about a database at a specific point-in-time. Acts on remote D1 databases.

| Name | Type | Description |
|------|------|-------------|
| `<DATABASE>` | string, required | The name or binding of the DB |
| `--timestamp` | string | A Unix (seconds from epoch) or RFC3339 timestamp (e.g. 2023-07-13T08:46:42.228Z) to retrieve a bookmark for |
| `--json` | boolean (default false) | Return output as JSON |

### `d1 time-travel restore`

Restore a database back to a specific point-in-time. Acts on remote D1 databases.

| Name | Type | Description |
|------|------|-------------|
| `<DATABASE>` | string, required | The name or binding of the DB |
| `--bookmark` | string | Bookmark to use for time travel |
| `--timestamp` | string | A Unix or RFC3339 timestamp to retrieve a bookmark for (within the last 30 days) |
| `--json` | boolean (default false) | Return output as JSON |

### `d1 migrations create`

Generates a new versioned file inside the `migrations` folder, e.g. `0000_create_user_table.sql`.

| Name | Type | Description |
|------|------|-------------|
| `<DATABASE>` | string, required | The name or binding of the DB |
| `<MESSAGE>` | string, required | The Migration message |

### `d1 migrations list`

View a list of unapplied migration files.

| Name | Type | Description |
|------|------|-------------|
| `<DATABASE>` | string, required | The name or binding of the DB |
| `--local` | boolean | Check migrations against a local DB for use with `wrangler dev` |
| `--remote` | boolean | Check migrations against a remote DB for use with `wrangler dev --remote` |
| `--preview` | boolean (default false) | Check migrations against a preview D1 DB |
| `--persist-to` | string | Directory for local persistence (must use `--local`) |

### `d1 migrations apply`

Apply any unapplied D1 migrations. Prompts for confirmation; after applying, a backup is captured. In CI/CD or other non-interactive environments the confirmation is skipped but the backup is still captured. If a migration errors, it is rolled back and the previous successful migration remains applied.

| Name | Type | Description |
|------|------|-------------|
| `<DATABASE>` | string, required | The name or binding of the DB |
| `--local` | boolean | Execute against a local DB for use with `wrangler dev` |
| `--remote` | boolean | Execute against a remote DB for use with `wrangler dev --remote` |
| `--preview` | boolean (default false) | Execute against a preview D1 DB |
| `--persist-to` | string | Directory for local persistence (must use `--local`) |
| `--force` (alias `--y`) | boolean (default false) | Automatically apply all pending migrations without prompt |

### `d1 insights` (Experimental)

Get information about the queries run on a D1 database. Acts on remote D1 databases.

| Name | Type | Description |
|------|------|-------------|
| `<NAME>` | string, required | The name of the DB |
| `--time-period` | string (default `1d`) | Fetch data from now to the provided time period |
| `--sort-type` | string (default `sum`) | The operation to sort insights by |
| `--sort-by` | string (default `time`) | The field to sort insights by |
| `--sort-direction` | string (default `DESC`) | Sort direction |
| `--limit` | number (default 5) | Fetch insights about the first X queries |
| `--json` | boolean (default false) | Return output as JSON |

Global flags accepted by every command: `--version` (alias `-v`), `--cwd`, `--config` (alias `-c`), `--env` (alias `-e`), `--env-file`, `--install-skills` (boolean, default false), `--profile`.

## Notes

- Source: https://developers.cloudflare.com/d1/cli-commands/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24). The page was renamed from `wrangler-commands` to `cli-commands` and now documents `cf` alongside Wrangler.
- Corrected from the official docs: the official global-flags block writes the aliases as `--v`, `--c` and `--e`; the real Wrangler short aliases are single-dash `-v`, `-c` and `-e`.
- Per the release notes, since `wrangler@3.33.0` `d1 execute` and `d1 migrations apply` default to a local database; pass `--remote` for the deployed database.
- Wrangler in general (installation, configuration, other commands) is covered by the cloudflare-wrangler skill.

## Related

- [Migrations](./migrations.md)
- [Time Travel and backups](./time-travel.md)
- [Import and export data](./import-export-data.md)
- [Find slow and expensive queries](./find-expensive-queries.md)
- [Getting started](./get-started.md)
