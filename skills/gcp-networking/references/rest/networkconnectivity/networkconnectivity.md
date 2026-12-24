---
source:
  - https://networkconnectivity.googleapis.com/$discovery/rest?version=v1
  - https://networkconnectivity.googleapis.com/$discovery/rest?version=v1alpha1
---

# Network Connectivity API REST API (networkconnectivity)

## Signature / Usage

Base URL: `https://networkconnectivity.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `networkconnectivity.projects.locations.automatedDnsRecords.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/automatedDnsRecords`
- Creates a new AutomatedDnsRecord in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AutomatedDnsRecord`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.automatedDnsRecords.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single AutomatedDnsRecord.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.automatedDnsRecords.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single AutomatedDnsRecord.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AutomatedDnsRecord`

### `networkconnectivity.projects.locations.automatedDnsRecords.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/automatedDnsRecords`
- Lists AutomatedDnsRecords in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAutomatedDnsRecordsResponse`

### `networkconnectivity.projects.locations.checkConsumerConfig`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+location}:checkConsumerConfig`
- CheckConsumerConfig validates the consumer network and project for potential PSC connection creation. This method performs several checks, including: - Validating the existence and permissions of the service class. - Ensuring the consumer network exists and is accessible. - Verifying XPN relationships if applicable. - Checking for compatible IP versions between the consumer network and the requested version. This method performs a dynamic IAM check for the `networkconnectivity.serviceClasses.use` permission on the service class resource in the Prepare phase.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CheckConsumerConfigRequest`; Response: `CheckConsumerConfigResponse`

### `networkconnectivity.projects.locations.get`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `networkconnectivity.projects.locations.global.hubs.acceptSpoke`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+name}:acceptSpoke`
- Accepts a proposal to attach a Network Connectivity Center spoke to a hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AcceptHubSpokeRequest`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.hubs.acceptSpokeUpdate`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+name}:acceptSpokeUpdate`
- Accepts a proposal to update a Network Connectivity Center spoke in a hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AcceptSpokeUpdateRequest`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.hubs.create`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/hubs`
- Creates a new Network Connectivity Center hub in the parent `projects/{projectsId}/locations/global`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Hub` (v1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#hub), [`Hub` (v1alpha1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#hub-v1alpha1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `exportPsc`, `exportPscConfig`, `policyMode`, `presetTopology` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `routeTables`, `routingVpcs`, `spokeSummary` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body); `spokes` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send it in a request body).

### `networkconnectivity.projects.locations.global.hubs.delete`

- Versions: v1, v1alpha1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a Network Connectivity Center hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.hubs.get`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details about a Network Connectivity Center hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Hub` (v1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#hub), [`Hub` (v1alpha1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#hub-v1alpha1)

### `networkconnectivity.projects.locations.global.hubs.getIamPolicy`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkconnectivity.projects.locations.global.hubs.groups.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details about a Network Connectivity Center group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Group`

