---
source: https://orgpolicy.googleapis.com/$discovery/rest?version=v2
---

# Organization Policy API REST API (orgpolicy)

## Signature / Usage

Base URL: `https://orgpolicy.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `orgpolicy.folders.constraints.list`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+parent}/constraints`
- Lists constraints that could be applied on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2ListConstraintsResponse`

### `orgpolicy.folders.policies.create`

- Versions: v2
- `POST https://orgpolicy.googleapis.com/v2/{+parent}/policies`
- Creates a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint does not exist. Returns a `google.rpc.Status` with `google.rpc.Code.ALREADY_EXISTS` if the policy already exists on the given Google Cloud resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2Policy`; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.folders.policies.delete`

- Versions: v2
- `DELETE https://orgpolicy.googleapis.com/v2/{+name}`
- Deletes a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint or organization policy does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: —; Response: `GoogleProtobufEmpty`

### `orgpolicy.folders.policies.get`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+name}`
- Gets a policy on a resource. If no policy is set on the resource, `NOT_FOUND` is returned. The entity tag (ETag) can be used with `UpdatePolicy()` to update a policy during read-modify-write.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.folders.policies.getEffectivePolicy`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+name}:getEffectivePolicy`
- Gets the effective policy on a resource. This is the result of merging policies in the resource hierarchy and evaluating conditions. The returned policy will not have an ETag or `condition` set because it is an evaluated policy across multiple resources. Subtrees of Resource Manager resource hierarchy with 'under:' prefix will not be expanded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.folders.policies.list`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+parent}/policies`
- Retrieves all of the policies that exist on a particular resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2ListPoliciesResponse`

### `orgpolicy.folders.policies.patch`

- Versions: v2
- `PATCH https://orgpolicy.googleapis.com/v2/{+name}`
- Updates a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint or the policy doesn't exist. Returns a `google.rpc.Status` with `google.rpc.Code.ABORTED` if the ETag supplied in the request doesn't match the persisted ETag of the policy. Note: the supplied policy will perform a full overwrite of all fields.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2Policy`; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.organizations.constraints.list`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+parent}/constraints`
- Lists constraints that could be applied on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2ListConstraintsResponse`

### `orgpolicy.organizations.customConstraints.create`

- Versions: v2
- `POST https://orgpolicy.googleapis.com/v2/{+parent}/customConstraints`
- Creates a custom constraint. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the organization does not exist. Returns a `google.rpc.Status` with `google.rpc.Code.ALREADY_EXISTS` if the constraint already exists on the given organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2CustomConstraint`; Response: `GoogleCloudOrgpolicyV2CustomConstraint`

### `orgpolicy.organizations.customConstraints.delete`

- Versions: v2
- `DELETE https://orgpolicy.googleapis.com/v2/{+name}`
- Deletes a custom constraint. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: —; Response: `GoogleProtobufEmpty`

### `orgpolicy.organizations.customConstraints.get`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+name}`
- Gets a custom or managed constraint. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the custom or managed constraint does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2CustomConstraint`

### `orgpolicy.organizations.customConstraints.list`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+parent}/customConstraints`
- Retrieves all of the custom constraints that exist on a particular organization resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2ListCustomConstraintsResponse`

### `orgpolicy.organizations.customConstraints.patch`

- Versions: v2
- `PATCH https://orgpolicy.googleapis.com/v2/{+name}`
- Updates a custom constraint. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint does not exist. Note: the supplied policy will perform a full overwrite of all fields.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2CustomConstraint`; Response: `GoogleCloudOrgpolicyV2CustomConstraint`

### `orgpolicy.organizations.policies.create`

- Versions: v2
- `POST https://orgpolicy.googleapis.com/v2/{+parent}/policies`
- Creates a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint does not exist. Returns a `google.rpc.Status` with `google.rpc.Code.ALREADY_EXISTS` if the policy already exists on the given Google Cloud resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2Policy`; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.organizations.policies.delete`

