---
source: https://tediousjs.github.io/node-mssql/#error-codes
---

# Error Codes

Each known error has `name`, `code` and `message` properties.

## Signature / Usage

```javascript
'use strict'

class RequestError extends MSSQLError {
  constructor (message, code) {
    super(message, code)
    // ...
    this.name = 'RequestError'
  }
}
```

## Options / Props

| Name | Code | Message |
|------|------|---------|
| `ConnectionError` | `ELOGIN` | Login failed. |
| `ConnectionError` | `ETIMEOUT` | Connection timeout. |
| `ConnectionError` | `EDRIVER` | Unknown driver, or a driver version that is not supported. |
| `ConnectionError` | `ENOTOPEN` | Connection not yet open. |
| `ConnectionError` | `EINSTLOOKUP` | Instance lookup failed. |
| `ConnectionError` | `ESOCKET` | Socket error. |
| `ConnectionError` | `ECONNCLOSED` | Connection is closed. |
| `ConnectionError` | `ECLOSING` | Cannot connect a pool while it is closing. |
| `ConnectionError` | `ECONNECTING` | Cannot close a pool while it is connecting. |
| `ConnectionError` | `EFEDAUTH` | Security token could not be authenticated or authorized (tedious, Microsoft Entra authentication). `err.originalError.errors` holds the reason. |
| `TransactionError` | `ENOTBEGUN` | Transaction has not begun. |
| `TransactionError` | `EALREADYBEGUN` | Transaction has already begun. |
| `TransactionError` | `EREQINPROG` | Can't commit/rollback transaction, unprepare the statement or acquire connection for the request. There is a request in progress. |
| `TransactionError` | `EABORT` | Transaction has been aborted. |
| `TransactionError` | `ENOCONN` | No connection is specified for that transaction. |
| `TransactionError` | `EINJECT` | Transaction name is not a string, or is longer than 32 characters. |
| `TransactionError` | `EARGS` | Invalid isolation level. |
| `RequestError` | `EREQUEST` | Message from SQL Server. Error object contains additional details. |
| `RequestError` | `ECANCEL` | Cancelled. |
| `RequestError` | `ETIMEOUT` | Request timeout. |
| `RequestError` | `EARGS` | Invalid number of arguments. |
| `RequestError` | `EINJECT` | Parameter name, table name, column name or type is not a valid identifier. |
| `RequestError` | `ENOCONN` | No connection is specified for that request. |
| `PreparedStatementError` | `EARGS` | Invalid number of arguments. |
| `PreparedStatementError` | `EINJECT` | Parameter name is not a valid identifier. |
| `PreparedStatementError` | `EALREADYPREPARED` | Statement is already prepared. |
| `PreparedStatementError` | `ENOTPREPARED` | Statement is not prepared. |
| `PreparedStatementError` | `ENOCONN` | No connection is specified for that prepared statement. |
| `MSSQLError` | `EARGS` | Invalid `useColumnNames` option in the pool config. Use `arrayRowMode` instead. |

## Notes

- With the `msnodesqlv8` driver, a `ConnectionError` from a failed connect has the ODBC native error number as its `code`. A request timeout (`ETIMEOUT`) has the ODBC SQLSTATE `HYT00` as its `state`.
- `EALREADYCONNECTED` and `EALREADYCONNECTING` are no longer in the v12.8.9 README table and are not raised by its `lib/` sources.
- For the detailed conditions of `EALREADYBEGUN` and `EREQINPROG` on a transaction, see [begin](../transactions/begin.md), [commit](../transactions/commit.md) and [rollback](../transactions/rollback.md).
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.9/README.md (tag v12.8.9, fetched 2026-12-23)

## Related

- [identifier-rules.md](./identifier-rules.md)
- [errors.md](./errors.md)
- [detailed-sql-errors.md](./detailed-sql-errors.md)
