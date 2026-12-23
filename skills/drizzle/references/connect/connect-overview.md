---
source: https://orm.drizzle.team/docs/connect-overview
---

# Database connection with Drizzle

Index of PostgreSQL drivers and providers supported by Drizzle ORM. Other SQL dialects (MySQL, SQLite, MSSQL, CockroachDB, SingleStore) have their own connection guides.

## Signature / Usage

Drizzle Postgres (`drizzle-orm/postgres`) ships inside `drizzle-orm` and works with PostgreSQL, Neon, Supabase, PlanetScale Postgres, Prisma Postgres, PGlite, AWS Data API and other providers. Each provider page shows it first, then the other drivers.

Snippet taken from https://orm.drizzle.team/docs/get-started-postgresql

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

## Notes

- Transcribed from `pg/connect-overview.mdx`.
- PostgreSQL connection docs: PostgreSQL (`get-started-postgresql`), PlanetScale Postgres, Neon, Vercel Postgres, Prisma Postgres, Supabase, Xata, PGLite, Nile, Bun SQL, Effect Postgres, Netlify Database, Appwrite Postgres, AWS Data API Postgres, Drizzle HTTP proxy.
- Every driver page follows the same pattern: install packages, then `drizzle(url)` or `drizzle({ client })` with an existing driver instance.
- Some providers import a sub-entry instead (for example `drizzle-orm/postgres/neon-http`, `/postgres/pglite`, `/postgres/aurora`); see each page.

### rc.5 changes

- Migration (rc.4 → rc.5): `DrizzleQueryError` omits query `params` by default. Pass `paramsInErrors: true` to the `drizzle()` constructor to include them (this also puts parameter values into error messages; mind what error logs retain).

```ts
const db = drizzle({
  connection: 'postgres://...',
  paramsInErrors: true
})
```
- Source: https://orm.drizzle.team/docs/latest-releases/drizzle-orm-v1rc5 (docs repo commit 55f7f9e, retrieved 2026-11-14)
- Source: https://orm.drizzle.team/docs/connect-overview (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-overview.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Appwrite Postgres](./connect-appwrite-postgres.md)
- [Drizzle HTTP proxy](./connect-drizzle-proxy.md)
- [MySQL drivers](./mysql-drivers.md)
- [SQLite drivers](./sqlite-drivers.md)
- [MSSQL](./mssql.md)
- [CockroachDB](./cockroach.md)
- [SingleStore](./singlestore.md)
