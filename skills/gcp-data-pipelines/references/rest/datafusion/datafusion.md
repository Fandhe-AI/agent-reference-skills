---
source:
  - https://datafusion.googleapis.com/$discovery/rest?version=v1
  - https://datafusion.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Data Fusion API REST API (datafusion)

## Signature / Usage

Base URL: `https://datafusion.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `datafusion.projects.locations.get`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `datafusion.projects.locations.instances.create`

- Versions: v1, v1beta1
- `POST https://datafusion.googleapis.com/v1/{+parent}/instances`
- Creates a new Data Fusion instance in the specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Instance` (v1)](../../rest-schemas/datafusion/datafusion.md#instance), [`Instance` (v1beta1)](../../rest-schemas/datafusion/datafusion.md#instance-v1beta1); Response: `Operation`

### `datafusion.projects.locations.instances.delete`

- Versions: v1, v1beta1
- `DELETE https://datafusion.googleapis.com/v1/{+name}`
- Deletes a single Date Fusion instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `datafusion.projects.locations.instances.dnsPeerings.create`

- Versions: v1, v1beta1
- `POST https://datafusion.googleapis.com/v1/{+parent}/dnsPeerings`
- Creates DNS peering on the given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DnsPeering`; Response: `DnsPeering`

### `datafusion.projects.locations.instances.dnsPeerings.delete`

- Versions: v1, v1beta1
- `DELETE https://datafusion.googleapis.com/v1/{+name}`
- Deletes DNS peering on the given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `datafusion.projects.locations.instances.dnsPeerings.list`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+parent}/dnsPeerings`
- Lists DNS peerings for a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDnsPeeringsResponse`

### `datafusion.projects.locations.instances.get`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+name}`
- Gets details of a single Data Fusion instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Instance` (v1)](../../rest-schemas/datafusion/datafusion.md#instance), [`Instance` (v1beta1)](../../rest-schemas/datafusion/datafusion.md#instance-v1beta1)

### `datafusion.projects.locations.instances.getIamPolicy`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `datafusion.projects.locations.instances.list`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+parent}/instances`
- Lists Data Fusion instances in the specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListInstancesResponse`](../../rest-schemas/datafusion/datafusion.md#listinstancesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `datafusion.projects.locations.instances.namespaces.getIamPolicy`

- Versions: v1beta1
- `GET https://datafusion.googleapis.com/v1beta1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `datafusion.projects.locations.instances.namespaces.list`

- Versions: v1beta1
- `GET https://datafusion.googleapis.com/v1beta1/{+parent}/namespaces`
- List namespaces in a given instance
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNamespacesResponse`

### `datafusion.projects.locations.instances.namespaces.setIamPolicy`

- Versions: v1beta1
- `POST https://datafusion.googleapis.com/v1beta1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `datafusion.projects.locations.instances.namespaces.testIamPermissions`

- Versions: v1beta1
- `POST https://datafusion.googleapis.com/v1beta1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `datafusion.projects.locations.instances.patch`

- Versions: v1, v1beta1
- `PATCH https://datafusion.googleapis.com/v1/{+name}`
- Updates a single Data Fusion instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Instance` (v1)](../../rest-schemas/datafusion/datafusion.md#instance), [`Instance` (v1beta1)](../../rest-schemas/datafusion/datafusion.md#instance-v1beta1); Response: `Operation`

### `datafusion.projects.locations.instances.restart`

- Versions: v1, v1beta1
- `POST https://datafusion.googleapis.com/v1/{+name}:restart`
- Restart a single Data Fusion instance. At the end of an operation instance is fully restarted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RestartInstanceRequest`; Response: `Operation`

### `datafusion.projects.locations.instances.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://datafusion.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `datafusion.projects.locations.instances.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://datafusion.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `datafusion.projects.locations.instances.upgrade`

- Versions: v1beta1
- `POST https://datafusion.googleapis.com/v1beta1/{+name}:upgrade`
- Upgrade a single Data Fusion instance. At the end of an operation instance is fully upgraded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpgradeInstanceRequest`; Response: `Operation`

### `datafusion.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `datafusion.projects.locations.operations.cancel`

- Versions: v1, v1beta1
- `POST https://datafusion.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `datafusion.projects.locations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://datafusion.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `datafusion.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `datafusion.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `datafusion.projects.locations.removeIamPolicy`

- Versions: v1beta1
- `POST https://datafusion.googleapis.com/v1beta1/{+resource}:removeIamPolicy`
- Remove IAM policy that is currently set on the given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RemoveIamPolicyRequest`; Response: `RemoveIamPolicyResponse`

### `datafusion.projects.locations.versions.list`

- Versions: v1, v1beta1
- `GET https://datafusion.googleapis.com/v1/{+parent}/versions`
- Lists possible versions for Data Fusion instances in the specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAvailableVersionsResponse`

### Example request

Generated from the Discovery entry of `datafusion.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: datafusion.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `datafusion.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `datafusion.projects.locations.instances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The instance's project and location in the format projects/{project}/locations/{location}. |
| `instanceId` | query | string | yes | Required. The name of the instance to create. Instance name can only contain lowercase alphanumeric characters and hyphens. It must start with a letter and must not end with a hyphen. It can have a maximum of 30 characters. |

