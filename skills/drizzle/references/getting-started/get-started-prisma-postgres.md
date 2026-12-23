---
source:
  - https://orm.drizzle.team/docs/get-started/prisma-postgres-new
  - https://orm.drizzle.team/docs/get-started/prisma-postgres-existing
---

# Get Started with Drizzle and Prisma Postgres

Prisma Postgres is a managed PostgreSQL database that you connect to over TLS with a regular connection string, using `drizzle-orm/postgres`.

## Signature / Usage

```bash
npm i drizzle-orm@rc dotenv
npm i -D drizzle-kit@rc tsx
```

Set `DATABASE_URL` in `.env` to the direct connection string of your database:

```env
DATABASE_URL="postgres://<user>:<password>@db.prisma.io:5432/postgres?sslmode=require"
```

Change `sslmode=require` to `sslmode=verify-full` in your value: with `require`, Drizzle Postgres encrypts the connection but does not verify the server certificate.

```ts
import 'dotenv/config';
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);
```

```ts
import 'dotenv/config';
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });
```

`drizzle.config.ts` (`schemaFilter` is required here, see Notes):

```ts
import 'dotenv/config';
import { defineConfig } from 'drizzle-kit';

export default defineConfig({
  out: './drizzle',
  schema: './src/db/schema.ts',
  dialect: 'postgresql',
  schemaFilter: ['public'],
  dbCredentials: {
    url: process.env.DATABASE_URL!,
  },
});
```

New project: declare the table in `src/db/schema.ts` (as in [get-started](./get-started.md)) and push it:

```bash
npx drizzle-kit push
```

Existing project: pull the schema from the database:

```bash
npx drizzle-kit pull --init
```

Existing project: transfer the generated code from `drizzle/schema.ts` and `drizzle/relations.ts` to `src/db/schema.ts` and `src/db/relations.ts`. The generated files can then be deleted.

Put the queries from [get-started](./get-started.md) in `src/index.ts`. In an existing project, the official page imports the pulled `users` table under that name:

```ts
import { users as usersTable } from './db/schema';
```

Run the file:

```bash
npx tsx src/index.ts
```

## Options / Props

| Host | Use |
| --- | --- |
| `db.prisma.io` | Direct connection to PostgreSQL, for Drizzle Kit commands and long-running servers |
| `pooled.db.prisma.io` | Connection pooler in transaction mode, recommended for serverless and edge environments; Drizzle detects it and turns off prepared statements |

## Notes

- Every Prisma Postgres database has a `ppg` schema that belongs to the platform. Drizzle Kit manages all schemas by default, so without `schemaFilter` the `drizzle-kit push` command asks you to confirm dropping `ppg`, and `drizzle-kit pull` adds the `ppg.query_stats` view to your schema file. Keep `schemaFilter` limited to the schemas you own.
- New project without a database: `npx create-db@latest --env .env` creates a temporary Prisma Postgres database and writes `DATABASE_URL` to `.env`. Warning: it replaces a `DATABASE_URL` that is already in the file, and `@latest` runs a CLI without a pinned version, so check both and ask the user before running it. The database is deleted after 72 hours by default unless you open the claim URL (`CLAIM_URL` in `.env`) and claim it (https://www.prisma.io/docs/postgres/npx-create-db). For an existing database, copy the direct connection string from the Prisma Console (https://console.prisma.io).
- Keep `.env` out of version control.
- Corrected from the official docs: the official connection string uses `sslmode=require`, which `drizzle-orm@1.0.0-rc.6` maps to `rejectUnauthorized: false`.
- Prisma's own docs recommend the pooled host for all application traffic, including long-running servers, and the direct host for migrations and admin tools (https://www.prisma.io/docs/postgres/database/connection-pooling).
- `push`, `pull --init` and the query script change the database; read the warnings in [get-started](./get-started.md) before you run them against an existing project.
- Source: https://orm.drizzle.team/docs/get-started/prisma-postgres-new and https://orm.drizzle.team/docs/get-started/prisma-postgres-existing (docs repo commit db7f140, retrieved 2026-12-23; transcribed from `get-started/prisma-postgres-{new,existing}.mdx`, `src/mdx/get-started/{TransferCode,QueryDatabase}.mdx` and `src/mdx/get-started/postgresql/ConnectPrismaPostgres.mdx`)

## Related

- [get-started](./get-started.md)
