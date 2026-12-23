---
source: https://orm.drizzle.team/docs/connect-prisma-postgres
---

# Drizzle <> Prisma Postgres

Prisma Postgres is a serverless database built on unikernels, with a large free tier, operation-based pricing, and no cold starts. Connect with Drizzle Postgres, the driver that ships inside `drizzle-orm`; `node-postgres` and `postgres.js` also work.

## Signature / Usage

Drizzle Postgres. With Drizzle Postgres on Node.js, a URL without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](./get-started-postgresql.md)).

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

Providing an existing pool:

```ts
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

`node-postgres`:

```ts
// Make sure to install the 'pg' package 
import { drizzle } from "drizzle-orm/node-postgres";
import { Pool } from "pg";

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});
const db = drizzle({ client: pool });
 
const result = await db.execute('select 1');
```

`postgres.js`:

```ts
// Make sure to install the 'postgres' package
import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';

const queryClient = postgres(process.env.DATABASE_URL);
const db = drizzle({ client: queryClient });

const result = await db.execute('select 1');
```

## Notes

- Transcribed from `pg/connect-prisma-postgres.mdx`.
- Prisma Postgres also has a serverless driver, planned to be supported by Drizzle ORM in the future (not yet supported).
- The pooled host `pooled.db.prisma.io` runs a transaction-mode pooler. Drizzle Postgres detects it and turns off prepared statements, so the same code works with the direct and the pooled connection string.
- Source: https://orm.drizzle.team/docs/connect-prisma-postgres (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-prisma-postgres.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
