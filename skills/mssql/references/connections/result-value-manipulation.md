---
source: https://tediousjs.github.io/node-mssql/#result-value-manipulation
---

# Result value manipulation

In some instances it is desirable to manipulate the record data as it is returned from the database, this may be to cast it as a particular object (eg: `moment` object instead of `Date`) or similar.

In v8.0.0+ it is possible to register per-datatype handlers.

## Signature / Usage

```js
const sql = require('mssql')

// in this example all integer values will return 1 more than their actual value in the database
sql.valueHandler.set(sql.TYPES.Int, (value) => value === null ? null : value + 1)

sql.query('SELECT * FROM [example]').then((result) => {
  // all `int` columns will return a manipulated value as per the callback above
})
```

## Notes

- `sql.valueHandler.set(type, handler)` registers a per-datatype handler; requires v8.0.0+.
- A handler is also called for a SQL `NULL` value, and it receives `null`. If your handler does not expect `null`, check for it, as in the example above. Without the check, `null + 1` would turn each `NULL` into `1`.
- If a handler throws, the request fails with a `RequestError` that has the code `EREQUEST`. Its `originalError` is what the handler threw, put into an `Error` first if it is not one. If what was thrown cannot be read, such as a revoked `Proxy`, `originalError` is an `Error` that has the thrown value as its `cause`. After a handler throws, the request calls no more handlers and gives no more rows. The query still runs to its end on the server, and the connection then goes back to the pool. In stream mode, the request emits the error as an `error` event, emits no more `row` events, and then emits `done`, as it does for other request errors.
- `ConnectionPool` / `Pool` / `Connection` here are TDS connection pools to SQL Server — unrelated to the HTTP servers in the `fastify` / `hono` skills or the Redis connections in `upstash` / `bullmq`.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [Connection Pools](./connection-pools.md)
- [Data Types](../data-types-results/data-types.md)
