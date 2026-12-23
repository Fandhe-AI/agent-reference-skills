---
source:
  - https://networkmanagement.googleapis.com/$discovery/rest?version=v1
  - https://networkmanagement.googleapis.com/$discovery/rest?version=v1beta1
---

# Network Management API REST API (networkmanagement)

## Signature / Usage

Base URL: `https://networkmanagement.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `networkmanagement.organizations.locations.get`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `networkmanagement.organizations.locations.global.operations.cancel`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `networkmanagement.organizations.locations.global.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://networkmanagement.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `networkmanagement.organizations.locations.global.operations.get`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkmanagement.organizations.locations.global.operations.list`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `networkmanagement.organizations.locations.list`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the organization (`organizations/{organization}`, path pattern `^organizations/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.create`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+parent}/vpcFlowLogsConfigs`
- Creates a new `VpcFlowLogsConfig`. If a configuration with the exact same settings already exists (even if the ID is different), the creation fails. Notes: 1. Creating a configuration with `state=DISABLED` will fail 2. The following fields are not considered as settings for the purpose of the check mentioned above, therefore - creating another configuration with the same fields but different values for the following fields will fail as well: \* name \* create_time \* update_time \* labels \* description
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VpcFlowLogsConfig`; Response: `Operation`

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.delete`

- Versions: v1, v1beta1
- `DELETE https://networkmanagement.googleapis.com/v1/{+name}`
- Deletes a specific `VpcFlowLogsConfig`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.get`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the details of a specific `VpcFlowLogsConfig`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VpcFlowLogsConfig`

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.list`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/vpcFlowLogsConfigs`
- Lists all `VpcFlowLogsConfigs` in a given organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVpcFlowLogsConfigsResponse`

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.patch`

