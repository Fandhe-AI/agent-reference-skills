---
source: https://cloudnumberregistry.googleapis.com/$discovery/rest?version=v1alpha
---

# Cloud Number Registry API REST API (cloudnumberregistry)

## Signature / Usage

Base URL: `https://cloudnumberregistry.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1alpha). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudnumberregistry.organizations.locations.operations.cancel`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `cloudnumberregistry.organizations.locations.operations.delete`

- Versions: v1alpha
- `DELETE https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `cloudnumberregistry.organizations.locations.operations.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudnumberregistry.organizations.locations.operations.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.create`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/orgNumberRegistries`
- Creates a new OrgNumberRegistry in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `OrgNumberRegistry`; Response: `Operation`

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.delete`

- Versions: v1alpha
- `DELETE https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Deletes a single OrgNumberRegistry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets details of a single OrgNumberRegistry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `OrgNumberRegistry`

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/orgNumberRegistries`
- Lists OrgNumberRegistries in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOrgNumberRegistriesResponse`

### `cloudnumberregistry.projects.locations.customRanges.create`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/customRanges`
- Creates a new CustomRange in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CustomRange`; Response: `Operation`

### `cloudnumberregistry.projects.locations.customRanges.delete`

- Versions: v1alpha
- `DELETE https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Deletes a single CustomRange.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudnumberregistry.projects.locations.customRanges.findFreeIpRanges`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:findFreeIpRanges`
- Finds free IP ranges in a single CustomRange.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FindCustomRangeFreeIpRangesResponse`

### `cloudnumberregistry.projects.locations.customRanges.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets details of a single CustomRange.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `CustomRange`

### `cloudnumberregistry.projects.locations.customRanges.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/customRanges`
- Lists CustomRanges in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListCustomRangesResponse`

### `cloudnumberregistry.projects.locations.customRanges.patch`

- Versions: v1alpha
- `PATCH https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Updates the parameters of a single CustomRange.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CustomRange`; Response: `Operation`

### `cloudnumberregistry.projects.locations.customRanges.showUtilization`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:showUtilization`
- Gets the details of a single CustomRange and its utilization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ShowCustomRangeUtilizationResponse`

### `cloudnumberregistry.projects.locations.discoveredRanges.findFreeIpRanges`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:findFreeIpRanges`
- Finds free IP ranges in a single DiscoveredRange.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FindDiscoveredRangeFreeIpRangesResponse`

### `cloudnumberregistry.projects.locations.discoveredRanges.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets details of a single DiscoveredRange.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DiscoveredRange`

### `cloudnumberregistry.projects.locations.discoveredRanges.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/discoveredRanges`
- Lists DiscoveredRanges in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDiscoveredRangesResponse`

### `cloudnumberregistry.projects.locations.discoveredRanges.showUtilization`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:showUtilization`
- Gets the details of a single DiscoveredRange and its utilization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ShowDiscoveredRangeUtilizationResponse`

### `cloudnumberregistry.projects.locations.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.checkAvailability`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/ipamAdminScopes:checkAvailability`
- Checks the availability of IpamAdminScopes in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `CheckAvailabilityIpamAdminScopesResponse`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.cleanup`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:cleanup`
- Cleans up a single IpamAdminScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CleanupIpamAdminScopeRequest`; Response: `Operation`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.create`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/ipamAdminScopes`
- Creates a new IpamAdminScope in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IpamAdminScope`; Response: `Operation`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.delete`

- Versions: v1alpha
- `DELETE https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Deletes a single IpamAdminScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.disable`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:disable`
- Disables a single IpamAdminScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DisableIpamAdminScopeRequest`; Response: `Operation`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets details of a single IpamAdminScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IpamAdminScope`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/ipamAdminScopes`
- Lists IpamAdminScopes in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListIpamAdminScopesResponse`

### `cloudnumberregistry.projects.locations.ipamAdminScopes.patch`

- Versions: v1alpha
- `PATCH https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Updates the parameters of a single IpamAdminScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IpamAdminScope`; Response: `Operation`

### `cloudnumberregistry.projects.locations.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `cloudnumberregistry.projects.locations.operations.cancel`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `cloudnumberregistry.projects.locations.operations.delete`

- Versions: v1alpha
- `DELETE https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `cloudnumberregistry.projects.locations.operations.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudnumberregistry.projects.locations.operations.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `cloudnumberregistry.projects.locations.realms.create`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/realms`
- Creates a new Realm in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Realm`; Response: `Operation`

