---
source:
  - https://apphub.googleapis.com/$discovery/rest?version=v1
  - https://apphub.googleapis.com/$discovery/rest?version=v1alpha
---

# App Hub API REST API (apphub)

## Signature / Usage

Base URL: `https://apphub.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `apphub.projects.locations.applications.create`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+parent}/applications`
- Creates an Application in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Application`](../../rest-schemas/apphub/apphub.md#application) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `apphub.projects.locations.applications.delete`

- Versions: v1, v1alpha
- `DELETE https://apphub.googleapis.com/v1/{+name}`
- Deletes an Application in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apphub.projects.locations.applications.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets an Application in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Application`](../../rest-schemas/apphub/apphub.md#application) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.applications.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `apphub.projects.locations.applications.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/applications`
- Lists Applications in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListApplicationsResponse`](../../rest-schemas/apphub/apphub.md#listapplicationsresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.applications.patch`

- Versions: v1, v1alpha
- `PATCH https://apphub.googleapis.com/v1/{+name}`
- Updates an Application in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Application`](../../rest-schemas/apphub/apphub.md#application) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `apphub.projects.locations.applications.services.create`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+parent}/services`
- Creates a Service in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Service`](../../rest-schemas/apphub/apphub.md#service) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `apphub.projects.locations.applications.services.delete`

- Versions: v1, v1alpha
- `DELETE https://apphub.googleapis.com/v1/{+name}`
- Deletes a Service from an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apphub.projects.locations.applications.services.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets a Service in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Service`](../../rest-schemas/apphub/apphub.md#service) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.applications.services.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/services`
- Lists Services in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListServicesResponse`](../../rest-schemas/apphub/apphub.md#listservicesresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.applications.services.patch`

- Versions: v1, v1alpha
- `PATCH https://apphub.googleapis.com/v1/{+name}`
- Updates a Service in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Service`](../../rest-schemas/apphub/apphub.md#service) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `apphub.projects.locations.applications.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `apphub.projects.locations.applications.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `apphub.projects.locations.applications.workloads.create`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+parent}/workloads`
- Creates a Workload in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Workload`](../../rest-schemas/apphub/apphub.md#workload) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `apphub.projects.locations.applications.workloads.delete`

- Versions: v1, v1alpha
- `DELETE https://apphub.googleapis.com/v1/{+name}`
- Deletes a Workload from an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apphub.projects.locations.applications.workloads.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets a Workload in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Workload`](../../rest-schemas/apphub/apphub.md#workload) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.applications.workloads.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/workloads`
- Lists Workloads in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListWorkloadsResponse`](../../rest-schemas/apphub/apphub.md#listworkloadsresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.applications.workloads.patch`

- Versions: v1, v1alpha
- `PATCH https://apphub.googleapis.com/v1/{+name}`
- Updates a Workload in an Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Workload`](../../rest-schemas/apphub/apphub.md#workload) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `apphub.projects.locations.detachServiceProjectAttachment`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+name}:detachServiceProjectAttachment`
- Detaches a service project from a host project. You can call this API from any service project without needing access to the host project that it is attached to.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DetachServiceProjectAttachmentRequest`; Response: `DetachServiceProjectAttachmentResponse`

### `apphub.projects.locations.discoveredServices.findUnregistered`

- Versions: v1alpha
- `GET https://apphub.googleapis.com/v1alpha/{+parent}/discoveredServices:findUnregistered`
- Finds unregistered services in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FindUnregisteredServicesResponse`

### `apphub.projects.locations.discoveredServices.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets a Discovered Service in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`DiscoveredService`](../../rest-schemas/apphub/apphub.md#discoveredservice) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.discoveredServices.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/discoveredServices`
- Lists Discovered Services that can be added to an Application in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListDiscoveredServicesResponse`](../../rest-schemas/apphub/apphub.md#listdiscoveredservicesresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.discoveredServices.lookup`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/discoveredServices:lookup`
- Lists a Discovered Service in a host project and location, with a given resource URI.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`LookupDiscoveredServiceResponse`](../../rest-schemas/apphub/apphub.md#lookupdiscoveredserviceresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apphub.projects.locations.discoveredWorkloads.findUnregistered`

- Versions: v1alpha
- `GET https://apphub.googleapis.com/v1alpha/{+parent}/discoveredWorkloads:findUnregistered`
- Finds unregistered workloads in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FindUnregisteredWorkloadsResponse`

### `apphub.projects.locations.discoveredWorkloads.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets a Discovered Workload in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DiscoveredWorkload`

### `apphub.projects.locations.discoveredWorkloads.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/discoveredWorkloads`
- Lists Discovered Workloads that can be added to an Application in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDiscoveredWorkloadsResponse`

### `apphub.projects.locations.discoveredWorkloads.lookup`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/discoveredWorkloads:lookup`
- Lists a Discovered Workload in a host project and location, with a given resource URI.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LookupDiscoveredWorkloadResponse`

### `apphub.projects.locations.extendedMetadataSchemas.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets an Extended Metadata Schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ExtendedMetadataSchema`

### `apphub.projects.locations.extendedMetadataSchemas.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/extendedMetadataSchemas`
- Lists Extended Metadata Schemas available in a host project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExtendedMetadataSchemasResponse`

### `apphub.projects.locations.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `apphub.projects.locations.getBoundary`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets a Boundary.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Boundary`

### `apphub.projects.locations.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `apphub.projects.locations.lookupServiceProjectAttachment`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}:lookupServiceProjectAttachment`
- Lists a service project attachment for a given service project. You can call this API from any project to find if it is attached to a host project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LookupServiceProjectAttachmentResponse`

### `apphub.projects.locations.operations.cancel`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `apphub.projects.locations.operations.delete`

- Versions: v1, v1alpha
- `DELETE https://apphub.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apphub.projects.locations.operations.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apphub.projects.locations.operations.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `apphub.projects.locations.serviceProjectAttachments.create`

- Versions: v1, v1alpha
- `POST https://apphub.googleapis.com/v1/{+parent}/serviceProjectAttachments`
- Attaches a service project to the host project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceProjectAttachment`; Response: `Operation`

### `apphub.projects.locations.serviceProjectAttachments.delete`

- Versions: v1, v1alpha
- `DELETE https://apphub.googleapis.com/v1/{+name}`
- Deletes a service project attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `apphub.projects.locations.serviceProjectAttachments.get`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+name}`
- Gets a service project attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServiceProjectAttachment`

