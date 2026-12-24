---
source: https://firebase.google.com/docs/sql-connect/cloud-audit-logs
---

# Cloud Audit Logs for SQL Connect

SQL Connect writes audit logs for changes of services and for data access by administrators.

## Signature / Usage

Query in the Logs Explorer:

```text
protoPayload.serviceName="firebasedataconnect.googleapis.com"
```

One method:

```text
protoPayload.methodName="google.firebase.dataconnect.v1.FirebaseDataConnect.CreateConnector"
```

## Options / Props

Prefix `google.firebase.dataconnect.v1.FirebaseDataConnect.`:

| Methods | Log type | Permission |
| --- | --- | --- |
| `CreateService`, `UpdateService`, `DeleteService` | Admin Activity | `firebasedataconnect.services.create`, `.update`, `.delete` (`ADMIN_WRITE`) |
| `CreateSchema`, `UpdateSchema`, `DeleteSchema` | Admin Activity | `firebasedataconnect.schemas.create`, `.update`, `.delete` (`ADMIN_WRITE`) |
| `CreateConnector`, `UpdateConnector`, `DeleteConnector` | Admin Activity | `firebasedataconnect.connectors.create`, `.update`, `.delete` (`ADMIN_WRITE`) |
| `Get...`, `List...` of these resources | Data Access | `.get`, `.list` (`ADMIN_READ`) |

Prefix `google.firebase.dataconnect.v1.GraphqlService.`:

| Method | Log type | Permission |
| --- | --- | --- |
| `ExecuteGraphql` | Data Access | `firebasedataconnect.services.executeGraphql` (`DATA_WRITE`) |
| `ExecuteGraphqlRead` | Data Access | `firebasedataconnect.services.executeGraphqlRead` (`DATA_READ`) |
| `ImpersonateMutation` | Data Access | `firebasedataconnect.connectors.impersonateMutation` (`DATA_WRITE`) |
| `ImpersonateQuery` | Data Access | `firebasedataconnect.connectors.impersonateQuery` (`DATA_READ`) |
| `IntrospectGraphql` | Data Access | `firebasedataconnect.services.introspectGraphql` (`ADMIN_READ`) |

Prefix `google.firebase.dataconnect.v1.AgentService.`:

| Method | Log type | Permission |
| --- | --- | --- |
| `GenerateQuery`, `GenerateSchema` | Data Access | `firebasedataconnect.services.generateQuery`, `.generateSchema` (`DATA_READ`) |

## Notes

- Create, update and delete are long-running operations. They usually write two entries, one at the start and one at the end.
- Data Access logs must be enabled in Cloud Logging, and Cloud Logging charges for the volume.
- The same methods exist with `v1beta` and `v1alpha` instead of `v1`. Filter by service name to get all of them.
- The list has no method for operations that app users call through a connector.
- Source: https://cloud.google.com/logging/docs/audit/configure-data-access (enabling Data Access logs, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/cloud-audit-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [IAM roles](./iam-configuration.md)
- [Services and databases](./manage-services-and-databases.md)
