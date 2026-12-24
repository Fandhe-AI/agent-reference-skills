---
source: https://orm.drizzle.team/docs/connect-planetscale-postgres
---

# Drizzle <> PlanetScale Postgres

PlanetScale offers both MySQL (Vitess) and PostgreSQL databases; this page covers PlanetScale Postgres, reachable via Drizzle Postgres (the driver that ships inside `drizzle-orm`), `node-postgres`, or the `@neondatabase/serverless` driver for serverless environments.

## Signature / Usage

Drizzle Postgres:

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

With Drizzle Postgres on Node.js, a URL without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](./get-started-postgresql.md)).

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

With config:

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle({
  connection: {
    url: process.env.DATABASE_URL!,
    ssl: 'verify-full',
  },
});

const result = await db.execute('select 1');
```

With an existing pool:

```ts
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

`node-postgres` and the Neon serverless driver:

```ts
import { drizzle } from 'drizzle-orm/node-postgres';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

```ts
// Neon HTTP mode — required config for PlanetScale Postgres connections
import { neon, neonConfig } from '@neondatabase/serverless';
import { drizzle } from 'drizzle-orm/neon-http';

neonConfig.fetchEndpoint = (host) => `https://${host}/sql`;

const sql = neon(process.env.DATABASE_URL!);
const db = drizzle({ client: sql });

const result = await db.execute('select 1');
```

## Notes

- Transcribed from `pg/connect-planetscale-postgres.mdx`.
- For PlanetScale MySQL, see the separate MySQL connection page (`connect-planetscale`, PlanetScale MySQL) — do not confuse it with this Postgres page.
- Connection URL format: `postgresql://{username}:{password}@{host}:{port}/postgres?sslmode=verify-full`.
- Port `5432` is a direct connection; port `6432` connects via PgBouncer for connection pooling (recommended for many simultaneous connections).
- Drizzle Postgres detects PlanetScale's PgBouncer on port `6432`. That PgBouncer keeps prepared statements and accepts pipelined queries, so the driver keeps both on.
- Neon serverless driver mode: HTTP mode is faster for single/non-interactive queries; WebSocket mode is required for interactive transactions or session-based features, and needs `neonConfig.pipelineConnect = false` and `neonConfig.wsProxy` set for PlanetScale Postgres.
- Source: https://orm.drizzle.team/docs/connect-planetscale-postgres (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-planetscale-postgres.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Neon](./connect-neon.md)
- [MySQL drivers](./mysql-drivers.md)
- [Database connection overview](./connect-overview.md)
