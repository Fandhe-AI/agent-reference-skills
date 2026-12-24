---
source: https://orm.drizzle.team/docs/pipeline
---

# db.pipeline()

Explicitly pipeline several SQL statements over one database round trip with the `drizzle-orm/postgres` drivers.

## Signature / Usage

Adapted (not in the official docs): the `eq` / `sql` import used by the examples is added.

```ts
import { eq, sql } from 'drizzle-orm';
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);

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

With prepared queries (`.prepare()` once, `.bind()` per call):

```ts
const productBySku = db.select().from(products)
  .where(eq(products.sku, sql.placeholder('sku')))
  .prepare('product_by_sku');

const [usb, hdmi] = await db.pipeline([
  productBySku.bind({ sku: 'usb-c-cable' }),
  productBySku.bind({ sku: 'hdmi-cable' }),
]);

if (usb.status === 'fulfilled') console.log(usb.value);
```

## Notes

- Drizzle sends all statements without waiting for each reply. Each statement runs in its own transaction, so if one update fails the others stay committed.
- Each query returns a settled result (`status`, `value` / `reason`) in input order. If a SKU is missing, its update succeeds and `value` is an empty array.
- HTTP connections: `drizzle-orm/postgres/http` supports `pipeline` (the queries go in one HTTP request); `drizzle-orm/postgres/neon-http` doesn't. Use `drizzle-orm/postgres` for prepared queries.
- Migration (rc.5 → rc.6): `db.pipeline()` is new in rc.6.
- Verified against the published `drizzle-orm@1.0.0-rc.6` type declarations (`postgres/driver-core.d.ts`): `pipeline(batch)`.
- `products` is a table from your own schema and is not defined here.
- Source: https://orm.drizzle.team/docs/pipeline (docs repo commit db7f140, retrieved 2026-12-23; transcribed from `pg/pipeline.mdx`)

## Related

- [batch](./batch.md)
- [parallel](./parallel.md)
