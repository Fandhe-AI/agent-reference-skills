---
source: https://orm.drizzle.team/docs/get-started-postgresql
---

# Drizzle <> PostgreSQL

Drizzle has its own PostgreSQL driver, Drizzle Postgres (`drizzle-orm/postgres`), which ships inside `drizzle-orm` and is recommended for new projects. `node-postgres` and `postgres.js` remain supported.

## Signature / Usage

Drizzle Postgres (no separate driver package):

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

Corrected: the example below uses `ssl: 'verify-full'`; the official example uses `ssl: 'require'`, which encrypts but does not verify the server certificate (`rejectUnauthorized: false` in `drizzle-orm@1.0.0-rc.6`) and overrides a stricter `sslmode` in the URL. For a private CA, pass Node TLS options such as `ssl: { ca }`.

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle({
  connection: {
    url: process.env.DATABASE_URL!,
    ssl: 'verify-full',
    max: 10, // pool size
  },
});

const result = await db.execute('select 1');
```

Providing an existing pool:

```ts
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

Declaring a transaction-mode pooler that the driver cannot detect:

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle({
  connection: {
    url: process.env.DATABASE_URL!,
    pooler: true,
  },
});
```

`node-postgres`:

```ts
// node-postgres — make sure to install the 'pg' package
import { drizzle } from 'drizzle-orm/node-postgres';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

`postgres.js`:

```ts
// postgres.js
import { drizzle } from 'drizzle-orm/postgres-js';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

Providing an existing `node-postgres` driver instance:

```ts
import { drizzle } from 'drizzle-orm/node-postgres';
import { Pool } from 'pg';

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

## Options / Props

Import `drizzle` from the entry for your runtime. All entries take the same arguments.

| Runtime | Import |
| --- | --- |
| Node.js, Bun | `drizzle-orm/postgres` |
| Cloudflare Workers | `drizzle-orm/postgres/cf` |
| Deno | `drizzle-orm/postgres/deno` |

## Notes

- Transcribed from `pg/get-started-postgresql.mdx`.
- Drizzle Postgres pipelines queries on a connection, reuses named prepared statements and detects connection poolers. It also gives `db.batch()`, `db.pipeline()`, `db.parallel()`, `db.bulkInsert()` and `db.bulkUpdate()`.
- For Neon over HTTP or WebSockets see [Neon](./connect-neon.md); for an in-process database see [PGlite](./connect-pglite.md).
- A transaction-mode pooler does not keep a session between queries. When Drizzle Postgres detects one, it turns off named prepared statements and pipelining, so `prepare: false` is not needed. It detects hosts that contain `-pooler.` (Neon, Vercel), port `6543` (Supabase transaction mode), port `6432` (PgBouncer), `pooled.db.prisma.io` (Prisma Postgres) and any connection made on Vercel. For another pooler, add `?pooler=true` to the connection URL or set `pooler: true`.
- Source check (`drizzle-orm@1.0.0-rc.6`, `postgres/client`): the general statement above has exceptions. A `-pooler.` host under `neon.tech` or `vercel-storage.com` keeps named prepared statements (pipelining is off). PlanetScale PgBouncer (port `6432` on `*.pg.psdb.cloud`) keeps both on. "On Vercel" means the `VERCEL` or `VERCEL_ENV` environment variable is set.
- TLS with Drizzle Postgres on Node.js (`drizzle-orm/postgres`; source check of 1.0.0-rc.6, not tested against a server): a URL without `sslmode` connects without TLS. `sslmode=require` and `ssl: true` encrypt without verifying the certificate. Use `sslmode=verify-full` (or `ssl: 'verify-full'`) for remote databases, and pass `ssl: { ca }` for a private CA.
- Corrected from the official docs: the connection-options example uses `ssl: 'verify-full'` instead of the official `ssl: 'require'`, which does not verify the server certificate.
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
- Source: https://orm.drizzle.team/docs/get-started-postgresql (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/get-started-postgresql.mdx)

## Related

- [Database connection overview](./connect-overview.md)
- [Neon](./connect-neon.md)
- [Supabase](./connect-supabase.md)
- [Vercel Postgres](./connect-vercel-postgres.md)
