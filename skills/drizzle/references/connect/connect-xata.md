---
source: https://orm.drizzle.team/docs/connect-xata
---

# Drizzle <> Xata

Xata is a PostgreSQL database platform with instant copy-on-write database branches, zero-downtime schema changes, data anonymization, AI-powered performance monitoring, and BYOC. Connect with Drizzle Postgres, the driver that ships inside `drizzle-orm`; `postgres.js` also works.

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

## Notes

- Transcribed from `pg/connect-xata.mdx`.
- Source: https://orm.drizzle.team/docs/connect-xata (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-xata.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
