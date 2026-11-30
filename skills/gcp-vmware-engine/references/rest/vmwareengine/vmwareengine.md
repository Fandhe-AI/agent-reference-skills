---
source: https://vmwareengine.googleapis.com/$discovery/rest?version=v1
---

# VMware Engine API REST API (vmwareengine)

## Signature / Usage

Base URL: `https://vmwareengine.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `vmwareengine.projects.locations.announcements.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `Announcement` by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Announcement`

### `vmwareengine.projects.locations.announcements.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/announcements`
- Lists `Announcements` for a given region and project
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAnnouncementsResponse`

### `vmwareengine.projects.locations.capacityAllocations.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/capacityAllocations`
- Lists `CapacityAllocation` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListCapacityAllocationsResponse`

### `vmwareengine.projects.locations.datastores.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/datastores`
- Creates a new `Datastore` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Datastore`; Response: `Operation`

### `vmwareengine.projects.locations.datastores.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a `Datastore` resource. You can only delete a Datastore after all resources that refer to it are deleted. For example, multiple clusters of the same private cloud or different private clouds can refer to the same datastore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.datastores.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `Datastore` resource by its resource name. The resource contains details of the Datastore, such as its description, subnets, type, and more.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Datastore`

### `vmwareengine.projects.locations.datastores.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/datastores`
- Lists `Datastore` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDatastoresResponse`

### `vmwareengine.projects.locations.datastores.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Modifies a Datastore resource. Only fields specified in `updateMask` are applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Datastore`; Response: `Operation`

### `vmwareengine.projects.locations.dnsBindPermission.grant`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:grant`
- Grants the bind permission to the customer provided principal(user / service account) to bind their DNS zone with the intranet VPC associated with the project. DnsBindPermission is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GrantDnsBindPermissionRequest`; Response: `Operation`

### `vmwareengine.projects.locations.dnsBindPermission.revoke`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:revoke`
- Revokes the bind permission from the customer provided principal(user / service account) on the intranet VPC associated with the consumer project. DnsBindPermission is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RevokeDnsBindPermissionRequest`; Response: `Operation`

### `vmwareengine.projects.locations.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `vmwareengine.projects.locations.getDnsBindPermission`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets all the principals having bind permission on the intranet VPC associated with the consumer project granted by the Grant API. DnsBindPermission is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DnsBindPermission`

### `vmwareengine.projects.locations.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `vmwareengine.projects.locations.networkPeerings.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/networkPeerings`
- Creates a new network peering between the peer network and VMware Engine network provided in a `NetworkPeering` resource. NetworkPeering is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `NetworkPeering`; Response: `Operation`

### `vmwareengine.projects.locations.networkPeerings.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a `NetworkPeering` resource. When a network peering is deleted for a VMware Engine network, the peer network becomes inaccessible to that VMware Engine network. NetworkPeering is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.networkPeerings.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `NetworkPeering` resource by its resource name. The resource contains details of the network peering, such as peered networks, import and export custom route configurations, and peering state. NetworkPeering is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `NetworkPeering`

### `vmwareengine.projects.locations.networkPeerings.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/networkPeerings`
- Lists `NetworkPeering` resources in a given project. NetworkPeering is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNetworkPeeringsResponse`

### `vmwareengine.projects.locations.networkPeerings.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Modifies a `NetworkPeering` resource. Only the `description` field can be updated. Only fields specified in `updateMask` are applied. NetworkPeering is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `NetworkPeering`; Response: `Operation`

### `vmwareengine.projects.locations.networkPeerings.peeringRoutes.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/peeringRoutes`
- Lists the network peering routes exchanged over a peering connection. NetworkPeering is a global resource and location can only be global.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPeeringRoutesResponse`

### `vmwareengine.projects.locations.networkPolicies.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/networkPolicies`
- Creates a new network policy in a given VMware Engine network of a project and location (region). A new network policy cannot be created if another network policy already exists in the same scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `NetworkPolicy`; Response: `Operation`

### `vmwareengine.projects.locations.networkPolicies.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a `NetworkPolicy` resource. A network policy cannot be deleted when `NetworkService.state` is set to `RECONCILING` for either its external IP or internet access service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/externalAccessRules`
- Creates a new external access rule in a given network policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExternalAccessRule`; Response: `Operation`

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a single external access rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets details of a single external access rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ExternalAccessRule`

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/externalAccessRules`
- Lists `ExternalAccessRule` resources in the specified network policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExternalAccessRulesResponse`

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Updates the parameters of a single external access rule. Only fields specified in `update_mask` are applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExternalAccessRule`; Response: `Operation`

### `vmwareengine.projects.locations.networkPolicies.fetchExternalAddresses`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+networkPolicy}:fetchExternalAddresses`
- Lists external IP addresses assigned to VMware workload VMs within the scope of the given network policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `FetchNetworkPolicyExternalAddressesResponse`

### `vmwareengine.projects.locations.networkPolicies.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `NetworkPolicy` resource by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `NetworkPolicy`

