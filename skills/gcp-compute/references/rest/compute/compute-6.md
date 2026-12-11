---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API REST API (compute) (part 6/12)

## Signature / Usage

Base URL: `https://compute.googleapis.com/compute/v1`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `compute.networks.listPeeringRoutes`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/global/networks/{network}/listPeeringRoutes`
- Lists the peering routes exchanged over peering connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `ExchangedPeeringRoutesList`

### `compute.networks.patch`

- Versions: v1, preview, beta, alpha
- `PATCH https://compute.googleapis.com/compute/v1/projects/{project}/global/networks/{network}`
- Patches the specified network with the data included in the request. Only routingConfig can be modified.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`Network` (v1)](../../rest-schemas/compute/compute-8.md#network), [`Network` (preview)](../../rest-schemas/compute/compute-8.md#network-preview), [`Network` (beta)](../../rest-schemas/compute/compute-8.md#network-beta), [`Network` (alpha)](../../rest-schemas/compute/compute-8.md#network-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `region` (alpha only); `networkLocationBindings` (preview only); `additionalTags` (v1, alpha only). Send only the fields of the version you call.

### `compute.networks.removePeering`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/global/networks/{network}/removePeering`
- Removes a peering from the specified network.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NetworksRemovePeeringRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.networks.requestRemovePeering`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/global/networks/{network}/requestRemovePeering`
- Requests to remove a peering from the specified network. Applicable only for PeeringConnection with update_strategy=CONSENSUS.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NetworksRequestRemovePeeringRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.networks.switchToCustomMode`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/global/networks/{network}/switchToCustomMode`
- Switches the network mode from auto subnet mode to custom subnet mode.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.networks.testIamPermissions`

- Versions: beta, alpha
- `POST https://compute.googleapis.com/compute/beta/projects/{project}/global/networks/{resource}/testIamPermissions`
- Returns permissions that a caller has on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: `TestPermissionsRequest`; Response: `TestPermissionsResponse`

### `compute.networks.updateNetworkProfile`

- Versions: preview
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/global/networks/{network}/updateNetworkProfile`
- Updates the network profile of the specified network. Currently only the following operations are supported: - Removing a Regionally Bound Network Profile
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NetworksUpdateNetworkProfileRequest`; Response: [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview)

### `compute.networks.updatePeering`

- Versions: v1, preview, beta, alpha
- `PATCH https://compute.googleapis.com/compute/v1/projects/{project}/global/networks/{network}/updatePeering`
- Updates the specified network peering with the data included in the request. You can only modify the NetworkPeering.export_custom_routes field and the NetworkPeering.import_custom_routes field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`NetworksUpdatePeeringRequest`](../../rest-schemas/compute/compute-9.md#networksupdatepeeringrequest) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeGroups.addNodes`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/addNodes`
- Adds specified number of nodes to the node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NodeGroupsAddNodesRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeGroups.aggregatedList`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/aggregated/nodeGroups`
- Retrieves an aggregated list of node groups. Note: use nodeGroups.listNodes for more details about each group. To prevent failure, Google recommends that you set the `returnPartialSuccess` parameter to `true`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeGroupAggregatedList`](../../rest-schemas/compute/compute-9.md#nodegroupaggregatedlist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.nodeGroups.delete`

- Versions: v1, preview, beta, alpha
- `DELETE https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}`
- Deletes the specified NodeGroup resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeGroups.deleteNodes`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/deleteNodes`
- Deletes specified nodes from the node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NodeGroupsDeleteNodesRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeGroups.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}`
- Returns the specified NodeGroup. Get a list of available NodeGroups by making a list() request. Note: the "nodes" field should not be used. Use nodeGroups.listNodes instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeGroup` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#nodegroup), [`NodeGroup` (alpha)](../../rest-schemas/compute/compute-9.md#nodegroup-alpha)

### `compute.nodeGroups.getIamPolicy`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{resource}/getIamPolicy`
- Gets the access control policy for a resource. May be empty if no such policy or resource exists.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `Policy`

### `compute.nodeGroups.insert`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups`
- Creates a NodeGroup resource in the specified project using the data included in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`NodeGroup` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#nodegroup), [`NodeGroup` (alpha)](../../rest-schemas/compute/compute-9.md#nodegroup-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `selfLinkWithId` (alpha only). Send only the fields of the version you call.

