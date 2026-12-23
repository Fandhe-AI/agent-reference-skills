---
source: https://orm.drizzle.team/docs/connect-supabase
---

# Connect to Supabase Postgres

Connect to Supabase with Drizzle Postgres (bundled in `drizzle-orm`); port `6543` of the transaction-mode pooler is detected. With Drizzle Postgres on Node.js, a URL without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](../references/connect/get-started-postgresql.md)).

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const allUsers = await db.select().from(users);
```

With the `postgres.js` driver through the pooler in "Transaction" pool mode:

```ts
import { drizzle } from 'drizzle-orm/postgres-js'
import postgres from 'postgres'

// Disable prepare as prepared statements are not supported in "Transaction" pool mode
const client = postgres(process.env.DATABASE_URL, { prepare: false })
const db = drizzle({ client });

const allUsers = await db.select().from(users);
```

## Notes

- Use the Connection Pooler URL for serverless environments and the Direct Connection URL for long-running servers.
- `{ prepare: false }` is needed only with `postgres.js` in "Transaction" pool mode; Drizzle Postgres turns off prepared statements itself on port `6543`.
- Supabase-specific features (Auth, RLS policies, Storage, project setup) are covered by the separate `supabase` skill; this page only covers the Drizzle client connection.