### `cloudnumberregistry.projects.locations.realms.delete`

- Versions: v1alpha
- `DELETE https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Deletes a single Realm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudnumberregistry.projects.locations.realms.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets details of a single Realm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Realm`

### `cloudnumberregistry.projects.locations.realms.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/realms`
- Lists Realms in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRealmsResponse`

### `cloudnumberregistry.projects.locations.realms.patch`

- Versions: v1alpha
- `PATCH https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Updates the parameters of a single Realm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Realm`; Response: `Operation`

### `cloudnumberregistry.projects.locations.registryBooks.create`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/registryBooks`
- Creates a new RegistryBook in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RegistryBook`; Response: `Operation`

### `cloudnumberregistry.projects.locations.registryBooks.delete`

- Versions: v1alpha
- `DELETE https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Deletes a single RegistryBook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudnumberregistry.projects.locations.registryBooks.get`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Gets details of a single RegistryBook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RegistryBook`

### `cloudnumberregistry.projects.locations.registryBooks.list`

- Versions: v1alpha
- `GET https://cloudnumberregistry.googleapis.com/v1alpha/{+parent}/registryBooks`
- Lists RegistryBooks in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRegistryBooksResponse`

### `cloudnumberregistry.projects.locations.registryBooks.patch`

- Versions: v1alpha
- `PATCH https://cloudnumberregistry.googleapis.com/v1alpha/{+name}`
- Updates the parameters of a single RegistryBook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RegistryBook`; Response: `Operation`

### `cloudnumberregistry.projects.locations.registryBooks.searchIpResources`

- Versions: v1alpha
- `POST https://cloudnumberregistry.googleapis.com/v1alpha/{+name}:searchIpResources`
- Searches IP resources in a given RegistryBook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SearchIpResourcesRequest`; Response: `SearchIpResourcesResponse`

### Example request

Generated from the Discovery entry of `cloudnumberregistry.organizations.locations.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1alpha/organizations/ORGANIZATION/locations/LOCATION/operations/OPERATION HTTP/1.1
Host: cloudnumberregistry.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudnumberregistry.organizations.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudnumberregistry.organizations.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudnumberregistry.organizations.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudnumberregistry.organizations.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name where the OrgNumberRegistry will be created. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `orgNumberRegistryId` | query | string | yes | Required. The ID to use for the OrgNumberRegistry, which will become the final segment of the resource name. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the OrgNumberRegistry to delete. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/orgNumberRegistries/{orgNumberRegistriesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the OrgNumberRegistry to retrieve. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/orgNumberRegistries/{orgNumberRegistriesId}`. |

### `cloudnumberregistry.organizations.locations.orgNumberRegistries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, for example `organizations/*/locations/*`. |
| `filter` | query | string | no | Optional. Filter expression to filter the results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListOrgNumberRegistriesResponse`); pass its value as `pageToken`. |

### `cloudnumberregistry.projects.locations.customRanges.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name where the CustomRange will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `customRangeId` | query | string | yes | Required. The ID to use for the CustomRange, which will become the final segment of the resource name. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.customRanges.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CustomRange to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customRanges/{customRangesId}`. |
| `force` | query | boolean | no | Optional. If set to true, all associated resources will be deleted. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.customRanges.findFreeIpRanges` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CustomRange to search within. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customRanges/{customRangesId}`. |
| `cidrPrefixLength` | query | integer (int32) | yes | Required. The prefix length of the free IP ranges to find. |
| `rangeCount` | query | integer (int32) | no | Optional. The number of free IP ranges to find. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.customRanges.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CustomRange to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customRanges/{customRangesId}`. |

### `cloudnumberregistry.projects.locations.customRanges.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, for example `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filter expression to filter the results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListCustomRangesResponse`); pass its value as `pageToken`. |

### `cloudnumberregistry.projects.locations.customRanges.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The resource name of the CustomRange, in the format `projects/{project}/locations/{location}/customRanges/{custom_range}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customRanges/{customRangesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the CustomRange resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `cloudnumberregistry.projects.locations.customRanges.showUtilization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CustomRange. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customRanges/{customRangesId}`. |

### `cloudnumberregistry.projects.locations.discoveredRanges.findFreeIpRanges` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the DiscoveredRange to search within. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredRanges/{discoveredRangesId}`. |
| `cidrPrefixLength` | query | integer (int32) | yes | Required. The prefix length of the free IP ranges to find. |
| `rangeCount` | query | integer (int32) | no | Optional. The number of free IP ranges to find. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.discoveredRanges.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the DiscoveredRange to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredRanges/{discoveredRangesId}`. |

### `cloudnumberregistry.projects.locations.discoveredRanges.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, for example `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filter expression to filter the results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListDiscoveredRangesResponse`); pass its value as `pageToken`. |