### `apphub.projects.locations.serviceProjectAttachments.list`

- Versions: v1, v1alpha
- `GET https://apphub.googleapis.com/v1/{+parent}/serviceProjectAttachments`
- Lists service projects attached to the host project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceProjectAttachmentsResponse`

### `apphub.projects.locations.updateBoundary`

- Versions: v1, v1alpha
- `PATCH https://apphub.googleapis.com/v1/{+name}`
- Updates a Boundary.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Boundary`; Response: `Operation`

### Example request

Generated from the Discovery entry of `apphub.projects.locations.applications.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/applications/APPLICATION HTTP/1.1
Host: apphub.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `apphub.projects.locations.applications.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location to create Application in. Expected format: `projects/{project}/locations/{location}`. |
| `applicationId` | query | string | yes | Required. The Application identifier. Must contain only lowercase letters, numbers or hyphens, with the first character a letter, the last a letter or a number, and a 63 character maximum. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `apphub.projects.locations.applications.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Application to delete. Expected format: `projects/{project}/locations/{location}/applications/{application}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `apphub.projects.locations.applications.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Application to fetch. Expected format: `projects/{project}/locations/{location}/applications/{application}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |

### `apphub.projects.locations.applications.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `apphub.projects.locations.applications.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location to list Applications on. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListApplicationsResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.applications.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of an Application. Format: `"projects/{host-project-id}/locations/{location}/applications/{application-id}"` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Application resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. The API changes the values of the fields as specified in the update_mask. The API ignores the values of all fields not covered by the update_mask. You can also unset a field by not specifying it in the updated message, but adding the field to the mask. This clears whatever value the field previously had. |

### `apphub.projects.locations.applications.services.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Fully qualified name of the parent Application to create the Service in. Expected format: `projects/{project}/locations/{location}/applications/{application}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `serviceId` | query | string | yes | Required. The Service identifier. Must contain only lowercase letters, numbers or hyphens, with the first character a letter, the last a letter or a number, and a 63 character maximum. |

### `apphub.projects.locations.applications.services.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Service to delete from an Application. Expected format: `projects/{project}/locations/{location}/applications/{application}/services/{service}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}/services/{servicesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `apphub.projects.locations.applications.services.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Service to fetch. Expected format: `projects/{project}/locations/{location}/applications/{application}/services/{service}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}/services/{servicesId}`. |

### `apphub.projects.locations.applications.services.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Fully qualified name of the parent Application to list Services for. Expected format: `projects/{project}/locations/{location}/applications/{application}`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListServicesResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.applications.services.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of a Service. Format: `"projects/{host-project-id}/locations/{location}/applications/{application-id}/services/{service-id}"` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}/services/{servicesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Service resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. The API changes the values of the fields as specified in the update_mask. The API ignores the values of all fields not covered by the update_mask. You can also unset a field by not specifying it in the updated message, but adding the field to the mask. This clears whatever value the field previously had. |

### `apphub.projects.locations.applications.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |

### `apphub.projects.locations.applications.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |

### `apphub.projects.locations.applications.workloads.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Fully qualified name of the Application to create Workload in. Expected format: `projects/{project}/locations/{location}/applications/{application}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `workloadId` | query | string | yes | Required. The Workload identifier. Must contain only lowercase letters, numbers or hyphens, with the first character a letter, the last a letter or a number, and a 63 character maximum. |

### `apphub.projects.locations.applications.workloads.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Workload to delete from an Application. Expected format: `projects/{project}/locations/{location}/applications/{application}/workloads/{workload}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}/workloads/{workloadsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `apphub.projects.locations.applications.workloads.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Workload to fetch. Expected format: `projects/{project}/locations/{location}/applications/{application}/workloads/{workload}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}/workloads/{workloadsId}`. |

