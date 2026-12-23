---
source: https://orm.drizzle.team/docs/connect-appwrite-postgres
---

# Drizzle <> Appwrite Postgres

Appwrite offers dedicated, native PostgreSQL databases connected directly over TLS. There is no Appwrite-specific driver; use Drizzle as with any PostgreSQL server: Drizzle Postgres (ships inside `drizzle-orm`), `node-postgres` or `postgres.js`.

## Signature / Usage

Corrected: use `sslmode=verify-full` instead of the official `sslmode=require`, so that every driver verifies the server certificate (see Notes).

Copy the connection string from the Appwrite Console into `.env` and change its `sslmode`.

```env
DATABASE_URL="postgresql://admin:<password>@db-<hash>.<region>.appwrite.center:5432/<database>?sslmode=verify-full"
```

Drizzle Postgres:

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

`node-postgres` or `postgres.js`:

```bash
npm i drizzle-orm@rc pg
npm i -D drizzle-kit@rc
# or, for postgres.js: npm i drizzle-orm@rc postgres
```

```ts
// Make sure to install the 'pg' package
import { drizzle } from 'drizzle-orm/node-postgres';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

```ts
// Make sure to install the 'postgres' package
import { drizzle } from 'drizzle-orm/postgres-js';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

Providing an existing driver instance:

```ts
import { drizzle } from "drizzle-orm/node-postgres";
import { Pool } from "pg";

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

```ts
import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';

const queryClient = postgres(process.env.DATABASE_URL);
const db = drizzle({ client: queryClient });

const result = await db.execute('select 1');
```

Connection pooling for serverless (pooler on port `6432` for runtime, direct port `5432` for Drizzle Kit):

```env
# Runtime: pooled, transaction mode
DATABASE_URL="postgresql://admin:<password>@db-<hash>.<region>.appwrite.center:6432/<database>?sslmode=verify-full"

# Migrations & introspection: direct connection to the engine
DIRECT_URL="postgresql://admin:<password>@db-<hash>.<region>.appwrite.center:5432/<database>?sslmode=verify-full"
```

```ts
// drizzle.config.ts
import { defineConfig } from 'drizzle-kit';

export default defineConfig({
  dialect: 'postgresql',
  schema: './src/schema.ts',
  out: './drizzle',
  dbCredentials: {
    url: process.env.DIRECT_URL!,
  },
});
```

```ts
// postgres.js through the pooler
import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';

const queryClient = postgres(process.env.DATABASE_URL, { prepare: false });
const db = drizzle({ client: queryClient });
```

## Notes

- Transcribed from `pg/connect-appwrite-postgres.mdx`.
- Get the connection string in the Appwrite Console: open the database and click **Credentials**. The **Drizzle** tab has a ready-made snippet; **DSN** and **.env** tabs have the raw string. It can also be fetched via the Appwrite API with `postgresql.get()`. The string includes `sslmode=require`; change it to `sslmode=verify-full`.
- Keep `.env` out of version control.
- Corrected from the official docs: the official page says that `sslmode=require` needs no extra TLS configuration. `postgres` 4.3.0 (postgres.js) and the Drizzle Postgres driver in `drizzle-orm@1.0.0-rc.6` map it to `rejectUnauthorized: false`, which encrypts but does not verify the server. `pg` 8.23.1 currently treats `require` as `verify-full` and prints a deprecation warning. Whether the Appwrite certificate passes verification was not tested; if the connection fails with a certificate error, set the CA of the server rather than turning verification off.
- Connection pooling for serverless: Appwrite runs a connection pooler on port `6432` of the same hostname. Route serverless/edge application traffic through it, and keep Drizzle Kit on the direct engine port `5432` because migrations issue DDL that needs a session-level connection.
- The pooler defaults to transaction mode, which does not keep a backend connection across statements, so server-side prepared statements are unavailable. Drizzle Postgres detects the pooler on port `6432` and turns off prepared statements and pipelining, so the same code works with both URLs. With `postgres.js`, build the client yourself with `prepare: false`.
- If you rely on advisory locks, `LISTEN`/`NOTIFY`, temporary tables or `SET LOCAL`, switch the pooler to session mode or use the direct port.
- Source: https://orm.drizzle.team/docs/connect-appwrite-postgres (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-appwrite-postgres.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
- [Supabase](./connect-supabase.md)
