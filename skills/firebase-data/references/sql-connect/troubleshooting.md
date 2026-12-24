---
source: https://firebase.google.com/docs/sql-connect/troubleshooting
---

# Troubleshooting

Errors of SQL Connect in expressions, authorization, SQL, compilation, migration and the emulator.

## Signature / Usage

An omitted optional variable and a string user ID, handled correctly:

```graphql
# schema.gql
type User @table {
  # Broken: id: UUID! -> Failed to compute UUID_Expr (auth.uid is a string identifier, typically 28 chars, not a UUID)
  id: String!
  nickname: String
}

# mutations.gql
mutation UpsertUser($nickname: String) @auth(level: USER) {
  user_upsert(data: {
    id_expr: "auth.uid",
    # Broken: nickname_expr: "vars.nickname != null ? vars.nickname : 'Anonymous'"
    # Error: Failed to compute String_Expr ($nickname is missing)
    nickname_expr: "has(vars.nickname) && vars.nickname != null ? vars.nickname : 'Anonymous'"
  })
}
```

A data variable with the fields that a client can set:

```graphql
mutation UpdateProfile(
  # Broken: $data: User_Data! -> INSECURE: On $data: missing @allow(fields) directive on Data variable
  $data: User_Data! @allow(fields: "nickname")
) @auth(level: USER) {
  user_update(key: { id_expr: "auth.uid" }, data: $data)
}
```

## Options / Props

### Where the details are

| Surface | `errors[].extensions.debugDetails` |
| --- | --- |
| Console, query runner with impersonation | Included |
| Local emulator, VS Code Run (Local) | Included; see `dataconnect-debug.log` too |
| Client SDKs in production | Removed |
| Direct REST or gRPC | Included without impersonation, or with `extensions.impersonate.includeDebugDetails: true` |

### Authentication and authorization

| Message | Status | Action |
| --- | --- | --- |
| `invalid Firebase Auth Credentials` | 401 | Refresh the ID token. An invalid token is rejected even for `PUBLIC` |
| `Firebase App Check token is invalid.` | 401 | Initialize App Check |
| `this operation requires a signed-in user` | 401 | Sign in at the level that the operation needs |
| `you are not authorized to perform this operation` | 403 | Add `@auth`; without it the level is `NO_ACCESS` |
| `permission denied (aborted)` | 200, `PERMISSION_DENIED` | A `@check` failed. Read `debugDetails` |

### Requests and SQL

| Message | Code | Action |
| --- | --- | --- |
| `operation "NAME" not found` | `NOT_FOUND` | Deploy the connector, generate the SDK again |
| `$VAR ... is missing` | `INVALID_ARGUMENT` | Send all required variables in the right format |
| `violates SQL unique constraint` | `ALREADY_EXISTS` | Use another value, or `_upsert` / `_update` limited by `auth.uid` |
| `violates SQL foreign key constraint` | `FAILED_PRECONDITION` | Create the parent first; delete the children first |
| `violates SQL not-null constraint`, `violates SQL check constraint` | `FAILED_PRECONDITION` | Send a valid value |
| `Invalid SQL statement` | `FAILED_PRECONDITION` | The database differs from the schema. Deploy, or migrate |
| `SQL execution timed out` | `DEADLINE_EXCEEDED` | Optimize, add an index |
| `deadlock detected`, `serialization failure` | `ABORTED` | Retry with backoff |
| `Too many connections` | `UNAVAILABLE` | Retry with backoff, or a larger instance |
| `Database connection rate limit exceeded` | `RESOURCE_EXHAUSTED` | Fewer bursts, client cache, narrower `@refresh` |
| `Database instance is not available` | `FAILED_PRECONDITION` | Check the state of the instance and `instanceId` |
| `Database authentication failed` | `FAILED_PRECONDITION` | Restore `roles/firebasedataconnect.serviceAgent` of the service agent |
| `insufficient privilege` | `FAILED_PRECONDITION` | `firebase dataconnect:sql:setup`, or `dataconnect:sql:grant` |

### Compiler

| Message | Action |
| --- | --- |
| `Unsupported type ID. Did you mean UUID or String?` | Use `UUID` or `String` |
| `one of (id, key, first) must be set` | Add one of them |
| `Should be annotated with @table or @view` | Add one of the directives |
| `type name must not contain '_'` | Use PascalCase and `@table(name:)` |
| `MISSING_JOIN_TABLE_KEY` | Add `@table(key: ["first", "second"])` |
| `missing @allow(fields) directive on Data variable` | Add `@allow(fields: "...")` |
| `@check is disallowed on side-effect fields unless the operation has @transaction` | Add `@transaction` |
| ``must specify `where: TYPE_Filter` or `all = true` `` | Add `where`. Keep `all: true` for `NO_ACCESS` operations |

### Deployment

| Message | Action |
| --- | --- |
| `INCOMPATIBLE_SCHEMA` | `dataconnect:sql:diff`, then `dataconnect:sql:migrate` |
| `INACCESSIBLE_SCHEMA` | Start the instance, run `dataconnect:sql:setup` |
| `INCOMPATIBLE_CONNECTOR` | Update or remove the connector that the schema breaks |
| `MISSING_SCHEMA`, `MISSING_DATASOURCE` | Deploy, or link a Cloud SQL instance |
| `EPHEMERAL_DATABASE:` | The temporary database ends after 24 hours; check the state of the Cloud SQL instance |
| `operation "NAME" is missing @auth directive` | Add `@auth`, with `NO_ACCESS` for admin-only operations |
| `operation "NAME" was removed` | Restore it, or mark it with `@retired` first |
| `lacks proper authorization based on "auth.uid"` | Limit the operation by `auth.uid`, or give an `insecureReason` |

### Emulator

| Problem | Action |
| --- | --- |
| Port `9399` or `5432` in use | Stop the other process, or set `emulators.dataconnect.port` / `postgresPort` |
| Admin SDK reaches production | Set `DATA_CONNECT_EMULATOR_HOST="127.0.0.1:9399"` |
| Damaged local data | Stop the emulator, delete `dataconnect/.dataconnect/pgliteData` or the folder in `dataDir` |
| `FIREBASE_DATACONNECT_POSTGRESQL_STRING` fails | Check the URI, `CREATEDB`, the extensions `uuid-ossp` and `pgvector`; add `?sslmode=disable` only for a local server without TLS |

## Notes

- Execution errors come with HTTP 200, so check `errors[]`. Rejections before the execution have the status 401, 403 or 404. On streams, all errors are in `StreamResponse.errors[]`.
- Do not send `debugDetails` to clients and do not set `includeDebugDetails: true` in user-facing code. The field can show SQL, parameters and `@redact` fields.
- After `SQL execution timed out` or `Database connection lost`, the commit state is unknown. Check the data before you retry a mutation that is not idempotent. `ABORTED` is safe to retry for one-step and `@transaction` mutations.
- `has(vars.VAR)` is needed for optional variables. `vars.VAR != null` alone fails when the client leaves out the variable.
- Admin SDK calls without impersonation bypass `@auth`, and `auth` is null in expressions.
- `firebase deploy --only dataconnect --force` skips the security prompts and deletes incompatible connectors. Read the messages first.
- Source: https://firebase.google.com/docs/sql-connect/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Authorization and security](./authorization-and-security.md)
- [Expressions (CEL)](./cel-reference.md)
- [Local emulator](./data-connect-emulator-suite.md)
- [Deploy schemas and connectors](./manage-schemas-and-connectors.md)
