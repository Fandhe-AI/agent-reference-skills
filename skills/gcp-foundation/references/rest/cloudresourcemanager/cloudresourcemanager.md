---
source:
  - https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v3
  - https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v2
  - https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v1
  - https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v2beta1
  - https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Resource Manager API REST API (cloudresourcemanager)

## Signature / Usage

Base URL: `https://cloudresourcemanager.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudresourcemanager.effectiveTags.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/effectiveTags`
- Return a list of effective tags for the given Google Cloud resource, as specified in `parent`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListEffectiveTagsResponse`

### `cloudresourcemanager.folders.boundaries.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+parent}/boundaries`
- Creates a Boundary under a parent Folder or Organization. Creating a Boundary triggers the creation of a Management Project if one is not supplied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Boundary`; Response: `Operation`

### `cloudresourcemanager.folders.boundaries.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes the Boundary identified by the specified `name` (for example, `folders/123456789/boundaries/my-boundary`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.folders.boundaries.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the Boundary identified by the specified `name` (for example, `folders/123456789/boundaries/my-boundary`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Boundary`

### `cloudresourcemanager.folders.boundaries.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+parent}/boundaries`
- Lists Boundaries that are direct children of the specified organization or folder resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListBoundariesResponse`

### `cloudresourcemanager.folders.boundaries.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the `display_name` and `resource_filter.tag_filter.tag_value` of the Boundary identified by the specified `name` (for example, `folders/123456789/boundaries/my-boundary`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Boundary`; Response: `Operation`

### `cloudresourcemanager.folders.capabilities.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the Capability identified by the supplied resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Capability`

### `cloudresourcemanager.folders.capabilities.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the Capability.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Capability`; Response: `Operation`

### `cloudresourcemanager.folders.capabilityConfigs.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+parent}/capabilityConfigs`
- Creates a CapabilityConfig under a parent Organization, Folder or Project. Creating a CapabilityConfig triggers the creation of a Management Project if one is not supplied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CapabilityConfig`; Response: `Operation`

### `cloudresourcemanager.folders.capabilityConfigs.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.folders.capabilityConfigs.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `CapabilityConfig`

### `cloudresourcemanager.folders.capabilityConfigs.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+parent}/capabilityConfigs`
- Lists CapabilityConfigs that are direct children of the specified organization, folder or project resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListCapabilityConfigsResponse`

### `cloudresourcemanager.folders.capabilityConfigs.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the `display_name`, `types` and `boundaries` of the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CapabilityConfig`; Response: `Operation`

### `cloudresourcemanager.folders.clearOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:clearOrgPolicy`
- Clears a `Policy` from a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ClearOrgPolicyRequest`; Response: `Empty`

### `cloudresourcemanager.folders.create`

- Versions: v3, v2, v2beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/folders`
- Creates a folder in the resource hierarchy. Returns an `Operation` which can be used to track the progress of the folder creation workflow. Upon success, the `Operation.response` field will be populated with the created Folder. In order to succeed, the addition of this new folder must not violate the folder naming, height, or fanout constraints. + The folder's `display_name` must be distinct from all other folders that share its parent. + The addition of the folder must not cause the active folder hierarchy to exceed a height of 10. Note, the full active + deleted folder hierarchy is allowed to reach a height of 20; this provides additional headroom when moving folders that contain deleted folders. + The addition of the folder must not cause the total number of folders under its parent to exceed 300. If the operation fails due to a folder constraint violation, some errors may be returned by the `CreateFolder` request, with status code `FAILED_PRECONDITION` and an error description. Other folder constraint violations will be communicated in the `Operation`, with the specific `PreconditionFailure` returned in the details list in the `Operation.error` field. The caller must have `resourcemanager.folders.create` permission on the identified parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Folder` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder), [`Folder` (v2, v2beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder-v2); Response: `Operation`
- Output-only response fields that not every version has (Discovery documents): `deleteTime`, `etag`, `state`, `updateTime` (v3 only; defined as `Output only` in the v3 schema, so do not send them in a request body); `lifecycleState` (v2, v2beta1 only; defined as `Output only` in the v2, v2beta1 schema, so do not send it in a request body).

### `cloudresourcemanager.folders.delete`

- Versions: v3, v2, v2beta1
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Requests deletion of a folder. The folder is moved into the DELETE_REQUESTED state immediately, and is deleted approximately 30 days later. This method may only be called on an empty folder, where a folder is empty if it doesn't contain any folders or projects in the ACTIVE state. If called on a folder in DELETE_REQUESTED state the operation will result in a no-op success. The caller must have `resourcemanager.folders.delete` permission on the identified folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Operation` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#operation), [`Folder` (v2, v2beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder-v2)

### `cloudresourcemanager.folders.get`

- Versions: v3, v2, v2beta1
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves a folder identified by the supplied resource name. Valid folder resource names have the format `folders/{folder_id}` (for example, `folders/1234`). The caller must have `resourcemanager.folders.get` permission on the identified folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`Folder` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder), [`Folder` (v2, v2beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder-v2)

### `cloudresourcemanager.folders.getBoundaryConfig`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the BoundaryConfig identified by the specified `name` (for example, `folders/123456789/boundaryConfig`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `BoundaryConfig`

### `cloudresourcemanager.folders.getEffectiveOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:getEffectiveOrgPolicy`
- Gets the effective `Policy` on a resource. This is the result of merging `Policies` in the resource hierarchy. The returned `Policy` will not have an `etag`set because it is a computed `Policy` across multiple resources. Subtrees of Resource Manager resource hierarchy with 'under:' prefix will not be expanded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetEffectiveOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.folders.getIamPolicy`

- Versions: v3, v2, v2beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:getIamPolicy`
- Gets the access control policy for a folder. The returned policy may be empty if no such policy or resource exists. The `resource` field should be the folder's resource name, for example: "folders/1234". The caller must have `resourcemanager.folders.getIamPolicy` permission on the identified folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.folders.getOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:getOrgPolicy`
- Gets a `Policy` on a resource. If no `Policy` is set on the resource, a `Policy` is returned with default values including `POLICY_TYPE_NOT_SET` for the `policy_type oneof`. The `etag` value can be used with `SetOrgPolicy()` to create or update a `Policy` during read-modify-write.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.folders.list`

- Versions: v3, v2, v2beta1
- `GET https://cloudresourcemanager.googleapis.com/v3/folders`
- Lists the folders that are direct descendants of supplied parent resource. `list()` provides a strongly consistent view of the folders underneath the specified parent resource. `list()` returns folders sorted based upon the (ascending) lexical ordering of their display_name. The caller must have `resourcemanager.folders.list` permission on the identified parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`ListFoldersResponse`](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#listfoldersresponse) (same fields in v3, v2, v2beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudresourcemanager.folders.listAvailableOrgPolicyConstraints`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:listAvailableOrgPolicyConstraints`
- Lists `Constraints` that could be applied on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `ListAvailableOrgPolicyConstraintsRequest`; Response: `ListAvailableOrgPolicyConstraintsResponse`

### `cloudresourcemanager.folders.listOrgPolicies`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:listOrgPolicies`
- Lists all the `Policies` set for a particular resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `ListOrgPoliciesRequest`; Response: `ListOrgPoliciesResponse`

### `cloudresourcemanager.folders.move`

- Versions: v3, v2, v2beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+name}:move`
- Moves a folder under a new resource parent. Returns an `Operation` which can be used to track the progress of the folder move workflow. Upon success, the `Operation.response` field will be populated with the moved folder. Upon failure, a `FolderOperationError` categorizing the failure cause will be returned - if the failure occurs synchronously then the `FolderOperationError` will be returned in the `Status.details` field. If it occurs asynchronously, then the FolderOperation will be returned in the `Operation.error` field. In addition, the `Operation.metadata` field will be populated with a `FolderOperation` message as an aid to stateless clients. Folder moves will be rejected if they violate either the naming, height, or fanout constraints described in the CreateFolder documentation. The caller must have `resourcemanager.folders.move` permission on the folder's current and proposed new parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MoveFolderRequest`; Response: `Operation`

### `cloudresourcemanager.folders.patch`

- Versions: v3, v2, v2beta1
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates a folder, changing its `display_name`. Changes to the folder `display_name` will be rejected if they violate either the `display_name` formatting rules or the naming constraints described in the CreateFolder documentation. The folder's `display_name` must start and end with a letter or digit, may contain letters, digits, spaces, hyphens and underscores and can be between 3 and 30 characters. This is captured by the regular expression: `\p{L}\p{N}{1,28}[\p{L}\p{N}]`. The caller must have `resourcemanager.folders.update` permission on the identified folder. If the update fails due to the unique name constraint then a `PreconditionFailure` explaining this violation will be returned in the Status.details field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Folder` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder), [`Folder` (v2, v2beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder-v2); Response: [`Operation` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#operation), [`Folder` (v2, v2beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder-v2)
- Output-only response fields that not every version has (Discovery documents): `deleteTime`, `state`, `updateTime` (v3 only; defined as `Output only` in the v3 schema, so do not send them in a request body); `lifecycleState` (v2, v2beta1 only; defined as `Output only` in the v2, v2beta1 schema, so do not send it in a request body). `etag` (v3 only) is also defined as `Output only`, but its description says "This may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding", so you can send it with this method.

