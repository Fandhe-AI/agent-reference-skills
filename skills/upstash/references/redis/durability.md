# Durability

Upstash Redis uses always-on persistence backed by cloud block storage (AWS EBS). Data is written to both memory and block storage on every write.

## Notes

- **Persistence is always enabled** — there are no configurable persistence modes (no AOF/RDB user controls)
- Every write is stored in both memory and block storage simultaneously
- Data evicted from memory is retained in block storage — eviction does **not** cause data loss
- When a read targets an evicted key, it is automatically reloaded from block storage into memory
- All databases, free or paid, replicate data to multiple instances for extra redundancy
- Block storage is region-local; for multi-region durability, add read regions (see Global Replication)
- Multi-tier storage: reads check memory first, then disk; an entry is evicted from memory only when it has been idle for an extended period
- After a server crash, data is reloaded from block storage into memory
- Source: https://upstash.com/docs/redis/features/durability (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Eviction](./eviction.md)
- [Replication](./replication.md)
- [Global Replication](./global-replication.md)