### `vmwareengine.projects.locations.networkPolicies.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/networkPolicies`
- Lists `NetworkPolicy` resources in a specified project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNetworkPoliciesResponse`

### `vmwareengine.projects.locations.networkPolicies.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Modifies a `NetworkPolicy` resource. Only the following fields can be updated: `internet_access`, `external_ip`, `edge_services_cidr`. Only fields specified in `updateMask` are applied. When updating a network policy, the external IP network service can only be disabled if there are no external IP addresses present in the scope of the policy. Also, a `NetworkService` cannot be updated when `NetworkService.state` is set to `RECONCILING`. During operation processing, the resource is temporarily in the `ACTIVE` state before the operation fully completes. For that period of time, you can't update the resource. Use the operation status to determine when the processing fully completes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `NetworkPolicy`; Response: `Operation`

### `vmwareengine.projects.locations.nodeTypes.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets details of a single `NodeType`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `NodeType`

### `vmwareengine.projects.locations.nodeTypes.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/nodeTypes`
- Lists node types
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNodeTypesResponse`

### `vmwareengine.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `vmwareengine.projects.locations.operations.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.operations.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `vmwareengine.projects.locations.privateClouds.clusters.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/clusters`
- Creates a new cluster in a given private cloud. Creating a new cluster provides additional nodes for use in the parent private cloud and requires sufficient node quota (https://cloud.google.com/vmware-engine/quotas).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Cluster`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.clusters.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a `Cluster` resource. To avoid unintended data loss, migrate or gracefully shut down any workloads running on the cluster before deletion. You cannot delete the management cluster of a private cloud using this method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.clusters.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `Cluster` resource by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Cluster`

### `vmwareengine.projects.locations.privateClouds.clusters.getIamPolicy`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `vmwareengine.projects.locations.privateClouds.clusters.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/clusters`
- Lists `Cluster` resources in a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListClustersResponse`

### `vmwareengine.projects.locations.privateClouds.clusters.mountDatastore`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:mountDatastore`
- Mounts a `Datastore` on a cluster resource
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MountDatastoreRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.clusters.nodes.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets details of a single node.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Node`

### `vmwareengine.projects.locations.privateClouds.clusters.nodes.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/nodes`
- Lists nodes in a given cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNodesResponse`

### `vmwareengine.projects.locations.privateClouds.clusters.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Modifies a `Cluster` resource. Only fields specified in `updateMask` are applied. During operation processing, the resource is temporarily in the `ACTIVE` state before the operation fully completes. For that period of time, you can't update the resource. Use the operation status to determine when the processing fully completes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Cluster`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.clusters.setIamPolicy`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `vmwareengine.projects.locations.privateClouds.clusters.testIamPermissions`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `vmwareengine.projects.locations.privateClouds.clusters.unmountDatastore`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:unmountDatastore`
- Unmounts a `Datastore` on a cluster resource
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UnmountDatastoreRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/privateClouds`
- Creates a new `PrivateCloud` resource in a given project and location. Private clouds of type `STANDARD` and `TIME_LIMITED` are zonal resources, `STRETCHED` private clouds are regional. Creating a private cloud also creates a management cluster (https://cloud.google.com/vmware-engine/docs/concepts-vmware-components) for that private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PrivateCloud`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Schedules a `PrivateCloud` resource for deletion. A `PrivateCloud` resource scheduled for deletion has `PrivateCloud.state` set to `DELETED` and `expireTime` set to the time when deletion is final and can no longer be reversed. The delete operation is marked as done as soon as the `PrivateCloud` is successfully scheduled for deletion (this also applies when `delayHours` is set to zero), and the operation is not kept in pending state until `PrivateCloud` is purged. `PrivateCloud` can be restored using `UndeletePrivateCloud` method before the `expireTime` elapses. When `expireTime` is reached, deletion is final and all private cloud resources are irreversibly removed and billing stops. During the final removal process, `PrivateCloud.state` is set to `PURGING`. `PrivateCloud` can be polled using standard `GET` method for the whole period of deletion and purging. It will not be returned only when it is completely purged.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.externalAddresses.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/externalAddresses`
- Creates a new `ExternalAddress` resource in a given private cloud. The network policy that corresponds to the private cloud must have the external IP address network service enabled (`NetworkPolicy.external_ip`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExternalAddress`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.externalAddresses.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a single external IP address. When you delete an external IP address, connectivity between the external IP address and the corresponding internal IP address is lost.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.externalAddresses.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets details of a single external IP address.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ExternalAddress`

### `vmwareengine.projects.locations.privateClouds.externalAddresses.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/externalAddresses`
- Lists external IP addresses assigned to VMware workload VMs in a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExternalAddressesResponse`

### `vmwareengine.projects.locations.privateClouds.externalAddresses.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Updates the parameters of a single external IP address. Only fields specified in `update_mask` are applied. During operation processing, the resource is temporarily in the `ACTIVE` state before the operation fully completes. For that period of time, you can't update the resource. Use the operation status to determine when the processing fully completes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExternalAddress`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `PrivateCloud` resource by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PrivateCloud`

### `vmwareengine.projects.locations.privateClouds.getDnsForwarding`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets details of the `DnsForwarding` config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DnsForwarding`

### `vmwareengine.projects.locations.privateClouds.getIamPolicy`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/hcxActivationKeys`
- Creates a new HCX activation key in a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `HcxActivationKey`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `HcxActivationKey` resource by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HcxActivationKey`

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.getIamPolicy`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/hcxActivationKeys`
- Lists `HcxActivationKey` resources in a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListHcxActivationKeysResponse`

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.setIamPolicy`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.testIamPermissions`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `vmwareengine.projects.locations.privateClouds.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/privateClouds`
- Lists `PrivateCloud` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPrivateCloudsResponse`

### `vmwareengine.projects.locations.privateClouds.loggingServers.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/loggingServers`
- Create a new logging server for a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LoggingServer`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.loggingServers.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a single logging server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.loggingServers.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets details of a logging server.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LoggingServer`

### `vmwareengine.projects.locations.privateClouds.loggingServers.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/loggingServers`
- Lists logging servers configured for a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLoggingServersResponse`