### `cloudresourcemanager.folders.search`

- Versions: v3, v2, v2beta1
- `GET https://cloudresourcemanager.googleapis.com/v3/folders:search`
- Searches for folders that match specific filter criteria. `search()` provides an eventually consistent view of the folders a user has access to which meet the specified filter criteria. This will only return folders on which the caller has the permission `resourcemanager.folders.get`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: — (v3), [`SearchFoldersRequest` (v2, v2beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#searchfoldersrequest); Response: [`SearchFoldersResponse`](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#searchfoldersresponse) (same fields in v3, v2, v2beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudresourcemanager.folders.setIamPolicy`

- Versions: v3, v2, v2beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:setIamPolicy`
- Sets the access control policy on a folder, replacing any existing policy. The `resource` field should be the folder's resource name, for example: "folders/1234". The caller must have `resourcemanager.folders.setIamPolicy` permission on the identified folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.folders.setOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:setOrgPolicy`
- Updates the specified `Policy` on the resource. Creates a new `Policy` for that `Constraint` on the resource if one does not exist. Not supplying an `etag` on the request `Policy` results in an unconditional write of the `Policy`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.folders.testIamPermissions`

- Versions: v3, v2, v2beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified folder. The `resource` field should be the folder's resource name, for example: "folders/1234". There are no permissions required for making this API call.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudresourcemanager.folders.undelete`

- Versions: v3, v2, v2beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+name}:undelete`
- Cancels the deletion request for a folder. This method may be called on a folder in any state. If the folder is in the ACTIVE state the result will be a no-op success. In order to succeed, the folder's parent must be in the ACTIVE state. In addition, reintroducing the folder into the tree must not violate folder naming, height, and fanout constraints described in the CreateFolder documentation. The caller must have `resourcemanager.folders.undelete` permission on the identified folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UndeleteFolderRequest`; Response: [`Operation` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#operation), [`Folder` (v2, v2beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#folder-v2)

### `cloudresourcemanager.folders.updateBoundaryConfig`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the BoundaryConfig identified by the specified `name` (for example, `folders/123456789/boundaryConfig`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BoundaryConfig`; Response: `Operation`

### `cloudresourcemanager.liens.create`

- Versions: v3, v1
- `POST https://cloudresourcemanager.googleapis.com/v3/liens`
- Creates a Lien which applies to the resource denoted by the `parent` field. Callers of this method will require permission on the `parent` resource. For example, applying to `projects/1234` requires permission `resourcemanager.projects.updateLiens`. NOTE: Some resources may limit the number of Liens which may be applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `Lien`; Response: `Lien`

### `cloudresourcemanager.liens.delete`

- Versions: v3, v1
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes a Lien by `name`. Callers of this method will require permission on the `parent` resource. For example, a Lien with a `parent` of `projects/1234` requires permission `resourcemanager.projects.updateLiens`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Empty`

### `cloudresourcemanager.liens.get`

- Versions: v3, v1
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves a Lien by `name`. Callers of this method will require permission on the `parent` resource. For example, a Lien with a `parent` of `projects/1234` requires permission `resourcemanager.projects.get`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Lien`

### `cloudresourcemanager.liens.list`

- Versions: v3, v1
- `GET https://cloudresourcemanager.googleapis.com/v3/liens`
- Lists all Liens applied to the `parent` resource. Callers of this method will require permission on the `parent` resource. For example, a Lien with a `parent` of `projects/1234` requires permission `resourcemanager.projects.get`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListLiensResponse`

### `cloudresourcemanager.locations.effectiveTagBindingCollections.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Returns effective tag bindings on a GCP resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `EffectiveTagBindingCollection`

### `cloudresourcemanager.locations.tagBindingCollections.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Returns tag bindings directly attached to a GCP resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `TagBindingCollection`

### `cloudresourcemanager.locations.tagBindingCollections.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates tag bindings directly attached to a GCP resource. Update_mask can be kept empty or "\*".
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TagBindingCollection`; Response: `Operation`

### `cloudresourcemanager.operations.get`

- Versions: v3, v2, v1, v2beta1
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Operation`

### `cloudresourcemanager.organizations.boundaries.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+parent}/boundaries`
- Creates a Boundary under a parent Folder or Organization. Creating a Boundary triggers the creation of a Management Project if one is not supplied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Boundary`; Response: `Operation`

### `cloudresourcemanager.organizations.boundaries.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes the Boundary identified by the specified `name` (for example, `folders/123456789/boundaries/my-boundary`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.organizations.boundaries.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the Boundary identified by the specified `name` (for example, `folders/123456789/boundaries/my-boundary`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Boundary`

### `cloudresourcemanager.organizations.boundaries.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+parent}/boundaries`
- Lists Boundaries that are direct children of the specified organization or folder resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListBoundariesResponse`

### `cloudresourcemanager.organizations.boundaries.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the `display_name` and `resource_filter.tag_filter.tag_value` of the Boundary identified by the specified `name` (for example, `folders/123456789/boundaries/my-boundary`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Boundary`; Response: `Operation`

### `cloudresourcemanager.organizations.capabilityConfigs.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+parent}/capabilityConfigs`
- Creates a CapabilityConfig under a parent Organization, Folder or Project. Creating a CapabilityConfig triggers the creation of a Management Project if one is not supplied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CapabilityConfig`; Response: `Operation`

### `cloudresourcemanager.organizations.capabilityConfigs.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.organizations.capabilityConfigs.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `CapabilityConfig`

### `cloudresourcemanager.organizations.capabilityConfigs.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+parent}/capabilityConfigs`
- Lists CapabilityConfigs that are direct children of the specified organization, folder or project resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListCapabilityConfigsResponse`

### `cloudresourcemanager.organizations.capabilityConfigs.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the `display_name`, `types` and `boundaries` of the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CapabilityConfig`; Response: `Operation`

### `cloudresourcemanager.organizations.clearOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:clearOrgPolicy`
- Clears a `Policy` from a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ClearOrgPolicyRequest`; Response: `Empty`

### `cloudresourcemanager.organizations.get`

- Versions: v3, v1, v1beta1
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Fetches an organization resource identified by the specified resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`Organization` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#organization), [`Organization` (v1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#organization-v1), [`Organization` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#organization-v1beta1)

### `cloudresourcemanager.organizations.getBoundaryConfig`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the BoundaryConfig identified by the specified `name` (for example, `folders/123456789/boundaryConfig`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `BoundaryConfig`

### `cloudresourcemanager.organizations.getEffectiveOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:getEffectiveOrgPolicy`
- Gets the effective `Policy` on a resource. This is the result of merging `Policies` in the resource hierarchy. The returned `Policy` will not have an `etag`set because it is a computed `Policy` across multiple resources. Subtrees of Resource Manager resource hierarchy with 'under:' prefix will not be expanded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetEffectiveOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.organizations.getIamPolicy`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:getIamPolicy`
- Gets the access control policy for an organization resource. The policy may be empty if no such policy or resource exists. The `resource` field should be the organization's resource name, for example: "organizations/123". Authorization requires the IAM permission `resourcemanager.organizations.getIamPolicy` on the specified organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.organizations.getOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:getOrgPolicy`
- Gets a `Policy` on a resource. If no `Policy` is set on the resource, a `Policy` is returned with default values including `POLICY_TYPE_NOT_SET` for the `policy_type oneof`. The `etag` value can be used with `SetOrgPolicy()` to create or update a `Policy` during read-modify-write.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.organizations.list`

- Versions: v1beta1
- `GET https://cloudresourcemanager.googleapis.com/v1beta1/organizations`
- Lists Organization resources that are visible to the user and satisfy the specified filter. This method returns Organizations in an unspecified order. New Organizations do not necessarily appear at the end of the list.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListOrganizationsResponse`

### `cloudresourcemanager.organizations.listAvailableOrgPolicyConstraints`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:listAvailableOrgPolicyConstraints`
- Lists `Constraints` that could be applied on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `ListAvailableOrgPolicyConstraintsRequest`; Response: `ListAvailableOrgPolicyConstraintsResponse`

### `cloudresourcemanager.organizations.listOrgPolicies`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:listOrgPolicies`
- Lists all the `Policies` set for a particular resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `ListOrgPoliciesRequest`; Response: `ListOrgPoliciesResponse`

### `cloudresourcemanager.organizations.search`

- Versions: v3, v1
- `GET https://cloudresourcemanager.googleapis.com/v3/organizations:search`
- Searches organization resources that are visible to the user and satisfy the specified filter. This method returns organizations in an unspecified order. New organizations do not necessarily appear at the end of the results, and may take a small amount of time to appear. Search will only return organizations on which the user has the permission `resourcemanager.organizations.get` or has super admin privileges.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: — (v3), [`SearchOrganizationsRequest` (v1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#searchorganizationsrequest); Response: [`SearchOrganizationsResponse`](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#searchorganizationsresponse) (same fields in v3, v1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudresourcemanager.organizations.setIamPolicy`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:setIamPolicy`
- Sets the access control policy on an organization resource. Replaces any existing policy. The `resource` field should be the organization's resource name, for example: "organizations/123". Authorization requires the IAM permission `resourcemanager.organizations.setIamPolicy` on the specified organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.organizations.setOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:setOrgPolicy`
- Updates the specified `Policy` on the resource. Creates a new `Policy` for that `Constraint` on the resource if one does not exist. Not supplying an `etag` on the request `Policy` results in an unconditional write of the `Policy`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.organizations.testIamPermissions`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:testIamPermissions`
- Returns the permissions that a caller has on the specified organization. The `resource` field should be the organization's resource name, for example: "organizations/123". There are no permissions required for making this API call.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudresourcemanager.organizations.update`

- Versions: v1beta1
- `PUT https://cloudresourcemanager.googleapis.com/v1beta1/{+name}`
- Updates an Organization resource identified by the specified resource name.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Organization` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#organization-v1beta1); Response: [`Organization` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#organization-v1beta1)

### `cloudresourcemanager.organizations.updateBoundaryConfig`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the BoundaryConfig identified by the specified `name` (for example, `folders/123456789/boundaryConfig`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BoundaryConfig`; Response: `Operation`

### `cloudresourcemanager.projects.capabilityConfigs.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+parent}/capabilityConfigs`
- Creates a CapabilityConfig under a parent Organization, Folder or Project. Creating a CapabilityConfig triggers the creation of a Management Project if one is not supplied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CapabilityConfig`; Response: `Operation`

### `cloudresourcemanager.projects.capabilityConfigs.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.projects.capabilityConfigs.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `CapabilityConfig`

### `cloudresourcemanager.projects.capabilityConfigs.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+parent}/capabilityConfigs`
- Lists CapabilityConfigs that are direct children of the specified organization, folder or project resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListCapabilityConfigsResponse`

### `cloudresourcemanager.projects.capabilityConfigs.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the `display_name`, `types` and `boundaries` of the CapabilityConfig identified by the specified `name` (for example, `folders/123456789/capabilityConfigs/my-capability-config`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CapabilityConfig`; Response: `Operation`

### `cloudresourcemanager.projects.clearOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:clearOrgPolicy`
- Clears a `Policy` from a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ClearOrgPolicyRequest`; Response: `Empty`

### `cloudresourcemanager.projects.create`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/projects`
- Requests that a new project be created. The result is an `Operation` which can be used to track the creation process. This process usually takes a few seconds, but can sometimes take much longer. The tracking `Operation` is automatically deleted after a few hours, so there is no need to call `DeleteOperation`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Project` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project), [`Project` (v1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1), [`Project` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1beta1); Response: [`Operation` (v3, v1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#operation), [`Project` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1beta1)
- Request body fields that not every version has (Discovery documents): `displayName` (v3 only); `tags` (v3, v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `deleteTime`, `etag`, `state`, `updateTime` (v3 only; defined as `Output only` in the v3 schema, so do not send them in a request body); `lifecycleState`, `projectNumber` (v1, v1beta1 only; described as `Read-only` in the v1, v1beta1 schema, so do not send them in a request body).

### `cloudresourcemanager.projects.delete`

- Versions: v3, v1, v1beta1
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Marks the project identified by the specified `name` (for example, `projects/415104041262`) for deletion. This method will only affect the project if it has a lifecycle state of ACTIVE. This method changes the Project's lifecycle state from ACTIVE to DELETE_REQUESTED. The deletion starts at an unspecified time, at which point the Project is no longer accessible. Until the deletion completes, you can check the lifecycle state checked by retrieving the project with GetProject, and the project remains visible to ListProjects. However, you cannot update the project. After the deletion completes, the project is not retrievable by the GetProject, ListProjects, and SearchProjects methods. The caller must have `resourcemanager.projects.delete` permissions for this project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Operation` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#operation), [`Empty` (v1, v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#empty)

### `cloudresourcemanager.projects.get`

- Versions: v3, v1, v1beta1
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves the project identified by the specified `name` (for example, `projects/415104041262`). The caller must have `resourcemanager.projects.get` permission for this project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`Project` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project), [`Project` (v1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1), [`Project` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1beta1)

### `cloudresourcemanager.projects.getAncestry`

- Versions: v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v1/projects/{projectId}:getAncestry`
- Gets a list of ancestors in the resource hierarchy for the Project identified by the specified `project_id` (for example, `my-project-123`). The caller must have read permissions for this Project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetAncestryRequest`; Response: `GetAncestryResponse`

### `cloudresourcemanager.projects.getEffectiveOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:getEffectiveOrgPolicy`
- Gets the effective `Policy` on a resource. This is the result of merging `Policies` in the resource hierarchy. The returned `Policy` will not have an `etag`set because it is a computed `Policy` across multiple resources. Subtrees of Resource Manager resource hierarchy with 'under:' prefix will not be expanded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetEffectiveOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.projects.getIamPolicy`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:getIamPolicy`
- Returns the IAM access control policy for the specified project, in the format `projects/{ProjectIdOrNumber}`, for example, `projects/123`. Permission is denied if the policy or the resource do not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.projects.getOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:getOrgPolicy`
- Gets a `Policy` on a resource. If no `Policy` is set on the resource, a `Policy` is returned with default values including `POLICY_TYPE_NOT_SET` for the `policy_type oneof`. The `etag` value can be used with `SetOrgPolicy()` to create or update a `Policy` during read-modify-write.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.projects.list`

- Versions: v3, v1, v1beta1
- `GET https://cloudresourcemanager.googleapis.com/v3/projects`
- Lists projects that are direct children of the specified folder or organization resource. `list()` provides a strongly consistent view of the projects underneath the specified parent resource. `list()` returns projects sorted based upon the (ascending) lexical ordering of their `display_name`. The caller must have `resourcemanager.projects.list` permission on the identified parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`ListProjectsResponse`](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#listprojectsresponse) (same fields in v3, v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudresourcemanager.projects.listAvailableOrgPolicyConstraints`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:listAvailableOrgPolicyConstraints`
- Lists `Constraints` that could be applied on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `ListAvailableOrgPolicyConstraintsRequest`; Response: `ListAvailableOrgPolicyConstraintsResponse`

### `cloudresourcemanager.projects.listOrgPolicies`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:listOrgPolicies`
- Lists all the `Policies` set for a particular resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `ListOrgPoliciesRequest`; Response: `ListOrgPoliciesResponse`

### `cloudresourcemanager.projects.move`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+name}:move`
- Moves a project to another place in your resource hierarchy, under a new resource parent. Returns an operation which can be used to track the process of the project move workflow. Upon success, the `Operation.response` field will be populated with the moved project. The caller must have `resourcemanager.projects.move` permission on the project, on the project's current and proposed new parent. If project has no current parent, or it currently does not have an associated organization resource, you will also need the `resourcemanager.projects.setIamPolicy` permission in the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MoveProjectRequest`; Response: `Operation`

### `cloudresourcemanager.projects.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the `display_name` and labels of the project identified by the specified `name` (for example, `projects/415104041262`). Deleting all labels requires an update mask for labels field. The caller must have `resourcemanager.projects.update` permission for this project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Project`; Response: `Operation`

### `cloudresourcemanager.projects.search`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/projects:search`
- Searches for projects on which the caller has the `resourcemanager.projects.get` permission and that match the specified query. This method returns projects in an unspecified order. This method is eventually consistent with project mutations; this means that a newly created project may not appear in the results or recent updates to an existing project may not be reflected in the results. To retrieve the latest state of a project, use the GetProject method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `SearchProjectsResponse`

### `cloudresourcemanager.projects.setIamPolicy`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:setIamPolicy`
- Sets the IAM access control policy for the specified project, in the format `projects/{ProjectIdOrNumber}`, for example, `projects/123`. CAUTION: This method will replace the existing policy, and cannot be used to append additional IAM settings. Note: Removing service accounts from policies or changing their roles can render services completely inoperable. It is important to understand how the service account is being used before removing or updating its roles. The following constraints apply when using `setIamPolicy()`: + Project does not support `allUsers` and `allAuthenticatedUsers` as `members` in a `Binding` of a `Policy`. + The owner role can be granted to a `user`, `serviceAccount`, or a group that is part of an organization. For example, group@myownpersonaldomain.com could be added as an owner to a project in the myownpersonaldomain.com organization, but not the examplepetstore.com organization. + Service accounts can be made owners of a project directly without any restrictions. However, to be added as an owner, a user must be invited using the Cloud Platform console and must accept the invitation. + A user cannot be granted the owner role using `setIamPolicy()`. The user must be granted the owner role using the Cloud Platform Console and must explicitly accept the invitation. + Invitations to grant the owner role cannot be sent using `setIamPolicy()`; they must be sent only using the Cloud Platform Console. + If the project is not part of an organization, there must be at least one owner who has accepted the Terms of Service (ToS) agreement in the policy. Calling `setIamPolicy()` to remove the last ToS-accepted owner from the policy will fail. This restriction also applies to legacy projects that no longer have owners who have accepted the ToS. Edits to IAM policies will be rejected until the lack of a ToS-accepting owner is rectified. If the project is part of an organization, you can remove all owners, potentially making the organization inaccessible.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.projects.setOrgPolicy`

- Versions: v1
- `POST https://cloudresourcemanager.googleapis.com/v1/{+resource}:setOrgPolicy`
- Updates the specified `Policy` on the resource. Creates a new `Policy` for that `Constraint` on the resource if one does not exist. Not supplying an `etag` on the request `Policy` results in an unconditional write of the `Policy`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetOrgPolicyRequest`; Response: `OrgPolicy`

### `cloudresourcemanager.projects.testIamPermissions`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified project, in the format `projects/{ProjectIdOrNumber}`, for example, `projects/123`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudresourcemanager.projects.undelete`

- Versions: v3, v1, v1beta1
- `POST https://cloudresourcemanager.googleapis.com/v3/{+name}:undelete`
- Restores the project identified by the specified `name` (for example, `projects/415104041262`). You can only use this method for a project that has a lifecycle state of DELETE_REQUESTED. After deletion starts, the project cannot be restored. The caller must have `resourcemanager.projects.undelete` permission for this project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UndeleteProjectRequest`; Response: [`Operation` (v3)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#operation), [`Empty` (v1, v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#empty)

### `cloudresourcemanager.projects.update`

- Versions: v1, v1beta1
- `PUT https://cloudresourcemanager.googleapis.com/v1/projects/{projectId}`
- Updates the attributes of the Project identified by the specified `project_id` (for example, `my-project-123`). The caller must have modify permissions for this Project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Project` (v1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1), [`Project` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1beta1); Response: [`Project` (v1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1), [`Project` (v1beta1)](../../rest-schemas/cloudresourcemanager/cloudresourcemanager.md#project-v1beta1)
- Request body fields that not every version has (Discovery documents): `tags` (v1 only). Send only the fields of the version you call.

### `cloudresourcemanager.tagBindings.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/tagBindings`
- Creates a TagBinding between a TagValue and a Google Cloud resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TagBinding`; Response: `Operation`

### `cloudresourcemanager.tagBindings.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes a TagBinding.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.tagBindings.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/tagBindings`
- Lists the TagBindings for the given Google Cloud resource, as specified with `parent`. NOTE: The `parent` field is expected to be a full resource name: https://cloud.google.com/apis/design/resource_names#full_resource_name
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListTagBindingsResponse`

### `cloudresourcemanager.tagKeys.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/tagKeys`
- Creates a new TagKey. If another request with the same parameters is sent while the original request is in process, the second request will receive an error. A maximum of 1000 TagKeys can exist under a parent at any given time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TagKey`; Response: `Operation`

### `cloudresourcemanager.tagKeys.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes a TagKey. The TagKey cannot be deleted if it has any child TagValues.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.tagKeys.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves a TagKey. This method will return `PERMISSION_DENIED` if the key does not exist or the user does not have permission to view it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `TagKey`

### `cloudresourcemanager.tagKeys.getIamPolicy`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:getIamPolicy`
- Gets the access control policy for a TagKey. The returned policy may be empty if no such policy or resource exists. The `resource` field should be the TagKey's resource name. For example, "tagKeys/1234". The caller must have `cloudresourcemanager.googleapis.com/tagKeys.getIamPolicy` permission on the specified TagKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.tagKeys.getNamespaced`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/tagKeys/namespaced`
- Retrieves a TagKey by its namespaced name. This method will return `PERMISSION_DENIED` if the key does not exist or the user does not have permission to view it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `TagKey`

### `cloudresourcemanager.tagKeys.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/tagKeys`
- Lists all TagKeys for a parent resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListTagKeysResponse`

### `cloudresourcemanager.tagKeys.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the attributes of the TagKey resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TagKey`; Response: `Operation`

### `cloudresourcemanager.tagKeys.setIamPolicy`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:setIamPolicy`
- Sets the access control policy on a TagKey, replacing any existing policy. The `resource` field should be the TagKey's resource name. For example, "tagKeys/1234". The caller must have `resourcemanager.tagKeys.setIamPolicy` permission on the identified tagValue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.tagKeys.testIamPermissions`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified TagKey. The `resource` field should be the TagKey's resource name. For example, "tagKeys/1234". There are no permissions required for making this API call.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudresourcemanager.tagValues.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/tagValues`
- Creates a TagValue as a child of the specified TagKey. If a another request with the same parameters is sent while the original request is in process the second request will receive an error. A maximum of 1000 TagValues can exist under a TagKey at any given time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TagValue`; Response: `Operation`

### `cloudresourcemanager.tagValues.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes a TagValue. The TagValue cannot have any bindings when it is deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.tagValues.get`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Retrieves a TagValue. This method will return `PERMISSION_DENIED` if the value does not exist or the user does not have permission to view it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `TagValue`

### `cloudresourcemanager.tagValues.getIamPolicy`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:getIamPolicy`
- Gets the access control policy for a TagValue. The returned policy may be empty if no such policy or resource exists. The `resource` field should be the TagValue's resource name. For example: `tagValues/1234`. The caller must have the `cloudresourcemanager.googleapis.com/tagValues.getIamPolicy` permission on the identified TagValue to get the access control policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.tagValues.getNamespaced`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/tagValues/namespaced`
- Retrieves a TagValue by its namespaced name. This method will return `PERMISSION_DENIED` if the value does not exist or the user does not have permission to view it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `TagValue`

### `cloudresourcemanager.tagValues.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/tagValues`
- Lists all TagValues for a specific TagKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListTagValuesResponse`

### `cloudresourcemanager.tagValues.patch`

- Versions: v3
- `PATCH https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Updates the attributes of the TagValue resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TagValue`; Response: `Operation`

### `cloudresourcemanager.tagValues.setIamPolicy`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:setIamPolicy`
- Sets the access control policy on a TagValue, replacing any existing policy. The `resource` field should be the TagValue's resource name. For example: `tagValues/1234`. The caller must have `resourcemanager.tagValues.setIamPolicy` permission on the identified tagValue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudresourcemanager.tagValues.tagHolds.create`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+parent}/tagHolds`
- Creates a TagHold. Returns ALREADY_EXISTS if a TagHold with the same resource and origin exists under the same TagValue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TagHold`; Response: `Operation`

### `cloudresourcemanager.tagValues.tagHolds.delete`

- Versions: v3
- `DELETE https://cloudresourcemanager.googleapis.com/v3/{+name}`
- Deletes a TagHold.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudresourcemanager.tagValues.tagHolds.list`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3/{+parent}/tagHolds`
- Lists TagHolds under a TagValue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListTagHoldsResponse`

### `cloudresourcemanager.tagValues.testIamPermissions`

- Versions: v3
- `POST https://cloudresourcemanager.googleapis.com/v3/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified TagValue. The `resource` field should be the TagValue's resource name. For example: `tagValues/1234`. There are no permissions required for making this API call.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudresourcemanager.fetchResourceSemantics`

- Versions: v3
- `GET https://cloudresourcemanager.googleapis.com/v3:fetchResourceSemantics`
- Returns the semantics associated with the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `FetchResourceSemanticsResponse`

### Example request

Generated from the Discovery entry of `cloudresourcemanager.effectiveTags.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`, and required query parameters; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v3/effectiveTags?parent=PARENT HTTP/1.1
Host: cloudresourcemanager.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudresourcemanager.effectiveTags.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of effective tags to return in the response. The server allows a maximum of 300 effective tags to return in a single page. If unspecified, the server will use 100 as the default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `ListEffectiveTags` that indicates from where this listing should continue. In the REST JSON response the field is `nextPageToken` (`ListEffectiveTagsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The full resource name of a resource for which you want to list the effective tags. E.g. "//cloudresourcemanager.googleapis.com/projects/123" |

### `cloudresourcemanager.folders.boundaries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource under which the Boundary will be created. Format: `organizations/{organization_id}` or `folders/{folder_id}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization_id}` (route of `cloudresourcemanager.organizations.boundaries.create`) names another route, not this method (see Notes). |
| `boundaryId` | query | string | yes | Required. The user-assigned ID for the Boundary, which will become the final component of the Boundary's resource name. Must be unique within the parent resource. It must be 6 to 30 lowercase ASCII letters, digits, or hyphens. It must start with a letter. Trailing hyphens are prohibited. Example: `my-boundary-123` |

### `cloudresourcemanager.folders.boundaries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Boundary to delete. Format: `organizations/{organization_id}/boundaries/{boundary_id}` or `folders/{folder_id}/boundaries/{boundary_id}`. Format for this method (from its `flatPath`): `folders/{foldersId}/boundaries/{boundariesId}`. In the text, `organizations/{organization_id}/boundaries/{boundary_id}` (route of `cloudresourcemanager.organizations.boundaries.delete`) names another route, not this method (see Notes). |

### `cloudresourcemanager.folders.boundaries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Boundary to retrieve. Format: `organizations/{organization_id}/boundaries/{boundary_id}` or `folders/{folder_id}/boundaries/{boundary_id}` Example: `folders/123456789/boundaries/my-boundary`. Format for this method (from its `flatPath`): `folders/{foldersId}/boundaries/{boundariesId}`. In the text, `organizations/{organization_id}/boundaries/{boundary_id}` (route of `cloudresourcemanager.organizations.boundaries.get`) names another route, not this method (see Notes). |

### `cloudresourcemanager.folders.boundaries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource whose Boundaries are being listed. Format: `organizations/{organization_id}` or `folders/{folder_id}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization_id}` (route of `cloudresourcemanager.organizations.boundaries.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of Boundaries to return in the response. The service may return fewer Boundaries than requested. If unspecified, at most 100 Boundaries will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A pagination token received from a previous call to `ListBoundaries` that indicates from where listing should continue. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListBoundariesResponse`); pass its value as `pageToken`. |

### `cloudresourcemanager.folders.boundaries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique resource name of the Boundary. Format: - `organizations/{organization_id}/boundaries/{boundary_id}` - `folders/{folder_id}/boundaries/{boundary_id}` Example: `folders/123456789/boundaries/my-boundary`. Format for this method (from its `flatPath`): `folders/{foldersId}/boundaries/{boundariesId}`. In the text, `organizations/{organization_id}/boundaries/{boundary_id}` (route of `cloudresourcemanager.organizations.boundaries.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `cloudresourcemanager.folders.capabilities.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the capability to get. For example, `folders/123/capabilities/app-management`. Format for this method (from its `flatPath`): `folders/{foldersId}/capabilities/{capabilitiesId}`. |

### `cloudresourcemanager.folders.capabilities.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The resource name of the capability. Must be in the following form: \* `folders/{folder_id}/capabilities/{capability_name}` For example, `folders/123/capabilities/app-management` Following are the allowed {capability_name} values: \* `app-management`. Format for this method (from its `flatPath`): `folders/{foldersId}/capabilities/{capabilitiesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Only \[Capability.value\] can be updated. |

### `cloudresourcemanager.folders.capabilityConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource under which the CapabilityConfig will be created. Format: `organizations/{organization_id}` or `folders/{folder_id}` or `projects/{project_number}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization_id}` (route of `cloudresourcemanager.organizations.capabilityConfigs.create`), `projects/{project_number}` (route of `cloudresourcemanager.projects.capabilityConfigs.create`) name other routes, not this method (see Notes). |
| `capabilityConfigId` | query | string | yes | Required. The user-assigned ID for the CapabilityConfig, which will become the final component of the CapabilityConfig's resource name. Must be unique within the parent resource. It must be 6 to 30 lowercase ASCII letters, digits, or hyphens. It must start with a letter. Trailing hyphens are prohibited. Example: `my-capability-config-123` |

### `cloudresourcemanager.folders.capabilityConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CapabilityConfig to delete. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}`. Format for this method (from its `flatPath`): `folders/{foldersId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `organizations/{organization}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.organizations.capabilityConfigs.delete`), `projects/{project}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.projects.capabilityConfigs.delete`) name other routes, not this method (see Notes). |

### `cloudresourcemanager.folders.capabilityConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CapabilityConfig to retrieve. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}` Example: `folders/123456789/capabilityConfigs/my-capability-config`. Format for this method (from its `flatPath`): `folders/{foldersId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `organizations/{organization}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.organizations.capabilityConfigs.get`), `projects/{project}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.projects.capabilityConfigs.get`) name other routes, not this method (see Notes). |

### `cloudresourcemanager.folders.capabilityConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource whose CapabilityConfigs are being listed. Format: `organizations/{organization_id}` or `folders/{folder_id}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `organizations/{organization_id}` (route of `cloudresourcemanager.organizations.capabilityConfigs.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of CapabilityConfigs to return in the response. The service may return fewer CapabilityConfigs than requested. If unspecified, at most 100 CapabilityConfigs will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A pagination token received from a previous call to `ListCapabilityConfigs` that indicates from where listing should continue. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListCapabilityConfigsResponse`); pass its value as `pageToken`. |

### `cloudresourcemanager.folders.capabilityConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique resource name of the CapabilityConfig. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}`. Format for this method (from its `flatPath`): `folders/{foldersId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `organizations/{organization}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.organizations.capabilityConfigs.patch`), `projects/{project}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.projects.capabilityConfigs.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `cloudresourcemanager.folders.clearOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource for the `Policy` to clear. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | query | string | yes | Required. The resource name of the new Folder's parent. Must be of the form `folders/{folder_id}` or `organizations/{org_id}`. Only in v2, v2beta1 (not in v3). |

### `cloudresourcemanager.folders.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the folder to be deleted. Must be of the form `folders/{folder_id}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the folder to retrieve. Must be of the form `folders/{folder_id}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.getBoundaryConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the BoundaryConfig to retrieve. Format: `organizations/{organization}/boundaryConfig` or `folders/{folder}/boundaryConfig` Example: `folders/123456789/boundaryConfig`. Format for this method (from its `flatPath`): `folders/{foldersId}/boundaryConfig`. |

### `cloudresourcemanager.folders.getEffectiveOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | The name of the resource to start computing the effective `Policy`. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.getOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource the `Policy` is set on. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of folders to return in the response. The server can return fewer folders than requested. If unspecified, server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `ListFolders` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListFoldersResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The name of the parent resource whose folders are being listed. Only children of this parent resource are listed; descendants are not listed. If the parent is a folder, use the value `folders/{folder_id}`. If the parent is an organization, use the value `organizations/{org_id}`. Access to this method is controlled by checking the `resourcemanager.folders.list` permission on the `parent`. |
| `showDeleted` | query | boolean | no | Optional. Controls whether folders in the DELETE_REQUESTED state should be returned. Defaults to false. |

### `cloudresourcemanager.folders.listAvailableOrgPolicyConstraints` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource to list `Constraints` for. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.listOrgPolicies` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource to list Policies for. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Folder to move. Must be of the form folders/{folder_id}. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the folder. Its format is `folders/{folder_id}`, for example: "folders/1234". Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Fields to be updated. Only the `display_name` can be updated. In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `cloudresourcemanager.folders.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of folders to return in the response. The server can return fewer folders than requested. If unspecified, server picks an appropriate default. Only in v3 (not in v2, v2beta1). |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `SearchFolders` that indicates from where search should continue. In the REST JSON response the field is `nextPageToken` (`SearchFoldersResponse`); pass its value as `pageToken`. Only in v3 (not in v2, v2beta1). |
| `query` | query | string | no | Optional. Search criteria used to select the folders to return. If no search criteria is specified then all accessible folders will be returned. Query expressions can be used to restrict results based upon displayName, state and parent, where the operators `=` (`:`) `NOT`, `AND` and `OR` can be used along with the suffix wildcard symbol `*`. The `displayName` field in a query expression should use escaped quotes for values that include whitespace to prevent unexpected behavior. \| Field \| Description \| \|-------------------------\|----------------------------------------\| \| displayName \| Filters by displayName. \| \| parent \| Filters by parent (for example: folders/123). \| \| state, lifecycleState \| Filters by state. \| Some example queries are: \* Query `displayName=Test*` returns Folder resources whose display name starts with "Test". \* Query `state=ACTIVE` returns Folder resources with `state` set to `ACTIVE`. \* Query `parent=folders/123` returns Folder resources that have `folders/123` as a parent resource. \* Query `parent=folders/123 AND state=ACTIVE` returns active Folder resources that have `folders/123` as a parent resource. \* Query `displayName=\\"Test String\\"` returns Folder resources with display names that include both "Test" and "String". Only in v3 (not in v2, v2beta1). |

### `cloudresourcemanager.folders.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.setOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Resource name of the resource to attach the `Policy`. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the folder to undelete. Must be of the form `folders/{folder_id}`. Format for this method (from its `flatPath`): `folders/{foldersId}`. |

### `cloudresourcemanager.folders.updateBoundaryConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique resource name of the BoundaryConfig. Format: - `organizations/{organization}/boundaryConfig` - `folders/{folder}/boundaryConfig` Example: `folders/123456789/boundaryConfig`. Format for this method (from its `flatPath`): `folders/{foldersId}/boundaryConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `cloudresourcemanager.liens.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name/identifier of the Lien to delete. Format for this method (from its `flatPath`): `liens/{liensId}`. |

### `cloudresourcemanager.liens.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name/identifier of the Lien. Format for this method (from its `flatPath`): `liens/{liensId}`. |

### `cloudresourcemanager.liens.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. This is a suggestion for the server. The server can return fewer liens than requested. If unspecified, server picks an appropriate default. |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListLiensResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The name of the resource to list all attached Liens. For example, `projects/1234`. (google.api.field_policy).resource_type annotation is not set since the parent depends on the meta api implementation. This field could be a project or other sub project resources. |

### `cloudresourcemanager.locations.effectiveTagBindingCollections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full name of the EffectiveTagBindingCollection in format: `locations/{location}/effectiveTagBindingCollections/{encoded-full-resource-name}` where the encoded-full-resource-name is the UTF-8 encoded name of the resource the TagBindings are bound to. E.g. "locations/global/effectiveTagBindingCollections/%2f%2fcloudresourcemanager.googleapis.com%2fprojects%2f123". Format for this method (from its `flatPath`): `locations/{locationsId}/effectiveTagBindingCollections/{effectiveTagBindingCollectionsId}`. |

### `cloudresourcemanager.locations.tagBindingCollections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full name of the TagBindingCollection in format: `locations/{location}/tagBindingCollections/{encoded-full-resource-name}` where the enoded-full-resource-name is the UTF-8 encoded name of the resource the TagBindings are bound to. E.g. "locations/global/tagBindingCollections/%2f%2fcloudresourcemanager.googleapis.com%2fprojects%2f123". Format for this method (from its `flatPath`): `locations/{locationsId}/tagBindingCollections/{tagBindingCollectionsId}`. |

### `cloudresourcemanager.locations.tagBindingCollections.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the TagBindingCollection, following the convention: `locations/{location}/tagBindingCollections/{encoded-full-resource-name}` where the encoded-full-resource-name is the UTF-8 encoded name of the GCP resource the TagBindings are bound to. "locations/global/tagBindingCollections/%2f%2fcloudresourcemanager.googleapis.com%2fprojects%2f123". Format for this method (from its `flatPath`): `locations/{locationsId}/tagBindingCollections/{tagBindingCollectionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. An update mask to selectively update fields. |

### `cloudresourcemanager.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `cloudresourcemanager.organizations.boundaries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource under which the Boundary will be created. Format: `organizations/{organization_id}` or `folders/{folder_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder_id}` (route of `cloudresourcemanager.folders.boundaries.create`) names another route, not this method (see Notes). |
| `boundaryId` | query | string | yes | Required. The user-assigned ID for the Boundary, which will become the final component of the Boundary's resource name. Must be unique within the parent resource. It must be 6 to 30 lowercase ASCII letters, digits, or hyphens. It must start with a letter. Trailing hyphens are prohibited. Example: `my-boundary-123` |

### `cloudresourcemanager.organizations.boundaries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Boundary to delete. Format: `organizations/{organization_id}/boundaries/{boundary_id}` or `folders/{folder_id}/boundaries/{boundary_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/boundaries/{boundariesId}`. In the text, `folders/{folder_id}/boundaries/{boundary_id}` (route of `cloudresourcemanager.folders.boundaries.delete`) names another route, not this method (see Notes). |

### `cloudresourcemanager.organizations.boundaries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Boundary to retrieve. Format: `organizations/{organization_id}/boundaries/{boundary_id}` or `folders/{folder_id}/boundaries/{boundary_id}` Example: `folders/123456789/boundaries/my-boundary`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/boundaries/{boundariesId}`. In the text, `folders/{folder_id}/boundaries/{boundary_id}` (route of `cloudresourcemanager.folders.boundaries.get`), `folders/123456789/boundaries/my-boundary` (route of `cloudresourcemanager.folders.boundaries.get`) name other routes, not this method (see Notes). |

### `cloudresourcemanager.organizations.boundaries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource whose Boundaries are being listed. Format: `organizations/{organization_id}` or `folders/{folder_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder_id}` (route of `cloudresourcemanager.folders.boundaries.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of Boundaries to return in the response. The service may return fewer Boundaries than requested. If unspecified, at most 100 Boundaries will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A pagination token received from a previous call to `ListBoundaries` that indicates from where listing should continue. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListBoundariesResponse`); pass its value as `pageToken`. |

### `cloudresourcemanager.organizations.boundaries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique resource name of the Boundary. Format: - `organizations/{organization_id}/boundaries/{boundary_id}` - `folders/{folder_id}/boundaries/{boundary_id}` Example: `folders/123456789/boundaries/my-boundary`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/boundaries/{boundariesId}`. In the text, `folders/{folder_id}/boundaries/{boundary_id}` (route of `cloudresourcemanager.folders.boundaries.patch`), `folders/123456789/boundaries/my-boundary` (route of `cloudresourcemanager.folders.boundaries.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `cloudresourcemanager.organizations.capabilityConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource under which the CapabilityConfig will be created. Format: `organizations/{organization_id}` or `folders/{folder_id}` or `projects/{project_number}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder_id}` (route of `cloudresourcemanager.folders.capabilityConfigs.create`), `projects/{project_number}` (route of `cloudresourcemanager.projects.capabilityConfigs.create`) name other routes, not this method (see Notes). |
| `capabilityConfigId` | query | string | yes | Required. The user-assigned ID for the CapabilityConfig, which will become the final component of the CapabilityConfig's resource name. Must be unique within the parent resource. It must be 6 to 30 lowercase ASCII letters, digits, or hyphens. It must start with a letter. Trailing hyphens are prohibited. Example: `my-capability-config-123` |

### `cloudresourcemanager.organizations.capabilityConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CapabilityConfig to delete. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `folders/{folder}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.folders.capabilityConfigs.delete`), `projects/{project}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.projects.capabilityConfigs.delete`) name other routes, not this method (see Notes). |

### `cloudresourcemanager.organizations.capabilityConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CapabilityConfig to retrieve. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}` Example: `folders/123456789/capabilityConfigs/my-capability-config`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `folders/{folder}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.folders.capabilityConfigs.get`), `projects/{project}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.projects.capabilityConfigs.get`), `folders/123456789/capabilityConfigs/my-capability-config` (route of `cloudresourcemanager.folders.capabilityConfigs.get`) name other routes, not this method (see Notes). |

### `cloudresourcemanager.organizations.capabilityConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource whose CapabilityConfigs are being listed. Format: `organizations/{organization_id}` or `folders/{folder_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. In the text, `folders/{folder_id}` (route of `cloudresourcemanager.folders.capabilityConfigs.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of CapabilityConfigs to return in the response. The service may return fewer CapabilityConfigs than requested. If unspecified, at most 100 CapabilityConfigs will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A pagination token received from a previous call to `ListCapabilityConfigs` that indicates from where listing should continue. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListCapabilityConfigsResponse`); pass its value as `pageToken`. |

### `cloudresourcemanager.organizations.capabilityConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique resource name of the CapabilityConfig. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `folders/{folder}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.folders.capabilityConfigs.patch`), `projects/{project}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.projects.capabilityConfigs.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `cloudresourcemanager.organizations.clearOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource for the `Policy` to clear. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Organization to fetch. This is the organization's relative path in the API, formatted as "organizations/\[organizationId\]". For example, "organizations/1234". Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `organizationId` | query | string | no | The id of the Organization resource to fetch. This field is deprecated and will be removed in v1. Use name instead. Only in v1beta1 (not in v3, v1). |

### `cloudresourcemanager.organizations.getBoundaryConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the BoundaryConfig to retrieve. Format: `organizations/{organization}/boundaryConfig` or `folders/{folder}/boundaryConfig` Example: `folders/123456789/boundaryConfig`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/boundaryConfig`. |

### `cloudresourcemanager.organizations.getEffectiveOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | The name of the resource to start computing the effective `Policy`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.getOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource the `Policy` is set on. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | An optional query string used to filter the Organizations to return in the response. Filter rules are case-insensitive. Organizations may be filtered by `owner.directoryCustomerId` or by `domain`, where the domain is a verified G Suite domain, for example: \* Filter `owner.directorycustomerid:123456789` returns Organization resources with `owner.directory_customer_id` equal to `123456789`. \* Filter `domain:google.com` returns Organization resources corresponding to the domain `google.com`. This field is optional. |
| `pageSize` | query | integer (int32) | no | The maximum number of Organizations to return in the response. This field is optional. |
| `pageToken` | query | string | no | A pagination token returned from a previous call to `ListOrganizations` that indicates from where listing should continue. This field is optional. In the REST JSON response the field is `nextPageToken` (`ListOrganizationsResponse`); pass its value as `pageToken`. |

### `cloudresourcemanager.organizations.listAvailableOrgPolicyConstraints` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource to list `Constraints` for. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.listOrgPolicies` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource to list Policies for. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of organizations to return in the response. The server can return fewer organizations than requested. If unspecified, server picks an appropriate default. Only in v3 (not in v1). |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `SearchOrganizations` that indicates from where listing should continue. In the REST JSON response the field is `nextPageToken` (`SearchOrganizationsResponse`); pass its value as `pageToken`. Only in v3 (not in v1). |
| `query` | query | string | no | Optional. An optional query string used to filter the Organizations to return in the response. Query rules are case-insensitive. \| Field \| Description \| \|------------------\|--------------------------------------------\| \| directoryCustomerId, owner.directoryCustomerId \| Filters by directory customer id. \| \| domain \| Filters by domain. \| Organizations may be queried by `directoryCustomerId` or by `domain`, where the domain is a G Suite domain, for example: \* Query `directorycustomerid:123456789` returns Organization resources with `owner.directory_customer_id` equal to `123456789`. \* Query `domain:google.com` returns Organization resources corresponding to the domain `google.com`. Only in v3 (not in v1). |

### `cloudresourcemanager.organizations.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.setOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Resource name of the resource to attach the `Policy`. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `cloudresourcemanager.organizations.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the organization. This is the organization's relative path in the API. Its format is "organizations/\[organization_id\]". For example, "organizations/1234". |

### `cloudresourcemanager.organizations.updateBoundaryConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique resource name of the BoundaryConfig. Format: - `organizations/{organization}/boundaryConfig` - `folders/{folder}/boundaryConfig` Example: `folders/123456789/boundaryConfig`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/boundaryConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `cloudresourcemanager.projects.capabilityConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource under which the CapabilityConfig will be created. Format: `organizations/{organization_id}` or `folders/{folder_id}` or `projects/{project_number}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `organizations/{organization_id}` (route of `cloudresourcemanager.organizations.capabilityConfigs.create`), `folders/{folder_id}` (route of `cloudresourcemanager.folders.capabilityConfigs.create`) name other routes, not this method (see Notes). |
| `capabilityConfigId` | query | string | yes | Required. The user-assigned ID for the CapabilityConfig, which will become the final component of the CapabilityConfig's resource name. Must be unique within the parent resource. It must be 6 to 30 lowercase ASCII letters, digits, or hyphens. It must start with a letter. Trailing hyphens are prohibited. Example: `my-capability-config-123` |

### `cloudresourcemanager.projects.capabilityConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CapabilityConfig to delete. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}`. Format for this method (from its `flatPath`): `projects/{projectsId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `organizations/{organization}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.organizations.capabilityConfigs.delete`), `folders/{folder}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.folders.capabilityConfigs.delete`) name other routes, not this method (see Notes). |

### `cloudresourcemanager.projects.capabilityConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CapabilityConfig to retrieve. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}` Example: `folders/123456789/capabilityConfigs/my-capability-config`. Format for this method (from its `flatPath`): `projects/{projectsId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `organizations/{organization}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.organizations.capabilityConfigs.get`), `folders/{folder}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.folders.capabilityConfigs.get`), `folders/123456789/capabilityConfigs/my-capability-config` (route of `cloudresourcemanager.folders.capabilityConfigs.get`) name other routes, not this method (see Notes). |

### `cloudresourcemanager.projects.capabilityConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}`. The Discovery description reads "The name of the parent resource whose CapabilityConfigs are being listed. Format: `organizations/{organization_id}` or `folders/{folder_id}`"; in it, `organizations/{organization_id}` (route of `cloudresourcemanager.organizations.capabilityConfigs.list`), `folders/{folder_id}` (route of `cloudresourcemanager.folders.capabilityConfigs.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of CapabilityConfigs to return in the response. The service may return fewer CapabilityConfigs than requested. If unspecified, at most 100 CapabilityConfigs will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A pagination token received from a previous call to `ListCapabilityConfigs` that indicates from where listing should continue. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListCapabilityConfigsResponse`); pass its value as `pageToken`. |

### `cloudresourcemanager.projects.capabilityConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique resource name of the CapabilityConfig. Format: `organizations/{organization}/capabilityConfigs/{capabilityConfig}` or, `folders/{folder}/capabilityConfigs/{capabilityConfig}` or, `projects/{project}/capabilityConfigs/{capabilityConfig}`. Format for this method (from its `flatPath`): `projects/{projectsId}/capabilityConfigs/{capabilityConfigsId}`. In the text, `organizations/{organization}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.organizations.capabilityConfigs.patch`), `folders/{folder}/capabilityConfigs/{capabilityConfig}` (route of `cloudresourcemanager.folders.capabilityConfigs.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `cloudresourcemanager.projects.clearOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource for the `Policy` to clear. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `useLegacyStack` | query | boolean | no | A now unused experiment opt-out option. Only in v1beta1 (not in v3, v1). |

### `cloudresourcemanager.projects.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Project (for example, `projects/415104041262`). Format for this method (from its `flatPath`): `projects/{projectsId}`. Only in v3 (not in v1, v1beta1). |
| `projectId` | path | string | yes | The Project ID (for example, `foo-bar-123`). Required. Only in v1, v1beta1 (not in v3). |

### `cloudresourcemanager.projects.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the project (for example, `projects/415104041262`). Format for this method (from its `flatPath`): `projects/{projectsId}`. Only in v3 (not in v1, v1beta1). |
| `projectId` | path | string | yes | Required. The Project ID (for example, `my-project-123`). Only in v1, v1beta1 (not in v3). |

### `cloudresourcemanager.projects.getAncestry` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The Project ID (for example, `my-project-123`). |

### `cloudresourcemanager.projects.getEffectiveOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | The name of the resource to start computing the effective `Policy`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.getOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource the `Policy` is set on. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of projects to return in the response. The server can return fewer projects than requested. If unspecified, server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to ListProjects that indicates from where listing should continue. In the REST JSON response the field is `nextPageToken` (`ListProjectsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The name of the parent resource whose projects are being listed. Only children of this parent resource are listed; descendants are not listed. If the parent is a folder, use the value `folders/{folder_id}`. If the parent is an organization, use the value `organizations/{org_id}`. Only in v3 (not in v1, v1beta1). |
| `showDeleted` | query | boolean | no | Optional. Indicate that projects in the `DELETE_REQUESTED` state should also be returned. Normally only `ACTIVE` projects are returned. Only in v3 (not in v1, v1beta1). |
| `filter` | query | string | no | Optional. An expression for filtering the results of the request. Filter rules are case insensitive. If multiple fields are included in a filter query, the query will return results that match any of the fields. Some eligible fields for filtering are: + `name` + `id` + `labels.` (where \*key\* is the name of a label) + `parent.type` + `parent.id` + `lifecycleState` Some examples of filter queries: \| Query \| Description \| \|------------------\|-----------------------------------------------------\| \| name:how\* \| The project's name starts with "how". \| \| name:Howl \| The project's name is `Howl` or `howl`. \| \| name:HOWL \| Equivalent to above. \| \| NAME:howl \| Equivalent to above. \| \| labels.color:\* \| The project has the label `color`. \| \| labels.color:red \| The project's label `color` has the value `red`. \| \| labels.color:red labels.size:big \| The project's label `color` has the value `red` or its label `size` has the value `big`. \| \| lifecycleState:DELETE_REQUESTED \| Only show projects that are pending deletion.\| If no filter is specified, the call will return projects for which the user has the `resourcemanager.projects.get` permission. NOTE: To perform a by-parent query (eg., what projects are directly in a Folder), the caller must have the `resourcemanager.projects.list` permission on the parent and the filter must contain both a `parent.type` and a `parent.id` restriction (example: "parent.type:folder parent.id:123"). In this case an alternate search index is used which provides more consistent results. Only in v1, v1beta1 (not in v3). |

### `cloudresourcemanager.projects.listAvailableOrgPolicyConstraints` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource to list `Constraints` for. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.listOrgPolicies` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Name of the resource to list Policies for. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the project to move. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The unique resource name of the project. It is an int64 generated number prefixed by "projects/". Example: `projects/415104041262`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. An update mask to selectively update fields. |

### `cloudresourcemanager.projects.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of projects to return in the response. The server can return fewer projects than requested. If unspecified, server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to ListProjects that indicates from where listing should continue. In the REST JSON response the field is `nextPageToken` (`SearchProjectsResponse`); pass its value as `pageToken`. |
| `query` | query | string | no | Optional. A query string for searching for projects that the caller has `resourcemanager.projects.get` permission to. If multiple fields are included in the query, then it will return results that match any of the fields. Some eligible fields are: \| Field \| Description \| \|-------------------------\|----------------------------------------------\| \| displayName, name \| Filters by displayName. \| \| parent \| Project's parent (for example: folders/123, organizations/\*). Prefer parent field over parent.type and parent.id.\| \| parent.type \| Parent's type: `folder` or `organization`. \| \| parent.id \| Parent's id number (for example: 123) \| \| id, projectId \| Filters by projectId. \| \| state, lifecycleState \| Filters by state. \| \| labels \| Filters by label name or value. \| \| labels.\ (where \*key\* is the name of a label) \| Filters by label name.\| Search expressions are case insensitive. Some examples queries: \| Query \| Description \| \|------------------\|-----------------------------------------------------\| \| name:how\* \| The project's name starts with "how". \| \| name:Howl \| The project's name is `Howl` or `howl`. \| \| name:HOWL \| Equivalent to above. \| \| NAME:howl \| Equivalent to above. \| \| labels.color:\* \| The project has the label `color`. \| \| labels.color:red \| The project's label `color` has the value `red`. \| \| labels.color:red labels.size:big \| The project's label `color` has the value `red` or its label `size` has the value `big`. \| If no query is specified, the call will return projects for which the user has the `resourcemanager.projects.get` permission. |

### `cloudresourcemanager.projects.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.setOrgPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Resource name of the resource to attach the `Policy`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudresourcemanager.projects.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the project (for example, `projects/415104041262`). Required. Format for this method (from its `flatPath`): `projects/{projectsId}`. Only in v3 (not in v1, v1beta1). |
| `projectId` | path | string | yes | Required. The project ID (for example, `foo-bar-123`). Only in v1, v1beta1 (not in v3). |

### `cloudresourcemanager.projects.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project ID (for example, `my-project-123`). Required. |

### `cloudresourcemanager.tagBindings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `validateOnly` | query | boolean | no | Optional. Set to true to perform the validations necessary for creating the resource, but not actually perform the action. |

### `cloudresourcemanager.tagBindings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TagBinding. This is a String of the form: `tagBindings/{id}` (e.g. `tagBindings/%2F%2Fcloudresourcemanager.googleapis.com%2Fprojects%2F123/tagValues/456`). Format for this method (from its `flatPath`): `tagBindings/{tagBindingsId}`. |

### `cloudresourcemanager.tagBindings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of TagBindings to return in the response. The server allows a maximum of 300 TagBindings to return. If unspecified, the server will use 100 as the default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `ListTagBindings` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListTagBindingsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The full resource name of a resource for which you want to list existing TagBindings. E.g. "//cloudresourcemanager.googleapis.com/projects/123" |

### `cloudresourcemanager.tagKeys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `validateOnly` | query | boolean | no | Optional. Set to true to perform validations necessary for creating the resource, but not actually perform the action. |

### `cloudresourcemanager.tagKeys.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of a TagKey to be deleted in the format `tagKeys/123`. The TagKey cannot be a parent of any existing TagValues or it will not be deleted successfully. Format for this method (from its `flatPath`): `tagKeys/{tagKeysId}`. |
| `etag` | query | string | no | Optional. The etag known to the client for the expected state of the TagKey. This is to be used for optimistic concurrency. |
| `validateOnly` | query | boolean | no | Optional. Set as true to perform validations necessary for deletion, but not actually perform the action. |

### `cloudresourcemanager.tagKeys.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A resource name in the format `tagKeys/{id}`, such as `tagKeys/123`. Format for this method (from its `flatPath`): `tagKeys/{tagKeysId}`. |

### `cloudresourcemanager.tagKeys.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `tagKeys/{tagKeysId}`. |

### `cloudresourcemanager.tagKeys.getNamespaced` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | query | string | yes | Required. A namespaced tag key name in the format `{parentId}/{tagKeyShort}`, such as `42/foo` for a key with short name "foo" under the organization with ID 42 or `r2-d2/bar` for a key with short name "bar" under the project `r2-d2`. |

### `cloudresourcemanager.tagKeys.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of TagKeys to return in the response. The server allows a maximum of 300 TagKeys to return. If unspecified, the server will use 100 as the default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `ListTagKey` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListTagKeysResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The resource name of the TagKey's parent. Must be of the form `organizations/{org_id}` or `projects/{project_id}` or `projects/{project_number}` |

### `cloudresourcemanager.tagKeys.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name for a TagKey. Must be in the format `tagKeys/{tag_key_id}`, where `tag_key_id` is the generated numeric id for the TagKey. Format for this method (from its `flatPath`): `tagKeys/{tagKeysId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Fields to be updated. The mask may only contain `description` or `etag`. If omitted entirely, both `description` and `etag` are assumed to be significant. |
| `validateOnly` | query | boolean | no | Set as true to perform validations necessary for updating the resource, but not actually perform the action. |

### `cloudresourcemanager.tagKeys.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `tagKeys/{tagKeysId}`. |

### `cloudresourcemanager.tagKeys.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `tagKeys/{tagKeysId}`. |

### `cloudresourcemanager.tagValues.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `validateOnly` | query | boolean | no | Optional. Set as true to perform the validations necessary for creating the resource, but not actually perform the action. |

### `cloudresourcemanager.tagValues.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for TagValue to be deleted in the format tagValues/456. Format for this method (from its `flatPath`): `tagValues/{tagValuesId}`. |
| `etag` | query | string | no | Optional. The etag known to the client for the expected state of the TagValue. This is to be used for optimistic concurrency. |
| `validateOnly` | query | boolean | no | Optional. Set as true to perform the validations necessary for deletion, but not actually perform the action. |

### `cloudresourcemanager.tagValues.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for TagValue to be fetched in the format `tagValues/456`. Format for this method (from its `flatPath`): `tagValues/{tagValuesId}`. |

### `cloudresourcemanager.tagValues.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `tagValues/{tagValuesId}`. |

### `cloudresourcemanager.tagValues.getNamespaced` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | query | string | yes | Required. A namespaced tag value name in the following format: `{parentId}/{tagKeyShort}/{tagValueShort}` Examples: - `42/foo/abc` for a value with short name "abc" under the key with short name "foo" under the organization with ID 42 - `r2-d2/bar/xyz` for a value with short name "xyz" under the key with short name "bar" under the project with ID "r2-d2" |

### `cloudresourcemanager.tagValues.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of TagValues to return in the response. The server allows a maximum of 300 TagValues to return. If unspecified, the server will use 100 as the default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `ListTagValues` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListTagValuesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. Resource name for the parent of the TagValues to be listed, in the format `tagKeys/123` or `tagValues/123`. |

### `cloudresourcemanager.tagValues.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Resource name for TagValue in the format `tagValues/456`. Format for this method (from its `flatPath`): `tagValues/{tagValuesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Fields to be updated. |
| `validateOnly` | query | boolean | no | Optional. True to perform validations necessary for updating the resource, but not actually perform the action. |

### `cloudresourcemanager.tagValues.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `tagValues/{tagValuesId}`. |

### `cloudresourcemanager.tagValues.tagHolds.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TagHold's parent TagValue. Must be of the form: `tagValues/{tag-value-id}`. |
| `validateOnly` | query | boolean | no | Optional. Set to true to perform the validations necessary for creating the resource, but not actually perform the action. |

### `cloudresourcemanager.tagValues.tagHolds.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the TagHold to delete. Must be of the form: `tagValues/{tag-value-id}/tagHolds/{tag-hold-id}`. Format for this method (from its `flatPath`): `tagValues/{tagValuesId}/tagHolds/{tagHoldsId}`. |
| `validateOnly` | query | boolean | no | Optional. Set to true to perform the validations necessary for deleting the resource, but not actually perform the action. |

### `cloudresourcemanager.tagValues.tagHolds.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the parent TagValue. Must be of the form: `tagValues/{tag-value-id}`. |
| `filter` | query | string | no | Optional. Criteria used to select a subset of TagHolds parented by the TagValue to return. This field follows the syntax defined by aip.dev/160; the `holder` and `origin` fields are supported for filtering. Currently only `AND` syntax is supported. Some example queries are: \* `holder = //compute.googleapis.com/compute/projects/myproject/regions/us-east-1/instanceGroupManagers/instance-group` \* `origin = 35678234` \* `holder = //compute.googleapis.com/compute/projects/myproject/regions/us-east-1/instanceGroupManagers/instance-group AND origin = 35678234` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of TagHolds to return in the response. The server allows a maximum of 300 TagHolds to return. If unspecified, the server will use 100 as the default. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `ListTagHolds` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListTagHoldsResponse`); pass its value as `pageToken`. |

### `cloudresourcemanager.tagValues.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `tagValues/{tagValuesId}`. |

### `cloudresourcemanager.fetchResourceSemantics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `fullResourceName` | query | string | yes | Required. The full resource name of the GCP resource to retrieve semantics for. Examples: "//compute.googleapis.com/projects/123/zones/us-central1-a/instances/my-instance" "//storage.googleapis.com/projects/\_/buckets/my_bucket" |

## Notes

- Generated from the Discovery document(s) v3, v2, v1, v2beta1, v1beta1 of `cloudresourcemanager` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/cloudresourcemanager.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v3 (revision 20261115) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudresourcemanager.v3.json, v2 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudresourcemanager.v2.json, v1 (revision 20261107) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudresourcemanager.v1.json, v2beta1 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudresourcemanager.v2beta1.json, v1beta1 (revision 20261026) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudresourcemanager.v1beta1.json). Resources on this page: effectiveTags, folders, liens, locations, operations, organizations, projects, tagBindings, tagKeys, tagValues, v3.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudresourcemanager/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `cloudresourcemanager.organizations.update`. Avoid them in new code.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `cloudresourcemanager.organizations.update`, `name` in `cloudresourcemanager.projects.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `parent` in `cloudresourcemanager.projects.capabilityConfigs.list` gives the resource name format `organizations/{organization_id}`, but the path pattern of `parent` is `^projects/[^/]+$`; a value must match the pattern to reach the route.
- Added to the Discovery description: the `pageToken` rows of 17 methods (`cloudresourcemanager.effectiveTags.list` … `cloudresourcemanager.tagValues.tagHolds.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v3, https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v2, https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v1, https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v2beta1, https://cloudresourcemanager.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
