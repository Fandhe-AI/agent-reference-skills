---
source: https://firebase.google.com/docs/sql-connect/cli-reference
---

# Firebase CLI for SQL Connect

Commands to set up, emulate, deploy, migrate and generate. The commands keep the old name `dataconnect`.

## Signature / Usage

```bash
firebase init
```

```bash
firebase emulators:start
```

```bash
firebase deploy --only dataconnect:service1:schema,dataconnect:service2
```

```bash
firebase dataconnect:services:list
```

```bash
firebase dataconnect:sql:diff
```

```bash
firebase dataconnect:sql:migrate
```

```bash
firebase dataconnect:sdk:generate --service SERVICE_ID --location LOCATION
```

Save and load emulator data:

Adapted (not in the official docs): the placeholders are written as plain names.

```bash
# Export data from local emulator from a separate terminal
firebase emulators:export --only dataconnect EXPORT_DIRECTORY

# Import data from local directory, here using emulators:exec
firebase emulators:exec ./your-test-script.sh --only dataconnect --import IMPORT_DIRECTORY
```

## Options / Props

| Command | Purpose |
| --- | --- |
| `init dataconnect` | Service, location, Cloud SQL instance |
| `init dataconnect:sdk` | Generated SDK for the apps in the folder |
| `init dataconnect:resolver` | Custom resolver |
| `emulators:start`, `emulators:exec "SCRIPT"` | Local emulator |
| `deploy --only dataconnect` | Schema and connectors of all services |
| `dataconnect:services:list` | Deployed services, schemas, connectors |
| `dataconnect:sql:diff` | Shows the SQL that a migration would run |
| `dataconnect:sql:migrate` | Runs the migration |
| `dataconnect:sql:setup` | Sets up SQL roles; asks whether SQL Connect may migrate |
| `dataconnect:sql:grant --role <role> --email <email>` | Grants `reader`, `writer` or `owner` |
| `dataconnect:sdk:generate [--watch]` | Generates SDKs |
| `dataconnect:execute [file] [operationName]` | Runs an operation as administrator |

| `--only` value | Deploys |
| --- | --- |
| `dataconnect:serviceId` | Schema and connectors of one service |
| `dataconnect:serviceId:schema` | Schema |
| `dataconnect:serviceId:connectorId` | One connector |

| Option | Meaning |
| --- | --- |
| `--service`, `--location` | Needed with several services, or one ID in several locations |
| `-f, --force` | See below |
| `--non-interactive` | No prompts |
| `--json` | Machine-readable output |

| Command | `--force` |
| --- | --- |
| `deploy` | Accepts all warnings and breaking changes, and **deletes connectors that do not fit the new schema**. Does not skip SQL migration prompts |
| `dataconnect:sql:migrate` | Applies all required changes without a prompt, **also destructive ones**. Skips the optional strict changes if `schemaValidation` is not set. Without `--force`, `--non-interactive` stops at a destructive change and changes nothing |

| SQL role | Rights |
| --- | --- |
| `reader` | `SELECT` |
| `writer` | `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` |
| `owner` | All rights on the schema, with `cloudsqlsuperuser` |

## Notes

- **`dataconnect:execute` runs against production** unless `FIREBASE_DATA_CONNECT_EMULATOR_HOST` is set, as in `emulators:exec`. It sends any GraphQL with administrator rights. Read the operation in the file first.
- Run `dataconnect:sql:diff` before `migrate`, and read the statements.
- Granting a SQL role is not enough to connect. The account also needs the IAM role `roles/cloudsql.client`.
- Grant the smallest role. `owner` can change and drop everything in the schema.
- For an existing database with its own migrations, decline the migration question of `dataconnect:sql:setup`. Only `reader` and `writer` are then created.
- `deploy` warns about operations with `PUBLIC`, and with the `USER*` levels if they have no `auth.uid` filter.
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/commands/dataconnect-execute.ts (`dataconnect:execute`, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/dataconnect/schemaMigration.ts (`dataconnect:sql:migrate --force`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/cli-reference (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Deploy schemas and connectors](./manage-schemas-and-connectors.md)
- [Services and databases](./manage-services-and-databases.md)
- [Local emulator](./data-connect-emulator-suite.md)