### `vmwareengine.projects.locations.privateClouds.loggingServers.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Updates the parameters of a single logging server. Only fields specified in `update_mask` are applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LoggingServer`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/managementDnsZoneBindings`
- Creates a new `ManagementDnsZoneBinding` resource in a private cloud. This RPC creates the DNS binding and the resource that represents the DNS binding of the consumer VPC network to the management DNS zone. A management DNS zone is the Cloud DNS cross-project binding zone that VMware Engine creates for each private cloud. It contains FQDNs and corresponding IP addresses for the private cloud's ESXi hosts and management VM appliances like vCenter and NSX Manager.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ManagementDnsZoneBinding`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a `ManagementDnsZoneBinding` resource. When a management DNS zone binding is deleted, the corresponding consumer VPC network is no longer bound to the management DNS zone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a 'ManagementDnsZoneBinding' resource by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ManagementDnsZoneBinding`

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/managementDnsZoneBindings`
- Lists Consumer VPCs bound to Management DNS Zone of a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListManagementDnsZoneBindingsResponse`

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Updates a `ManagementDnsZoneBinding` resource. Only fields specified in `update_mask` are applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ManagementDnsZoneBinding`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.repair`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:repair`
- Retries to create a `ManagementDnsZoneBinding` resource that is in failed state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RepairManagementDnsZoneBindingRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.migrateManagementVms`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:migrateManagementVms`
- Migrates the management VMs of the PC from the current management cluster to a workload cluster. Post this migration, the provided workload cluster becomes the management cluster
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MigrateManagementVmsRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Modifies a `PrivateCloud` resource. Only the following fields can be updated: `description`, `encryption_config`. If `updateMask` is provided, only fields specified in it are applied. If `updateMask` is not provided, the default behavior is to update the `description`. It is advised to provide an `updateMask` to avoid confusion. During operation processing, the resource is temporarily in the `ACTIVE` state before the operation fully completes. For that period of time, you can't update the resource. Use the operation status to determine when the processing fully completes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PrivateCloud`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.privateCloudDeletionNow`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:privateCloudDeletionNow`
- Accelerates the deletion of a private cloud that is currently in soft deletion A `PrivateCloud` resource in soft deletion has `PrivateCloud.state` set to `SOFT_DELETED` and `PrivateCloud.expireTime` set to the time when deletion can no longer be reversed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AcceleratePrivateCloudDeletionRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.resetNsxCredentials`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+privateCloud}:resetNsxCredentials`
- Resets credentials of the NSX appliance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResetNsxCredentialsRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.resetVcenterCredentials`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+privateCloud}:resetVcenterCredentials`
- Resets credentials of the Vcenter appliance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResetVcenterCredentialsRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.setIamPolicy`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `vmwareengine.projects.locations.privateClouds.showNsxCredentials`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+privateCloud}:showNsxCredentials`
- Gets details of credentials for NSX appliance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Credentials`

### `vmwareengine.projects.locations.privateClouds.showVcenterCredentials`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+privateCloud}:showVcenterCredentials`
- Gets details of credentials for Vcenter appliance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Credentials`

### `vmwareengine.projects.locations.privateClouds.subnets.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Gets details of a single subnet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Subnet`

### `vmwareengine.projects.locations.privateClouds.subnets.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/subnets`
- Lists subnets in a given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSubnetsResponse`

### `vmwareengine.projects.locations.privateClouds.subnets.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Updates the parameters of a single subnet. Only fields specified in `update_mask` are applied. \*Note\*: This API is synchronous and always returns a successful `google.longrunning.Operation` (LRO). The returned LRO will only have `done` and `response` fields.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Subnet`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.testIamPermissions`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `vmwareengine.projects.locations.privateClouds.undelete`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+name}:undelete`
- Restores a private cloud that was previously scheduled for deletion by `DeletePrivateCloud`. A `PrivateCloud` resource scheduled for deletion has `PrivateCloud.state` set to `DELETED` and `PrivateCloud.expireTime` set to the time when deletion can no longer be reversed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UndeletePrivateCloudRequest`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.updateDnsForwarding`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Updates the parameters of the `DnsForwarding` config, like associated domains. Only fields specified in `update_mask` are applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DnsForwarding`; Response: `Operation`

### `vmwareengine.projects.locations.privateClouds.upgrades.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a private cloud `Upgrade` resource by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Upgrade`

### `vmwareengine.projects.locations.privateClouds.upgrades.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/upgrades`
- Lists past, ongoing and upcoming `Upgrades` for the given private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListUpgradesResponse`

### `vmwareengine.projects.locations.privateClouds.upgrades.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Update the private cloud `Upgrade` resource. Only `schedule` field can updated. The schedule can only be updated when the upgrade has not started and schedule edit window is open. Only fields specified in `update_mask` are considered.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Upgrade`; Response: `Operation`

