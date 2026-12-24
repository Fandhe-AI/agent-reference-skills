---
source:
  - https://serviceusage.googleapis.com/$discovery/rest?version=v1
  - https://serviceusage.googleapis.com/$discovery/rest?version=v1beta1
---

# Service Usage API REST API (serviceusage)

## Signature / Usage

Base URL: `https://serviceusage.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `serviceusage.operations.cancel`

- Versions: v1
- `POST https://serviceusage.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `CancelOperationRequest`; Response: `Empty`

### `serviceusage.operations.delete`

- Versions: v1
- `DELETE https://serviceusage.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: —; Response: `Empty`

### `serviceusage.operations.get`

- Versions: v1, v1beta1
- `GET https://serviceusage.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: —; Response: `Operation`

### `serviceusage.operations.list`

- Versions: v1, v1beta1
- `GET https://serviceusage.googleapis.com/v1/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: —; Response: `ListOperationsResponse`

### `serviceusage.services.batchEnable`

- Versions: v1, v1beta1
- `POST https://serviceusage.googleapis.com/v1/{+parent}/services:batchEnable`
- Enable multiple services on a project. The operation is atomic: if enabling any service fails, then the entire batch fails, and no state changes occur. To enable a single service, use the `EnableService` method instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `BatchEnableServicesRequest`; Response: `Operation`

### `serviceusage.services.batchGet`

- Versions: v1
- `GET https://serviceusage.googleapis.com/v1/{+parent}/services:batchGet`
- Returns the service configurations and enabled states for a given list of services.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `BatchGetServicesResponse`

### `serviceusage.services.consumerQuotaMetrics.get`

- Versions: v1beta1
- `GET https://serviceusage.googleapis.com/v1beta1/{+name}`
- Retrieves a summary of quota information for a specific quota metric
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ConsumerQuotaMetric`

### `serviceusage.services.consumerQuotaMetrics.importAdminOverrides`

- Versions: v1beta1
- `POST https://serviceusage.googleapis.com/v1beta1/{+parent}/consumerQuotaMetrics:importAdminOverrides`
- Creates or updates multiple admin overrides atomically, all on the same consumer, but on many different metrics or limits. The name field in the quota override message should not be set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `ImportAdminOverridesRequest`; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.importConsumerOverrides`

- Versions: v1beta1
- `POST https://serviceusage.googleapis.com/v1beta1/{+parent}/consumerQuotaMetrics:importConsumerOverrides`
- Creates or updates multiple consumer overrides atomically, all on the same consumer, but on many different metrics or limits. The name field in the quota override message should not be set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `ImportConsumerOverridesRequest`; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.create`

- Versions: v1beta1
- `POST https://serviceusage.googleapis.com/v1beta1/{+parent}/adminOverrides`
- Creates an admin override. An admin override is applied by an administrator of a parent folder or parent organization of the consumer receiving the override. An admin override is intended to limit the amount of quota the consumer can use out of the total quota pool allocated to all children of the folder or organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `QuotaOverride`; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.delete`

- Versions: v1beta1
- `DELETE https://serviceusage.googleapis.com/v1beta1/{+name}`
- Deletes an admin override.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: —; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.list`

- Versions: v1beta1
- `GET https://serviceusage.googleapis.com/v1beta1/{+parent}/adminOverrides`
- Lists all admin overrides on this limit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListAdminOverridesResponse`

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.patch`

- Versions: v1beta1
- `PATCH https://serviceusage.googleapis.com/v1beta1/{+name}`
- Updates an admin override.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `QuotaOverride`; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.create`

- Versions: v1beta1
- `POST https://serviceusage.googleapis.com/v1beta1/{+parent}/consumerOverrides`
- Creates a consumer override. A consumer override is applied to the consumer on its own authority to limit its own quota usage. Consumer overrides cannot be used to grant more quota than would be allowed by admin overrides, producer overrides, or the default limit of the service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `QuotaOverride`; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.delete`

- Versions: v1beta1
- `DELETE https://serviceusage.googleapis.com/v1beta1/{+name}`
- Deletes a consumer override.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: —; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.list`

- Versions: v1beta1
- `GET https://serviceusage.googleapis.com/v1beta1/{+parent}/consumerOverrides`
- Lists all consumer overrides on this limit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListConsumerOverridesResponse`

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.patch`

