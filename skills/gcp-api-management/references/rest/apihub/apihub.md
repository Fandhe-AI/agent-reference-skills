---
source: https://apihub.googleapis.com/$discovery/rest?version=v1
---

# API hub API REST API (apihub)

## Signature / Usage

Base URL: `https://apihub.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version (look the type name up in the `schemas` section of the pinned Discovery document of that version, linked on the `Generated from` line in Notes), a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `apihub.projects.locations.addons.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get an addon.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Addon`

### `apihub.projects.locations.addons.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/addons`
- List addons.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListAddonsResponse`

### `apihub.projects.locations.addons.manageConfig`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:manageConfig`
- Manage addon config. This RPC is used for managing the config of the addon. Calling this RPC moves the addon into an updating state until the long-running operation succeeds.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ManageAddonConfigRequest`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.apiHubInstances.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/apiHubInstances`
- Provisions instance resources for the API Hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ApiHubInstance`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.apiHubInstances.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Deletes the API hub instance. Deleting the API hub instance will also result in the removal of all associated runtime project attachments and the host project registration.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.apiHubInstances.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Gets details of a single API Hub instance.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ApiHubInstance`

### `apihub.projects.locations.apiHubInstances.lookup`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/apiHubInstances:lookup`
- Looks up an Api Hub instance in a given Google Cloud project. There will always be only one Api Hub instance for a Google Cloud project across all locations.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1LookupApiHubInstanceResponse`

### `apihub.projects.locations.apiHubInstances.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update an Api Hub instance. The following fields in the ApiHubInstance can be updated: \* disable_search \* vertex_location \* agent_registry_sync_config The update_mask should be used to specify the fields being updated.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ApiHubInstance`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.apis.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/apis`
- Create an API resource in the API hub. Once an API resource is created, versions can be added to it.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Api`; Response: `GoogleCloudApihubV1Api`

### `apihub.projects.locations.apis.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete an API resource in the API hub. API can only be deleted if all underlying versions are deleted.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.apis.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get API resource details including the API versions contained in it.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Api`

### `apihub.projects.locations.apis.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/apis`
- List API resources in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListApisResponse`

### `apihub.projects.locations.apis.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update an API resource in the API hub. The following fields in the API can be updated: \* display_name \* description \* owner \* documentation \* target_user \* team \* business_unit \* maturity_level \* api_style \* attributes \* fingerprint The update_mask should be used to specify the fields being updated. Updating the owner field requires complete owner message and updates both owner and email fields.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Api`; Response: `GoogleCloudApihubV1Api`

### `apihub.projects.locations.apis.versions.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/versions`
- Create an API version for an API resource in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Version`; Response: `GoogleCloudApihubV1Version`

### `apihub.projects.locations.apis.versions.definitions.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about a definition in an API version.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Definition`

### `apihub.projects.locations.apis.versions.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete an API version. Version can only be deleted if all underlying specs, operations, definitions and linked deployments are deleted.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.apis.versions.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about the API version of an API resource. This will include information about the specs and operations present in the API version as well as the deployments linked to it.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Version`

### `apihub.projects.locations.apis.versions.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/versions`
- List API versions of an API resource in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListVersionsResponse`

### `apihub.projects.locations.apis.versions.operations.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/operations`
- Create an apiOperation in an API version. An apiOperation can be created only if the version has no apiOperations which were created by parsing a spec.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ApiOperation`; Response: `GoogleCloudApihubV1ApiOperation`

### `apihub.projects.locations.apis.versions.operations.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete an operation in an API version and we can delete only the operations created via create API. If the operation was created by parsing the spec, then it can be deleted by editing or deleting the spec. Deleting an operation will also remove any links between the operation and deployments.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.apis.versions.operations.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about a particular operation in API version.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ApiOperation`

### `apihub.projects.locations.apis.versions.operations.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/operations`
- List operations in an API version.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListApiOperationsResponse`

### `apihub.projects.locations.apis.versions.operations.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update an operation in an API version. The following fields in the ApiOperation resource can be updated: \* details.description \* details.documentation \* details.http_operation.path \* details.http_operation.method \* details.deprecated \* attributes \* details.mcp_tool.title \* details.mcp_tool.description \* details.mcp_tool.input_schema \* details.mcp_tool.output_schema \* details.input_schema \* details.output_schema \* details.mcp_tool.annotations.title \* details.mcp_tool.annotations.read_only_hint \* details.mcp_tool.annotations.destructive_hint \* details.mcp_tool.annotations.idempotent_hint \* details.mcp_tool.annotations.open_world_hint \* details.mcp_tool.annotations.additional_hints The update_mask should be used to specify the fields being updated. An operation can be updated only if the operation was created via CreateApiOperation API. If the operation was created by parsing the spec, then it can be edited by updating the spec.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ApiOperation`; Response: `GoogleCloudApihubV1ApiOperation`

### `apihub.projects.locations.apis.versions.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update API version. The following fields in the version can be updated currently: \* display_name \* description \* documentation \* deployments \* lifecycle \* compliance \* accreditation \* attributes The update_mask should be used to specify the fields being updated.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Version`; Response: `GoogleCloudApihubV1Version`

### `apihub.projects.locations.apis.versions.specs.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/specs`
- Add a spec to an API version in the API hub. Multiple specs can be added to an API version. Note, while adding a spec, at least one of `contents` or `source_uri` must be provided. If `contents` is provided, then `spec_type` must also be provided. On adding a spec with contents to the version, the operations present in it will be added to the version.Note that the file contents in the spec should be of the same type as defined in the `projects/{project}/locations/{location}/attributes/system-spec-type` attribute associated with spec resource. Note that specs of various types can be uploaded, however parsing of details is supported for OpenAPI spec currently. In order to access the information parsed from the spec, use the GetSpec method. In order to access the raw contents for a particular spec, use the GetSpecContents method. In order to access the operations parsed from the spec, use the ListAPIOperations method.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Spec`; Response: `GoogleCloudApihubV1Spec`

### `apihub.projects.locations.apis.versions.specs.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete a spec. Deleting a spec will also delete the associated operations from the version and remove any links between the spec and deployments.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.apis.versions.specs.fetchAdditionalSpecContent`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}:fetchAdditionalSpecContent`
- Fetch additional spec content.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1FetchAdditionalSpecContentResponse`

### `apihub.projects.locations.apis.versions.specs.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about the information parsed from a spec. Note that this method does not return the raw spec contents. Use GetSpecContents method to retrieve the same.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Spec`

### `apihub.projects.locations.apis.versions.specs.getContents`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}:contents`
- Get spec contents.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1SpecContents`

### `apihub.projects.locations.apis.versions.specs.lint`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:lint`
- Lints the requested spec and updates the corresponding API Spec with the lint response. This lint response will be available in all subsequent Get and List Spec calls to Core service.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1LintSpecRequest`; Response: `Empty`

### `apihub.projects.locations.apis.versions.specs.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/specs`
- List specs corresponding to a particular API resource.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListSpecsResponse`

### `apihub.projects.locations.apis.versions.specs.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update spec. The following fields in the spec can be updated: \* display_name \* source_uri \* lint_response \* attributes \* contents \* spec_type In case of an OAS spec, updating spec contents can lead to: 1. Creation, deletion and update of operations. 2. Creation, deletion and update of definitions. 3. Update of other info parsed out from the new spec. In case of contents or source_uri being present in update mask, spec_type must also be present. Also, spec_type can not be present in update mask if contents or source_uri is not present. The update_mask should be used to specify the fields being updated.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Spec`; Response: `GoogleCloudApihubV1Spec`