- Versions: v1, v1beta1
- `PATCH https://networkmanagement.googleapis.com/v1/{+name}`
- Updates an existing `VpcFlowLogsConfig`. If a configuration with the exact same settings already exists (even if the ID is different), the creation fails. Notes: 1. Updating a configuration with `state=DISABLED` will fail 2. The following fields are not considered as settings for the purpose of the check mentioned above, therefore - updating another configuration with the same fields but different values for the following fields will fail as well: \* name \* create_time \* update_time \* labels \* description
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VpcFlowLogsConfig`; Response: `Operation`

### `networkmanagement.projects.locations.get`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `networkmanagement.projects.locations.global.connectivityTests.create`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+parent}/connectivityTests`
- Creates a new Connectivity Test. After you create a test, the reachability analysis is performed as part of the long running operation, which completes when the analysis completes. If the endpoint specifications in `ConnectivityTest` are invalid (for example, containing non-existent resources in the network, or you don't have read permissions to the network configurations of listed projects), then the reachability result returns a value of `UNKNOWN`. If the endpoint specifications in `ConnectivityTest` are incomplete, the reachability result returns a value of `AMBIGUOUS`. For more information, see the Connectivity Test documentation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ConnectivityTest`; Response: `Operation`

### `networkmanagement.projects.locations.global.connectivityTests.delete`

- Versions: v1, v1beta1
- `DELETE https://networkmanagement.googleapis.com/v1/{+name}`
- Deletes a specific `ConnectivityTest`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkmanagement.projects.locations.global.connectivityTests.get`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the details of a specific Connectivity Test.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ConnectivityTest`

### `networkmanagement.projects.locations.global.connectivityTests.getIamPolicy`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkmanagement.projects.locations.global.connectivityTests.list`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/connectivityTests`
- Lists all Connectivity Tests owned by a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListConnectivityTestsResponse`

### `networkmanagement.projects.locations.global.connectivityTests.patch`

- Versions: v1, v1beta1
- `PATCH https://networkmanagement.googleapis.com/v1/{+name}`
- Updates the configuration of an existing `ConnectivityTest`. After you update a test, the reachability analysis is performed as part of the long running operation, which completes when the analysis completes. The Reachability state in the test resource is updated with the new result. If the endpoint specifications in `ConnectivityTest` are invalid (for example, they contain non-existent resources in the network, or the user does not have read permissions to the network configurations of listed projects), then the reachability result returns a value of `UNKNOWN`. If the endpoint specifications in `ConnectivityTest` are incomplete, the reachability result returns a value of `AMBIGUOUS`. See the documentation in `ConnectivityTest` for more details.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ConnectivityTest`; Response: `Operation`

### `networkmanagement.projects.locations.global.connectivityTests.rerun`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+name}:rerun`
- Rerun an existing `ConnectivityTest`. After the user triggers the rerun, the reachability analysis is performed as part of the long running operation, which completes when the analysis completes. Even though the test configuration remains the same, the reachability result may change due to underlying network configuration changes. If the endpoint specifications in `ConnectivityTest` become invalid (for example, specified resources are deleted in the network, or you lost read permissions to the network configurations of listed projects), then the reachability result returns a value of `UNKNOWN`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RerunConnectivityTestRequest`; Response: `Operation`

### `networkmanagement.projects.locations.global.connectivityTests.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkmanagement.projects.locations.global.connectivityTests.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkmanagement.projects.locations.global.operations.cancel`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `networkmanagement.projects.locations.global.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://networkmanagement.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `networkmanagement.projects.locations.global.operations.get`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkmanagement.projects.locations.global.operations.list`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `networkmanagement.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `networkmanagement.projects.locations.networkMonitoringProviders.create`

- Versions: v1
- `POST https://networkmanagement.googleapis.com/v1/{+parent}/networkMonitoringProviders`
- Creates a NetworkMonitoringProvider resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `NetworkMonitoringProvider`; Response: `Operation`

### `networkmanagement.projects.locations.networkMonitoringProviders.delete`

- Versions: v1
- `DELETE https://networkmanagement.googleapis.com/v1/{+name}`
- Deletes a NetworkMonitoringProvider resource and all of its child resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkmanagement.projects.locations.networkMonitoringProviders.generateMonitoringPointConfig`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+name}:generateMonitoringPointConfig`
- Generates Monitoring Point configuration of a NetworkMonitoringProvider resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GenerateMonitoringPointConfigResponse`

### `networkmanagement.projects.locations.networkMonitoringProviders.generateProviderAccessToken`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+name}:generateProviderAccessToken`
- Generates a provider access token for a given Google access token. Provider access token is a short-lived token that is used to access resources in the provider's platform.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GenerateProviderAccessTokenResponse`

### `networkmanagement.projects.locations.networkMonitoringProviders.get`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the NetworkMonitoringProvider resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `NetworkMonitoringProvider`

### `networkmanagement.projects.locations.networkMonitoringProviders.list`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/networkMonitoringProviders`
- Lists NetworkMonitoringProviders for a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNetworkMonitoringProvidersResponse`

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.downloadInstallScript`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/monitoringPoints:downloadInstallScript`
- Downloads an install script for MonitoringPoints for a given network monitoring provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.downloadRecreateInstallScript`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+name}:downloadRecreateInstallScript`
- Downloads an install script for a specific Container MonitoringPoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.downloadServerConnectConfig`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/monitoringPoints:downloadServerConnectConfig`
- Downloads the server connect configuration for a given network monitoring provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.get`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the MonitoringPoint resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MonitoringPoint`

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.list`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/monitoringPoints`
- Lists MonitoringPoints for a given network monitoring provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMonitoringPointsResponse`

### `networkmanagement.projects.locations.networkMonitoringProviders.networkPaths.get`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the NetworkPath resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `NetworkPath`

### `networkmanagement.projects.locations.networkMonitoringProviders.networkPaths.list`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/networkPaths`
- Lists NetworkPaths for a given network monitoring provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNetworkPathsResponse`

### `networkmanagement.projects.locations.networkMonitoringProviders.webPaths.get`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the WebPath resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `WebPath`

### `networkmanagement.projects.locations.networkMonitoringProviders.webPaths.list`

- Versions: v1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/webPaths`
- Lists WebPaths for a given network monitoring provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListWebPathsResponse`

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.create`

