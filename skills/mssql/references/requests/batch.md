---
source: https://tediousjs.github.io/node-mssql/#batch-batch-callback
---

# batch (batch, [callback])

Execute the SQL command. Unlike `query`, it doesn't use `sp_executesql`, so is not likely that SQL Server will reuse the execution plan it generates for the SQL. Use this only in special cases, for example when you need to execute commands like `create procedure` which can't be executed with `query`. Also you should use this if you plan to work with local temporary tables.

## Signature / Usage

```javascript
const request = new sql.Request()
request.batch('create procedure #temporary as select * from table', (err, result) => {
    // ... error checks
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| batch | string | T-SQL command to be executed. |
| callback | `(err, recordset)` | Called after execution has completed, or an error has occurred. Optional. If omitted, returns Promise. |

## Notes

- Table-Valued Parameter (TVP) is not supported in batch.
- Errors: `ETIMEOUT` (`RequestError`, request timeout), `EREQUEST` (`RequestError`, message from SQL Server), `ECANCEL` (`RequestError`, cancelled), `ENOCONN` (`RequestError`, no connection is specified for that request), `ENOTOPEN` (`ConnectionError`, connection not yet open), `ECONNCLOSED` (`ConnectionError`, connection is closed), `ENOTBEGUN` (`TransactionError`, transaction has not begun), `EABORT` (`TransactionError`, transaction was aborted by user or because of an error), `EPARAM` (`RequestError`, a parameter value is not valid for its type), `EREQINPROG` (`TransactionError`, can't acquire connection for the request; there is another request in progress), `EINJECT` (`RequestError`, parameter type is not a valid identifier).
- `Request` here is node-mssql's query-execution object — unrelated to the HTTP `Request` in the `fastify` / `hono` / `go-echo` skills.
- Release notes: v12.8.7 writes `Date` parameters in `batch()` as `query()` sends them and preserves batch output parameter names in array row mode; v12.8.8 keeps output parameters when a command ends in a comment; v12.8.9 keeps the local offset of a `batch()` `datetimeoffset` as `query()` does and writes `batch()` datetime literals that every `DATEFORMAT` reads alike.
- Source: https://github.com/tediousjs/node-mssql/releases/tag/v12.8.7 (fetched 2026-12-23)
- Source: https://github.com/tediousjs/node-mssql/releases/tag/v12.8.8 (fetched 2026-12-23)
- Source: https://github.com/tediousjs/node-mssql/releases/tag/v12.8.9 (fetched 2026-12-23)

## Related

- [query](./query.md)
- [Request](./request.md)
