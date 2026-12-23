---
source: https://orm.drizzle.team/docs/read-replicas
---

# Read replicas

Send every query to the primary by default and opt individual reads in to a replica with `db.$replica`, using `withReplicas()`.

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

Custom (weighted) replica selection:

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

- `db` sends every query to the primary instance, reads included; `db.$replica` sends a read to a replica, picked each time you access it (at random unless a 3rd argument selects one).
- A replica can lag behind the primary. If a read must see a write that you just made, send the read to `db`.
- `db.$replicas` lists all replica instances. `db.$primary` is deprecated.