### `apihub.projects.locations.attributes.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/attributes`
- Create a user defined attribute. Certain pre defined attributes are already created by the API hub. These attributes will have type as `SYSTEM_DEFINED` and can be listed via ListAttributes method. Allowed values for the same can be updated via UpdateAttribute method.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Attribute`; Response: `GoogleCloudApihubV1Attribute`

### `apihub.projects.locations.attributes.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete an attribute. Note: System defined attributes cannot be deleted. All associations of the attribute being deleted with any API hub resource will also get deleted.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.attributes.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about the attribute.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Attribute`

### `apihub.projects.locations.attributes.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/attributes`
- List all attributes.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListAttributesResponse`

### `apihub.projects.locations.attributes.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update the attribute. The following fields in the Attribute resource can be updated: \* display_name The display name can be updated for user defined attributes only. \* description The description can be updated for user defined attributes only. \* allowed_values To update the list of allowed values, clients need to use the fetched list of allowed values and add or remove values to or from the same list. The mutable allowed values can be updated for both user defined and System defined attributes. The immutable allowed values cannot be updated or deleted. The updated list of allowed values cannot be empty. If an allowed value that is already used by some resource's attribute is deleted, then the association between the resource and the attribute value will also be deleted. \* cardinality The cardinality can be updated for user defined attributes only. Cardinality can only be increased during an update. The update_mask should be used to specify the fields being updated.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Attribute`; Response: `GoogleCloudApihubV1Attribute`

### `apihub.projects.locations.collectApiData`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+location}:collectApiData`
- Collect API data from a source and push it to Hub's collect layer.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1CollectApiDataRequest`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.curations.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/curations`
- Create a curation resource in the API hub. Once a curation resource is created, plugin instances can start using it.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Curation`; Response: `GoogleCloudApihubV1Curation`

### `apihub.projects.locations.curations.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete a curation resource in the API hub. A curation can only be deleted if it's not being used by any plugin instance.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.curations.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get curation resource details.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Curation`

### `apihub.projects.locations.curations.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/curations`
- List curation resources in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListCurationsResponse`

### `apihub.projects.locations.curations.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update a curation resource in the API hub. The following fields in the curation can be updated: \* display_name \* description The update_mask should be used to specify the fields being updated.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Curation`; Response: `GoogleCloudApihubV1Curation`

### `apihub.projects.locations.dependencies.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/dependencies`
- Create a dependency between two entities in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Dependency`; Response: `GoogleCloudApihubV1Dependency`

### `apihub.projects.locations.dependencies.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete the dependency resource.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.dependencies.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about a dependency resource in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Dependency`

### `apihub.projects.locations.dependencies.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/dependencies`
- List dependencies based on the provided filter and pagination parameters.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListDependenciesResponse`

### `apihub.projects.locations.dependencies.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update a dependency based on the update_mask provided in the request. The following fields in the dependency can be updated: \* description
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Dependency`; Response: `GoogleCloudApihubV1Dependency`

### `apihub.projects.locations.deployments.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/deployments`
- Create a deployment resource in the API hub. Once a deployment resource is created, it can be associated with API versions.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Deployment`; Response: `GoogleCloudApihubV1Deployment`

### `apihub.projects.locations.deployments.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Deletes a deployment resource in the API hub. A deployment can only be deleted after its links to any versions, specs, and API operations have been removed.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.deployments.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about a deployment and the API versions linked to it.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Deployment`

### `apihub.projects.locations.deployments.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/deployments`
- List deployment resources in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListDeploymentsResponse`

### `apihub.projects.locations.deployments.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update a deployment resource in the API hub. The following fields in the deployment resource can be updated: \* display_name \* description \* documentation \* deployment_type \* resource_uri \* endpoints \* slo \* environment \* attributes \* source_project \* source_environment \* management_url \* source_uri The update_mask should be used to specify the fields being updated.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Deployment`; Response: `GoogleCloudApihubV1Deployment`

### `apihub.projects.locations.discoveredApiObservations.discoveredApiOperations.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Gets a DiscoveredAPIOperation in a given project, location, ApiObservation and ApiOperation.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1DiscoveredApiOperation`

### `apihub.projects.locations.discoveredApiObservations.discoveredApiOperations.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/discoveredApiOperations`
- Lists all the DiscoveredAPIOperations in the parent `projects/{projectsId}/locations/{locationsId}/discoveredApiObservations/{discoveredApiObservationsId}`, location and ApiObservation. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListDiscoveredApiOperationsResponse`

### `apihub.projects.locations.discoveredApiObservations.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Gets a DiscoveredAPIObservation in a given project, location and ApiObservation.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1DiscoveredApiObservation`

### `apihub.projects.locations.discoveredApiObservations.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/discoveredApiObservations`
- Lists all the DiscoveredAPIObservations in a given project and location.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListDiscoveredApiObservationsResponse`

### `apihub.projects.locations.externalApis.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/externalApis`
- Create an External API resource in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ExternalApi`; Response: `GoogleCloudApihubV1ExternalApi`

### `apihub.projects.locations.externalApis.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete an External API resource in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.externalApis.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get details about an External API resource in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ExternalApi`

### `apihub.projects.locations.externalApis.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/externalApis`
- List External API resources in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListExternalApisResponse`

### `apihub.projects.locations.externalApis.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update an External API resource in the API hub. The following fields can be updated: \* display_name \* description \* documentation \* endpoints \* paths The update_mask should be used to specify the fields being updated.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ExternalApi`; Response: `GoogleCloudApihubV1ExternalApi`

### `apihub.projects.locations.generatedSpecApis.generateSpec`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:generateSpec`
- Merges the per-day stored specs across the requested window and returns the merged OpenAPI document. Preview: this method is in Public Preview. Behavior and the API surface may change until the Spec Generation feature reaches General Availability.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1GenerateSpecRequest`; Response: `GoogleCloudApihubV1GenerateSpecResponse`

### `apihub.projects.locations.generatedSpecApis.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Gets a single GeneratedSpecApi by resource name. Preview: this method is in Public Preview. Behavior and the API surface may change until the Spec Generation feature reaches General Availability.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1GeneratedSpecApi`

### `apihub.projects.locations.generatedSpecApis.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/generatedSpecApis`
- Lists the APIs the pipeline is tracking, ordered by `update_time desc`. Preview: this method is in Public Preview. Behavior and the API surface may change until the Spec Generation feature reaches General Availability.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListGeneratedSpecApisResponse`

### `apihub.projects.locations.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationLocation`

### `apihub.projects.locations.hostProjectRegistrations.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/hostProjectRegistrations`
- Create a host project registration. A Google cloud project can be registered as a host project if it is not attached as a runtime project to another host project. A project can have only one host project registration at a time. Subsequent register calls for the same project will fail until the existing registration is deleted.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1HostProjectRegistration`; Response: `GoogleCloudApihubV1HostProjectRegistration`

### `apihub.projects.locations.hostProjectRegistrations.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get a host project registration.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1HostProjectRegistration`

### `apihub.projects.locations.hostProjectRegistrations.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/hostProjectRegistrations`
- Lists host project registrations.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListHostProjectRegistrationsResponse`

### `apihub.projects.locations.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `apihub.projects.locations.lookupRuntimeProjectAttachment`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}:lookupRuntimeProjectAttachment`
- Look up a runtime project attachment. This API can be called in the context of any project.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1LookupRuntimeProjectAttachmentResponse`

### `apihub.projects.locations.operations.cancel`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `Empty`

### `apihub.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.operations.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.operations.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `apihub.projects.locations.plugins.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/plugins`
- Create an API Hub plugin resource in the API hub. Once a plugin is created, it can be used to create plugin instances.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1Plugin`; Response: `GoogleCloudApihubV1Plugin`

### `apihub.projects.locations.plugins.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete a Plugin in API hub. Note, only user owned plugins can be deleted via this method.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.plugins.disable`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:disable`
- Disables a plugin. The `state` of the plugin after disabling is `DISABLED`
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1DisablePluginRequest`; Response: `GoogleCloudApihubV1Plugin`

### `apihub.projects.locations.plugins.enable`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:enable`
- Enables a plugin. The `state` of the plugin after enabling is `ENABLED`
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1EnablePluginRequest`; Response: `GoogleCloudApihubV1Plugin`

### `apihub.projects.locations.plugins.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get an API Hub plugin.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1Plugin`

### `apihub.projects.locations.plugins.getStyleGuide`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get the style guide being used for linting.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1StyleGuide`

