---
source: https://tediousjs.github.io/node-mssql/#unprepare-callback
---

# unprepare ([callback])

Unprepare a prepared statement.

## Signature / Usage

```javascript
const ps = new sql.PreparedStatement()
ps.input('param', sql.Int)
ps.prepare('select @param as value', err => {
    // ... error checks

    ps.unprepare(err => {
        // ... error checks

    })
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| callback(err) | `function` | A callback which is called after unpreparation has completed, or an error has occurred. Optional. If omitted, returns Promise |

## Notes

- Errors: `ENOTPREPARED` (`PreparedStatementError`) - Statement is not prepared. `EREQINPROG` (`TransactionError`) - Can't unprepare the statement. There is a request in progress
- Releases the connection reserved by the prepared statement back to the pool
- With the tedious driver, if the server has rolled back the transaction of the statement, `unprepare` releases the statement and sends nothing to the server. A second call then rejects with `ENOTPREPARED`.
- If the request to unprepare the statement fails (for example, because the connection has died), `unprepare` rejects with that error. The statement still gives its connection back and is no longer prepared. The pool then closes that connection instead of lending it out again. In a transaction, the connection stays with the transaction until you commit or roll it back. With the tedious driver, the transaction also gives the connection back if the server rolls the transaction back.
- If another request on the statement is in progress, `unprepare` rejects and changes nothing: while `prepare` is in progress it rejects with `ENOTPREPARED` (call `unprepare` when `prepare` has finished); while `execute` is in progress it rejects with `EREQINPROG`, the statement stays prepared and keeps its connection (call `unprepare` again when `execute` has finished); while an earlier `unprepare` call is in progress it rejects with `EREQINPROG`, and since the earlier call releases the statement, a later `unprepare` call rejects with `ENOTPREPARED`.
- This is a SQL Server / TDS prepared statement, unrelated to Redis (`upstash`) or Stripe (`stripe`) transaction concepts
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [prepared-statement](./prepared-statement.md)
- [prepare](./prepare.md)
- [prepared-statement-execute](./prepared-statement-execute.md)