### `apphub.projects.locations.applications.workloads.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Fully qualified name of the parent Application to list Workloads for. Expected format: `projects/{project}/locations/{location}/applications/{application}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListWorkloadsResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.applications.workloads.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Workload. Format: `"projects/{host-project-id}/locations/{location}/applications/{application-id}/workloads/{workload-id}"` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}/workloads/{workloadsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Workload resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. The API changes the values of the fields as specified in the update_mask. The API ignores the values of all fields not covered by the update_mask. You can also unset a field by not specifying it in the updated message, but adding the field to the mask. This clears whatever value the field previously had. |

### `apphub.projects.locations.detachServiceProjectAttachment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Service project id and location to detach from a host project. Only global location is supported. Expected format: `projects/{project}/locations/{location}`. |

### `apphub.projects.locations.discoveredServices.findUnregistered` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location to find unregistered Discovered Services on. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`FindUnregisteredServicesResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.discoveredServices.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Discovered Service to fetch. Expected format: `projects/{project}/locations/{location}/discoveredServices/{discoveredService}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredServices/{discoveredServicesId}`. |

### `apphub.projects.locations.discoveredServices.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location to list Discovered Services on. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListDiscoveredServicesResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.discoveredServices.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Host project ID and location to lookup Discovered Service in. Expected format: `projects/{project}/locations/{location}`. |
| `uri` | query | string | yes | Required. Resource URI to find DiscoveredService for. Accepts both project number and project ID and does translation when needed. |

### `apphub.projects.locations.discoveredWorkloads.findUnregistered` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location to find unregistered Discovered Workloads on. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`FindUnregisteredWorkloadsResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.discoveredWorkloads.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the Discovered Workload to fetch. Expected format: `projects/{project}/locations/{location}/discoveredWorkloads/{discoveredWorkload}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredWorkloads/{discoveredWorkloadsId}`. |

### `apphub.projects.locations.discoveredWorkloads.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location to list Discovered Workloads on. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListDiscoveredWorkloadsResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.discoveredWorkloads.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Host project ID and location to lookup Discovered Workload in. Expected format: `projects/{project}/locations/{location}`. |
| `uri` | query | string | yes | Required. Resource URI to find Discovered Workload for. Accepts both project number and project ID and does translation when needed. |

### `apphub.projects.locations.extendedMetadataSchemas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Schema resource name. Format: `projects/{project}/locations/{location}/extendedMetadataSchemas/{extended_metadata_schema}`. `{extended_metadata_schema}` has the format `"apphub.googleapis.com/{SchemaName}"`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/extendedMetadataSchemas/{extendedMetadataSchemasId}`. |

### `apphub.projects.locations.extendedMetadataSchemas.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location to list Extended Metadata Schemas on. Expected format: `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListExtendedMetadataSchemasResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `apphub.projects.locations.getBoundary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the boundary to retrieve. Format: `projects/{project}/locations/{location}/boundary`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/boundary`. |

### `apphub.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.lookupServiceProjectAttachment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Service project ID and location to lookup service project attachment for. Only global location is supported. Expected format: `projects/{project}/locations/{location}`. |

### `apphub.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apphub.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apphub.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apphub.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `apphub.projects.locations.serviceProjectAttachments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Host project ID and location to which service project is being attached. Only global location is supported. Expected format: `projects/{project}/locations/{location}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `serviceProjectAttachmentId` | query | string | yes | Required. The service project attachment identifier must contain the project id of the service project specified in the service_project_attachment.service_project field. |

### `apphub.projects.locations.serviceProjectAttachments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the service project attachment to delete. Expected format: `projects/{project}/locations/{location}/serviceProjectAttachments/{serviceProjectAttachment}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceProjectAttachments/{serviceProjectAttachmentsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `apphub.projects.locations.serviceProjectAttachments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Fully qualified name of the service project attachment to retrieve. Expected format: `projects/{project}/locations/{location}/serviceProjectAttachments/{serviceProjectAttachment}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceProjectAttachments/{serviceProjectAttachmentsId}`. |

### `apphub.projects.locations.serviceProjectAttachments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Host project ID and location to list service project attachments. Only global location is supported. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListServiceProjectAttachmentsResponse`); pass its value as `pageToken`. |

### `apphub.projects.locations.updateBoundary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the boundary. Format: "projects/{project}/locations/{location}/boundary" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/boundary`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Boundary resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `apphub` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/apphub.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261111) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/apphub.v1.json, v1alpha (revision 20261111) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/apphub.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/apphub/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`apphub` v1 revision 20261111, v1alpha revision 20261111) each list 42 endpoints of the form `https://apphub.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://apphub.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://apphub.africa-south1.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 11 methods (`apphub.projects.locations.applications.list` … `apphub.projects.locations.serviceProjectAttachments.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://apphub.googleapis.com/$discovery/rest?version=v1, https://apphub.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
