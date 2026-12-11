---
source: https://accesscontextmanager.googleapis.com/$discovery/rest?version=v1
---

# Access Context Manager API REST API (accesscontextmanager)

## Signature / Usage

Base URL: `https://accesscontextmanager.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `accesscontextmanager.accessPolicies.accessLevels.create`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+parent}/accessLevels`
- Creates an access level. The long-running operation from this RPC has a successful status after the access level propagates to long-lasting storage. If access levels contain errors, an error response is returned for the first error encountered.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccessLevel`; Response: `Operation`

### `accesscontextmanager.accessPolicies.accessLevels.delete`

- Versions: v1
- `DELETE https://accesscontextmanager.googleapis.com/v1/{+name}`
- Deletes an access level based on the resource name. The long-running operation from this RPC has a successful status after the access level has been removed from long-lasting storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `accesscontextmanager.accessPolicies.accessLevels.get`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+name}`
- Gets an access level based on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessLevel`

### `accesscontextmanager.accessPolicies.accessLevels.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+parent}/accessLevels`
- Lists all access levels for an access policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAccessLevelsResponse`

### `accesscontextmanager.accessPolicies.accessLevels.patch`

- Versions: v1
- `PATCH https://accesscontextmanager.googleapis.com/v1/{+name}`
- Updates an access level. The long-running operation from this RPC has a successful status after the changes to the access level propagate to long-lasting storage. If access levels contain errors, an error response is returned for the first error encountered.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccessLevel`; Response: `Operation`

### `accesscontextmanager.accessPolicies.accessLevels.replaceAll`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+parent}/accessLevels:replaceAll`
- Replaces all existing access levels in an access policy with the access levels provided. This is done atomically. The long-running operation from this RPC has a successful status after all replacements propagate to long-lasting storage. If the replacement contains errors, an error response is returned for the first error encountered. Upon error, the replacement is cancelled, and existing access levels are not affected. The `Operation.response` field contains `ReplaceAccessLevelsResponse`. Removing access levels contained in existing service perimeters results in an error.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReplaceAccessLevelsRequest`; Response: `Operation`

### `accesscontextmanager.accessPolicies.accessLevels.testIamPermissions`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the IAM permissions that the caller has on the specified Access Context Manager resource. The resource can be an AccessPolicy, AccessLevel, or ServicePerimeter. This method does not support other resources. \*\*IAM Permissions\*\*: No specific IAM permission is required to call this method. It returns the subset of the requested permissions that the caller possesses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.create`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+parent}/authorizedOrgsDescs`
- Creates an authorized orgs desc. The long-running operation from this RPC has a successful status after the authorized orgs desc propagates to long-lasting storage. If an authorized orgs desc contains errors, an error response is returned for the first error encountered. The name of this `AuthorizedOrgsDesc` will be assigned during creation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuthorizedOrgsDesc`; Response: `Operation`

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.delete`

- Versions: v1
- `DELETE https://accesscontextmanager.googleapis.com/v1/{+name}`
- Deletes an authorized orgs desc based on the resource name. The long-running operation from this RPC has a successful status after the authorized orgs desc is removed from long-lasting storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.get`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+name}`
- Gets an authorized orgs desc based on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuthorizedOrgsDesc`

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+parent}/authorizedOrgsDescs`
- Lists all authorized orgs descs for an access policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuthorizedOrgsDescsResponse`

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.patch`

- Versions: v1
- `PATCH https://accesscontextmanager.googleapis.com/v1/{+name}`
- Updates an authorized orgs desc. The long-running operation from this RPC has a successful status after the authorized orgs desc propagates to long-lasting storage. If an authorized orgs desc contains errors, an error response is returned for the first error encountered. Only the organization list in `AuthorizedOrgsDesc` can be updated. The `name`, `authorization_type`, `asset_type`, and `authorization_direction` cannot be updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuthorizedOrgsDesc`; Response: `Operation`

### `accesscontextmanager.accessPolicies.create`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/accessPolicies`
- Creates an access policy. This method fails if the organization already has an access policy. The long-running operation has a successful status after the access policy propagates to long-lasting storage. Syntactic and basic semantic errors are returned in `metadata` as a BadRequest proto.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccessPolicy`; Response: `Operation`

### `accesscontextmanager.accessPolicies.delete`

- Versions: v1
- `DELETE https://accesscontextmanager.googleapis.com/v1/{+name}`
- Deletes an access policy based on the resource name. The long-running operation has a successful status after the access policy is removed from long-lasting storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `accesscontextmanager.accessPolicies.get`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+name}`
- Returns an access policy based on the name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessPolicy`

