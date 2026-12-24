---
source: https://orm.drizzle.team/docs/connect-overview
---

# Database connection with Drizzle

Index of PostgreSQL drivers and providers supported by Drizzle ORM. Other SQL dialects (MySQL, SQLite, MSSQL, CockroachDB, SingleStore) have their own connection guides.

## Signature / Usage

Drizzle Postgres (`drizzle-orm/postgres`) ships inside `drizzle-orm` and works with PostgreSQL, Neon, Supabase, PlanetScale Postgres, Prisma Postgres, PGlite, AWS Data API and other providers. Most provider pages show it first, then the other drivers (exceptions in Notes).

On Node.js, a `DATABASE_URL` without `sslmode` connects without TLS. For a remote database, put `sslmode=verify-full` in the URL (see [PostgreSQL](./get-started-postgresql.md)).

Snippet taken from https://orm.drizzle.team/docs/get-started-postgresql

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

## Notes

- Transcribed from `pg/connect-overview.mdx`.
- PostgreSQL connection docs: PostgreSQL (`get-started-postgresql`), PlanetScale Postgres, Neon, Vercel Postgres, Prisma Postgres, Supabase, Xata, PGLite, Nile, Bun SQL, Effect Postgres, Netlify Database, Appwrite Postgres, AWS Data API Postgres, Drizzle HTTP proxy.
- Corrected from the official docs: the overview says that each page shows Drizzle Postgres first. The Bun SQL, Effect Postgres, Netlify Database and Drizzle HTTP proxy pages do not show it; they use `drizzle-orm/bun-sql`, `drizzle-orm/effect-postgres`, `drizzle-orm/netlify-db` and `drizzle-orm/pg-proxy`.
- Most driver pages follow the same pattern: install packages, then `drizzle(url)` or `drizzle({ client })` with an existing driver instance. Effect Postgres and the HTTP proxy differ; see their pages.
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
