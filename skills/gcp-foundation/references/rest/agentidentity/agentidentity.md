---
source:
  - https://agentidentity.googleapis.com/$discovery/rest?version=v1
  - https://agentidentity.googleapis.com/$discovery/rest?version=v1beta
  - https://agentidentity.googleapis.com/$discovery/rest?version=v1alpha
---

# Agent Identity API REST API (agentidentity)

## Signature / Usage

Base URL: `https://agentidentity.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `agentidentity.projects.locations.accessSummaries.get`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+name}`
- Gets details of a single access summary.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AccessSummary`

### `agentidentity.projects.locations.accessSummaries.list`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+parent}/accessSummaries`
- Lists access summaries in a given project and location. Supported filters: - `workload_id`: Filter by the SPIFFE ID of the agent. Example: `workload_id="spiffe://example.com/ns/default/sa/my-agent"`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAccessSummariesResponse`

### `agentidentity.projects.locations.authProviders.authorizations.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://agentidentity.googleapis.com/v1/{+name}`
- Deletes a single authorization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `agentidentity.projects.locations.authProviders.authorizations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+name}`
- Gets details of a single authorization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Authorization`

### `agentidentity.projects.locations.authProviders.authorizations.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `agentidentity.projects.locations.authProviders.authorizations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+parent}/authorizations`
- Lists authorizations in the parent `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuthorizationsResponse`

### `agentidentity.projects.locations.authProviders.authorizations.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `agentidentity.projects.locations.authProviders.authorizations.testIamPermissions`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `agentidentity.projects.locations.authProviders.create`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+parent}/authProviders`
- Creates a new auth provider in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuthProvider`; Response: `AuthProvider`

### `agentidentity.projects.locations.authProviders.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://agentidentity.googleapis.com/v1/{+name}`
- Deletes a single auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `agentidentity.projects.locations.authProviders.disable`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+name}:disable`
- Disables a single auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DisableAuthProviderRequest`; Response: `AuthProvider`

### `agentidentity.projects.locations.authProviders.enable`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+name}:enable`
- Enables a single auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnableAuthProviderRequest`; Response: `AuthProvider`

### `agentidentity.projects.locations.authProviders.get`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+name}`
- Gets details of a single auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuthProvider`

### `agentidentity.projects.locations.authProviders.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `agentidentity.projects.locations.authProviders.list`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+parent}/authProviders`
- Lists auth providers in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuthProvidersResponse`

### `agentidentity.projects.locations.authProviders.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://agentidentity.googleapis.com/v1/{+name}`
- Updates the parameters of a single auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuthProvider`; Response: `AuthProvider`

### `agentidentity.projects.locations.authProviders.query`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+parent}/authProviders:query`
- Queries which auth providers are used by a given workload ID.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryAuthProvidersResponse`

### `agentidentity.projects.locations.authProviders.queryWorkloads`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+name}:queryWorkloads`
- Queries which workloads are using a given auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryWorkloadsResponse`

### `agentidentity.projects.locations.authProviders.resolveAuthorization`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+name}:resolveAuthorization`
- Resolves an authorization for a user on an auth provider, creating one if it does not exist or returning an existing one.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResolveAuthorizationRequest`; Response: `ResolveAuthorizationResponse`

### `agentidentity.projects.locations.authProviders.revokeAuthorization`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+name}:revokeAuthorization`
- Revokes all authorizations for a specific user on an auth provider. This deletes all authorization records associated with the user and auth provider, effectively revoking access across all agents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RevokeAuthorizationRequest`; Response: `RevokeAuthorizationResponse`

### `agentidentity.projects.locations.authProviders.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `agentidentity.projects.locations.authProviders.testIamPermissions`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `agentidentity.projects.locations.authProviders.undelete`

- Versions: v1, v1beta, v1alpha
- `POST https://agentidentity.googleapis.com/v1/{+name}:undelete`
- Undeletes a single auth provider.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UndeleteAuthProviderRequest`; Response: `AuthProvider`

### `agentidentity.projects.locations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `agentidentity.projects.locations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://agentidentity.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### Example request

Generated from the Discovery entry of `agentidentity.projects.locations.accessSummaries.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/accessSummaries/ACCESS_SUMMARY HTTP/1.1
Host: agentidentity.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `agentidentity.projects.locations.accessSummaries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the access summary. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accessSummaries/{accessSummariesId}`. |

