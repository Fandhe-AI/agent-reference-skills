---
source: https://tediousjs.github.io/node-mssql/#commit-callback
---

# commit ([callback])

Commit a transaction.

## Signature / Usage

```javascript
const transaction = new sql.Transaction()
transaction.begin(err => {
    // ... error checks

    transaction.commit(err => {
        // ... error checks
    })
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| callback(err) | `function` | A callback which is called after transaction has committed, or an error has occurred. Optional. If omitted, returns Promise |

## Notes

- Errors: `ENOTBEGUN` (`TransactionError`) - Transaction has not begun. `EREQINPROG` (`TransactionError`) - Can't commit transaction. There is a request in progress, or `begin()`, `commit()` or `rollback()` has not finished.
- If the driver reports an error for a commit or rollback request, the pool discards the connection. The server may have committed before the reply was lost. Check the outcome before retrying a write.
- This is a SQL Server transaction commit, unrelated to Redis (`upstash`) or Stripe transactions (`stripe`)
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.9/README.md (tag v12.8.9, fetched 2026-12-23)

## Related

- [transaction](./transaction.md)
- [begin](./begin.md)
- [rollback](./rollback.md)