### `networkconnectivity.projects.locations.global.hubs.groups.getIamPolicy`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkconnectivity.projects.locations.global.hubs.groups.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/groups`
- Lists groups in a given hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGroupsResponse`

### `networkconnectivity.projects.locations.global.hubs.groups.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the parameters of a Network Connectivity Center group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Group`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.hubs.groups.setIamPolicy`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkconnectivity.projects.locations.global.hubs.groups.testIamPermissions`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkconnectivity.projects.locations.global.hubs.list`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/hubs`
- Lists the Network Connectivity Center hubs associated with a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListHubsResponse`](../../rest-schemas/networkconnectivity/networkconnectivity.md#listhubsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkconnectivity.projects.locations.global.hubs.listSpokes`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}:listSpokes`
- Lists the Network Connectivity Center spokes associated with a specified hub and location. The list includes both spokes that are attached to the hub and spokes that have been proposed but not yet accepted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListHubSpokesResponse`

### `networkconnectivity.projects.locations.global.hubs.patch`

- Versions: v1, v1alpha1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the description and/or labels of a Network Connectivity Center hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Hub` (v1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#hub), [`Hub` (v1alpha1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#hub-v1alpha1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `exportPsc`, `exportPscConfig`, `policyMode`, `presetTopology` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `routeTables`, `routingVpcs`, `spokeSummary` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body); `spokes` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send it in a request body).

### `networkconnectivity.projects.locations.global.hubs.queryStatus`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}:queryStatus`
- Query the Private Service Connect propagation status of a Network Connectivity Center hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryHubStatusResponse`

### `networkconnectivity.projects.locations.global.hubs.rejectSpoke`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+name}:rejectSpoke`
- Rejects a Network Connectivity Center spoke from being attached to a hub. If the spoke was previously in the `ACTIVE` state, it transitions to the `INACTIVE` state and is no longer able to connect to other spokes that are attached to the hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RejectHubSpokeRequest`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.hubs.rejectSpokeUpdate`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+name}:rejectSpokeUpdate`
- Rejects a proposal to update a Network Connectivity Center spoke in a hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RejectSpokeUpdateRequest`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.hubs.routeTables.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details about a Network Connectivity Center route table.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RouteTable`

### `networkconnectivity.projects.locations.global.hubs.routeTables.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/routeTables`
- Lists route tables in a given hub.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRouteTablesResponse`

### `networkconnectivity.projects.locations.global.hubs.routeTables.routes.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details about the specified route.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Route`

### `networkconnectivity.projects.locations.global.hubs.routeTables.routes.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/routes`
- Lists routes in a given route table.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRoutesResponse`

### `networkconnectivity.projects.locations.global.hubs.setIamPolicy`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkconnectivity.projects.locations.global.hubs.testIamPermissions`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkconnectivity.projects.locations.global.policyBasedRoutes.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/policyBasedRoutes`
- Creates a new policy-based route in the parent `projects/{projectsId}/locations/global`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PolicyBasedRoute`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.policyBasedRoutes.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single policy-based route.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.global.policyBasedRoutes.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single policy-based route.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PolicyBasedRoute`

### `networkconnectivity.projects.locations.global.policyBasedRoutes.getIamPolicy`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkconnectivity.projects.locations.global.policyBasedRoutes.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/policyBasedRoutes`
- Lists policy-based routes in the parent `projects/{projectsId}/locations/global`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPolicyBasedRoutesResponse`

### `networkconnectivity.projects.locations.global.policyBasedRoutes.setIamPolicy`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkconnectivity.projects.locations.global.policyBasedRoutes.testIamPermissions`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkconnectivity.projects.locations.internalRanges.create`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/internalRanges`
- Creates a new internal range in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InternalRange`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.internalRanges.delete`

- Versions: v1, v1alpha1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single internal range.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.internalRanges.get`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single internal range.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `InternalRange`

### `networkconnectivity.projects.locations.internalRanges.getIamPolicy`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkconnectivity.projects.locations.internalRanges.list`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/internalRanges`
- Lists internal ranges in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInternalRangesResponse`

### `networkconnectivity.projects.locations.internalRanges.patch`

- Versions: v1, v1alpha1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the parameters of a single internal range.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `InternalRange`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.internalRanges.setIamPolicy`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkconnectivity.projects.locations.internalRanges.testIamPermissions`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkconnectivity.projects.locations.list`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/multicloudDataTransferConfigs`
- Creates a `MulticloudDataTransferConfig` resource in a specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MulticloudDataTransferConfig`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a `MulticloudDataTransferConfig` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/destinations`
- Creates a `Destination` resource in the parent `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Destination`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a `Destination` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets the details of a `Destination` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Destination`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/destinations`
- Lists the `Destination` resources in the parent `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDestinationsResponse`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates a `Destination` resource in a specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Destination`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets the details of a `MulticloudDataTransferConfig` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MulticloudDataTransferConfig`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/multicloudDataTransferConfigs`
- Lists the `MulticloudDataTransferConfig` resources in a specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMulticloudDataTransferConfigsResponse`

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates a `MulticloudDataTransferConfig` resource in a specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MulticloudDataTransferConfig`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.multicloudDataTransferSupportedServices.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets the details of a service that is supported for Data Transfer Essentials.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MulticloudDataTransferSupportedService`

### `networkconnectivity.projects.locations.multicloudDataTransferSupportedServices.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/multicloudDataTransferSupportedServices`
- Lists the services in the project for a region that are supported for Data Transfer Essentials.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMulticloudDataTransferSupportedServicesResponse`

### `networkconnectivity.projects.locations.operations.cancel`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `Empty`

### `networkconnectivity.projects.locations.operations.delete`

- Versions: v1, v1alpha1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `networkconnectivity.projects.locations.operations.get`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.operations.list`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/pscAuthorizationPolicies`
- Creates a new PscAuthorizationPolicy in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PscAuthorizationPolicy`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single PscAuthorizationPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single PscAuthorizationPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PscAuthorizationPolicy`

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/pscAuthorizationPolicies`
- Lists PscAuthorizationPolicies in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPscAuthorizationPoliciesResponse`

### `networkconnectivity.projects.locations.regionalEndpoints.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/regionalEndpoints`
- Creates a new RegionalEndpoint in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RegionalEndpoint`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.regionalEndpoints.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single RegionalEndpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.regionalEndpoints.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single RegionalEndpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RegionalEndpoint`

### `networkconnectivity.projects.locations.regionalEndpoints.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/regionalEndpoints`
- Lists RegionalEndpoints in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRegionalEndpointsResponse`

### `networkconnectivity.projects.locations.remoteTransportProfiles.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single RemoteTransportProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RemoteTransportProfile`

### `networkconnectivity.projects.locations.remoteTransportProfiles.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/remoteTransportProfiles`
- Lists RemoteTransportProfiles in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRemoteTransportProfilesResponse`

### `networkconnectivity.projects.locations.serviceClasses.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single ServiceClass.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceClasses.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single ServiceClass.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServiceClass`

### `networkconnectivity.projects.locations.serviceClasses.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/serviceClasses`
- Lists ServiceClasses in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceClassesResponse`

### `networkconnectivity.projects.locations.serviceClasses.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the parameters of a single ServiceClass.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceClass`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionMaps.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/serviceConnectionMaps`
- Creates a new ServiceConnectionMap in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceConnectionMap`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionMaps.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single ServiceConnectionMap.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionMaps.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single ServiceConnectionMap.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServiceConnectionMap`

### `networkconnectivity.projects.locations.serviceConnectionMaps.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/serviceConnectionMaps`
- Lists ServiceConnectionMaps in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceConnectionMapsResponse`

### `networkconnectivity.projects.locations.serviceConnectionMaps.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the parameters of a single ServiceConnectionMap.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceConnectionMap`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionPolicies.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/serviceConnectionPolicies`
- Creates a new ServiceConnectionPolicy in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceConnectionPolicy`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionPolicies.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single ServiceConnectionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionPolicies.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single ServiceConnectionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServiceConnectionPolicy`

### `networkconnectivity.projects.locations.serviceConnectionPolicies.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/serviceConnectionPolicies`
- Lists ServiceConnectionPolicies in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceConnectionPoliciesResponse`

### `networkconnectivity.projects.locations.serviceConnectionPolicies.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the parameters of a single ServiceConnectionPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceConnectionPolicy`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionTokens.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/serviceConnectionTokens`
- Creates a new ServiceConnectionToken in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceConnectionToken`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionTokens.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single ServiceConnectionToken.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.serviceConnectionTokens.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single ServiceConnectionToken.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServiceConnectionToken`

### `networkconnectivity.projects.locations.serviceConnectionTokens.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/serviceConnectionTokens`
- Lists ServiceConnectionTokens in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceConnectionTokensResponse`

### `networkconnectivity.projects.locations.spokes.create`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/spokes`
- Creates a Network Connectivity Center spoke.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Spoke` (v1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#spoke), [`Spoke` (v1alpha1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#spoke-v1alpha1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `etag`, `gateway`, `group`, `linkedProducerVpcNetwork`, `linkedVpcNetwork` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `fieldPathsPendingUpdate`, `reasons`, `spokeType` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `networkconnectivity.projects.locations.spokes.delete`

- Versions: v1, v1alpha1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a Network Connectivity Center spoke.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/gatewayAdvertisedRoutes`
- Create a GatewayAdvertisedRoute
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GatewayAdvertisedRoute`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Delete a GatewayAdvertisedRoute
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Get a GatewayAdvertisedRoute
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GatewayAdvertisedRoute`

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/gatewayAdvertisedRoutes`
- List GatewayAdvertisedRoutes
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGatewayAdvertisedRoutesResponse`

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Update a GatewayAdvertisedRoute
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GatewayAdvertisedRoute`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.spokes.get`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details about a Network Connectivity Center spoke.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Spoke` (v1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#spoke), [`Spoke` (v1alpha1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#spoke-v1alpha1)

### `networkconnectivity.projects.locations.spokes.getIamPolicy`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkconnectivity.projects.locations.spokes.list`

- Versions: v1, v1alpha1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/spokes`
- Lists the Network Connectivity Center spokes in a specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSpokesResponse`](../../rest-schemas/networkconnectivity/networkconnectivity.md#listspokesresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkconnectivity.projects.locations.spokes.patch`

- Versions: v1, v1alpha1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the parameters of a Network Connectivity Center spoke.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Spoke` (v1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#spoke), [`Spoke` (v1alpha1)](../../rest-schemas/networkconnectivity/networkconnectivity.md#spoke-v1alpha1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `etag`, `gateway`, `group`, `linkedProducerVpcNetwork`, `linkedVpcNetwork` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `fieldPathsPendingUpdate`, `reasons`, `spokeType` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `networkconnectivity.projects.locations.spokes.setIamPolicy`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkconnectivity.projects.locations.spokes.testIamPermissions`

- Versions: v1, v1alpha1
- `POST https://networkconnectivity.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkconnectivity.projects.locations.transports.create`

- Versions: v1
- `POST https://networkconnectivity.googleapis.com/v1/{+parent}/transports`
- Creates a new Transport in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Transport`; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.transports.delete`

- Versions: v1
- `DELETE https://networkconnectivity.googleapis.com/v1/{+name}`
- Deletes a single Transport.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `networkconnectivity.projects.locations.transports.get`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+name}`
- Gets details of a single Transport.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Transport`

