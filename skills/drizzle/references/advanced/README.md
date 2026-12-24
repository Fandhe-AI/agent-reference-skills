# advanced

| Name | Description | Path |
| --- | --- | --- |
| Transactions | `db.transaction()`, nested savepoints, rollback, dialect-specific isolation config | [transactions.md](./transactions.md) |
| batch | `db.batch()`: several statements in one transaction and one round trip, with transaction options and metrics on the `drizzle-orm/postgres` drivers | [batch.md](./batch.md) |
| pipeline | `db.pipeline()`: several statements on one connection, each in its own transaction on the `drizzle-orm/postgres` drivers | [pipeline.md](./pipeline.md) |
| parallel | `db.parallel()`: independent statements concurrently across the pool on the `drizzle-orm/postgres` drivers | [parallel.md](./parallel.md) |
| bulk-inserts-updates | `db.bulkInsert()` / `db.bulkUpdate()`: chunked multi-row writes on the `drizzle-orm/postgres` drivers | [bulk-inserts-updates.md](./bulk-inserts-updates.md) |
| Cache | Opt-in query caching via `upstashCache()` or a custom `Cache` implementation (rc.5 and earlier; removed in rc.6) | [cache.md](./cache.md) |
| Dynamic query building | `.$dynamic()` to lift the once-per-clause restriction for shared query-building functions | [dynamic-query-building.md](./dynamic-query-building.md) |
| Read Replicas | `withReplicas()`: every query goes to the primary by default; `db.$replica` sends a read to a replica | [read-replicas.md](./read-replicas.md) |
| Set Operations | `union`, `unionAll`, `intersect`, `intersectAll`, `except`, `exceptAll` | [set-operations.md](./set-operations.md) |
| JIT Mappers | Opt-in `jit: true` compiled row mappers for faster result mapping | [jit-mappers.md](./jit-mappers.md) |
| Query performance | Prepared statements and `sql.placeholder()` for near-zero query overhead | [perf-queries.md](./perf-queries.md) |
| Drizzle Serverless performance | Connection/prepared-statement reuse patterns for serverless vs. edge functions | [perf-serverless.md](./perf-serverless.md) |
