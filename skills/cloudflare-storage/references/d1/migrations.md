---
source: https://developers.cloudflare.com/d1/reference/migrations/
---

# Migrations

Version your D1 schema with `.sql` migration files in a `migrations` folder, created, listed and applied with the Cloudflare CLI (`cf`) or Wrangler.

## Signature / Usage

```jsonc
{
	"d1_databases": [
		{
			"binding": "<BINDING_NAME>", // i.e. if you set this to "DB", it will be available in your Worker at `env.DB`
			"database_name": "<DATABASE_NAME>",
			"database_id": "<UUID>",
			"preview_database_id": "<UUID>",
			"migrations_table": "<d1_migrations>", // Customize this value to change your applied migrations table name
			"migrations_dir": "<FOLDER_NAME>", // Specify your custom migration directory
			"migrations_pattern": "<GLOB>" // Optional: discover migrations using a glob pattern (see below)
		}
	]
}
```

Nested layouts (e.g. Drizzle):

```jsonc
{
	"d1_databases": [
		{
			"binding": "DB",
			"database_name": "my-database",
			"database_id": "<UUID>",
			"migrations_dir": "migrations",
			"migrations_pattern": "migrations/*/migration.sql"
		}
	]
}
```

Commands (see CLI commands): `cf d1 migrations create`, `list`, `apply` or `wrangler d1 migrations create`, `list`, `apply`.

`cf d1 migrations create <MESSAGE>` is entirely local and takes no database argument. `cf d1 migrations list <DATABASE_ID>` and `cf d1 migrations apply <DATABASE_ID>` require the database UUID (returned by `cf d1 list` or `cf d1 create`); database names and binding names are not accepted. They target the remote database by default; pass `--local` for local development state:

```sh
# Create a new migration file locally
cf d1 migrations create create_users_table

# Apply migrations to your local database
cf d1 migrations apply <DATABASE_ID> --local

# Apply migrations to your remote database
cf d1 migrations apply <DATABASE_ID>
```

For ORMs that write each migration into its own subdirectory (such as Drizzle), pass `--pattern`:

```sh
cf d1 migrations apply <DATABASE_ID> --dir ./migrations --pattern "migrations/*/migration.sql"
```

`cf d1 migrations` is wire-compatible with `wrangler d1 migrations`: both use the same `d1_migrations` bookkeeping table schema, relative migration names, and numeric ordering. Each migration's name is recorded as the path relative to `--dir`; `*` matches one path segment and `**` any number of segments. `cf d1 migrations create` writes only top-level `.sql` files inside `--dir`.

Defer foreign key checks until the end of the migration's transaction:

Adapted (not in the official docs): the official page only gives the prose "call `PRAGMA defer_foreign_keys = true`"; the statement is shown here with `on` (as in the D1 foreign keys page) and a `;` terminator; see Notes.

```sql
PRAGMA defer_foreign_keys = on;
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `migrations_dir` | string | Custom migrations directory (default `migrations/`). |
| `migrations_table` | string | Table recording applied migrations (default `d1_migrations`). |
| `migrations_pattern` | glob string | Discover migrations by glob. `*` matches one path segment, `**` any number. |

## Notes

- Source: https://developers.cloudflare.com/d1/reference/migrations/ (cloudflare-docs production `9849621`, retrieved 2026-12-10). The page now documents `cf d1 migrations` next to Wrangler.
- Each migration file name carries a version number; files are listed sequentially. Features: create an empty migration, list unapplied, apply remaining.
- Wrangler: use the database name rather than the binding name when running `wrangler d1 migrations`: binding names can change, database names cannot. `cf d1 migrations` takes the database UUID instead (see the examples above).
- `migrations_pattern` rules: `migrations_dir` must also be set; the pattern must start with `migrations_dir`; each migration is recorded in the migrations table as the path relative to `migrations_dir` (e.g. `0001_init/migration.sql`).
- `wrangler d1 migrations create` only writes top-level files in `migrations_dir`; for nested layouts generate migrations with your ORM (e.g. `drizzle-kit generate`; see the drizzle skill).
- To defer foreign key checks during a migration, run `PRAGMA defer_foreign_keys = on;` (the official page writes `= true`) before changes that would temporarily violate them. It does not disable foreign keys: checking is deferred to the end of the transaction, any unresolved violation still fails with `FOREIGN KEY constraint failed`, and `ON DELETE CASCADE` (and other referential actions) still run immediately, so a table rebuild (drop and recreate a parent table) can delete child rows.
- Corrected from the official docs: the official migrations page says to "temporarily disable foreign key constraints" with `PRAGMA defer_foreign_keys = true`; the SQL statements and foreign keys pages state that the pragma only defers enforcement to the end of the transaction, so the wording was changed to match.
- Run schema changes once through migrations, not on your application's hot path.
- Migrations create a backup after apply and roll back a failing migration (see Wrangler commands in [CLI commands](./cli-commands.md)).

## Related

- [CLI commands](./cli-commands.md)
- [Define foreign keys](./foreign-keys.md)
- [Local development](./local-development.md)
- [Use indexes](./use-indexes.md)