### `networkconnectivity.projects.locations.transports.list`

- Versions: v1
- `GET https://networkconnectivity.googleapis.com/v1/{+parent}/transports`
- Lists Transports in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTransportsResponse`

### `networkconnectivity.projects.locations.transports.patch`

- Versions: v1
- `PATCH https://networkconnectivity.googleapis.com/v1/{+name}`
- Updates the parameters of a single Transport.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Transport`; Response: `GoogleLongrunningOperation`

### Example request

Generated from the Discovery entry of `networkconnectivity.projects.locations.automatedDnsRecords.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/automatedDnsRecords/AUTOMATED_DNS_RECORD HTTP/1.1
Host: networkconnectivity.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `networkconnectivity.projects.locations.automatedDnsRecords.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the AutomatedDnsRecord. ex. projects/123/locations/us-east1 |
| `automatedDnsRecordId` | query | string | no | Optional. Resource ID (i.e. 'foo' in '\[...\]/projects/p/locations/l/automatedDnsRecords/foo') See https://google.aip.dev/122#resource-id-segments Unique per location. If one is not provided, one will be generated. |
| `insertMode` | query | string enum | no | Optional. The insert mode when creating AutomatedDnsRecord. Values: `INSERT_MODE_UNSPECIFIED`, `FAIL_IF_EXISTS`, `OVERWRITE`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.automatedDnsRecords.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AutomatedDnsRecord to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/automatedDnsRecords/{automatedDnsRecordsId}`. |
| `deleteMode` | query | string enum | no | Optional. Delete mode when deleting AutomatedDnsRecord. If set to DEPROGRAM, the record will be deprogrammed in Cloud DNS. If set to SKIP_DEPROGRAMMING, the record will not be deprogrammed in Cloud DNS. Values: `DELETE_MODE_UNSPECIFIED`, `DEPROGRAM`, `SKIP_DEPROGRAMMING`. |
| `etag` | query | string | no | Optional. The etag is computed by the server, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.automatedDnsRecords.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AutomatedDnsRecord to get. Format: projects/{project}/locations/{location}/automatedDnsRecords/{automated_dns_record}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/automatedDnsRecords/{automatedDnsRecordsId}`. |

### `networkconnectivity.projects.locations.automatedDnsRecords.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. ex. projects/123/locations/us-east1 |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListAutomatedDnsRecordsResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.checkConsumerConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location resource path. Example: - projects/{project}/locations/{location} |