### `compute.nodeGroups.list`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups`
- Retrieves a list of node groups available to the specified project. Note: use nodeGroups.listNodes for more details about each group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeGroupList`](../../rest-schemas/compute/compute-9.md#nodegrouplist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.nodeGroups.listNodes`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/listNodes`
- Lists nodes in the node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeGroupsListNodes`](../../rest-schemas/compute/compute-9.md#nodegroupslistnodes) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.nodeGroups.patch`

- Versions: v1, preview, beta, alpha
- `PATCH https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}`
- Updates the specified node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`NodeGroup` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#nodegroup), [`NodeGroup` (alpha)](../../rest-schemas/compute/compute-9.md#nodegroup-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `selfLinkWithId` (alpha only). Send only the fields of the version you call.

### `compute.nodeGroups.performMaintenance`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/performMaintenance`
- Perform maintenance on a subset of nodes in the node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NodeGroupsPerformMaintenanceRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeGroups.setIamPolicy`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{resource}/setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ZoneSetPolicyRequest`; Response: `Policy`

### `compute.nodeGroups.setNodeTemplate`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/setNodeTemplate`
- Updates the node template of the node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NodeGroupsSetNodeTemplateRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeGroups.simulateMaintenanceEvent`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/simulateMaintenanceEvent`
- Simulates maintenance event on specified nodes from the node group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `NodeGroupsSimulateMaintenanceEventRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeGroups.testIamPermissions`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeGroups/{resource}/testIamPermissions`
- Returns permissions that a caller has on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: `TestPermissionsRequest`; Response: `TestPermissionsResponse`

### `compute.nodeTemplates.aggregatedList`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/aggregated/nodeTemplates`
- Retrieves an aggregated list of node templates. To prevent failure, Google recommends that you set the `returnPartialSuccess` parameter to `true`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeTemplateAggregatedList`](../../rest-schemas/compute/compute-9.md#nodetemplateaggregatedlist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.nodeTemplates.delete`

- Versions: v1, preview, beta, alpha
- `DELETE https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/nodeTemplates/{nodeTemplate}`
- Deletes the specified NodeTemplate resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.nodeTemplates.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/nodeTemplates/{nodeTemplate}`
- Returns the specified node template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeTemplate` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#nodetemplate), [`NodeTemplate` (alpha)](../../rest-schemas/compute/compute-9.md#nodetemplate-alpha)

### `compute.nodeTemplates.getIamPolicy`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/nodeTemplates/{resource}/getIamPolicy`
- Gets the access control policy for a resource. May be empty if no such policy or resource exists.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `Policy`

### `compute.nodeTemplates.insert`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/nodeTemplates`
- Creates a NodeTemplate resource in the specified project using the data included in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`NodeTemplate` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#nodetemplate), [`NodeTemplate` (alpha)](../../rest-schemas/compute/compute-9.md#nodetemplate-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `selfLinkWithId` (alpha only). Send only the fields of the version you call.

### `compute.nodeTemplates.list`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/nodeTemplates`
- Retrieves a list of node templates available to the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeTemplateList`](../../rest-schemas/compute/compute-9.md#nodetemplatelist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.nodeTemplates.setIamPolicy`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/nodeTemplates/{resource}/setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `RegionSetPolicyRequest`; Response: `Policy`

### `compute.nodeTemplates.testIamPermissions`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/nodeTemplates/{resource}/testIamPermissions`
- Returns permissions that a caller has on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: `TestPermissionsRequest`; Response: `TestPermissionsResponse`

### `compute.nodeTypes.aggregatedList`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/aggregated/nodeTypes`
- Retrieves an aggregated list of node types. To prevent failure, Google recommends that you set the `returnPartialSuccess` parameter to `true`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeTypeAggregatedList`](../../rest-schemas/compute/compute-9.md#nodetypeaggregatedlist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.nodeTypes.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeTypes/{nodeType}`
- Returns the specified node type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeType` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#nodetype), [`NodeType` (alpha)](../../rest-schemas/compute/compute-9.md#nodetype-alpha)

### `compute.nodeTypes.list`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/zones/{zone}/nodeTypes`
- Retrieves a list of node types available to the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`NodeTypeList`](../../rest-schemas/compute/compute-9.md#nodetypelist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.organizationGlobalVmExtensionPolicies.aggregatedList`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/aggregated/vmExtensionPolicies`
- Retrieves the list of all organization level VM Extension Policy resources available to the specified organization. To prevent failure, it's recommended that you set the `returnPartialSuccess` parameter to `true`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`OrganizationVmExtensionPolicyAggregatedListResponse`](../../rest-schemas/compute/compute-9.md#organizationvmextensionpolicyaggregatedlistresponse) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.organizationGlobalVmExtensionPolicies.delete`

- Versions: preview, alpha
- `POST https://compute.googleapis.com/compute/v1/{+organization}/global/vmExtensionPolicies/{globalVmExtensionPolicy}/delete`
- Purge scoped resources (zonal policies) from an organization level global VM extension policy, and then delete the global VM extension policy. Purge of the scoped resources is a pre-condition of the global VM extension policy deletion. The deletion of the global VM extension policy happens after the purge rollout is done, so it's not a part of the LRO. It's an automatic process that triggers in the backend.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `GlobalVmExtensionPolicyRolloutOperationRolloutInput`; Response: [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationGlobalVmExtensionPolicies.get`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/global/vmExtensionPolicies/{globalVmExtensionPolicy}`
- Gets details of an organization level GlobalVmExtensionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`GlobalVmExtensionPolicy`](../../rest-schemas/compute/compute-4.md#globalvmextensionpolicy) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.organizationGlobalVmExtensionPolicies.getVmExtension`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/global/vmExtensions/{extensionName}`
- Retrieves details of a specific VM extension.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `GlobalVmExtension`

### `compute.organizationGlobalVmExtensionPolicies.insert`

- Versions: preview, alpha
- `POST https://compute.googleapis.com/compute/v1/{+organization}/global/vmExtensionPolicies`
- Creates a new organization level GlobalVmExtensionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`GlobalVmExtensionPolicy`](../../rest-schemas/compute/compute-4.md#globalvmextensionpolicy) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationGlobalVmExtensionPolicies.list`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/global/vmExtensionPolicies`
- Lists organization level GlobalVmExtensionPolicies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`GlobalVmExtensionPolicyList`](../../rest-schemas/compute/compute-4.md#globalvmextensionpolicylist) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.organizationGlobalVmExtensionPolicies.listVmExtensions`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/global/vmExtensions`
- Lists all VM extensions within an organization. This is a read-only API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `GlobalListVmExtensionsResponse`

### `compute.organizationGlobalVmExtensionPolicies.update`

- Versions: preview, alpha
- `PATCH https://compute.googleapis.com/compute/v1/{+organization}/global/vmExtensionPolicies/{globalVmExtensionPolicy}`
- Updates an organization level GlobalVmExtensionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`GlobalVmExtensionPolicy`](../../rest-schemas/compute/compute-4.md#globalvmextensionpolicy) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationRolloutPlans.delete`

- Versions: beta, alpha
- `DELETE https://compute.googleapis.com/compute/beta/{+organization}/global/rolloutPlans/{rolloutPlan}`
- Deletes an OrganizationRolloutPlan.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationRolloutPlans.get`

- Versions: beta, alpha
- `GET https://compute.googleapis.com/compute/beta/{+organization}/global/rolloutPlans/{rolloutPlan}`
- Gets details of a single organization-scoped RolloutPlan.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `RolloutPlan`

### `compute.organizationRolloutPlans.insert`

- Versions: beta, alpha
- `POST https://compute.googleapis.com/compute/beta/{+organization}/global/rolloutPlans`
- Creates a new RolloutPlan in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `RolloutPlan`; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationRolloutPlans.list`

- Versions: beta, alpha
- `GET https://compute.googleapis.com/compute/beta/{+organization}/global/rolloutPlans`
- Lists OrganizationRolloutPlans in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `RolloutPlansListResponse`

### `compute.organizationRollouts.advance`

- Versions: beta, alpha
- `POST https://compute.googleapis.com/compute/beta/{+organization}/global/rollouts/{rollout}/advance`
- Advances a Rollout to the next wave, or completes it if no waves remain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationRollouts.cancel`

- Versions: beta, alpha
- `PATCH https://compute.googleapis.com/compute/beta/{+organization}/global/rollouts/{rollout}`
- Cancels a Rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationRollouts.delete`

- Versions: beta, alpha
- `DELETE https://compute.googleapis.com/compute/beta/{+organization}/global/rollouts/{rollout}`
- Deletes a Rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationRollouts.get`

- Versions: beta, alpha
- `GET https://compute.googleapis.com/compute/beta/{+organization}/global/rollouts/{rollout}`
- Gets details of a single organization-scoped Rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `Rollout`

### `compute.organizationRollouts.list`

- Versions: beta, alpha
- `GET https://compute.googleapis.com/compute/beta/{+organization}/global/rollouts`
- Lists Rollouts in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `OrganizationRolloutsListResponse`

### `compute.organizationRollouts.pause`

- Versions: beta, alpha
- `POST https://compute.googleapis.com/compute/beta/{+organization}/global/rollouts/{rollout}/pause`
- Pauses a Rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationRollouts.resume`

- Versions: beta, alpha
- `POST https://compute.googleapis.com/compute/beta/{+organization}/global/rollouts/{rollout}/resume`
- Resumes a Rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationSecurityPolicies.addAssociation`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/addAssociation`
- Inserts an association for the specified security policy. This has billing implications. Projects in the hierarchy with effective hierarchical security policies will be automatically enrolled into Cloud Armor Enterprise if not already enrolled. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.addAssociation instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SecurityPolicyAssociation`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationSecurityPolicies.addRule`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/addRule`
- Inserts a rule into a security policy. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.addRule instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`SecurityPolicyRule` (v1, preview)](../../rest-schemas/compute/compute-12.md#securitypolicyrule), [`SecurityPolicyRule` (beta)](../../rest-schemas/compute/compute-12.md#securitypolicyrule-beta), [`SecurityPolicyRule` (alpha)](../../rest-schemas/compute/compute-12.md#securitypolicyrule-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `redirectTarget`, `ruleManagedProtectionTier` (alpha only); `direction`, `enableLogging`, `ruleNumber`, `ruleTupleCount`, `targetResources`, `targetServiceAccounts` (beta, alpha only). Send only the fields of the version you call.

### `compute.organizationSecurityPolicies.copyRules`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/copyRules`
- Copies rules to the specified security policy. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.cloneRules instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationSecurityPolicies.delete`

- Versions: v1, preview, beta, alpha
- `DELETE https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}`
- Deletes the specified policy. Use this API to remove Cloud Armor policies. Previously, alpha and beta versions of this API were used to remove firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.delete instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationSecurityPolicies.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}`
- List all of the ordered rules present in a single specified policy. Use this API to read Cloud Armor policies. Previously, alpha and beta versions of this API were used to read firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.get instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`SecurityPolicy` (v1)](../../rest-schemas/compute/compute-12.md#securitypolicy), [`SecurityPolicy` (preview)](../../rest-schemas/compute/compute-12.md#securitypolicy-preview), [`SecurityPolicy` (beta)](../../rest-schemas/compute/compute-12.md#securitypolicy-beta), [`SecurityPolicy` (alpha)](../../rest-schemas/compute/compute-12.md#securitypolicy-alpha)

### `compute.organizationSecurityPolicies.getAssociation`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/getAssociation`
- Gets an association with the specified name. Use this API to read Cloud Armor policies. Previously, alpha and beta versions of this API were used to read firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.getAssociation instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `SecurityPolicyAssociation`

### `compute.organizationSecurityPolicies.getRule`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/getRule`
- Gets a rule at the specified priority. Use this API to read Cloud Armor policies. Previously, alpha and beta versions of this API were used to read firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.getRule instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`SecurityPolicyRule` (v1, preview)](../../rest-schemas/compute/compute-12.md#securitypolicyrule), [`SecurityPolicyRule` (beta)](../../rest-schemas/compute/compute-12.md#securitypolicyrule-beta), [`SecurityPolicyRule` (alpha)](../../rest-schemas/compute/compute-12.md#securitypolicyrule-alpha)

### `compute.organizationSecurityPolicies.insert`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies`
- Creates a new policy in the specified organization using the data included in the request. Use this API to add Cloud Armor policies. Previously, alpha and beta versions of this API were used to add firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.insert instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`SecurityPolicy` (v1)](../../rest-schemas/compute/compute-12.md#securitypolicy), [`SecurityPolicy` (preview)](../../rest-schemas/compute/compute-12.md#securitypolicy-preview), [`SecurityPolicy` (beta)](../../rest-schemas/compute/compute-12.md#securitypolicy-beta), [`SecurityPolicy` (alpha)](../../rest-schemas/compute/compute-12.md#securitypolicy-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `cloudArmorConfig` (alpha only); `params` (preview only); `displayName`, `ruleTupleCount`, `selfLinkWithId` (beta, alpha only). Send only the fields of the version you call.

### `compute.organizationSecurityPolicies.list`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/locations/global/securityPolicies`
- List all the policies that have been configured for the specified organization. Use this API to read Cloud Armor policies. Previously, alpha and beta versions of this API were used to read firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.list instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`SecurityPolicyList` (v1, preview, beta)](../../rest-schemas/compute/compute-12.md#securitypolicylist), [`SecurityPolicyList` (alpha)](../../rest-schemas/compute/compute-12.md#securitypolicylist-alpha)

### `compute.organizationSecurityPolicies.listAssociations`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/listAssociations`
- Lists associations of a specified target, i.e., organization or folder. Use this API to read Cloud Armor policies. Previously, alpha and beta versions of this API were used to read firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.listAssociations instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `OrganizationSecurityPoliciesListAssociationsResponse`

### `compute.organizationSecurityPolicies.listPreconfiguredExpressionSets`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/listPreconfiguredExpressionSets`
- Gets the current list of preconfigured Web Application Firewall (WAF) expressions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `SecurityPoliciesListPreconfiguredExpressionSetsResponse`

### `compute.organizationSecurityPolicies.move`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/move`
- Moves the specified security policy. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.move instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationSecurityPolicies.patch`

- Versions: v1, preview, beta, alpha
- `PATCH https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}`
- Patches the specified policy with the data included in the request. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.patch instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`SecurityPolicy` (v1)](../../rest-schemas/compute/compute-12.md#securitypolicy), [`SecurityPolicy` (preview)](../../rest-schemas/compute/compute-12.md#securitypolicy-preview), [`SecurityPolicy` (beta)](../../rest-schemas/compute/compute-12.md#securitypolicy-beta), [`SecurityPolicy` (alpha)](../../rest-schemas/compute/compute-12.md#securitypolicy-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `cloudArmorConfig` (alpha only); `params` (preview only); `displayName`, `ruleTupleCount`, `selfLinkWithId` (beta, alpha only). Send only the fields of the version you call.

### `compute.organizationSecurityPolicies.patchRule`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/patchRule`
- Patches a rule at the specified priority. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.patchRule instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`SecurityPolicyRule` (v1, preview)](../../rest-schemas/compute/compute-12.md#securitypolicyrule), [`SecurityPolicyRule` (beta)](../../rest-schemas/compute/compute-12.md#securitypolicyrule-beta), [`SecurityPolicyRule` (alpha)](../../rest-schemas/compute/compute-12.md#securitypolicyrule-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `redirectTarget`, `ruleManagedProtectionTier` (alpha only); `direction`, `enableLogging`, `ruleNumber`, `ruleTupleCount`, `targetResources`, `targetServiceAccounts` (beta, alpha only). Send only the fields of the version you call.

### `compute.organizationSecurityPolicies.removeAssociation`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/removeAssociation`
- Removes an association for the specified security policy. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.removeAssociation instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationSecurityPolicies.removeRule`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/locations/global/securityPolicies/{securityPolicy}/removeRule`
- Deletes a rule at the specified priority. Use this API to modify Cloud Armor policies. Previously, alpha and beta versions of this API were used to modify firewall policies. This usage is now disabled for most organizations. Use firewallPolicies.removeRule instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationSnapshotRecycleBinPolicy.get`

- Versions: beta, alpha
- `GET https://compute.googleapis.com/compute/beta/{+organization}/global/snapshotRecycleBinPolicy`
- Returns the specified SnapshotRecycleBinPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `SnapshotRecycleBinPolicy`

### `compute.organizationSnapshotRecycleBinPolicy.patch`

- Versions: beta, alpha
- `PATCH https://compute.googleapis.com/compute/beta/{+organization}/global/snapshotRecycleBinPolicy`
- Patches the SnapshotRecycleBinPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SnapshotRecycleBinPolicy`; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationZoneVmExtensionPolicies.delete`

- Versions: preview, alpha
- `DELETE https://compute.googleapis.com/compute/v1/{+organization}/zones/{zone}/vmExtensionPolicies/{vmExtensionPolicy}`
- Deletes a specified zone VM extension policy within an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationZoneVmExtensionPolicies.get`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/zones/{zone}/vmExtensionPolicies/{vmExtensionPolicy}`
- Retrieves details of a specific zone VM extension policy within an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`VmExtensionPolicy`](../../rest-schemas/compute/compute-14.md#vmextensionpolicy) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.organizationZoneVmExtensionPolicies.getVmExtension`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/zones/{zone}/vmExtensions/{extensionName}`
- Retrieves details of a specific VM extension within an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `VmExtension`

### `compute.organizationZoneVmExtensionPolicies.insert`

- Versions: preview, alpha
- `POST https://compute.googleapis.com/compute/v1/{+organization}/zones/{zone}/vmExtensionPolicies`
- Creates a new zone-level VM extension policy within an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`VmExtensionPolicy`](../../rest-schemas/compute/compute-14.md#vmextensionpolicy) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.organizationZoneVmExtensionPolicies.list`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/zones/{zone}/vmExtensionPolicies`
- Lists all VM extension policies within a specific zone for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`VmExtensionPolicyList`](../../rest-schemas/compute/compute-14.md#vmextensionpolicylist) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.organizationZoneVmExtensionPolicies.listVmExtensions`

- Versions: preview, alpha
- `GET https://compute.googleapis.com/compute/v1/{+organization}/zones/{zone}/vmExtensions`
- Lists all VM extensions within a specific zone for an organization. This is a read-only API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `ListVmExtensionsResponse`

### `compute.organizationZoneVmExtensionPolicies.update`

- Versions: preview, alpha
- `PATCH https://compute.googleapis.com/compute/v1/{+organization}/zones/{zone}/vmExtensionPolicies/{vmExtensionPolicy}`
- Modifies an existing zone VM extension policy within an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`VmExtensionPolicy`](../../rest-schemas/compute/compute-14.md#vmextensionpolicy) (same fields in preview, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.packetMirrorings.aggregatedList`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/aggregated/packetMirrorings`
- Retrieves an aggregated list of packetMirrorings. To prevent failure, Google recommends that you set the `returnPartialSuccess` parameter to `true`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`PacketMirroringAggregatedList`](../../rest-schemas/compute/compute-9.md#packetmirroringaggregatedlist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.packetMirrorings.delete`

- Versions: v1, preview, beta, alpha
- `DELETE https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/packetMirrorings/{packetMirroring}`
- Deletes the specified PacketMirroring resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.packetMirrorings.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/packetMirrorings/{packetMirroring}`
- Returns the specified PacketMirroring resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`PacketMirroring` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#packetmirroring), [`PacketMirroring` (alpha)](../../rest-schemas/compute/compute-9.md#packetmirroring-alpha)

### `compute.packetMirrorings.insert`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/packetMirrorings`
- Creates a PacketMirroring resource in the specified project and region using the data included in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`PacketMirroring` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#packetmirroring), [`PacketMirroring` (alpha)](../../rest-schemas/compute/compute-9.md#packetmirroring-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `selfLinkWithId` (alpha only). Send only the fields of the version you call.

### `compute.packetMirrorings.list`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/packetMirrorings`
- Retrieves a list of PacketMirroring resources available to the specified project and region.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`PacketMirroringList`](../../rest-schemas/compute/compute-9.md#packetmirroringlist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.packetMirrorings.patch`

- Versions: v1, preview, beta, alpha
- `PATCH https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/packetMirrorings/{packetMirroring}`
- Patches the specified PacketMirroring resource with the data included in the request. This method supportsPATCH semantics and usesJSON merge patch format and processing rules.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`PacketMirroring` (v1, preview, beta)](../../rest-schemas/compute/compute-9.md#packetmirroring), [`PacketMirroring` (alpha)](../../rest-schemas/compute/compute-9.md#packetmirroring-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `selfLinkWithId` (alpha only). Send only the fields of the version you call.

### `compute.packetMirrorings.testIamPermissions`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/packetMirrorings/{resource}/testIamPermissions`
- Returns permissions that a caller has on the specified resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: `TestPermissionsRequest`; Response: `TestPermissionsResponse`

### `compute.previewFeatures.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/global/previewFeatures/{previewFeature}`
- Returns the details of the given PreviewFeature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `PreviewFeature`

### `compute.previewFeatures.list`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/global/previewFeatures`
- Returns the details of the given PreviewFeature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: `PreviewFeatureList`

### `compute.previewFeatures.update`

- Versions: v1, preview, beta, alpha
- `PATCH https://compute.googleapis.com/compute/v1/projects/{project}/global/previewFeatures/{previewFeature}`
- Patches the given PreviewFeature. This method is used to enable or disable a PreviewFeature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `PreviewFeature`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projectViews.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/regions/{region}/projectViews`
- Returns the specified global ProjectViews resource, with a regional context. This regional API endpoint reads resource metadata from regional read-only replicas. Because changes are copied to these regional replicas asynchronously, for real-time resource reads or any write operations (creating, updating, or deleting resources), use the global projects.get (https://cloud.google.com/compute/docs/reference/rest/v1/projects/get) endpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`ProjectView`](../../rest-schemas/compute/compute-10.md#projectview) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `compute.projects.disableXpnHost`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/disableXpnHost`
- Disable this project as a shared VPC host project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.disableXpnResource`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/disableXpnResource`
- Disable a service resource (also known as service project) associated with this host project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ProjectsDisableXpnResourceRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.enableXpnHost`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/enableXpnHost`
- Enable this project as a shared VPC host project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.enableXpnResource`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/enableXpnResource`
- Enable service resource (a.k.a service project) for a host project, so that subnets in the host project can be used by instances in the service project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ProjectsEnableXpnResourceRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}`
- Returns the specified Project resource. To decrease latency for this method, you can optionally omit any unneeded information from the response by using a field mask. This practice is especially recommended for unused quota information (the `quotas` field). To exclude one or more fields, set your request's `fields` query parameter to only include the fields you need. For example, to only include the `id` and `selfLink` fields, add the query parameter `?fields=id,selfLink` to your request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`Project` (v1)](../../rest-schemas/compute/compute-9.md#project), [`Project` (preview)](../../rest-schemas/compute/compute-10.md#project-preview), [`Project` (beta, alpha)](../../rest-schemas/compute/compute-9.md#project-beta)

### `compute.projects.getXpnHost`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/getXpnHost`
- Gets the shared VPC host project that this project links to. May be empty if no link exists.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Project` (v1)](../../rest-schemas/compute/compute-9.md#project), [`Project` (preview)](../../rest-schemas/compute/compute-10.md#project-preview), [`Project` (beta, alpha)](../../rest-schemas/compute/compute-9.md#project-beta)

### `compute.projects.getXpnResources`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/getXpnResources`
- Gets service resources (a.k.a service project) associated with this host project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ProjectsGetXpnResources`

### `compute.projects.listXpnHosts`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/listXpnHosts`
- Lists all shared VPC host projects visible to the user in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`ProjectsListXpnHostsRequest` (v1, preview, beta)](../../rest-schemas/compute/compute-10.md#projectslistxpnhostsrequest), [`ProjectsListXpnHostsRequest` (alpha)](../../rest-schemas/compute/compute-10.md#projectslistxpnhostsrequest-alpha); Response: [`XpnHostList`](../../rest-schemas/compute/compute-15.md#xpnhostlist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))
- Request body fields that not every version has (Discovery documents): `returnPartialPage` (alpha only). Send only the fields of the version you call.

### `compute.projects.moveDisk`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/moveDisk`
- Moves a persistent disk from one zone to another. \*Note\*: The moveDisk API will be deprecated on September 29, 2026. Starting September 29, 2025, you can't use the moveDisk API on new projects. To move a disk to a different region or zone, follow the steps in Change the location of a disk (https://cloud.google.com/compute/docs/disks/migrate-to-hyperdisk#migrate-to-hd). Projects that already use the moveDisk API can continue usage until September 29, 2026. Starting November 1, 2025, API responses will include a warning message in the response body about the upcoming deprecation. You can skip the message to continue using the service without interruption.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `DiskMoveRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.moveInstance`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/moveInstance`
- Moves an instance and its attached persistent disks from one zone to another. \*Note\*: Moving VMs or disks by using this method might cause unexpected behavior. For more information, see the known issue. \[Deprecated\] This method is deprecated. See moving instance across zones instead.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `InstanceMoveRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.setCloudArmorTier`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/setCloudArmorTier`
- Sets the Cloud Armor tier of the project. To set ENTERPRISE or above the billing account of the project must be subscribed to Cloud Armor Enterprise. See Subscribing to Cloud Armor Enterprise for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ProjectsSetCloudArmorTierRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.setCommonInstanceMetadata`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/setCommonInstanceMetadata`
- Sets metadata common to all instances within the specified project using the data included in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `Metadata`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.setDefaultNetworkTier`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/setDefaultNetworkTier`
- Sets the default network tier of the project. The default network tier is used when an address/forwardingRule/instance is created without specifying the network tier field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ProjectsSetDefaultNetworkTierRequest`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.setDefaultServiceAccount`

- Versions: alpha
- `POST https://compute.googleapis.com/compute/alpha/projects/{project}/setDefaultServiceAccount`
- Sets the default service account of the project. The default service account is used when a VM instance is created with the service account email address set to "default".
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ProjectsSetDefaultServiceAccountRequest`; Response: [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.setManagedProtectionTier`

- Versions: beta, alpha
- `POST https://compute.googleapis.com/compute/beta/projects/{project}/setManagedProtectionTier`
- Sets the Cloud Armor Managed Protection (CAMP) tier of the project. To set PLUS or above the billing account of the project must be subscribed to Managed Protection Plus. See Subscribing to Managed Protection Plus for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ProjectsSetManagedProtectionTierRequest`; Response: [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.projects.setUsageExportBucket`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/setUsageExportBucket`
- Enables the usage export feature and sets theusage export bucket where reports are stored. If you provide an empty request body using this method, the usage export feature will be disabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/devstorage.full_control`, `https://www.googleapis.com/auth/devstorage.read_only`, `https://www.googleapis.com/auth/devstorage.read_write`
- Request: `UsageExportLocation`; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.publicAdvertisedPrefixes.announce`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/global/publicAdvertisedPrefixes/{publicAdvertisedPrefix}/announce`
- Announces the specified PublicAdvertisedPrefix
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.publicAdvertisedPrefixes.delete`

- Versions: v1, preview, beta, alpha
- `DELETE https://compute.googleapis.com/compute/v1/projects/{project}/global/publicAdvertisedPrefixes/{publicAdvertisedPrefix}`
- Deletes the specified PublicAdvertisedPrefix
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)

