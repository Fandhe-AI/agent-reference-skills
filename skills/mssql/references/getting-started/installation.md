---
source: https://tediousjs.github.io/node-mssql/#installation
---

# Installation

Supported TDS drivers: Tedious (pure JavaScript - Windows/macOS/Linux, default) and MSNodeSQLv8 (Microsoft / Contributors Node V8 Driver for Node.js for SQL Server, v2.4.8-v6 native - Windows or Linux/macOS 64 bits only).

## Signature / Usage

### Tedious driver (default)

```
npm install mssql
```

### MSNodeSQLv8 driver (optional)

```
npm install mssql msnodesqlv8
```

## Notes

- msnodesqlv8 6 needs Node.js 22 or later. On an older Node.js, install msnodesqlv8 5 (`npm install mssql msnodesqlv8@5`). With msnodesqlv8 6, use its latest release, 6.2.1 or later: 6.0.0 to 6.2.0 keep hold of the connection of a stream that is paused after it is cancelled.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [SQL Server prerequisites](./sql-server-prerequisites.md)
- [Short Example: Use Connect String](./connect-string-example.md)
