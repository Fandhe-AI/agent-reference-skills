---
source: https://orm.drizzle.team/docs/connect-neon
---

# Connect to Neon Postgres

Connect to Neon with Drizzle Postgres (bundled in `drizzle-orm`): HTTP for single queries, WebSockets for interactive transactions, TCP for long-running servers.

```ts
import { drizzle } from 'drizzle-orm/postgres/neon-http';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

```ts
import { drizzle } from 'drizzle-orm/postgres/neon-ws';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

On Node.js 20, pass `ws` as the WebSocket constructor:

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

TCP. With Drizzle Postgres on Node.js, a URL without `sslmode` connects without TLS; for a remote database put `sslmode=verify-full` in the URL (see [PostgreSQL](../references/connect/get-started-postgresql.md)).

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

const result = await db.execute('select 1');
```

## Notes

- None of these needs the `@neondatabase/serverless` package. The `drizzle-orm/neon-http` / `drizzle-orm/neon-serverless` drivers that use it are still available; see [connect-neon](../references/connect/connect-neon.md).
- Pooled connection strings (`-pooler` in the host) are detected, so the same code works with the pooled and the direct string.
