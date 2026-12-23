# Replication

Every Upstash Redis database has two replicas in its primary region: a **primary** that handles writes and a **candidate** that behaves like a read-only replica and takes over when needed. More regions can be added as read replicas.

## Signature / Usage

No configuration required in application code — replication is managed by Upstash.

```ts
// Reads can be served by any replica; writes go to the primary
const redis = Redis.fromEnv()
const value = await redis.get("key")
```

## Notes

- Uses **single-leader replication**: the primary processes every write first, then propagates it to the candidate and the read replicas
- Reads are not limited to the primary; reads go to the closest region through geolocation DNS
- If the primary is not available, the candidate steps up as the new primary (all subscription plans)
- If a read replica is not available, the database keeps working; reads are served from another region, with higher latency
- The primary switch is the only unavailability window: write requests can be blocked briefly, reads continue to be served
- **Prod Pack** (add-on) extends replication across multiple availability zones within a region for zone-level fault tolerance
- As read traffic grows, add read regions to spread it
- With Prod Pack, replicas (including read replicas) are deployed across multiple availability zones, so a replica or zone failure is covered by another zone in the same region without extra latency
- For read-your-writes consistency see the Read Your Writes how-to (https://upstash.com/docs/redis/howto/readyourwrites, not mirrored here)
- Consistency: writes are processed by the primary and propagated asynchronously, so the model gives **Eventual Consistency**; **Causal Consistency** (Read-Your-Writes, Monotonic-Reads, Monotonic-Writes, Writes-Follow-Reads) is available within a single Redis connection (a TCP connection is a session). After cluster-wide failures such as split brain, anti-entropy jobs resolve conflicts with Last-Writer-Wins
- `Strong Consistency` mode for single-region databases was deprecated because of its latency impact; Upstash is moving toward CRDT-based data structures that provide Strong Eventual Consistency
- Source: https://upstash.com/docs/redis/features/consistency (fetched 2026-12-24 from upstash/docs `1edb649b`)
- Source: https://upstash.com/docs/redis/features/replication (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Global Replication](./global-replication.md)
- [Durability](./durability.md)
