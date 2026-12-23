---
source: https://tediousjs.github.io/node-mssql/#msnodesqlv8
---

# MSNodeSQLv8 Driver

Alternative driver for Windows (32 or 64-bit) or Linux/macOS (64-bit only). It's not part of the default package so it must be installed in addition. Supports Windows/Trusted Connection authentication.

## Signature / Usage

To use this driver you must use this `require` statement:

```javascript
const sql = require('mssql/msnodesqlv8')
```

Note: If you use import into your lib to prepare your request (`const { VarChar } = require('mssql')`) you also need to upgrade all your types import into your code (`const { VarChar } = require('mssql/msnodesqlv8')`) or a `connection.on is not a function` error will be thrown.

## Options / Props

**Extra options:**

| Name | Type | Description |
|------|------|-------------|
| `beforeConnect(conn)` | Function | Invoked before opening the connection. The parameter `conn` is the connection configuration, that can be modified to pass extra parameters to the driver's `open()` method. |
| `connectionString` | string | Connection string (default: see Notes). |
| `options.instanceName` | string | The instance name to connect to. The SQL Server Browser service must be running on the database server, and UDP port 1444 on the database server must be reachable. |
| `options.trustedConnection` | boolean | Use Windows Authentication (default: `false`). |
| `options.useUTC` | boolean | Whether or not to use UTC time for values without time zone offset (default: `true`). |

The default connection strings below are verbatim from the official README. The `#{name}` tokens (`server`, `port`, `database`, `user`, `password`, `trusted`, `instance`) are the driver's own template placeholders, substituted from the config at connect time, not values to type in.

Default connection string when connecting to port:

```
Driver={SQL Server Native Client 11.0};Server={#{server},#{port}};Database={#{database}};Uid={#{user}};Pwd={#{password}};Trusted_Connection={#{trusted}};
```

Default connection string when connecting to named instance:

```
Driver={SQL Server Native Client 11.0};Server={#{server}\\#{instance}};Database={#{database}};Uid={#{user}};Pwd={#{password}};Trusted_Connection={#{trusted}};
```

## Notes

- Please note that the connection string with this driver is not the same than tedious and use yes/no instead of true/false. You can see more on the [ODBC](https://docs.microsoft.com/fr-fr/dotnet/api/system.data.odbc.odbcconnection.connectionstring?view=dotnet-plat-ext-5.0) documentation.
- Driver-specific behaviour documented in the v12.8.9 README:
  - A paused request reads rows 50 at a time and holds them until it is resumed (see the Streaming section; `cancel.md`).
  - A running request can be cancelled only from msnodesqlv8 5.6 (`cancel.md`, `to-readable-stream.md`).
  - There is no `abortTransactionOnError`, and server-side rollbacks are not detected (`transaction.md`).
  - The procedure name is built into the statement, but both drivers validate it the same way (`identifier-rules.md`).
- msnodesqlv8 5 and earlier round `float` and `real` values, and `decimal` values with more than six decimal places, to six decimal places, output parameters included, so a value such as `1e-10` is read as `0`. `numeric`, `money` and `smallmoney` values are not affected. msnodesqlv8 6 reads them in full, as the tedious driver does; use its latest release.
- msnodesqlv8 6 needs Node.js 22 or later; on an older Node.js, install msnodesqlv8 5 (`npm install mssql msnodesqlv8@5`). With msnodesqlv8 6, use its latest release, 6.2.1 or later: 6.0.0 to 6.2.0 keep hold of the connection of a stream that is paused after it is cancelled.
- `options.encrypt` also takes `'strict'` (TDS 8.0 strict encryption). `'strict'` writes `Encrypt=Strict` to the connection string, which needs ODBC Driver 18 or later, so set `driver` to that driver, for example `driver: 'ODBC Driver 18 for SQL Server'`. The default is `false` for this driver.
- When the driver fails to connect, `ELOGIN`, `ETIMEOUT`, `EINSTLOOKUP` and `ESOCKET` are not used: the `code` of the `ConnectionError` is the ODBC native error number (for example `18456` when the login fails) and its message is the message of the last ODBC error. A driver version older than 2.4.8 raises `EDRIVER`. A request timeout (`ETIMEOUT`) has the ODBC SQLSTATE `HYT00` as its `state`.
- The driver does not send `transaction.name`, and a bulk load into a column whose name holds a `]` raises `EINJECT` (see `transactions/transaction.md`, `requests/bulk.md`).
- Release notes v12.7.3-v12.7.9 list msnodesqlv8 fixes: procedure parameters bound in marker order, output parameter initial values, error propagation (including preceding errors and commit / rollback errors), `ECANCEL` reporting for cancelled requests and paused streams, stream completion under back pressure, and bulk load settling. v12.8.7 reports msnodesqlv8 output parameters in array row mode and streams.
- Migration (v6 → v7): upgraded supported `msnodesqlv8` version to v2.
- Migration (v3 → v4): drivers are no longer loaded dynamically (Webpack-compatible) — this driver now requires the explicit `require('mssql/msnodesqlv8')` statement shown above.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.9/README.md (tag v12.8.9, fetched 2026-12-23)
- Source: https://github.com/tediousjs/node-mssql/releases/tag/v12.8.7 (fetched 2026-12-23)

## Related

- [Tedious](./tedious.md)
- [Version Migration Changes](../migration/version-changes.md)
