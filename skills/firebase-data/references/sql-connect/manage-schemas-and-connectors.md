---
source: https://firebase.google.com/docs/sql-connect/manage-schemas-and-connectors
---

# Deploy schemas and connectors

A deployment migrates the SQL schema, then updates the SQL Connect schema, then the connectors.

## Signature / Usage

Check, migrate, deploy:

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
firebase deploy --only dataconnect
```

Keep unused tables and columns in the database:

```yaml
schema:
  source: "./schema"
  datasource:
    postgresql:
      database: "fdcdb"
      cloudSql:
        instanceId: "YOUR_INSTANCE_ID"
      schemaValidation: "COMPATIBLE"
```

In a pipeline:

```bash
# Will deploy connectors with warning-level changes. If any breaking changes
# are present, the deploy will fail and output any breaking changes
firebase deploy --only dataconnect --non-interactive
```

## Options / Props

| `schemaValidation` | Behavior | Use for |
| --- | --- | --- |
| `COMPATIBLE` | Only required changes. Never drops schemas, tables or columns | Databases with production data |
| `STRICT` | The database matches the schema exactly. **Unused tables and columns are deleted** | New databases in development |
| Not set | Asks for required changes, then for the optional destructive ones | Not given on the page |

| Mode | Schema change | Connector change |
| --- | --- | --- |
| Interactive | Prompts before the SQL runs | Prompts for warnings and breaking changes |
| `deploy --non-interactive` | Never migrates; stops if the database does not fit | Deploys warnings, stops on breaking changes |
| `sql:migrate --non-interactive` | Applies changes that destroy nothing; stops if one is destructive, unless you add `--force` | Not deployed |

| Connector change | Level |
| --- | --- |
| Remove a nullable field from a query without `@retired` | Warning |
| Nullable variable to non-null without a default; non-null column to nullable; `Int` to `Float` | May break clients |
| Remove an operation or a non-null field without `@retired`; add a non-null variable without a default; `String` to `Int` | Breaks clients |

## Notes

- Avoid `--force` in pipelines. `deploy --force` deletes incompatible connectors, and `sql:migrate --force` runs all required SQL without a question, also destructive SQL.
- Remove a field in steps: first from the connectors, then from the apps, and from the schema last.
- Installed apps keep calling the old operations. Mark an operation or a field `@retired` to hide it from new SDKs while the server still supports it.
- To roll back, deploy the earlier code again. Deleted data does not come back; make a Cloud SQL backup before a destructive migration.
- In compatible mode, a non-null column that is not in the schema loses its `NOT NULL` constraint, so that inserts still work.
- Schema source files and connector source files are limited to 800 KB.
- Source: https://firebase.google.com/docs/sql-connect/cli-reference (levels of connector changes, non-interactive mode, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/directive (`@retired`, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/dataconnect/schemaMigration.ts (`dataconnect:sql:migrate --force`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/manage-schemas-and-connectors (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase CLI](./cli-reference.md)
- [Configuration files](./configuration-reference.md)
- [Schemas](./schemas-guide.md)
