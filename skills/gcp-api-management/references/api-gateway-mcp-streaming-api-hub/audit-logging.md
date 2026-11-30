---
source: https://docs.cloud.google.com/api-gateway/docs/audit-logging
---

# API Gateway audit logging

Cloud Audit Logs for API Gateway track administrative and data-access operations on API Gateway resources. Logs can be queried in the Logs Explorer, and the audit log category of each method depends on the `type` of the IAM permission it requires.

## Signature / Usage

### View API Gateway audit logs

In the Logs Explorer, run this query:

```text
protoPayload.serviceName="apigateway.googleapis.com"
```

### Filter for one method

Each method has a filter of the form `protoPayload.methodName="<method>"`, for example `protoPayload.methodName="google.cloud.apigateway.v1.ApiGatewayService.CreateApi"`.

## Options / Props

### Audit log category by permission type

| Permission type | Audit log category |
|---|---|
| `ADMIN_READ`, `DATA_READ`, `DATA_WRITE` | Data Access audit logs |
| `ADMIN_WRITE` | Admin Activity audit logs |

Methods marked (LRO) are long-running operations and usually generate two audit log entries: one when the operation starts and one when it ends.

### `google.cloud.apigateway.v1.ApiGatewayService` and `google.cloud.apigateway.v1beta.ApiGatewayService`

The same methods exist in both `v1` and `v1beta`; the method name is `google.cloud.apigateway.<version>.ApiGatewayService.<Method>`.

| Method | Permission | Type | Audit log | LRO |
|---|---|---|---|---|
| `CreateApi` | `apigateway.apis.create` | `ADMIN_WRITE` | Admin Activity | LRO |
| `CreateApiConfig` | `apigateway.apiconfigs.create` | `ADMIN_WRITE` | Admin Activity | LRO |
| `CreateGateway` | `apigateway.gateways.create` | `ADMIN_WRITE` | Admin Activity | LRO |
| `DeleteApi` | `apigateway.apis.delete` | `ADMIN_WRITE` | Admin Activity | LRO |
| `DeleteApiConfig` | `apigateway.apiconfigs.delete` | `ADMIN_WRITE` | Admin Activity | LRO |
| `DeleteGateway` | `apigateway.gateways.delete` | `ADMIN_WRITE` | Admin Activity | LRO |
| `UpdateApi` | `apigateway.apis.update` | `ADMIN_WRITE` | Admin Activity | LRO |
| `UpdateApiConfig` | `apigateway.apiconfigs.update` | `ADMIN_WRITE` | Admin Activity | LRO |
| `UpdateGateway` | `apigateway.gateways.update` | `ADMIN_WRITE` | Admin Activity | LRO |
| `GetApi` | `apigateway.apis.get` | `ADMIN_READ` | Data Access | No |
| `GetApiConfig` | `apigateway.apiconfigs.get` | `ADMIN_READ` | Data Access | No |
| `GetGateway` | `apigateway.gateways.get` | `ADMIN_READ` | Data Access | No |
| `ListApis` | `apigateway.apis.list` | `ADMIN_READ` | Data Access | No |
| `ListApiConfigs` | `apigateway.apiconfigs.list` | `ADMIN_READ` | Data Access | No |
| `ListGateways` | `apigateway.gateways.list` | `ADMIN_READ` | Data Access | No |

### `google.iam.v1.IAMPolicy`

| Method | Permissions | Type | Audit log |
|---|---|---|---|
| `GetIamPolicy` | `apigateway.apis.getIamPolicy`, `apigateway.gateways.getIamPolicy` | `ADMIN_READ` | Data Access |
| `SetIamPolicy` | `apigateway.apiconfigs.setIamPolicy`, `apigateway.apis.setIamPolicy`, `apigateway.gateways.setIamPolicy` | `ADMIN_WRITE` | Admin Activity |

### `google.longrunning.Operations`

| Method | Permission | Type | Audit log |
|---|---|---|---|
| `CancelOperation` | `apigateway.operations.cancel` | `ADMIN_WRITE` | Admin Activity |
| `DeleteOperation` | `apigateway.operations.delete` | `ADMIN_WRITE` | Admin Activity |
| `GetOperation` | `apigateway.operations.get` | `ADMIN_READ` | Data Access |
| `ListOperations` | `apigateway.operations.list` | `ADMIN_READ` | Data Access |

### Methods that do not produce audit logs

| Method |
|---|
| `google.cloud.location.Locations.GetLocation` |
| `google.cloud.location.Locations.ListLocations` |
| `google.longrunning.Operations.WaitOperation` |

## Notes

- A method might not produce audit logs because it is a high-volume method with significant log generation and storage costs, has low auditing value, or is already covered by another audit or platform log.
- The source also shows the Console steps to open the Logs Explorer. For permission evaluation per method, the source points to the Identity and Access Management documentation for API Gateway; the source also links the Cloud Logging page "Enable Data Access audit logs".
- Distance: audit log concepts, routing and pricing are in `gcp-observability`; IAM roles in `gcp-foundation`. The machine-generated IAM page for `apigateway` is in this skill.
- Source: https://docs.cloud.google.com/api-gateway/docs/audit-logging (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [get-started-app-engine.md](./get-started-app-engine.md)
