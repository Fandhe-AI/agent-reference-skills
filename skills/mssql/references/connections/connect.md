---
source: https://tediousjs.github.io/node-mssql/#connect-callback
---

# connect([callback])

Create a new connection pool. The initial probe connection is created to find out whether the configuration is valid.

## Signature / Usage

```javascript
const pool = new sql.ConnectionPool({
    user: '...',
    password: '...',
    server: 'localhost',
    database: '...'
})

pool.connect(err => {
    // ...
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `callback(err)` | function | A callback which is called after the initial probe connection has established, or an error has occurred. Optional. If omitted, returns a Promise. |

## Notes

- Errors: `ELOGIN` (`ConnectionError`) — Login failed.
- Errors: `ETIMEOUT` (`ConnectionError`) — Connection timeout.
- Errors: `EDRIVER` (`ConnectionError`) — Driver version not supported (msnodesqlv8 older than 2.4.8).
- Errors: `EINSTLOOKUP` (`ConnectionError`) — Instance lookup failed.
- Errors: `ESOCKET` (`ConnectionError`) — Socket error.
- Errors: `ECLOSING` (`ConnectionError`) — Cannot connect a pool while it is closing.
- With the `msnodesqlv8` driver, `ELOGIN`, `ETIMEOUT`, `EINSTLOOKUP` and `ESOCKET` are not used. When the driver fails to connect, the `code` of the `ConnectionError` is the ODBC native error number, for example `18456` when the login fails, and its message is the message of the last ODBC error.
- If the pool is already connected, `connect()` resolves with the pool. If the pool is connecting, `connect()` waits for the connection attempt in progress and gets its result.
- Until the pool has closed, `connect()` rejects with `ECLOSING`. Wait for `close()` to finish before you connect the pool again, or create a new `ConnectionPool`. The pool has closed when it publishes `mssql:pool:close` (`POOL_CLOSE`), just before `close()` completes. Thus a subscriber to that channel can connect the pool again.
- Release notes (v12.8.x): the `EALREADYCONNECTED` and `EALREADYCONNECTING` codes are no longer listed in the README and are not raised by the v12.8.4 `lib/` sources (checked with `grep` on the published package); they are removed from this page and from `error-codes.md`.
- Migration (v5 → v6): repeat calls to the global connect function (`sql.connect()`) now return the current global connection if it exists, instead of throwing an error. Closing the global connection by reference (e.g. `const conn = sql.connect(); conn.close()`) is now equivalent to `sql.close()`.
- `ConnectionPool` / `Pool` / `Connection` here are TDS connection pools to SQL Server — unrelated to the HTTP servers in the `fastify` / `hono` skills or the Redis connections in `upstash` / `bullmq`.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [close](./close.md)
- [Events](./events.md)
- [Version Migration Changes](../migration/version-changes.md)
