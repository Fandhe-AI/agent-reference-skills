---
source: https://orm.drizzle.team/docs/batch-api
---

# Batch API

Drizzle Postgres driver (`drizzle-orm/postgres`) methods for sending several queries together: `batch`, `pipeline`, `parallel`, `bulkInsert`, `bulkUpdate`.

## Signature / Usage

```ts
const sku = 'usb-c-cable';
const quantity = 20;

const response = await db.batch([
  db.update(products)
    .set({ stock: sql`${products.stock} + ${quantity}` })
    .where(eq(products.sku, sku))
    .returning({ stock: products.stock }),
  db.insert(stockReceipts).values({ id: 'receipt-1042', sku, quantity }),
]);

console.log(response[0]); // [{ stock: 20 }] if the product started at zero
```

```ts
const [page, total] = await db.batch([
  db.select().from(products).orderBy(products.sku).limit(25),
  db.$count(products),
], { isolation: 'repeatable read', readOnly: true });
```

```ts
const response = await db.batch([
  db.$count(products),
  db.$count(stockReceipts),
], { metrics: 'us' });

console.log(response.metrics.total, response.metrics.roundTrips);
```

```ts
const [usb, hdmi] = await db.pipeline([
  db.update(products)
    .set({ stock: 19 })
    .where(eq(products.sku, 'usb-c-cable'))
    .returning({ sku: products.sku }),
  db.update(products)
    .set({ stock: 8 })
    .where(eq(products.sku, 'hdmi-cable'))
    .returning({ sku: products.sku }),
]);

if (usb.status === 'rejected') console.error(usb.reason);
if (hdmi.status === 'rejected') console.error(hdmi.reason);
```

```ts
const [page, total] = await db.parallel([
  db.select().from(products).orderBy(products.sku).limit(25),
  db.$count(products),
]);

if (page.status === 'rejected') throw page.reason;

const catalog = {
  products: page.value,
  total: total.status === 'fulfilled' ? total.value : null,
};
```

```ts
const inserted = await db.bulkInsert(products, [
  { sku: 'usb-c-hub', name: 'USB-C Hub' },
  { sku: 'usb-c-adapter', name: 'USB-C Adapter' },
]);

console.log(inserted.rowCount); // 2
```

```ts
const updated = await db.bulkUpdate(products, [
  { sku: 'usb-c-hub', name: 'USB-C Hub', stock: 40 },
  { sku: 'usb-c-adapter', name: 'USB-C Adapter', stock: 75 },
  { sku: 'usb-c-charger', name: 'USB-C Charger', stock: 12 },
], { by: products.sku });

console.log(updated.rowCount); // 2 when the charger SKU is missing
```

```ts
const inserted = await db.bulkInsert(products, [
  { sku: 'usb-c-hub', name: 'USB-C Hub' },
  { sku: 'usb-c-adapter', name: 'USB-C Adapter' },
], { signal: AbortSignal.timeout(5_000) });
```

```ts
const productBySku = db.select().from(products)
  .where(eq(products.sku, sql.placeholder('sku')))
  .prepare('product_by_sku');

const [usb, hdmi] = await db.batch([
  productBySku.bind({ sku: 'usb-c-cable' }),
  productBySku.bind({ sku: 'hdmi-cable' }),
]);
```

## Options / Props

| Method | Use it to | On failure |
| --- | --- | --- |
| `batch` | Commit together | Rolls back the batch |
| `pipeline` | Send queries on one connection | Other queries can commit |
| `parallel` | Run queries in parallel | Other queries can commit |
| `bulkInsert` | Insert many rows | Rolls back by default |
| `bulkUpdate` | Update rows by key | Rolls back by default |

| `db.batch()` option | Description |
| --- | --- |
| `isolation` | Which changes from other transactions each query can see (`'serializable'`, `'repeatable read'`, `'read committed'`, `'read uncommitted'`); PostgreSQL's default is `read committed` |
| `readOnly` | `true` runs a read-only transaction |
| `deferrable` | In a read-only `serializable` transaction, `true` lets PostgreSQL wait for a safe snapshot |
| `snapshot` | Import a snapshot exported by another still-open transaction; requires `repeatable read` or `serializable` |
| `metrics` | `true` (fractional milliseconds), `'ms'` (whole milliseconds) or `'us'` (whole microseconds); adds `response.metrics` (`total`, `roundTrips`, per-query `queries` in input order) |

| Bulk method option | Description |
| --- | --- |
| `chunk` | How many rows go into each chunk |
| `atomic` | Default runs all chunks in one transaction; `atomic: false` commits each chunk independently |
| `by` (`bulkUpdate` only) | Unique key column or array of columns (composite key) used to match input rows to existing rows |
| `signal` | Your own `AbortSignal`; cancels the write on a pooled connection from `drizzle-orm/postgres` |

## Notes

- `db.batch()` runs all statements in one transaction in one round trip and returns results in input order. `pipeline` sends queries back-to-back on one connection, each in its own transaction; `parallel` runs independent queries concurrently across the pool. Both return one `PromiseSettledResult`-style result (`status`, `value` / `reason`) per query in input order.
- `bulkInsert` / `bulkUpdate`: omitted values use Drizzle's runtime defaults (`$defaultFn` / `$onUpdateFn`), then PostgreSQL column defaults. `bulkUpdate` skips unmatched keys, sends values as arrays and uses PostgreSQL `unnest`; use `db.update()` for column types that cannot be sent as arrays. Use `rowCount` for the total affected rows; use `.returning()` on the regular builders to get rows back.
- If cancellation interrupts a bulk write the call rejects; by default PostgreSQL rolls back the whole write, with `atomic: false` already-committed chunks stay.
- `batch`, `pipeline` and `parallel` accept prepared queries (`.prepare()` once, `.bind()` per call); the bulk methods take rows.
- HTTP connections: `drizzle-orm/postgres/http` supports `batch`, `pipeline` and `parallel` (a pipeline is one HTTP request, parallel queries use a request each); `drizzle-orm/postgres/neon-http` supports `batch` and `parallel`; use `drizzle-orm/postgres` for prepared queries, batch metrics and the bulk methods.
- Migration (rc.5 → rc.6): the Drizzle Postgres driver (`drizzle-orm/postgres`, formerly the `@drizzle-team/minipg` peer) now ships inside `drizzle-orm`; the Neon HTTP driver moved from `drizzle-orm/postgres/http/neon` to `drizzle-orm/postgres/neon-http`. `db.pipeline`, `db.parallel`, `db.bulkInsert` and `db.bulkUpdate` and `batch` transaction options are new in rc.6.
- The previous revision of this page (docs commit 55f7f9e) showed `db.batch()` on the Neon HTTP driver for PostgreSQL; the official page now documents the Drizzle Postgres driver methods above and its Neon HTTP section only covers `drizzle-orm/postgres/neon-http`.
- Verified against the published `drizzle-orm@1.0.0-rc.6` type declarations (`postgres/driver-core.d.ts`, `postgres/session.d.ts`): `batch(batch, options?: { isolation, readOnly, deferrable, snapshot, metrics })`, `pipeline(batch)`, `parallel(batch)`, `bulkInsert(table, rows, options?)` and `bulkUpdate(table, rows, options)` with `by`; bulk options are `chunk`, `atomic`, `onProgress`, `timeout`, `signal`. `onProgress` and `timeout` are not described on the official page.
- Source: https://orm.drizzle.team/docs/batch-api (docs repo commit 5b71f3f, retrieved 2026-12-10; transcribed from `pg/batch-api.mdx`, pg is the canonical dialect)

## Related

- [Transactions](./transactions.md)
