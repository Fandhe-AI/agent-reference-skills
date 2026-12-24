---
source: https://orm.drizzle.team/docs/parallel
---

# db.parallel()

Run independent SQL statements concurrently across the connection pool with the `drizzle-orm/postgres` drivers.

## Signature / Usage

Adapted (not in the official docs): the `eq` / `sql` import used by the examples is added.

```ts
import { eq, sql } from 'drizzle-orm';
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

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

With prepared queries (`.prepare()` once, `.bind()` per call):

```ts
const productBySku = db.select().from(products)
  .where(eq(products.sku, sql.placeholder('sku')))
  .prepare('product_by_sku');

const [usb, hdmi] = await db.parallel([
  productBySku.bind({ sku: 'usb-c-cable' }),
  productBySku.bind({ sku: 'hdmi-cable' }),
]);

if (usb.status === 'fulfilled') console.log(usb.value);
```

## Notes

- Each query returns a settled result in input order. When the list and count need the same snapshot, use [`db.batch()`](./batch.md) with `repeatable read`.
- HTTP connections: `drizzle-orm/postgres/http` (a separate HTTP request per query) and `drizzle-orm/postgres/neon-http` support `parallel`. Use `drizzle-orm/postgres` for prepared queries.
- Migration (rc.5 → rc.6): `db.parallel()` is new in rc.6.
- Verified against the published `drizzle-orm@1.0.0-rc.6` type declarations (`postgres/driver-core.d.ts`): `parallel(batch)`.
- `products` is a table from your own schema and is not defined here.
- There is no shared transaction: a failed query does not reject the call and does not stop or roll back the others. Check every `status`, and use `db.batch()` for writes that must succeed together.
- Source: https://orm.drizzle.team/docs/parallel (docs repo commit db7f140, retrieved 2026-12-23; transcribed from `pg/parallel.mdx`)

## Related

- [batch](./batch.md)
- [pipeline](./pipeline.md)