- Versions: v2
- `DELETE https://orgpolicy.googleapis.com/v2/{+name}`
- Deletes a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint or organization policy does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: —; Response: `GoogleProtobufEmpty`

### `orgpolicy.organizations.policies.get`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+name}`
- Gets a policy on a resource. If no policy is set on the resource, `NOT_FOUND` is returned. The entity tag (ETag) can be used with `UpdatePolicy()` to update a policy during read-modify-write.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.organizations.policies.getEffectivePolicy`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+name}:getEffectivePolicy`
- Gets the effective policy on a resource. This is the result of merging policies in the resource hierarchy and evaluating conditions. The returned policy will not have an ETag or `condition` set because it is an evaluated policy across multiple resources. Subtrees of Resource Manager resource hierarchy with 'under:' prefix will not be expanded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.organizations.policies.list`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+parent}/policies`
- Retrieves all of the policies that exist on a particular resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2ListPoliciesResponse`

### `orgpolicy.organizations.policies.patch`

- Versions: v2
- `PATCH https://orgpolicy.googleapis.com/v2/{+name}`
- Updates a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint or the policy doesn't exist. Returns a `google.rpc.Status` with `google.rpc.Code.ABORTED` if the ETag supplied in the request doesn't match the persisted ETag of the policy. Note: the supplied policy will perform a full overwrite of all fields.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2Policy`; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.projects.constraints.list`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+parent}/constraints`
- Lists constraints that could be applied on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2ListConstraintsResponse`

### `orgpolicy.projects.policies.create`

- Versions: v2
- `POST https://orgpolicy.googleapis.com/v2/{+parent}/policies`
- Creates a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint does not exist. Returns a `google.rpc.Status` with `google.rpc.Code.ALREADY_EXISTS` if the policy already exists on the given Google Cloud resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2Policy`; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.projects.policies.delete`

- Versions: v2
- `DELETE https://orgpolicy.googleapis.com/v2/{+name}`
- Deletes a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint or organization policy does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: —; Response: `GoogleProtobufEmpty`

### `orgpolicy.projects.policies.get`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+name}`
- Gets a policy on a resource. If no policy is set on the resource, `NOT_FOUND` is returned. The entity tag (ETag) can be used with `UpdatePolicy()` to update a policy during read-modify-write.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.projects.policies.getEffectivePolicy`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+name}:getEffectivePolicy`
- Gets the effective policy on a resource. This is the result of merging policies in the resource hierarchy and evaluating conditions. The returned policy will not have an ETag or `condition` set because it is an evaluated policy across multiple resources. Subtrees of Resource Manager resource hierarchy with 'under:' prefix will not be expanded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2Policy`

### `orgpolicy.projects.policies.list`

- Versions: v2
- `GET https://orgpolicy.googleapis.com/v2/{+parent}/policies`
- Retrieves all of the policies that exist on a particular resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`, `https://www.googleapis.com/auth/organizationpolicy.readonly`
- Request: —; Response: `GoogleCloudOrgpolicyV2ListPoliciesResponse`

### `orgpolicy.projects.policies.patch`

- Versions: v2
- `PATCH https://orgpolicy.googleapis.com/v2/{+name}`
- Updates a policy. Returns a `google.rpc.Status` with `google.rpc.Code.NOT_FOUND` if the constraint or the policy doesn't exist. Returns a `google.rpc.Status` with `google.rpc.Code.ABORTED` if the ETag supplied in the request doesn't match the persisted ETag of the policy. Note: the supplied policy will perform a full overwrite of all fields.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/organizationpolicy`
- Request: `GoogleCloudOrgpolicyV2Policy`; Response: `GoogleCloudOrgpolicyV2Policy`

### Example request

Generated from the Discovery entry of `orgpolicy.folders.constraints.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/folders/FOLDER/constraints HTTP/1.1
Host: orgpolicy.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `orgpolicy.folders.constraints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Google Cloud resource that parents the constraint. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `projects/{project_number}` (route of `orgpolicy.projects.constraints.list`), `projects/{project_id}` (route of `orgpolicy.projects.constraints.list`), `organizations/{organization_number}` (route of `orgpolicy.organizations.constraints.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Size of the pages to be returned. This is not used, but the server may at any point start using this field to limit page size. |
| `pageToken` | query | string | no | Page token used to retrieve the next page. This is not used, but the server may at any point start using this field. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOrgpolicyV2ListConstraintsResponse`); pass its value as `pageToken`. |

### `orgpolicy.folders.policies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Google Cloud resource that will parent the new policy. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `projects/{project_number}` (route of `orgpolicy.projects.policies.create`), `projects/{project_id}` (route of `orgpolicy.projects.policies.create`), `organizations/{organization_number}` (route of `orgpolicy.organizations.policies.create`) name other routes, not this method (see Notes). |

