---
source: https://orm.drizzle.team/docs/batch
---

# db.batch()

Run several SQL statements in one transaction over one database round trip with the `drizzle-orm/postgres` drivers.

## Signature / Usage

Adapted (not in the official docs): the `eq` / `sql` import used by the examples is added.

```ts
import { eq, sql } from 'drizzle-orm';
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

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

With transaction options as the second argument (at `repeatable read` both queries read from the same snapshot):

```ts
const [page, total] = await db.batch([
  db.select().from(products).orderBy(products.sku).limit(25),
  db.$count(products),
], { isolation: 'repeatable read', readOnly: true });
```

With metrics:

```ts
const response = await db.batch([
  db.$count(products),
  db.$count(stockReceipts),
], { metrics: 'us' });

console.log(response.metrics.total, response.metrics.roundTrips);
```

With prepared queries (`.prepare()` once, `.bind()` per call):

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

| Option | Values | Description |
| --- | --- | --- |
| `isolation` | `'read uncommitted'`, `'read committed'`, `'repeatable read'`, `'serializable'` | Which changes from other transactions each query can see. PostgreSQL's default is `read committed` |
| `readOnly` | `boolean` | Run a read-only transaction |
| `deferrable` | `boolean` | In a read-only `serializable` transaction, wait for a safe snapshot |
| `snapshot` | `string` | Import a snapshot exported by another transaction that is still open, for example with `pg_export_snapshot()`. Requires `isolation: 'repeatable read'` or `'serializable'` |
| `metrics` | `true`, `'ms'`, `'us'` | Fractional milliseconds, whole milliseconds or whole microseconds; adds `response.metrics` (`total`, `roundTrips`, per-query `queries` in input order) |

## Notes

- Drizzle wraps the statements with `BEGIN` and `COMMIT` and pipelines them in one round trip. If a statement fails, the transaction is rolled back and `db.batch()` rejects with the error.
- Options you leave out use the server's defaults. `response.metrics.total` includes time spent waiting for a connection; `roundTrips` counts network round trips.
- HTTP connections: `drizzle-orm/postgres/http` and `drizzle-orm/postgres/neon-http` support `batch` (use it on `neon-http` to run queries in a transaction). Use `drizzle-orm/postgres` for prepared queries and batch metrics.
- If you use `drizzle-orm/postgres/http/neon`, change the import to `drizzle-orm/postgres/neon-http` when you upgrade to v1.
- SQLite (libSQL / D1) has its own batch page: https://orm.drizzle.team/docs/sqlite/batch-api
- Migration (rc.5 → rc.6): the Drizzle Postgres driver (`drizzle-orm/postgres`, formerly the `@drizzle-team/minipg` peer) now ships inside `drizzle-orm`; `batch` transaction options are new in rc.6.
- Verified against the published `drizzle-orm@1.0.0-rc.6` type declarations (`postgres/driver-core.d.ts`, `postgres/session.d.ts`): `batch(batch, options?: { isolation, readOnly, deferrable, snapshot, metrics })`.
- The former `/docs/batch-api` page was split into `batch`, `pipeline`, `parallel` and `bulk-inserts-updates`; the old route redirects (301) to `/docs/batch`.
- `products` and `stockReceipts` are tables from your own schema and are not defined here.
- Source: https://orm.drizzle.team/docs/batch (docs repo commit db7f140, retrieved 2026-12-23; transcribed from `pg/batch.mdx`)

## Related

- [pipeline](./pipeline.md)
- [parallel](./parallel.md)
- [Bulk inserts and updates](./bulk-inserts-updates.md)
- [Transactions](./transactions.md)
