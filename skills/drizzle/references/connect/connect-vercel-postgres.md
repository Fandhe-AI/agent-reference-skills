---
source: https://orm.drizzle.team/docs/connect-vercel-postgres
---

# Drizzle <> Vercel Postgres

Vercel Postgres is a serverless SQL database designed to integrate with Vercel Functions. Connect with Drizzle Postgres, the driver that ships inside `drizzle-orm`; the `@vercel/postgres` driver (`drizzle-orm/vercel-postgres`) and `postgres`/`pg` also work.

## Signature / Usage

Drizzle Postgres:

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

TCP, for Vercel Functions on the Node.js runtime. With Drizzle Postgres on Node.js, a URL without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](./get-started-postgresql.md)).

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.POSTGRES_URL!);

const result = await db.execute('select 1');
```

HTTP, where TCP is not available (such as the Edge runtime):

```ts
import { drizzle } from 'drizzle-orm/postgres/neon-http';

const db = drizzle(process.env.POSTGRES_URL!);

const result = await db.execute('select 1');
```

`@vercel/postgres` driver:

```bash
npm i drizzle-orm@rc @vercel/postgres
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/vercel-postgres';

const db = drizzle();

const result = await db.execute('select 1');
```

Providing an existing driver instance:

```ts
import { sql } from '@vercel/postgres';
import { drizzle } from 'drizzle-orm/vercel-postgres';

const db = drizzle({ client: sql })

const result = await db.execute('select 1');
```

## Notes

- Transcribed from `pg/connect-vercel-postgres.mdx`.
- `@vercel/postgres` allows access to Vercel Postgres from serverful or serverless environments with no TCP available (e.g. Cloudflare Workers) via WebSockets.
- From a serverful environment, `postgres` or `pg` can directly access the database through `postgresql://`.
- On Vercel, Drizzle Postgres treats the connection as pooled and turns off prepared statements. Source check (`drizzle-orm@1.0.0-rc.6`): a `-pooler.` host under `neon.tech` or `vercel-storage.com` keeps named prepared statements.
- Vercel Postgres databases run on Neon; for WebSockets and more options see [Neon](./connect-neon.md).
- The npm package `@vercel/postgres` is marked deprecated (`npm view @vercel/postgres deprecated`, checked 2026-12-24); its deprecation message points to Neon.
- Source: https://orm.drizzle.team/docs/connect-vercel-postgres (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-vercel-postgres.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