### `accesscontextmanager.accessPolicies.getIamPolicy`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM policy for the specified Access Context Manager access policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `accesscontextmanager.accessPolicies.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/accessPolicies`
- Lists all access policies in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAccessPoliciesResponse`

### `accesscontextmanager.accessPolicies.patch`

- Versions: v1
- `PATCH https://accesscontextmanager.googleapis.com/v1/{+name}`
- Updates an access policy. The long-running operation from this RPC has a successful status after the changes to the access policy propagate to long-lasting storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AccessPolicy`; Response: `Operation`

### `accesscontextmanager.accessPolicies.servicePerimeters.commit`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+parent}/servicePerimeters:commit`
- Commits the dry-run specification for all the service perimeters in an access policy. A commit operation on a service perimeter involves copying its `spec` field to the `status` field of the service perimeter. Only service perimeters with `use_explicit_dry_run_spec` field set to true are affected by a commit operation. The long-running operation from this RPC has a successful status after the dry-run specifications for all the service perimeters have been committed. If a commit fails, it causes the long-running operation to return an error response and the entire commit operation is cancelled. When successful, the `Operation.response` field contains `CommitServicePerimetersResponse`. The `dry_run` and the `spec` fields are cleared after a successful commit operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CommitServicePerimetersRequest`; Response: `Operation`

### `accesscontextmanager.accessPolicies.servicePerimeters.create`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+parent}/servicePerimeters`
- Creates a service perimeter. The long-running operation from this RPC has a successful status after the service perimeter propagates to long-lasting storage. If a service perimeter contains errors, an error response is returned for the first error encountered.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServicePerimeter`; Response: `Operation`

### `accesscontextmanager.accessPolicies.servicePerimeters.delete`

- Versions: v1
- `DELETE https://accesscontextmanager.googleapis.com/v1/{+name}`
- Deletes a service perimeter based on the resource name. The long-running operation from this RPC has a successful status after the service perimeter is removed from long-lasting storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `accesscontextmanager.accessPolicies.servicePerimeters.get`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+name}`
- Gets a service perimeter based on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServicePerimeter`

### `accesscontextmanager.accessPolicies.servicePerimeters.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+parent}/servicePerimeters`
- Lists all service perimeters for an access policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServicePerimetersResponse`

### `accesscontextmanager.accessPolicies.servicePerimeters.patch`

- Versions: v1
- `PATCH https://accesscontextmanager.googleapis.com/v1/{+name}`
- Updates a service perimeter. The long-running operation from this RPC has a successful status after the service perimeter propagates to long-lasting storage. If a service perimeter contains errors, an error response is returned for the first error encountered.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServicePerimeter`; Response: `Operation`

### `accesscontextmanager.accessPolicies.servicePerimeters.replaceAll`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+parent}/servicePerimeters:replaceAll`
- Replaces all existing service perimeters in an access policy with the service perimeters provided. This is done atomically. The long-running operation from this RPC has a successful status after all replacements propagate to long-lasting storage. Replacements containing errors result in an error response for the first error encountered. Upon an error, replacements are cancelled and existing service perimeters are not affected. The `Operation.response` field contains `ReplaceServicePerimetersResponse`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReplaceServicePerimetersRequest`; Response: `Operation`

### `accesscontextmanager.accessPolicies.servicePerimeters.testIamPermissions`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the IAM permissions that the caller has on the specified Access Context Manager resource. The resource can be an AccessPolicy, AccessLevel, or ServicePerimeter. This method does not support other resources. \*\*IAM Permissions\*\*: No specific IAM permission is required to call this method. It returns the subset of the requested permissions that the caller possesses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `accesscontextmanager.accessPolicies.setIamPolicy`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM policy for the specified Access Context Manager access policy. This method replaces the existing IAM policy on the access policy. The IAM policy controls the set of users who can perform specific operations on the Access Context Manager access policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `accesscontextmanager.accessPolicies.testIamPermissions`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the IAM permissions that the caller has on the specified Access Context Manager resource. The resource can be an AccessPolicy, AccessLevel, or ServicePerimeter. This method does not support other resources. \*\*IAM Permissions\*\*: No specific IAM permission is required to call this method. It returns the subset of the requested permissions that the caller possesses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `accesscontextmanager.folders.lookupConfiguredServicePerimeter`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+resource}:lookupConfiguredServicePerimeter`
- Looks up the configured service perimeter for a given resource. Format: `['projects/{projectNumber}', 'folders/{folderNumber}']`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LookupConfiguredServicePerimeterResponse`

### `accesscontextmanager.operations.cancel`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `accesscontextmanager.operations.delete`

- Versions: v1
- `DELETE https://accesscontextmanager.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `accesscontextmanager.operations.get`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `accesscontextmanager.operations.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `accesscontextmanager.organizations.gcpUserAccessBindings.create`

