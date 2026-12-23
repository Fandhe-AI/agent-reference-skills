# Global Replication (Read Regions)

Upstash Redis can replicate a database to read regions around the world (the docs now call this **Read Regions**; formerly Global Database). Read commands are routed to the nearest region; writes go to the primary region.

## Signature / Usage

```ts
// No SDK change required — global routing is transparent
import { Redis } from "@upstash/redis"
const redis = Redis.fromEnv()

// Reads are automatically served from the nearest replica
const value = await redis.get("key")

// Writes route to the primary and propagate to all read replicas
await redis.set("key", "value")
```

## Options / Props

| Setting | Description |
|---------|-------------|
| Primary Region | Region that handles all write operations |
| Read Regions | Optional regions that receive replicated data and serve reads |

## Notes

- Supported regions: 14 AWS regions (`us-east-1`, `us-east-2`, `us-west-1`, `us-west-2`, `ca-central-1`, `sa-east-1`, `eu-west-1`, `eu-west-2`, `eu-central-1`, `ap-south-1`, `ap-southeast-1`, `ap-northeast-1`, `ap-southeast-2`, `af-south-1`) and 4 Google Cloud regions (`us-central1`, `us-east4`, `europe-west1`, `asia-northeast1`)
- Internal 99th-percentile latencies: read from the same region under 1 ms, write from the same region under 5 ms, read/write from the same continent under 50 ms
- Consistency: eventually consistent. A write returns after the primary processes it and is replicated to read regions asynchronously, so a read may return a stale value; periodic anti-entropy jobs resolve conflicts (LWW) after cluster-wide failures such as split brain
- Architecture: the primary and a candidate are in the primary region, replicas in read regions are read replicas. If the primary fails, the candidate steps up; writes can block briefly while reads continue. A region failure routes requests to another region
- A database may have a primary region only, with no read regions; regions can be added or removed on a running database
- Pricing: \$0.2 per 100K commands; writes are replicated to every read region and each replication counts as a command (1 primary + 1 read region: 100K writes cost \$0.4). Free tier allows at most one read region
- Converting a regional database to a global database in place is not supported: export from the old database and import into the global one (contact support for planning)
- Read replicas can be added or removed with zero downtime
- Sub-millisecond read latency achievable when client and replica are in the same AWS region
- Write latency is determined by the primary region — choose the region closest to write-heavy workloads
- SOC 2 is supported with Prod Pack. HIPAA support requires the Enterprise plan, a signed BAA, and HIPAA enablement for each database (see Security)
- VPC Peering is available on the Enterprise plan upon request (see Security)
- ACL users are **not** migrated automatically when moving from regional to global — redefine them after migration
- Migrating from regional to global: create a backup on the regional DB, restore to the global DB; this flushes the destination first
- Source: https://upstash.com/docs/redis/features/globaldatabase (fetched 2026-12-24 from upstash/docs `1edb649b`)
- Source: https://upstash.com/docs/redis/howto/migratefromregionaltoglobal (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Replication](./replication.md)
- [Connection & Authentication](./connection-auth.md)
