---
source: https://firebase.google.com/docs/functions/cloud-audit-logs
---

# Cloud Functions audit logging

Cloud Audit Logs record administrative and data-access operations of the `cloudfunctions.googleapis.com` API, which manages both 1st gen (`v1`) and 2nd gen (`v2`) functions.

## Signature / Usage

> [!NOTE]
> **Note:** 2nd gen functions run on Cloud Run, so operations on the underlying Cloud Run services are also recorded in [Cloud Run audit logs](https://cloud.google.com/run/docs/audit-logging).

To view the Cloud Functions audit logs, open the [Logs Explorer](https://console.cloud.google.com/logs/query), paste the following into the **Query** field, and click **Run query**:

```text
    protoPayload.serviceName="cloudfunctions.googleapis.com"

```

To filter for one method, use its full name, for example:

```text
protoPayload.methodName="google.cloud.functions.v1.CloudFunctionsService.CallFunction"
```
Methods that require an IAM permission of type `DATA_READ`, `DATA_WRITE`, or `ADMIN_READ` generate [Data Access](https://cloud.google.com/logging/docs/audit#data-access) audit logs. Methods that require `ADMIN_WRITE` generate [Admin Activity](https://cloud.google.com/logging/docs/audit#admin-activity) audit logs. Long-running operations (LRO) usually generate two entries: one when the operation starts and another when it ends ([details](https://cloud.google.com/logging/docs/audit/understanding-audit-logs#lro)).

### Methods that don't produce audit logs

- `google.cloud.functions.v1.CloudFunctionsService.TestIamPermissions`
- `google.longrunning.Operations.WaitOperation`

## Options / Props

| Method | Permission | Permission type | Audit log type | LRO | API |
|---|---|---|---|---|---|
| `CallFunction` | `cloudfunctions.functions.call` | `DATA_READ` | Data access | No | v1 |
| `CreateFunction` | `cloudfunctions.functions.create` | `ADMIN_WRITE` | Admin activity | Yes | v1, v2, v2alpha, v2beta |
| `DeleteFunction` | `cloudfunctions.functions.delete` | `ADMIN_WRITE` | Admin activity | Yes | v1, v2, v2alpha, v2beta |
| `GenerateDownloadUrl` | `cloudfunctions.functions.sourceCodeGet` | `ADMIN_READ` | Data access | No | v1, v2, v2alpha, v2beta |
| `GenerateUploadUrl` | `cloudfunctions.functions.sourceCodeSet` | `ADMIN_WRITE` | Data access | No | v1 |
| `GetFunction` | `cloudfunctions.functions.get` | `ADMIN_READ` | Data access | No | v1, v2, v2alpha, v2beta |
| `GetIamPolicy` | `cloudfunctions.functions.getIamPolicy` | `ADMIN_READ` | Data access | No | v1, iam.v1.IAMPolicy |
| `ListFunctions` | `cloudfunctions.functions.list` | `ADMIN_READ` | Data access | No | v1, v2, v2alpha, v2beta |
| `SetIamPolicy` | `cloudfunctions.functions.setIamPolicy` | `ADMIN_WRITE` | Admin activity | No | v1, iam.v1.IAMPolicy |
| `UpdateFunction` | `cloudfunctions.functions.update` | `ADMIN_WRITE` | Admin activity | Yes | v1, v2, v2alpha, v2beta |
| `AbortFunctionUpgrade` | `cloudfunctions.functions.generationUpgrade` | `ADMIN_WRITE` | Admin activity | Yes | v2, v2alpha, v2beta |
| `CommitFunctionUpgrade` | `cloudfunctions.functions.generationUpgrade` | `ADMIN_WRITE` | Admin activity | Yes | v2, v2alpha, v2beta |
| `CommitFunctionUpgradeAsGen2` | `cloudfunctions.functions.generationUpgrade` | `ADMIN_WRITE` | Admin activity | Yes | v2, v2alpha, v2beta |
| `DetachFunction` | `cloudfunctions.functions.generationUpgrade` | `ADMIN_WRITE` | Admin activity | Yes | v2, v2alpha, v2beta |
| `GenerateUploadUrl` | `cloudfunctions.functions.generateUploadUrl` | `ADMIN_WRITE` | Admin activity | No | v2, v2alpha, v2beta |
| `RedirectFunctionUpgradeTraffic` | `cloudfunctions.functions.generationUpgrade` | `ADMIN_WRITE` | Admin activity | Yes | v2, v2alpha, v2beta |
| `RollbackFunctionUpgradeTraffic` | `cloudfunctions.functions.generationUpgrade` | `ADMIN_WRITE` | Admin activity | Yes | v2, v2alpha, v2beta |
| `SetupFunctionUpgradeConfig` | `cloudfunctions.functions.generationUpgrade` | `ADMIN_WRITE` | Admin activity | Yes | v2, v2alpha, v2beta |
| `ListLocations` | `cloudfunctions.locations.list` | `ADMIN_READ` | Data access | No | cloud.location.Locations |
| `GetOperation` | `cloudfunctions.operations.get` | `ADMIN_READ` | Data access | No | longrunning.Operations |
| `ListOperations` | `cloudfunctions.operations.list` | `ADMIN_READ` | Data access | No | longrunning.Operations |

## Notes

- The API column lists the service versions with the method: `v1` is `google.cloud.functions.v1.CloudFunctionsService`; `v2`, `v2alpha`, and `v2beta` are `google.cloud.functions.<version>.FunctionService`; other entries are the services `google.<name>`. `GetIamPolicy` (both `google.cloud.functions.v1.CloudFunctionsService` and `iam.v1.IAMPolicy`) and `SetIamPolicy` of `iam.v1.IAMPolicy` appear in filters as the bare method name.
- The official page is internally inconsistent: the `v1` `GenerateUploadUrl` is listed as a Data access log although its permission type is `ADMIN_WRITE`, which the page's own rule maps to Admin Activity. The table keeps the per-method values as published.
- Data Access audit logs are [not all enabled by default](https://cloud.google.com/logging/docs/audit/configure-data-access). For Cloud Audit Logs itself (configuration, routing, pricing), see the `gcp-observability` skill.
- Source: https://firebase.google.com/docs/functions/cloud-audit-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Write and view logs](./writing-and-viewing-logs.md)
- [Quotas and limits](./quotas.md)