- Versions: v1, v1beta1
- `POST https://networkmanagement.googleapis.com/v1/{+parent}/vpcFlowLogsConfigs`
- Creates a new `VpcFlowLogsConfig`. If a configuration with the exact same settings already exists (even if the ID is different), the creation fails. Notes: 1. Creating a configuration with `state=DISABLED` will fail 2. The following fields are not considered as settings for the purpose of the check mentioned above, therefore - creating another configuration with the same fields but different values for the following fields will fail as well: \* name \* create_time \* update_time \* labels \* description
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VpcFlowLogsConfig`; Response: `Operation`

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.delete`

- Versions: v1, v1beta1
- `DELETE https://networkmanagement.googleapis.com/v1/{+name}`
- Deletes a specific `VpcFlowLogsConfig`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.get`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+name}`
- Gets the details of a specific `VpcFlowLogsConfig`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VpcFlowLogsConfig`

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.list`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/vpcFlowLogsConfigs`
- Lists all `VpcFlowLogsConfigs` in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVpcFlowLogsConfigsResponse`

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.patch`

- Versions: v1, v1beta1
- `PATCH https://networkmanagement.googleapis.com/v1/{+name}`
- Updates an existing `VpcFlowLogsConfig`. If a configuration with the exact same settings already exists (even if the ID is different), the creation fails. Notes: 1. Updating a configuration with `state=DISABLED` will fail. 2. The following fields are not considered as settings for the purpose of the check mentioned above, therefore - updating another configuration with the same fields but different values for the following fields will fail as well: \* name \* create_time \* update_time \* labels \* description
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VpcFlowLogsConfig`; Response: `Operation`

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.queryOrgVpcFlowLogsConfigs`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/vpcFlowLogsConfigs:queryOrgVpcFlowLogsConfigs`
- QueryOrgVpcFlowLogsConfigs returns a list of all organization-level VPC Flow Logs configurations applicable to the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryOrgVpcFlowLogsConfigsResponse`

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.showEffectiveFlowLogsConfigs`

- Versions: v1, v1beta1
- `GET https://networkmanagement.googleapis.com/v1/{+parent}/vpcFlowLogsConfigs:showEffectiveFlowLogsConfigs`
- ShowEffectiveFlowLogsConfigs returns a list of all VPC Flow Logs configurations applicable to a specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ShowEffectiveFlowLogsConfigsResponse`

### Example request

Generated from the Discovery entry of `networkmanagement.organizations.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/locations/LOCATION HTTP/1.1
Host: networkmanagement.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `networkmanagement.organizations.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |

### `networkmanagement.organizations.locations.global.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global/operations/{operationsId}`. |

### `networkmanagement.organizations.locations.global.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global/operations/{operationsId}`. |

### `networkmanagement.organizations.locations.global.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global/operations/{operationsId}`. |

### `networkmanagement.organizations.locations.global.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `networkmanagement.organizations.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the VpcFlowLogsConfig to create, in one of the following formats: - For project-level resources: `projects/{project_id}/locations/global` - For organization-level resources: `organizations/{organization_id}/locations/global`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project_id}/locations/global` (route of `networkmanagement.projects.locations.vpcFlowLogsConfigs.create`) names another route, not this method (see Notes). |
| `vpcFlowLogsConfigId` | query | string | yes | Required. ID of the `VpcFlowLogsConfig`. |

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the VpcFlowLogsConfig, in one of the following formats: - For a project-level resource: `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` - For an organization-level resource: `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/vpcFlowLogsConfigs/{vpcFlowLogsConfigsId}`. In the text, `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` (route of `networkmanagement.projects.locations.vpcFlowLogsConfigs.delete`) names another route, not this method (see Notes). |

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the VpcFlowLogsConfig, in one of the following formats: - For project-level resources: `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` - For organization-level resources: `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/vpcFlowLogsConfigs/{vpcFlowLogsConfigsId}`. In the text, `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` (route of `networkmanagement.projects.locations.vpcFlowLogsConfigs.get`) names another route, not this method (see Notes). |

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the VpcFlowLogsConfig, in one of the following formats: - For project-level resources: `projects/{project_id}/locations/global` - For organization-level resources: `organizations/{organization_id}/locations/global`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project_id}/locations/global` (route of `networkmanagement.projects.locations.vpcFlowLogsConfigs.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Lists the `VpcFlowLogsConfigs` that match the filter expression. A filter expression must use the supported CEL logic operators (https://cloud.google.com/vpc/docs/about-flow-logs-records#supported_cel_logic_operators). |
| `orderBy` | query | string | no | Optional. Field to use to sort the list. |
| `pageSize` | query | integer (int32) | no | Optional. Number of `VpcFlowLogsConfigs` to return. |
| `pageToken` | query | string | no | Optional. Page token from an earlier query, as returned in `next_page_token`. In the REST JSON response the field is `nextPageToken` (`ListVpcFlowLogsConfigsResponse`); pass its value as `pageToken`. |

### `networkmanagement.organizations.locations.vpcFlowLogsConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Unique name of the configuration. The name can have one of the following forms: - For project-level configurations: `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` - For organization-level configurations: `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/vpcFlowLogsConfigs/{vpcFlowLogsConfigsId}`. In the text, `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` (route of `networkmanagement.projects.locations.vpcFlowLogsConfigs.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. At least one path must be supplied in this field. For example, to change the state of the configuration to ENABLED, specify `update_mask` = `"state"`, and the `vpc_flow_logs_config` would be: `vpc_flow_logs_config = { name = "projects/my-project/locations/global/vpcFlowLogsConfigs/my-config" state = "ENABLED" }`. |

### `networkmanagement.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `networkmanagement.projects.locations.global.connectivityTests.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the Connectivity Test to create: `projects/{project_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `testId` | query | string | yes | Required. The logical name of the Connectivity Test in your project with the following restrictions: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-40 characters. \* Must end with a number or a letter. \* Must be unique within the customer project |

### `networkmanagement.projects.locations.global.connectivityTests.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Connectivity Test resource name using the form: `projects/{project_id}/locations/global/connectivityTests/{test_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/connectivityTests/{connectivityTestsId}`. |

### `networkmanagement.projects.locations.global.connectivityTests.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. `ConnectivityTest` resource name using the form: `projects/{project_id}/locations/global/connectivityTests/{test_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/connectivityTests/{connectivityTestsId}`. |

### `networkmanagement.projects.locations.global.connectivityTests.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/connectivityTests/{connectivityTestsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkmanagement.projects.locations.global.connectivityTests.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the Connectivity Tests: `projects/{project_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `filter` | query | string | no | Optional. Lists the `ConnectivityTests` that match the filter expression. A filter expression filters the resources listed in the response. The expression must be of the form ` ` where operators: `<`, `>`, `<=`, `>=`, `!=`, `=`, `:` are supported (colon `:` represents a HAS operator which is roughly synonymous with equality). can refer to a proto or JSON field, or a synthetic field. Field names can be camelCase or snake_case. Examples: - Filter by name: name = "projects/proj-1/locations/global/connectivityTests/test-1 - Filter by labels: - Resources that have a key called `foo` labels.foo:\* - Resources that have a key called `foo` whose value is `bar` labels.foo = bar |
| `orderBy` | query | string | no | Optional. Field to use to sort the list. |
| `pageSize` | query | integer (int32) | no | Optional. Number of `ConnectivityTests` to return. |
| `pageToken` | query | string | no | Optional. Page token from an earlier query, as returned in `next_page_token`. In the REST JSON response the field is `nextPageToken` (`ListConnectivityTestsResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.global.connectivityTests.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Unique name of the resource using the form: `projects/{project_id}/locations/global/connectivityTests/{test_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/connectivityTests/{connectivityTestsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. At least one path must be supplied in this field. |

### `networkmanagement.projects.locations.global.connectivityTests.rerun` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Connectivity Test resource name using the form: `projects/{project_id}/locations/global/connectivityTests/{test_id}` |

### `networkmanagement.projects.locations.global.connectivityTests.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/connectivityTests/{connectivityTestsId}`. |

### `networkmanagement.projects.locations.global.connectivityTests.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/connectivityTests/{connectivityTestsId}`. |

### `networkmanagement.projects.locations.global.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/operations/{operationsId}`. |

### `networkmanagement.projects.locations.global.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/operations/{operationsId}`. |

### `networkmanagement.projects.locations.global.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/operations/{operationsId}`. |

### `networkmanagement.projects.locations.global.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `networkmanagement.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for CreateNetworkMonitoringProviderRequest. Format: projects/{project}/locations/{location} |
| `networkMonitoringProviderId` | query | string | yes | Required. The ID to use for the NetworkMonitoringProvider resource, which will become the final component of the NetworkMonitoringProvider resource's name. |

### `networkmanagement.projects.locations.networkMonitoringProviders.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkMonitoringProviders/{networkMonitoringProvidersId}`. |
| `force` | query | boolean | no | Optional. If set to true, any nested MonitoringPoints, NetworkPaths and WebPaths resources from this NetworkMonitoringProvider will also be deleted. Otherwise, the request will only work if there are no nested resources. |

### `networkmanagement.projects.locations.networkMonitoringProviders.generateMonitoringPointConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider} |
| `privateConnectivityEnabled` | query | boolean | no | Optional. For Google Cloud MPs, this field indicates whether the Monitoring Point is deployed in a Private Service Connect deployment. Not used for non-Google Cloud MPs. |

### `networkmanagement.projects.locations.networkMonitoringProviders.generateProviderAccessToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider} |
| `gcpAccessToken` | query | string | yes | Required. Google access token. |

### `networkmanagement.projects.locations.networkMonitoringProviders.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: `projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkMonitoringProviders/{networkMonitoringProvidersId}`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListNetworkMonitoringProvidersRequest. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of monitoring points to return. The service may return fewer than this value. If unspecified, at most 20 monitoring points will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListMonitoringPoints` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListMonitoringPoints` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListNetworkMonitoringProvidersResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.downloadInstallScript` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for DownloadInstallScriptRequest. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider} |
| `_password` | query | string | no | Optional. Password for logging into the MonitoringPoint. |
| `cloudDeploymentType` | query | string enum | no | Optional. Specifies the deployment type for Cloud Monitoring Points. Supported values: `TERRAFORM` for `GCE_VM`; `BICEP` or `TERRAFORM` for `AZURE_VM`; and `CLOUD_FORMATION` or `TERRAFORM` for `AWS_EC2`. If unspecified, defaults to `TERRAFORM`, `BICEP`, and `CLOUD_FORMATION`, respectively. Leave it unspecified for other types. Values: `CLOUD_DEPLOYMENT_TYPE_UNSPECIFIED`, `TERRAFORM`, `CLOUD_FORMATION`, `BICEP`. |
| `hostname` | query | string | yes | Required. The hostname of the MonitoringPoint, for example `test-vm`. Must contain only ASCII letters, digits, and hyphens. When `monitoring_point_type` is `GCE_VM`, it must also be 1-40 characters long, start with a lowercase letter, end with a lowercase letter or digit, and contain no uppercase letters. |
| `monitoringPointType` | query | string enum | yes | Required. The type of the monitoring point. Values: `MONITORING_POINT_TYPE_UNSPECIFIED`, `CONTAINER`, `KVM`, `VMWARE`, `HELM`, `GCE_VM`, `AZURE_VM`, `AWS_EC2`. |
| `ntpServerAddress` | query | string | no | Optional. Network Time Protocol a user can configure. If the user omits the field, the default is either NTP servers provided in the DHCP lease or a set of well-known NTP servers pre-configured on the monitoring point. This field can be an IP address or FQDN. |
| `ntpServerSecondaryAddress` | query | string | no | Optional. Second NTP server. |
| `privateConnectivityEnabled` | query | boolean | no | Optional. For Google Cloud MPs, this field indicates whether the Monitoring Point is deployed in a Private Service Connect deployment. Not used for non-Google Cloud MPs. |
| `staticIpAddress.dnsServerAddress` | query | string | conditional | Required. DNS server. |
| `staticIpAddress.dnsServerSecondaryAddress` | query | string | no | Optional. Second DNS server. |
| `staticIpAddress.domain` | query | string | no | Optional. Domain name of the MonitoringPoint. |
| `staticIpAddress.gatewayAddress` | query | string | conditional | Required. Gateway IP address. Example: "100.80.40.1". |
| `staticIpAddress.ipAddress` | query | string | conditional | Required. IP address of the MonitoringPoint. |
| `staticIpAddress.netmask` | query | string | no | Optional. Networkmask and CIDR range. Example: "255.255.255.0/24" |
| `timeZone.id` | query | string | no | IANA Time Zone Database time zone. For example "America/New_York". |
| `timeZone.version` | query | string | no | Optional. IANA Time Zone Database version number. For example "2019a". |
| `useDhcp` | query | boolean | no | Optional. Dynamic Host Configuration Protocol, is a network management protocol that automatically assigns IP addresses and other network configuration parameters to devices connecting to a network. |

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.downloadRecreateInstallScript` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the MonitoringPoint. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}/monitoringPoints/{monitoring_point} |
| `hostname` | query | string | no | Optional. The hostname of the MonitoringPoint, e.g. "test-vm" |

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.downloadServerConnectConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for DownloadServerConnectConfigRequest. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider} |

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}/monitoringPoints/{monitoring_point}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkMonitoringProviders/{networkMonitoringProvidersId}/monitoringPoints/{monitoringPointsId}`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.monitoringPoints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListMonitoringPointsRequest. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of monitoring points to return. The service may return fewer than this value. If unspecified, at most 20 monitoring points will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListMonitoringPoints` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListMonitoringPoints` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListMonitoringPointsResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.networkPaths.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}/networkPaths/{network_path}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkMonitoringProviders/{networkMonitoringProvidersId}/networkPaths/{networkPathsId}`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.networkPaths.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListNetworkPathsRequest. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of network paths to return. The service may return fewer than this value. If unspecified, at most 20 network pathswill be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListNetworkPaths` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListNetworkPaths` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListNetworkPathsResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.webPaths.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource.. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}/webPaths/{web_path}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkMonitoringProviders/{networkMonitoringProvidersId}/webPaths/{webPathsId}`. |

### `networkmanagement.projects.locations.networkMonitoringProviders.webPaths.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListWebPathsRequest. Format: projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of web paths to return. The service may return fewer than this value. If unspecified, at most 20 web paths will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListWebPaths` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListWebPaths` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListWebPathsResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the VpcFlowLogsConfig to create, in one of the following formats: - For project-level resources: `projects/{project_id}/locations/global` - For organization-level resources: `organizations/{organization_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization_id}/locations/global` (route of `networkmanagement.organizations.locations.vpcFlowLogsConfigs.create`) names another route, not this method (see Notes). |
| `vpcFlowLogsConfigId` | query | string | yes | Required. ID of the `VpcFlowLogsConfig`. |

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the VpcFlowLogsConfig, in one of the following formats: - For a project-level resource: `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` - For an organization-level resource: `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vpcFlowLogsConfigs/{vpcFlowLogsConfigsId}`. In the text, `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` (route of `networkmanagement.organizations.locations.vpcFlowLogsConfigs.delete`) names another route, not this method (see Notes). |

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the VpcFlowLogsConfig, in one of the following formats: - For project-level resources: `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` - For organization-level resources: `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vpcFlowLogsConfigs/{vpcFlowLogsConfigsId}`. In the text, `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` (route of `networkmanagement.organizations.locations.vpcFlowLogsConfigs.get`) names another route, not this method (see Notes). |

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the VpcFlowLogsConfig, in one of the following formats: - For project-level resources: `projects/{project_id}/locations/global` - For organization-level resources: `organizations/{organization_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization_id}/locations/global` (route of `networkmanagement.organizations.locations.vpcFlowLogsConfigs.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. Lists the `VpcFlowLogsConfigs` that match the filter expression. A filter expression must use the supported CEL logic operators (https://cloud.google.com/vpc/docs/about-flow-logs-records#supported_cel_logic_operators). |
| `orderBy` | query | string | no | Optional. Field to use to sort the list. |
| `pageSize` | query | integer (int32) | no | Optional. Number of `VpcFlowLogsConfigs` to return. |
| `pageToken` | query | string | no | Optional. Page token from an earlier query, as returned in `next_page_token`. In the REST JSON response the field is `nextPageToken` (`ListVpcFlowLogsConfigsResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Unique name of the configuration. The name can have one of the following forms: - For project-level configurations: `projects/{project_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` - For organization-level configurations: `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vpcFlowLogsConfigs/{vpcFlowLogsConfigsId}`. In the text, `organizations/{organization_id}/locations/global/vpcFlowLogsConfigs/{vpc_flow_logs_config_id}` (route of `networkmanagement.organizations.locations.vpcFlowLogsConfigs.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. At least one path must be supplied in this field. For example, to change the state of the configuration to ENABLED, specify `update_mask` = `"state"`, and the `vpc_flow_logs_config` would be: `vpc_flow_logs_config = { name = "projects/my-project/locations/global/vpcFlowLogsConfigs/my-config" state = "ENABLED" }`. |

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.queryOrgVpcFlowLogsConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the VpcFlowLogsConfig, specified in the following format: `projects/{project_id}/locations/global` |
| `filter` | query | string | no | Optional. Lists the `VpcFlowLogsConfigs` that match the filter expression. A filter expression must use the supported CEL logic operators (https://cloud.google.com/vpc/docs/about-flow-logs-records#supported_cel_logic_operators). |
| `pageSize` | query | integer (int32) | no | Optional. Number of `VpcFlowLogsConfigs` to return. |
| `pageToken` | query | string | no | Optional. Page token from an earlier query, as returned in `next_page_token`. In the REST JSON response the field is `nextPageToken` (`QueryOrgVpcFlowLogsConfigsResponse`); pass its value as `pageToken`. |

### `networkmanagement.projects.locations.vpcFlowLogsConfigs.showEffectiveFlowLogsConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the VpcFlowLogsConfig, specified in the following format: `projects/{project_id}/locations/global` |
| `filter` | query | string | no | Optional. Lists the `EffectiveVpcFlowLogsConfigs` that match the filter expression. A filter expression must use the supported CEL logic operators (https://cloud.google.com/vpc/docs/about-flow-logs-records#supported_cel_logic_operators). |
| `pageSize` | query | integer (int32) | no | Optional. Number of `EffectiveVpcFlowLogsConfigs` to return. Default is 30. |
| `pageToken` | query | string | no | Optional. Page token from an earlier query, as returned in `next_page_token`. In the REST JSON response the field is `nextPageToken` (`ShowEffectiveFlowLogsConfigsResponse`); pass its value as `pageToken`. |
| `resource` | query | string | yes | Required. The resource to get the effective VPC Flow Logs configuration for. The resource must belong to the same project as the parent. The resource must be a network, subnetwork, interconnect attachment, VPN tunnel, or a project. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `networkmanagement` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/networkmanagement.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/networkmanagement.v1.json, v1beta1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/networkmanagement.v1beta1.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/networkmanagement/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `networkmanagement.projects.locations.vpcFlowLogsConfigs.list` is "Lists all `VpcFlowLogsConfigs` in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://networkmanagement.googleapis.com/$discovery/rest?version=v1, https://networkmanagement.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
