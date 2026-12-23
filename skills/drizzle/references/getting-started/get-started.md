---
source:
  - https://orm.drizzle.team/docs/get-started/postgresql-new
  - https://orm.drizzle.team/docs/get-started/postgresql-existing
---

# Get Started with Drizzle (PostgreSQL)

Quick-start flow for wiring Drizzle ORM to a PostgreSQL database with the bundled Drizzle Postgres driver (`drizzle-orm/postgres`, no separate driver package). pg is the canonical dialect for this skill; see Notes for other targets.

## Signature / Usage

```bash
npm i drizzle-orm@rc dotenv
npm i -D drizzle-kit@rc tsx
```

```plaintext
DATABASE_URL=
```

Connect (connection URL, with config, or with an existing pool). For a remote database, end the URL with `?sslmode=verify-full`: a URL without `sslmode` connects without TLS, and `sslmode=require` does not verify the server certificate.

Corrected: the config example uses `ssl: 'verify-full'` instead of `ssl: 'require'`, so that the server certificate is verified (see Notes).

```ts
import 'dotenv/config';
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);
```

```ts
import 'dotenv/config';
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle({
  connection: {
    url: process.env.DATABASE_URL!,
    ssl: 'verify-full',
  },
});
```

```ts
import 'dotenv/config';
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });
```

Create a table and the Drizzle config file:

```ts
import { integer, pgTable, varchar } from "drizzle-orm/pg-core";

export const usersTable = pgTable("users", {
  id: integer().primaryKey().generatedAlwaysAsIdentity(),
  name: varchar({ length: 255 }).notNull(),
  age: integer().notNull(),
  email: varchar({ length: 255 }).notNull().unique(),
});
```

```ts
import 'dotenv/config';
import { defineConfig } from 'drizzle-kit';

export default defineConfig({
  out: './drizzle',
  schema: './src/db/schema.ts',
  dialect: 'postgresql',
  dbCredentials: {
    url: process.env.DATABASE_URL!,
  },
});
```

Apply the schema, then seed and query (`src/index.ts`):

```bash
npx drizzle-kit push
```

```ts
import 'dotenv/config';
import { drizzle } from 'drizzle-orm/postgres';
import { eq } from 'drizzle-orm';
import { usersTable } from './db/schema';

const db = drizzle(process.env.DATABASE_URL!);

async function main() {
  const user: typeof usersTable.$inferInsert = {
    name: 'John',
    age: 30,
    email: 'john@example.com',
  };

  await db.insert(usersTable).values(user);
  console.log('New user created!')

  const users = await db.select().from(usersTable);
  console.log('Getting all users from the database: ', users)
  /*
  const users: {
    id: number;
    name: string;
    age: number;
    email: string;
  }[]
  */

  await db
    .update(usersTable)
    .set({
      age: 31,
    })
    .where(eq(usersTable.email, user.email));
  console.log('User info updated!')

  await db.delete(usersTable).where(eq(usersTable.email, user.email));
  console.log('User deleted!')
}

main().finally(() => db.$client.end());
```

```bash
npx tsx src/index.ts
```

For an existing database, pull the schema instead of declaring it:

```bash
npx drizzle-kit pull --init
```

In an existing project, the official page imports the pulled `users` table under that name in `src/index.ts`:

```ts
import { users as usersTable } from './db/schema';
```

## Options / Props

| Step | Description |
| --- | --- |
| 1. Install packages | `drizzle-orm@rc`, `dotenv`; `drizzle-kit@rc`, `tsx` as dev dependencies |
| 2. Setup connection variables | Set `DATABASE_URL` in `.env` |
| 3. Connect Drizzle ORM | `drizzle(process.env.DATABASE_URL!)` from `drizzle-orm/postgres` |
| 4. Create a table | Define the schema with `pgTable` in `src/db/schema.ts` |
| 5. Setup `drizzle.config.ts` | `dialect: 'postgresql'`, points at schema and `DATABASE_URL` |
| 6. Apply changes | `npx drizzle-kit push` (or `generate` then `migrate`) |
| 7. Seed and query | `db.insert()` / `db.select()` / `db.update()` / `db.delete()`; close with `db.$client.end()` |
| 8. Run | `npx tsx src/index.ts` |

## Notes

- Keep `.env` out of version control. Set `DATABASE_URL` to the connection string of your database; the value is left empty in the example above.
- `@rc` is required: an untagged install resolves to the v0 line.
- The "existing project" flow replaces "create a table" with `npx drizzle-kit pull --init`, then transfers the generated `schema.ts` / `relations.ts` into `src/db/`, and optionally updates the schema and applies it again.
- Provider quick starts that now import `drizzle-orm/postgres`: Supabase, Vercel, Xata, Nile, PlanetScale Postgres, Appwrite Postgres and [Prisma Postgres](./get-started-prisma-postgres.md). Neon imports `drizzle-orm/postgres/neon-http` (HTTP) or `drizzle-orm/postgres/neon-ws` (WebSocket).
- In the quick starts, PGlite (`drizzle-orm/pglite`), Bun SQL (`drizzle-orm/bun-sql`) and Effect (`drizzle-orm/effect-postgres`) keep their own drivers, as do the quick starts of the other dialects (MySQL, SQLite, SingleStore, MSSQL, CockroachDB). The [PGlite connection page](../connect/connect-pglite.md) shows `drizzle-orm/postgres/pglite` first.
- `node-postgres` and `postgres.js` remain supported; see https://orm.drizzle.team/docs/get-started-postgresql
- The low-level `node-mssql` driver client itself is covered by the separate `mssql` skill; Drizzle's MSSQL dialect (`drizzle-orm/node-mssql`) wraps it.
- Corrected from the official docs: the official example uses `ssl: 'require'`, which encrypts but does not verify the server certificate (`rejectUnauthorized: false` in `drizzle-orm@1.0.0-rc.6`) and overrides a stricter `sslmode` in the URL. For a private CA, pass Node TLS options such as `ssl: { ca }`.
- With a URL alone, Drizzle Postgres uses TLS only if the URL has `sslmode`; `sslmode=require` does not verify the certificate, `sslmode=verify-full` does.
- `push` changes the database directly, without migration files, and can drop columns or tables. The official page recommends it for quick tests in local development. Read every data-loss prompt, and use `generate` + `migrate` for shared or production databases.
- `pull --init` also writes migration metadata to the database, which marks the pulled schema as already applied. It fails if local or database migrations already exist; use plain `npx drizzle-kit pull` to only read the schema.
- The query script inserts, updates and deletes real rows in `users` (every row with `john@example.com`). In an existing project, run it against a development copy.
- Source: https://orm.drizzle.team/docs/get-started/postgresql-new and https://orm.drizzle.team/docs/get-started/postgresql-existing (docs repo commit db7f140, retrieved 2026-12-23; shared parts from `src/mdx/get-started/`)

## Related

- [overview](./overview.md)
- [Prisma Postgres quick start](./get-started-prisma-postgres.md)
