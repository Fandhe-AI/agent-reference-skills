---
source: https://tediousjs.github.io/node-mssql/#formats
---

# Formats

In addition to a configuration object, `mssql` supports passing config as a connection string.

## Signature / Usage

### Standard configuration using tedious driver

```
Server=localhost,1433;Database=database;User Id=username;Password=password;Encrypt=true
```

### Standard configuration using MSNodeSQLv8 driver

```
Driver=msnodesqlv8;Server=(local)\INSTANCE;Database=database;UID=DOMAIN\username;PWD=password;Encrypt=true
```

## Notes

- The number keys `Connection Timeout`, `ConnectRetryInterval`, `Max Pool Size`, `Min Pool Size`, `Packet Size` and `Request Timeout` must have a value that starts with a number. For a value such as `abc`, the parser throws an error that names the key and the value.
- `Encrypt` takes `true`, `yes`, `mandatory` or `1` to encrypt, and `false`, `no`, `optional` or `0` to not encrypt. It also takes `strict`, which sets `options.encrypt` to `'strict'` and turns on TDS 8.0 strict encryption with the tedious and MSNodeSQLv8 drivers. These values are not case sensitive. With the tedious driver, a connection that does not encrypt fails if the server requires encryption.
- This section corresponds to the "Classic Connection String" format. For Azure Active Directory connection string formats, see azure-ad-connection-string.
- Source: https://raw.githubusercontent.com/tediousjs/node-mssql/v12.8.4/README.md (tag v12.8.4, fetched 2026-12-10)

## Related

- [general-options](./general-options.md)
- [azure-ad-connection-string](./azure-ad-connection-string.md)