- Versions: v1
- `POST https://accesscontextmanager.googleapis.com/v1/{+parent}/gcpUserAccessBindings`
- Creates a GcpUserAccessBinding. If the client specifies a name, the server ignores it. Fails if a resource already exists with the same group_key. Completion of this long-running operation does not necessarily signify that the new binding is deployed onto all affected users, which may take more time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GcpUserAccessBinding`; Response: `Operation`

### `accesscontextmanager.organizations.gcpUserAccessBindings.delete`

- Versions: v1
- `DELETE https://accesscontextmanager.googleapis.com/v1/{+name}`
- Deletes a GcpUserAccessBinding. Completion of this long-running operation does not necessarily signify that the binding deletion is deployed onto all affected users, which may take more time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `accesscontextmanager.organizations.gcpUserAccessBindings.get`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+name}`
- Gets the GcpUserAccessBinding with the given name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GcpUserAccessBinding`

### `accesscontextmanager.organizations.gcpUserAccessBindings.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+parent}/gcpUserAccessBindings`
- Lists all GcpUserAccessBindings for a Google Cloud organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGcpUserAccessBindingsResponse`

### `accesscontextmanager.organizations.gcpUserAccessBindings.patch`

- Versions: v1
- `PATCH https://accesscontextmanager.googleapis.com/v1/{+name}`
- Updates a GcpUserAccessBinding. Completion of this long-running operation does not necessarily signify that the changed binding is deployed onto all affected users, which may take more time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GcpUserAccessBinding`; Response: `Operation`

### `accesscontextmanager.permissions.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/permissions`
- Lists all supported permissions in VPC Service Controls ingress and egress rules for Granular Controls.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSupportedPermissionsResponse`

### `accesscontextmanager.projects.lookupConfiguredServicePerimeter`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/{+resource}:lookupConfiguredServicePerimeter`
- Looks up the configured service perimeter for a given resource. Format: `['projects/{projectNumber}', 'folders/{folderNumber}']`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LookupConfiguredServicePerimeterResponse`

### `accesscontextmanager.services.get`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/services/{name}`
- Returns a VPC-SC supported service based on the service name. \*\*IAM Permissions\*\*: Requires the following IAM permissions to use this method: - `serviceusage.services.use` on the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SupportedService`

### `accesscontextmanager.services.list`

- Versions: v1
- `GET https://accesscontextmanager.googleapis.com/v1/services`
- Lists all VPC-SC supported services. \*\*IAM Permissions\*\*: Requires the following IAM permissions to use this method: - `serviceusage.services.use` on the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSupportedServicesResponse`

### Example request

Generated from the Discovery entry of `accesscontextmanager.accessPolicies.accessLevels.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/accessPolicies/ACCESS_POLICY/accessLevels/ACCESS_LEVEL HTTP/1.1
Host: accesscontextmanager.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `accesscontextmanager.accessPolicies.accessLevels.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy which owns this Access Level. Format: `accessPolicies/{policy_id}` |

### `accesscontextmanager.accessPolicies.accessLevels.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the Access Level. Format: `accessPolicies/{policy_id}/accessLevels/{access_level_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/accessLevels/{accessLevelsId}`. |