### `cloudnumberregistry.projects.locations.discoveredRanges.showUtilization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the DiscoveredRange. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredRanges/{discoveredRangesId}`. |

### `cloudnumberregistry.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.checkAvailability` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, for example `projects/*/locations/*`. |
| `scopes` | query | repeated string | yes | Required. The administrative scopes to check for availability. |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.cleanup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the IpamAdminScope to clean up. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ipamAdminScopes/{ipamAdminScopesId}`. |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name where the IpamAdminScope will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `ipamAdminScopeId` | query | string | yes | Required. The ID to use for the IpamAdminScope, which will become the final segment of the resource name. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the IpamAdminScope to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ipamAdminScopes/{ipamAdminScopesId}`. |
| `force` | query | boolean | no | Optional. If set to true, all associated resources will be deleted. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the IpamAdminScope to disable. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ipamAdminScopes/{ipamAdminScopesId}`. |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the IpamAdminScope to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ipamAdminScopes/{ipamAdminScopesId}`. |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, for example `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filter expression to filter the results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListIpamAdminScopesResponse`); pass its value as `pageToken`. |

### `cloudnumberregistry.projects.locations.ipamAdminScopes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The resource name of the IpamAdminScope. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ipamAdminScopes/{ipamAdminScopesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the IpamAdminScope resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `cloudnumberregistry.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `cloudnumberregistry.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudnumberregistry.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudnumberregistry.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudnumberregistry.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `cloudnumberregistry.projects.locations.realms.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name where the Realm will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `realmId` | query | string | yes | Required. The ID to use for the Realm, which will become the final segment of the resource name. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. |

### `cloudnumberregistry.projects.locations.realms.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Realm to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/realms/{realmsId}`. |
| `force` | query | boolean | no | Optional. If set to true, all associated resources will be deleted. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. |

### `cloudnumberregistry.projects.locations.realms.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Realm to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/realms/{realmsId}`. |
| `view` | query | string enum | no | Optional. The view of the Realm to retrieve. Values: `REALM_VIEW_UNSPECIFIED`, `BASIC`, `FULL`, `AGGREGATE`. `REALM_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `cloudnumberregistry.projects.locations.realms.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, for example `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filter expression to filter the results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListRealmsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The view of the Realm to retrieve. Values: `REALM_VIEW_UNSPECIFIED`, `BASIC`, `FULL`, `AGGREGATE`. `REALM_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `cloudnumberregistry.projects.locations.realms.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The resource name of the Realm. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/realms/{realmsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Realm resource by the update. |

### `cloudnumberregistry.projects.locations.registryBooks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name where the RegistryBook will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `registryBookId` | query | string | yes | Required. The ID to use for the RegistryBook, which will become the final segment of the resource name. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.registryBooks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the RegistryBook to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/registryBooks/{registryBooksId}`. |
| `force` | query | boolean | no | Optional. If set to true, all associated resources will be deleted. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `cloudnumberregistry.projects.locations.registryBooks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the RegistryBook to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/registryBooks/{registryBooksId}`. |
| `view` | query | string enum | no | Optional. The view of the RegistryBook to retrieve. Values: `REGISTRY_BOOK_VIEW_UNSPECIFIED`, `BASIC`, `FULL`, `AGGREGATE`. `REGISTRY_BOOK_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `cloudnumberregistry.projects.locations.registryBooks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, for example `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filter expression to filter the results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListRegistryBooksResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The view of the RegistryBook to retrieve. Values: `REGISTRY_BOOK_VIEW_UNSPECIFIED`, `BASIC`, `FULL`, `AGGREGATE`. `REGISTRY_BOOK_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `cloudnumberregistry.projects.locations.registryBooks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The resource name of the RegistryBook. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/registryBooks/{registryBooksId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the RegistryBook resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `cloudnumberregistry.projects.locations.registryBooks.searchIpResources` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the RegistryBook to search in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/registryBooks/{registryBooksId}`. |

## Notes

- Generated from the Discovery document(s) v1alpha of `cloudnumberregistry` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudnumberregistry.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1alpha (revision 20260826) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudnumberregistry.v1alpha.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudnumberregistry/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of 9 methods (`cloudnumberregistry.organizations.locations.operations.list` … `cloudnumberregistry.projects.locations.registryBooks.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://cloudnumberregistry.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