### `apihub.projects.locations.plugins.instances.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/instances`
- Creates a Plugin instance in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1PluginInstance`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.plugins.instances.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Deletes a plugin instance in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.plugins.instances.disableAction`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:disableAction`
- Disables a plugin instance in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1DisablePluginInstanceActionRequest`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.plugins.instances.enableAction`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:enableAction`
- Enables a plugin instance in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1EnablePluginInstanceActionRequest`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.plugins.instances.executeAction`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:executeAction`
- Executes a plugin instance in the API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ExecutePluginInstanceActionRequest`; Response: `GoogleLongrunningOperation`

### `apihub.projects.locations.plugins.instances.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Get an API Hub plugin instance.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1PluginInstance`

### `apihub.projects.locations.plugins.instances.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/instances`
- List all the plugins in the parent `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}`. `-` can be used as wildcard value for {plugin_id} (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListPluginInstancesResponse`

### `apihub.projects.locations.plugins.instances.manageSourceData`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+name}:manageSourceData`
- Manages data for a given plugin instance.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ManagePluginInstanceSourceDataRequest`; Response: `GoogleCloudApihubV1ManagePluginInstanceSourceDataResponse`

### `apihub.projects.locations.plugins.instances.patch`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Updates a plugin instance in the API hub. The following fields in the plugin_instance can be updated currently: \* display_name \* schedule_cron_expression The update_mask should be used to specify the fields being updated. To update the auth_config and additional_config of the plugin instance, use the ApplyPluginInstanceConfig method.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1PluginInstance`; Response: `GoogleCloudApihubV1PluginInstance`

### `apihub.projects.locations.plugins.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/plugins`
- List all the plugins in a given project and location.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListPluginsResponse`

### `apihub.projects.locations.plugins.styleGuide.getContents`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}:contents`
- Get the contents of the style guide.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1StyleGuideContents`

### `apihub.projects.locations.plugins.updateStyleGuide`

- Versions: v1
- `PATCH https://apihub.googleapis.com/v1/{+name}`
- Update the styleGuide to be used for liniting in by API hub.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1StyleGuide`; Response: `GoogleCloudApihubV1StyleGuide`

### `apihub.projects.locations.retrieveApiViews`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}:retrieveApiViews`
- Retrieve API views.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1RetrieveApiViewsResponse`

### `apihub.projects.locations.runtimeProjectAttachments.create`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/runtimeProjectAttachments`
- Attaches a runtime project to the host project.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1RuntimeProjectAttachment`; Response: `GoogleCloudApihubV1RuntimeProjectAttachment`

### `apihub.projects.locations.runtimeProjectAttachments.delete`

- Versions: v1
- `DELETE https://apihub.googleapis.com/v1/{+name}`
- Delete a runtime project attachment in the API Hub. This call will detach the runtime project from the host project.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apihub.projects.locations.runtimeProjectAttachments.get`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+name}`
- Gets a runtime project attachment.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1RuntimeProjectAttachment`

### `apihub.projects.locations.runtimeProjectAttachments.list`

- Versions: v1
- `GET https://apihub.googleapis.com/v1/{+parent}/runtimeProjectAttachments`
- List runtime projects attached to the host project.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApihubV1ListRuntimeProjectAttachmentsResponse`

### `apihub.projects.locations.searchResources`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+location}:searchResources`
- Search across API-Hub resources.
- Scopes: `https://www.googleapis.com/auth/apihub.readonly`, `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1SearchResourcesRequest`; Response: `GoogleCloudApihubV1SearchResourcesResponse`

### `apihub.projects.locations.servers.configureAndDeployServer`

- Versions: v1
- `POST https://apihub.googleapis.com/v1/{+parent}/servers:configureAndDeployServer`
- Configures and deploys a given server config for given target. Currently this API supports only deploying MCP server in Apigee X. For mcp server deployment in apigee X, if there is already a mcp proxy deployed, then this method will try to overwrite it by creating new revision i.e. all existing tools will be removed and new set of tools will be deployed.
- Scopes: `https://www.googleapis.com/auth/apihub.readwrite`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApihubV1ConfigureAndDeployServerRequest`; Response: `GoogleLongrunningOperation`

### Example request

Generated from the Discovery entry of `apihub.projects.locations.addons.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/addons/ADDON HTTP/1.1
Host: apihub.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `apihub.projects.locations.addons.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the addon to get. Format: `projects/{project}/locations/{location}/addons/{addon}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/addons/{addonsId}`. |

### `apihub.projects.locations.addons.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this addon will be created. Format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. An expression that filters the list of addons. The only supported filter is `plugin_instance_name`. It can be used to filter addons that are enabled for a given plugin instance. The format of the filter is `plugin_instance_name = "projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}"`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of hub addons to return. The service may return fewer than this value. If unspecified, at most 50 hub addons will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAddons` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListAddons` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListAddonsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.addons.manageConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the addon for which the config is to be managed. Format: `projects/{project}/locations/{location}/addons/{addon}`. |

### `apihub.projects.locations.apiHubInstances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the Api Hub instance resource. Format: `projects/{project}/locations/{location}` |
| `apiHubInstanceId` | query | string | no | Optional. Identifier to assign to the Api Hub instance. Must be unique within scope of the parent resource. If the field is not provided, system generated id will be used. This value should be 4-40 characters, and valid characters are `/[a-z][A-Z][0-9]-_/` (restored from the source proto; see Notes). |

### `apihub.projects.locations.apiHubInstances.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Api Hub instance to delete. Format: `projects/{project}/locations/{location}/apiHubInstances/{apiHubInstance}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apiHubInstances/{apiHubInstancesId}`. |

### `apihub.projects.locations.apiHubInstances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Api Hub instance to retrieve. Format: `projects/{project}/locations/{location}/apiHubInstances/{apiHubInstance}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apiHubInstances/{apiHubInstancesId}`. |

### `apihub.projects.locations.apiHubInstances.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. There will always be only one Api Hub instance for a Google Cloud project across all locations. The parent resource for the Api Hub instance resource. Format: `projects/{project}/locations/{location}` |

### `apihub.projects.locations.apiHubInstances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Format: `projects/{project}/locations/{location}/apiHubInstances/{apiHubInstance}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apiHubInstances/{apiHubInstancesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `apihub.projects.locations.apis.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the API resource. Format: `projects/{project}/locations/{location}` |
| `apiId` | query | string | no | Optional. The ID to use for the API resource, which will become the final component of the API's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another API resource in the API hub. \* If not provided, a system generated id will be used. This value should be 4-500 characters, and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.apis.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the API resource to delete. Format: `projects/{project}/locations/{location}/apis/{api}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |
| `force` | query | boolean | no | Optional. If set to true, any versions from this API will also be deleted. Otherwise, the request will only work if the API has no versions. |

### `apihub.projects.locations.apis.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the API resource to retrieve. Format: `projects/{project}/locations/{location}/apis/{api}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |

### `apihub.projects.locations.apis.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of API resources. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression that filters the list of ApiResources. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. The comparison operator must be one of: `<`, `>`, `:` or `=`. Filters are not case sensitive. The following fields in the `ApiResource` are eligible for filtering: \* `owner.email` - The email of the team which owns the ApiResource. Allowed comparison operators: `=`. \* `create_time` - The time at which the ApiResource was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. Allowed comparison operators: `>` and `<`. \* `display_name` - The display name of the ApiResource. Allowed comparison operators: `=`. \* `target_user.enum_values.values.id` - The allowed value id of the target users attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `target_user.enum_values.values.display_name` - The allowed value display name of the target users attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `team.enum_values.values.id` - The allowed value id of the team attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `team.enum_values.values.display_name` - The allowed value display name of the team attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `business_unit.enum_values.values.id` - The allowed value id of the business unit attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `business_unit.enum_values.values.display_name` - The allowed value display name of the business unit attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `maturity_level.enum_values.values.id` - The allowed value id of the maturity level attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `maturity_level.enum_values.values.display_name` - The allowed value display name of the maturity level attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `api_style.enum_values.values.id` - The allowed value id of the api style attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `api_style.enum_values.values.display_name` - The allowed value display name of the api style attribute associated with the ApiResource. Allowed comparison operator is `:`. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.id` - The allowed value id of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-id is a placeholder that can be replaced with any user defined enum attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.display_name` - The allowed value display name of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-display-name is a placeholder that can be replaced with any user defined enum attribute enum name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.string_values.values` - The allowed value of the user defined string attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-string is a placeholder that can be replaced with any user defined string attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.json_values.values` - The allowed value of the user defined JSON attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-json is a placeholder that can be replaced with any user defined JSON attribute name. A filter function is also supported in the filter string. The filter function is `id(name)`. The `id(name)` function returns the id of the resource name. For example, `id(name) = \"api-1\"` is equivalent to `name = \"projects/test-project-id/locations/test-location-id/apis/api-1\"` provided the parent is `projects/test-project-id/locations/test-location-id`. Another supported filter function is `plugins(source_metadata)`. This function filters for resources that are associated with a specific plugin. For example, `plugins(source_metadata) : "projects/test-project-id/locations/test-location-id/plugins/test-plugin-id"` will return resources sourced from the given plugin. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `owner.email = \"apihub@google.com\"` - - The owner team email is \_apihub@google.com\_. \* `owner.email = \"apihub@google.com\" AND create_time < \"2021-08-15T14:50:00Z\" AND create_time > \"2021-08-10T12:00:00Z\"` - The owner team email is \_apihub@google.com\_ and the api was created before \_2021-08-15 14:50:00 UTC\_ and after \_2021-08-10 12:00:00 UTC\_. \* `owner.email = \"apihub@google.com\" OR team.enum_values.values.id: apihub-team-id` - The filter string specifies the APIs where the owner team email is \_apihub@google.com\_ or the id of the allowed value associated with the team attribute is \_apihub-team-id\_. \* `owner.email = \"apihub@google.com\" OR team.enum_values.values.display_name: ApiHub Team` - The filter string specifies the APIs where the owner team email is \_apihub@google.com\_ or the display name of the allowed value associated with the team attribute is `ApiHub Team`. \* `owner.email = \"apihub@google.com\" AND attributes.projects/test-project-id/locations/test-location-id/ attributes/17650f90-4a29-4971-b3c0-d5532da3764b.enum_values.values.id: test_enum_id AND attributes.projects/test-project-id/locations/test-location-id/ attributes/1765\0f90-4a29-5431-b3d0-d5532da3764c.string_values.values: test_string_value` - The filter string specifies the APIs where the owner team email is \_apihub@google.com\_ and the id of the allowed value associated with the user defined attribute of type enum is \_test_enum_id\_ and the value of the user defined attribute of type string is \_test\_.. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of API resources to return. The service may return fewer than this value. If unspecified, at most 50 Apis will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListApis` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListApis` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListApisResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.apis.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the API resource in the API Hub. Format: `projects/{project}/locations/{location}/apis/{api}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.apis.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for API version. Format: `projects/{project}/locations/{location}/apis/{api}` |
| `versionId` | query | string | no | Optional. The ID to use for the API version, which will become the final component of the version's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another version in the API resource. \* If not provided, a system generated id will be used. This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}`, its length is limited to 700 characters and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.apis.versions.definitions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the definition to retrieve. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/definitions/{definition}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/definitions/{definitionsId}`. |

### `apihub.projects.locations.apis.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the version to delete. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}`. |
| `force` | query | boolean | no | Optional. If set to true, any specs from this version will also be deleted. Otherwise, the request will only work if the version has no specs. |

### `apihub.projects.locations.apis.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the API version to retrieve. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}`. |

### `apihub.projects.locations.apis.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent which owns this collection of API versions i.e., the API resource Format: `projects/{project}/locations/{location}/apis/{api}` |
| `filter` | query | string | no | Optional. An expression that filters the list of Versions. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be one of: `<`, `>` or `=`. Filters are not case sensitive. The following fields in the `Version` are eligible for filtering: \* `display_name` - The display name of the Version. Allowed comparison operators: `=`. \* `create_time` - The time at which the Version was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. Allowed comparison operators: `>` and `<`. \* `lifecycle.enum_values.values.id` - The allowed value id of the lifecycle attribute associated with the Version. Allowed comparison operators: `:`. \* `lifecycle.enum_values.values.display_name` - The allowed value display name of the lifecycle attribute associated with the Version. Allowed comparison operators: `:`. \* `compliance.enum_values.values.id` - The allowed value id of the compliances attribute associated with the Version. Allowed comparison operators: `:`. \* `compliance.enum_values.values.display_name` - The allowed value display name of the compliances attribute associated with the Version. Allowed comparison operators: `:`. \* `accreditation.enum_values.values.id` - The allowed value id of the accreditations attribute associated with the Version. Allowed comparison operators: `:`. \* `accreditation.enum_values.values.display_name` - The allowed value display name of the accreditations attribute associated with the Version. Allowed comparison operators: `:`. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.id` - The allowed value id of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-id is a placeholder that can be replaced with any user defined enum attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.display_name` - The allowed value display name of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-display-name is a placeholder that can be replaced with any user defined enum attribute enum name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.string_values.values` - The allowed value of the user defined string attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-string is a placeholder that can be replaced with any user defined string attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.json_values.values` - The allowed value of the user defined JSON attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-json is a placeholder that can be replaced with any user defined JSON attribute name. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `lifecycle.enum_values.values.id: preview-id` - The filter string specifies that the id of the allowed value associated with the lifecycle attribute of the Version is \_preview-id\_. \* `lifecycle.enum_values.values.display_name: \"Preview Display Name\"` - The filter string specifies that the display name of the allowed value associated with the lifecycle attribute of the Version is `Preview Display Name`. \* `lifecycle.enum_values.values.id: preview-id AND create_time < \"2021-08-15T14:50:00Z\" AND create_time > \"2021-08-10T12:00:00Z\"` - The id of the allowed value associated with the lifecycle attribute of the Version is \_preview-id\_ and it was created before \_2021-08-15 14:50:00 UTC\_ and after \_2021-08-10 12:00:00 UTC\_. \* `compliance.enum_values.values.id: gdpr-id OR compliance.enum_values.values.id: pci-dss-id` - The id of the allowed value associated with the compliance attribute is \_gdpr-id\_ or \_pci-dss-id\_. \* `lifecycle.enum_values.values.id: preview-id AND attributes.projects/test-project-id/locations/test-location-id/ attributes/17650f90-4a29-4971-b3c0-d5532da3764b.string_values.values: test` - The filter string specifies that the id of the allowed value associated with the lifecycle attribute of the Version is \_preview-id\_ and the value of the user defined attribute of type string is \_test\_. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of versions to return. The service may return fewer than this value. If unspecified, at most 50 versions will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListVersions` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListVersions` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListVersionsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.apis.versions.operations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the operation resource. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |
| `apiOperationId` | query | string | no | Optional. The ID to use for the operation resource, which will become the final component of the operation's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another operation resource in the API hub. \* If not provided, a system generated id will be used. This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}`, its length is limited to 1000 characters, and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.apis.versions.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the operation resource to delete. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/operations/{operationsId}`. |

### `apihub.projects.locations.apis.versions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the operation to retrieve. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/operations/{operationsId}`. |

### `apihub.projects.locations.apis.versions.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent which owns this collection of operations i.e., the API version. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |
| `filter` | query | string | no | Optional. An expression that filters the list of ApiOperations. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string or a boolean. The comparison operator must be one of: `<`, `>` or `=`. Filters are not case sensitive. The following fields in the `ApiOperation` are eligible for filtering: \* `name` - The ApiOperation resource name. Allowed comparison operators: `=`. \* `details.http_operation.path.path` - The http operation's complete path relative to server endpoint. Allowed comparison operators: `=`. \* `details.http_operation.method` - The http operation method type. Allowed comparison operators: `=`. \* `details.deprecated` - Indicates if the ApiOperation is deprecated. Allowed values are True / False indicating the deprycation status of the ApiOperation. Allowed comparison operators: `=`. \* `create_time` - The time at which the ApiOperation was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. Allowed comparison operators: `>` and `<`. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.id` - The allowed value id of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-id is a placeholder that can be replaced with any user defined enum attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.display_name` - The allowed value display name of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-display-name is a placeholder that can be replaced with any user defined enum attribute enum name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.string_values.values` - The allowed value of the user defined string attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-string is a placeholder that can be replaced with any user defined string attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.json_values.values` - The allowed value of the user defined JSON attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-json is a placeholder that can be replaced with any user defined JSON attribute name. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `details.deprecated = True` - The ApiOperation is deprecated. \* `details.http_operation.method = GET AND create_time < \"2021-08-15T14:50:00Z\" AND create_time > \"2021-08-10T12:00:00Z\"` - The method of the http operation of the ApiOperation is \_GET\_ and the spec was created before \_2021-08-15 14:50:00 UTC\_ and after \_2021-08-10 12:00:00 UTC\_. \* `details.http_operation.method = GET OR details.http_operation.method = POST`. - The http operation of the method of ApiOperation is \_GET\_ or \_POST\_. \* `details.deprecated = True AND attributes.projects/test-project-id/locations/test-location-id/ attributes/17650f90-4a29-4971-b3c0-d5532da3764b.string_values.values: test` - The filter string specifies that the ApiOperation is deprecated and the value of the user defined attribute of type string is \_test\_. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of operations to return. The service may return fewer than this value. If unspecified, at most 50 operations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListApiOperations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListApiOperations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListApiOperationsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.apis.versions.operations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the operation. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/operations/{operationsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.apis.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the version. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.apis.versions.specs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for Spec. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |
| `specId` | query | string | no | Optional. The ID to use for the spec, which will become the final component of the spec's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another spec in the API resource. \* If not provided, a system generated id will be used. This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}`, its length is limited to 1000 characters and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.apis.versions.specs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spec to delete. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/specs/{specsId}`. |

### `apihub.projects.locations.apis.versions.specs.fetchAdditionalSpecContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spec whose contents need to be retrieved. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` |
| `specContentType` | query | string enum | no | Optional. The type of the spec contents to be retrieved. Values: `SPEC_CONTENT_TYPE_UNSPECIFIED`, `BOOSTED_SPEC_CONTENT`, `GATEWAY_OPEN_API_SPEC`. |

### `apihub.projects.locations.apis.versions.specs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spec to retrieve. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/specs/{specsId}`. |

### `apihub.projects.locations.apis.versions.specs.getContents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spec whose contents need to be retrieved. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/specs/{specsId}`. |

### `apihub.projects.locations.apis.versions.specs.lint` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spec to be linted. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` |

### `apihub.projects.locations.apis.versions.specs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of specs. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}` |
| `filter` | query | string | no | Optional. An expression that filters the list of Specs. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. The comparison operator must be one of: `<`, `>`, `:` or `=`. Filters are not case sensitive. The following fields in the `Spec` are eligible for filtering: \* `display_name` - The display name of the Spec. Allowed comparison operators: `=`. \* `create_time` - The time at which the Spec was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. Allowed comparison operators: `>` and `<`. \* `spec_type.enum_values.values.id` - The allowed value id of the spec_type attribute associated with the Spec. Allowed comparison operators: `:`. \* `spec_type.enum_values.values.display_name` - The allowed value display name of the spec_type attribute associated with the Spec. Allowed comparison operators: `:`. \* `lint_response.json_values.values` - The json value of the lint_response attribute associated with the Spec. Allowed comparison operators: `:`. \* `mime_type` - The MIME type of the Spec. Allowed comparison operators: `=`. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.id` - The allowed value id of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-id is a placeholder that can be replaced with any user defined enum attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.display_name` - The allowed value display name of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-display-name is a placeholder that can be replaced with any user defined enum attribute enum name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.string_values.values` - The allowed value of the user defined string attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-string is a placeholder that can be replaced with any user defined string attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.json_values.values` - The allowed value of the user defined JSON attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-json is a placeholder that can be replaced with any user defined JSON attribute name. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `spec_type.enum_values.values.id: rest-id` - The filter string specifies that the id of the allowed value associated with the spec_type attribute is \_rest-id\_. \* `spec_type.enum_values.values.display_name: \"Rest Display Name\"` - The filter string specifies that the display name of the allowed value associated with the spec_type attribute is `Rest Display Name`. \* `spec_type.enum_values.values.id: grpc-id AND create_time < \"2021-08-15T14:50:00Z\" AND create_time > \"2021-08-10T12:00:00Z\"` - The id of the allowed value associated with the spec_type attribute is \_grpc-id\_ and the spec was created before \_2021-08-15 14:50:00 UTC\_ and after \_2021-08-10 12:00:00 UTC\_. \* `spec_type.enum_values.values.id: rest-id OR spec_type.enum_values.values.id: grpc-id` - The id of the allowed value associated with the spec_type attribute is \_rest-id\_ or \_grpc-id\_. \* `spec_type.enum_values.values.id: rest-id AND attributes.projects/test-project-id/locations/test-location-id/ attributes/17650f90-4a29-4971-b3c0-d5532da3764b.enum_values.values.id: test` - The filter string specifies that the id of the allowed value associated with the spec_type attribute is \_rest-id\_ and the id of the allowed value associated with the user defined attribute of type enum is \_test\_. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of specs to return. The service may return fewer than this value. If unspecified, at most 50 specs will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSpecs` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSpecs` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListSpecsResponse`); pass its value as `pageToken`. |

### `apihub.projects.locations.apis.versions.specs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the spec. Format: `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/versions/{versionsId}/specs/{specsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.attributes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for Attribute. Format: `projects/{project}/locations/{location}` |
| `attributeId` | query | string | no | Optional. The ID to use for the attribute, which will become the final component of the attribute's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another attribute resource in the API hub. \* If not provided, a system generated id will be used. This value should be 4-500 characters, and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.attributes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the attribute to delete. Format: `projects/{project}/locations/{location}/attributes/{attribute}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/attributes/{attributesId}`. |

### `apihub.projects.locations.attributes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the attribute to retrieve. Format: `projects/{project}/locations/{location}/attributes/{attribute}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/attributes/{attributesId}`. |

### `apihub.projects.locations.attributes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for Attribute. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression that filters the list of Attributes. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string or a boolean. The comparison operator must be one of: `<`, `>` or `=`. Filters are not case sensitive. The following fields in the `Attribute` are eligible for filtering: \* `display_name` - The display name of the Attribute. Allowed comparison operators: `=`. \* `definition_type` - The definition type of the attribute. Allowed comparison operators: `=`. \* `scope` - The scope of the attribute. Allowed comparison operators: `=`. \* `data_type` - The type of the data of the attribute. Allowed comparison operators: `=`. \* `mandatory` - Denotes whether the attribute is mandatory or not. Allowed comparison operators: `=`. \* `create_time` - The time at which the Attribute was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. Allowed comparison operators: `>` and `<`. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `display_name = production` - - The display name of the attribute is \_production\_. \* `(display_name = production) AND (create_time < \"2021-08-15T14:50:00Z\") AND (create_time > \"2021-08-10T12:00:00Z\")` - The display name of the attribute is \_production\_ and the attribute was created before \_2021-08-15 14:50:00 UTC\_ and after \_2021-08-10 12:00:00 UTC\_. \* `display_name = production OR scope = api` - The attribute where the display name is \_production\_ or the scope is \_api\_. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of attribute resources to return. The service may return fewer than this value. If unspecified, at most 50 attributes will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAttributes` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListAttributes` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListAttributesResponse`); pass its value as `pageToken`. |

### `apihub.projects.locations.attributes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the attribute in the API Hub. Format: `projects/{project}/locations/{location}/attributes/{attribute}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/attributes/{attributesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.collectApiData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The regional location of the API hub instance and its resources. Format: `projects/{project}/locations/{location}` |

### `apihub.projects.locations.curations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the curation resource. Format: `projects/{project}/locations/{location}` |
| `curationId` | query | string | no | Optional. The ID to use for the curation resource, which will become the final component of the curations's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified ID is already used by another curation resource in the API hub. \* If not provided, a system generated ID will be used. This value should be 4-500 characters, and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.curations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the curation resource to delete. Format: `projects/{project}/locations/{location}/curations/{curation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/curations/{curationsId}`. |

### `apihub.projects.locations.curations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the curation resource to retrieve. Format: `projects/{project}/locations/{location}/curations/{curation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/curations/{curationsId}`. |

### `apihub.projects.locations.curations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of curation resources. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression that filters the list of curation resources. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. The comparison operator must be one of: `<`, `>`, `:` or `=`. Filters are case insensitive. The following fields in the `curation resource` are eligible for filtering: \* `create_time` - The time at which the curation was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. Allowed comparison operators: `>` and `<`. \* `display_name` - The display name of the curation. Allowed comparison operators: `=`. \* `state` - The state of the curation. Allowed comparison operators: `=`. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `create_time < \"2021-08-15T14:50:00Z\" AND create_time > \"2021-08-10T12:00:00Z\"` - The curation resource was created before \_2021-08-15 14:50:00 UTC\_ and after \_2021-08-10 12:00:00 UTC\_. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of curation resources to return. The service may return fewer than this value. If unspecified, at most 50 curations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListCurations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListCurations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListCurationsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.curations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the curation. Format: `projects/{project}/locations/{location}/curations/{curation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/curations/{curationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `apihub.projects.locations.dependencies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the dependency resource. Format: `projects/{project}/locations/{location}` |
| `dependencyId` | query | string | no | Optional. The ID to use for the dependency resource, which will become the final component of the dependency's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if duplicate id is provided by the client. \* If not provided, a system generated id will be used. This value should be 4-500 characters, and valid characters are `[a-z][A-Z][0-9]-_` (restored from the source proto; see Notes). |

### `apihub.projects.locations.dependencies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the dependency resource to delete. Format: `projects/{project}/locations/{location}/dependencies/{dependency}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dependencies/{dependenciesId}`. |

### `apihub.projects.locations.dependencies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the dependency resource to retrieve. Format: `projects/{project}/locations/{location}/dependencies/{dependency}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dependencies/{dependenciesId}`. |

### `apihub.projects.locations.dependencies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent which owns this collection of dependency resources. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression that filters the list of Dependencies. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. Allowed comparison operator is `=`. Filters are not case sensitive. The following fields in the `Dependency` are eligible for filtering: \* `consumer.operation_resource_name` - The operation resource name for the consumer entity involved in a dependency. Allowed comparison operators: `=`. \* `consumer.external_api_resource_name` - The external api resource name for the consumer entity involved in a dependency. Allowed comparison operators: `=`. \* `supplier.operation_resource_name` - The operation resource name for the supplier entity involved in a dependency. Allowed comparison operators: `=`. \* `supplier.external_api_resource_name` - The external api resource name for the supplier entity involved in a dependency. Allowed comparison operators: `=`. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. For example, `consumer.operation_resource_name = \"projects/p1/locations/global/apis/a1/versions/v1/operations/o1\" OR supplier.operation_resource_name = \"projects/p1/locations/global/apis/a1/versions/v1/operations/o1\"` - The dependencies with either consumer or supplier operation resource name as \_projects/p1/locations/global/apis/a1/versions/v1/operations/o1\_. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of dependency resources to return. The service may return fewer than this value. If unspecified, at most 50 dependencies will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDependencies` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDependencies` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListDependenciesResponse`); pass its value as `pageToken`. |

### `apihub.projects.locations.dependencies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the dependency in the API Hub. Format: `projects/{project}/locations/{location}/dependencies/{dependency}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dependencies/{dependenciesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.deployments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the deployment resource. Format: `projects/{project}/locations/{location}` |
| `deploymentId` | query | string | no | Optional. The ID to use for the deployment resource, which will become the final component of the deployment's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another deployment resource in the API hub. \* If not provided, a system generated id will be used. This value should be 4-500 characters, and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.deployments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the deployment resource to delete. Format: `projects/{project}/locations/{location}/deployments/{deployment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deployments/{deploymentsId}`. |

### `apihub.projects.locations.deployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the deployment resource to retrieve. Format: `projects/{project}/locations/{location}/deployments/{deployment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deployments/{deploymentsId}`. |

### `apihub.projects.locations.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of deployment resources. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression that filters the list of Deployments. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. The comparison operator must be one of: `<`, `>` or `=`. Filters are not case sensitive. The following fields in the `Deployments` are eligible for filtering: \* `display_name` - The display name of the Deployment. Allowed comparison operators: `=`. \* `create_time` - The time at which the Deployment was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. Allowed comparison operators: `>` and `<`. \* `resource_uri` - A URI to the deployment resource. Allowed comparison operators: `=`. \* `api_versions` - The API versions linked to this deployment. Allowed comparison operators: `:`. \* `source_project` - The project/organization at source for the deployment. Allowed comparison operators: `=`. \* `source_environment` - The environment at source for the deployment. Allowed comparison operators: `=`. \* `deployment_type.enum_values.values.id` - The allowed value id of the deployment_type attribute associated with the Deployment. Allowed comparison operators: `:`. \* `deployment_type.enum_values.values.display_name` - The allowed value display name of the deployment_type attribute associated with the Deployment. Allowed comparison operators: `:`. \* `slo.string_values.values` -The allowed string value of the slo attribute associated with the deployment. Allowed comparison operators: `:`. \* `environment.enum_values.values.id` - The allowed value id of the environment attribute associated with the deployment. Allowed comparison operators: `:`. \* `environment.enum_values.values.display_name` - The allowed value display name of the environment attribute associated with the deployment. Allowed comparison operators: `:`. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.id` - The allowed value id of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-id is a placeholder that can be replaced with any user defined enum attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.enum_values.values.display_name` - The allowed value display name of the user defined enum attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-enum-display-name is a placeholder that can be replaced with any user defined enum attribute enum name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.string_values.values` - The allowed value of the user defined string attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-string is a placeholder that can be replaced with any user defined string attribute name. \* `attributes.projects/test-project-id/locations/test-location-id/ attributes/user-defined-attribute-id.json_values.values` - The allowed value of the user defined JSON attribute associated with the Resource. Allowed comparison operator is `:`. Here user-defined-attribute-json is a placeholder that can be replaced with any user defined JSON attribute name. A filter function is also supported in the filter string. The filter function is `id(name)`. The `id(name)` function returns the id of the resource name. For example, `id(name) = \"deployment-1\"` is equivalent to `name = \"projects/test-project-id/locations/test-location-id/deployments/deployment-1\"` provided the parent is `projects/test-project-id/locations/test-location-id`. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `environment.enum_values.values.id: staging-id` - The allowed value id of the environment attribute associated with the Deployment is \_staging-id\_. \* `environment.enum_values.values.display_name: \"Staging Deployment\"` - The allowed value display name of the environment attribute associated with the Deployment is `Staging Deployment`. \* `environment.enum_values.values.id: production-id AND create_time < \"2021-08-15T14:50:00Z\" AND create_time > \"2021-08-10T12:00:00Z\"` - The allowed value id of the environment attribute associated with the Deployment is \_production-id\_ and Deployment was created before \_2021-08-15 14:50:00 UTC\_ and after \_2021-08-10 12:00:00 UTC\_. \* `environment.enum_values.values.id: production-id OR slo.string_values.values: \"99.99%\"` - The allowed value id of the environment attribute Deployment is \_production-id\_ or string value of the slo attribute is \_99.99%\_. \* `environment.enum_values.values.id: staging-id AND attributes.projects/test-project-id/locations/test-location-id/ attributes/17650f90-4a29-4971-b3c0-d5532da3764b.string_values.values: test` - The filter string specifies that the allowed value id of the environment attribute associated with the Deployment is \_staging-id\_ and the value of the user defined attribute of type string is \_test\_. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of deployment resources to return. The service may return fewer than this value. If unspecified, at most 50 deployments will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDeployments` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListDeployments` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListDeploymentsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.deployments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the deployment. Format: `projects/{project}/locations/{location}/deployments/{deployment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deployments/{deploymentsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.discoveredApiObservations.discoveredApiOperations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DiscoveredApiOperation to retrieve. Format: projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation}/discoveredApiOperations/{discovered_api_operation} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredApiObservations/{discoveredApiObservationsId}/discoveredApiOperations/{discoveredApiOperationsId}`. |

### `apihub.projects.locations.discoveredApiObservations.discoveredApiOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of DiscoveredApiOperations. Format: projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation} |
| `pageSize` | query | integer (int32) | no | Optional. DiscoveredApiOperations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDiscoveredApiApiOperations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDiscoveredApiApiOperations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListDiscoveredApiOperationsResponse`); pass its value as `pageToken`. |

### `apihub.projects.locations.discoveredApiObservations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DiscoveredApiObservation to retrieve. Format: projects/{project}/locations/{location}/discoveredApiObservations/{discovered_api_observation} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredApiObservations/{discoveredApiObservationsId}`. |

### `apihub.projects.locations.discoveredApiObservations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of ApiObservations. Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of ApiObservations to return. The service may return fewer than this value. If unspecified, at most 10 ApiObservations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListApiObservations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListApiObservations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListDiscoveredApiObservationsResponse`); pass its value as `pageToken`. |

### `apihub.projects.locations.externalApis.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the External API resource. Format: `projects/{project}/locations/{location}` |
| `externalApiId` | query | string | no | Optional. The ID to use for the External API resource, which will become the final component of the External API's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another External API resource in the API hub. \* If not provided, a system generated id will be used. This value should be 4-500 characters, and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.externalApis.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the External API resource to delete. Format: `projects/{project}/locations/{location}/externalApis/{externalApi}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/externalApis/{externalApisId}`. |

### `apihub.projects.locations.externalApis.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the External API resource to retrieve. Format: `projects/{project}/locations/{location}/externalApis/{externalApi}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/externalApis/{externalApisId}`. |

### `apihub.projects.locations.externalApis.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of External API resources. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of External API resources to return. The service may return fewer than this value. If unspecified, at most 50 ExternalApis will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListExternalApis` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListExternalApis` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListExternalApisResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.externalApis.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/externalApis/{externalApisId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apihub.projects.locations.generatedSpecApis.generateSpec` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GeneratedSpecApi to generate from. Format: `projects/{project}/locations/{location}/generatedSpecApis/{generated_spec_api}` |

### `apihub.projects.locations.generatedSpecApis.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the GeneratedSpecApi to retrieve. Format: `projects/{project}/locations/{location}/generatedSpecApis/{generated_spec_api}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generatedSpecApis/{generatedSpecApisId}`. |

### `apihub.projects.locations.generatedSpecApis.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource, which owns this collection of tracked APIs. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An AIP-160 filter. This release supports the fields `state` and `source.source_type`, the `=` comparison operator only, and `AND` conjunction only. Examples: - `state = "SPEC_GENERATED"` - `state = "SPEC_ASSOCIATED" AND source.source_type = APIGEE_X` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return. The service may return fewer. If unspecified, at most 50 will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListGeneratedSpecApis` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except `page_size`) provided to `ListGeneratedSpecApis` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListGeneratedSpecApisResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `apihub.projects.locations.hostProjectRegistrations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the host project. Format: `projects/{project}/locations/{location}` |
| `hostProjectRegistrationId` | query | string | yes | Required. The ID to use for the Host Project Registration, which will become the final component of the host project registration's resource name. The ID must be the same as the Google cloud project specified in the host_project_registration.gcp_project field. |

### `apihub.projects.locations.hostProjectRegistrations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Host project registration resource name. projects/{project}/locations/{location}/hostProjectRegistrations/{host_project_registration_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hostProjectRegistrations/{hostProjectRegistrationsId}`. |

### `apihub.projects.locations.hostProjectRegistrations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of host projects. Format: `projects/*/locations/*` |
| `filter` | query | string | no | Optional. An expression that filters the list of HostProjectRegistrations. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. All standard operators as documented at https://google.aip.dev/160 are supported. The following fields in the `HostProjectRegistration` are eligible for filtering: \* `name` - The name of the HostProjectRegistration. \* `create_time` - The time at which the HostProjectRegistration was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. \* `gcp_project` - The Google cloud project associated with the HostProjectRegistration. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of host project registrations to return. The service may return fewer than this value. If unspecified, at most 50 host project registrations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListHostProjectRegistrations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListHostProjectRegistrations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListHostProjectRegistrationsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `apihub.projects.locations.lookupRuntimeProjectAttachment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Runtime project ID to look up runtime project attachment for. Lookup happens across all regions. Expected format: `projects/{project}/locations/{location}`. |

### `apihub.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apihub.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apihub.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apihub.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `apihub.projects.locations.plugins.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this plugin will be created. Format: `projects/{project}/locations/{location}`. |
| `pluginId` | query | string | no | Optional. The ID to use for the Plugin resource, which will become the final component of the Plugin's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another Plugin resource in the API hub instance. \* If not provided, a system generated id will be used. This value should be 4-63 characters, overall resource name which will be of format `projects/{project}/locations/{location}/plugins/{plugin}`, its length is limited to 1000 characters and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.plugins.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Plugin resource to delete. Format: `projects/{project}/locations/{location}/plugins/{plugin}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}`. |

### `apihub.projects.locations.plugins.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin to disable. Format: `projects/{project}/locations/{location}/plugins/{plugin}`. |

### `apihub.projects.locations.plugins.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin to enable. Format: `projects/{project}/locations/{location}/plugins/{plugin}`. |

### `apihub.projects.locations.plugins.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin to retrieve. Format: `projects/{project}/locations/{location}/plugins/{plugin}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}`. |

### `apihub.projects.locations.plugins.getStyleGuide` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spec to retrieve. Format: `projects/{project}/locations/{location}/plugins/{plugin}/styleGuide`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}/styleGuide`. |

### `apihub.projects.locations.plugins.instances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the plugin instance resource. Format: `projects/{project}/locations/{location}/plugins/{plugin}` |
| `pluginInstanceId` | query | string | no | Optional. The ID to use for the plugin instance, which will become the final component of the plugin instance's resource name. This field is optional. \* If provided, the same will be used. The service will throw an error if the specified id is already used by another plugin instance in the plugin resource. \* If not provided, a system generated id will be used. This value should be 4-63 characters, and valid characters are /\[a-z\]\[A-Z\]\[0-9\]-\_/ (restored from the source proto; see Notes). |

### `apihub.projects.locations.plugins.instances.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin instance to delete. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}/instances/{instancesId}`. |

### `apihub.projects.locations.plugins.instances.disableAction` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin instance to disable. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |

### `apihub.projects.locations.plugins.instances.enableAction` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin instance to enable. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |

### `apihub.projects.locations.plugins.instances.executeAction` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin instance to execute. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |

### `apihub.projects.locations.plugins.instances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin instance to retrieve. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}/instances/{instancesId}`. |

### `apihub.projects.locations.plugins.instances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this plugin will be created. Format: `projects/{project}/locations/{location}/plugins/{plugin}`. To list plugin instances for multiple plugins, use the - character instead of the plugin ID. |
| `filter` | query | string | no | Optional. An expression that filters the list of plugin instances. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. The comparison operator must be one of: `<`, `>` or `=`. Filters are not case sensitive. The following fields in the `PluginInstances` are eligible for filtering: \* `state` - The state of the Plugin Instance. Allowed comparison operators: `=`. \* `source_project_id` - The source project id of the Plugin Instance. Allowed comparison operators: `=`. A filter function is also supported in the filter string. The filter function is `id(name)`. The `id(name)` function returns the id of the resource name. For example, `id(name) = \"plugin-instance-1\"` is equivalent to `name = \"projects/test-project-id/locations/test-location-id/plugins/plugin-1/instances/plugin-instance-1\"` provided the parent is `projects/test-project-id/locations/test-location-id/plugins/plugin-1`. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `state = ENABLED` - The plugin instance is in enabled state. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of hub plugins to return. The service may return fewer than this value. If unspecified, at most 50 hub plugins will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListPluginInstances` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPluginInstances` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListPluginInstancesResponse`); pass its value as `pageToken`. |

### `apihub.projects.locations.plugins.instances.manageSourceData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the plugin instance for which data needs to be managed. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |

### `apihub.projects.locations.plugins.instances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique name of the plugin instance resource. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}/instances/{instancesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `apihub.projects.locations.plugins.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this plugin will be created. Format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. An expression that filters the list of plugins. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. The comparison operator must be one of: `<`, `>` or `=`. Filters are not case sensitive. The following fields in the `Plugins` are eligible for filtering: \* `plugin_category` - The category of the Plugin. Allowed comparison operators: `=`. Expressions are combined with either `AND` logic operator or `OR` logical operator but not both of them together i.e. only one of the `AND` or `OR` operator can be used throughout the filter string and both the operators cannot be used together. No other logical operators are supported. At most three filter fields are allowed in the filter string and if provided more than that then `INVALID_ARGUMENT` error is returned by the API. Here are a few examples: \* `plugin_category = ON_RAMP` - The plugin is of category on ramp. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of hub plugins to return. The service may return fewer than this value. If unspecified, at most 50 hub plugins will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListPlugins` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListPlugins` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListPluginsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.plugins.styleGuide.getContents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the StyleGuide whose contents need to be retrieved. There is exactly one style guide resource per project per location. The expected format is `projects/{project}/locations/{location}/plugins/{plugin}/styleGuide`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}/styleGuide`. |

### `apihub.projects.locations.plugins.updateStyleGuide` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the style guide. Format: `projects/{project}/locations/{location}/plugins/{plugin}/styleGuide` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/plugins/{pluginsId}/styleGuide`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `apihub.projects.locations.retrieveApiViews` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. The filter expression. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return. Default to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `RetrieveApiViews` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1RetrieveApiViewsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | yes | Required. The view type to return. Values: `API_VIEW_TYPE_UNSPECIFIED`, `MCP_SERVER`, `MCP_TOOL`. |

### `apihub.projects.locations.runtimeProjectAttachments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for the Runtime Project Attachment. Format: `projects/{project}/locations/{location}` |
| `runtimeProjectAttachmentId` | query | string | yes | Required. The ID to use for the Runtime Project Attachment, which will become the final component of the Runtime Project Attachment's name. The ID must be the same as the project ID of the Google cloud project specified in the runtime_project_attachment.runtime_project field. |

### `apihub.projects.locations.runtimeProjectAttachments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Runtime Project Attachment to delete. Format: `projects/{project}/locations/{location}/runtimeProjectAttachments/{runtime_project_attachment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimeProjectAttachments/{runtimeProjectAttachmentsId}`. |

### `apihub.projects.locations.runtimeProjectAttachments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the API resource to retrieve. Format: `projects/{project}/locations/{location}/runtimeProjectAttachments/{runtime_project_attachment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/runtimeProjectAttachments/{runtimeProjectAttachmentsId}`. |

### `apihub.projects.locations.runtimeProjectAttachments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of runtime project attachments. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression that filters the list of RuntimeProjectAttachments. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string. All standard operators as documented at https://google.aip.dev/160 are supported. The following fields in the `RuntimeProjectAttachment` are eligible for filtering: \* `name` - The name of the RuntimeProjectAttachment. \* `create_time` - The time at which the RuntimeProjectAttachment was created. The value should be in the (RFC3339)\[https://tools.ietf.org/html/rfc3339\] format. \* `runtime_project` - The Google cloud project associated with the RuntimeProjectAttachment. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of runtime project attachments to return. The service may return fewer than this value. If unspecified, at most 50 runtime project attachments will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListRuntimeProjectAttachments` call. Provide this to retrieve the subsequent page. When paginating, all other parameters (except page_size) provided to `ListRuntimeProjectAttachments` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApihubV1ListRuntimeProjectAttachmentsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `apihub.projects.locations.searchResources` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The resource name of the location which will be of the type `projects/{project_id}/locations/{location_id}`. This field is used to identify the instance of API-Hub in which resources should be searched. |

### `apihub.projects.locations.servers.configureAndDeployServer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `projects/{project}/locations/{location}` |

## Notes

- Generated from the Discovery document(s) v1 of `apihub` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/apihub.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apihub.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are defined in the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Methods whose description mentions deprecation (this can be about the method itself or about the deprecation status of the resources it handles, such as deprecated images; these methods are not marked `deprecated: true` in Discovery): `apihub.projects.locations.apis.versions.operations.patch`; read the method description above to see which applies and whether it names a replacement.
- Corrected from the Discovery document: the description of `apihub.projects.locations.discoveredApiObservations.discoveredApiOperations.list` is "Lists all the DiscoveredAPIOperations in a given project, location and ApiObservation.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/discoveredApiObservations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `apihub.projects.locations.plugins.instances.list` is "List all the plugins in a given project and location. `-` can be used as wildcard value for {plugin_id}", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/plugins/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `name` in `apihub.projects.locations.externalApis.patch` gives the resource name format `projects/{project}/locations/{location}/externalApi/{externalApi}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/externalApis/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery document (`apihub` v1, revision 20261104) also lists 21 endpoints of the form `https://apihub.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `asia-east1`, `asia-northeast1`, `asia-south1`, `asia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west9`, `me-central1`, `me-central2`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`. The method URLs above use the global host `https://apihub.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://apihub.asia-east1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source inconsistency (the Discovery text above is verbatim): the `name` description of `apihub.projects.locations.runtimeProjectAttachments.get` reads "The name of the API resource to retrieve.", but the format that follows and the path pattern of the method name a Runtime Project Attachment (`runtimeProjectAttachments/{runtime_project_attachment}`), not an API; the `name` description of `runtimeProjectAttachments.delete` reads "The name of the Runtime Project Attachment to delete.".
- Corrected from the source proto: the ID parameters of the `create` methods of API hub (`apiHubInstanceId`, `apiId`, `versionId`, `apiOperationId`, `specId`, `attributeId`, `curationId`, `dependencyId`, `deploymentId`, `externalApiId`, `pluginId`, `pluginInstanceId`) read "valid characters are `/a-z[0-9]-_/`" (`dependencyId`: "`a-z[0-9]-_`") in the Discovery document, which reads as lowercase letters only; the proto comments of these fields read "valid characters are `/[a-z][A-Z][0-9]-_/`" (`dependency_id`: "`[a-z][A-Z][0-9]-_`"), so uppercase letters are in the documented set (`google/cloud/apihub/v1/provisioning_service.proto`, `apihub_service.proto`, `curate_service.proto` and `plugin_service.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/apihub/v1/, commit `97f6460`, retrieved 2026-11-30). The service behavior was not checked.
- Source: https://apihub.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
