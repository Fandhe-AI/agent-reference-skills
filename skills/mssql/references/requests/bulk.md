---
source: https://tediousjs.github.io/node-mssql/#bulk-table-options-callback
---

# bulk (table, [options,] [callback])

Perform a bulk insert.

## Signature / Usage

```javascript
const table = new sql.Table('table_name') // or temporary table, e.g. #temptable
table.create = true
table.columns.add('a', sql.Int, {nullable: true, primary: true})
table.columns.add('b', sql.VarChar(50), {nullable: false})
table.rows.add(777, 'test')

const request = new sql.Request()
request.bulk(table, (err, result) => {
    // ... error checks
})
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| table | `sql.Table` | Table instance to bulk insert. |
| options | object | Options object to be passed through to driver (currently tedious only). Optional. If argument is a function it will be treated as the callback. |
| callback | `(err, rowCount)` | Called after bulk insert has completed, or an error has occurred. Optional. If omitted, returns Promise. |

## Notes

- Always indicate whether the column is nullable or not.
- If you set `table.create` to `true`, module will check if the table exists before it start sending data. If it doesn't, it will automatically create it. You can specify primary key columns by setting `primary: true` to column's options. Primary key constraint on multiple columns is supported.
- You can also create Table variable from any recordset with `recordset.toTable()`. You can optionally specify table type name in the first argument.
- Errors: `ENAME` (`RequestError`, table name must be specified for bulk insert), `ETIMEOUT` (`RequestError`, request timeout), `EREQUEST` (`RequestError`, message from SQL Server), `ECANCEL` (`RequestError`, cancelled), `ENOCONN` (`RequestError`, no connection is specified for that request), `ENOTOPEN` (`ConnectionError`, connection not yet open), `ECONNCLOSED` (`ConnectionError`, connection is closed), `ENOTBEGUN` (`TransactionError`, transaction has not begun), `EABORT` (`TransactionError`, transaction was aborted by user or because of an error), `EREQINPROG` (`TransactionError`, can't acquire connection for the request; there is another request in progress), `EINJECT` (`RequestError`, table name, column name or parameter type is not a valid identifier).
- **TIP**: A `VarChar`, `NVarChar` or `VarBinary` column declared without a length (e.g. `sql.NVarChar`) is created as `max` when `table.create` is set, and the tedious driver loads it as `max`. It does so whether or not the table already existed, so when `table.create` is set for an existing table, give such a column its length if the table's column is sized (it loads faster) or a `sql_variant` (which cannot hold a `max` value). Without `table.create`, the tedious driver needs a column declared as `max` (e.g. `sql.NVarChar(sql.MAX)`) to bulk load into an existing `varchar(max)`, `nvarchar(max)` or `varbinary(max)` column. `Xml`, `UDT`, `Geography` and `Geometry` columns are loaded as `max` unless you give them a length.
- Identifier rules (v12.7.9): a column name is emitted as a quoted identifier, so a `]` in it must be doubled (`table.columns.add('a]]b', sql.Int)` names the column `a]b`); a single `]` raises `EINJECT`. The keys of `options.order` are written unquoted into the `ORDER (...)` clause; quote a spaced name yourself. See identifier-rules.md.
- Bulk load table names (v12.8.1): with the `msnodesqlv8` driver, a bulk load finds its table through the driver's table manager, which writes the table name into a query of its own. This library gives it the name without its brackets, and the table manager splits that name on every `.`. Before a connection is taken, this library checks each part; a name that fails one of these checks raises `EINJECT` (the `tedious` driver does not make these checks):
  - The table and schema names are written into a quoted string, so they must not hold a single `'`.
  - The database name is written unquoted. It may hold the characters a parameter name may, with space around it, or it may be in double quotes. It must not hold a `'`. Any part before the database is checked in the same way.
  - The name of a temporary table, one that starts with `#`, is written unquoted into the `INSERT`, so every part may hold only the characters a parameter name may.
  - No part may hold a `$` followed by a backtick, a `'` or a `&`.
  - When the table manager has found the table, this library checks what it found, and a failure releases the connection: a table in `tempdb` is checked as the database name is (also when the connection's own database is `tempdb`); any other table is written as `[database].[schema].[table]` without doubling a `]`, so a table whose database, schema or table name holds a `]` is rejected; each column the driver writes to is written as `[name]` without doubling a `]`, so a column whose name holds one is rejected (identity, computed and other read-only columns are not written to, so their names may hold one).
- Table paths (v12.8.1): `new sql.Table(name)` builds the table's `path` from the name, with each part in brackets. `table.declare()` writes that path into a `create table` statement, which a bulk load with `create` set sends with either driver. The `tedious` driver also writes the path into the `insert bulk` statement of every bulk load. If you set `table.path` yourself, it must be a qualified name: parts separated by `.`, each either bare (holding only the characters a parameter name may), or in brackets or double quotes. A part between two others may be empty, as in `db..table`, and space around the whole path is removed. Anything else raises `EINJECT`. When `table.declare()` names a primary key constraint after `table.name`, a `]` in that name must be written as `]]`.
- Release notes: v12.7.6 fixed tedious bulk loads into created tables and `Xml` columns; v12.7.9 stopped msnodesqlv8 bulk loads swallowing what their callback throws; v12.8.5 gives `bulk()` the last error when the server sends several.
- Migration (v5 → v6): bulk table inserts will attempt to coerce dates from non-`Date` objects if the column type is expecting a date.
- `Request` here is node-mssql's query-execution object — unrelated to the HTTP `Request` in the `fastify` / `hono` / `go-echo` skills.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.9/README.md (tag v12.8.9, fetched 2026-12-23)
- Source: https://github.com/tediousjs/node-mssql/releases/tag/v12.8.5 (fetched 2026-12-23)

## Related

- [Request](./request.md)
- [cancel](./cancel.md)
- [Identifier rules](../errors-diagnostics/identifier-rules.md)
- [Version Migration Changes](../migration/version-changes.md)
