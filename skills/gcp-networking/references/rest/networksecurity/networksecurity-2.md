---
source:
  - https://networksecurity.googleapis.com/$discovery/rest?version=v1
  - https://networksecurity.googleapis.com/$discovery/rest?version=v1beta1
---

# Network Security API REST API (networksecurity) (part 2/2)

## Signature / Usage

Base URL: `https://networksecurity.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `networksecurity.projects.locations.interceptEndpointGroups.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/interceptEndpointGroups`
- Lists endpoint groups in a given project and location. See https://google.aip.dev/132.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInterceptEndpointGroupsResponse`

### `networksecurity.projects.locations.interceptEndpointGroups.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates an endpoint group. See https://google.aip.dev/134.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InterceptEndpointGroup`; Response: `Operation`

### `networksecurity.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `networksecurity.projects.locations.mirroringDeploymentGroups.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/mirroringDeploymentGroups`
- Creates a deployment group in a given project and location. See https://google.aip.dev/133.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringDeploymentGroup`; Response: `Operation`

### `networksecurity.projects.locations.mirroringDeploymentGroups.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a deployment group. See https://google.aip.dev/135.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.mirroringDeploymentGroups.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets a specific deployment group. See https://google.aip.dev/131.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MirroringDeploymentGroup`

### `networksecurity.projects.locations.mirroringDeploymentGroups.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/mirroringDeploymentGroups`
- Lists deployment groups in a given project and location. See https://google.aip.dev/132.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMirroringDeploymentGroupsResponse`

### `networksecurity.projects.locations.mirroringDeploymentGroups.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates a deployment group. See https://google.aip.dev/134.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringDeploymentGroup`; Response: `Operation`

### `networksecurity.projects.locations.mirroringDeployments.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/mirroringDeployments`
- Creates a deployment in a given project and location. See https://google.aip.dev/133.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringDeployment`; Response: `Operation`

### `networksecurity.projects.locations.mirroringDeployments.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a deployment. See https://google.aip.dev/135.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.mirroringDeployments.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets a specific deployment. See https://google.aip.dev/131.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MirroringDeployment`

### `networksecurity.projects.locations.mirroringDeployments.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/mirroringDeployments`
- Lists deployments in a given project and location. See https://google.aip.dev/132.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMirroringDeploymentsResponse`

### `networksecurity.projects.locations.mirroringDeployments.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates a deployment. See https://google.aip.dev/134.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringDeployment`; Response: `Operation`

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/mirroringEndpointGroupAssociations`
- Creates an association in a given project and location. See https://google.aip.dev/133.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringEndpointGroupAssociation`; Response: `Operation`

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes an association. See https://google.aip.dev/135.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets a specific association. See https://google.aip.dev/131.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MirroringEndpointGroupAssociation`

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/mirroringEndpointGroupAssociations`
- Lists associations in a given project and location. See https://google.aip.dev/132.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMirroringEndpointGroupAssociationsResponse`

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates an association. See https://google.aip.dev/134.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringEndpointGroupAssociation`; Response: `Operation`

### `networksecurity.projects.locations.mirroringEndpointGroups.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/mirroringEndpointGroups`
- Creates an endpoint group in a given project and location. See https://google.aip.dev/133.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringEndpointGroup`; Response: `Operation`

### `networksecurity.projects.locations.mirroringEndpointGroups.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes an endpoint group. See https://google.aip.dev/135.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.mirroringEndpointGroups.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets a specific endpoint group. See https://google.aip.dev/131.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MirroringEndpointGroup`

### `networksecurity.projects.locations.mirroringEndpointGroups.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/mirroringEndpointGroups`
- Lists endpoint groups in a given project and location. See https://google.aip.dev/132.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMirroringEndpointGroupsResponse`

### `networksecurity.projects.locations.mirroringEndpointGroups.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates an endpoint group. See https://google.aip.dev/134.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MirroringEndpointGroup`; Response: `Operation`

### `networksecurity.projects.locations.operations.cancel`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `networksecurity.projects.locations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `networksecurity.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `networksecurity.projects.locations.rateLimitPolicies.create`