### `datafusion.projects.locations.instances.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The instance resource name in the format projects/{project}/locations/{location}/instances/{instance} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |
| `force` | query | boolean | no | Optional. If set to true, any nested resources from this instance will also be deleted. |

### `datafusion.projects.locations.instances.dnsPeerings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource on which DNS peering will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |
| `dnsPeeringId` | query | string | yes | Required. The name of the peering to create. |

### `datafusion.projects.locations.instances.dnsPeerings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DNS peering zone to delete. Format: projects/{project}/locations/{location}/instances/{instance}/dnsPeerings/{dns_peering} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/dnsPeerings/{dnsPeeringsId}`. |

### `datafusion.projects.locations.instances.dnsPeerings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of dns peerings. Format: projects/{project}/locations/{location}/instances/{instance} |
| `pageSize` | query | integer (int32) | no | The maximum number of dns peerings to return. The service may return fewer than this value. If unspecified, at most 50 dns peerings will be returned. The maximum value is 200; values above 200 will be coerced to 200. |
| `pageToken` | query | string | no | A page token, received from a previous `ListDnsPeerings` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDnsPeerings` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListDnsPeeringsResponse`); pass its value as `pageToken`. |

### `datafusion.projects.locations.instances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The instance resource name in the format projects/{project}/locations/{location}/instances/{instance}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `datafusion.projects.locations.instances.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `datafusion.projects.locations.instances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location for which to retrieve instance information in the format projects/{project}/locations/{location}. If the location is specified as '-' (wildcard), then all regions available to the project are queried, and the results are aggregated. |
| `filter` | query | string | no | List filter. |
| `orderBy` | query | string | no | Sort results. Supported values are "name", "name desc", or "" (unsorted). |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value to use if there are additional results to retrieve for this list request. In the REST JSON response the field is `nextPageToken` (`ListInstancesResponse`); pass its value as `pageToken`. |

### `datafusion.projects.locations.instances.namespaces.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/namespaces/{namespacesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `datafusion.projects.locations.instances.namespaces.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The instance to list its namespaces. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value to use if there are additional results to retrieve for this list request. In the REST JSON response the field is `nextPageToken` (`ListNamespacesResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | By default, only basic information about a namespace is returned (e.g. name). When `NAMESPACE_VIEW_FULL` is specified, additional information associated with a namespace gets returned (e.g. IAM policy set on the namespace) Values: `NAMESPACE_VIEW_UNSPECIFIED`, `NAMESPACE_VIEW_BASIC`, `NAMESPACE_VIEW_FULL`. |

### `datafusion.projects.locations.instances.namespaces.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/namespaces/{namespacesId}`. |

### `datafusion.projects.locations.instances.namespaces.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/namespaces/{namespacesId}`. |

### `datafusion.projects.locations.instances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The name of this instance is in the form of projects/{project}/locations/{location}/instances/{instance}. |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields that the update will overwrite in an instance resource. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask, the label field will be overwritten. |

### `datafusion.projects.locations.instances.restart` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Data Fusion instance which need to be restarted in the form of projects/{project}/locations/{location}/instances/{instance} |

### `datafusion.projects.locations.instances.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `datafusion.projects.locations.instances.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}`. |

### `datafusion.projects.locations.instances.upgrade` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Data Fusion instance which need to be upgraded in the form of projects/{project}/locations/{location}/instances/{instance} Instance will be upgraded with the latest stable version of the Data Fusion. |

### `datafusion.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `datafusion.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datafusion.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datafusion.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datafusion.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `datafusion.projects.locations.removeIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. The resource on which IAM policy to be removed is attached to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/{locationsId1}`. |

### `datafusion.projects.locations.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location for which to retrieve instance information in the format projects/{project}/locations/{location}. |
| `latestPatchOnly` | query | boolean | no | Whether or not to return the latest patch of every available minor version. If true, only the latest patch will be returned. Ex. if allowed versions is \[6.1.1, 6.1.2, 6.2.0\] then response will be \[6.1.2, 6.2.0\] |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value to use if there are additional results to retrieve for this list request. In the REST JSON response the field is `nextPageToken` (`ListAvailableVersionsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `datafusion` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datafusion.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260811) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datafusion.v1.json, v1beta1 (revision 20260811) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datafusion.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/datafusion/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `datafusion.projects.locations.instances.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery documents (`datafusion` v1 revision 20260811, v1beta1 revision 20260811) each list 38 endpoints of the form `https://datafusion.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `australia-southeast1`, `australia-southeast2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`. The method URLs above use the global host `https://datafusion.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://datafusion.africa-south1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://datafusion.googleapis.com/$discovery/rest?version=v1, https://datafusion.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
