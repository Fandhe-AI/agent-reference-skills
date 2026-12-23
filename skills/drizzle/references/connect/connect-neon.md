---
source: https://orm.drizzle.team/docs/connect-neon
---

# Drizzle <> Neon Postgres

Drizzle Postgres, the driver that ships inside `drizzle-orm`, connects to Neon over HTTP, WebSockets or TCP without the `@neondatabase/serverless` package. The `neon-http` / `neon-serverless` drivers built on that package are still available.

## Signature / Usage

Drizzle Postgres:

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

HTTP (`drizzle-orm/postgres/neon-http`): one HTTP request per query, fastest for single queries and `db.batch()`.

```ts
import { drizzle } from 'drizzle-orm/postgres/neon-http';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

WebSockets (`drizzle-orm/postgres/neon-ws`): for interactive transactions in serverless and edge functions.

```ts
import { drizzle } from 'drizzle-orm/postgres/neon-ws';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

Node.js 20 has no global `WebSocket`; pass `ws`:

```ts
// Node.js 20 - make sure to install the 'ws' package
import { drizzle } from 'drizzle-orm/postgres/neon-ws';
import ws from 'ws';

const db = drizzle({
  connection: {
    url: process.env.DATABASE_URL!,
    webSocketConstructor: ws,
  },
});

const result = await db.execute('select 1');
```

TCP (`drizzle-orm/postgres`), for long-running servers. With Drizzle Postgres on Node.js, a URL without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](./get-started-postgresql.md)).

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

Providing an existing client (HTTP, WebSockets, TCP):

```ts
import { drizzle, NeonHttpClient } from 'drizzle-orm/postgres/neon-http';

const client = new NeonHttpClient(process.env.DATABASE_URL!);
const db = drizzle({ client });

const result = await db.execute('select 1');
```

```ts
import { drizzle, createPool } from 'drizzle-orm/postgres/neon-ws';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

```ts
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });

const result = await db.execute('select 1');
```

Neon serverless driver (`@neondatabase/serverless`):

```bash
npm i drizzle-orm@rc @neondatabase/serverless
npm i -D drizzle-kit@rc
```

```ts
// Make sure to install the '@neondatabase/serverless' package 
import { drizzle } from 'drizzle-orm/neon-http';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

```ts
// Make sure to install the '@neondatabase/serverless' package 
import { drizzle } from 'drizzle-orm/neon-serverless';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

For Node.js:

```ts
// For Node.js - make sure to install the 'ws' and 'bufferutil' packages
import { drizzle } from 'drizzle-orm/neon-serverless';
import ws from 'ws';

const db = drizzle({
  connection: process.env.DATABASE_URL,
  ws: ws,
});

const result = await db.execute('select 1');
```

Providing an existing driver instance:

```ts
// Make sure to install the '@neondatabase/serverless' package 
import { neon } from '@neondatabase/serverless';
import { drizzle } from 'drizzle-orm/neon-http';

const sql = neon(process.env.DATABASE_URL!);
const db = drizzle({ client: sql });

const result = await db.execute('select 1');
```

```ts
// Make sure to install the '@neondatabase/serverless' package 
import { Pool } from '@neondatabase/serverless';
import { drizzle } from 'drizzle-orm/neon-serverless';

const pool = new Pool({ connectionString: process.env.DATABASE_URL });
const db = drizzle({ client: pool })

const result = await db.execute('select 1');
```

```ts
// For Node.js - make sure to install the 'ws' and 'bufferutil' packages
import { Pool, neonConfig } from '@neondatabase/serverless';
import { drizzle } from 'drizzle-orm/neon-serverless';
import ws from 'ws';

neonConfig.webSocketConstructor = ws;

const pool = new Pool({ connectionString: process.env.DATABASE_URL });
const db = drizzle({ client: pool })

const result = await db.execute('select 1');
```

## Notes

- Transcribed from `pg/connect-neon.mdx`.
- HTTP is the fastest option for single queries and non-interactive transactions; WebSockets give a session for interactive transactions.
- `drizzle-orm/postgres/neon-ws` uses the global `WebSocket` (Node.js 22, Bun, Deno, Cloudflare Workers). On Node.js 20, install `ws` and pass it as `webSocketConstructor`.
- With the `@neondatabase/serverless` driver, environments without a `WebSocket` global (such as Node.js) need the `ws` and `bufferutil` packages and `ws` set in the Drizzle config.
- Neon's pooled connection strings have `-pooler` in the host name. Drizzle Postgres detects them, so the same code works with the pooled and the direct string.
- From a long-running server, `node-postgres` or `postgres.js` can also be used (see [PostgreSQL](./get-started-postgresql.md)).
- Source: https://orm.drizzle.team/docs/connect-neon (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-neon.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
