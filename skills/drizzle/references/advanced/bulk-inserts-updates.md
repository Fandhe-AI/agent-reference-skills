---
source: https://orm.drizzle.team/docs/bulk-inserts-updates
---

# Bulk inserts and updates

`db.bulkInsert()` and `db.bulkUpdate()` write many rows to one table in chunks; by default all chunks run in one transaction.

## Signature / Usage

```ts
const inserted = await db.bulkInsert(products, [
  { sku: 'usb-c-hub', name: 'USB-C Hub' },
  { sku: 'usb-c-adapter', name: 'USB-C Adapter' },
]);

console.log(inserted.rowCount); // 2
```

`bulkUpdate` matches input rows to existing rows using `by`:

```ts
const updated = await db.bulkUpdate(products, [
  { sku: 'usb-c-hub', name: 'USB-C Hub', stock: 40 },
  { sku: 'usb-c-adapter', name: 'USB-C Adapter', stock: 75 },
  { sku: 'usb-c-charger', name: 'USB-C Charger', stock: 12 },
], { by: products.sku });

console.log(updated.rowCount); // 2 when the charger SKU is missing
```

Cancel with your own `AbortSignal` (pooled connection):

```ts
const inserted = await db.bulkInsert(products, [
  { sku: 'usb-c-hub', name: 'USB-C Hub' },
  { sku: 'usb-c-adapter', name: 'USB-C Adapter' },
], { signal: AbortSignal.timeout(5_000) });
```

```ts
const controller = new AbortController();

const pending = db.bulkUpdate(products, [
  { sku: 'usb-c-hub', name: 'USB-C Hub', stock: 40 },
  { sku: 'usb-c-adapter', name: 'USB-C Adapter', stock: 75 },
], {
  by: products.sku,
  signal: controller.signal,
});

// Call controller.abort() from your cancel handler.
const updated = await pending;
```

## Options / Props

| Option | Description |
| --- | --- |
| `chunk` | How many rows go into each chunk |
| `atomic` | Default runs all chunks in one transaction; `atomic: false` commits each chunk independently |
| `by` (`bulkUpdate` only) | Unique key column, or an array of columns for a composite key. Each input row needs the full key and the same update columns |
| `signal` | Your own `AbortSignal`, with a pooled connection from `drizzle-orm/postgres` |

## Notes

- Available on the Drizzle Postgres driver (`drizzle-orm/postgres`); the HTTP drivers don't support them.
- `bulkInsert`: omitted values use Drizzle's runtime defaults when configured, then PostgreSQL column defaults. `bulkUpdate`: Drizzle can supply values for columns with `$onUpdateFn`.
- `bulkUpdate` skips unmatched keys, sends values as arrays and turns them into rows with PostgreSQL's `unnest`. Use `db.update()` for column types that cannot be sent as arrays.
- With `atomic: false`, earlier committed chunks stay in the database if a later chunk fails. Cancellation rejects the call; by default PostgreSQL rolls back the whole bulk write.
- Use `rowCount` for the total affected rows; use `.returning()` on the regular insert or update builder to get rows back.
- Migration (rc.5 → rc.6): `db.bulkInsert()` and `db.bulkUpdate()` are new in rc.6.
- Verified against the published `drizzle-orm@1.0.0-rc.6` type declarations (signatures in `postgres/driver-core.d.ts`, option names in `postgres/session.d.ts`): `bulkInsert(table, rows, options?)` and `bulkUpdate(table, rows, options)`; options are `chunk`, `atomic`, `onProgress`, `timeout`, `signal`. `onProgress` and `timeout` are not described on the official page.
- `db` is a `drizzle-orm/postgres` instance, and `products` is a table from your own schema with a unique `sku`; neither is defined here.
- Both methods accept plain values only. In `1.0.0-rc.6` SQL expressions, columns that need a parameter cast, and table or schema names containing `.` throw an error.
- Source: https://orm.drizzle.team/docs/bulk-inserts-updates (docs repo commit db7f140, retrieved 2026-12-23; transcribed from `pg/bulk-inserts-updates.mdx`)

## Related

- [batch](./batch.md)
- [Insert](../queries/insert.md)
- [Update](../queries/update.md)
