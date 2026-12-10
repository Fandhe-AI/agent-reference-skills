---
source: https://tediousjs.github.io/node-mssql/#prepared-statement
---

# PreparedStatement

Creates a TDS prepared statement bound to a single connection. Always use the `PreparedStatement` class to create prepared statements — it ensures all executions run on one connection.

## Signature / Usage

```javascript
const ps = new sql.PreparedStatement(/* [pool], [options] */)
```

If you omit the connection argument, the global connection is used instead.

```javascript
const ps = new sql.PreparedStatement(/* [pool] */)
ps.input('param', sql.Int)
ps.prepare('select @param as value', err => {
    // ... error checks

    ps.execute({param: 12345}, (err, result) => {
        // ... error checks

        // release the connection after queries are executed
        ps.unprepare(err => {
            // ... error checks

        })
    })
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| pool | `ConnectionPool` | Optional. Pool to acquire the exclusive connection from. Global connection used if omitted |
| options | `object` | Optional. Per-statement configuration overrides (e.g. `{ requestTimeout: 60000 }`). Applied to the `prepare`, `execute`, and `unprepare` operations. A prepared statement created from a transaction takes the transaction's overrides unless it gives its own |

## Notes

- Once you call `prepare`, a single connection is acquired from the connection pool and all subsequent executions run exclusively on this connection. After you call `unprepare`, the connection is released back to the pool
- Each prepared statement means one reserved connection from the pool. Always `unprepare` when finished, or you will exhaust the connection pool. You can execute multiple queries against the same prepared statement, but you *must* unprepare it when done
- Prepared statements can also be created in transactions (`new sql.PreparedStatement(transaction)`), but no other requests can run in the transaction until `unprepare` is called
- A prepared statement does not take the `stream` or `arrayRowMode` setting of the pool config. To stream its results or get its rows as arrays, set `ps.stream = true` or `ps.arrayRowMode = true` before you call `execute()`.
- If the server rolls back a transaction that has a prepared statement (for example, when `abortTransactionOnError` is on and a statement fails), the transaction gives its connection back to the pool, and the pool can lend it to another caller, or to the same transaction when it begins again. From then on, `execute` rejects with `EABORT` and doesn't use the connection. Still call `unprepare`: it releases the statement without sending anything to the server. The server keeps the statement's handle on that connection until the connection closes. The msnodesqlv8 driver can't tell when the server rolls a transaction back (see `transaction.md`), so with msnodesqlv8 the statement keeps its connection.
- Source inconsistency: `@types/mssql` 12.3.2 declares `stream: any` on `PreparedStatement` but not `arrayRowMode`; the runtime `lib/base/prepared-statement.js` of mssql 12.8.4 supports both properties as the README states.
- This is a SQL Server / TDS prepared statement, unrelated to Redis (`upstash`) or Stripe (`stripe`) transaction concepts
- Migration (v3 → v4): `PreparedStatement` internal queues were removed.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [prepared-statement-input](./prepared-statement-input.md)
- [prepared-statement-output](./prepared-statement-output.md)
- [prepare](./prepare.md)
- [prepared-statement-execute](./prepared-statement-execute.md)
- [unprepare](./unprepare.md)
- [Version Migration Changes](../migration/version-changes.md)
