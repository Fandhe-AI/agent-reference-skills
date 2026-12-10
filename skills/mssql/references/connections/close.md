---
source: https://tediousjs.github.io/node-mssql/#close
---

# close()

Close all active connections in the pool.

## Signature / Usage

```javascript
pool.close()
```

## Notes

- Errors: `ECONNECTING` (`ConnectionError`) — Cannot close a pool while it is connecting.
- `close()` waits for running requests, open transactions and prepared statements to release their connections back to the pool. This wait has no timeout. A request on the pool, `begin()` or `prepare()` that waits for a free connection does not get one, even if you called it before `close()`. It fails before `close()` completes, or earlier if its wait for a connection times out (`pool.acquireTimeoutMillis`, default `30000`). This error does not always have a `code`.
- After you call `close()`, `pool.connected` is `false`. New work then fails with `ECONNCLOSED` (`ConnectionError`): new requests (on the pool or on an open transaction), `begin()`, `prepare()` and a prepared statement's `execute()`.
- A prepared statement or a transaction can still release its connection while the pool closes: `unprepare()`, `commit()` and `rollback()` work as usual. `close()` does not complete until every prepared statement is unprepared and every transaction has ended. With tedious, if the server rolls back a transaction, `close()` does not wait for the statements prepared in it (see `transactions/prepared-statement.md`).
- Until the pool has closed, `connect()` rejects with `ECLOSING`. Thus a prepared statement that you do not unprepare, or a transaction that you do not end, stops the pool from connecting again. To connect while `close()` waits, create a new `ConnectionPool`.
- Migration (v5 → v6): `ConnectionPool.close()` now returns a Promise; callbacks are executed once closing of the pool completes. Ensure connections are properly released back to the pool, otherwise the pool may fail to close.
- Release notes (v12.7.1): the `close()` callback is invoked only once while the pool is connecting (bug fix).
- `ConnectionPool` / `Pool` / `Connection` here are TDS connection pools to SQL Server — unrelated to the HTTP servers in the `fastify` / `hono` skills or the Redis connections in `upstash` / `bullmq`.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [connect](./connect.md)
- [Pool properties](./pool-properties.md)
- [Version Migration Changes](../migration/version-changes.md)
