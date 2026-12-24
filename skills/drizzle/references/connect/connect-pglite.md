---
source: https://orm.drizzle.team/docs/connect-pglite
---

# Drizzle <> PGlite

PGlite is a WASM Postgres build packaged into a TypeScript client library that runs Postgres in the browser, Node.js, and Bun with no other dependencies (2.6mb gzipped). It can run as an ephemeral in-memory database or persist to the file system (Node/Bun) or indexedDB (browser).

## Signature / Usage

Drizzle Postgres over PGlite (`drizzle-orm/postgres/pglite`), in memory or in a directory:

```bash
npm i drizzle-orm@rc @electric-sql/pglite
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres/pglite';

const db = drizzle();

await db.select().from(...);
```

```ts
import { drizzle } from 'drizzle-orm/postgres/pglite';

const db = drizzle('path-to-dir');

await db.select().from(...);
```

Providing an existing PGlite instance:

```ts
import { PGlite } from '@electric-sql/pglite';
import { drizzle } from 'drizzle-orm/postgres/pglite';

const client = await PGlite.create();
const db = drizzle({ connection: client });

await db.select().from(users);
```

`drizzle-orm/pglite` driver:

```ts
import { drizzle } from 'drizzle-orm/pglite';

const db = drizzle();

await db.select().from(...);
```

```ts
import { drizzle } from 'drizzle-orm/pglite';

const db = drizzle('path-to-dir');

await db.select().from(...);
```

With extra config options:

```ts
import { drizzle } from 'drizzle-orm/pglite';

// connection is a native PGLite configuration
const db = drizzle({ connection: { dataDir: 'path-to-dir' }});

await db.select().from(...);
```

Providing an existing driver instance:

```ts
import { PGlite } from '@electric-sql/pglite';
import { drizzle } from 'drizzle-orm/pglite';

// In-memory Postgres
const client = new PGlite();
const db = drizzle({ client });

await db.select().from(users);
```

## Notes

- Transcribed from `pg/connect-pglite.mdx`.
- Unlike previous "Postgres in the browser" projects, PGlite does not use a Linux virtual machine — it is Postgres compiled to WASM.
- `drizzle-orm/postgres/pglite` runs over PGlite with named statements and pipelining, and gives `db.batch()`, `db.pipeline()`, `db.bulkInsert()` and `db.bulkUpdate()`.
- An existing instance is passed to `drizzle-orm/postgres/pglite` as `connection`; Drizzle leaves it open when you close `db.$client`.
- With `drizzle-orm/pglite`, extra native PGLite configuration can be passed via `drizzle({ connection: { dataDir: 'path-to-dir' } })`.
- Source: https://orm.drizzle.team/docs/connect-pglite (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-pglite.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)
