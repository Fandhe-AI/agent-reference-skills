---
source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-extensions.html
---

# Extensions

## Signature / Usage

An extension adds types, functions and operators to PostgreSQL, such as the `vector` type from pgvector. You turn on an extension in your Amplify backend database with a migration, and a deployment applies the migration to the environment that you deploy to.

### Turn on an extension

Add a `create extension` statement to a migration. Use the same form for every extension:

```sql
-- The quotes keep a name such as "uuid-ossp" valid.
-- "cascade" first installs the extensions that this one needs, such as cube
-- for earthdistance.
create extension if not exists "vector" with schema extensions cascade;
```

Commit the migration, and run the following command to deploy it to `preview`:

```bash
aws amplifygen3 deploy --env preview
```

To turn on the extension in another environment, such as `production`, deploy the migration to that environment.

For more information about creating and deploying migrations, see [Tables and migrations](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data.html).

### Use an extension

You use an extension’s types and functions in SQL without a schema name, because the `extensions` schema is on the search path of every database login. The following migration adds a `vector` column to a table:

```sql
create table public.documents (
  id        bigint generated always as identity primary key,
  body      text not null,
  embedding vector(3)
);
```

The data API serves only the `public` schema. To call an extension’s function from your app, wrap it in a function in `public`, and call that function. The following migration wraps `similarity` from `pg_trgm`:

```sql
create function public.search_projects(term text) returns setof public.projects
  language sql stable
  as $$ select * from public.projects order by similarity(name, term) desc limit 10 $$;

grant execute on function public.search_projects(text) to authenticated;
```

For more information about calling a function from your app, see [Call database functions](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data-api-rpc.html).

### Turn off an extension

To turn off an extension, write a migration that drops the objects that use it, and then drops the extension:

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-data.html

> **Warning:** A deployment applies destructive SQL without a confirmation prompt. A migration with `drop table`, `drop column`, `truncate` or a column type change deletes or rewrites the affected data in the environment that you deploy to, including `production`.

```sql
alter table public.documents drop column embedding;
drop extension if exists "vector";
```

### Allowed extensions

You can turn on the following 26 extensions in a deployed backend.

| Use | Extensions | Note |
| --- | --- | --- |
| Vector search |  `vector` (pgvector) |  |
| Geospatial data |  `postgis`, `postgis_raster`, `earthdistance`  |  `postgis_raster` needs `postgis`, and `earthdistance` needs `cube`. `cascade` installs them. |
| Text search and matching |  `pg_trgm`, `fuzzystrmatch`, `unaccent`, `dict_int`, `citext`  |  |
| Data types |  `cube`, `hstore`, `ltree`, `isn`, `seg`, `intarray`, `hll`, `lo`  |  |
| Indexes and query plans |  `btree_gin`, `btree_gist`, `hypopg`  |  |
| IDs and cryptography |  `uuid-ossp`, `pgcrypto`  |  |
| Crosstab queries |  `tablefunc`  |  |
| Change notifications |  `tcn`  |  |
| Table sampling |  `tsm_system_rows`, `tsm_system_time`  |  |

 `pg_available_extensions` also lists extensions that aren’t in this table, such as `pg_cron`, `dblink`, `postgres_fdw` and `pg_stat_statements`. A migration that creates one of them fails the deployment with `permission denied to create extension` (`42501`).

For the version of each extension, see [Extensions supported for Aurora PostgreSQL 17](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraPostgreSQLReleaseNotes/AuroraPostgreSQL.Extensions.html#AuroraPostgreSQL.Extensions.17).

PostgreSQL includes `gen_random_uuid()`, full-text search with `to_tsvector` and `to_tsquery`, and GIN indexes on `jsonb` columns, with no extension to turn on.

### Extensions on the local backend

For the allowed extensions that the local backend includes, and how to work with the others, see [Local database](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-database.html).

### Extension errors

| Error | Cause | Fix |
| --- | --- | --- |
|  `permission denied to create extension "<name>"` (`42501`), with a hint that names `rds.allowed_delegated_extensions`  | The extension isn’t in [Allowed extensions](https://docs.aws.amazon.com/amplify/latest/userguide/backend-extensions.html#allowed-extensions). The deployment fails | Use an allowed extension, or remove the statement |
|  `required extension "<name>" is not installed` (`42704`), with the hint `Use CREATE EXTENSION … CASCADE`  |  `create extension` without `cascade` for `earthdistance` or `postgis_raster`  | Add `cascade` to the statement |
|  `permission denied to drop extension "<name>" with cascade` (`42501`) |  `drop extension … cascade`  | Drop the objects that use the extension, then drop the extension without `cascade`  |

For other migration errors, see [Tables and migrations](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-extensions.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/backend-extensions.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-data.html (retrieved 2026-12-24): the warning about destructive SQL is added before the `drop column` and `drop extension` statements.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; in-page links are written as absolute URLs of the source page; the wording is unchanged.

## Related

- [README](./README.md)
- [Tables and migrations](./backend-data.md)
