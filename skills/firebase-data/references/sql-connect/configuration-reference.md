---
source: https://firebase.google.com/docs/sql-connect/configuration-reference
---

# Configuration files

`firebase.json`, `dataconnect.yaml` and `connector.yaml` describe the services, the database and the generated SDKs.

## Signature / Usage

### firebase.json

```json
{
  "dataconnect": {
    "source": "dataconnect"
  },
  "emulators": {
    "dataconnect": {
      "host": "localhost",
      "port": 9399,
      "postgresPort": 5432,
      "dataDir": "dataconnect/.dataconnect/pgliteData"
    }
  }
}
```

### dataconnect.yaml

```yaml
# The top-level Firebase SQL Connect YAML file.

# The Firebase SQL Connect API version to target.
# Optional. Defaults to the latest version.
specVersion: string

# The ID of the Firebase SQL Connect service resource.
# Required.
serviceId: string

# The location of the Firebase SQL Connect service.
# Required.
location: string

# Required.
schema:
  # Relative path to the directory for schema definitions.
  # Recursively loads all .gql files in this directory.
  # Required. Typically "./schema" (set by firebase init).
  source: string
  # Datasource connection information.
  # Required.
  datasource:
    # Required.
    postgresql:
      # The name of the PostgreSQL database.
      # Required.
      database: string
      cloudSql:
        # The ID of the Cloud SQL instance resource.
        # Required. For supported PostgreSQL versions, see:
        # https://firebase.google.com/docs/sql-connect/manage-services-and-databases#supported-postgres-versions
        instanceId: string
      # Schema validation mode for schema migrations.
      # Optional. If unspecified, migrations prompt for required compatible
      # changes and then optional strict changes.
      # Set to "STRICT" or "COMPATIBLE".
      schemaValidation: string

# Required.
# Relative paths to directories for connector definitions.
# Recursively loads all .gql files in the listed directories.
# All directories specified MUST contain a connector.yaml file.
connectorDirs: [string]
```

### connector.yaml

Adapted (not in the official docs): only the Web and Node.js generators are shown.

```yaml
# The connector-level YAML file.

# Required. The connector name of the Firebase SQL Connect connector resource.
connectorId: string

# Optional. If not specified, no generated libraries (i.e. type-safe SDKs) will
# be generated.
generate:
    # Optional.
    javascriptSdk:
        # Path to the directory that will be updated with the latest generated
        # web TypeScript SDK.
        # Required.
        outputDir: string
        # Name of the Javascript package to be created.
        # Required. Example: @dataconnect/generated
        package: string
        # Path to your package.json directory. If specified, the new generated
        # SDK will be installed in this path.
        # Optional. If not provided, the package will not be auto-installed for
        # you.
        packageJsonDir: string
        # Enable React framework bindings.
        # Optional. Default to false.
        react: Boolean
        # Enable Angular framework bindings.
        # Optional. Default to false.
        angular: Boolean
        # Enable and configure client-side caching for the generated SDK.
        # Optional. If the `clientCache` key is not present, caching is disabled.
        clientCache:
            # The maximum age allowed for cached results before fetching fresh
            # values. A value of "0" means that responses are cached, but the
            # client SDK will always fetch fresh values; the cached values are
            # only used when CACHE_ONLY is specified to executeQuery() and as the
            # initial result returned from subscribe().
            # Examples: "0", "30s", "1h30m"
            # Optional. Default: "0"
            maxAge: string
            # Configures how results are to be cached.
            # Optional. Only "memory" is allowed for JavaScript SDKs.
            storage: string
    # Optional.
    adminNodeSdk:
        # Path to the directory that will be updated with the latest generated
        # Node Admin SDK.
        # Required.
        outputDir: string
        # Path to your package.json directory. If specified, the new generated
        # SDK will be installed in this path.
        # Optional. If not provided, the package will not be auto-installed for
        # you.
        packageJsonDir: string
        # Name of the package to be created (for example: @dataconnect/admin-generated).
        # Required.
        package: string
```

## Options / Props

| `firebase.json` key | Meaning | Default |
| --- | --- | --- |
| `dataconnect.source` | Directory of `dataconnect.yaml`; `dataconnect` can be an array for several services | Required |
| `dataconnect.predeploy`, `dataconnect.postdeploy` | Commands before or after a deployment | — |
| `emulators.dataconnect.host` / `port` | Address of the emulator | `localhost` / `9399` |
| `emulators.dataconnect.postgresPort` | Port of the built-in PGlite server | `5432` |
| `emulators.dataconnect.dataDir` | Where PGlite data is kept between runs | — |

| `schemaValidation` | Behavior |
| --- | --- |
| Not set | The CLI asks before required changes, then before optional strict changes |
| `COMPATIBLE` | Only required changes; unused tables and columns stay |
| `STRICT` | The database must match the schema exactly; **unused tables and columns are deleted** |

| Emulator variable | Meaning |
| --- | --- |
| `FIREBASE_DATACONNECT_POSTGRESQL_STRING` | `postgres://` or `postgresql://` connection URI of a PostgreSQL server to use instead of PGlite |

## Notes

- In the YAML files, `string` and `Boolean` stand for values. Replace them, or remove optional keys.
- With `STRICT`, renaming or removing a field can delete data on deployment. Back up the database first.
- With the environment variable set, `postgresPort` and `dataDir` are ignored, the database name comes from `dataconnect.yaml`, and `--import`, `--export-on-exit` and `emulators:export` have no effect for SQL Connect. The emulator does not fall back to PGlite if the connection fails.
- The connection URI contains a password. Set it in the shell or in an ignored file, and never point it at a production database.
- `connector.yaml` also has `dartSdk`, `kotlinSdk` and `swiftSdk` for other platforms.
- Changes made in the console are not copied to the local files.
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/dataconnect/types.ts (key names and placement, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/configuration-reference (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [SQL Connect overview](./overview.md)
- [Admin SDK](./admin-sdk.md)
