---
source: https://tediousjs.github.io/node-mssql/#identifiers
---

# Identifiers

Names of parameters, bulk-load tables and columns, parameter types, stored procedures and transactions cannot be bound as values, so the library builds them into the statement and validates them. Anything that could end the identifier is rejected with `EINJECT`.

## Signature / Usage

```javascript
const columns = { name: 'name', created: 'created_at' }        // what you allow
const column = columns[req.query.sortBy]                       // what they asked for
if (!column) throw new Error('unknown column')

request.input(column, sql.NVarChar, value)
```

## Options / Props

| Identifier | Rule |
|------------|------|
| Parameter names | `request.input()` / `request.output()` (and the same methods on a prepared statement) take a name without the leading `@`. It may hold letters, digits, marks and connector punctuation from any script, along with `@`, `#`, `$` and the two zero-width joiners. A name that is not a string or a number, or one holding an invisible format character, is rejected. |
| Table names (bulk load) | `new sql.Table(name)` builds the table's `path` with each part in brackets. A `path` you set yourself must be a qualified name: parts separated by `.`, each bare (only the characters a parameter name may), or in brackets or double quotes; a part between two others may be empty (`db..table`). Anything else raises `EINJECT`. With `msnodesqlv8` there are further checks (see `requests/bulk.md`). |
| Column names | `table.columns.add()` emits the name as a quoted identifier. A `]` must be doubled (`'a]]b'` is the column `a]b`); a single `]` raises `EINJECT`. Spaces, punctuation and reserved words are fine. |
| Transaction names | `transaction.name` must be a string of at most 32 characters (UTF-16 code units), or `null` / `undefined`. Anything else raises `EINJECT` with the `tedious` driver. The `msnodesqlv8` driver doesn't send it. |
| `options.order` keys | Written unquoted into the bulk statement's `ORDER (...)` clause. Follow the type name rule: bare, or quoted with brackets or double quotes. |
| Type names (`sql.TVP()`) | Table type name, optionally schema-qualified and optionally quoted with brackets or double quotes. |
| Sizes | Length, precision or scale (e.g. `sql.VarChar()`) must be a number or the word `max`. Padding is trimmed. Checked wherever it is built into SQL (bulk declaration, query parameter list), not only `sql.TVP()`. A type that is not one of `sql.TYPES` is declared with its own `declaration`, checked by the same rule as the name of a table type; it may end with a size in parentheses: one or two numbers, or `max`, as in `nvarchar(50)` or `decimal(10, 2)`. A type given directly as a `tedious` type is declared by `tedious` itself. |
| Procedure names (`request.execute()`) | Optionally qualified with server, database and schema, optionally quoted with brackets or double quotes. An omitted part may be left empty. First and last parts must be present (`.proc` and `db..` are rejected). |

```javascript
table.columns.add('a]]b', sql.Int)   // the column named a]b

request.bulk(table, { order: { created_at: 'ASC' } })
request.bulk(table, { order: { '[Created At]': 'DESC' } })   // quote a spaced name yourself

request.input('rows', sql.TVP('dbo.[My Type]'), table)
request.input('name', sql.VarChar(50), value)
request.input('note', sql.VarChar('max'), value)

request.execute('dbo.[My Procedure]')
request.execute('master..sp_who')      // an omitted schema is fine
```

## Notes

- The check is not a substitute for your own: if any of these identifiers comes from a source you do not control, map it to an expected value first.
- A name the library accepts may still be rejected by the server; the check is deliberately wider than the server's own rules so it only refuses what could change the shape of the statement.
- Numbered procedures (the deprecated `procedure;1` form) are rejected, because the `;` cannot be told apart from the end of a statement.
- The `msnodesqlv8` driver builds the procedure name into the statement it sends; `tedious` sends a bound remote procedure call. Both validate, so acceptance is the same with either driver.
- Failures raise `EINJECT`: `RequestError` ("Parameter name, table name, column name or type is not a valid identifier."), `TransactionError` ("Transaction name is not a string, or is longer than 32 characters.") and `PreparedStatementError` ("Parameter name is not a valid identifier.").
- With the `msnodesqlv8` driver, a bulk load into a column whose name holds a `]` raises `EINJECT`, because that driver cannot write such a name.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [sql-injection.md](./sql-injection.md)
- [error-codes.md](./error-codes.md)
- [errors.md](./errors.md)