### `accesscontextmanager.accessPolicies.accessLevels.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the Access Level. Format: `accessPolicies/{policy_id}/accessLevels/{access_level_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/accessLevels/{accessLevelsId}`. |
| `accessLevelFormat` | query | string enum | no | Whether to return `BasicLevels` in the Cloud Common Expression Language rather than as `BasicLevels`. Defaults to `AS_DEFINED`, where Access Levels are returned as `BasicLevels` or `CustomLevels` based on how they were created. If set to `CEL`, all Access Levels are returned as `CustomLevels`. In the `CEL` case, `BasicLevels` are translated to equivalent `CustomLevels`. Values: `LEVEL_FORMAT_UNSPECIFIED`, `AS_DEFINED`, `CEL`. |

### `accesscontextmanager.accessPolicies.accessLevels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy to list Access Levels from. Format: `accessPolicies/{policy_id}` |
| `accessLevelFormat` | query | string enum | no | Whether to return `BasicLevels` in the Cloud Common Expression Language, as `CustomLevels`, rather than as `BasicLevels`. Defaults to returning `AccessLevels` in the format they were defined. Values: `LEVEL_FORMAT_UNSPECIFIED`, `AS_DEFINED`, `CEL`. |
| `pageSize` | query | integer (int32) | no | Number of Access Levels to include in the list. Default 100. |
| `pageToken` | query | string | no | Next page token for the next batch of Access Level instances. Defaults to the first page of results. In the REST JSON response the field is `nextPageToken` (`ListAccessLevelsResponse`); pass its value as `pageToken`. |

### `accesscontextmanager.accessPolicies.accessLevels.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name for the `AccessLevel`. Format: `accessPolicies/{access_policy}/accessLevels/{access_level}`. The `access_level` component must begin with a letter, followed by alphanumeric characters or `_`. Its maximum length is 50 characters. After you create an `AccessLevel`, you cannot change its `name`. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/accessLevels/{accessLevelsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask to control which fields get updated. Must be non-empty. |

### `accesscontextmanager.accessPolicies.accessLevels.replaceAll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy which owns these Access Levels. Format: `accessPolicies/{policy_id}` |

### `accesscontextmanager.accessPolicies.accessLevels.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/accessLevels/{accessLevelsId}`. |

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy which owns this Authorized Orgs Desc. Format: `accessPolicies/{policy_id}` |

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the Authorized Orgs Desc. Format: `accessPolicies/{policy_id}/authorizedOrgsDescs/{authorized_orgs_desc_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/authorizedOrgsDescs/{authorizedOrgsDescsId}`. |

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the Authorized Orgs Desc. Format: `accessPolicies/{policy_id}/authorizedOrgsDescs/{authorized_orgs_desc_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/authorizedOrgsDescs/{authorizedOrgsDescsId}`. |

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy to list Authorized Orgs Desc from. Format: `accessPolicies/{policy_id}` |
| `pageSize` | query | integer (int32) | no | Number of Authorized Orgs Descs to include in the list. Default 100. |
| `pageToken` | query | string | no | Next page token for the next batch of Authorized Orgs Desc instances. Defaults to the first page of results. In the REST JSON response the field is `nextPageToken` (`ListAuthorizedOrgsDescsResponse`); pass its value as `pageToken`. |

### `accesscontextmanager.accessPolicies.authorizedOrgsDescs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name for the `AuthorizedOrgsDesc`. Format: `accessPolicies/{access_policy}/authorizedOrgsDescs/{authorized_orgs_desc}`. The `authorized_orgs_desc` component must begin with a letter, followed by alphanumeric characters or `_`. After you create an `AuthorizedOrgsDesc`, you cannot change its `name`. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/authorizedOrgsDescs/{authorizedOrgsDescsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask to control which fields get updated. Must be non-empty. |

### `accesscontextmanager.accessPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the access policy to delete. Format: `accessPolicies/{policy_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}`. |

### `accesscontextmanager.accessPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the access policy to get. Format: `accessPolicies/{policy_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}`. |

### `accesscontextmanager.accessPolicies.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}`. |

