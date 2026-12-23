---
source: https://tediousjs.github.io/node-mssql/#transaction
---

# Transaction

Creates a SQL Server transaction bound to a single connection acquired from the pool. Always use the `Transaction` class (rather than plain requests) to run multiple statements atomically.

## Signature / Usage

```javascript
const transaction = new sql.Transaction(/* [pool], [options] */)
```

If you omit the connection argument, the global connection is used instead. Transaction can also be created by `const transaction = pool.transaction()`. Requests can also be created by `const request = transaction.request()`.

```javascript
const transaction = new sql.Transaction(/* [pool] */)
transaction.begin(err => {
    // ... error checks

    const request = new sql.Request(transaction)
    request.query('insert into mytable (mycolumn) values (12345)', (err, result) => {
        // ... error checks

        transaction.commit(err => {
            // ... error checks

            console.log("Transaction committed.")
        })
    })
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| pool | `ConnectionPool` | Optional. Pool to acquire the exclusive connection from. Global connection used if omitted |
| options | `object` | Optional. Per-transaction configuration overrides (e.g. `{ requestTimeout: 60000 }`). Inherited by requests and prepared statements created from this transaction (`transaction.request()`, `new sql.Request(transaction)` or `new sql.PreparedStatement(transaction)`) unless overridden at the request or prepared statement level. Applies to data requests only, not to `begin`/`commit`/`rollback` |

### Events

- **begin** - Dispatched when transaction begin.
- **commit** - Dispatched on successful commit.
- **rollback(aborted)** - Dispatched on successful rollback with an argument determining if the transaction was aborted (by user or because of an error).

### Transaction name

Set `transaction.name` before calling `begin` to give the transaction a name. The server shows it in `sys.dm_tran_active_transactions`. It must be a string of at most 32 characters, counted in UTF-16 code units, or `null` or `undefined` for no name. The `msnodesqlv8` driver doesn't send it.

```javascript
const transaction = new sql.Transaction(/* [pool] */)
transaction.name = 'nightly import'
await transaction.begin()
```

### Aborted transactions

Shows how to correctly handle transaction errors when `abortTransactionOnError` (`XACT_ABORT`) is enabled. Added in 2.0.

```javascript
const transaction = new sql.Transaction(/* [pool] */)
transaction.begin(err => {
    // ... error checks

    let rolledBack = false

    transaction.on('rollback', aborted => {
        // emited with aborted === true

        rolledBack = true
    })

    new sql.Request(transaction)
    .query('insert into mytable (bitcolumn) values (2)', (err, result) => {
        // insert should fail because of invalid value

        if (err) {
            if (!rolledBack) {
                transaction.rollback(err => {
                    // ... error checks
                })
            }
        } else {
            transaction.commit(err => {
                // ... error checks
            })
        }
    })
})
```

## Notes

- Once you call `begin`, a single connection is acquired from the connection pool and all subsequent requests initialized with the `Transaction` object are executed exclusively on this connection. After `commit` or `rollback`, the connection is released back to the pool
- If the driver reports an error for a commit or rollback request, the pool discards the connection. Check the outcome before retrying a write (see [commit](./commit.md)).
- The msnodesqlv8 driver has no `abortTransactionOnError` option and can't tell when the server has rolled a transaction back. If you turn `XACT_ABORT` on yourself, or the server rolls the transaction back for another reason (for example, when it picks it as a deadlock victim), the `rollback` event isn't emitted, so the `rollback()` call in the example above fails with a `TransactionError` saying there is no transaction to roll back: the server has already rolled it back.
- Transaction names (v12.8.1): with the `tedious` driver, `transaction.name` must be a string of at most 32 characters, counted in UTF-16 code units, or `null` or `undefined` for no name; anything else raises `EINJECT` (`TransactionError`) before a connection is taken. The server refuses a longer name. From TDS 7.2 (the default `tdsVersion` is `7_4`) the driver sends the name to the server as data, so it may hold any character. On a connection that uses TDS 7.1, because `options.tdsVersion` is `7_1` or because the server supports nothing newer, the driver builds the name into a `BEGIN TRAN` statement instead, so there it is sent as a quoted identifier with any `]` doubled. It cannot end the statement, and the server stores the name exactly as given, as it does on newer TDS versions, except that over TDS 7.1 it refuses a name containing a NUL character or U+FFFF.
- Source inconsistency: the README documents `transaction.name` and `sql.Transaction.defaultIsolationLevel`, but `@types/mssql` 12.3.2 (`index.d.ts`) declares neither on `Transaction`. The runtime `lib/base/transaction.js` of mssql 12.8.9 sets `this.name = ''` (default) and `this.isolationLevel = this.constructor.defaultIsolationLevel` (default `READ_COMMITTED`), so TypeScript users need a cast or a declaration merge.
- This is a SQL Server database transaction (TDS protocol, ACID commit/rollback over a dedicated connection) — distinct from Redis `MULTI`/`EXEC` transactions (`upstash`) and from Stripe's idempotency/ledger "transaction" concept (`stripe`)
- Migration (v5 → v6): invalid isolation levels passed to `Transaction`s now throw an error.
- Migration (v3 → v4): `Transaction` internal queues were removed; `ConnectionPool` no longer emits `connect`/`close` events.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.9/README.md (tag v12.8.9, fetched 2026-12-23)

## Related

- [begin](./begin.md)
- [commit](./commit.md)
- [rollback](./rollback.md)
- [prepared-statement](./prepared-statement.md)
- [Version Migration Changes](../migration/version-changes.md)