### `orgpolicy.folders.policies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the policy to delete. See the policy entry for naming rules. Format for this method (from its `flatPath`): `folders/{foldersId}/policies/{policiesId}`. |
| `etag` | query | string | no | Optional. The current entity tag (ETag) of the organization policy. If an ETag is provided and doesn't match the current ETag of the policy, deletion of the policy will be blocked and an `ABORTED` error will be returned. |

### `orgpolicy.folders.policies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the policy. See Policy for naming requirements. Format for this method (from its `flatPath`): `folders/{foldersId}/policies/{policiesId}`. |

### `orgpolicy.folders.policies.getEffectivePolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The effective policy to compute. See Policy for naming requirements. Format for this method (from its `flatPath`): `folders/{foldersId}/policies/{policiesId}`. |

### `orgpolicy.folders.policies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The target Google Cloud resource that parents the set of constraints and policies that will be returned from this call. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `projects/{project_number}` (route of `orgpolicy.projects.policies.list`), `projects/{project_id}` (route of `orgpolicy.projects.policies.list`), `organizations/{organization_number}` (route of `orgpolicy.organizations.policies.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Size of the pages to be returned. This is not used, but the server may at any point start using this field to limit page size. |
| `pageToken` | query | string | no | Page token used to retrieve the next page. This is not used, but the server may at any point start using this field. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOrgpolicyV2ListPoliciesResponse`); pass its value as `pageToken`. |

### `orgpolicy.folders.policies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the policy. Must be one of the following forms, where `constraint_name` is the name of the constraint that this policy configures: \* `projects/{project_number}/policies/{constraint_name}` \* `folders/{folder_number}/policies/{constraint_name}` \* `organizations/{organization_number}/policies/{constraint_name}` For example, `projects/123/policies/compute.disableSerialPortAccess`. Note: `projects/{project_id}/policies/{constraint_name}` is also an acceptable name for API requests, but responses will return the name using the equivalent project number. Format for this method (from its `flatPath`): `folders/{foldersId}/policies/{policiesId}`. In the text, `projects/{project_number}/policies/{constraint_name}` (route of `orgpolicy.projects.policies.patch`), `organizations/{organization_number}/policies/{constraint_name}` (route of `orgpolicy.organizations.policies.patch`), `projects/123/policies/compute.disableSerialPortAccess` (route of `orgpolicy.projects.policies.patch`), `projects/{project_id}/policies/{constraint_name}` (route of `orgpolicy.projects.policies.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask used to specify the fields to be overwritten in the policy. The fields specified in the update_mask are relative to the policy, not the full request. |

### `orgpolicy.organizations.constraints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Google Cloud resource that parents the constraint. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `projects/{project_number}` (route of `orgpolicy.projects.constraints.list`), `projects/{project_id}` (route of `orgpolicy.projects.constraints.list`), `folders/{folder_number}` (route of `orgpolicy.folders.constraints.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Size of the pages to be returned. This is not used, but the server may at any point start using this field to limit page size. |
| `pageToken` | query | string | no | Page token used to retrieve the next page. This is not used, but the server may at any point start using this field. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOrgpolicyV2ListConstraintsResponse`); pass its value as `pageToken`. |

### `orgpolicy.organizations.customConstraints.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Must be in the following form: \* `organizations/{organization_id}` |

### `orgpolicy.organizations.customConstraints.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the custom constraint to delete. See the custom constraint entry for naming rules. Format for this method (from its `flatPath`): `organizations/{organizationsId}/customConstraints/{customConstraintsId}`. |

### `orgpolicy.organizations.customConstraints.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the custom or managed constraint. See the custom constraint entry for naming requirements. Format for this method (from its `flatPath`): `organizations/{organizationsId}/customConstraints/{customConstraintsId}`. |

### `orgpolicy.organizations.customConstraints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The target Google Cloud resource that parents the set of custom constraints that will be returned from this call. Must be in one of the following forms: \* `organizations/{organization_id}` |
| `pageSize` | query | integer (int32) | no | Size of the pages to be returned. This is not used, but the server may at any point start using this field to limit page size. |
| `pageToken` | query | string | no | Page token used to retrieve the next page. This is not used, but the server may at any point start using this field. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOrgpolicyV2ListCustomConstraintsResponse`); pass its value as `pageToken`. |

### `orgpolicy.organizations.customConstraints.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Name of the constraint. This is unique within the organization. The name must be of the form: \* `organizations/{organization_id}/customConstraints/{custom_constraint_id}` Example: `organizations/123/customConstraints/custom.createOnlyE2TypeVms` The max length is 71 characters and the minimum length is 1. Note that the prefix `organizations/{organization_id}/customConstraints/custom.` is not counted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/customConstraints/{customConstraintsId}`. |

### `orgpolicy.organizations.policies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Google Cloud resource that will parent the new policy. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `projects/{project_number}` (route of `orgpolicy.projects.policies.create`), `projects/{project_id}` (route of `orgpolicy.projects.policies.create`), `folders/{folder_number}` (route of `orgpolicy.folders.policies.create`) name other routes, not this method (see Notes). |

### `orgpolicy.organizations.policies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the policy to delete. See the policy entry for naming rules. Format for this method (from its `flatPath`): `organizations/{organizationsId}/policies/{policiesId}`. |
| `etag` | query | string | no | Optional. The current entity tag (ETag) of the organization policy. If an ETag is provided and doesn't match the current ETag of the policy, deletion of the policy will be blocked and an `ABORTED` error will be returned. |

### `orgpolicy.organizations.policies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the policy. See Policy for naming requirements. Format for this method (from its `flatPath`): `organizations/{organizationsId}/policies/{policiesId}`. |

### `orgpolicy.organizations.policies.getEffectivePolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The effective policy to compute. See Policy for naming requirements. Format for this method (from its `flatPath`): `organizations/{organizationsId}/policies/{policiesId}`. |

### `orgpolicy.organizations.policies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The target Google Cloud resource that parents the set of constraints and policies that will be returned from this call. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `projects/{project_number}` (route of `orgpolicy.projects.policies.list`), `projects/{project_id}` (route of `orgpolicy.projects.policies.list`), `folders/{folder_number}` (route of `orgpolicy.folders.policies.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Size of the pages to be returned. This is not used, but the server may at any point start using this field to limit page size. |
| `pageToken` | query | string | no | Page token used to retrieve the next page. This is not used, but the server may at any point start using this field. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOrgpolicyV2ListPoliciesResponse`); pass its value as `pageToken`. |

### `orgpolicy.organizations.policies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the policy. Must be one of the following forms, where `constraint_name` is the name of the constraint that this policy configures: \* `projects/{project_number}/policies/{constraint_name}` \* `folders/{folder_number}/policies/{constraint_name}` \* `organizations/{organization_number}/policies/{constraint_name}` For example, `projects/123/policies/compute.disableSerialPortAccess`. Note: `projects/{project_id}/policies/{constraint_name}` is also an acceptable name for API requests, but responses will return the name using the equivalent project number. Format for this method (from its `flatPath`): `organizations/{organizationsId}/policies/{policiesId}`. In the text, `projects/{project_number}/policies/{constraint_name}` (route of `orgpolicy.projects.policies.patch`), `folders/{folder_number}/policies/{constraint_name}` (route of `orgpolicy.folders.policies.patch`), `projects/123/policies/compute.disableSerialPortAccess` (route of `orgpolicy.projects.policies.patch`), `projects/{project_id}/policies/{constraint_name}` (route of `orgpolicy.projects.policies.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask used to specify the fields to be overwritten in the policy. The fields specified in the update_mask are relative to the policy, not the full request. |

### `orgpolicy.projects.constraints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Google Cloud resource that parents the constraint. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `folders/{folder_number}` (route of `orgpolicy.folders.constraints.list`), `organizations/{organization_number}` (route of `orgpolicy.organizations.constraints.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Size of the pages to be returned. This is not used, but the server may at any point start using this field to limit page size. |
| `pageToken` | query | string | no | Page token used to retrieve the next page. This is not used, but the server may at any point start using this field. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOrgpolicyV2ListConstraintsResponse`); pass its value as `pageToken`. |

### `orgpolicy.projects.policies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Google Cloud resource that will parent the new policy. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `folders/{folder_number}` (route of `orgpolicy.folders.policies.create`), `organizations/{organization_number}` (route of `orgpolicy.organizations.policies.create`) name other routes, not this method (see Notes). |

### `orgpolicy.projects.policies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the policy to delete. See the policy entry for naming rules. Format for this method (from its `flatPath`): `projects/{projectsId}/policies/{policiesId}`. |
| `etag` | query | string | no | Optional. The current entity tag (ETag) of the organization policy. If an ETag is provided and doesn't match the current ETag of the policy, deletion of the policy will be blocked and an `ABORTED` error will be returned. |

### `orgpolicy.projects.policies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the policy. See Policy for naming requirements. Format for this method (from its `flatPath`): `projects/{projectsId}/policies/{policiesId}`. |

### `orgpolicy.projects.policies.getEffectivePolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The effective policy to compute. See Policy for naming requirements. Format for this method (from its `flatPath`): `projects/{projectsId}/policies/{policiesId}`. |

### `orgpolicy.projects.policies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The target Google Cloud resource that parents the set of constraints and policies that will be returned from this call. Must be in one of the following forms: \* `projects/{project_number}` \* `projects/{project_id}` \* `folders/{folder_number}` \* `organizations/{organization_number}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `folders/{folder_number}` (route of `orgpolicy.folders.policies.list`), `organizations/{organization_number}` (route of `orgpolicy.organizations.policies.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Size of the pages to be returned. This is not used, but the server may at any point start using this field to limit page size. |
| `pageToken` | query | string | no | Page token used to retrieve the next page. This is not used, but the server may at any point start using this field. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOrgpolicyV2ListPoliciesResponse`); pass its value as `pageToken`. |

### `orgpolicy.projects.policies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the policy. Must be one of the following forms, where `constraint_name` is the name of the constraint that this policy configures: \* `projects/{project_number}/policies/{constraint_name}` \* `folders/{folder_number}/policies/{constraint_name}` \* `organizations/{organization_number}/policies/{constraint_name}` For example, `projects/123/policies/compute.disableSerialPortAccess`. Note: `projects/{project_id}/policies/{constraint_name}` is also an acceptable name for API requests, but responses will return the name using the equivalent project number. Format for this method (from its `flatPath`): `projects/{projectsId}/policies/{policiesId}`. In the text, `folders/{folder_number}/policies/{constraint_name}` (route of `orgpolicy.folders.policies.patch`), `organizations/{organization_number}/policies/{constraint_name}` (route of `orgpolicy.organizations.policies.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask used to specify the fields to be overwritten in the policy. The fields specified in the update_mask are relative to the policy, not the full request. |

## Notes

- Generated from the Discovery document(s) v2 of `orgpolicy` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/orgpolicy.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20260723) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/orgpolicy.v2.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/orgpolicy/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of 7 methods (`orgpolicy.folders.constraints.list` … `orgpolicy.projects.policies.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://orgpolicy.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
