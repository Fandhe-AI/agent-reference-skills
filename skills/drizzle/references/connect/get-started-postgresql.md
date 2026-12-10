---
source: https://orm.drizzle.team/docs/get-started-postgresql
---

# Drizzle <> PostgreSQL

Drizzle has native support for PostgreSQL connections with the `node-postgres` and `postgres.js` drivers.

## Signature / Usage

```ts
// node-postgres — make sure to install the 'pg' package
import { drizzle } from 'drizzle-orm/node-postgres';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

```ts
// postgres.js
import { drizzle } from 'drizzle-orm/postgres-js';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

Providing an existing driver instance:

```ts
import { drizzle } from 'drizzle-orm/node-postgres';
import { Pool } from 'pg';

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

## Notes

- Transcribed from `pg/get-started-postgresql.mdx`.
- With `node-postgres`, installing `pg-native` can boost speed of both `node-postgres` and Drizzle by roughly 10%.
- `node-postgres` supports providing type parsers on a per-query basis without globally patching things.
- `postgres.js` uses prepared statements by default; this may need to be disabled (e.g. in AWS environments).
- `drizzle(process.env.DATABASE_URL)` accepts any property from the underlying driver's connection options via `{ connection: { ... } }`.

### rc.5 changes

- Migration (rc.4 → rc.5): `postgres-js` transparent parsers set by `drizzle()` constructors no longer override the driver's own serializers for `timestamptz`, `timestamp`, `date`, `time`, `json`, `jsonb`. Remove any manual `JSON.stringify(jsonValue)` workaround in raw `sql` or raw driver calls to avoid double stringification.
- Migration (rc.4 → rc.5): Aurora DSQL adapters were added: `drizzle-orm/postgres-js/dsql` (with `@aws/aurora-dsql-postgresjs-connector`) and `drizzle-orm/node-postgres/dsql` (with `@aws/aurora-dsql-node-postgres-connector`). The release notes show no usage example; see the connectors' own documentation.
- Migration (rc.4 → rc.5): `node-postgres` transactions no longer leak the pool client on a rejected `BEGIN` or crash the process when the connection drops mid-transaction, and a failed `rollback` no longer replaces the original error. Transaction snapshot support was added for the `pg` dialect.
- Source: https://orm.drizzle.team/docs/latest-releases/drizzle-orm-v1rc5 (docs repo commit 55f7f9e, retrieved 2026-11-14)

### rc.6 changes

- Migration (rc.5 → rc.6): drivers no longer configure output decoding in their client configuration: `postgres-js` transparent decoders, `bun-sql` `client.options.bigint = true`, `neon-http` / `netlify-db` global `types.setTypeParser(...)` and the per-query parser overrides for raw queries were removed. Custom parsing functions (`pg` `types.setTypeParser`, `postgres` `types`, `mysql2` `typeCast`) that change output of types Drizzle does not request per query need custom codecs (`refineCodecs` from `drizzle-orm/codecs`, with `postgresJsCodecs(client)`).
- Migration (rc.5 → rc.6): correction of the rc.5 note above for `postgres-js`: `drizzle()` still overrides the client's param serializers (client-wide, replacing user-configured ones) for `timestamptz` (1184), `timestamp` (1114), `date` (1082), `time` (1083) and their arrays: `Date` values are sent as `value.toISOString()` and strings are sent as is for the server to parse; `time` `Date` processing switches from `date.toString()` to an ISO string. `postgres` 4 is supported (tested `4.1.1`); `postgresJsCodecs` and `bunSqlPgCodecs` changed from plain objects to `(client) => codecs` functions.
- Migration (rc.5 → rc.6): the Drizzle Postgres driver (formerly the `@drizzle-team/minipg` peer dependency) ships inside `drizzle-orm` as `drizzle-orm/postgres` (`minipgCodecs` → `postgresCodecs`, `minipgAuroraCodecs` → `postgresAuroraCodecs`); the Neon HTTP variant moved from `drizzle-orm/postgres/http/neon` to `drizzle-orm/postgres/neon-http`. New entries: `drizzle-orm/postgres/pglite`, the Effect drivers (`drizzle-orm/postgres/effect`, `/effect/http`, `/effect/neon-http`, `/effect/aurora`, requiring `effect` 4.1.3 or later) and `drizzle-orm/postgres/cdc` (change data capture over logical replication). The driver detects transaction-mode poolers of more vendors from host and port; declare undetectable ones with `pooler: true` or `?pooler=true` / `?pgbouncer=true`.
- Migration (rc.5 → rc.6): column types a driver returns with data already lost now throw `Column type "<type>" is not supported with the <driver> driver: <reason>` (each driver's `drizzle()` docs list them); results of raw queries (`db.execute(sql...)`) honor the driver's own configuration.
- Source: https://orm.drizzle.team/docs/latest-releases/drizzle-orm-v1rc6 (docs repo commit 5b71f3f, retrieved 2026-12-10)

## Related

- [Database connection overview](./connect-overview.md)
- [Neon](./connect-neon.md)
- [Supabase](./connect-supabase.md)
- [Vercel Postgres](./connect-vercel-postgres.md)
