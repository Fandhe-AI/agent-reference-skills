---
source: https://orm.drizzle.team/docs/connect-nile
---

# Drizzle <> Nile

Nile is PostgreSQL re-engineered for multi-tenant apps. It can be used with any of Drizzle's Postgres drivers; the examples use Drizzle Postgres, the driver that ships inside `drizzle-orm`.

## Signature / Usage

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

With Drizzle Postgres on Node.js, a `NILEDB_URL` without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](./get-started-postgresql.md)).

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.NILEDB_URL!);

const response = await db.select().from(...);
```

Providing an existing pool:

```ts
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.NILEDB_URL!);
const db = drizzle({ client: pool });

const response = await db.select().from(...);
```

Connecting to a virtual tenant database by wrapping each query in a transaction that sets the tenant context:

Adapted (not in the official docs): the tenant ID is validated and bound with `set_config()` instead of being interpolated with `sql.raw()` (see Notes). The unused `tenants` import, `import 'dotenv/config'`, one comment and the final `console.log(response)` are omitted, so load `NILEDB_URL` into the environment yourself.

```ts
import { drizzle } from 'drizzle-orm/postgres';
import { todosTable } from './db/schema';
import { sql } from 'drizzle-orm';

const db = drizzle(process.env.NILEDB_URL!);

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

function tenantDB<T>(tenantId: string, cb: (tx: any) => T | Promise<T>): Promise<T> {
  if (tenantId && !UUID_RE.test(tenantId)) {
    throw new Error('Invalid tenantId');
  }
  return db.transaction(async (tx) => {
    if (tenantId) {
      // Use set_config() as a bound parameter instead of interpolating
      // tenantId into the SQL text, so the value is never parsed as SQL.
      await tx.execute(sql`select set_config('nile.tenant_id', ${tenantId}, true)`);
    }
    return cb(tx);
  }) as Promise<T>;
}

const tenantId = '01943e56-16df-754f-a7b6-6234c368b400';

const response = await tenantDB(tenantId, async (tx) => {
  // No need for a "where" clause here
  return await tx.select().from(todosTable);
});
```

`node-postgres`:

```bash
npm i drizzle-orm@rc pg
npm i -D drizzle-kit@rc @types/pg
```

```ts
// Make sure to install the 'pg' package
import { drizzle } from 'drizzle-orm/node-postgres'

const db = drizzle(process.env.NILEDB_URL);

const response = await db.select().from(...);
```

Providing an existing driver instance:

```ts
// Make sure to install the 'pg' package
import { drizzle } from "drizzle-orm/node-postgres";
import { Pool } from "pg";

const pool = new Pool({
  connectionString: process.env.NILEDB_URL,
});

const db = drizzle({ client: pool });

const response = await db.select().from(...);
```

## Notes

- Transcribed from `pg/connect-nile.mdx`.
- The tenant context example works the same way with `node-postgres`: change the import to `drizzle-orm/node-postgres`.
- Once the tenant context is set, all queries in that transaction apply only to that tenant.
- `AsyncLocalStorage` can be combined with framework middleware to populate the tenant ID per-request instead of passing it explicitly.
- Official example does `` sql`set local nile.tenant_id = '${sql.raw(tenantId)}'` ``, interpolating `tenantId` directly into the SQL text via `sql.raw()` (SQL injection if `tenantId` is user-controlled); rewritten to bind it as a `set_config()` parameter plus a UUID-format validation guard for safety.
- Source: https://orm.drizzle.team/docs/connect-nile (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-nile.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