### `agentidentity.projects.locations.accessSummaries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the search is performed. Format: projects/{project}/locations/{location} |
| `filter` | query | string | no | Optional. Filter string to restrict the results. Currently supports filtering by `workload_id` or `auth_provider_name`. If no filter is provided, returns all access summaries for the requested project and location. Format: `workload_id=""` or `auth_provider_name=""` |
| `orderBy` | query | string | no | Optional. This field is currently ignored. Defaults to ordering by (auth_provider_id, user_id) in ascending order. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum page size is 1000. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAccessSummariesResponse`); pass its value as `pageToken`. |

### `agentidentity.projects.locations.authProviders.authorizations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the authorization to delete. Format: projects/{project}/locations/{location}/authProviders/{auth_provider}/authorizations/{authorization}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}/authorizations/{authorizationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `agentidentity.projects.locations.authProviders.authorizations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the authorization. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}/authorizations/{authorizationsId}`. |

### `agentidentity.projects.locations.authProviders.authorizations.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}/authorizations/{authorizationsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `agentidentity.projects.locations.authProviders.authorizations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the search is performed. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |
| `filter` | query | string | no | Optional. Filter string to restrict the results. Currently supports filtering by `client_user_id` only. Format: `client_user_id=""` |
| `orderBy` | query | string | no | Optional. This field is currently ignored. Defaults to ordering by authorization_id in ascending order. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum page size is 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAuthorizations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListAuthorizations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListAuthorizationsResponse`); pass its value as `pageToken`. |

### `agentidentity.projects.locations.authProviders.authorizations.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}/authorizations/{authorizationsId}`. |

### `agentidentity.projects.locations.authProviders.authorizations.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}/authorizations/{authorizationsId}`. |

### `agentidentity.projects.locations.authProviders.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the auth provider is created. Format: projects/{project}/locations/{location} |
| `authProviderId` | query | string | yes | Required. The ID to use for the auth provider, which will become the final segment of the auth provider's resource name. This value should be 1-63 characters, and valid characters are /a-z-/. The first character must be a lowercase letter, and the last character must be a lowercase letter or a number. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `agentidentity.projects.locations.authProviders.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the auth provider. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `agentidentity.projects.locations.authProviders.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the auth provider. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |

### `agentidentity.projects.locations.authProviders.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the auth provider. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |

### `agentidentity.projects.locations.authProviders.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the auth provider. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}`. |

### `agentidentity.projects.locations.authProviders.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `agentidentity.projects.locations.authProviders.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the search is performed. Format: projects/{project}/locations/{location} |
| `filter` | query | string | no | Optional. Filter results. This field is currently ignored. |
| `orderBy` | query | string | no | Optional. Currently ignored. Defaults to ordering by auth_provider_id in ascending order. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum page size is 1000. |
| `pageToken` | query | string | no | Optional. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, the first page is returned. In the REST JSON response the field is `nextPageToken` (`ListAuthProvidersResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | Optional. Deleted auth providers will be kept with a soft-delete for 30 days before being purged. If this field is set to `true`, deleted auth providers will also be returned. |

### `agentidentity.projects.locations.authProviders.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The full resource name of the auth provider. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the auth provider resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields present in the request will be overwritten. |

### `agentidentity.projects.locations.authProviders.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the search is performed. Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum page size is 1000. |
| `pageToken` | query | string | no | Optional. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, the first page is returned. A page token, received from a previous QueryAuthProviders call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to QueryAuthProviders must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`QueryAuthProvidersResponse`); pass its value as `pageToken`. |
| `workloadId` | query | string | yes | Required. The workload identifier to filter by. |

### `agentidentity.projects.locations.authProviders.queryWorkloads` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the auth provider to query. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. The maximum page size is 1000. |
| `pageToken` | query | string | no | Optional. A token, which can be sent as `page_token` to retrieve the next page. When paginating, all other parameters provided to `QueryWorkloads` must match the call that provided the page token. If this field is omitted, the first page is returned. In the REST JSON response the field is `nextPageToken` (`QueryWorkloadsResponse`); pass its value as `pageToken`. |

### `agentidentity.projects.locations.authProviders.resolveAuthorization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the auth provider to resolve authorization for. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |

### `agentidentity.projects.locations.authProviders.revokeAuthorization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the auth provider. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |

### `agentidentity.projects.locations.authProviders.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}`. |

### `agentidentity.projects.locations.authProviders.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authProviders/{authProvidersId}`. |

### `agentidentity.projects.locations.authProviders.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the auth provider. Format: projects/{project}/locations/{location}/authProviders/{auth_provider} |

### `agentidentity.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `agentidentity.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `agentidentity` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/agentidentity.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261203) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/agentidentity.v1.json, v1beta (revision 20261203) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/agentidentity.v1beta.json, v1alpha (revision 20261203) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/agentidentity.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/agentidentity/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `agentidentity.projects.locations.authProviders.authorizations.list` is "Lists authorizations in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/authProviders/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery documents (`agentidentity` v1 revision 20261203, v1beta revision 20261203, v1alpha revision 20261203) each list 8 endpoints of the form `https://agentidentity.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `eu`, `us`, `us-central1`, `us-east1`, `us-east4`, `us-east7`, `us-west1`, `us-west8`. The method URLs above use the global host `https://agentidentity.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://agentidentity.us.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of `agentidentity.projects.locations.accessSummaries.list`, `agentidentity.projects.locations.authProviders.authorizations.list`, `agentidentity.projects.locations.authProviders.list`, `agentidentity.projects.locations.authProviders.query`, `agentidentity.projects.locations.authProviders.queryWorkloads` and `agentidentity.projects.locations.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://agentidentity.googleapis.com/$discovery/rest?version=v1, https://agentidentity.googleapis.com/$discovery/rest?version=v1beta, https://agentidentity.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
