---
source: https://orm.drizzle.team/docs/connect-supabase
---

# Drizzle <> Supabase

Supabase is an open source Firebase alternative for building secure and performant Postgres backends with minimal configuration. Connect with Drizzle Postgres, the driver that ships inside `drizzle-orm`; `postgres.js` also works.

## Signature / Usage

Drizzle Postgres. With Drizzle Postgres on Node.js, a URL without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](./get-started-postgresql.md)).

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const allUsers = await db.select().from(...);
```

Providing an existing pool:

```ts
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });

const allUsers = await db.select().from(...);
```

`postgres.js`:

```bash
npm i drizzle-orm@rc postgres
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres-js'

const db = drizzle(process.env.DATABASE_URL);

const allUsers = await db.select().from(...);
```

Providing an existing driver instance:

```ts
import { drizzle } from 'drizzle-orm/postgres-js'
import postgres from 'postgres'

const client = postgres(process.env.DATABASE_URL)
const db = drizzle({ client });

const allUsers = await db.select().from(...);
```

With `postgres.js`, Supabase's connection pooler in "Transaction" pool mode requires disabling prepared statements:

```ts
import { drizzle } from 'drizzle-orm/postgres-js'
import postgres from 'postgres'

// Disable prefetch as it is not supported for "Transaction" pool mode 
const client = postgres(process.env.DATABASE_URL, { prepare: false })
const db = drizzle({ client });

const allUsers = await db.select().from(...);
```

## Notes

- Transcribed from `pg/connect-supabase.mdx`.
- Connect using the Connection Pooler for serverless environments, and the Direct Connection for long-running servers.
- Supabase's connection pooler runs "Transaction" pool mode on port `6543`. Drizzle Postgres detects this port and turns off prepared statements, so `prepare: false` is not needed with it.
- With the `postgres.js` driver, prepared statements are not supported in "Transaction" pool mode: set `prepare: false` on the client.
- This library is distinct from the separate `supabase` skill, which covers Supabase's own client SDK, Auth, Storage, Realtime, and Edge Functions APIs; this page covers only the Drizzle ORM connection layer.
- Source: https://orm.drizzle.team/docs/connect-supabase (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-supabase.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