- Versions: v1beta1
- `PATCH https://serviceusage.googleapis.com/v1beta1/{+name}`
- Updates a consumer override.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `QuotaOverride`; Response: `Operation`

### `serviceusage.services.consumerQuotaMetrics.limits.get`

- Versions: v1beta1
- `GET https://serviceusage.googleapis.com/v1beta1/{+name}`
- Retrieves a summary of quota information for a specific quota limit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ConsumerQuotaLimit`

### `serviceusage.services.consumerQuotaMetrics.list`

- Versions: v1beta1
- `GET https://serviceusage.googleapis.com/v1beta1/{+parent}/consumerQuotaMetrics`
- Retrieves a summary of all quota information visible to the service consumer, organized by service metric. Each metric includes information about all of its defined limits. Each limit includes the limit configuration (quota unit, preciseness, default value), the current effective limit value, and all of the overrides applied to the limit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListConsumerQuotaMetricsResponse`

### `serviceusage.services.disable`

- Versions: v1, v1beta1
- `POST https://serviceusage.googleapis.com/v1/{+name}:disable`
- Disable a service so that it can no longer be used with a project. This prevents unintended usage that may cause unexpected billing charges or security leaks. It is not valid to call the disable method on a service that is not currently enabled. Callers will receive a `FAILED_PRECONDITION` status if the target service is not currently enabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: [`DisableServiceRequest` (v1)](../../rest-schemas/serviceusage/serviceusage-1.md#disableservicerequest), [`DisableServiceRequest` (v1beta1)](../../rest-schemas/serviceusage/serviceusage-1.md#disableservicerequest-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `checkIfServiceHasUsage`, `disableDependentServices` (v1 only). Send only the fields of the version you call.

### `serviceusage.services.enable`

- Versions: v1, v1beta1
- `POST https://serviceusage.googleapis.com/v1/{+name}:enable`
- Enable a service so that it can be used with a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: `EnableServiceRequest`; Response: `Operation`

### `serviceusage.services.generateServiceIdentity`

- Versions: v1beta1
- `POST https://serviceusage.googleapis.com/v1beta1/{+parent}:generateServiceIdentity`
- Generates service identity for service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/service.management`
- Request: —; Response: `Operation`

### `serviceusage.services.get`

- Versions: v1, v1beta1
- `GET https://serviceusage.googleapis.com/v1/{+name}`
- Returns the service configuration and enabled state for a given service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleApiServiceusageV1Service` (v1)](../../rest-schemas/serviceusage/serviceusage-1.md#googleapiserviceusagev1service), [`Service` (v1beta1)](../../rest-schemas/serviceusage/serviceusage-1.md#service)

### `serviceusage.services.list`

- Versions: v1, v1beta1
- `GET https://serviceusage.googleapis.com/v1/{+parent}/services`
- List all services available to the specified project, and the current state of those services with respect to the project. The list includes all public services, all services for which the calling user has the `servicemanagement.services.bind` permission, and all services that have already been enabled on the project. The list can be filtered to only include services in a specific state, for example to only include services enabled on the project. WARNING: If you need to query enabled services frequently or across an organization, you should use Cloud Asset Inventory API (https://cloud.google.com/asset-inventory/docs/apis), which provides higher throughput and richer filtering capability.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`ListServicesResponse` (v1)](../../rest-schemas/serviceusage/serviceusage-1.md#listservicesresponse), [`ListServicesResponse` (v1beta1)](../../rest-schemas/serviceusage/serviceusage-1.md#listservicesresponse-v1beta1)

### Example request

Generated from the Discovery entry of `serviceusage.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/operations/OPERATION HTTP/1.1
Host: serviceusage.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `serviceusage.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `serviceusage.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `serviceusage.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `serviceusage.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | The standard list filter. |
| `name` | query | string | no | The name of the operation's parent resource. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. |

### `serviceusage.services.batchEnable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent to enable services on. An example name would be: `projects/123` where `123` is the project number. The `BatchEnableServices` method currently only supports projects. |

### `serviceusage.services.batchGet` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent to retrieve services from. If this is set, the parent of all of the services specified in `names` must match this field. An example name would be: `projects/123` where `123` is the project number. The `BatchGetServices` method currently only supports projects. |
| `names` | query | repeated string | no | Names of the services to retrieve. An example name would be: `projects/123/services/serviceusage.googleapis.com` where `123` is the project number. A single request can get a maximum of 30 services at a time. |

### `serviceusage.services.consumerQuotaMetrics.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the quota. An example name would be: `projects/123/services/serviceusage.googleapis.com/consumerQuotaMetrics/serviceusage.googleapis.com%2Fmutate_requests`. Format for this method (from its `flatPath`): `{v1beta1Id}/{v1beta1Id1}/services/{servicesId}/consumerQuotaMetrics/{consumerQuotaMetricsId}`. |
| `view` | query | string enum | no | Specifies the level of detail for quota information in the response. Values: `QUOTA_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `serviceusage.services.consumerQuotaMetrics.importAdminOverrides` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The resource name of the consumer. An example name would be: `projects/123/services/compute.googleapis.com` |

### `serviceusage.services.consumerQuotaMetrics.importConsumerOverrides` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The resource name of the consumer. An example name would be: `projects/123/services/compute.googleapis.com` |

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The resource name of the parent quota limit, returned by a ListConsumerQuotaMetrics or GetConsumerQuotaMetric call. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion` |
| `force` | query | boolean | no | Whether to force the creation of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request. QuotaSafetyCheck lists all such validations. If force is set to true, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. |
| `forceOnly` | query | repeated string enum | no | The list of quota safety checks to ignore before the override mutation. Unlike 'force' field that ignores all the quota safety checks, the 'force_only' field ignores only the specified checks; other checks are still enforced. The 'force' and 'force_only' fields cannot both be set. If force_only is specified, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. Values: `QUOTA_SAFETY_CHECK_UNSPECIFIED`, `LIMIT_DECREASE_BELOW_USAGE`, `LIMIT_DECREASE_PERCENTAGE_TOO_HIGH`. |

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the override to delete. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion/adminOverrides/4a3f2c1d`. Format for this method (from its `flatPath`): `{v1beta1Id}/{v1beta1Id1}/services/{servicesId}/consumerQuotaMetrics/{consumerQuotaMetricsId}/limits/{limitsId}/adminOverrides/{adminOverridesId}`. |
| `force` | query | boolean | no | Whether to force the deletion of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request. QuotaSafetyCheck lists all such validations. If force is set to true, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. |
| `forceOnly` | query | repeated string enum | no | The list of quota safety checks to ignore before the override mutation. Unlike 'force' field that ignores all the quota safety checks, the 'force_only' field ignores only the specified checks; other checks are still enforced. The 'force' and 'force_only' fields cannot both be set. If force_only is specified, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. Values: `QUOTA_SAFETY_CHECK_UNSPECIFIED`, `LIMIT_DECREASE_BELOW_USAGE`, `LIMIT_DECREASE_PERCENTAGE_TOO_HIGH`. |

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The resource name of the parent quota limit, returned by a ListConsumerQuotaMetrics or GetConsumerQuotaMetric call. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion` |
| `pageSize` | query | integer (int32) | no | Requested size of the next page of data. |
| `pageToken` | query | string | no | Token identifying which result to start with; returned by a previous list call. In the REST JSON response the field is `nextPageToken` (`ListAdminOverridesResponse`); pass its value as `pageToken`. |

### `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the override to update. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion/adminOverrides/4a3f2c1d`. Format for this method (from its `flatPath`): `{v1beta1Id}/{v1beta1Id1}/services/{servicesId}/consumerQuotaMetrics/{consumerQuotaMetricsId}/limits/{limitsId}/adminOverrides/{adminOverridesId}`. |
| `force` | query | boolean | no | Whether to force the update of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request. QuotaSafetyCheck lists all such validations. If force is set to true, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. |
| `forceOnly` | query | repeated string enum | no | The list of quota safety checks to ignore before the override mutation. Unlike 'force' field that ignores all the quota safety checks, the 'force_only' field ignores only the specified checks; other checks are still enforced. The 'force' and 'force_only' fields cannot both be set. If force_only is specified, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. Values: `QUOTA_SAFETY_CHECK_UNSPECIFIED`, `LIMIT_DECREASE_BELOW_USAGE`, `LIMIT_DECREASE_PERCENTAGE_TOO_HIGH`. |
| `updateMask` | query | string (google-fieldmask) | no | Update only the specified fields of the override. If unset, all fields will be updated. |

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The resource name of the parent quota limit, returned by a ListConsumerQuotaMetrics or GetConsumerQuotaMetric call. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion` |
| `force` | query | boolean | no | Whether to force the creation of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request. QuotaSafetyCheck lists all such validations. If force is set to true, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. |
| `forceOnly` | query | repeated string enum | no | The list of quota safety checks to ignore before the override mutation. Unlike 'force' field that ignores all the quota safety checks, the 'force_only' field ignores only the specified checks; other checks are still enforced. The 'force' and 'force_only' fields cannot both be set. If force_only is specified, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. Values: `QUOTA_SAFETY_CHECK_UNSPECIFIED`, `LIMIT_DECREASE_BELOW_USAGE`, `LIMIT_DECREASE_PERCENTAGE_TOO_HIGH`. |

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the override to delete. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion/consumerOverrides/4a3f2c1d`. Format for this method (from its `flatPath`): `{v1beta1Id}/{v1beta1Id1}/services/{servicesId}/consumerQuotaMetrics/{consumerQuotaMetricsId}/limits/{limitsId}/consumerOverrides/{consumerOverridesId}`. |
| `force` | query | boolean | no | Whether to force the deletion of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request. QuotaSafetyCheck lists all such validations. If force is set to true, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. |
| `forceOnly` | query | repeated string enum | no | The list of quota safety checks to ignore before the override mutation. Unlike 'force' field that ignores all the quota safety checks, the 'force_only' field ignores only the specified checks; other checks are still enforced. The 'force' and 'force_only' fields cannot both be set. If force_only is specified, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. Values: `QUOTA_SAFETY_CHECK_UNSPECIFIED`, `LIMIT_DECREASE_BELOW_USAGE`, `LIMIT_DECREASE_PERCENTAGE_TOO_HIGH`. |

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The resource name of the parent quota limit, returned by a ListConsumerQuotaMetrics or GetConsumerQuotaMetric call. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion` |
| `pageSize` | query | integer (int32) | no | Requested size of the next page of data. |
| `pageToken` | query | string | no | Token identifying which result to start with; returned by a previous list call. In the REST JSON response the field is `nextPageToken` (`ListConsumerOverridesResponse`); pass its value as `pageToken`. |

### `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the override to update. An example name would be: `projects/123/services/compute.googleapis.com/consumerQuotaMetrics/compute.googleapis.com%2Fcpus/limits/%2Fproject%2Fregion/consumerOverrides/4a3f2c1d`. Format for this method (from its `flatPath`): `{v1beta1Id}/{v1beta1Id1}/services/{servicesId}/consumerQuotaMetrics/{consumerQuotaMetricsId}/limits/{limitsId}/consumerOverrides/{consumerOverridesId}`. |
| `force` | query | boolean | no | Whether to force the update of the quota override. Setting the force parameter to 'true' ignores all quota safety checks that would fail the request. QuotaSafetyCheck lists all such validations. If force is set to true, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. |
| `forceOnly` | query | repeated string enum | no | The list of quota safety checks to ignore before the override mutation. Unlike 'force' field that ignores all the quota safety checks, the 'force_only' field ignores only the specified checks; other checks are still enforced. The 'force' and 'force_only' fields cannot both be set. If force_only is specified, it is recommended to include a case id in "X-Goog-Request-Reason" header when sending the request. Values: `QUOTA_SAFETY_CHECK_UNSPECIFIED`, `LIMIT_DECREASE_BELOW_USAGE`, `LIMIT_DECREASE_PERCENTAGE_TOO_HIGH`. |
| `updateMask` | query | string (google-fieldmask) | no | Update only the specified fields of the override. If unset, all fields will be updated. |

### `serviceusage.services.consumerQuotaMetrics.limits.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the quota limit. Use the quota limit resource name returned by previous ListConsumerQuotaMetrics and GetConsumerQuotaMetric API calls. Format for this method (from its `flatPath`): `{v1beta1Id}/{v1beta1Id1}/services/{servicesId}/consumerQuotaMetrics/{consumerQuotaMetricsId}/limits/{limitsId}`. |
| `view` | query | string enum | no | Specifies the level of detail for quota information in the response. Values: `QUOTA_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `serviceusage.services.consumerQuotaMetrics.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent of the quotas resource. Some example names would be: `projects/123/services/serviceconsumermanagement.googleapis.com` `folders/345/services/serviceconsumermanagement.googleapis.com` `organizations/456/services/serviceconsumermanagement.googleapis.com` |
| `pageSize` | query | integer (int32) | no | Requested size of the next page of data. |
| `pageToken` | query | string | no | Token identifying which result to start with; returned by a previous list call. In the REST JSON response the field is `nextPageToken` (`ListConsumerQuotaMetricsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Specifies the level of detail for quota information in the response. Values: `QUOTA_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `serviceusage.services.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the consumer and service to disable the service on. The enable and disable methods currently only support projects. An example name would be: `projects/123/services/serviceusage.googleapis.com` where `123` is the project number. |

### `serviceusage.services.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the consumer and service to enable the service on. The `EnableService` and `DisableService` methods currently only support projects. Enabling a service requires that the service is public or is shared with the user enabling the service. An example name would be: `projects/123/services/serviceusage.googleapis.com` where `123` is the project number. |

### `serviceusage.services.generateServiceIdentity` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Name of the consumer and service to generate an identity for. The `GenerateServiceIdentity` methods currently support projects, folders, organizations. Example parents would be: `projects/123/services/example.googleapis.com` `folders/123/services/example.googleapis.com` `organizations/123/services/example.googleapis.com` |

### `serviceusage.services.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the consumer and service to get the `ConsumerState` for. An example name would be: `projects/123/services/serviceusage.googleapis.com` where `123` is the project number. Format for this method (from its `flatPath`): `{v1Id}/{v1Id1}/services/{servicesId}`. |

### `serviceusage.services.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent to search for services on. An example name would be: `projects/123` where `123` is the project number. |
| `filter` | query | string | no | Only list services that conform to the given filter. The allowed filter strings are `state:ENABLED` and `state:DISABLED`. |
| `pageSize` | query | integer (int32) | no | Requested size of the next page of data. Requested page size cannot exceed 200. If not set, the default page size is 50. |
| `pageToken` | query | string | no | Token identifying which result to start with, which is returned by a previous list call. In the REST JSON response the field is `nextPageToken` (`ListServicesResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `serviceusage` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/serviceusage.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261110) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/serviceusage.v1.json, v1beta1 (revision 20261110) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/serviceusage.v1beta1.json). Resources on this page: operations, services.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/serviceusage/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of `serviceusage.operations.list`, `serviceusage.services.consumerQuotaMetrics.limits.adminOverrides.list`, `serviceusage.services.consumerQuotaMetrics.limits.consumerOverrides.list`, `serviceusage.services.consumerQuotaMetrics.list` and `serviceusage.services.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Deprecated in v1beta1 only (`deprecated: true` in the v1beta1 Discovery document, not in the v1 one): `serviceusage.services.batchEnable`, `serviceusage.services.disable`, `serviceusage.services.enable`, `serviceusage.services.get`, `serviceusage.services.list`. Call the v1 methods.
- Source: https://serviceusage.googleapis.com/$discovery/rest?version=v1, https://serviceusage.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