### `compute.publicAdvertisedPrefixes.get`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/global/publicAdvertisedPrefixes/{publicAdvertisedPrefix}`
- Returns the specified PublicAdvertisedPrefix resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`PublicAdvertisedPrefix` (v1, preview)](../../rest-schemas/compute/compute-10.md#publicadvertisedprefix), [`PublicAdvertisedPrefix` (beta)](../../rest-schemas/compute/compute-10.md#publicadvertisedprefix-beta), [`PublicAdvertisedPrefix` (alpha)](../../rest-schemas/compute/compute-10.md#publicadvertisedprefix-alpha)

### `compute.publicAdvertisedPrefixes.insert`

- Versions: v1, preview, beta, alpha
- `POST https://compute.googleapis.com/compute/v1/projects/{project}/global/publicAdvertisedPrefixes`
- Creates a PublicAdvertisedPrefix in the specified project using the parameters that are included in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: [`PublicAdvertisedPrefix` (v1, preview)](../../rest-schemas/compute/compute-10.md#publicadvertisedprefix), [`PublicAdvertisedPrefix` (beta)](../../rest-schemas/compute/compute-10.md#publicadvertisedprefix-beta), [`PublicAdvertisedPrefix` (alpha)](../../rest-schemas/compute/compute-10.md#publicadvertisedprefix-alpha); Response: [`Operation` (v1)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (preview)](../../rest-schemas/compute/compute-9.md#operation-preview), [`Operation` (beta)](../../rest-schemas/compute/compute-9.md#operation), [`Operation` (alpha)](../../rest-schemas/compute/compute-9.md#operation-alpha)
- Request body fields that not every version has (Discovery documents): `selfLinkWithId` (alpha only); `networkTier` (beta, alpha only). Send only the fields of the version you call.

### `compute.publicAdvertisedPrefixes.list`

- Versions: v1, preview, beta, alpha
- `GET https://compute.googleapis.com/compute/v1/projects/{project}/global/publicAdvertisedPrefixes`
- Lists the PublicAdvertisedPrefixes for a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`, `https://www.googleapis.com/auth/compute.readonly`
- Request: —; Response: [`PublicAdvertisedPrefixList`](../../rest-schemas/compute/compute-10.md#publicadvertisedprefixlist) (same fields in v1, preview, beta, alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### Example request

Generated from the Discovery entry of `compute.networks.listPeeringRoutes` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /compute/v1/projects/PROJECT/global/networks/NETWORK/listPeeringRoutes HTTP/1.1
Host: compute.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `compute.networks.listPeeringRoutes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `network` | path | string | yes | Name of the network for this request. |
| `direction` | query | string enum | no | The direction of the exchanged routes. Values: `INCOMING`, `OUTGOING`. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `peeringName` | query | string | no | The response will show routes exchanged over the given peering connection. |
| `region` | query | string | no | The region of the request. The response will include all subnet routes, static routes and dynamic routes in the region. |

### `compute.networks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `network` | path | string | yes | Name of the network to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.networks.removePeering` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `network` | path | string | yes | Name of the network resource to remove peering from. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.networks.requestRemovePeering` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `network` | path | string | yes | Name of the network resource to remove peering from. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.networks.switchToCustomMode` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `network` | path | string | yes | Name of the network to be updated. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.networks.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |

### `compute.networks.updateNetworkProfile` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `network` | path | string | yes | Name of the network resource to update the network profile for. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.networks.updatePeering` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `network` | path | string | yes | Name of the network resource which the updated peering is belonging to. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.addNodes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the NodeGroup resource. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.aggregatedList` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `includeAllScopes` | query | boolean | no | Indicates whether every visible scope for each scope type (zone, region, global) should be included in the response. For new resource types added after this field, the flag has no effect as new resource types will always include every visible scope for each scope type in response. For resource types which predate this field, if this flag is omitted or false, only scopes of the scope types where the resource type is expected to be found will be included. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `serviceProjectNumber` | query | string (int64) | no | The Shared VPC service project id or service project number for which aggregated list request is invoked for subnetworks list-usable api. |

### `compute.nodeGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the NodeGroup resource to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.deleteNodes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the NodeGroup resource whose nodes will be deleted. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the node group to return. |

### `compute.nodeGroups.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |
| `optionsRequestedPolicyVersion` | query | integer (int32) | no | Requested IAM Policy version. |

### `compute.nodeGroups.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `initialNodeCount` | query | integer (int32) | yes | Initial count of nodes in the node group. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.nodeGroups.listNodes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the NodeGroup resource whose nodes you want to list. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.nodeGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the NodeGroup resource to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.performMaintenance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the node group scoping this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |

### `compute.nodeGroups.setNodeTemplate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the NodeGroup resource to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.simulateMaintenanceEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeGroup` | path | string | yes | Name of the NodeGroup resource whose nodes will go under maintenance simulation. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeGroups.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |

### `compute.nodeTemplates.aggregatedList` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `includeAllScopes` | query | boolean | no | Indicates whether every visible scope for each scope type (zone, region, global) should be included in the response. For new resource types added after this field, the flag has no effect as new resource types will always include every visible scope for each scope type in response. For resource types which predate this field, if this flag is omitted or false, only scopes of the scope types where the resource type is expected to be found will be included. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `serviceProjectNumber` | query | string (int64) | no | The Shared VPC service project id or service project number for which aggregated list request is invoked for subnetworks list-usable api. |

### `compute.nodeTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `nodeTemplate` | path | string | yes | Name of the NodeTemplate resource to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `nodeTemplate` | path | string | yes | Name of the node template to return. |

### `compute.nodeTemplates.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |
| `optionsRequestedPolicyVersion` | query | integer (int32) | no | Requested IAM Policy version. |

### `compute.nodeTemplates.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.nodeTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.nodeTemplates.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |

### `compute.nodeTemplates.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |

### `compute.nodeTypes.aggregatedList` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `includeAllScopes` | query | boolean | no | Indicates whether every visible scope for each scope type (zone, region, global) should be included in the response. For new resource types added after this field, the flag has no effect as new resource types will always include every visible scope for each scope type in response. For resource types which predate this field, if this flag is omitted or false, only scopes of the scope types where the resource type is expected to be found will be included. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `serviceProjectNumber` | query | string (int64) | no | The Shared VPC service project id or service project number for which aggregated list request is invoked for subnetworks list-usable api. |

### `compute.nodeTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `nodeType` | path | string | yes | Name of the node type to return. |

### `compute.nodeTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `zone` | path | string | yes | The name of the zone for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.organizationGlobalVmExtensionPolicies.aggregatedList` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `includeAllScopes` | query | boolean | no | Indicates whether every visible scope for each scope type (zone, region, global) should be included in the response. For new resource types added after this field, the flag has no effect as new resource types will always include every visible scope for each scope type in response. For resource types which predate this field, if this flag is omitted or false, only scopes of the scope types where the resource type is expected to be found will be included. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `serviceProjectNumber` | query | string (int64) | no | The Shared VPC service project id or service project number for which aggregated list request is invoked for subnetworks list-usable api. |

### `compute.organizationGlobalVmExtensionPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `globalVmExtensionPolicy` | path | string | yes | Name of the global VM extension policy to purge scoped resources for. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationGlobalVmExtensionPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `globalVmExtensionPolicy` | path | string | yes | Name of the GlobalVmExtensionPolicy resource to return. |

### `compute.organizationGlobalVmExtensionPolicies.getVmExtension` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `extensionName` | path | string | yes | Required. Name of the VM extension for this request. |

### `compute.organizationGlobalVmExtensionPolicies.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationGlobalVmExtensionPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.organizationGlobalVmExtensionPolicies.listVmExtensions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.organizationGlobalVmExtensionPolicies.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `globalVmExtensionPolicy` | path | string | yes | Name of the global VM extension policy to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationRolloutPlans.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rolloutPlan` | path | string | yes | Name of the OrganizationRolloutPlan resource to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationRolloutPlans.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rolloutPlan` | path | string | yes | Name of the persistent rollout plan to return. |

### `compute.organizationRolloutPlans.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationRolloutPlans.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `returnPartialSuccess` | query | boolean | no | Opt-in for partial success behavior which provides partial results in case of failure. The default value is false. For example, when partial success behavior is enabled, aggregatedList for a single zone scope either returns all resources in the zone or no resources, with an error code. |

### `compute.organizationRollouts.advance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rollout` | path | string | yes | Required. Name of the Rollout resource to advance. |
| `currentWaveNumber` | query | string (int64) | yes | Required. Wave number of the current wave. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationRollouts.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rollout` | path | string | yes | Name of the Rollout resource to cancel. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `rollback` | query | boolean | no | Optional. If true, then the ongoing rollout must be rolled back. Else, just cancel the rollout without taking any further actions. Note that products must support at least one of these options, however, it does not need to support both. |

### `compute.organizationRollouts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rollout` | path | string | yes | Name of the Rollout resource to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationRollouts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rollout` | path | string | yes | Name of the persistent rollout to return. |

### `compute.organizationRollouts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `returnPartialSuccess` | query | boolean | no | Opt-in for partial success behavior which provides partial results in case of failure. The default value is false. For example, when partial success behavior is enabled, aggregatedList for a single zone scope either returns all resources in the zone or no resources, with an error code. |

### `compute.organizationRollouts.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rollout` | path | string | yes | Required. Name of the Rollout resource to pause. |
| `etag` | query | string | no | The etag of the Rollout. If this is provided, the request will only succeed if the etag matches the current etag of the Rollout. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationRollouts.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Required. Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `rollout` | path | string | yes | Required. Name of the Rollout resource to resume. |
| `etag` | query | string | no | The etag of the Rollout. If this is provided, the request will only succeed if the etag matches the current etag of the Rollout. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.addAssociation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `replaceExistingAssociation` | query | boolean | no | Indicates whether or not to replace it if an association of the attachment already exists. This is false by default, in which case an error will be returned if an association already exists. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.addRule` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.copyRules` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `sourceSecurityPolicy` | query | string | no | The security policy from which to copy rules. |

### `compute.organizationSecurityPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to get. |

### `compute.organizationSecurityPolicies.getAssociation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to which the queried rule belongs. |
| `name` | query | string | no | The name of the association to get from the security policy. |

### `compute.organizationSecurityPolicies.getRule` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to which the queried rule belongs. |
| `priority` | query | integer (int32) | no | The priority of the rule to get from the security policy. |

### `compute.organizationSecurityPolicies.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parentId` | query | string | no | Parent ID for this request. The ID can be either be "folders/\[FOLDER_ID\]" if the parent is a folder or "organizations/\[ORGANIZATION_ID\]" if the parent is an organization. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `parentId` | query | string | no | Parent ID for this request. |

### `compute.organizationSecurityPolicies.listAssociations` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `targetResource` | query | string | no | The target resource to list associations. It is an organization, or a folder. |

### `compute.organizationSecurityPolicies.listPreconfiguredExpressionSets` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `parentId` | query | string | no | Parent ID for this request. |

### `compute.organizationSecurityPolicies.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `parentId` | query | string | no | The new parent of the security policy. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.patchRule` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `priority` | query | integer (int32) | no | The priority of the rule to patch. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.removeAssociation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `name` | query | string | no | Name for the attachment that will be removed. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSecurityPolicies.removeRule` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `securityPolicy` | path | string | yes | Name of the security policy to update. |
| `priority` | query | integer (int32) | no | The priority of the rule to remove from the security policy. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationSnapshotRecycleBinPolicy.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `compute.organizationSnapshotRecycleBinPolicy.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationZoneVmExtensionPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `zone` | path | string | yes | Name of the zone for this request. |
| `vmExtensionPolicy` | path | string | yes | Name of the zone VM extension policy to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationZoneVmExtensionPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `zone` | path | string | yes | Name of the zone for this request. |
| `vmExtensionPolicy` | path | string | yes | Name of the VM extension policy resource to return. |

### `compute.organizationZoneVmExtensionPolicies.getVmExtension` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `zone` | path | string | yes | Name of the zone for this request. |
| `extensionName` | path | string | yes | Required. Name of the VM extension for this request. |

### `compute.organizationZoneVmExtensionPolicies.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `zone` | path | string | yes | Name of the zone for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.organizationZoneVmExtensionPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `zone` | path | string | yes | Name of the zone for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.organizationZoneVmExtensionPolicies.listVmExtensions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `zone` | path | string | yes | Name of the zone for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.organizationZoneVmExtensionPolicies.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `organization` | path | string | yes | Organization ID for this request. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `zone` | path | string | yes | Name of the zone for this request. |
| `vmExtensionPolicy` | path | string | yes | Name of the zone VM extension policy to update. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.packetMirrorings.aggregatedList` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `includeAllScopes` | query | boolean | no | Indicates whether every visible scope for each scope type (zone, region, global) should be included in the response. For new resource types added after this field, the flag has no effect as new resource types will always include every visible scope for each scope type in response. For resource types which predate this field, if this flag is omitted or false, only scopes of the scope types where the resource type is expected to be found will be included. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |
| `serviceProjectNumber` | query | string (int64) | no | The Shared VPC service project id or service project number for which aggregated list request is invoked for subnetworks list-usable api. |

### `compute.packetMirrorings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | Name of the region for this request. |
| `packetMirroring` | path | string | yes | Name of the PacketMirroring resource to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.packetMirrorings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | Name of the region for this request. |
| `packetMirroring` | path | string | yes | Name of the PacketMirroring resource to return. |

### `compute.packetMirrorings.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | Name of the region for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.packetMirrorings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | Name of the region for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.packetMirrorings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | Name of the region for this request. |
| `packetMirroring` | path | string | yes | Name of the PacketMirroring resource to patch. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.packetMirrorings.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `region` | path | string | yes | The name of the region for this request. |
| `resource` | path | string | yes | Name or id of the resource for this request. |

### `compute.previewFeatures.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `previewFeature` | path | string | yes | Name of the PreviewFeature for this request. |

### `compute.previewFeatures.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.previewFeatures.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `previewFeature` | path | string | yes | Name of the PreviewFeature for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projectViews.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. Project ID for this request. This is part of the URL path. |
| `region` | path | string | yes | Required. Name of the region for this request. This is part of the URL path. |

### `compute.projects.disableXpnHost` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.disableXpnResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.enableXpnHost` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.enableXpnResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |

### `compute.projects.getXpnHost` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |

### `compute.projects.getXpnResources` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.projects.listXpnHosts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

### `compute.projects.moveDisk` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.moveInstance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.setCloudArmorTier` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.setCommonInstanceMetadata` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.setDefaultNetworkTier` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.setDefaultServiceAccount` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.setManagedProtectionTier` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.projects.setUsageExportBucket` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.publicAdvertisedPrefixes.announce` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `publicAdvertisedPrefix` | path | string | yes | The name of the public advertised prefix. It should comply with RFC1035. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.publicAdvertisedPrefixes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `publicAdvertisedPrefix` | path | string | yes | Name of the PublicAdvertisedPrefix resource to delete. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.publicAdvertisedPrefixes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `publicAdvertisedPrefix` | path | string | yes | Name of the PublicAdvertisedPrefix resource to return. |

### `compute.publicAdvertisedPrefixes.insert` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `compute.publicAdvertisedPrefixes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Project ID for this request. |
| `filter` | query | string | no | A filter expression that filters resources listed in the response. Most Compute resources support two types of filter expressions: expressions that support regular expressions and expressions that follow API improvement proposal AIP-160. These two types of filter expressions cannot be mixed in one request. If you want to use AIP-160, your expression must specify the field name, an operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The operator must be either `=`, `!=`, `>`, `<`, `<=`, `>=` or `:`. For example, if you are filtering Compute Engine instances, you can exclude instances named `example-instance` by specifying `name != example-instance`. The `:*` comparison can be used to test whether a key has been defined. For example, to find all objects with `owner` label use: labels.owner:\* You can also filter nested fields. For example, you could specify `scheduling.automaticRestart = false` to include instances only if they are not scheduled for automatic restarts. You can use filtering on nested fields to filter based onresource labels. To filter on multiple expressions, provide each separate expression within parentheses. For example: (scheduling.automaticRestart = true) (cpuPlatform = "Intel Skylake") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (cpuPlatform = "Intel Skylake") OR (cpuPlatform = "Intel Broadwell") AND (scheduling.automaticRestart = true) If you want to use a regular expression, use the `eq` (equal) or `ne` (not equal) operator against a single un-parenthesized expression with or without quotes or against multiple parenthesized expressions. Examples: `fieldname eq unquoted literal` `fieldname eq 'single quoted literal'` `fieldname eq "double quoted literal"` `(fieldname1 eq literal) (fieldname2 ne "literal")` The literal value is interpreted as a regular expression using GoogleRE2 library syntax. The literal value must match the entire field. For example, to filter for instances that do not end with name "instance", you would use `name ne .*instance`. You cannot combine constraints on multiple fields using regular expressions. |
| `maxResults` | query | integer (uint32) | no | The maximum number of results per page that should be returned. If the number of available results is larger than `maxResults`, Compute Engine returns a `nextPageToken` that can be used to get the next page of results in subsequent list requests. Acceptable values are `0` to `500`, inclusive. (Default: `500`) |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, results are returned in alphanumerical order based on the resource name. You can also sort results in descending order based on the creation timestamp using `orderBy="creationTimestamp desc"`. This sorts results based on the `creationTimestamp` field in reverse chronological order (newest result first). Use this to sort resources like operations so that the newest operation is returned first. Currently, only sorting by `name` or `creationTimestamp desc` is supported. |
| `pageToken` | query | string | no | Specifies a page token to use. Set `pageToken` to the `nextPageToken` returned by a previous list request to get the next page of results. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261026) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/compute.alpha.json). Resources on this page: networks, nodeGroups, nodeTemplates, nodeTypes, organizationGlobalVmExtensionPolicies, organizationRolloutPlans, organizationRollouts, organizationSecurityPolicies, organizationSnapshotRecycleBinPolicy, organizationZoneVmExtensionPolicies, packetMirrorings, previewFeatures, projectViews, projects, publicAdvertisedPrefixes.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/compute/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `compute.projects.moveDisk`, `compute.projects.moveInstance`. Avoid them in new code.
- Regional endpoints: the Discovery documents (`compute` v1 revision 20261106, preview revision 20261106, beta revision 20261106, alpha revision 20261026) each list 43 endpoints of the form `https://compute.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://compute.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://compute.africa-south1.rep.googleapis.com/`) and keep the path.
- Methods whose `Versions` line starts with `preview` are not in the `v1` or `beta` Discovery documents; their URL comes from the `compute` `preview` Discovery document, whose base URL is `https://compute.googleapis.com/compute/v1/` (`servicePath: compute/v1/`, revision 20261106), so the `/compute/v1/` path is the one that document gives. It does not mean the method is in the `v1` API version. For the `alpha` version, the base URL is `https://compute.googleapis.com/compute/alpha/`.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
