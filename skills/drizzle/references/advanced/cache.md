---
source: https://orm.drizzle.team/docs/cache
---

# Cache

**Not available on `drizzle-orm@1.0.0-rc.6`: this page applies to rc.5 and earlier only (see Notes).**

Drizzle sends every query straight to your database by default. There is no hidden caching or invalidation unless you opt in. The default strategy is `explicit` (`global: false`); flipping to `all` (`global: true`) makes every select and relational query look in cache first.

## Signature / Usage

```ts
import { upstashCache } from "drizzle-orm/cache/upstash";
import { drizzle } from "drizzle-orm/...";

const db = drizzle(process.env.DB_URL!, {
  cache: upstashCache({ token: process.env.UPSTASH_TOKEN, url: process.env.UPSTASH_URL }),
});
```

Explicit credentials, global caching, and default config:

```ts
const db = drizzle(process.env.DB_URL!, {
  cache: upstashCache({
    url: '<UPSTASH_URL>',
    token: '<UPSTASH_TOKEN>',
    global: true,
    config: { ex: 60 }
  })
});
```

Per-query opt-in and invalidation control:

```ts
// explicit mode: opt a single query into caching
const res = await db.select().from(users).$withCache();

// custom cache key
.$withCache({ tag: 'custom_key' })

// disable auto-invalidation (eventual consistency)
.$withCache({ autoInvalidate: false })

// global mode: opt a single query out of caching
const res = await db.select().from(users).$withCache(false);

// manual invalidation
await db.$cache.invalidate({ tables: users });
await db.$cache.invalidate({ tables: ["usersTable", "postsTable"] });
await db.$cache.invalidate({ tags: ["custom_key", "custom_key1"] });
```

Relational-query caching, including the effect of `global: true` on relational queries, applies to rc.5 only: rc.4 and earlier do not cache relational queries.

Relational queries use the same cache; set `withCache` in the root config of `findMany` or `findFirst`. With `global: false` (default), pass `withCache: true`:

```ts
const res = await db.query.users.findMany({
  with: { posts: true },
  withCache: true,
});
```

With `global: true`, pass `withCache: false` to send the query to the database:

```ts
const res = await db.query.users.findMany({
  with: { posts: true },
  withCache: false,
});
```

Custom cache implementations extend the `Cache` class and implement `strategy()`, `get()`, `put()`, and `onMutate()`:

```ts
const db = drizzle(process.env.DB_URL!, { cache: new TestGlobalCache() });
```

## Options / Props

`CacheConfig` (Upstash):

| Name | Type | Description |
| --- | --- | --- |
| ex | number | Expiration in seconds (positive integer) |
| hexOptions | `"NX" \| "nx" \| "XX" \| "xx" \| "GT" \| "gt" \| "LT" \| "lt"` | TTL (HEXPIRE) behavior for hash fields |

`CacheConfig` (custom cache extension):

| Name | Type | Description |
| --- | --- | --- |
| ex | number | Expire time, in seconds |
| px | number | Expire time, in milliseconds |
| exat | number | Unix time (sec) at which the key expires |
| pxat | number | Unix time (ms) at which the key expires |
| keepTtl | boolean | Retain existing TTL when updating a key |
| hexOptions | `'NX' \| 'XX' \| 'GT' \| 'LT' \| 'nx' \| 'xx' \| 'gt' \| 'lt'` | Options for HEXPIRE (hash-field TTL) |

## Notes

- The `upstashCache()` helper wires Drizzle to Upstash Redis; the underlying Upstash Redis client/API itself is covered by the separate `upstash` skill
- Not handled by the cache extension: raw queries (`db.execute(sql\`...\`)`) and queries inside transactions
- Temporary limitations (may be lifted): AWS Data API drivers and views are not cached
- A cached relational query is invalidated like a cached select: a mutation on any table the query reads, including tables of nested relations, removes it from the cache.
- `withCache` on relational queries takes only `true` or `false`. For a custom `tag`, `config` or `autoInvalidate`, use a select query with `.$withCache()`.
- Dialect differences (official pages at docs commit db7f140): `cockroach` and `mssql` have no relational-query section and list relational queries as not yet supported. `sqlite` lists `batch` in `d1` / `libsql` as not handled, and `better-sqlite3`, Durable Objects and Expo SQLite as not yet supported. `singlestore` carries the same `batch` limitation text (naming `d1` and `libsql`). The AWS Data API limitation appears on the pg page.
- Transcribed from `pg/cache.mdx` (pg is the canonical dialect)

### rc.5 changes

- Migration (rc.4 → rc.5): relational queries (`db.query`) are now cached by caches with the `all` strategy (`global: true`); opt out per query with `withCache: false`, or opt in explicitly with `withCache: true`. Cached query invalidation was fixed for tables in nested SQL and subqueries, aliased and `tableCreator`-prefixed tables, tables defined on schemas and tables used in filters, selected fields, order clauses, set operators and CTEs; `getCacheKey(table)` returns the name the cache tracks a table by. A local `sha256` fallback is used for query hashing where `globalThis.crypto` is unavailable.

```ts
db.query.users.findMany({ with: { posts: true }, withCache: true })
```

- Source: https://orm.drizzle.team/docs/latest-releases/drizzle-orm-v1rc5 (docs repo commit 55f7f9e, retrieved 2026-11-14)

### rc.6 changes

- Migration (rc.5 → rc.6): query caching was removed from `drizzle-orm`: the `drizzle-orm/cache/core` and `drizzle-orm/cache/upstash` modules, the `cache` option of the `drizzle()` constructors, `db.$cache`, `.$withCache()` of select queries, the `withCache` option of relational queries, the `EffectCache` service of the Effect drivers and the `drizzle-orm/used-tables` module (rc.6 release notes, "Breaking changes").
- Source inconsistency: the official cache pages at docs commit db7f140 gained a relational-queries section and still document `upstashCache()` / `global` / `$withCache()` / `withCache`, but the rc.6 release notes list the removal and the published `drizzle-orm@1.0.0-rc.6` package (checked with `npm pack`, 2026-12-24) has no `./cache/*` or `./used-tables` entry and no `upstashCache` / `$withCache` declaration. The page body and the rc.5 section above apply to rc.5 and earlier only; on rc.6 these APIs are not available.
- Source: https://orm.drizzle.team/docs/latest-releases/drizzle-orm-v1rc6 (docs repo commit 5b71f3f, retrieved 2026-12-10)
- Source: https://orm.drizzle.team/docs/cache (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/cache.mdx)

## Related

- [Transactions](./transactions.md)
- [Read Replicas](./read-replicas.md)