### `networkconnectivity.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `networkconnectivity.projects.locations.global.hubs.acceptSpoke` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub into which to accept the spoke. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |

### `networkconnectivity.projects.locations.global.hubs.acceptSpokeUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub to accept spoke update. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |

### `networkconnectivity.projects.locations.global.hubs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `hubId` | query | string | yes | Required. A unique identifier for the hub. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.global.hubs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.global.hubs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |

### `networkconnectivity.projects.locations.global.hubs.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkconnectivity.projects.locations.global.hubs.groups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the route table resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/groups/{groupsId}`. |

### `networkconnectivity.projects.locations.global.hubs.groups.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/groups/{groupsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkconnectivity.projects.locations.global.hubs.groups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |
| `filter` | query | string | no | An expression that filters the list of results. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return per page. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListGroupsResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.global.hubs.groups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The name of the group. Group names must be unique. They use the following form: `projects/{project_number}/locations/global/hubs/{hub}/groups/{group_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/groups/{groupsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. In the case of an update to an existing group, field mask is used to specify the fields to be overwritten. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not provide a mask, then all fields are overwritten. |

### `networkconnectivity.projects.locations.global.hubs.groups.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/groups/{groupsId}`. |

### `networkconnectivity.projects.locations.global.hubs.groups.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/groups/{groupsId}`. |

### `networkconnectivity.projects.locations.global.hubs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `filter` | query | string | no | An expression that filters the list of results. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page to return. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListHubsResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.global.hubs.listSpokes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |
| `filter` | query | string | no | An expression that filters the list of results. |
| `orderBy` | query | string | no | Sort the results by name or create_time. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return per page. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListHubSpokesResponse`); pass its value as `pageToken`. |
| `spokeLocations` | query | repeated string | no | A list of locations. Specify one of the following: `[global]`, a single region (for example, `[us-central1]`), or a combination of values (for example, `[global, us-central1, us-west1]`). If the spoke_locations field is populated, the list of results includes only spokes in the specified location. If the spoke_locations field is not populated, the list of results includes spokes in all locations. |
| `view` | query | string enum | no | The view of the spoke to return. The view that you use determines which spoke fields are included in the response. Values: `SPOKE_VIEW_UNSPECIFIED`, `BASIC`, `DETAILED`. |

### `networkconnectivity.projects.locations.global.hubs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The name of the hub. Hub names must be unique. They use the following form: `projects/{project_number}/locations/global/hubs/{hub_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. In the case of an update to an existing hub, field mask is used to specify the fields to be overwritten. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not provide a mask, then all fields are overwritten. |

### `networkconnectivity.projects.locations.global.hubs.queryStatus` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |
| `filter` | query | string | no | Optional. An expression that filters the list of results. The filter can be used to filter the results by the following fields: \* `psc_propagation_status.source_spoke` \* `psc_propagation_status.source_group` \* `psc_propagation_status.source_forwarding_rule` \* `psc_propagation_status.target_spoke` \* `psc_propagation_status.target_group` \* `psc_propagation_status.code` \* `psc_propagation_status.message` |
| `groupBy` | query | string | no | Optional. Aggregate the results by the specified fields. A comma-separated list of any of these fields: \* `psc_propagation_status.source_spoke` \* `psc_propagation_status.source_group` \* `psc_propagation_status.source_forwarding_rule` \* `psc_propagation_status.target_spoke` \* `psc_propagation_status.target_group` \* `psc_propagation_status.code` |
| `orderBy` | query | string | no | Optional. Sort the results in ascending order by the specified fields. A comma-separated list of any of these fields: \* `psc_propagation_status.source_spoke` \* `psc_propagation_status.source_group` \* `psc_propagation_status.source_forwarding_rule` \* `psc_propagation_status.target_spoke` \* `psc_propagation_status.target_group` \* `psc_propagation_status.code` If `group_by` is set, the value of the `order_by` field must be the same as or a subset of the `group_by` field. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return per page. |
| `pageToken` | query | string | no | Optional. The page token. In the REST JSON response the field is `nextPageToken` (`QueryHubStatusResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.global.hubs.rejectSpoke` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub from which to reject the spoke. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |

### `networkconnectivity.projects.locations.global.hubs.rejectSpokeUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the hub to reject spoke update. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |

### `networkconnectivity.projects.locations.global.hubs.routeTables.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the route table resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/routeTables/{routeTablesId}`. |

### `networkconnectivity.projects.locations.global.hubs.routeTables.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |
| `filter` | query | string | no | An expression that filters the list of results. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return per page. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListRouteTablesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.global.hubs.routeTables.routes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the route resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/routeTables/{routeTablesId}/routes/{routesId}`. |

### `networkconnectivity.projects.locations.global.hubs.routeTables.routes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}/routeTables/{routeTablesId}`. |
| `filter` | query | string | no | An expression that filters the list of results. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return per page. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListRoutesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.global.hubs.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |

### `networkconnectivity.projects.locations.global.hubs.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/hubs/{hubsId}`. |

### `networkconnectivity.projects.locations.global.policyBasedRoutes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the PolicyBasedRoute. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `policyBasedRouteId` | query | string | yes | Required. Unique id for the policy-based route to create. Provided by the client when the resource is created. The name must comply with https://google.aip.dev/122#resource-id-segments. Specifically, the name must be 1-63 characters long and match the regular expression \[a-z\](\[a-z0-9-\]\*\[a-z0-9\])?. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.global.policyBasedRoutes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the policy-based route resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyBasedRoutes/{policyBasedRoutesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.global.policyBasedRoutes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the PolicyBasedRoute resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyBasedRoutes/{policyBasedRoutesId}`. |

### `networkconnectivity.projects.locations.global.policyBasedRoutes.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyBasedRoutes/{policyBasedRoutesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkconnectivity.projects.locations.global.policyBasedRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListPolicyBasedRoutesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.global.policyBasedRoutes.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyBasedRoutes/{policyBasedRoutesId}`. |

### `networkconnectivity.projects.locations.global.policyBasedRoutes.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyBasedRoutes/{policyBasedRoutesId}`. |

### `networkconnectivity.projects.locations.internalRanges.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the internal range. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `internalRangeId` | query | string | no | Optional. Resource ID (i.e. 'foo' in '\[...\]/projects/p/locations/l/internalRanges/foo') See https://google.aip.dev/122#resource-id-segments Unique per location. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.internalRanges.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the internal range to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/internalRanges/{internalRangesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.internalRanges.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the InternalRange to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/internalRanges/{internalRangesId}`. |

### `networkconnectivity.projects.locations.internalRanges.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/internalRanges/{internalRangesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkconnectivity.projects.locations.internalRanges.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListInternalRangesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.internalRanges.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of an internal range. Format: projects/{project}/locations/{location}/internalRanges/{internal_range} See: https://google.aip.dev/122#fields-representing-resource-names. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/internalRanges/{internalRangesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the InternalRange resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkconnectivity.projects.locations.internalRanges.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/internalRanges/{internalRangesId}`. |

### `networkconnectivity.projects.locations.internalRanges.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/internalRanges/{internalRangesId}`. |

