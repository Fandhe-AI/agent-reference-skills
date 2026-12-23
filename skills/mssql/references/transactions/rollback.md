---
source: https://tediousjs.github.io/node-mssql/#rollback-callback
---

# rollback ([callback])

Rollback a transaction. If the queue isn't empty, all queued requests will be cancelled and the transaction will be marked as aborted.

## Signature / Usage

```javascript
const transaction = new sql.Transaction()
transaction.begin(err => {
    // ... error checks

    transaction.rollback(err => {
        // ... error checks
    })
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| callback(err) | `function` | A callback which is called after transaction has rolled back, or an error has occurred. Optional. If omitted, returns Promise |

## Notes

- Errors: `ENOTBEGUN` (`TransactionError`) - Transaction has not begun. `EREQINPROG` (`TransactionError`) - Can't rollback transaction. There is a request in progress, or `begin()`, `commit()` or `rollback()` has not finished.
- See [commit](./commit.md) for how the pool handles a failed rollback request.
- This is a SQL Server transaction rollback, unrelated to Redis (`upstash`) or Stripe transactions (`stripe`)
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.9/README.md (tag v12.8.9, fetched 2026-12-23)

## Related

- [transaction](./transaction.md)
- [begin](./begin.md)
- [commit](./commit.md)