### `vmwareengine.projects.locations.privateConnections.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/privateConnections`
- Creates a new private connection that can be used for accessing private Clouds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PrivateConnection`; Response: `Operation`

### `vmwareengine.projects.locations.privateConnections.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a `PrivateConnection` resource. When a private connection is deleted for a VMware Engine network, the connected network becomes inaccessible to that VMware Engine network.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.privateConnections.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `PrivateConnection` resource by its resource name. The resource contains details of the private connection, such as connected network, routing mode and state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PrivateConnection`

### `vmwareengine.projects.locations.privateConnections.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/privateConnections`
- Lists `PrivateConnection` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPrivateConnectionsResponse`

### `vmwareengine.projects.locations.privateConnections.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Modifies a `PrivateConnection` resource. Only `description` and `routing_mode` fields can be updated. Only fields specified in `updateMask` are applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PrivateConnection`; Response: `Operation`

### `vmwareengine.projects.locations.privateConnections.peeringRoutes.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/peeringRoutes`
- Lists the private connection routes exchanged over a peering connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPrivateConnectionPeeringRoutesResponse`

### `vmwareengine.projects.locations.vmwareEngineNetworks.create`

- Versions: v1
- `POST https://vmwareengine.googleapis.com/v1/{+parent}/vmwareEngineNetworks`
- Creates a new VMware Engine network that can be used by a private cloud.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareEngineNetwork`; Response: `Operation`

### `vmwareengine.projects.locations.vmwareEngineNetworks.delete`

- Versions: v1
- `DELETE https://vmwareengine.googleapis.com/v1/{+name}`
- Deletes a `VmwareEngineNetwork` resource. You can only delete a VMware Engine network after all resources that refer to it are deleted. For example, a private cloud, a network peering, and a network policy can all refer to the same VMware Engine network.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vmwareengine.projects.locations.vmwareEngineNetworks.get`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+name}`
- Retrieves a `VmwareEngineNetwork` resource by its resource name. The resource contains details of the VMware Engine network, such as its VMware Engine network type, peered networks in a service project, and state (for example, `CREATING`, `ACTIVE`, `DELETING`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VmwareEngineNetwork`

### `vmwareengine.projects.locations.vmwareEngineNetworks.list`

- Versions: v1
- `GET https://vmwareengine.googleapis.com/v1/{+parent}/vmwareEngineNetworks`
- Lists `VmwareEngineNetwork` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVmwareEngineNetworksResponse`

### `vmwareengine.projects.locations.vmwareEngineNetworks.patch`

- Versions: v1
- `PATCH https://vmwareengine.googleapis.com/v1/{+name}`
- Modifies a VMware Engine network resource. Only the following fields can be updated: `description`. Only fields specified in `updateMask` are applied.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareEngineNetwork`; Response: `Operation`

### Example request

Generated from the Discovery entry of `vmwareengine.projects.locations.announcements.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/announcements/ANNOUNCEMENT HTTP/1.1
Host: vmwareengine.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `vmwareengine.projects.locations.announcements.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the announcement to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1-a/announcements/announcement-uuid` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/announcements/{announcementsId}`. |

### `vmwareengine.projects.locations.announcements.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to be queried for announcements. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1-a` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of announcement runs, you can exclude the ones named `example-announcement` by specifying `name != "example-announcement"`. You can also filter nested fields. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-announcement") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "announcement-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "announcement-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of announcements to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListAnnouncements` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListAnnouncements` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListAnnouncementsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.capacityAllocations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to query for capacity allocations. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string or a number. The comparison operator must be `=`, `!=`, `>`, `>=`, `<`, or `<=`. The has operator `:` is also supported. Supported fields include `name`, `display_name` (or `placement_group`), `machine_family`, `allocated_capacity_count`, `consumed_capacity_count`, and `connected_placement_group` (using `=`). For example, if you are filtering a list of capacity allocations, you can exclude the ones named `example-capacity-allocation` by specifying `name != "example-capacity-allocation"`. You can also filter on other fields, such as machine family (`"ve1"`, `"ve2"`, or `"ve3"`) or connected placement group: machine_family = "ve1" connected_placement_group = "example-placement-group" To filter on multiple expressions, provide each separate expression within parentheses. For example: (machine_family = "ve1") (allocated_capacity_count > 10) By default, each expression is an `AND` expression. However, you can include `AND`, `OR`, and `NOT` expressions explicitly. For example: ((machine_family = "ve1") AND (allocated_capacity_count > 10)) OR (consumed_capacity_count > 0) |
| `orderBy` | query | string | no | Optional. Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of capacity allocations to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListCapacityAllocations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListCapacityAllocations` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListCapacityAllocationsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.datastores.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the new datastore in. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `datastoreId` | query | string | yes | Required. The user-provided identifier of the datastore to be created. This identifier must be unique among each `Datastore` within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.datastores.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Datastore to be deleted. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datastores/{datastoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `etag` | query | string | no | Optional. Checksum used to ensure that the user-provided value is up to date before the server processes the request. The server compares provided checksum with the current checksum of the resource. If the user-provided value is out of date, this request returns an `ABORTED` error. |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.datastores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Datastore to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/datastores/my-datastore` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datastores/{datastoresId}`. |

### `vmwareengine.projects.locations.datastores.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to query for Datastores. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of datastores, you can exclude the ones named `example-datastore` by specifying `name != "example-datastore"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-datastore") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-datastore-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-datastore-2") |
| `orderBy` | query | string | no | Optional. Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return in one page. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDatastores` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDatastores` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListDatastoresResponse`); pass its value as `pageToken`. |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.datastores.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of this datastore. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/datastores/datastore` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datastores/{datastoresId}`. |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Datastore resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmwareengine.projects.locations.dnsBindPermission.grant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource which stores the users/service accounts having the permission to bind to the corresponding intranet VPC of the consumer project. DnsBindPermission is a global resource. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/dnsBindPermission` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dnsBindPermission`. |

### `vmwareengine.projects.locations.dnsBindPermission.revoke` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource which stores the users/service accounts having the permission to bind to the corresponding intranet VPC of the consumer project. DnsBindPermission is a global resource. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/dnsBindPermission` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dnsBindPermission`. |

### `vmwareengine.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `vmwareengine.projects.locations.getDnsBindPermission` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource which stores the users/service accounts having the permission to bind to the corresponding intranet VPC of the consumer project. DnsBindPermission is a global resource. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/dnsBindPermission` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dnsBindPermission`. |

### `vmwareengine.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.networkPeerings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the new network peering in. This value is always `global`, because `NetworkPeering` is a global resource. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `networkPeeringId` | query | string | yes | Required. The user-provided identifier of the new `NetworkPeering`. This identifier must be unique among `NetworkPeering` resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.networkPeerings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the network peering to be deleted. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/networkPeerings/my-peering` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPeerings/{networkPeeringsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.networkPeerings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the network peering to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/networkPeerings/my-peering` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPeerings/{networkPeeringsId}`. |

### `vmwareengine.projects.locations.networkPeerings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location (global) to query for network peerings. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of network peerings, you can exclude the ones named `example-peering` by specifying `name != "example-peering"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-peering") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-peering-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-peering-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of network peerings to return in one page. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListNetworkPeerings` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListNetworkPeerings` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListNetworkPeeringsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.networkPeerings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of the network peering. NetworkPeering is a global resource and location can only be global. Resource names are scheme-less URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/networkPeerings/my-peering` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPeerings/{networkPeeringsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `NetworkPeering` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.networkPeerings.peeringRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the network peering to retrieve peering routes from. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/networkPeerings/my-peering` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPeerings/{networkPeeringsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. Currently, only filtering on the `direction` field is supported. To return routes imported from the peer network, provide "direction=INCOMING". To return routes exported from the VMware Engine network, provide "direction=OUTGOING". Other filter expressions return an error. |
| `pageSize` | query | integer (int32) | no | The maximum number of peering routes to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListPeeringRoutes` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPeeringRoutes` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListPeeringRoutesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.networkPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location (region) to create the new network policy in. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `networkPolicyId` | query | string | yes | Required. The user-provided identifier of the network policy to be created. This identifier must be unique within parent `projects/{my-project}/locations/{us-central1}/networkPolicies` and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.networkPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the network policy to delete. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-network-policy` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the network policy to create a new external access firewall rule in. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-policy` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}`. |
| `externalAccessRuleId` | query | string | yes | Required. The user-provided identifier of the `ExternalAccessRule` to be created. This identifier must be unique among `ExternalAccessRule` resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the external access firewall rule to delete. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-policy/externalAccessRules/my-rule` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}/externalAccessRules/{externalAccessRulesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the external access firewall rule to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-policy/externalAccessRules/my-rule` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}/externalAccessRules/{externalAccessRulesId}`. |

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the network policy to query for external access firewall rules. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-policy` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of external access rules, you can exclude the ones named `example-rule` by specifying `name != "example-rule"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-rule") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-rule-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-rule-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of external access rules to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListExternalAccessRulesRequest` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListExternalAccessRulesRequest` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListExternalAccessRulesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.networkPolicies.externalAccessRules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of this external access rule. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-policy/externalAccessRules/my-rule` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}/externalAccessRules/{externalAccessRulesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `ExternalAccessRule` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the// request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.networkPolicies.fetchExternalAddresses` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `networkPolicy` | path | string | yes | Required. The resource name of the network policy to query for assigned external IP addresses. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-policy` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of external IP addresses to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `FetchNetworkPolicyExternalAddresses` call. Provide this to retrieve the subsequent page. When paginating, all parameters provided to `FetchNetworkPolicyExternalAddresses`, except for `page_size` and `page_token`, must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`FetchNetworkPolicyExternalAddressesResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `vmwareengine.projects.locations.networkPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the network policy to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-network-policy` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}`. |

### `vmwareengine.projects.locations.networkPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location (region) to query for network policies. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of network policies, you can exclude the ones named `example-policy` by specifying `name != "example-policy"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-policy") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-policy-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-policy-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of network policies to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListNetworkPolicies` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListNetworkPolicies` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListNetworkPoliciesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.networkPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of this network policy. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/networkPolicies/my-network-policy` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/networkPolicies/{networkPoliciesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `NetworkPolicy` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.nodeTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the node type to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-proj/locations/us-central1-a/nodeTypes/standard-72` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/nodeTypes/{nodeTypesId}`. |

### `vmwareengine.projects.locations.nodeTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to be queried for node types. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of node types, you can exclude the ones named `standard-72` by specifying `name != "standard-72"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "standard-72") (virtual_cpu_count > 2) By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "standard-96") AND (virtual_cpu_count > 2) OR (name = "standard-72") |
| `pageSize` | query | integer (int32) | no | The maximum number of node types to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListNodeTypes` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListNodeTypes` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListNodeTypesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `vmwareengine.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `vmwareengine.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `vmwareengine.projects.locations.privateClouds.clusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to create a new cluster in. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `clusterId` | query | string | yes | Required. The user-provided identifier of the new `Cluster`. This identifier must be unique among clusters within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateClouds.clusters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the cluster to delete. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.clusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The cluster resource name to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |

### `vmwareengine.projects.locations.privateClouds.clusters.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `vmwareengine.projects.locations.privateClouds.clusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to query for clusters. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `filter` | query | string | no | To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-cluster") (nodeCount = "3") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-cluster-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-cluster-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of clusters to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListClusters` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListClusters` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListClustersResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.clusters.mountDatastore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the cluster to mount the datastore. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |

### `vmwareengine.projects.locations.privateClouds.clusters.nodes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the node to retrieve. For example: `projects/{project}/locations/{location}/privateClouds/{private_cloud}/clusters/{cluster}/nodes/{node}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}/nodes/{nodesId}`. |

### `vmwareengine.projects.locations.privateClouds.clusters.nodes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the cluster to be queried for nodes. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of nodes to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListNodes` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListNodes` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListNodesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.clusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of this cluster. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Cluster` resource by the update. The fields specified in the `updateMask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateClouds.clusters.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |

### `vmwareengine.projects.locations.privateClouds.clusters.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |

### `vmwareengine.projects.locations.privateClouds.clusters.unmountDatastore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the cluster to unmount the datastore. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/clusters/my-cluster` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/clusters/{clustersId}`. |

### `vmwareengine.projects.locations.privateClouds.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the new private cloud in. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `privateCloudId` | query | string | yes | Required. The user-provided identifier of the private cloud to be created. This identifier must be unique among each `PrivateCloud` within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateClouds.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the private cloud to delete. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `delayHours` | query | integer (int32) | no | Optional. Time delay of the deletion specified in hours. The default value is `3`. Specifying a non-zero value for this field changes the value of `PrivateCloud.state` to `DELETED` and sets `expire_time` to the planned deletion time. Deletion can be cancelled before `expire_time` elapses using VmwareEngine.UndeletePrivateCloud. Specifying a value of `0` for this field instead begins the deletion process and ceases billing immediately. During the final deletion process, the value of `PrivateCloud.state` becomes `PURGING`. |
| `force` | query | boolean | no | Optional. If set to true, cascade delete is enabled and all children of this private cloud resource are also deleted. When this flag is set to false, the private cloud will not be deleted if there are any children other than the management cluster. The management cluster is always deleted. |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.externalAddresses.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to create a new external IP address in. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `externalAddressId` | query | string | yes | Required. The user-provided identifier of the `ExternalAddress` to be created. This identifier must be unique among `ExternalAddress` resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateClouds.externalAddresses.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the external IP address to delete. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/externalAddresses/my-ip` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/externalAddresses/{externalAddressesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.externalAddresses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the external IP address to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/externalAddresses/my-ip` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/externalAddresses/{externalAddressesId}`. |

### `vmwareengine.projects.locations.privateClouds.externalAddresses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to be queried for external IP addresses. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of IP addresses, you can exclude the ones named `example-ip` by specifying `name != "example-ip"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-ip") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-ip-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-ip-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of external IP addresses to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListExternalAddresses` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListExternalAddresses` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListExternalAddressesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.externalAddresses.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of this external IP address. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/externalAddresses/my-address` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/externalAddresses/{externalAddressesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `ExternalAddress` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateClouds.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the private cloud to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.getDnsForwarding` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of a `DnsForwarding` to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/dnsForwarding` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/dnsForwarding`. |

### `vmwareengine.projects.locations.privateClouds.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to create the key for. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `hcxActivationKeyId` | query | string | yes | Required. The user-provided identifier of the `HcxActivationKey` to be created. This identifier must be unique among `HcxActivationKey` resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the HCX activation key to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateClouds/my-cloud/hcxActivationKeys/my-key` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/hcxActivationKeys/{hcxActivationKeysId}`. |

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/hcxActivationKeys/{hcxActivationKeysId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to be queried for HCX activation keys. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of HCX activation keys to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListHcxActivationKeys` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListHcxActivationKeys` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListHcxActivationKeysResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/hcxActivationKeys/{hcxActivationKeysId}`. |

### `vmwareengine.projects.locations.privateClouds.hcxActivationKeys.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/hcxActivationKeys/{hcxActivationKeysId}`. |

### `vmwareengine.projects.locations.privateClouds.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to be queried for clusters. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of private clouds, you can exclude the ones named `example-pc` by specifying `name != "example-pc"`. You can also filter nested fields. For example, you could specify `networkConfig.managementCidr = "192.168.0.0/24"` to include private clouds only if they have a matching address in their network configuration. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-pc") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "private-cloud-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "private-cloud-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of private clouds to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListPrivateClouds` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPrivateClouds` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListPrivateCloudsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.loggingServers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to create a new Logging Server in. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `loggingServerId` | query | string | yes | Required. The user-provided identifier of the `LoggingServer` to be created. This identifier must be unique among `LoggingServer` resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.loggingServers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the logging server to delete. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/loggingServers/my-logging-server` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/loggingServers/{loggingServersId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.loggingServers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Logging Server to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/loggingServers/my-logging-server` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/loggingServers/{loggingServersId}`. |

### `vmwareengine.projects.locations.privateClouds.loggingServers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to be queried for logging servers. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of logging servers, you can exclude the ones named `example-server` by specifying `name != "example-server"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-server") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-server-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-server-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of logging servers to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListLoggingServersRequest` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListLoggingServersRequest` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListLoggingServersResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.loggingServers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of this logging server. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/loggingServers/my-logging-server` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/loggingServers/{loggingServersId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `LoggingServer` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to create a new management DNS zone binding for. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `managementDnsZoneBindingId` | query | string | yes | Required. The user-provided identifier of the `ManagementDnsZoneBinding` resource to be created. This identifier must be unique among `ManagementDnsZoneBinding` resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the management DNS zone binding to delete. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/managementDnsZoneBindings/my-management-dns-zone-binding` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/managementDnsZoneBindings/{managementDnsZoneBindingsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the management DNS zone binding to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/managementDnsZoneBindings/my-management-dns-zone-binding` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/managementDnsZoneBindings/{managementDnsZoneBindingsId}`. |

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to be queried for management DNS zone bindings. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of Management DNS Zone Bindings, you can exclude the ones named `example-management-dns-zone-binding` by specifying `name != "example-management-dns-zone-binding"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-management-dns-zone-binding") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-management-dns-zone-binding-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-management-dns-zone-binding-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of management DNS zone bindings to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListManagementDnsZoneBindings` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListManagementDnsZoneBindings` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListManagementDnsZoneBindingsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of this binding. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/managementDnsZoneBindings/my-management-dns-zone-binding` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/managementDnsZoneBindings/{managementDnsZoneBindingsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `ManagementDnsZoneBinding` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.repair` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the management DNS zone binding to repair. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/managementDnsZoneBindings/my-management-dns-zone-binding` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/managementDnsZoneBindings/{managementDnsZoneBindingsId}`. |

### `vmwareengine.projects.locations.privateClouds.migrateManagementVms` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the private cloud whose management vms are getting migrated. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of this private cloud. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `requestId` | query | string | no | Optional. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `PrivateCloud` resource by the update. The fields specified in `updateMask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then only the description field will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateClouds.privateCloudDeletionNow` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the private cloud in softdeletion. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.resetNsxCredentials` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `privateCloud` | path | string | yes | Required. The resource name of the private cloud to reset credentials for. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.resetVcenterCredentials` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `privateCloud` | path | string | yes | Required. The resource name of the private cloud to reset credentials for. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.showNsxCredentials` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `privateCloud` | path | string | yes | Required. The resource name of the private cloud to be queried for credentials. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.showVcenterCredentials` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `privateCloud` | path | string | yes | Required. The resource name of the private cloud to be queried for credentials. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `username` | query | string | no | Optional. The username of the user to be queried for credentials. The default value of this field is CloudOwner@gve.local. The provided value must be one of the following: CloudOwner@gve.local, solution-user-01@gve.local, solution-user-02@gve.local, solution-user-03@gve.local, solution-user-04@gve.local, solution-user-05@gve.local, zertoadmin@gve.local. |

### `vmwareengine.projects.locations.privateClouds.subnets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the subnet to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/subnets/my-subnet` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/subnets/{subnetsId}`. |

### `vmwareengine.projects.locations.privateClouds.subnets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private cloud to be queried for subnets. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of subnets to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListSubnetsRequest` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSubnetsRequest` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListSubnetsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.subnets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of this subnet. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/subnets/my-subnet` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/subnets/{subnetsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Subnet` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmwareengine.projects.locations.privateClouds.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the private cloud scheduled for deletion. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |

### `vmwareengine.projects.locations.privateClouds.updateDnsForwarding` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of this DNS profile. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1-a/privateClouds/my-cloud/dnsForwarding` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/dnsForwarding`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `DnsForwarding` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmwareengine.projects.locations.privateClouds.upgrades.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `Upgrade` resource to be retrieved. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1-a/privateClouds/my-cloud/upgrades/my-upgrade` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/upgrades/{upgradesId}`. |

### `vmwareengine.projects.locations.privateClouds.upgrades.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Query a list of `Upgrades` for the given private cloud resource name. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1-a/privateClouds/my-cloud` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of upgrades, you can exclude the ones named `example-upgrade1` by specifying `name != "example-upgrade1"`. You can also filter nested fields. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-upgrade") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "upgrade-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "upgrade-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of `Upgrades` to return in one page. The service may return fewer resources than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListUpgrades` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListUpgrades` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListUpgradesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateClouds.upgrades.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of the private cloud `Upgrade`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1-a/privateClouds/my-cloud/upgrades/my-upgrade` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateClouds/{privateCloudsId}/upgrades/{upgradesId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Upgrade` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `vmwareengine.projects.locations.privateConnections.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the new private connection in. Private connection is a regional resource. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `privateConnectionId` | query | string | yes | Required. The user-provided identifier of the new private connection. This identifier must be unique among private connection resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateConnections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the private connection to be deleted. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateConnections/my-connection` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.privateConnections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the private connection to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateConnections/my-connection` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |

### `vmwareengine.projects.locations.privateConnections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to query for private connections. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of private connections, you can exclude the ones named `example-connection` by specifying `name != "example-connection"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-connection") (createTime > "2022-09-22T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-connection-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-connection-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of private connections to return in one page. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListPrivateConnections` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPrivateConnections` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListPrivateConnectionsResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.privateConnections.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the private connection. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-central1/privateConnections/my-connection` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `PrivateConnection` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

### `vmwareengine.projects.locations.privateConnections.peeringRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the private connection to retrieve peering routes from. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/us-west1/privateConnections/my-connection` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/privateConnections/{privateConnectionsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of peering routes to return in one page. The service may return fewer than this value. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListPrivateConnectionPeeringRoutes` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPrivateConnectionPeeringRoutes` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListPrivateConnectionPeeringRoutesResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.vmwareEngineNetworks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the new VMware Engine network in. A VMware Engine network of type `LEGACY` is a regional resource, and a VMware Engine network of type `STANDARD` is a global resource. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |
| `vmwareEngineNetworkId` | query | string | yes | Required. The user-provided identifier of the new VMware Engine network. This identifier must be unique among VMware Engine network resources within the parent and becomes the final token in the name URI. The identifier must meet the following requirements: \* For networks of type LEGACY, adheres to the format: `{region-id}-default`. Replace `{region-id}` with the region where you want to create the VMware Engine network. For example, "us-central1-default". \* Only contains 1-63 alphanumeric characters and hyphens \* Begins with an alphabetical character \* Ends with a non-hyphen character \* Not formatted as a UUID \* Complies with RFC 1034 (https://datatracker.ietf.org/doc/html/rfc1034) (section 3.5) |

### `vmwareengine.projects.locations.vmwareEngineNetworks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the VMware Engine network to be deleted. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/vmwareEngineNetworks/my-network` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareEngineNetworks/{vmwareEngineNetworksId}`. |
| `etag` | query | string | no | Optional. Checksum used to ensure that the user-provided value is up to date before the server processes the request. The server compares provided checksum with the current checksum of the resource. If the user-provided value is out of date, this request returns an `ABORTED` error. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `vmwareengine.projects.locations.vmwareEngineNetworks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the VMware Engine network to retrieve. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/vmwareEngineNetworks/my-network` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareEngineNetworks/{vmwareEngineNetworksId}`. |

### `vmwareengine.projects.locations.vmwareEngineNetworks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to query for VMware Engine networks. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter expression that matches resources returned in the response. The expression must specify the field name, a comparison operator, and the value that you want to use for filtering. The value must be a string, a number, or a boolean. The comparison operator must be `=`, `!=`, `>`, or `<`. For example, if you are filtering a list of network peerings, you can exclude the ones named `example-network` by specifying `name != "example-network"`. To filter on multiple expressions, provide each separate expression within parentheses. For example: (name = "example-network") (createTime > "2021-04-12T08:15:10.40Z") By default, each expression is an `AND` expression. However, you can include `AND` and `OR` expressions explicitly. For example: (name = "example-network-1") AND (createTime > "2021-04-12T08:15:10.40Z") OR (name = "example-network-2") |
| `orderBy` | query | string | no | Sorts list results by a certain order. By default, returned results are ordered by `name` in ascending order. You can also sort results in descending order based on the `name` value using `orderBy="name desc"`. Currently, only ordering by `name` is supported. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return in one page. The maximum value is coerced to 1000. The default value of this field is 500. |
| `pageToken` | query | string | no | A page token, received from a previous `ListVmwareEngineNetworks` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListVmwareEngineNetworks` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListVmwareEngineNetworksResponse`); pass its value as `pageToken`. |

### `vmwareengine.projects.locations.vmwareEngineNetworks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name of the VMware Engine network. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. For example: `projects/my-project/locations/global/vmwareEngineNetworks/my-network` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareEngineNetworks/{vmwareEngineNetworksId}`. |
| `requestId` | query | string | no | Optional. A request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server guarantees that a request doesn't result in creation of duplicate commitments for at least 60 minutes. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the VMware Engine network resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. Only the following fields can be updated: `description`. |
| `validateOnly` | query | boolean | no | Optional. If set to `true`, only validates the request but doesn’t execute the request. If set to `false`, validates and executes the request. |

## Notes

- Generated from the Discovery document(s) v1 of `vmwareengine` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vmwareengine.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261012) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vmwareengine.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/vmwareengine/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `vmwareengine.projects.locations.datastores.patch`, `name` in `vmwareengine.projects.locations.networkPeerings.patch`, `name` in `vmwareengine.projects.locations.networkPolicies.externalAccessRules.patch`, `name` in `vmwareengine.projects.locations.networkPolicies.patch`, `name` in `vmwareengine.projects.locations.privateClouds.clusters.patch`, `name` in `vmwareengine.projects.locations.privateClouds.externalAddresses.patch`, `name` in `vmwareengine.projects.locations.privateClouds.loggingServers.patch`, `name` in `vmwareengine.projects.locations.privateClouds.managementDnsZoneBindings.patch`, `name` in `vmwareengine.projects.locations.privateClouds.patch`, `name` in `vmwareengine.projects.locations.privateClouds.subnets.patch`, `name` in `vmwareengine.projects.locations.privateClouds.updateDnsForwarding`, `name` in `vmwareengine.projects.locations.privateClouds.upgrades.patch`, `name` in `vmwareengine.projects.locations.privateConnections.patch`, `name` in `vmwareengine.projects.locations.vmwareEngineNetworks.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `name` in `vmwareengine.projects.locations.datastores.delete` gives the resource name format `projects/my-project/locations/us-central1/datastore/my-datastore`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/datastores/[^/]+$`; a value must match the pattern to reach the route.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source: https://vmwareengine.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