### `networkconnectivity.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `multicloudDataTransferConfigId` | query | string | yes | Required. The ID to use for the `MulticloudDataTransferConfig` resource, which becomes the final component of the `MulticloudDataTransferConfig` resource name. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server waits for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, can ignore the second request. This prevents clients from accidentally creating duplicate `MulticloudDataTransferConfig` resources. The request ID must be a valid UUID with the exception that zero UUID (00000000-0000-0000-0000-000000000000) isn't supported. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `MulticloudDataTransferConfig` resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}`. |
| `etag` | query | string | no | Optional. The etag is computed by the server, and might be sent with update and delete requests so that the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server waits for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, can ignore the second request. This prevents clients from accidentally creating duplicate `MulticloudDataTransferConfig` resources. The request ID must be a valid UUID with the exception that zero UUID (00000000-0000-0000-0000-000000000000) isn't supported. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}`. |
| `destinationId` | query | string | yes | Required. The ID to use for the `Destination` resource, which becomes the final component of the `Destination` resource name. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server waits for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, can ignore the second request. This prevents clients from accidentally creating duplicate `Destination` resources. The request ID must be a valid UUID with the exception that zero UUID (00000000-0000-0000-0000-000000000000) isn't supported. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `Destination` resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}/destinations/{destinationsId}`. |
| `etag` | query | string | no | Optional. The etag is computed by the server, and might be sent with update and delete requests so that the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server waits for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, can ignore the second request. The request ID must be a valid UUID with the exception that zero UUID (00000000-0000-0000-0000-000000000000) isn't supported. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `Destination` resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}/destinations/{destinationsId}`. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}`. |
| `filter` | query | string | no | Optional. An expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Optional. The sort order of the results. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results listed per page. |
| `pageToken` | query | string | no | Optional. The page token. In the REST JSON response the field is `nextPageToken` (`ListDestinationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If `true`, allow partial responses for multi-regional aggregated list requests. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the `Destination` resource. Format: `projects/{project}/locations/{location}/multicloudDataTransferConfigs/{multicloud_data_transfer_config}/destinations/{destination}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}/destinations/{destinationsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server waits for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, can ignore the second request. The request ID must be a valid UUID with the exception that zero UUID (00000000-0000-0000-0000-000000000000) isn't supported. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. `FieldMask is used to specify the fields to be overwritten in the `Destination` resource by the update. The fields specified in `update_mask\` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If you don't specify a mask, all fields are overwritten. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `MulticloudDataTransferConfig` resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}`. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. An expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Optional. The sort order of the results. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results listed per page. |
| `pageToken` | query | string | no | Optional. The page token. In the REST JSON response the field is `nextPageToken` (`ListMulticloudDataTransferConfigsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If `true`, allows partial responses for multi-regional aggregated list requests. |

### `networkconnectivity.projects.locations.multicloudDataTransferConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the `MulticloudDataTransferConfig` resource. Format: `projects/{project}/locations/{location}/multicloudDataTransferConfigs/{multicloud_data_transfer_config}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferConfigs/{multicloudDataTransferConfigsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server waits for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, can ignore the second request. This prevents clients from accidentally creating duplicate `MulticloudDataTransferConfig` resources. The request ID must be a valid UUID with the exception that zero UUID (00000000-0000-0000-0000-000000000000) isn't supported. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. `FieldMask` is used to specify the fields in the `MulticloudDataTransferConfig` resource to be overwritten by the update. The fields specified in `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If you don't specify a mask, all fields are overwritten. |

### `networkconnectivity.projects.locations.multicloudDataTransferSupportedServices.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicloudDataTransferSupportedServices/{multicloudDataTransferSupportedServicesId}`. |