- Versions: v1beta1
- `POST https://networksecurity.googleapis.com/v1beta1/{+parent}/rateLimitPolicies`
- Creates a new `RateLimitPolicy` in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RateLimitPolicy`; Response: `Operation`

### `networksecurity.projects.locations.rateLimitPolicies.delete`

- Versions: v1beta1
- `DELETE https://networksecurity.googleapis.com/v1beta1/{+name}`
- Deletes a single `RateLimitPolicy`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.rateLimitPolicies.get`

- Versions: v1beta1
- `GET https://networksecurity.googleapis.com/v1beta1/{+name}`
- Gets details of a single `RateLimitPolicy`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RateLimitPolicy`

### `networksecurity.projects.locations.rateLimitPolicies.list`

- Versions: v1beta1
- `GET https://networksecurity.googleapis.com/v1beta1/{+parent}/rateLimitPolicies`
- Lists `RateLimitPolicy` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRateLimitPoliciesResponse`

### `networksecurity.projects.locations.rateLimitPolicies.patch`

- Versions: v1beta1
- `PATCH https://networksecurity.googleapis.com/v1beta1/{+name}`
- Updates the parameters of a single `RateLimitPolicy`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RateLimitPolicy`; Response: `Operation`

### `networksecurity.projects.locations.sacAttachments.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/sacAttachments`
- Creates a new SACAttachment in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`SACAttachment` (v1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacattachment), [`SACAttachment` (v1beta1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacattachment-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `country`, `symantecOptions`, `timeZone` (v1beta1 only). Send only the fields of the version you call.

### `networksecurity.projects.locations.sacAttachments.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes the specified attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.sacAttachments.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Returns the specified attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`SACAttachment` (v1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacattachment), [`SACAttachment` (v1beta1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacattachment-v1beta1)

### `networksecurity.projects.locations.sacAttachments.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/sacAttachments`
- Lists SACAttachments in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSACAttachmentsResponse`](../../rest-schemas/networksecurity/networksecurity-1.md#listsacattachmentsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networksecurity.projects.locations.sacRealms.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/sacRealms`
- Creates a new SACRealm in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`SACRealm` (v1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacrealm), [`SACRealm` (v1beta1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacrealm-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `symantecOptions` (v1beta1 only). Send only the fields of the version you call.

### `networksecurity.projects.locations.sacRealms.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes the specified realm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.sacRealms.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Returns the specified realm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`SACRealm` (v1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacrealm), [`SACRealm` (v1beta1)](../../rest-schemas/networksecurity/networksecurity-2.md#sacrealm-v1beta1)

### `networksecurity.projects.locations.sacRealms.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/sacRealms`
- Lists SACRealms in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSACRealmsResponse`](../../rest-schemas/networksecurity/networksecurity-1.md#listsacrealmsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networksecurity.projects.locations.securityProfileGroups.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/securityProfileGroups`
- Creates a new security profile group in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SecurityProfileGroup`; Response: `Operation`

### `networksecurity.projects.locations.securityProfileGroups.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a single security profile group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.securityProfileGroups.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets details of a single security profile group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SecurityProfileGroup`

### `networksecurity.projects.locations.securityProfileGroups.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/securityProfileGroups`
- Lists security profile group resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSecurityProfileGroupsResponse`

### `networksecurity.projects.locations.securityProfileGroups.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates the parameters of a single security profile group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SecurityProfileGroup`; Response: `Operation`

### `networksecurity.projects.locations.securityProfiles.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/securityProfiles`
- Creates a new security profile in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SecurityProfile`; Response: `Operation`

### `networksecurity.projects.locations.securityProfiles.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a single security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.securityProfiles.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets details of a single security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SecurityProfile`

### `networksecurity.projects.locations.securityProfiles.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/securityProfiles`
- Lists security profiles in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSecurityProfilesResponse`

### `networksecurity.projects.locations.securityProfiles.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates the parameters of a single security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SecurityProfile`; Response: `Operation`

### `networksecurity.projects.locations.serverTlsPolicies.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/serverTlsPolicies`
- Creates a new ServerTlsPolicy in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ServerTlsPolicy` (v1)](../../rest-schemas/networksecurity/networksecurity-2.md#servertlspolicy), [`ServerTlsPolicy` (v1beta1)](../../rest-schemas/networksecurity/networksecurity-2.md#servertlspolicy-v1beta1); Response: `Operation`

### `networksecurity.projects.locations.serverTlsPolicies.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a single ServerTlsPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.serverTlsPolicies.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets details of a single ServerTlsPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ServerTlsPolicy` (v1)](../../rest-schemas/networksecurity/networksecurity-2.md#servertlspolicy), [`ServerTlsPolicy` (v1beta1)](../../rest-schemas/networksecurity/networksecurity-2.md#servertlspolicy-v1beta1)

### `networksecurity.projects.locations.serverTlsPolicies.getIamPolicy`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `networksecurity.projects.locations.serverTlsPolicies.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/serverTlsPolicies`
- Lists ServerTlsPolicies in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListServerTlsPoliciesResponse`](../../rest-schemas/networksecurity/networksecurity-1.md#listservertlspoliciesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networksecurity.projects.locations.serverTlsPolicies.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates the parameters of a single ServerTlsPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ServerTlsPolicy` (v1)](../../rest-schemas/networksecurity/networksecurity-2.md#servertlspolicy), [`ServerTlsPolicy` (v1beta1)](../../rest-schemas/networksecurity/networksecurity-2.md#servertlspolicy-v1beta1); Response: `Operation`

### `networksecurity.projects.locations.serverTlsPolicies.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `networksecurity.projects.locations.serverTlsPolicies.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `networksecurity.projects.locations.tlsInspectionPolicies.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/tlsInspectionPolicies`
- Creates a new TlsInspectionPolicy in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TlsInspectionPolicy`; Response: `Operation`

### `networksecurity.projects.locations.tlsInspectionPolicies.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a single TlsInspectionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.tlsInspectionPolicies.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets details of a single TlsInspectionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TlsInspectionPolicy`

### `networksecurity.projects.locations.tlsInspectionPolicies.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/tlsInspectionPolicies`
- Lists TlsInspectionPolicies in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTlsInspectionPoliciesResponse`

### `networksecurity.projects.locations.tlsInspectionPolicies.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates the parameters of a single TlsInspectionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TlsInspectionPolicy`; Response: `Operation`

### `networksecurity.projects.locations.urlLists.create`

- Versions: v1, v1beta1
- `POST https://networksecurity.googleapis.com/v1/{+parent}/urlLists`
- Creates a new UrlList in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UrlList`; Response: `Operation`

### `networksecurity.projects.locations.urlLists.delete`

- Versions: v1, v1beta1
- `DELETE https://networksecurity.googleapis.com/v1/{+name}`
- Deletes a single UrlList.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networksecurity.projects.locations.urlLists.get`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+name}`
- Gets details of a single UrlList.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `UrlList`

### `networksecurity.projects.locations.urlLists.list`

- Versions: v1, v1beta1
- `GET https://networksecurity.googleapis.com/v1/{+parent}/urlLists`
- Lists UrlLists in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListUrlListsResponse`

### `networksecurity.projects.locations.urlLists.patch`

- Versions: v1, v1beta1
- `PATCH https://networksecurity.googleapis.com/v1/{+name}`
- Updates the parameters of a single UrlList.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UrlList`; Response: `Operation`

### Example request

Generated from the Discovery entry of `networksecurity.projects.locations.interceptEndpointGroups.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/interceptEndpointGroups HTTP/1.1
Host: networksecurity.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `networksecurity.projects.locations.interceptEndpointGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of endpoint groups. Example: `projects/123456789/locations/global`. See https://google.aip.dev/132 for more details. |
| `filter` | query | string | no | Optional. Filter expression. See https://google.aip.dev/160#filtering for more details. |
| `orderBy` | query | string | no | Optional. Sort expression. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. See https://google.aip.dev/158 for more details. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListInterceptEndpointGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListInterceptEndpointGroups` must match the call that provided the page token. See https://google.aip.dev/158 for more details. In the REST JSON response the field is `nextPageToken` (`ListInterceptEndpointGroupsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.interceptEndpointGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The resource name of this endpoint group, for example: `projects/123456789/locations/global/interceptEndpointGroups/my-eg`. See https://google.aip.dev/122 for more details. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/interceptEndpointGroups/{interceptEndpointGroupsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Fields are specified relative to the endpoint group (e.g. `description`; \*not\* `intercept_endpoint_group.description`). See https://google.aip.dev/161 for more details. In the REST URL, send each path in lowerCamelCase, relative to the resource: `description`. |

### `networksecurity.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.mirroringDeploymentGroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this deployment group will be created. Format: projects/{project}/locations/{location} |
| `mirroringDeploymentGroupId` | query | string | yes | Required. The ID to use for the new deployment group, which will become the final component of the deployment group's resource name. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringDeploymentGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The deployment group to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringDeploymentGroups/{mirroringDeploymentGroupsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringDeploymentGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the deployment group to retrieve. Format: projects/{project}/locations/{location}/mirroringDeploymentGroups/{mirroring_deployment_group}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringDeploymentGroups/{mirroringDeploymentGroupsId}`. |

### `networksecurity.projects.locations.mirroringDeploymentGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of deployment groups. Example: `projects/123456789/locations/global`. See https://google.aip.dev/132 for more details. |
| `filter` | query | string | no | Optional. Filter expression. See https://google.aip.dev/160#filtering for more details. |
| `orderBy` | query | string | no | Optional. Sort expression. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. See https://google.aip.dev/158 for more details. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListMirroringDeploymentGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListMirroringDeploymentGroups` must match the call that provided the page token. See https://google.aip.dev/158 for more details. In the REST JSON response the field is `nextPageToken` (`ListMirroringDeploymentGroupsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.mirroringDeploymentGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The resource name of this deployment group, for example: `projects/123456789/locations/global/mirroringDeploymentGroups/my-dg`. See https://google.aip.dev/122 for more details. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringDeploymentGroups/{mirroringDeploymentGroupsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Fields are specified relative to the deployment group (e.g. `description`; \*not\* `mirroring_deployment_group.description`). See https://google.aip.dev/161 for more details. In the REST URL, send each path in lowerCamelCase, relative to the resource: `description`. |

### `networksecurity.projects.locations.mirroringDeployments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this deployment will be created. Format: projects/{project}/locations/{location} |
| `mirroringDeploymentId` | query | string | yes | Required. The ID to use for the new deployment, which will become the final component of the deployment's resource name. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringDeployments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringDeployments/{mirroringDeploymentsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringDeployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the deployment to retrieve. Format: projects/{project}/locations/{location}/mirroringDeployments/{mirroring_deployment}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringDeployments/{mirroringDeploymentsId}`. |

### `networksecurity.projects.locations.mirroringDeployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of deployments. Example: `projects/123456789/locations/us-central1-a`. See https://google.aip.dev/132 for more details. |
| `filter` | query | string | no | Optional. Filter expression. See https://google.aip.dev/160#filtering for more details. |
| `orderBy` | query | string | no | Optional. Sort expression. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. See https://google.aip.dev/158 for more details. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListMirroringDeployments` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListMirroringDeployments` must match the call that provided the page token. See https://google.aip.dev/158 for more details. In the REST JSON response the field is `nextPageToken` (`ListMirroringDeploymentsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.mirroringDeployments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The resource name of this deployment, for example: `projects/123456789/locations/us-central1-a/mirroringDeployments/my-dep`. See https://google.aip.dev/122 for more details. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringDeployments/{mirroringDeploymentsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Fields are specified relative to the deployment (e.g. `description`; \*not\* `mirroring_deployment.description`). See https://google.aip.dev/161 for more details. In the REST URL, send each path in lowerCamelCase, relative to the resource: `description`. |

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this association will be created. Format: projects/{project}/locations/{location} |
| `mirroringEndpointGroupAssociationId` | query | string | no | Optional. The ID to use for the new association, which will become the final component of the endpoint group's resource name. If not provided, the server will generate a unique ID. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The association to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringEndpointGroupAssociations/{mirroringEndpointGroupAssociationsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the association to retrieve. Format: projects/{project}/locations/{location}/mirroringEndpointGroupAssociations/{mirroring_endpoint_group_association}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringEndpointGroupAssociations/{mirroringEndpointGroupAssociationsId}`. |

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of associations. Example: `projects/123456789/locations/global`. See https://google.aip.dev/132 for more details. |
| `filter` | query | string | no | Optional. Filter expression. See https://google.aip.dev/160#filtering for more details. |
| `orderBy` | query | string | no | Optional. Sort expression. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. See https://google.aip.dev/158 for more details. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListMirroringEndpointGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListMirroringEndpointGroups` must match the call that provided the page token. See https://google.aip.dev/158 for more details. In the REST JSON response the field is `nextPageToken` (`ListMirroringEndpointGroupAssociationsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.mirroringEndpointGroupAssociations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The resource name of this endpoint group association, for example: `projects/123456789/locations/global/mirroringEndpointGroupAssociations/my-eg-association`. See https://google.aip.dev/122 for more details. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringEndpointGroupAssociations/{mirroringEndpointGroupAssociationsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Fields are specified relative to the association (e.g. `description`; \*not\* `mirroring_endpoint_group_association.description`). See https://google.aip.dev/161 for more details. In the REST URL, send each path in lowerCamelCase, relative to the resource: `description`. |

### `networksecurity.projects.locations.mirroringEndpointGroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this endpoint group will be created. Format: projects/{project}/locations/{location} |
| `mirroringEndpointGroupId` | query | string | yes | Required. The ID to use for the endpoint group, which will become the final component of the endpoint group's resource name. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringEndpointGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The endpoint group to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringEndpointGroups/{mirroringEndpointGroupsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |

### `networksecurity.projects.locations.mirroringEndpointGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the endpoint group to retrieve. Format: projects/{project}/locations/{location}/mirroringEndpointGroups/{mirroring_endpoint_group}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringEndpointGroups/{mirroringEndpointGroupsId}`. |

### `networksecurity.projects.locations.mirroringEndpointGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of endpoint groups. Example: `projects/123456789/locations/global`. See https://google.aip.dev/132 for more details. |
| `filter` | query | string | no | Optional. Filter expression. See https://google.aip.dev/160#filtering for more details. |
| `orderBy` | query | string | no | Optional. Sort expression. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. See https://google.aip.dev/158 for more details. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListMirroringEndpointGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListMirroringEndpointGroups` must match the call that provided the page token. See https://google.aip.dev/158 for more details. In the REST JSON response the field is `nextPageToken` (`ListMirroringEndpointGroupsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.mirroringEndpointGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The resource name of this endpoint group, for example: `projects/123456789/locations/global/mirroringEndpointGroups/my-eg`. See https://google.aip.dev/122 for more details. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mirroringEndpointGroups/{mirroringEndpointGroupsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Must be a UUID4. This request is only idempotent if a `request_id` is provided. See https://google.aip.dev/155 for more details. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Fields are specified relative to the endpoint group (e.g. `description`; \*not\* `mirroring_endpoint_group.description`). See https://google.aip.dev/161 for more details. In the REST URL, send each path in lowerCamelCase, relative to the resource: `description`. |

### `networksecurity.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networksecurity.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networksecurity.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networksecurity.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `networksecurity.projects.locations.rateLimitPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Specifies the value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `rateLimitPolicyId` | query | string | yes | Required. Specifies the ID of the requesting object. If auto-generating Id server-side, remove this field and rate_limit_policy_id from the method_signature of Create RPC |
| `requestId` | query | string | no | Optional. Specifies an optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networksecurity.projects.locations.rateLimitPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rateLimitPolicies/{rateLimitPoliciesId}`. |
| `requestId` | query | string | no | Optional. Specifies an optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networksecurity.projects.locations.rateLimitPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rateLimitPolicies/{rateLimitPoliciesId}`. |

### `networksecurity.projects.locations.rateLimitPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Specifies the parent value for `ListRateLimitPoliciesRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filters results. |
| `orderBy` | query | string | no | Optional. Provides a hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Specifies the requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. Identifies a token for a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListRateLimitPoliciesResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.rateLimitPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Specifies the name of the `RateLimitPolicy` resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rateLimitPolicies/{rateLimitPoliciesId}`. |
| `requestId` | query | string | no | Optional. Specifies an optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Specifies the fields to be overwritten in the `RateLimitPolicy` resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields present in the request will be overwritten. |

### `networksecurity.projects.locations.sacAttachments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, in the form `projects/{project}/locations/{location}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `sacAttachmentId` | query | string | yes | Required. ID of the created attachment. The ID must be 1-63 characters long, and comply with RFC1035. Specifically, it must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |

### `networksecurity.projects.locations.sacAttachments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource, in the form `projects/{project}/locations/{location}/sacAttachments/{sac_attachment}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sacAttachments/{sacAttachmentsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `ignorePartnerDeletionErrors` | query | boolean | no | Optional. If set to true, the request will delete the SAC Attachment even if some steps fail (e.g. deleting the remote Symantec Location). This option is a no-op for partners where it does not apply (e.g. Palo Alto Networks). WARNING: Enabling this option may leave dangling resources in the Broadcom/Symantec customer portal that requires manual cleanup. Only in v1beta1 (not in v1). |

### `networksecurity.projects.locations.sacAttachments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource, in the form `projects/{project}/locations/{location}/sacAttachments/{sac_attachment}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sacAttachments/{sacAttachmentsId}`. |

### `networksecurity.projects.locations.sacAttachments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, in the form `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. An expression that filters the list of results. |
| `orderBy` | query | string | no | Optional. Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListSACAttachmentsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.sacRealms.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, in the form `projects/{project}/locations/global`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `sacRealmId` | query | string | yes | Required. ID of the created realm. The ID must be 1-63 characters long, and comply with RFC1035. Specifically, it must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |

### `networksecurity.projects.locations.sacRealms.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource, in the form `projects/{project}/locations/global/sacRealms/{sacRealm}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sacRealms/{sacRealmsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networksecurity.projects.locations.sacRealms.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource, in the form `projects/{project}/locations/global/sacRealms/{sacRealm}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sacRealms/{sacRealmsId}`. |

### `networksecurity.projects.locations.sacRealms.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, in the form `projects/{project}/locations/global`. |
| `filter` | query | string | no | Optional. An expression that filters the list of results. |
| `orderBy` | query | string | no | Optional. Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListSACRealmsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.securityProfileGroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `SecurityProfileGroup`. Format: `organizations/{organization}/locations/{location}` or `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization}/locations/{location}` (route of `networksecurity.organizations.locations.securityProfileGroups.create`) names another route, not this method (see Notes). |
| `securityProfileGroupId` | query | string | yes | Required. Short name of the `SecurityProfileGroup` resource to be created. This value must be 1 to 63 characters long, contain only lowercase letters, numbers, and hyphens, and must not start with a number. For example, `security-profile-group1`. |

### `networksecurity.projects.locations.securityProfileGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `SecurityProfileGroup` to delete. Format: `organizations/{organization}/locations/{location}/securityProfileGroups/{security_profile_group}` or `projects/{project}/locations/{location}/securityProfileGroups/{security_profile_group}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityProfileGroups/{securityProfileGroupsId}`. In the text, `organizations/{organization}/locations/{location}/securityProfileGroups/{security_profile_group}` (route of `networksecurity.organizations.locations.securityProfileGroups.delete`) names another route, not this method (see Notes). |
| `etag` | query | string | no | Optional. If the client-provided `etag` is out of date, the delete request returns an `ABORTED` error. |

### `networksecurity.projects.locations.securityProfileGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `SecurityProfileGroup` to get. Format: `organizations/{organization}/locations/{location}/securityProfileGroups/{security_profile_group}` or `projects/{project}/locations/{location}/securityProfileGroups/{security_profile_group}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityProfileGroups/{securityProfileGroupsId}`. In the text, `organizations/{organization}/locations/{location}/securityProfileGroups/{security_profile_group}` (route of `networksecurity.organizations.locations.securityProfileGroups.get`) names another route, not this method (see Notes). |

### `networksecurity.projects.locations.securityProfileGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project or organization and location from which the `SecurityProfileGroup` resources are listed. Format: `organizations/{organization}/locations/{location}` or `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization}/locations/{location}` (route of `networksecurity.organizations.locations.securityProfileGroups.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of `SecurityProfileGroup` resources to return per call. The maximum value is 1000; values above 1000 are coerced to 1000. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSecurityProfileGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSecurityProfileGroups` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListSecurityProfileGroupsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.securityProfileGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. Name of the `SecurityProfileGroup` resource. Format: `organizations/{organization}/locations/{location}/securityProfileGroups/{security_profile_group}` or `projects/{project}/locations/{location}/securityProfileGroups/{security_profile_group}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityProfileGroups/{securityProfileGroupsId}`. In the text, `organizations/{organization}/locations/{location}/securityProfileGroups/{security_profile_group}` (route of `networksecurity.organizations.locations.securityProfileGroups.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `SecurityProfileGroup` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. |

### `networksecurity.projects.locations.securityProfiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `SecurityProfile`. Format: `organizations/{organization}/locations/{location}` or `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization}/locations/{location}` (route of `networksecurity.organizations.locations.securityProfiles.create`) names another route, not this method (see Notes). |
| `securityProfileId` | query | string | yes | Required. Short name of the `SecurityProfile` resource to be created. This value must be 1 to 63 characters long, contain only lowercase letters, numbers, and hyphens, and must not start with a number. For example, `security-profile1`. |

### `networksecurity.projects.locations.securityProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `SecurityProfile` to delete. Format: `organizations/{organization}/locations/{location}/securityProfiles/{security_profile}` or `projects/{project}/locations/{location}/securityProfiles/{security_profile}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityProfiles/{securityProfilesId}`. In the text, `organizations/{organization}/locations/{location}/securityProfiles/{security_profile}` (route of `networksecurity.organizations.locations.securityProfiles.delete`) names another route, not this method (see Notes). |
| `etag` | query | string | no | Optional. If the client-provided `etag` is out of date, the delete request returns an `ABORTED` error. |

### `networksecurity.projects.locations.securityProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `SecurityProfile` to get. Format: `organizations/{organization}/locations/{location}/securityProfiles/{security_profile}` or `projects/{project}/locations/{location}/securityProfiles/{security_profile}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityProfiles/{securityProfilesId}`. In the text, `organizations/{organization}/locations/{location}/securityProfiles/{security_profile}` (route of `networksecurity.organizations.locations.securityProfiles.get`) names another route, not this method (see Notes). |

### `networksecurity.projects.locations.securityProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project or organization and location from which the `SecurityProfile` resources are listed. Format: `organizations/{organization}/locations/{location}` or `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization}/locations/{location}` (route of `networksecurity.organizations.locations.securityProfiles.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of `SecurityProfile` resources to return per call. The maximum value is 1000; values above 1000 are coerced to 1000. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSecurityProfiles` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSecurityProfiles` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListSecurityProfilesResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.securityProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. Name of the `SecurityProfile` resource. Format: `organizations/{organization}/locations/{location}/securityProfiles/{security_profile}` or `projects/{project}/locations/{location}/securityProfiles/{security_profile}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityProfiles/{securityProfilesId}`. In the text, `organizations/{organization}/locations/{location}/securityProfiles/{security_profile}` (route of `networksecurity.organizations.locations.securityProfiles.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `SecurityProfile` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. |

### `networksecurity.projects.locations.serverTlsPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the ServerTlsPolicy. Must be in the format `projects/*/locations/{location}`. |
| `serverTlsPolicyId` | query | string | yes | Required. Short name of the ServerTlsPolicy resource to be created. This value should be 1-63 characters long, containing only letters, numbers, hyphens, and underscores, and should not start with a number. E.g. "server_mtls_policy". |

### `networksecurity.projects.locations.serverTlsPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ServerTlsPolicy to delete. Must be in the format `projects/*/locations/{location}/serverTlsPolicies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serverTlsPolicies/{serverTlsPoliciesId}`. |

### `networksecurity.projects.locations.serverTlsPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ServerTlsPolicy to get. Must be in the format `projects/*/locations/{location}/serverTlsPolicies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serverTlsPolicies/{serverTlsPoliciesId}`. |

### `networksecurity.projects.locations.serverTlsPolicies.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serverTlsPolicies/{serverTlsPoliciesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networksecurity.projects.locations.serverTlsPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the ServerTlsPolicies should be listed, specified in the format `projects/*/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of ServerTlsPolicies to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListServerTlsPoliciesResponse` Indicates that this is a continuation of a prior `ListServerTlsPolicies` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListServerTlsPoliciesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. Setting this field to `true` will opt the request into returning the resources that are reachable, and into including the names of those that were unreachable in the \[ListServerTlsPoliciesResponse.unreachable\] field. This can only be `true` when reading across collections e.g. when `parent` is set to `"projects/example/locations/-"`. |

### `networksecurity.projects.locations.serverTlsPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ServerTlsPolicy resource. It matches the pattern `projects/*/locations/{location}/serverTlsPolicies/{server_tls_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serverTlsPolicies/{serverTlsPoliciesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ServerTlsPolicy resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networksecurity.projects.locations.serverTlsPolicies.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serverTlsPolicies/{serverTlsPoliciesId}`. |

### `networksecurity.projects.locations.serverTlsPolicies.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serverTlsPolicies/{serverTlsPoliciesId}`. |

### `networksecurity.projects.locations.tlsInspectionPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the TlsInspectionPolicy. Must be in the format `projects/{project}/locations/{location}`. |
| `tlsInspectionPolicyId` | query | string | yes | Required. Short name of the TlsInspectionPolicy resource to be created. This value should be 1-63 characters long, containing only letters, numbers, hyphens, and underscores, and should not start with a number. E.g. "tls_inspection_policy1". |

### `networksecurity.projects.locations.tlsInspectionPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TlsInspectionPolicy to delete. Must be in the format `projects/{project}/locations/{location}/tlsInspectionPolicies/{tls_inspection_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tlsInspectionPolicies/{tlsInspectionPoliciesId}`. |
| `force` | query | boolean | no | If set to true, any rules for this TlsInspectionPolicy will also be deleted. (Otherwise, the request will only work if the TlsInspectionPolicy has no rules.) |

### `networksecurity.projects.locations.tlsInspectionPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TlsInspectionPolicy to get. Must be in the format `projects/{project}/locations/{location}/tlsInspectionPolicies/{tls_inspection_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tlsInspectionPolicies/{tlsInspectionPoliciesId}`. |

### `networksecurity.projects.locations.tlsInspectionPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the TlsInspectionPolicies should be listed, specified in the format `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of TlsInspectionPolicies to return per call. |
| `pageToken` | query | string | no | The value returned by the last 'ListTlsInspectionPoliciesResponse' Indicates that this is a continuation of a prior 'ListTlsInspectionPolicies' call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListTlsInspectionPoliciesResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.tlsInspectionPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Name is of the form projects/{project}/locations/{location}/tlsInspectionPolicies/{tls_inspection_policy} tls_inspection_policy should match the pattern:(^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tlsInspectionPolicies/{tlsInspectionPoliciesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the TlsInspectionPolicy resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networksecurity.projects.locations.urlLists.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the UrlList. Must be in the format `projects/*/locations/{location}`. |
| `urlListId` | query | string | yes | Required. Short name of the UrlList resource to be created. This value should be 1-63 characters long, containing only letters, numbers, hyphens, and underscores, and should not start with a number. E.g. "url_list". |

### `networksecurity.projects.locations.urlLists.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the UrlList to delete. Must be in the format `projects/*/locations/{location}/urlLists/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/urlLists/{urlListsId}`. |

### `networksecurity.projects.locations.urlLists.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the UrlList to get. Must be in the format `projects/*/locations/{location}/urlLists/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/urlLists/{urlListsId}`. |

### `networksecurity.projects.locations.urlLists.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the UrlLists should be listed, specified in the format `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of UrlLists to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListUrlListsResponse` Indicates that this is a continuation of a prior `ListUrlLists` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListUrlListsResponse`); pass its value as `pageToken`. |

### `networksecurity.projects.locations.urlLists.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource provided by the user. Name is of the form projects/{project}/locations/{location}/urlLists/{url_list} url_list should match the pattern:(^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/urlLists/{urlListsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the UrlList resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `networksecurity` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/networksecurity.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networksecurity.v1.json, v1beta1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networksecurity.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/networksecurity/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `networksecurity.projects.locations.sacRealms.create` is "Creates a new SACRealm in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `networksecurity.projects.locations.sacRealms.list` is "Lists SACRealms in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery documents (`networksecurity` v1 revision 20261104, v1beta1 revision 20261104) each list 12 endpoints of the form `https://networksecurity.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://networksecurity.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://networksecurity.us-central1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://networksecurity.googleapis.com/$discovery/rest?version=v1, https://networksecurity.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