### `accesscontextmanager.accessPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Number of AccessPolicy instances to include in the list. Default 100. |
| `pageToken` | query | string | no | Next page token for the next batch of AccessPolicy instances. Defaults to the first page of results. In the REST JSON response the field is `nextPageToken` (`ListAccessPoliciesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Resource name for the container to list AccessPolicy instances from. Format: `organizations/{org_id}` |

### `accesscontextmanager.accessPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. Resource name of the `AccessPolicy`. Format: `accessPolicies/{access_policy}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask to control which fields get updated. Must be non-empty. |

### `accesscontextmanager.accessPolicies.servicePerimeters.commit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the parent Access Policy which owns all Service Perimeters in scope for the commit operation. Format: `accessPolicies/{policy_id}` |

### `accesscontextmanager.accessPolicies.servicePerimeters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy which owns this Service Perimeter. Format: `accessPolicies/{policy_id}` |

### `accesscontextmanager.accessPolicies.servicePerimeters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the Service Perimeter. Format: `accessPolicies/{policy_id}/servicePerimeters/{service_perimeter_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/servicePerimeters/{servicePerimetersId}`. |

### `accesscontextmanager.accessPolicies.servicePerimeters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the Service Perimeter. Format: `accessPolicies/{policy_id}/servicePerimeters/{service_perimeter_id}` Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/servicePerimeters/{servicePerimetersId}`. |
| `deletedPrincipalSyntax` | query | string enum | no | Optional. If true, the response will contain the deleted principal syntax for identities that support it. Values: `DELETED_PRINCIPAL_SYNTAX_SUPPORT_UNSPECIFIED`, `DELETED_PRINCIPAL_SYNTAX_SUPPORT_DISABLED`, `DELETED_PRINCIPAL_SYNTAX_SUPPORT_ENABLED`. |

### `accesscontextmanager.accessPolicies.servicePerimeters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy to list Service Perimeters from. Format: `accessPolicies/{policy_id}` |
| `deletedPrincipalSyntax` | query | string enum | no | Optional. If true, the response will contain the deleted principal syntax for identities that support it. Values: `DELETED_PRINCIPAL_SYNTAX_SUPPORT_UNSPECIFIED`, `DELETED_PRINCIPAL_SYNTAX_SUPPORT_DISABLED`, `DELETED_PRINCIPAL_SYNTAX_SUPPORT_ENABLED`. |
| `pageSize` | query | integer (int32) | no | Number of Service Perimeters to include in the list. Default 100. |
| `pageToken` | query | string | no | Next page token for the next batch of Service Perimeter instances. Defaults to the first page of results. In the REST JSON response the field is `nextPageToken` (`ListServicePerimetersResponse`); pass its value as `pageToken`. |

### `accesscontextmanager.accessPolicies.servicePerimeters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name for the `ServicePerimeter`. Format: `accessPolicies/{access_policy}/servicePerimeters/{service_perimeter}`. The `service_perimeter` component must begin with a letter, followed by alphanumeric characters or `_`. After you create a `ServicePerimeter`, you cannot change its `name`. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/servicePerimeters/{servicePerimetersId}`. |
| `deletedPrincipalSyntax` | query | string enum | no | Optional. If true, the response will contain the deleted principal syntax for identities that support it and the request can contain identities with deleted principal syntax. Values: `DELETED_PRINCIPAL_SYNTAX_SUPPORT_UNSPECIFIED`, `DELETED_PRINCIPAL_SYNTAX_SUPPORT_DISABLED`, `DELETED_PRINCIPAL_SYNTAX_SUPPORT_ENABLED`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask to control which fields get updated. Must be non-empty. |

### `accesscontextmanager.accessPolicies.servicePerimeters.replaceAll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name for the access policy which owns these Service Perimeters. Format: `accessPolicies/{policy_id}` |

### `accesscontextmanager.accessPolicies.servicePerimeters.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}/servicePerimeters/{servicePerimetersId}`. |

### `accesscontextmanager.accessPolicies.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}`. |

### `accesscontextmanager.accessPolicies.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `accessPolicies/{accessPoliciesId}`. |

### `accesscontextmanager.folders.lookupConfiguredServicePerimeter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. The resource to resolve (for example, `projects/123` or `folders/456`). Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `accesscontextmanager.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `accesscontextmanager.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `accesscontextmanager.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `accesscontextmanager.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `accesscontextmanager.organizations.gcpUserAccessBindings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Example: "organizations/256" |

### `accesscontextmanager.organizations.gcpUserAccessBindings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Example: "organizations/256/gcpUserAccessBindings/b3-BhcX_Ud5N" Format for this method (from its `flatPath`): `organizations/{organizationsId}/gcpUserAccessBindings/{gcpUserAccessBindingsId}`. |

### `accesscontextmanager.organizations.gcpUserAccessBindings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Example: "organizations/256/gcpUserAccessBindings/b3-BhcX_Ud5N" Format for this method (from its `flatPath`): `organizations/{organizationsId}/gcpUserAccessBindings/{gcpUserAccessBindingsId}`. |

### `accesscontextmanager.organizations.gcpUserAccessBindings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Example: "organizations/256" |
| `filter` | query | string | no | Optional. Filters the results by principal type. Uses the AIP-160 (https://google.aip.dev/160) filter syntax. Only the following filters are supported: \* `principal:group_key`: bindings for groups. This is the default when the filter is empty. \* `principal:service_account OR principal:service_account_project_number`: bindings for service accounts. \* `principal:federated_principal`: bindings for federated principals. Values can be in snake_case or camelCase. Whitespace and the order of `OR` terms don't matter. Any other filter returns an `INVALID_ARGUMENT` error. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return. The server may return fewer items. If left blank, the server may return any number of items. |
| `pageToken` | query | string | no | Optional. If left blank, returns the first page. To enumerate all items, use the next_page_token from your previous list operation. In the REST JSON response the field is `nextPageToken` (`ListGcpUserAccessBindingsResponse`); pass its value as `pageToken`. |

### `accesscontextmanager.organizations.gcpUserAccessBindings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Assigned by the server during creation. The last segment has an arbitrary length and has only URI unreserved characters (as defined by RFC 3986 Section 2.3 (https://tools.ietf.org/html/rfc3986#section-2.3)). Should not be specified by the client during creation. Example: `"organizations/256/gcpUserAccessBindings/b3-BhcX_Ud5N"` Format for this method (from its `flatPath`): `organizations/{organizationsId}/gcpUserAccessBindings/{gcpUserAccessBindingsId}`. |
| `append` | query | boolean | no | Optional. This field controls whether or not certain repeated settings in the update request overwrite or append to existing settings on the binding. If true, then append. Otherwise overwrite. So far, only `scoped_access_settings` with `session_settings` supports appending. Global `access_levels`, `access_levels` in `scoped_access_settings`, `dry_run_access_levels`, and `session_settings` are not compatible with append functionality, and the request will return an error if `append=true` when these settings are in the `update_mask`. The request will also return an error if `append=true` when `"scoped_access_settings"` is not set in the `update_mask`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Only the fields specified in this mask are updated. Because `name` and `group_key` cannot be changed, `update_mask` is required and may only contain the following fields: `access_levels`, `dry_run_access_levels`, `session_settings`, `scoped_access_settings`. update_mask { paths: "access_levels" }. In the REST URL, send each path in lowerCamelCase: `groupKey`, `accessLevels`, `dryRunAccessLevels`, `sessionSettings`, `scopedAccessSettings` (see Notes). |

### `accesscontextmanager.permissions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. This flag specifies the maximum number of permissions to return per page. Default value is 100. |
| `pageToken` | query | string | no | Optional. Use this token to retrieve a specific page of results. Default is the first page. In the REST JSON response the field is `nextPageToken` (`ListSupportedPermissionsResponse`); pass its value as `pageToken`. |

### `accesscontextmanager.projects.lookupConfiguredServicePerimeter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. The resource to resolve (for example, `projects/123` or `folders/456`). Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `accesscontextmanager.services.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the service to get information about. The names must be in the same format as used in defining a service perimeter, for example, `storage.googleapis.com`. |

### `accesscontextmanager.services.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | This flag specifies the maximum number of services to return per page. Default value is 100. |
| `pageToken` | query | string | no | Use this token to retrieve a specific page of results. Default is the first page. In the REST JSON response the field is `nextPageToken` (`ListSupportedServicesResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1 of `accesscontextmanager` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/accesscontextmanager.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261027) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/accesscontextmanager.v1.json). Resources on this page: accessPolicies, folders, operations, organizations, permissions, projects, services.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/accesscontextmanager/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `accesscontextmanager.accessPolicies.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://accesscontextmanager.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