### `networkconnectivity.projects.locations.multicloudDataTransferSupportedServices.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results listed per page. |
| `pageToken` | query | string | no | Optional. The page token. In the REST JSON response the field is `nextPageToken` (`ListMulticloudDataTransferSupportedServicesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networkconnectivity.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networkconnectivity.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networkconnectivity.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the PscAuthorizationPolicy. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pscAuthorizationPolicyId` | query | string | yes | Required. Resource ID of the PscAuthorizationPolicy. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. |

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PscAuthorizationPolicy to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pscAuthorizationPolicies/{pscAuthorizationPoliciesId}`. |
| `etag` | query | string | no | Optional. The etag of the PscAuthorizationPolicy to delete. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. |

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the PscAuthorizationPolicy to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/pscAuthorizationPolicies/{pscAuthorizationPoliciesId}`. |

### `networkconnectivity.projects.locations.pscAuthorizationPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filter expression to restrict the results. |
| `orderBy` | query | string | no | Optional. Sort order of the results. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of PscAuthorizationPolicies to return in a single page. The service may return fewer than this value. If unspecified, at most 50 PscAuthorizationPolicies will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListPscAuthorizationPolicies` call. In the REST JSON response the field is `nextPageToken` (`ListPscAuthorizationPoliciesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.regionalEndpoints.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the RegionalEndpoint. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `regionalEndpointId` | query | string | yes | Required. Unique id of the Regional Endpoint to be created. @pattern: ^\[-a-z0-9\](?:\[-a-z0-9\]{0,44})\[a-z0-9\]$ |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.regionalEndpoints.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RegionalEndpoint to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/regionalEndpoints/{regionalEndpointsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.regionalEndpoints.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the RegionalEndpoint resource to get. Format: `projects/{project}/locations/{location}/regionalEndpoints/{regional_endpoint}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/regionalEndpoints/{regionalEndpointsId}`. |

### `networkconnectivity.projects.locations.regionalEndpoints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the RegionalEndpoint. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A page token. In the REST JSON response the field is `nextPageToken` (`ListRegionalEndpointsResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.remoteTransportProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/remoteTransportProfiles/{remoteTransportProfilesId}`. |

### `networkconnectivity.projects.locations.remoteTransportProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListRemoteTransportProfilesRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListRemoteTransportProfilesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.serviceClasses.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ServiceClass to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceClasses/{serviceClassesId}`. |
| `etag` | query | string | no | Optional. The etag is computed by the server, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.serviceClasses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ServiceClass to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceClasses/{serviceClassesId}`. |

### `networkconnectivity.projects.locations.serviceClasses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. ex. projects/123/locations/us-east1 |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListServiceClassesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.serviceClasses.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The name of a ServiceClass resource. Format: projects/{project}/locations/{location}/serviceClasses/{service_class} See: https://google.aip.dev/122#fields-representing-resource-names. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceClasses/{serviceClassesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ServiceClass resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkconnectivity.projects.locations.serviceConnectionMaps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the ServiceConnectionMap. ex. projects/123/locations/us-east1 |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `serviceConnectionMapId` | query | string | no | Optional. Resource ID (i.e. 'foo' in '\[...\]/projects/p/locations/l/serviceConnectionMaps/foo') See https://google.aip.dev/122#resource-id-segments Unique per location. If one is not provided, one will be generated. |

### `networkconnectivity.projects.locations.serviceConnectionMaps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ServiceConnectionMap to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionMaps/{serviceConnectionMapsId}`. |
| `etag` | query | string | no | Optional. The etag is computed by the server, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.serviceConnectionMaps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ServiceConnectionMap to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionMaps/{serviceConnectionMapsId}`. |

### `networkconnectivity.projects.locations.serviceConnectionMaps.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. ex. projects/123/locations/us-east1 |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListServiceConnectionMapsResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.serviceConnectionMaps.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The name of a ServiceConnectionMap. Format: projects/{project}/locations/{location}/serviceConnectionMaps/{service_connection_map} See: https://google.aip.dev/122#fields-representing-resource-names. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionMaps/{serviceConnectionMapsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ServiceConnectionMap resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkconnectivity.projects.locations.serviceConnectionPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the ServiceConnectionPolicy. ex. projects/123/locations/us-east1 |
| `autoSubnetworkConfig.allocRangeSpace` | query | repeated string | no | Optional. The space where we search for a free range to create a subnetwork. It can be narrow down or pick a different space. This is in standard CIDR format. If not specified, “10.0.0.0/8” is used. Only eligible for IPV4_ONLY and IPV4_IPV6 subnetwork. |
| `autoSubnetworkConfig.ipStack` | query | string enum | no | Optional. The requested IP stack for the subnetwork. If not specified, IPv4 is used. Values: `SUBNET_IP_STACK_UNSPECIFIED`, `IPV4_ONLY`, `IPV6_ONLY`, `IPV4_IPV6`. |
| `autoSubnetworkConfig.prefixLength` | query | integer (int32) | no | Optional. The desired prefix length for the subnet's IP address range. E.g., 24 for a /24. The actual range is allocated from available space. If not specified, 24 is used. Only eligible for IPV4_ONLY and IPV4_IPV6 subnetwork. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `serviceConnectionPolicyId` | query | string | no | Optional. Resource ID (i.e. 'foo' in '\[...\]/projects/p/locations/l/serviceConnectionPolicies/foo') See https://google.aip.dev/122#resource-id-segments Unique per location. |
| `subnetworkMode` | query | string enum | no | Optional. If this field is not set, USER_PROVIDED is the inferred value to use. Values: `SUBNETWORK_MODE_UNSPECIFIED`, `USER_PROVIDED`, `AUTO_CREATED`. |

### `networkconnectivity.projects.locations.serviceConnectionPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ServiceConnectionPolicy to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionPolicies/{serviceConnectionPoliciesId}`. |
| `etag` | query | string | no | Optional. The etag is computed by the server, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.serviceConnectionPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ServiceConnectionPolicy to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionPolicies/{serviceConnectionPoliciesId}`. |

### `networkconnectivity.projects.locations.serviceConnectionPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. ex. projects/123/locations/us-east1 |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListServiceConnectionPoliciesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.serviceConnectionPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The name of a ServiceConnectionPolicy. Format: projects/{project}/locations/{location}/serviceConnectionPolicies/{service_connection_policy} See: https://google.aip.dev/122#fields-representing-resource-names. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionPolicies/{serviceConnectionPoliciesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ServiceConnectionPolicy resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkconnectivity.projects.locations.serviceConnectionTokens.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name of the ServiceConnectionToken. ex. projects/123/locations/us-east1 |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `serviceConnectionTokenId` | query | string | no | Optional. Resource ID (i.e. 'foo' in '\[...\]/projects/p/locations/l/ServiceConnectionTokens/foo') See https://google.aip.dev/122#resource-id-segments Unique per location. If one is not provided, one will be generated. |

### `networkconnectivity.projects.locations.serviceConnectionTokens.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ServiceConnectionToken to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionTokens/{serviceConnectionTokensId}`. |
| `etag` | query | string | no | Optional. The etag is computed by the server, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.serviceConnectionTokens.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ServiceConnectionToken to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceConnectionTokens/{serviceConnectionTokensId}`. |

### `networkconnectivity.projects.locations.serviceConnectionTokens.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. ex. projects/123/locations/us-east1 |
| `filter` | query | string | no | A filter expression that filters the results listed in the response. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListServiceConnectionTokensResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.spokes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `spokeId` | query | string | yes | Required. Unique id for the spoke to create. |

### `networkconnectivity.projects.locations.spokes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spoke to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |
| `gatewayAdvertisedRouteId` | query | string | yes | Required. Unique id for the route to create. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the gateway advertised route to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}/gatewayAdvertisedRoutes/{gatewayAdvertisedRoutesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the gateway advertised route to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}/gatewayAdvertisedRoutes/{gatewayAdvertisedRoutesId}`. |

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource's name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |
| `filter` | query | string | no | An expression that filters the list of results. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results per page that should be returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListGatewayAdvertisedRoutes` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListGatewayAdvertisedRoutes` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListGatewayAdvertisedRoutesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.spokes.gatewayAdvertisedRoutes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the gateway advertised route. Route names must be unique and use the following form: `projects/{project_number}/locations/{region}/spokes/{spoke}/gatewayAdvertisedRoutes/{gateway_advertised_route_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}/gatewayAdvertisedRoutes/{gatewayAdvertisedRoutesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. In the case of an update to an existing group, field mask is used to specify the fields to be overwritten. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not provide a mask, then all fields are overwritten. |

### `networkconnectivity.projects.locations.spokes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the spoke resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |

### `networkconnectivity.projects.locations.spokes.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkconnectivity.projects.locations.spokes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | An expression that filters the list of results. |
| `orderBy` | query | string | no | Sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return per page. |
| `pageToken` | query | string | no | The page token. In the REST JSON response the field is `nextPageToken` (`ListSpokesResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.spokes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The name of the spoke. Spoke names must be unique. They use the following form: `projects/{project_number}/locations/{region}/spokes/{spoke_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server knows to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check to see whether the original operation was received. If it was, the server ignores the second request. This behavior prevents clients from mistakenly creating duplicate commitments. The request ID must be a valid UUID, with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. In the case of an update to an existing spoke, field mask is used to specify the fields to be overwritten. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not provide a mask, then all fields are overwritten. |

### `networkconnectivity.projects.locations.spokes.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |

### `networkconnectivity.projects.locations.spokes.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/spokes/{spokesId}`. |

### `networkconnectivity.projects.locations.transports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `transportId` | query | string | yes | Required. Id of the requesting object |

### `networkconnectivity.projects.locations.transports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/transports/{transportsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkconnectivity.projects.locations.transports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/transports/{transportsId}`. |

### `networkconnectivity.projects.locations.transports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListTransportsRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListTransportsResponse`); pass its value as `pageToken`. |

### `networkconnectivity.projects.locations.transports.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/transports/{transportsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Transport resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields present in the request will be overwritten. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `networkconnectivity` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/networkconnectivity.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261029) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networkconnectivity.v1.json, v1alpha1 (revision 20261029) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networkconnectivity.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/networkconnectivity/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `networkconnectivity.projects.locations.global.hubs.create` is "Creates a new Network Connectivity Center hub in the specified project.", but the path pattern of `parent` is `^projects/[^/]+/locations/global$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `networkconnectivity.projects.locations.global.policyBasedRoutes.create` is "Creates a new policy-based route in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/global$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `networkconnectivity.projects.locations.global.policyBasedRoutes.list` is "Lists policy-based routes in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/global$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.create` is "Creates a `Destination` resource in a specified project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/multicloudDataTransferConfigs/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `networkconnectivity.projects.locations.multicloudDataTransferConfigs.destinations.list` is "Lists the `Destination` resources in a specified project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/multicloudDataTransferConfigs/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery documents (`networkconnectivity` v1 revision 20261029, v1alpha1 revision 20261029) each list 12 endpoints of the form `https://networkconnectivity.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://networkconnectivity.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://networkconnectivity.us-central1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://networkconnectivity.googleapis.com/$discovery/rest?version=v1, https://networkconnectivity.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
