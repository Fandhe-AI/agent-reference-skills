---
source: https://orm.drizzle.team/docs/read-replicas
---

# Read Replicas

`withReplicas()` combines the primary instance and read replica instances into one `db`. `db` sends every query to the primary, reads included; `db.$replica` sends a read to a replica.

## Signature / Usage

```ts
import { eq } from 'drizzle-orm';
import { drizzle } from 'drizzle-orm/node-postgres';
import { boolean, jsonb, pgTable, serial, text, timestamp, withReplicas } from 'drizzle-orm/pg-core';

const usersTable = pgTable("users", {
  id: serial().primaryKey(),
  name: text().notNull(),
  verified: boolean().notNull().default(false),
  jsonb: jsonb().$type<string[]>(),
  createdAt: timestamp("created_at", { withTimezone: true }).notNull().defaultNow(),
});

const primaryDb = drizzle("postgres://user:password@host:port/primary_db");
const read1 = drizzle("postgres://user:password@host:port/read_replica_1");
const read2 = drizzle("postgres://user:password@host:port/read_replica_2");

const db = withReplicas(primaryDb, [read1, read2]);
```

```ts
// Read from the primary instance
await db.select().from(usersTable)

// Read from either the read1 connection or the read2 connection
await db.$replica.select().from(usersTable)

// Use the primary instance for the delete operation
await db.delete(usersTable).where(eq(usersTable.id, 1))
```

Custom replica selection logic (e.g. weighted random choice):

```ts
const db = withReplicas(primaryDb, [read1, read2], (replicas) => {
    const weight = [0.7, 0.3];
    let cumulativeProbability = 0;
    const rand = Math.random();

    for (const [i, replica] of replicas.entries()) {
      cumulativeProbability += weight[i]!;
      if (rand < cumulativeProbability) return replica;
    }
    return replicas[0]!
});

await db.$replica.select().from(usersTable)
```

## Notes

- A replica can lag behind the primary instance. If a read must see a write that you just made, send the read to `db`.
- `db.$replicas` holds the list of all replica instances.
- `db.$primary` is deprecated. It returns the primary instance, and `db` already sends every query to the primary.
- A replica is picked each time you access `db.$replica`; a custom selection function (3rd argument) is called on each access.
- The six dialect pages describe the same behavior; import `withReplicas` from the dialect's `drizzle-orm/<dialect>-core` entry (`pg-core`, `mysql-core`, `sqlite-core`, `singlestore-core`, `cockroach-core`, `mssql-core`).
- Migration (rc.4 → rc.5): with `withReplicas()`, every query goes to the primary by default and reads opt in to a replica with `db.$replica`; before rc.5, reads such as `select()` were routed to a replica.
- Migration (v0 → v1): 0.x routed reads to a replica automatically; this changed in 1.0.0-rc.5.
- Source: https://orm.drizzle.team/docs/latest-releases/drizzle-orm-v1rc5 and https://orm.drizzle.team/docs/v0-v1-changes (docs repo commit 55f7f9e, retrieved 2026-11-14)
- Source: https://orm.drizzle.team/docs/read-replicas (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/read-replicas.mdx)

## Related

- [Cache](./cache.md)
- [Serverless performance](./perf-serverless.md)
