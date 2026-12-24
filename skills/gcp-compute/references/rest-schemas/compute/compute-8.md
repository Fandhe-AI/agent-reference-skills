---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 8/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `MachineTypeList`

- Contains a list of machine types.
- Version: v1 (same fields in preview, beta, alpha)

### `MachineTypesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `ManagedInstance`

- A Managed Instance resource.
- Version: v1 (same fields in preview)

### `ManagedInstance` (alpha)

- A Managed Instance resource.
- Version: alpha

### `ManagedInstance` (beta)

- A Managed Instance resource.
- Version: beta

### `ManagedInstanceAllInstancesConfig`

- Version: beta (same fields in alpha)

### `ManagedInstanceCurrentActionDetails`

- Version: alpha

### `ManagedInstanceInstanceFlexibilityOverride`

- Version: alpha

### `ManagedInstanceInstanceHealth`

- Version: v1 (same fields in preview, beta)

### `ManagedInstanceInstanceHealth` (alpha)

- Version: alpha

### `ManagedInstanceLastAttempt`

- Version: v1 (same fields in beta, alpha)

### `ManagedInstanceLastAttempt` (preview)

- Version: preview

### `ManagedInstancePropertiesFromFlexibilityPolicy`

- Version: v1 (same fields in preview)

### `ManagedInstancePropertiesFromFlexibilityPolicy` (beta)

- Version: beta (same fields in alpha)

### `ManagedInstanceScheduling`

- Version: v1 (same fields in preview, beta, alpha)

### `ManagedInstanceShutdownDetails`

- Version: v1 (same fields in preview, beta, alpha)

### `ManagedInstanceVersion`

- Version: v1 (same fields in preview, beta, alpha)

### `ManagedRuleset`

- Represents a ManagedRuleset resource. Managed internally by Cloud Armor CLH for Managed Rules features. Customers can only view these resources to modify their Security Policies. For more information, see https://cloud.google.com/armor/docs/.
- Version: v1 (same fields in preview, beta, alpha)

### `ManagedRulesetList`

- Version: v1 (same fields in preview, beta, alpha)

### `ManagementInterface`

- Represents a managed interface for an accelerator domain. It defines the network endpoint and authentication configuration needed to access specific management services like NMX-C or gNMI.
- Version: alpha

### `Metadata`

- A metadata key/value entry.
- Version: v1 (same fields in preview, beta, alpha)

### `MetadataCredentialsFromPlugin`

- \[Deprecated\] Custom authenticator credentials. Custom authenticator credentials.
- Version: alpha

### `MetadataFilter`

- Opaque filter criteria used by load balancers to restrict routing configuration to a limited set of load balancing proxies. Proxies and sidecars involved in load balancing would typically present metadata to the load balancers that need to match criteria specified here. If a match takes place, the relevant configuration is made available to those proxies. For each metadataFilter in this list, if itsfilterMatchCriteria is set to MATCH_ANY, at least one of thefilterLabels must match the corresponding label provided in the metadata. If its filterMatchCriteria is set to MATCH_ALL, then all of its filterLabels must match with corresponding labels provided in the metadata. An example for using metadataFilters would be: if load balancing involves Envoys, they receive routing configuration when values inmetadataFilters match values supplied in of their XDS requests to loadbalancers.
- Version: v1 (same fields in preview, beta, alpha)

### `MetadataFilterLabelMatch`

- MetadataFilter label name value pairs that are expected to match corresponding labels presented as metadata to the load balancer.
- Version: v1 (same fields in preview, beta, alpha)

### `Money`

- Represents an amount of money with its currency type.
- Version: v1 (same fields in preview, beta, alpha)

### `MultiMig`

- Multi-MIG represents a group of managed instance groups.
- Version: beta (same fields in alpha)

### `MultiMigMember`

- Represents a Multi-MIG member resource.
- Version: beta (same fields in alpha)

### `MultiMigMemberList`

- Version: beta (same fields in alpha)

### `MultiMigMemberStatus`

- Version: beta (same fields in alpha)

### `MultiMigResourcePolicies`

- Resource policies message for a multi-MIG. Specifies the workload policy configuration of the multi-MIG.
- Version: beta (same fields in alpha)

### `MultiMigStatus`

- Version: beta

### `MultiMigStatus` (alpha)

- Version: alpha

### `MultiMigStatusAcceleratorTopology`

- Version: beta (same fields in alpha)

### `MultiMigStatusAcceleratorTopologyAcceleratorTopologyStateLastCheck`

- Version: beta (same fields in alpha)

### `MultiMigsList`

- Version: beta (same fields in alpha)

### `MutualTls`

- \[Deprecated\] Configuration for the mutual Tls mode for peer authentication. Configuration for the mutual Tls mode for peer authentication.
- Version: alpha

### `NamedPort`

- The named port. For example: <"http", 80>.
- Version: v1 (same fields in preview, beta, alpha)

### `NamedSet`

- Version: v1 (same fields in preview, beta, alpha)

### `NatIpInfo`

- Contains NAT IP information of a NAT config (i.e. usage status, mode).
- Version: v1 (same fields in preview, beta, alpha)

### `NatIpInfoNatIpInfoMapping`

- Contains information of a NAT IP.
- Version: v1 (same fields in preview, beta, alpha)

### `NatIpInfoResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `Network`

- Represents a VPC Network resource. Networks connect resources to each other and to the internet. For more information, readVirtual Private Cloud (VPC) Network.
- Version: v1

### `Network` (alpha)

- Represents a VPC Network resource. Networks connect resources to each other and to the internet. For more information, readVirtual Private Cloud (VPC) Network.
- Version: alpha

### `Network` (beta)

- Represents a VPC Network resource. Networks connect resources to each other and to the internet. For more information, readVirtual Private Cloud (VPC) Network.
- Version: beta

### `Network` (preview)

- Represents a VPC Network resource. Networks connect resources to each other and to the internet. For more information, readVirtual Private Cloud (VPC) Network.
- Version: preview

### `NetworkAttachment`

- NetworkAttachments A network attachment resource ...
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkAttachmentAggregatedList`

- Contains a list of NetworkAttachmentsScopedList.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkAttachmentConnectedEndpoint`

- \[Output Only\] A connection connected to this network attachment.
- Version: v1 (same fields in preview, alpha)

### `NetworkAttachmentConnectedEndpoint` (beta)

- \[Output Only\] A connection connected to this network attachment.
- Version: beta

### `NetworkAttachmentList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkAttachmentsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEdgeSecurityService`

- Represents a Google Cloud Armor network edge security service resource.
- Version: v1 (same fields in beta, alpha)

### `NetworkEdgeSecurityService` (preview)

- Represents a Google Cloud Armor network edge security service resource.
- Version: preview

### `NetworkEdgeSecurityServiceAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEdgeSecurityServiceParams`

- Additional network edge security service parameters.
- Version: preview

### `NetworkEdgeSecurityServicesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpoint`

- The network endpoint.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroup`

- Represents a collection of network endpoints. A network endpoint group (NEG) defines how a set of endpoints should be reached, whether they are reachable, and where they are located. For more information about using NEGs for different use cases, seeNetwork endpoint groups overview. Note: Use the following APIs to manage network endpoint groups: - To manage NEGs with zonal scope (such as zonal NEGs, hybrid connectivity NEGs): zonal API - To manage NEGs with regional scope (such as regional internet NEGs, serverless NEGs, Private Service Connect NEGs): regional API - To manage NEGs with global scope (such as global internet NEGs):global API
- Version: v1

### `NetworkEndpointGroup` (alpha)

- Represents a collection of network endpoints. A network endpoint group (NEG) defines how a set of endpoints should be reached, whether they are reachable, and where they are located. For more information about using NEGs for different use cases, seeNetwork endpoint groups overview. Note: Use the following APIs to manage network endpoint groups: - To manage NEGs with zonal scope (such as zonal NEGs, hybrid connectivity NEGs): zonal API - To manage NEGs with regional scope (such as regional internet NEGs, serverless NEGs, Private Service Connect NEGs): regional API - To manage NEGs with global scope (such as global internet NEGs):global API
- Version: alpha

### `NetworkEndpointGroup` (beta)

- Represents a collection of network endpoints. A network endpoint group (NEG) defines how a set of endpoints should be reached, whether they are reachable, and where they are located. For more information about using NEGs for different use cases, seeNetwork endpoint groups overview. Note: Use the following APIs to manage network endpoint groups: - To manage NEGs with zonal scope (such as zonal NEGs, hybrid connectivity NEGs): zonal API - To manage NEGs with regional scope (such as regional internet NEGs, serverless NEGs, Private Service Connect NEGs): regional API - To manage NEGs with global scope (such as global internet NEGs):global API
- Version: beta

### `NetworkEndpointGroup` (preview)

- Represents a collection of network endpoints. A network endpoint group (NEG) defines how a set of endpoints should be reached, whether they are reachable, and where they are located. For more information about using NEGs for different use cases, seeNetwork endpoint groups overview. Note: Use the following APIs to manage network endpoint groups: - To manage NEGs with zonal scope (such as zonal NEGs, hybrid connectivity NEGs): zonal API - To manage NEGs with regional scope (such as regional internet NEGs, serverless NEGs, Private Service Connect NEGs): regional API - To manage NEGs with global scope (such as global internet NEGs):global API
- Version: preview

### `NetworkEndpointGroupAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupAppEngine`

- Configuration for an App Engine network endpoint group (NEG). The service is optional, may be provided explicitly or in the URL mask. The version is optional and can only be provided explicitly or in the URL mask when service is present. Note: App Engine service must be in the same project and located in the same region as the Serverless NEG.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupCloudFunction`

- Configuration for a Cloud Function network endpoint group (NEG). The function must be provided explicitly or in the URL mask. Note: Cloud Function must be in the same project and located in the same region as the Serverless NEG.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupCloudRun`

- Configuration for a Cloud Run network endpoint group (NEG). The service must be provided explicitly or in the URL mask. The tag is optional, may be provided explicitly or in the URL mask. Note: Cloud Run service must be in the same project and located in the same region as the Serverless NEG.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupLbNetworkEndpointGroup`

- Load balancing specific fields for network endpoint group.
- Version: beta (same fields in alpha)

### `NetworkEndpointGroupList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupPscData`

- All data that is specifically relevant to only network endpoint groups of type PRIVATE_SERVICE_CONNECT.
- Version: v1 (same fields in preview, beta)

### `NetworkEndpointGroupPscData` (alpha)

- All data that is specifically relevant to only network endpoint groups of type PRIVATE_SERVICE_CONNECT.
- Version: alpha

### `NetworkEndpointGroupServerlessDeployment`

- Configuration for a serverless network endpoint group (NEG). Theplatform must be provided. Note: The target backend service must be in the same project and located in the same region as the Serverless NEG.
- Version: beta (same fields in alpha)

### `NetworkEndpointGroupsAttachEndpointsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupsDetachEndpointsRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupsListEndpointsRequest`

- Version: v1 (same fields in preview)

### `NetworkEndpointGroupsListEndpointsRequest` (beta)

- Version: beta (same fields in alpha)

### `NetworkEndpointGroupsListEndpointsRequestNetworkEndpointFilter`

- Version: beta (same fields in alpha)

### `NetworkEndpointGroupsListNetworkEndpoints`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointGroupsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkEndpointWithHealthStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkFirewallPolicyAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkInterface`

- A network interface resource attached to an instance.
- Version: v1 (same fields in preview)

### `NetworkInterface` (alpha)

- A network interface resource attached to an instance.
- Version: alpha

### `NetworkInterface` (beta)

- A network interface resource attached to an instance.
- Version: beta

### `NetworkInterfaceSubInterface`

- Version: alpha

### `NetworkList`

- Contains a list of networks.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkLocationBinding`

- A regional, read-only resource that reflects the physical location(s) (i.e. clusters) to which a special-purpose VPC network is bound, across the zones of a region. Its lifecycle is managed by the service: it is created when a network using a network profile that requires location binding is created, and deleted when that network is deleted.
- Version: preview

### `NetworkLocationBindingList`

- Response message for NetworkLocationBindings.List.
- Version: preview

### `NetworkLocationBindingStatus`

- Status and derived information about the network location binding.
- Version: preview

### `NetworkLocationBindingZonalBinding`

- Binding information for a single zone.
- Version: preview

### `NetworkParams`

- Additional network parameters.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkPeering`

- A network peering attached to a network resource. The message includes the peering name, peer network, peering state, and a flag indicating whether Google Compute Engine should automatically create routes for the peering.
- Version: v1 (same fields in preview, beta)

### `NetworkPeering` (alpha)

- A network peering attached to a network resource. The message includes the peering name, peer network, peering state, and a flag indicating whether Google Compute Engine should automatically create routes for the peering.
- Version: alpha

### `NetworkPeeringConnectionStatus`

- \[Output Only\] Describes the state of a peering connection, not just the local peering. This field provides information about the effective settings for the connection as a whole, including pending delete/update requests for CONSENSUS peerings.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkPeeringConnectionStatusConsensusState`

- The status of update/delete for a consensus peering connection. Only set when connection_status.update_strategy isCONSENSUS or a network peering is proposing to update the strategy to CONSENSUS.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkPeeringConnectionStatusTrafficConfiguration`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkPerformanceConfig`

- Version: v1 (same fields in preview, beta)

### `NetworkPerformanceConfig` (alpha)

- Version: alpha

### `NetworkPoliciesScopedList`

- Version: beta (same fields in alpha)

### `NetworkPolicy`

- Represents a Network Policy resource.
- Version: beta (same fields in alpha)

### `NetworkPolicyAggregatedList`

- Version: beta (same fields in alpha)

### `NetworkPolicyAssociation`

- Version: beta (same fields in alpha)

### `NetworkPolicyList`

- Version: beta (same fields in alpha)

### `NetworkPolicyTrafficClassificationRule`

- Represents a traffic classification rule that describes one or more match conditions along with the action to be taken when traffic matches this condition.
- Version: beta (same fields in alpha)

### `NetworkPolicyTrafficClassificationRuleAction`

- Version: beta (same fields in alpha)

### `NetworkPolicyTrafficClassificationRuleMatcher`

- Represents a match condition that incoming traffic is evaluated against. Exactly one field must be specified.
- Version: beta

### `NetworkPolicyTrafficClassificationRuleMatcher` (alpha)

- Represents a match condition that incoming traffic is evaluated against. Exactly one field must be specified.
- Version: alpha

### `NetworkPolicyTrafficClassificationRuleMatcherLayer4Config`

- Version: beta (same fields in alpha)

### `NetworkPolicyTrafficClassificationRuleSecureTag`

- Version: beta (same fields in alpha)

### Shape of `MachineTypeList`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "id": "string",
  "items": "array<MachineType>",
  "kind": "string",
  "nextPageToken": "string",
  "selfLink": "string",
  "warning": "object"
}
```

### Example `MachineTypeList` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "id": "",
  "items": [],
  "kind": "",
  "nextPageToken": "",
  "selfLink": "",
  "warning": {}
}
```

## Options / Props

### `MachineTypeList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<MachineType>` (definitions by version: [`MachineType` (v1, preview)](./compute-7.md#machinetype), [`MachineType` (beta)](./compute-7.md#machinetype-beta), [`MachineType` (alpha)](./compute-7.md#machinetype-alpha)) | A list of MachineType resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#machineTypeList for lists of machine types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `MachineTypesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `machineTypes` | `array<MachineType>` (definitions by version: [`MachineType` (v1, preview)](./compute-7.md#machinetype), [`MachineType` (beta)](./compute-7.md#machinetype-beta), [`MachineType` (alpha)](./compute-7.md#machinetype-alpha)) | \[Output Only\] A list of machine types contained in this scope. |
| `warning` | object | \[Output Only\] An informational warning that appears when the machine types list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ManagedInstance` fields

| Field | Type | Description |
|---|---|---|
| `currentAction` | string enum | Output only. \[Output Only\] The current action that the managed instance group has scheduled for the instance. Possible values: - NONE The instance is running, and the managed instance group does not have any scheduled actions for this instance. - CREATING The managed instance group is creating this instance. If the group fails to create this instance, it will try again until it is successful. - CREATING_WITHOUT_RETRIES The managed instance group is attempting to create this instance only once. If the group fails to create this instance, it does not try again and the group'stargetSize value is decreased instead. - RECREATING The managed instance group is recreating this instance. - DELETING The managed instance group is permanently deleting this instance. - ABANDONING The managed instance group is abandoning this instance. The instance will be removed from the instance group and from any target pools that are associated with this group. - RESTARTING The managed instance group is restarting the instance. - REFRESHING The managed instance group is applying configuration changes to the instance without stopping it. For example, the group can update the target pool list for an instance without stopping that instance. - VERIFYING The managed instance group has created the instance and it is in the process of being verified. Values: `ABANDONING`, `CREATING`, `CREATING_WITHOUT_RETRIES`, `DELETING`, `NONE`, `RECREATING`, `REFRESHING`, `RESTARTING`, `RESUMING`, `STARTING`, `STOPPING`, `SUSPENDING`, `VERIFYING`. |
| `id` | string (uint64) | Output only. \[Output only\] The unique identifier for this resource. This field is empty when instance does not exist. |
| `instance` | string | Output only. \[Output Only\] The URL of the instance. The URL can exist even if the instance has not yet been created. |
| `instanceHealth` | `array<ManagedInstanceInstanceHealth>` (definition for this version: [`ManagedInstanceInstanceHealth` (v1, preview, beta)](#managedinstanceinstancehealth)) | Output only. \[Output Only\] Health state of the instance per health-check. |
| `instanceStatus` | string enum | Output only. \[Output Only\] The status of the instance. This field is empty when the instance does not exist. Values: `DEPROVISIONING`, `PENDING`, `PENDING_STOP`, `PROVISIONING`, `REPAIRING`, `RUNNING`, `STAGING`, `STOPPED`, `STOPPING`, `SUSPENDED`, `SUSPENDING`, `TERMINATED`. |
| `lastAttempt` | ManagedInstanceLastAttempt (definitions by version: [`ManagedInstanceLastAttempt` (v1, beta, alpha)](#managedinstancelastattempt), [`ManagedInstanceLastAttempt` (preview)](#managedinstancelastattempt-preview)) | Output only. \[Output Only\] Information about the last attempt to create or delete the instance. |
| `name` | string | Output only. \[Output Only\] The name of the instance. The name always exists even if the instance has not yet been created. |
| `preservedStateFromConfig` | PreservedState | Output only. \[Output Only\] Preserved state applied from per-instance config for this instance. |
| `preservedStateFromPolicy` | PreservedState | Output only. \[Output Only\] Preserved state generated based on stateful policy for this instance. |
| `propertiesFromFlexibilityPolicy` | ManagedInstancePropertiesFromFlexibilityPolicy (definition for this version: [`ManagedInstancePropertiesFromFlexibilityPolicy` (v1, preview)](#managedinstancepropertiesfromflexibilitypolicy)) | Output only. \[Output Only\] Instance properties selected for this instance resulting from InstanceFlexibilityPolicy. |
| `scheduling` | ManagedInstanceScheduling | Output only. Information about the termination timestamp of the instance, if applicable. |
| `shutdownDetails` | ManagedInstanceShutdownDetails | Output only. Specifies the graceful shutdown details if the instance is in `PENDING_STOP` state or there is a programmed stop scheduled. |
| `targetStatus` | string enum | Output only. The eventual status of the instance. The instance group manager will not be identified as stable till each managed instance reaches its targetStatus. Values: `ABANDONED`, `DELETED`, `INVALID`, `RUNNING`, `STOPPED`, `SUSPENDED`. |
| `version` | ManagedInstanceVersion | Output only. \[Output Only\] Intended version of this instance. |

### `ManagedInstance` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `allInstancesConfig` | ManagedInstanceAllInstancesConfig | Output only. \[Output Only\] Current all-instances configuration revision applied to this instance. |
| `currentAction` | string enum | Output only. \[Output Only\] The current action that the managed instance group has scheduled for the instance. Possible values: - NONE The instance is running, and the managed instance group does not have any scheduled actions for this instance. - CREATING The managed instance group is creating this instance. If the group fails to create this instance, it will try again until it is successful. - CREATING_WITHOUT_RETRIES The managed instance group is attempting to create this instance only once. If the group fails to create this instance, it does not try again and the group'stargetSize value is decreased instead. - RECREATING The managed instance group is recreating this instance. - DELETING The managed instance group is permanently deleting this instance. - ABANDONING The managed instance group is abandoning this instance. The instance will be removed from the instance group and from any target pools that are associated with this group. - RESTARTING The managed instance group is restarting the instance. - REFRESHING The managed instance group is applying configuration changes to the instance without stopping it. For example, the group can update the target pool list for an instance without stopping that instance. - VERIFYING The managed instance group has created the instance and it is in the process of being verified. Values: `ABANDONING`, `ADOPTING`, `CREATING`, `CREATING_ATOMICALLY`, `CREATING_WITHOUT_RETRIES`, `DELETING`, `NONE`, `QUEUING`, `RECREATING`, `REFRESHING`, `RESTARTING`, `RESTARTING_IN_PLACE`, `RESUMING`, `STARTING`, `STOPPING`, `SUSPENDING`, `VERIFYING`. |
| `currentActionDetails` | ManagedInstanceCurrentActionDetails | Output only. |
| `id` | string (uint64) | Output only. \[Output only\] The unique identifier for this resource. This field is empty when instance does not exist. |
| `instance` | string | Output only. \[Output Only\] The URL of the instance. The URL can exist even if the instance has not yet been created. |
| `instanceFlexibilityOverride` | ManagedInstanceInstanceFlexibilityOverride | Output only. \[Output Only\] The overrides to instance properties resulting from InstanceFlexibilityPolicy. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `instanceHealth` | `array<ManagedInstanceInstanceHealth>` (definition for this version: [`ManagedInstanceInstanceHealth` (alpha)](#managedinstanceinstancehealth-alpha)) | Output only. \[Output Only\] Health state of the instance per health-check. |
| `instanceStatus` | string enum | Output only. \[Output Only\] The status of the instance. This field is empty when the instance does not exist. Values: `DEPROVISIONING`, `PENDING`, `PENDING_STOP`, `PROVISIONING`, `REPAIRING`, `RUNNING`, `STAGING`, `STOPPED`, `STOPPING`, `SUSPENDED`, `SUSPENDING`, `TERMINATED`. |
| `instanceTemplate` | string | Output only. \[Output Only\] The intended template of the instance. This field is empty when current_action is one of { DELETING, ABANDONING }. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `lastAttempt` | ManagedInstanceLastAttempt (definition for this version: [`ManagedInstanceLastAttempt` (v1, beta, alpha)](#managedinstancelastattempt)) | Output only. \[Output Only\] Information about the last attempt to create or delete the instance. |
| `name` | string | Output only. \[Output Only\] The name of the instance. The name always exists even if the instance has not yet been created. |
| `preservedStateFromConfig` | PreservedState | Output only. \[Output Only\] Preserved state applied from per-instance config for this instance. |
| `preservedStateFromPolicy` | PreservedState | Output only. \[Output Only\] Preserved state generated based on stateful policy for this instance. |
| `propertiesFromFlexibilityPolicy` | ManagedInstancePropertiesFromFlexibilityPolicy (definition for this version: [`ManagedInstancePropertiesFromFlexibilityPolicy` (beta, alpha)](#managedinstancepropertiesfromflexibilitypolicy-beta)) | Output only. \[Output Only\] Instance properties selected for this instance resulting from InstanceFlexibilityPolicy. |
| `scheduling` | ManagedInstanceScheduling | Output only. Information about the termination timestamp of the instance, if applicable. |
| `shutdownDetails` | ManagedInstanceShutdownDetails | Output only. Specifies the graceful shutdown details if the instance is in `PENDING_STOP` state or there is a programmed stop scheduled. |
| `sizeInUnit` | number (float) | Output only. \[Output only\] The size of the VM represented by this Managed Instance. This is how much this Managed Instance contributes to the size of the group. |
| `tag` | string | Output only. \[Output Only\] Tag describing the version. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `targetStatus` | string enum | Output only. The eventual status of the instance. The instance group manager will not be identified as stable till each managed instance reaches its targetStatus. Values: `ABANDONED`, `DELETED`, `INVALID`, `RUNNING`, `STOPPED`, `SUSPENDED`. |
| `version` | ManagedInstanceVersion | Output only. \[Output Only\] Intended version of this instance. |

### `ManagedInstance` (beta) fields

| Field | Type | Description |
|---|---|---|
| `allInstancesConfig` | ManagedInstanceAllInstancesConfig | Output only. \[Output Only\] Current all-instances configuration revision applied to this instance. |
| `currentAction` | string enum | Output only. \[Output Only\] The current action that the managed instance group has scheduled for the instance. Possible values: - NONE The instance is running, and the managed instance group does not have any scheduled actions for this instance. - CREATING The managed instance group is creating this instance. If the group fails to create this instance, it will try again until it is successful. - CREATING_WITHOUT_RETRIES The managed instance group is attempting to create this instance only once. If the group fails to create this instance, it does not try again and the group'stargetSize value is decreased instead. - RECREATING The managed instance group is recreating this instance. - DELETING The managed instance group is permanently deleting this instance. - ABANDONING The managed instance group is abandoning this instance. The instance will be removed from the instance group and from any target pools that are associated with this group. - RESTARTING The managed instance group is restarting the instance. - REFRESHING The managed instance group is applying configuration changes to the instance without stopping it. For example, the group can update the target pool list for an instance without stopping that instance. - VERIFYING The managed instance group has created the instance and it is in the process of being verified. Values: `ABANDONING`, `ADOPTING`, `CREATING`, `CREATING_WITHOUT_RETRIES`, `DELETING`, `NONE`, `RECREATING`, `REFRESHING`, `RESTARTING`, `RESTARTING_IN_PLACE`, `RESUMING`, `STARTING`, `STOPPING`, `SUSPENDING`, `VERIFYING`. |
| `id` | string (uint64) | Output only. \[Output only\] The unique identifier for this resource. This field is empty when instance does not exist. |
| `instance` | string | Output only. \[Output Only\] The URL of the instance. The URL can exist even if the instance has not yet been created. |
| `instanceHealth` | `array<ManagedInstanceInstanceHealth>` (definition for this version: [`ManagedInstanceInstanceHealth` (v1, preview, beta)](#managedinstanceinstancehealth)) | Output only. \[Output Only\] Health state of the instance per health-check. |
| `instanceStatus` | string enum | Output only. \[Output Only\] The status of the instance. This field is empty when the instance does not exist. Values: `DEPROVISIONING`, `PENDING`, `PENDING_STOP`, `PROVISIONING`, `REPAIRING`, `RUNNING`, `STAGING`, `STOPPED`, `STOPPING`, `SUSPENDED`, `SUSPENDING`, `TERMINATED`. |
| `lastAttempt` | ManagedInstanceLastAttempt (definition for this version: [`ManagedInstanceLastAttempt` (v1, beta, alpha)](#managedinstancelastattempt)) | Output only. \[Output Only\] Information about the last attempt to create or delete the instance. |
| `name` | string | Output only. \[Output Only\] The name of the instance. The name always exists even if the instance has not yet been created. |
| `preservedStateFromConfig` | PreservedState | Output only. \[Output Only\] Preserved state applied from per-instance config for this instance. |
| `preservedStateFromPolicy` | PreservedState | Output only. \[Output Only\] Preserved state generated based on stateful policy for this instance. |
| `propertiesFromFlexibilityPolicy` | ManagedInstancePropertiesFromFlexibilityPolicy (definition for this version: [`ManagedInstancePropertiesFromFlexibilityPolicy` (beta, alpha)](#managedinstancepropertiesfromflexibilitypolicy-beta)) | Output only. \[Output Only\] Instance properties selected for this instance resulting from InstanceFlexibilityPolicy. |
| `scheduling` | ManagedInstanceScheduling | Output only. Information about the termination timestamp of the instance, if applicable. |
| `shutdownDetails` | ManagedInstanceShutdownDetails | Output only. Specifies the graceful shutdown details if the instance is in `PENDING_STOP` state or there is a programmed stop scheduled. |
| `targetStatus` | string enum | Output only. The eventual status of the instance. The instance group manager will not be identified as stable till each managed instance reaches its targetStatus. Values: `ABANDONED`, `DELETED`, `INVALID`, `RUNNING`, `STOPPED`, `SUSPENDED`. |
| `version` | ManagedInstanceVersion | Output only. \[Output Only\] Intended version of this instance. |

### `ManagedInstanceAllInstancesConfig` fields

| Field | Type | Description |
|---|---|---|
| `revision` | string | Output only. \[Output Only\] Current all-instances configuration revision. This value is in RFC3339 text format. |

### `ManagedInstanceCurrentActionDetails` fields

| Field | Type | Description |
|---|---|---|
| `methodName` | string | Output only. |
| `trigger` | string enum | Output only. \[Output Only\] Details of the current action that the managed instance group has scheduled for the instance. Contains trigger for the current action, and methodName in case it was triggered by API call. Possible values for trigger: - API Any API call. - PROACTIVE_UPDATE Proactive updater scheduled an update on this managed instance. - AUTOSCALING Instance being deleted/created after a decision from the Autoscaler. - REDISTRIBUTION The regional managed instance group is moving instances between zones to restore balance. - STANDBY_REFILL The managed instance group is refilling the Standby Pool (stopped/suspended virtual machines) after scale up. - MAINTENANCE Manual maintenance. - FAILED_CREATION The managed instance group is handling failed instance creation. - INSTANCE_FAILURE The managed instance group is handling instance failure, according to the Instance Lifecycle Policy. - FAILED_HEALTH_CHECK The managed instance group is handling failed health check, according to the Instance Lifecycle Policy. - TERMINATION_TIMESTAMP Instance reached termination time, thus managed instance group stops/deletes it. - GRACEFUL_SHUTDOWN_TIMESTAMP Instance reached graceful shutdown time, thus managed instance group stops/deletes it to gracefully shut it down. Values: `API`, `AUTOSCALING`, `FAILED_CREATION`, `FAILED_HEALTH_CHECK`, `INSTANCE_FAILURE`, `MAINTENANCE`, `NONE`, `PROACTIVE_UPDATE`, `REDISTRIBUTION`, `STANDBY_REFILL`, `TERMINATION_TIMESTAMP`. |

### `ManagedInstanceInstanceFlexibilityOverride` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (alpha)](./compute-1.md#attacheddisk-alpha)) | List of disks to be attached to the instance. |
| `machineType` | string | The machine type to be used for this instance. |
| `minCpuPlatform` | string | Name of the minimum CPU platform to be used by this instance. e.g. 'Intel Ice Lake'. |
| `provisioningModel` | string enum | The provisioning model to be used for this instance. Values: `FLEX_START`, `RESERVATION_BOUND`, `SPOT`, `STANDARD`. |

### `ManagedInstanceInstanceHealth` fields

| Field | Type | Description |
|---|---|---|
| `detailedHealthState` | string enum | Output only. \[Output Only\] The current detailed instance health state. Values: `DRAINING`, `HEALTHY`, `TIMEOUT`, `UNHEALTHY`, `UNKNOWN`. |
| `healthCheck` | string | Output only. \[Output Only\] The URL for the health check that verifies whether the instance is healthy. |

### `ManagedInstanceInstanceHealth` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `detailedHealthState` | string enum | Output only. \[Output Only\] The current detailed instance health state. Values: `DRAINING`, `HEALTHY`, `TIMEOUT`, `UNHEALTHY`, `UNKNOWN`. |
| `healthCheck` | string | Output only. \[Output Only\] The URL for the health check that verifies whether the instance is healthy. |
| `healthState` | string enum | Output only. \[Output Only\] The current instance health state. This field will not get promoted to beta/GA and might be removed from alpha APIs after 01/12/2019. Please use detailed_health_state field instead. Deprecated (`deprecated: true` in the Discovery document; see Notes). REST JSON field name of the replacement (a separate field with its own type; see its row): `detailedHealthState` (`detailed_health_state` in the description). Values: `HEALTHY`, `UNHEALTHY`. |

### `ManagedInstanceLastAttempt` fields

| Field | Type | Description |
|---|---|---|
| `errors` | object | Output only. \[Output Only\] Encountered errors during the last attempt to create or delete the instance. |
| `errors.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `errors.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `errors.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `errors.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `errors.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `errors.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `errors.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `errors.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `errors.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |

### `ManagedInstanceLastAttempt` (preview) fields

| Field | Type | Description |
|---|---|---|
| `errors` | object | Output only. \[Output Only\] Encountered errors during the last attempt to create or delete the instance. |
| `errors.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `errors.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `errors.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `errors.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `errors.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `errors.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `errors.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `errors.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `errors.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `timestamp` | string (google-datetime) | Output only. Show timestamp only if there is an error. The field value should match corresponding timestamp in listErrors.RFC3339 text format. |

### `ManagedInstancePropertiesFromFlexibilityPolicy` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<AttachedDisk>` (definition for this version: [`AttachedDisk` (v1, preview)](./compute-1.md#attacheddisk)) | List of disks to be attached to the instance. |
| `machineType` | string | Output only. The machine type to be used for this instance. |
| `minCpuPlatform` | string | Name of the minimum CPU platform to be used by this instance. e.g. 'Intel Ice Lake'. |

### `ManagedInstancePropertiesFromFlexibilityPolicy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `disks` | `array<AttachedDisk>` (definitions by version: [`AttachedDisk` (beta)](./compute-1.md#attacheddisk-beta), [`AttachedDisk` (alpha)](./compute-1.md#attacheddisk-alpha)) | List of disks to be attached to the instance. |
| `machineType` | string | Output only. The machine type to be used for this instance. |
| `minCpuPlatform` | string | Name of the minimum CPU platform to be used by this instance. e.g. 'Intel Ice Lake'. |
| `provisioningModel` | string enum | Output only. The provisioning model to be used for this instance. Values: `FLEX_START`, `RESERVATION_BOUND`, `SPOT`, `STANDARD`. |

### `ManagedInstanceScheduling` fields

| Field | Type | Description |
|---|---|---|
| `gracefulShutdownTimestamp` | string (google-datetime) | Output only. The timestamp at which the underlying instance will be triggered for graceful shutdown if it is configured. This is in RFC3339 text format. |
| `terminationTimestamp` | string (google-datetime) | Output only. The timestamp at which the managed instance will be terminated. This is in RFC3339 text format. |

### `ManagedInstanceShutdownDetails` fields

| Field | Type | Description |
|---|---|---|
| `maxDuration` | Duration | Output only. The duration for graceful shutdown. Only applicable when the instance is in `PENDING_STOP` state. |
| `requestTimestamp` | string (google-datetime) | Output only. Past timestamp indicating the beginning of `PENDING_STOP` state of instance in RFC3339 text format. |

### `ManagedInstanceVersion` fields

| Field | Type | Description |
|---|---|---|
| `instanceTemplate` | string | Output only. \[Output Only\] The intended template of the instance. This field is empty when current_action is one of { DELETING, ABANDONING }. |
| `name` | string | Output only. \[Output Only\] Name of the version. |

### `ManagedRuleset` fields

| Field | Type | Description |
|---|---|---|
| `changeLog` | string | Output only. \[Output Only\] The change log for this managed ruleset. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp in RFC3339 text format. |
| `description` | string | \[Output Only\] An optional description of this resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `name` | string | Name of the resource. Generated internally when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `ruleIds` | `array<string>` | Output only. \[Output Only\] The list of managed rule IDs that are included in this managed ruleset. |
| `rulesetId` | string | Output only. \[Output Only\] The managed ruleset identifier that can be configured in Security Policy rules. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `ManagedRulesetList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | — |
| `items` | `array<ManagedRuleset>` | The list of managed rulesets. |
| `nextPageToken` | string | — |
| `warning` | object | — |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ManagementInterface` fields

| Field | Type | Description |
|---|---|---|
| `authenticationConfig` | AuthenticationConfig | — |
| `ipv4Address` | string | The IPv4 internal IP address assigned to this management interface endpoint. This address will be used by the customer to route traffic to the management interface. |
| `ipv6Address` | string | The IPv6 internal IP address assigned to this management interface endpoint. This address will be used by the customer to route traffic to the management interface if IPv6 is supported and configured. |
| `network` | string | The URL of the VPC network to which the management interface endpoint is attached. The customer must ensure that this network is correctly configured for routing to the accelerator domain. |
| `state` | string enum | Output only. Values: `ACTIVE`, `INACTIVE`, `PENDING`, `STATE_UNSPECIFIED`. |
| `subnetwork` | string | The URL of the subnetwork from which to assign the IP address for the endpoint. The subnetwork must belong to the specified network and have available IP addresses. |
| `type` | string enum | Required. The type of management service this interface provides. Supported types include NMX-C for partition management and gNMI for switch monitoring. Values: `TYPE_NVLINK_PARTITION_MANAGEMENT`, `TYPE_NVLINK_SWITCH_DEBUG`, `TYPE_NVLINK_SWITCH_MONITORING`, `TYPE_UNSPECIFIED`. |

### `Metadata` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | Specifies a fingerprint for this request, which is essentially a hash of the metadata's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update metadata. You must always provide an up-to-date fingerprint hash in order to update or change metadata, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the resource. |
| `items` | `array<object>` | Array of key/value pairs. The total size of all keys and values must be less than 512 KB. |
| `items[].key` | string | Key for the metadata entry. Keys must conform to the following regexp: \[a-zA-Z0-9-\_\]+, and be less than 128 bytes in length. This is reflected as part of a URL in the metadata server. Additionally, to avoid ambiguity, keys must not conflict with any other metadata keys for the project. |
| `items[].value` | string | Value for the metadata entry. These are free-form strings, and only have meaning as interpreted by the image running in the instance. The only restriction placed on values is that their size must be less than or equal to 262144 bytes (256 KiB). |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#metadata for metadata. |

### `MetadataCredentialsFromPlugin` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Plugin name. |
| `structConfig` | string | A text proto that conforms to a Struct type definition interpreted by the plugin. |

### `MetadataFilter` fields

| Field | Type | Description |
|---|---|---|
| `filterLabels` | `array<MetadataFilterLabelMatch>` | The list of label value pairs that must match labels in the provided metadata based on filterMatchCriteria This list must not be empty and can have at the most 64 entries. |
| `filterMatchCriteria` | string enum | Specifies how individual filter label matches within the list of filterLabels and contributes toward the overall metadataFilter match. Supported values are: - MATCH_ANY: at least one of the filterLabels must have a matching label in the provided metadata. - MATCH_ALL: all filterLabels must have matching labels in the provided metadata. Values: `MATCH_ALL`, `MATCH_ANY`, `NOT_SET`. |

### `MetadataFilterLabelMatch` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of metadata label. The name can have a maximum length of 1024 characters and must be at least 1 character long. |
| `value` | string | The value of the label must match the specified value. value can have a maximum length of 1024 characters. |

### `Money` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

### `MultiMig` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output only\] The creation timestamp of this multi-MIG in RFC3339 text format. |
| `description` | string | An optional description of this resource. |
| `id` | string (uint64) | Output only. \[Output only\] The unique identifier for this resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#multiMig for multi-MIGs. |
| `name` | string | The name of the multi-MIG. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output only\] The URL of the region where the resource resides. You must specify this field as part of the HTTP request URL. You cannot set the region as a field in the request body. |
| `resourcePolicies` | MultiMigResourcePolicies | Resource policies for this multi-MIG. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for the resource. |
| `status` | MultiMigStatus (definitions by version: [`MultiMigStatus` (beta)](#multimigstatus), [`MultiMigStatus` (alpha)](#multimigstatus-alpha)) | Output only. |

### `MultiMigMember` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp of this multi-MIG member inRFC3339 text format. |
| `id` | string (uint64) | Output only. \[Output only\] The unique identifier for this resource type. The server generates this identifier. |
| `kind` | string | Output only. Type of the resource. Alwayscompute#multiMigMember for a list of multi-MIG members. |
| `name` | string | Output only. \[Output Only\] Server-defined name for the multi-MIG member. |
| `region` | string | Output only. \[Output Only\] The URL of the region where the multi-MIG resides. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `status` | MultiMigMemberStatus | Output only. \[Output Only\] The status of this multi-MIG member |

### `MultiMigMemberList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique identifier for the resource; defined by the server. |
| `items` | `array<MultiMigMember>` | A list of multi-MIG member resources. |
| `kind` | string | Output only. Type of the resource. Alwayscompute#multiMigMember for a list of multi-MIG members. |
| `nextPageToken` | string | This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for this resource. |
| `warning` | object | Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `MultiMigMemberStatus` fields

| Field | Type | Description |
|---|---|---|
| `instanceGroupManager` | string | \[Output Only\] URL of member instance group manager |

### `MultiMigResourcePolicies` fields

| Field | Type | Description |
|---|---|---|
| `workloadPolicy` | string | The URL of the workload policy for this multi-MIG. It can be a full or partial URL. For example, the following are all valid URLs to a workload policy: - https://www.googleapis.com/compute/v1/projects/project/regions/region/resourcePolicies/resourcePolicy - projects/project/regions/region/resourcePolicies/resourcePolicy - regions/region/resourcePolicies/resourcePolicy |

### `MultiMigStatus` fields

| Field | Type | Description |
|---|---|---|
| `appliedAcceleratorTopologies` | `array<MultiMigStatusAcceleratorTopology>` | Output only. \[Output Only\] The accelerator topology applied to this multi-MIG. Currently only one accelerator topology is supported. |
| `membersCount` | integer (int32) | Output only. \[Output Only\] The number of instance group manager members in this multi-MIG. |

### `MultiMigStatus` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `appliedAcceleratorTopologies` | `array<MultiMigStatusAcceleratorTopology>` | Output only. \[Output Only\] The accelerator topology applied to this multi-MIG. Currently only one accelerator topology is supported. |
| `memberInstanceGroupManagers` | `array<string>` | — |
| `membersCount` | integer (int32) | Output only. \[Output Only\] The number of instance group manager members in this multi-MIG. |

### `MultiMigStatusAcceleratorTopology` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | Output only. \[Output Only\] Topology in the format of: "16x16", "4x4x4", etc. The value is the same as configured in the WorkloadPolicy. |
| `acceleratorTopologyState` | string enum | Output only. \[Output Only\] The state of the accelerator topology. Values: `ACTIVATING`, `ACTIVE`, `ACTIVE_DEGRADED`, `DEACTIVATING`, `FAILED`, `INCOMPLETE`. |
| `acceleratorTopologyStateLastCheck` | MultiMigStatusAcceleratorTopologyAcceleratorTopologyStateLastCheck | Output only. \[Output Only\] The result of the latest accelerator topology state check. |

### `MultiMigStatusAcceleratorTopologyAcceleratorTopologyStateLastCheck` fields

| Field | Type | Description |
|---|---|---|
| `error` | object | Output only. \[Output Only\] Encountered errors on the last state check. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `timestamp` | string (google-datetime) | Output only. \[Output Only\] Timestamp is shown only if there is an error. The field has // RFC3339 // text format. |

### `MultiMigsList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique identifier for the resource; defined by the server. |
| `items` | `array<MultiMig>` | A list of multi-MIGs in the specified project and region. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | This token allows you to get the next page of results formaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output only\] Server-defined URL for this resource. |
| `warning` | object | Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `MutualTls` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Specifies if the server TLS is configured to be strict or permissive. This field can be set to one of the following: STRICT: Client certificate must be presented, connection is in TLS. PERMISSIVE: Client certificate can be omitted, connection can be either plaintext or TLS. Values: `INVALID`, `PERMISSIVE`, `STRICT`. |

### `NamedPort` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name for this named port. The name must be 1-63 characters long, and comply withRFC1035. |
| `port` | integer (int32) | The port number, which can be a value between 1 and 65535. |

### `NamedSet` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description of named set. |
| `elements` | `array<Expr>` | CEL expressions that are comparable to constructs of this set's type (see Policy Language). |
| `fingerprint` | string (byte) | A fingerprint for the Named Set being applied to this Router, which is essentially a hash of the Named Set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update the Named Set. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make a getNamedSet() request to retrieve a Named Set. |
| `name` | string | This set's name, which must be a resource ID segment and unique within all named sets owned by the Router. Name should conform to RFC1035. |
| `type` | string enum | This named set's type Values: `NAMED_SET_TYPE_COMMUNITY`, `NAMED_SET_TYPE_PREFIX`. |

### `NatIpInfo` fields

| Field | Type | Description |
|---|---|---|
| `natIpInfoMappings` | `array<NatIpInfoNatIpInfoMapping>` | Output only. A list of all NAT IPs assigned to this NAT config. |
| `natName` | string | Output only. Name of the NAT config which the NAT IP belongs to. |

### `NatIpInfoNatIpInfoMapping` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Output only. Specifies whether NAT IP is auto or manual. Values: `AUTO`, `MANUAL`. |
| `natIp` | string | Output only. NAT IP address. For example: 203.0.113.11. |
| `usage` | string enum | Output only. Specifies whether NAT IP is currently serving at least one endpoint or not. Values: `IN_USE`, `UNUSED`. |

### `NatIpInfoResponse` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<NatIpInfo>` | \[Output Only\] A list of NAT IP information. |

### `Network` fields

| Field | Type | Description |
|---|---|---|
| `IPv4Range` | string | Deprecated in favor of subnet mode networks. The range of internal addresses that are legal on this network. This range is aCIDR specification, for example:192.168.0.0/16. Provided by the client when the network is created. |
| `additionalTags` | `array<string>` | Output only. \[Output Only\] Additional tags for this resource. |
| `autoCreateSubnetworks` | boolean | Must be set to create a VPC network. If not set, a legacy network is created. When set to true, the VPC network is created in auto mode. When set to false, the VPC network is created in custom mode. An auto mode VPC network starts with one subnet per region. Each subnet has a predetermined range as described inAuto mode VPC network IP ranges. For custom mode VPC networks, you can add subnets using the subnetworksinsert method. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `enableUlaInternalIpv6` | boolean | Enable ULA internal ipv6 on this network. Enabling this feature will assign a /48 from google defined ULA prefix fd20::/20. . |
| `firewallPolicy` | string | Output only. \[Output Only\] URL of the firewall policy the network is associated with. |
| `gatewayIPv4` | string | \[Output Only\] The gateway address for default routing out of the network, selected by Google Cloud. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `internalIpv6Range` | string | When enabling ula internal ipv6, caller optionally can specify the /48 range they want from the google defined ULA prefix fd20::/20. The input must be a valid /48 ULA IPv6 address and must be within the fd20::/20. Operation will fail if the speficied /48 is already in used by another resource. If the field is not speficied, then a /48 range will be randomly allocated from fd20::/20 and returned via this field. . |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#network for networks. |
| `mtu` | integer (int32) | Maximum Transmission Unit in bytes. The minimum value for this field is 1300 and the maximum value is 8896. The suggested value is 1500, which is the default MTU used on the Internet, or 8896 if you want to use Jumbo frames. If unspecified, the value defaults to 1460. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `networkFirewallPolicyEnforcementOrder` | string enum | The network firewall policy enforcement order. Can be either AFTER_CLASSIC_FIREWALL or BEFORE_CLASSIC_FIREWALL. Defaults to AFTER_CLASSIC_FIREWALL if the field is not specified. Values: `AFTER_CLASSIC_FIREWALL`, `BEFORE_CLASSIC_FIREWALL`. |
| `networkProfile` | string | A full or partial URL of the network profile to apply to this network. This field can be set only at resource creation time. For example, the following are valid URLs: - https://www.googleapis.com/compute/{api_version}/projects/{project_id}/global/networkProfiles/{network_profile_name} - projects/{project_id}/global/networkProfiles/{network_profile_name} |
| `params` | NetworkParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `peerings` | `array<NetworkPeering>` (definition for this version: [`NetworkPeering` (v1, preview, beta)](#networkpeering)) | Output only. \[Output Only\] A list of network peerings for the resource. |
| `routingConfig` | NetworkRoutingConfig | The network-level routing configuration for this network. Used by Cloud Router to determine what type of network-wide routing behavior to enforce. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `subnetworks` | `array<string>` | \[Output Only\] Server-defined fully-qualified URLs for all subnetworks in this VPC network. |

### `Network` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `IPv4Range` | string | Deprecated in favor of subnet mode networks. The range of internal addresses that are legal on this network. This range is aCIDR specification, for example:192.168.0.0/16. Provided by the client when the network is created. |
| `additionalTags` | `array<string>` | Output only. \[Output Only\] Additional tags for this resource. |
| `autoCreateSubnetworks` | boolean | Must be set to create a VPC network. If not set, a legacy network is created. When set to true, the VPC network is created in auto mode. When set to false, the VPC network is created in custom mode. An auto mode VPC network starts with one subnet per region. Each subnet has a predetermined range as described inAuto mode VPC network IP ranges. For custom mode VPC networks, you can add subnets using the subnetworksinsert method. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `enableUlaInternalIpv6` | boolean | Enable ULA internal ipv6 on this network. Enabling this feature will assign a /48 from google defined ULA prefix fd20::/20. . |
| `firewallPolicy` | string | Output only. \[Output Only\] URL of the firewall policy the network is associated with. |
| `gatewayIPv4` | string | \[Output Only\] The gateway address for default routing out of the network, selected by Google Cloud. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `internalIpv6Range` | string | When enabling ula internal ipv6, caller optionally can specify the /48 range they want from the google defined ULA prefix fd20::/20. The input must be a valid /48 ULA IPv6 address and must be within the fd20::/20. Operation will fail if the speficied /48 is already in used by another resource. If the field is not speficied, then a /48 range will be randomly allocated from fd20::/20 and returned via this field. . |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#network for networks. |
| `mtu` | integer (int32) | Maximum Transmission Unit in bytes. The minimum value for this field is 1300 and the maximum value is 8896. The suggested value is 1500, which is the default MTU used on the Internet, or 8896 if you want to use Jumbo frames. If unspecified, the value defaults to 1460. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `networkFirewallPolicyEnforcementOrder` | string enum | The network firewall policy enforcement order. Can be either AFTER_CLASSIC_FIREWALL or BEFORE_CLASSIC_FIREWALL. Defaults to AFTER_CLASSIC_FIREWALL if the field is not specified. Values: `AFTER_CLASSIC_FIREWALL`, `BEFORE_CLASSIC_FIREWALL`. |
| `networkProfile` | string | A full or partial URL of the network profile to apply to this network. This field can be set only at resource creation time. For example, the following are valid URLs: - https://www.googleapis.com/compute/{api_version}/projects/{project_id}/global/networkProfiles/{network_profile_name} - projects/{project_id}/global/networkProfiles/{network_profile_name} |
| `params` | NetworkParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `peerings` | `array<NetworkPeering>` (definition for this version: [`NetworkPeering` (alpha)](#networkpeering-alpha)) | Output only. \[Output Only\] A list of network peerings for the resource. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional network resides. This field is not applicable to global network. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `routingConfig` | NetworkRoutingConfig | The network-level routing configuration for this network. Used by Cloud Router to determine what type of network-wide routing behavior to enforce. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `subnetworks` | `array<string>` | \[Output Only\] Server-defined fully-qualified URLs for all subnetworks in this VPC network. |

### `Network` (beta) fields

| Field | Type | Description |
|---|---|---|
| `IPv4Range` | string | Deprecated in favor of subnet mode networks. The range of internal addresses that are legal on this network. This range is aCIDR specification, for example:192.168.0.0/16. Provided by the client when the network is created. |
| `autoCreateSubnetworks` | boolean | Must be set to create a VPC network. If not set, a legacy network is created. When set to true, the VPC network is created in auto mode. When set to false, the VPC network is created in custom mode. An auto mode VPC network starts with one subnet per region. Each subnet has a predetermined range as described inAuto mode VPC network IP ranges. For custom mode VPC networks, you can add subnets using the subnetworksinsert method. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `enableUlaInternalIpv6` | boolean | Enable ULA internal ipv6 on this network. Enabling this feature will assign a /48 from google defined ULA prefix fd20::/20. . |
| `firewallPolicy` | string | Output only. \[Output Only\] URL of the firewall policy the network is associated with. |
| `gatewayIPv4` | string | \[Output Only\] The gateway address for default routing out of the network, selected by Google Cloud. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `internalIpv6Range` | string | When enabling ula internal ipv6, caller optionally can specify the /48 range they want from the google defined ULA prefix fd20::/20. The input must be a valid /48 ULA IPv6 address and must be within the fd20::/20. Operation will fail if the speficied /48 is already in used by another resource. If the field is not speficied, then a /48 range will be randomly allocated from fd20::/20 and returned via this field. . |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#network for networks. |
| `mtu` | integer (int32) | Maximum Transmission Unit in bytes. The minimum value for this field is 1300 and the maximum value is 8896. The suggested value is 1500, which is the default MTU used on the Internet, or 8896 if you want to use Jumbo frames. If unspecified, the value defaults to 1460. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `networkFirewallPolicyEnforcementOrder` | string enum | The network firewall policy enforcement order. Can be either AFTER_CLASSIC_FIREWALL or BEFORE_CLASSIC_FIREWALL. Defaults to AFTER_CLASSIC_FIREWALL if the field is not specified. Values: `AFTER_CLASSIC_FIREWALL`, `BEFORE_CLASSIC_FIREWALL`. |
| `networkProfile` | string | A full or partial URL of the network profile to apply to this network. This field can be set only at resource creation time. For example, the following are valid URLs: - https://www.googleapis.com/compute/{api_version}/projects/{project_id}/global/networkProfiles/{network_profile_name} - projects/{project_id}/global/networkProfiles/{network_profile_name} |
| `params` | NetworkParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `peerings` | `array<NetworkPeering>` (definition for this version: [`NetworkPeering` (v1, preview, beta)](#networkpeering)) | Output only. \[Output Only\] A list of network peerings for the resource. |
| `routingConfig` | NetworkRoutingConfig | The network-level routing configuration for this network. Used by Cloud Router to determine what type of network-wide routing behavior to enforce. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `subnetworks` | `array<string>` | \[Output Only\] Server-defined fully-qualified URLs for all subnetworks in this VPC network. |

### `Network` (preview) fields

| Field | Type | Description |
|---|---|---|
| `IPv4Range` | string | Deprecated in favor of subnet mode networks. The range of internal addresses that are legal on this network. This range is aCIDR specification, for example:192.168.0.0/16. Provided by the client when the network is created. |
| `autoCreateSubnetworks` | boolean | Must be set to create a VPC network. If not set, a legacy network is created. When set to true, the VPC network is created in auto mode. When set to false, the VPC network is created in custom mode. An auto mode VPC network starts with one subnet per region. Each subnet has a predetermined range as described inAuto mode VPC network IP ranges. For custom mode VPC networks, you can add subnets using the subnetworksinsert method. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this field when you create the resource. |
| `enableUlaInternalIpv6` | boolean | Enable ULA internal ipv6 on this network. Enabling this feature will assign a /48 from google defined ULA prefix fd20::/20. . |
| `firewallPolicy` | string | Output only. \[Output Only\] URL of the firewall policy the network is associated with. |
| `gatewayIPv4` | string | \[Output Only\] The gateway address for default routing out of the network, selected by Google Cloud. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `internalIpv6Range` | string | When enabling ula internal ipv6, caller optionally can specify the /48 range they want from the google defined ULA prefix fd20::/20. The input must be a valid /48 ULA IPv6 address and must be within the fd20::/20. Operation will fail if the speficied /48 is already in used by another resource. If the field is not speficied, then a /48 range will be randomly allocated from fd20::/20 and returned via this field. . |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#network for networks. |
| `mtu` | integer (int32) | Maximum Transmission Unit in bytes. The minimum value for this field is 1300 and the maximum value is 8896. The suggested value is 1500, which is the default MTU used on the Internet, or 8896 if you want to use Jumbo frames. If unspecified, the value defaults to 1460. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all following characters (except for the last character) must be a dash, lowercase letter, or digit. The last character must be a lowercase letter or digit. |
| `networkFirewallPolicyEnforcementOrder` | string enum | The network firewall policy enforcement order. Can be either AFTER_CLASSIC_FIREWALL or BEFORE_CLASSIC_FIREWALL. Defaults to AFTER_CLASSIC_FIREWALL if the field is not specified. Values: `AFTER_CLASSIC_FIREWALL`, `BEFORE_CLASSIC_FIREWALL`. |
| `networkLocationBindings` | `array<string>` | Output only. \[Output Only\] List of server-defined fully-qualified URLs of regional network location bindings in this VPC network. |
| `networkProfile` | string | A full or partial URL of the network profile to apply to this network. This field can be set only at resource creation time. For example, the following are valid URLs: - https://www.googleapis.com/compute/{api_version}/projects/{project_id}/global/networkProfiles/{network_profile_name} - projects/{project_id}/global/networkProfiles/{network_profile_name} |
| `params` | NetworkParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `peerings` | `array<NetworkPeering>` (definition for this version: [`NetworkPeering` (v1, preview, beta)](#networkpeering)) | Output only. \[Output Only\] A list of network peerings for the resource. |
| `routingConfig` | NetworkRoutingConfig | The network-level routing configuration for this network. Used by Cloud Router to determine what type of network-wide routing behavior to enforce. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `subnetworks` | `array<string>` | \[Output Only\] Server-defined fully-qualified URLs for all subnetworks in this VPC network. |

### `NetworkAttachment` fields

| Field | Type | Description |
|---|---|---|
| `connectionEndpoints` | `array<NetworkAttachmentConnectedEndpoint>` (definitions by version: [`NetworkAttachmentConnectedEndpoint` (v1, preview, alpha)](#networkattachmentconnectedendpoint), [`NetworkAttachmentConnectedEndpoint` (beta)](#networkattachmentconnectedendpoint-beta)) | Output only. \[Output Only\] An array of connections for all the producers connected to this network attachment. |
| `connectionPreference` | string enum | — Values: `ACCEPT_AUTOMATIC`, `ACCEPT_MANUAL`, `INVALID`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. An up-to-date fingerprint must be provided in order to patch. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | Output only. \[Output Only\] The URL of the network which the Network Attachment belongs to. Practically it is inferred by fetching the network of the first subnetwork associated. Because it is required that all the subnetworks must be from the same network, it is assured that the Network Attachment belongs to the same network as all the subnetworks. |
| `producerAcceptLists` | `array<string>` | Projects or service class ids that are allowed to connect to this network attachment. The project can be specified using its id or number. Service class id can be specified as "serviceclasses/{service_class_id}". |
| `producerRejectLists` | `array<string>` | Projects or service class ids that are not allowed to connect to this network attachment. The project can be specified using its id or number. Service class id can be specified as "serviceclasses/{service_class_id}". |
| `region` | string | Output only. \[Output Only\] URL of the region where the network attachment resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `subnetworks` | `array<string>` | An array of URLs where each entry is the URL of a subnet provided by the service consumer to use for endpoints in the producers that connect to this network attachment. |

### `NetworkAttachmentAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NetworkAttachmentsScopedList>` | A list of NetworkAttachmentsScopedList resources. |
| `kind` | string | Output only. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkAttachmentConnectedEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | The IPv4 address assigned to the producer instance network interface. This value will be a range in case of Serverless. |
| `ipv6Address` | string | The IPv6 address assigned to the producer instance network interface. This is only assigned when the stack types of both the instance network interface and the consumer subnet are IPv4_IPv6. |
| `projectIdOrNum` | string | The project id or number of the interface to which the IP was assigned. |
| `secondaryIpCidrRanges` | `array<string>` | Alias IP ranges from the same subnetwork. |
| `serviceClassId` | string | The service class id of the producer service to which the IP was assigned. |
| `status` | string enum | The status of a connected endpoint to this network attachment. Values: `ACCEPTED`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `RESERVED`, `STATUS_UNSPECIFIED`. |
| `subnetwork` | string | The subnetwork used to assign the IP to the producer instance network interface. |
| `subnetworkCidrRange` | string | Output only. \[Output Only\] The CIDR range of the subnet from which the IPv4 internal IP was allocated from. |

### `NetworkAttachmentConnectedEndpoint` (beta) fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | The IPv4 address assigned to the producer instance network interface. This value will be a range in case of Serverless. |
| `ipv6Address` | string | The IPv6 address assigned to the producer instance network interface. This is only assigned when the stack types of both the instance network interface and the consumer subnet are IPv4_IPv6. |
| `projectIdOrNum` | string | The project id or number of the interface to which the IP was assigned. |
| `secondaryIpCidrRanges` | `array<string>` | Alias IP ranges from the same subnetwork. |
| `serviceClassId` | string | The service class id of the producer service to which the IP was assigned. |
| `status` | string enum | The status of a connected endpoint to this network attachment. Values: `ACCEPTED`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `STATUS_UNSPECIFIED`. |
| `subnetwork` | string | The subnetwork used to assign the IP to the producer instance network interface. |
| `subnetworkCidrRange` | string | Output only. \[Output Only\] The CIDR range of the subnet from which the IPv4 internal IP was allocated from. |

### `NetworkAttachmentList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NetworkAttachment>` | A list of NetworkAttachment resources. |
| `kind` | string | Output only. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkAttachmentsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `networkAttachments` | `array<NetworkAttachment>` | A list of NetworkAttachments contained in this scope. |
| `warning` | object | Informational warning which replaces the list of network attachments when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkEdgeSecurityService` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a NetworkEdgeSecurityService. An up-to-date fingerprint must be provided in order to update the NetworkEdgeSecurityService, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a NetworkEdgeSecurityService. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#networkEdgeSecurityService for NetworkEdgeSecurityServices |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output Only\] URL of the region where the resource resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `securityPolicy` | string | The resource URL for the network edge security service associated with this network edge security service. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |

### `NetworkEdgeSecurityService` (preview) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a NetworkEdgeSecurityService. An up-to-date fingerprint must be provided in order to update the NetworkEdgeSecurityService, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a NetworkEdgeSecurityService. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#networkEdgeSecurityService for NetworkEdgeSecurityServices |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | NetworkEdgeSecurityServiceParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the resource resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `securityPolicy` | string | The resource URL for the network edge security service associated with this network edge security service. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |

### `NetworkEdgeSecurityServiceAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NetworkEdgeSecurityServicesScopedList>` | A list of NetworkEdgeSecurityServicesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#networkEdgeSecurityServiceAggregatedList for lists of Network Edge Security Services. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkEdgeSecurityServiceParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `NetworkEdgeSecurityServicesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `networkEdgeSecurityServices` | `array<NetworkEdgeSecurityService>` (definitions by version: [`NetworkEdgeSecurityService` (v1, beta, alpha)](#networkedgesecurityservice), [`NetworkEdgeSecurityService` (preview)](#networkedgesecurityservice-preview)) | A list of NetworkEdgeSecurityServices contained in this scope. |
| `warning` | object | Informational warning which replaces the list of security policies when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional metadata defined as annotations on the network endpoint. |
| `clientDestinationPort` | integer (int32) | Represents the port number to which PSC consumer sends packets. Optional. Only valid for network endpoint groups created withGCE_VM_IP_PORTMAP endpoint type. |
| `fqdn` | string | Optional fully qualified domain name of network endpoint. This can only be specified when NetworkEndpointGroup.network_endpoint_type isNON_GCP_FQDN_PORT. |
| `instance` | string | The name or a URL of VM instance of this network endpoint. Optional, the field presence depends on the network endpoint type. The field is required for network endpoints of type GCE_VM_IP andGCE_VM_IP_PORT. The instance must be in the same zone of network endpoint group (for zonal NEGs) or in the zone within the region of the NEG (for regional NEGs). If the ipAddress is specified, it must belongs to the VM instance. The name must be 1-63 characters long, and comply withRFC1035 or be a valid URL pointing to an existing instance. |
| `ipAddress` | string | Optional IPv4 address of network endpoint. The IP address must belong to a VM in Compute Engine (either the primary IP or as part of an aliased IP range). If the IP address is not specified, then the primary IP address for the VM instance in the network that the network endpoint group belongs to will be used. This field is redundant and need not be set for network endpoints of typeGCE_VM_IP. If set, it must be set to the primary internal IP address of the attached VM instance that matches the subnetwork of the NEG. The primary internal IP address from any NIC of a multi-NIC VM instance can be added to a NEG as long as it matches the NEG subnetwork. |
| `ipv6Address` | string | Optional IPv6 address of network endpoint. |
| `port` | integer (int32) | Optional port number of network endpoint. If not specified, the defaultPort for the network endpoint group will be used. This field can not be set for network endpoints of typeGCE_VM_IP. |

### `NetworkEndpointGroup` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Metadata defined as annotations on the network endpoint group. |
| `appEngine` | NetworkEndpointGroupAppEngine | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudFunction` | NetworkEndpointGroupCloudFunction | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudRun` | NetworkEndpointGroupCloudRun | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultPort` | integer (int32) | The default port used if the port number is not specified in the network endpoint. Optional. If the network endpoint type is either GCE_VM_IP,SERVERLESS or PRIVATE_SERVICE_CONNECT, this field must not be specified. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkEndpointGroup for network endpoint group. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the network to which all network endpoints in the NEG belong. For networkEndpointType GCE_VM_IP_PORT,GCE_VM_IP_PORTMAP or NON_GCP_PRIVATE_IP_PORT, if this field is not specified, a default network will be used. This field cannot be set for NEGs with networkEndpointType set toSERVERLESS or PRIVATE_SERVICE_CONNECT and for global NEGs. For all other network endpoint types, this field is required. |
| `networkEndpointType` | string enum | Type of network endpoints in this network endpoint group. Can be one ofGCE_VM_IP, GCE_VM_IP_PORT,NON_GCP_PRIVATE_IP_PORT, INTERNET_FQDN_PORT,INTERNET_IP_PORT, SERVERLESS,PRIVATE_SERVICE_CONNECT, GCE_VM_IP_PORTMAP. Values: `GCE_VM_IP`, `GCE_VM_IP_DEDICATED_BACKEND`, `GCE_VM_IP_PORT`, `GCE_VM_IP_PORTMAP`, `INTERNET_FQDN_PORT`, `INTERNET_IP_PORT`, `NON_GCP_PRIVATE_IP_PORT`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`. |
| `pscData` | NetworkEndpointGroupPscData (definition for this version: [`NetworkEndpointGroupPscData` (v1, preview, beta)](#networkendpointgrouppscdata)) | Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `pscTargetService` | string | The target service url used to set up private service connection to a Google API or a PSC Producer Service Attachment. An example value is: asia-northeast3-cloudkms.googleapis.com. Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the network endpoint group is located. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `size` | integer (int32) | Output only. \[Output only\] Number of network endpoints in the network endpoint group. |
| `subnetwork` | string | Optional URL of the subnetwork to which all network endpoints in the NEG belong. |
| `zone` | string | Output only. \[Output Only\] The URL of thezone where the network endpoint group is located. |

### `NetworkEndpointGroup` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Metadata defined as annotations on the network endpoint group. |
| `appEngine` | NetworkEndpointGroupAppEngine | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudFunction` | NetworkEndpointGroupCloudFunction | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudRun` | NetworkEndpointGroupCloudRun | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultPort` | integer (int32) | The default port used if the port number is not specified in the network endpoint. Optional. If the network endpoint type is either GCE_VM_IP,SERVERLESS or PRIVATE_SERVICE_CONNECT, this field must not be specified. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkEndpointGroup for network endpoint group. |
| `loadBalancer` | NetworkEndpointGroupLbNetworkEndpointGroup | This field is only valid when the network endpoint group is used for load balancing. \[Deprecated\] This field is deprecated. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the network to which all network endpoints in the NEG belong. For networkEndpointType GCE_VM_IP_PORT,GCE_VM_IP_PORTMAP or NON_GCP_PRIVATE_IP_PORT, if this field is not specified, a default network will be used. This field cannot be set for NEGs with networkEndpointType set toSERVERLESS or PRIVATE_SERVICE_CONNECT and for global NEGs. For all other network endpoint types, this field is required. |
| `networkEndpointType` | string enum | Type of network endpoints in this network endpoint group. Can be one ofGCE_VM_IP, GCE_VM_IP_PORT,NON_GCP_PRIVATE_IP_PORT, INTERNET_FQDN_PORT,INTERNET_IP_PORT, SERVERLESS,PRIVATE_SERVICE_CONNECT, GCE_VM_IP_PORTMAP. Values: `GCE_VM_IP`, `GCE_VM_IP_DEDICATED_BACKEND`, `GCE_VM_IP_PORT`, `GCE_VM_IP_PORTMAP`, `INTERNET_FQDN_PORT`, `INTERNET_IP_PORT`, `NON_GCP_PRIVATE_IP_PORT`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`. |
| `pscData` | NetworkEndpointGroupPscData (definition for this version: [`NetworkEndpointGroupPscData` (alpha)](#networkendpointgrouppscdata-alpha)) | Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `pscTargetService` | string | The target service url used to set up private service connection to a Google API or a PSC Producer Service Attachment. An example value is: asia-northeast3-cloudkms.googleapis.com. Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the network endpoint group is located. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `serverlessDeployment` | NetworkEndpointGroupServerlessDeployment | Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine, cloudFunction orserverlessDeployment may be set. |
| `size` | integer (int32) | Output only. \[Output only\] Number of network endpoints in the network endpoint group. |
| `subnetwork` | string | Optional URL of the subnetwork to which all network endpoints in the NEG belong. |
| `type` | string enum | Specify the type of this network endpoint group. OnlyLOAD_BALANCING is valid for now. Values: `LOAD_BALANCING`. |
| `zone` | string | Output only. \[Output Only\] The URL of thezone where the network endpoint group is located. |

### `NetworkEndpointGroup` (beta) fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Metadata defined as annotations on the network endpoint group. |
| `appEngine` | NetworkEndpointGroupAppEngine | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudFunction` | NetworkEndpointGroupCloudFunction | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudRun` | NetworkEndpointGroupCloudRun | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultPort` | integer (int32) | The default port used if the port number is not specified in the network endpoint. Optional. If the network endpoint type is either GCE_VM_IP,SERVERLESS or PRIVATE_SERVICE_CONNECT, this field must not be specified. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkEndpointGroup for network endpoint group. |
| `loadBalancer` | NetworkEndpointGroupLbNetworkEndpointGroup | This field is only valid when the network endpoint group is used for load balancing. \[Deprecated\] This field is deprecated. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the network to which all network endpoints in the NEG belong. For networkEndpointType GCE_VM_IP_PORT,GCE_VM_IP_PORTMAP or NON_GCP_PRIVATE_IP_PORT, if this field is not specified, a default network will be used. This field cannot be set for NEGs with networkEndpointType set toSERVERLESS or PRIVATE_SERVICE_CONNECT and for global NEGs. For all other network endpoint types, this field is required. |
| `networkEndpointType` | string enum | Type of network endpoints in this network endpoint group. Can be one ofGCE_VM_IP, GCE_VM_IP_PORT,NON_GCP_PRIVATE_IP_PORT, INTERNET_FQDN_PORT,INTERNET_IP_PORT, SERVERLESS,PRIVATE_SERVICE_CONNECT, GCE_VM_IP_PORTMAP. Values: `GCE_VM_IP`, `GCE_VM_IP_DEDICATED_BACKEND`, `GCE_VM_IP_PORT`, `GCE_VM_IP_PORTMAP`, `INTERNET_FQDN_PORT`, `INTERNET_IP_PORT`, `NON_GCP_PRIVATE_IP_PORT`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`. |
| `pscData` | NetworkEndpointGroupPscData (definition for this version: [`NetworkEndpointGroupPscData` (v1, preview, beta)](#networkendpointgrouppscdata)) | Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `pscTargetService` | string | The target service url used to set up private service connection to a Google API or a PSC Producer Service Attachment. An example value is: asia-northeast3-cloudkms.googleapis.com. Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the network endpoint group is located. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `serverlessDeployment` | NetworkEndpointGroupServerlessDeployment | Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine, cloudFunction orserverlessDeployment may be set. |
| `size` | integer (int32) | Output only. \[Output only\] Number of network endpoints in the network endpoint group. |
| `subnetwork` | string | Optional URL of the subnetwork to which all network endpoints in the NEG belong. |
| `zone` | string | Output only. \[Output Only\] The URL of thezone where the network endpoint group is located. |

### `NetworkEndpointGroup` (preview) fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Metadata defined as annotations on the network endpoint group. |
| `appEngine` | NetworkEndpointGroupAppEngine | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudFunction` | NetworkEndpointGroupCloudFunction | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `cloudRun` | NetworkEndpointGroupCloudRun | Optional. Only valid when networkEndpointType isSERVERLESS. Only one of cloudRun,appEngine or cloudFunction may be set. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultPort` | integer (int32) | The default port used if the port number is not specified in the network endpoint. Optional. If the network endpoint type is either GCE_VM_IP,SERVERLESS or PRIVATE_SERVICE_CONNECT, this field must not be specified. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkEndpointGroup for network endpoint group. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the network to which all network endpoints in the NEG belong. For networkEndpointType GCE_VM_IP_PORT,GCE_VM_IP_PORTMAP or NON_GCP_PRIVATE_IP_PORT, if this field is not specified, a default network will be used. This field cannot be set for NEGs with networkEndpointType set toSERVERLESS or PRIVATE_SERVICE_CONNECT and for global NEGs. For all other network endpoint types, this field is required. |
| `networkAttachment` | string | Optional. The URL of the network attachment that this resource belongs to.projects/{project}/regions/{region_name}/networkAttachments/{network_attachment_name}. |
| `networkEndpointType` | string enum | Type of network endpoints in this network endpoint group. Can be one ofGCE_VM_IP, GCE_VM_IP_PORT,NON_GCP_PRIVATE_IP_PORT, INTERNET_FQDN_PORT,INTERNET_IP_PORT, SERVERLESS,PRIVATE_SERVICE_CONNECT, GCE_VM_IP_PORTMAP. Values: `GCE_VM_IP`, `GCE_VM_IP_DEDICATED_BACKEND`, `GCE_VM_IP_PORT`, `GCE_VM_IP_PORTMAP`, `INTERNET_FQDN_PORT`, `INTERNET_IP_PORT`, `NON_GCP_PRIVATE_IP_PORT`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`. |
| `pscData` | NetworkEndpointGroupPscData (definition for this version: [`NetworkEndpointGroupPscData` (v1, preview, beta)](#networkendpointgrouppscdata)) | Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `pscTargetService` | string | The target service url used to set up private service connection to a Google API or a PSC Producer Service Attachment. An example value is: asia-northeast3-cloudkms.googleapis.com. Optional. Only valid when networkEndpointType isPRIVATE_SERVICE_CONNECT. |
| `region` | string | Output only. \[Output Only\] The URL of theregion where the network endpoint group is located. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `serviceClassId` | string | Optional. The service class ID associated with this resource. Can only be used with network_attachment. It is not possible to use on its own; however, network_attachment can be used without service_class_id. |
| `size` | integer (int32) | Output only. \[Output only\] Number of network endpoints in the network endpoint group. |
| `subnetwork` | string | Optional URL of the subnetwork to which all network endpoints in the NEG belong. |
| `zone` | string | Output only. \[Output Only\] The URL of thezone where the network endpoint group is located. |

### `NetworkEndpointGroupAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NetworkEndpointGroupsScopedList>` | A list of NetworkEndpointGroupsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#networkEndpointGroupAggregatedList for aggregated lists of network endpoint groups. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkEndpointGroupAppEngine` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | Optional serving service. The service name is case-sensitive and must be 1-63 characters long. Example value: default, my-service. |
| `urlMask` | string | An URL mask is one of the main components of the Cloud Function. A template to parse service and version fields from a request URL. URL mask allows for routing to multiple App Engine services without having to create multiple Network Endpoint Groups and backend services. For example, the request URLsfoo1-dot-appname.appspot.com/v1 andfoo1-dot-appname.appspot.com/v2 can be backed by the same Serverless NEG with URL mask<service>-dot-appname.appspot.com/<version>. The URL mask will parse them to { service = "foo1", version = "v1" } and { service = "foo1", version = "v2" } respectively. |
| `version` | string | Optional serving version. The version name is case-sensitive and must be 1-100 characters long. Example value: v1, v2. |

### `NetworkEndpointGroupCloudFunction` fields

| Field | Type | Description |
|---|---|---|
| `function` | string | A user-defined name of the Cloud Function. The function name is case-sensitive and must be 1-63 characters long. Example value: func1. |
| `urlMask` | string | An URL mask is one of the main components of the Cloud Function. A template to parse function field from a request URL. URL mask allows for routing to multiple Cloud Functions without having to create multiple Network Endpoint Groups and backend services. For example, request URLs mydomain.com/function1 andmydomain.com/function2 can be backed by the same Serverless NEG with URL mask /<function>. The URL mask will parse them to { function = "function1" } and{ function = "function2" } respectively. |

### `NetworkEndpointGroupCloudRun` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | Cloud Run service is the main resource of Cloud Run. The service must be 1-63 characters long, and comply withRFC1035. Example value: "run-service". |
| `tag` | string | Optional Cloud Run tag represents the "named-revision" to provide additional fine-grained traffic routing information. The tag must be 1-63 characters long, and comply withRFC1035. Example value: "revision-0010". |
| `urlMask` | string | An URL mask is one of the main components of the Cloud Function. A template to parse <service> and<tag> fields from a request URL. URL mask allows for routing to multiple Run services without having to create multiple network endpoint groups and backend services. For example, request URLs foo1.domain.com/bar1 andfoo1.domain.com/bar2 can be backed by the same Serverless Network Endpoint Group (NEG) with URL mask<tag>.domain.com/<service>. The URL mask will parse them to { service="bar1", tag="foo1" } and { service="bar2", tag="foo2" } respectively. |

### `NetworkEndpointGroupLbNetworkEndpointGroup` fields

| Field | Type | Description |
|---|---|---|
| `defaultPort` | integer (int32) | The default port used if the port number is not specified in the network endpoint. If the network endpoint type is either GCE_VM_IP,SERVERLESS or PRIVATE_SERVICE_CONNECT, this field must not be specified. \[Deprecated\] This field is deprecated. |
| `network` | string | The URL of the network to which all network endpoints in the NEG belong. For networkEndpointType GCE_VM_IP_PORT,GCE_VM_IP_PORTMAP or NON_GCP_PRIVATE_IP_PORT, if this field is not specified, a default network will be used. This field cannot be set for NEGs with networkEndpointType set toSERVERLESS or PRIVATE_SERVICE_CONNECT and for global NEGs. For all other network endpoint types, this field is required. \[Deprecated\] This field is deprecated. |
| `subnetwork` | string | Optional URL of the subnetwork to which all network endpoints in the NEG belong. \[Deprecated\] This field is deprecated. |
| `zone` | string | Output only. \[Output Only\] The URL of thezone where the network endpoint group is located. \[Deprecated\] This field is deprecated. |

### `NetworkEndpointGroupList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NetworkEndpointGroup>` (definitions by version: [`NetworkEndpointGroup` (v1)](#networkendpointgroup), [`NetworkEndpointGroup` (preview)](#networkendpointgroup-preview), [`NetworkEndpointGroup` (beta)](#networkendpointgroup-beta), [`NetworkEndpointGroup` (alpha)](#networkendpointgroup-alpha)) | A list of NetworkEndpointGroup resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#networkEndpointGroupList for network endpoint group lists. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkEndpointGroupPscData` fields

| Field | Type | Description |
|---|---|---|
| `consumerPscAddress` | string | Output only. \[Output Only\] Address allocated from given subnetwork for PSC. This IP address acts as a VIP for a PSC NEG, allowing it to act as an endpoint in L7 PSC-XLB. |
| `producerPort` | integer (int32) | The psc producer port is used to connect PSC NEG with specific port on the PSC Producer side; should only be used for the PRIVATE_SERVICE_CONNECT NEG type |
| `pscConnectionId` | string (uint64) | Output only. \[Output Only\] The PSC connection id of the PSC Network Endpoint Group Consumer. |
| `pscConnectionStatus` | string enum | Output only. \[Output Only\] The connection status of the PSC Forwarding Rule. Values: `ACCEPTED`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `STATUS_UNSPECIFIED`. |

### `NetworkEndpointGroupPscData` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `consumerPscAddress` | string | Output only. \[Output Only\] Address allocated from given subnetwork for PSC. This IP address acts as a VIP for a PSC NEG, allowing it to act as an endpoint in L7 PSC-XLB. |
| `producerPort` | integer (int32) | The psc producer port is used to connect PSC NEG with specific port on the PSC Producer side; should only be used for the PRIVATE_SERVICE_CONNECT NEG type |
| `pscConnectionId` | string (uint64) | Output only. \[Output Only\] The PSC connection id of the PSC Network Endpoint Group Consumer. |
| `pscConnectionStatus` | string enum | Output only. \[Output Only\] The connection status of the PSC Forwarding Rule. Values: `ACCEPTED`, `ACCEPTED_LIMITED_CAPACITY`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `STATUS_UNSPECIFIED`. |

### `NetworkEndpointGroupServerlessDeployment` fields

| Field | Type | Description |
|---|---|---|
| `platform` | string | The platform of the backend target(s) of this NEG. The only supported value is API Gateway: apigateway.googleapis.com. |
| `resource` | string | The user-defined name of the workload/instance. This value must be provided explicitly or in the urlMask. The resource identified by this value is platform-specific and is as follows: 1. API Gateway: The gateway ID 2. App Engine: The service name 3. Cloud Functions: The function name 4. Cloud Run: The service name |
| `urlMask` | string | An URL mask is one of the main components of the Cloud Function. A template to parse platform-specific fields from a request URL. URL mask allows for routing to multiple resources on the same serverless platform without having to create multiple Network Endpoint Groups and backend resources. The fields parsed by this template are platform-specific and are as follows: 1. API Gateway: The gateway ID 2. App Engine: The service and version 3. Cloud Functions: The function name 4. Cloud Run: The service and tag |
| `version` | string | The optional resource version. The version identified by this value is platform-specific and is follows: 1. API Gateway: Unused 2. App Engine: The service version 3. Cloud Functions: Unused 4. Cloud Run: The service tag |

### `NetworkEndpointGroupsAttachEndpointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpoints` | `array<NetworkEndpoint>` | The list of network endpoints to be attached. |

### `NetworkEndpointGroupsDetachEndpointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpoints` | `array<NetworkEndpoint>` | The list of network endpoints to be detached. |

### `NetworkEndpointGroupsListEndpointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `healthStatus` | string enum | Optional query parameter for showing the health status of each network endpoint. Valid options are SKIP or SHOW. If you don't specify this parameter, the health status of network endpoints will not be provided. Values: `SHOW`, `SKIP`. |

### `NetworkEndpointGroupsListEndpointsRequest` (beta) fields

| Field | Type | Description |
|---|---|---|
| `endpointFilters` | `array<NetworkEndpointGroupsListEndpointsRequestNetworkEndpointFilter>` | Optional list of endpoints to query. This is a more efficient but also limited version of filter parameter. Endpoints in the filter must have ip_address and port fields populated, other fields are not supported. |
| `healthStatus` | string enum | Optional query parameter for showing the health status of each network endpoint. Valid options are SKIP or SHOW. If you don't specify this parameter, the health status of network endpoints will not be provided. Values: `SHOW`, `SKIP`. |

### `NetworkEndpointGroupsListEndpointsRequestNetworkEndpointFilter` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpoint` | NetworkEndpoint | — |

### `NetworkEndpointGroupsListNetworkEndpoints` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NetworkEndpointWithHealthStatus>` | A list of NetworkEndpointWithHealthStatus resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#networkEndpointGroupsListNetworkEndpoints for the list of network endpoints in the specified network endpoint group. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkEndpointGroupsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `networkEndpointGroups` | `array<NetworkEndpointGroup>` (definitions by version: [`NetworkEndpointGroup` (v1)](#networkendpointgroup), [`NetworkEndpointGroup` (preview)](#networkendpointgroup-preview), [`NetworkEndpointGroup` (beta)](#networkendpointgroup-beta), [`NetworkEndpointGroup` (alpha)](#networkendpointgroup-alpha)) | Output only. \[Output Only\] The list ofnetwork endpoint groups that are contained in this scope. |
| `warning` | object | Output only. \[Output Only\] An informational warning that replaces the list of network endpoint groups when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkEndpointWithHealthStatus` fields

| Field | Type | Description |
|---|---|---|
| `healths` | `array<HealthStatusForNetworkEndpoint>` | Output only. \[Output only\] The health status of network endpoint. Optional. Displayed only if the network endpoint has centralized health checking configured. |
| `networkEndpoint` | NetworkEndpoint | Output only. \[Output only\] The network endpoint. |

### `NetworkFirewallPolicyAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, FirewallPoliciesScopedList>` | A list of FirewallPoliciesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#networkFirewallPoliciesAggregatedList for lists of network firewall policies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkInterface` fields

| Field | Type | Description |
|---|---|---|
| `accessConfigs` | `array<AccessConfig>` (definition for this version: [`AccessConfig` (v1, preview)](./compute-1.md#accessconfig)) | An array of configurations for this interface. Currently, only one access config, ONE_TO_ONE_NAT, is supported. If there are noaccessConfigs specified, then this instance will have no external internet access. |
| `aliasIpRanges` | `array<AliasIpRange>` (definition for this version: [`AliasIpRange` (v1, preview)](./compute-1.md#aliasiprange)) | An array of alias IP ranges for this network interface. You can only specify this field for network interfaces in VPC networks. |
| `aliasIpv6Ranges` | `array<AliasIpRange>` (definition for this version: [`AliasIpRange` (v1, preview)](./compute-1.md#aliasiprange)) | An array of alias IPv6 ranges for this network interface. You can only specify this field for network interfaces in VPC networks. |
| `enableVpcScopedDns` | boolean | Optional. If true, DNS resolution will be enabled over this interface. Only valid with network_attachment. |
| `fingerprint` | string (byte) | Fingerprint hash of contents stored in this network interface. This field will be ignored when inserting an Instance or adding a NetworkInterface. An up-to-date fingerprint must be provided in order to update theNetworkInterface. The request will fail with error400 Bad Request if the fingerprint is not provided, or412 Precondition Failed if the fingerprint is out of date. |
| `igmpQuery` | string enum | Indicate whether igmp query is enabled on the network interface or not. If enabled, also indicates the version of IGMP supported. Values: `IGMP_QUERY_DISABLED`, `IGMP_QUERY_V2`. |
| `internalIpv6PrefixLength` | integer (int32) | The prefix length of the primary internal IPv6 range. |
| `ipv6AccessConfigs` | `array<AccessConfig>` (definition for this version: [`AccessConfig` (v1, preview)](./compute-1.md#accessconfig)) | An array of IPv6 access configurations for this interface. Currently, only one IPv6 access config, DIRECT_IPV6, is supported. If there is no ipv6AccessConfig specified, then this instance will have no external IPv6 Internet access. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] One of EXTERNAL, INTERNAL to indicate whether the IP can be accessed from the Internet. This field is always inherited from its subnetwork. Valid only if stackType is IPV4_IPV6. Values: `EXTERNAL`, `INTERNAL`. |
| `ipv6Address` | string | An IPv6 internal network address for this network interface. To use a static internal IP address, it must be unused and in the same region as the instance's zone. If not specified, Google Cloud will automatically assign an internal IPv6 address from the instance's subnetwork. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkInterface for network interfaces. |
| `name` | string | \[Output Only\] The name of the network interface, which is generated by the server. For a VM, the network interface uses the nicN naming format. Where N is a value between 0 and7. The default interface value is nic0. |
| `network` | string | URL of the VPC network resource for this instance. When creating an instance, if neither the network nor the subnetwork is specified, the default network global/networks/default is used. If the selected project doesn't have the default network, you must specify a network or subnet. If the network is not specified but the subnetwork is specified, the network is inferred. If you specify this property, you can specify the network as a full or partial URL. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/global/networks/network - projects/project/global/networks/network - global/networks/default |
| `networkAttachment` | string | The URL of the network attachment that this interface should connect to in the following format: projects/{project_number}/regions/{region_name}/networkAttachments/{network_attachment_name}. |
| `networkIP` | string | An IPv4 internal IP address to assign to the instance for this network interface. If not specified by the user, an unused internal IP is assigned by the system. |
| `nicType` | string enum | The type of vNIC to be used on this interface. This may be gVNIC or VirtioNet. Values: `GVNIC`, `IDPF`, `IRDMA`, `MRDMA`, `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`. |
| `parentNicName` | string | Name of the parent network interface of a dynamic network interface. |
| `queueCount` | integer (int32) | The networking queue count that's specified by users for the network interface. Both Rx and Tx queues will be set to this number. It'll be empty if not specified by the users. |
| `serviceClassId` | string | Optional. Producer Service's Service class Id for the region of this network interface. Can only be used with network_attachment. It is not possible to use on its own however, network_attachment can be used without service_class_id. |
| `stackType` | string enum | The stack type for this network interface. To assign only IPv4 addresses, use IPV4_ONLY. To assign both IPv4 and IPv6 addresses, useIPV4_IPV6. If not specified, IPV4_ONLY is used. This field can be both set at instance creation and update network interface operations. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `subnetwork` | string | The URL of the Subnetwork resource for this instance. If the network resource is inlegacy mode, do not specify this field. If the network is in auto subnet mode, specifying the subnetwork is optional. If the network is in custom subnet mode, specifying the subnetwork is required. If you specify this field, you can specify the subnetwork as a full or partial URL. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/regions/region/subnetworks/subnetwork - regions/region/subnetworks/subnetwork |
| `vlan` | integer (int32) | VLAN tag of a dynamic network interface, must be an integer in the range from 2 to 255 inclusively. |

### `NetworkInterface` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `accessConfigs` | `array<AccessConfig>` (definition for this version: [`AccessConfig` (alpha)](./compute-1.md#accessconfig-alpha)) | An array of configurations for this interface. Currently, only one access config, ONE_TO_ONE_NAT, is supported. If there are noaccessConfigs specified, then this instance will have no external internet access. |
| `aliasIpRanges` | `array<AliasIpRange>` (definition for this version: [`AliasIpRange` (beta, alpha)](./compute-1.md#aliasiprange-beta)) | An array of alias IP ranges for this network interface. You can only specify this field for network interfaces in VPC networks. |
| `aliasIpv6Ranges` | `array<AliasIpRange>` (definition for this version: [`AliasIpRange` (beta, alpha)](./compute-1.md#aliasiprange-beta)) | An array of alias IPv6 ranges for this network interface. You can only specify this field for network interfaces in VPC networks. |
| `dns64Eligible` | boolean | If true, this network interface is eligible for DNS64. This field is only supported for dual-stack (IPV4_IPV6) network interfaces. |
| `enableVpcScopedDns` | boolean | Optional. If true, DNS resolution will be enabled over this interface. Only valid with network_attachment. |
| `fingerprint` | string (byte) | Fingerprint hash of contents stored in this network interface. This field will be ignored when inserting an Instance or adding a NetworkInterface. An up-to-date fingerprint must be provided in order to update theNetworkInterface. The request will fail with error400 Bad Request if the fingerprint is not provided, or412 Precondition Failed if the fingerprint is out of date. |
| `igmpQuery` | string enum | Indicate whether igmp query is enabled on the network interface or not. If enabled, also indicates the version of IGMP supported. Values: `IGMP_QUERY_DISABLED`, `IGMP_QUERY_V2`. |
| `internalIpv6PrefixLength` | integer (int32) | The prefix length of the primary internal IPv6 range. |
| `internalNicLoadBalancingIpv6Address` | string | \[Output Only\] This field specifies the internal IPv6 network address assigned to the CX9 Network Interface Card, which facilitates the routing of traffic between NICs. For any single CX9 Network Interface Card, the identical internalNicLoadBalancingIpv6Address is assigned across all four associated ports. |
| `internalNicLoadBalancingIpv6PrefixLength` | integer (int32) | \[Output Only\] The prefix length of the internal IPv6 Nic load balancing prefix. |
| `ipv6AccessConfigs` | `array<AccessConfig>` (definition for this version: [`AccessConfig` (alpha)](./compute-1.md#accessconfig-alpha)) | An array of IPv6 access configurations for this interface. Currently, only one IPv6 access config, DIRECT_IPV6, is supported. If there is no ipv6AccessConfig specified, then this instance will have no external IPv6 Internet access. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] One of EXTERNAL, INTERNAL to indicate whether the IP can be accessed from the Internet. This field is always inherited from its subnetwork. Valid only if stackType is IPV4_IPV6. Values: `EXTERNAL`, `INTERNAL`. |
| `ipv6Address` | string | An IPv6 internal network address for this network interface. To use a static internal IP address, it must be unused and in the same region as the instance's zone. If not specified, Google Cloud will automatically assign an internal IPv6 address from the instance's subnetwork. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkInterface for network interfaces. |
| `macAddress` | string | Output only. \[Output Only\] MAC address assigned to this network interface. |
| `name` | string | \[Output Only\] The name of the network interface, which is generated by the server. For a VM, the network interface uses the nicN naming format. Where N is a value between 0 and7. The default interface value is nic0. |
| `nat64Eligible` | boolean | If true, this network interface is eligible for NAT64. This field is only supported for dual-stack (IPV4_IPV6) network interfaces. |
| `network` | string | URL of the VPC network resource for this instance. When creating an instance, if neither the network nor the subnetwork is specified, the default network global/networks/default is used. If the selected project doesn't have the default network, you must specify a network or subnet. If the network is not specified but the subnetwork is specified, the network is inferred. If you specify this property, you can specify the network as a full or partial URL. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/global/networks/network - projects/project/global/networks/network - global/networks/default |
| `networkAttachment` | string | The URL of the network attachment that this interface should connect to in the following format: projects/{project_number}/regions/{region_name}/networkAttachments/{network_attachment_name}. |
| `networkIP` | string | An IPv4 internal IP address to assign to the instance for this network interface. If not specified by the user, an unused internal IP is assigned by the system. |
| `nicType` | string enum | The type of vNIC to be used on this interface. This may be gVNIC or VirtioNet. Values: `GVNIC`, `IDPF`, `IRDMA`, `MRDMA`, `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`. |
| `parentNicName` | string | Name of the parent network interface of a dynamic network interface. |
| `queueCount` | integer (int32) | The networking queue count that's specified by users for the network interface. Both Rx and Tx queues will be set to this number. It'll be empty if not specified by the users. |
| `serviceClassId` | string | Optional. Producer Service's Service class Id for the region of this network interface. Can only be used with network_attachment. It is not possible to use on its own however, network_attachment can be used without service_class_id. |
| `stackType` | string enum | The stack type for this network interface. To assign only IPv4 addresses, use IPV4_ONLY. To assign both IPv4 and IPv6 addresses, useIPV4_IPV6. If not specified, IPV4_ONLY is used. This field can be both set at instance creation and update network interface operations. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `subinterfaces` | `array<NetworkInterfaceSubInterface>` | SubInterfaces help enable L2 communication for the instance over subnetworks that support L2. Every network interface will get a default untagged (vlan not specified) subinterface. Users can specify additional tagged subinterfaces which are sub-fields to the Network Interface. |
| `subnetwork` | string | The URL of the Subnetwork resource for this instance. If the network resource is inlegacy mode, do not specify this field. If the network is in auto subnet mode, specifying the subnetwork is optional. If the network is in custom subnet mode, specifying the subnetwork is required. If you specify this field, you can specify the subnetwork as a full or partial URL. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/regions/region/subnetworks/subnetwork - regions/region/subnetworks/subnetwork |
| `vlan` | integer (int32) | VLAN tag of a dynamic network interface, must be an integer in the range from 2 to 255 inclusively. |

### `NetworkInterface` (beta) fields

| Field | Type | Description |
|---|---|---|
| `accessConfigs` | `array<AccessConfig>` (definition for this version: [`AccessConfig` (beta)](./compute-1.md#accessconfig-beta)) | An array of configurations for this interface. Currently, only one access config, ONE_TO_ONE_NAT, is supported. If there are noaccessConfigs specified, then this instance will have no external internet access. |
| `aliasIpRanges` | `array<AliasIpRange>` (definition for this version: [`AliasIpRange` (beta, alpha)](./compute-1.md#aliasiprange-beta)) | An array of alias IP ranges for this network interface. You can only specify this field for network interfaces in VPC networks. |
| `aliasIpv6Ranges` | `array<AliasIpRange>` (definition for this version: [`AliasIpRange` (beta, alpha)](./compute-1.md#aliasiprange-beta)) | An array of alias IPv6 ranges for this network interface. You can only specify this field for network interfaces in VPC networks. |
| `enableVpcScopedDns` | boolean | Optional. If true, DNS resolution will be enabled over this interface. Only valid with network_attachment. |
| `fingerprint` | string (byte) | Fingerprint hash of contents stored in this network interface. This field will be ignored when inserting an Instance or adding a NetworkInterface. An up-to-date fingerprint must be provided in order to update theNetworkInterface. The request will fail with error400 Bad Request if the fingerprint is not provided, or412 Precondition Failed if the fingerprint is out of date. |
| `igmpQuery` | string enum | Indicate whether igmp query is enabled on the network interface or not. If enabled, also indicates the version of IGMP supported. Values: `IGMP_QUERY_DISABLED`, `IGMP_QUERY_V2`. |
| `internalIpv6PrefixLength` | integer (int32) | The prefix length of the primary internal IPv6 range. |
| `ipv6AccessConfigs` | `array<AccessConfig>` (definition for this version: [`AccessConfig` (beta)](./compute-1.md#accessconfig-beta)) | An array of IPv6 access configurations for this interface. Currently, only one IPv6 access config, DIRECT_IPV6, is supported. If there is no ipv6AccessConfig specified, then this instance will have no external IPv6 Internet access. |
| `ipv6AccessType` | string enum | Output only. \[Output Only\] One of EXTERNAL, INTERNAL to indicate whether the IP can be accessed from the Internet. This field is always inherited from its subnetwork. Valid only if stackType is IPV4_IPV6. Values: `EXTERNAL`, `INTERNAL`. |
| `ipv6Address` | string | An IPv6 internal network address for this network interface. To use a static internal IP address, it must be unused and in the same region as the instance's zone. If not specified, Google Cloud will automatically assign an internal IPv6 address from the instance's subnetwork. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkInterface for network interfaces. |
| `macAddress` | string | Output only. \[Output Only\] MAC address assigned to this network interface. |
| `name` | string | \[Output Only\] The name of the network interface, which is generated by the server. For a VM, the network interface uses the nicN naming format. Where N is a value between 0 and7. The default interface value is nic0. |
| `network` | string | URL of the VPC network resource for this instance. When creating an instance, if neither the network nor the subnetwork is specified, the default network global/networks/default is used. If the selected project doesn't have the default network, you must specify a network or subnet. If the network is not specified but the subnetwork is specified, the network is inferred. If you specify this property, you can specify the network as a full or partial URL. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/global/networks/network - projects/project/global/networks/network - global/networks/default |
| `networkAttachment` | string | The URL of the network attachment that this interface should connect to in the following format: projects/{project_number}/regions/{region_name}/networkAttachments/{network_attachment_name}. |
| `networkIP` | string | An IPv4 internal IP address to assign to the instance for this network interface. If not specified by the user, an unused internal IP is assigned by the system. |
| `nicType` | string enum | The type of vNIC to be used on this interface. This may be gVNIC or VirtioNet. Values: `GVNIC`, `IDPF`, `IRDMA`, `MRDMA`, `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`. |
| `parentNicName` | string | Name of the parent network interface of a dynamic network interface. |
| `queueCount` | integer (int32) | The networking queue count that's specified by users for the network interface. Both Rx and Tx queues will be set to this number. It'll be empty if not specified by the users. |
| `serviceClassId` | string | Optional. Producer Service's Service class Id for the region of this network interface. Can only be used with network_attachment. It is not possible to use on its own however, network_attachment can be used without service_class_id. |
| `stackType` | string enum | The stack type for this network interface. To assign only IPv4 addresses, use IPV4_ONLY. To assign both IPv4 and IPv6 addresses, useIPV4_IPV6. If not specified, IPV4_ONLY is used. This field can be both set at instance creation and update network interface operations. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `subnetwork` | string | The URL of the Subnetwork resource for this instance. If the network resource is inlegacy mode, do not specify this field. If the network is in auto subnet mode, specifying the subnetwork is optional. If the network is in custom subnet mode, specifying the subnetwork is required. If you specify this field, you can specify the subnetwork as a full or partial URL. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/regions/region/subnetworks/subnetwork - regions/region/subnetworks/subnetwork |
| `vlan` | integer (int32) | VLAN tag of a dynamic network interface, must be an integer in the range from 2 to 255 inclusively. |

### `NetworkInterfaceSubInterface` fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | An IPv4 internal IP address to assign to the instance for this subinterface. If specified, ip_allocation_mode should be set to ALLOCATE_IP. |
| `ipAllocationMode` | string enum | — Values: `ALLOCATE_IP`, `DO_NOT_ALLOCATE_IP`, `UNSPECIFIED`. |
| `subnetwork` | string | If specified, this subnetwork must belong to the same network as that of the network interface. If not specified the subnet of network interface will be used. If you specify this property, you can specify the subnetwork as a full or partial URL. For example, the following are all valid URLs: - https://www.googleapis.com/compute/v1/projects/project/regions/region/subnetworks/subnetwork - regions/region/subnetworks/subnetwork |
| `vlan` | integer (int32) | VLAN tag. Should match the VLAN(s) supported by the subnetwork to which this subinterface is connecting. |

### `NetworkList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Network>` (definitions by version: [`Network` (v1)](#network), [`Network` (preview)](#network-preview), [`Network` (beta)](#network-beta), [`Network` (alpha)](#network-alpha)) | A list of Network resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#networkList for lists of networks. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkLocationBinding` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Output only. \[Output Only\] An optional textual description of the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkLocationBinding for network location bindings. |
| `name` | string | Output only. \[Output Only\] Name of the resource. The name is generated by the server when the associated network is created. |
| `network` | string | Output only. \[Output Only\] The network this network location binding belongs to. |
| `region` | string | Output only. \[Output Only\] URL of the region where the network location binding resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `state` | string enum | Output only. \[Output Only\] State of the binding. Values: `BINDING_STATE_BOUND`, `BINDING_STATE_UNBOUND`. |
| `status` | NetworkLocationBindingStatus | Output only. \[Output Only\] Status and derived information about the network location binding. |

### `NetworkLocationBindingList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Server-defined ETag for optimistic concurrency control. |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NetworkLocationBinding>` | A list of NetworkLocationBinding resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkLocationBindingList for a list of network location bindings. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkLocationBindingStatus` fields

| Field | Type | Description |
|---|---|---|
| `bindingType` | string enum | Output only. \[Output Only\] Indicates whether a single cluster, specific clusters, or all clusters are allowed for instance creation. Values: `BINDING_TYPE_ALL_CLUSTERS`, `BINDING_TYPE_MULTI_CLUSTERS`, `BINDING_TYPE_SINGLE_CLUSTER`. |
| `zonalBindings` | `map<string, NetworkLocationBindingZonalBinding>` | Output only. \[Output Only\] The mapping of zones to their binding information, keyed by the zone, e.g. zones/us-central1-a. |

### `NetworkLocationBindingZonalBinding` fields

| Field | Type | Description |
|---|---|---|
| `prodClusters` | `array<string>` | Output only. \[Output Only\] Prod cluster names in the zone that this network could schedule instances in. |

### `NetworkParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. |

### `NetworkPeering` fields

| Field | Type | Description |
|---|---|---|
| `autoCreateRoutes` | boolean | This field will be deprecated soon. Use theexchange_subnet_routes field instead. Indicates whether full mesh connectivity is created and managed automatically between peered networks. Currently this field should always be true since Google Compute Engine will automatically create and manage subnetwork routes between two networks when peering state isACTIVE. |
| `connectionStatus` | NetworkPeeringConnectionStatus | Output only. \[Output Only\] The effective state of the peering connection as a whole. |
| `exchangeSubnetRoutes` | boolean | Indicates whether full mesh connectivity is created and managed automatically between peered networks. Currently this field should always be true since Google Compute Engine will automatically create and manage subnetwork routes between two networks when peering state isACTIVE. |
| `exportCustomRoutes` | boolean | Whether to export the custom routes to peer network. The default value is false. |
| `exportSubnetRoutesWithPublicIp` | boolean | Whether subnet routes with public IP range are exported. The default value is true, all subnet routes are exported.IPv4 special-use ranges are always exported to peers and are not controlled by this field. |
| `importCustomRoutes` | boolean | Whether to import the custom routes from peer network. The default value is false. |
| `importSubnetRoutesWithPublicIp` | boolean | Whether subnet routes with public IP range are imported. The default value is false.IPv4 special-use ranges are always imported from peers and are not controlled by this field. |
| `name` | string | Name of this peering. Provided by the client when the peering is created. The name must comply withRFC1035. Specifically, the name must be 1-63 characters long and match regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all the following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the peer network. It can be either full URL or partial URL. The peer network may belong to a different project. If the partial URL does not contain project, it is assumed that the peer network is in the same project as the current network. |
| `peerMtu` | integer (int32) | Output only. \[Output Only\] Maximum Transmission Unit in bytes of the peer network. |
| `stackType` | string enum | Which IP version(s) of traffic and routes are allowed to be imported or exported between peer networks. The default value is IPV4_ONLY. Values: `IPV4_IPV6`, `IPV4_ONLY`. |
| `state` | string enum | Output only. \[Output Only\] State for the peering. Values: `ACTIVE`, `INACTIVE`. |
| `stateDetails` | string | Output only. \[Output Only\] Details about the current state of the peering. |
| `updateStrategy` | string enum | The update strategy determines the semantics for updates and deletes to the peering connection configuration. Values: `CONSENSUS`, `INDEPENDENT`, `UNSPECIFIED`. |

### `NetworkPeering` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `advertisePeerSubnetsViaRouters` | boolean | Whether Cloud Routers in this network can automatically advertise subnets from the peer network. |
| `autoCreateRoutes` | boolean | This field will be deprecated soon. Use theexchange_subnet_routes field instead. Indicates whether full mesh connectivity is created and managed automatically between peered networks. Currently this field should always be true since Google Compute Engine will automatically create and manage subnetwork routes between two networks when peering state isACTIVE. |
| `connectionStatus` | NetworkPeeringConnectionStatus | Output only. \[Output Only\] The effective state of the peering connection as a whole. |
| `exchangeSubnetRoutes` | boolean | Indicates whether full mesh connectivity is created and managed automatically between peered networks. Currently this field should always be true since Google Compute Engine will automatically create and manage subnetwork routes between two networks when peering state isACTIVE. |
| `exportCustomRoutes` | boolean | Whether to export the custom routes to peer network. The default value is false. |
| `exportSubnetRoutesWithPublicIp` | boolean | Whether subnet routes with public IP range are exported. The default value is true, all subnet routes are exported.IPv4 special-use ranges are always exported to peers and are not controlled by this field. |
| `importCustomRoutes` | boolean | Whether to import the custom routes from peer network. The default value is false. |
| `importSubnetRoutesWithPublicIp` | boolean | Whether subnet routes with public IP range are imported. The default value is false.IPv4 special-use ranges are always imported from peers and are not controlled by this field. |
| `name` | string | Name of this peering. Provided by the client when the peering is created. The name must comply withRFC1035. Specifically, the name must be 1-63 characters long and match regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`. The first character must be a lowercase letter, and all the following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the peer network. It can be either full URL or partial URL. The peer network may belong to a different project. If the partial URL does not contain project, it is assumed that the peer network is in the same project as the current network. |
| `peerMtu` | integer (int32) | Output only. \[Output Only\] Maximum Transmission Unit in bytes of the peer network. |
| `stackType` | string enum | Which IP version(s) of traffic and routes are allowed to be imported or exported between peer networks. The default value is IPV4_ONLY. Values: `IPV4_IPV6`, `IPV4_ONLY`. |
| `state` | string enum | Output only. \[Output Only\] State for the peering. Values: `ACTIVE`, `INACTIVE`, `NCC_MIGRATION_COMPLETE`, `NCC_MIGRATION_IN_PROGRESS`. |
| `stateDetails` | string | Output only. \[Output Only\] Details about the current state of the peering. |
| `updateStrategy` | string enum | The update strategy determines the semantics for updates and deletes to the peering connection configuration. Values: `CONSENSUS`, `INDEPENDENT`, `UNSPECIFIED`. |

### `NetworkPeeringConnectionStatus` fields

| Field | Type | Description |
|---|---|---|
| `consensusState` | NetworkPeeringConnectionStatusConsensusState | The consensus state contains information about the status of update and delete for a consensus peering connection. |
| `trafficConfiguration` | NetworkPeeringConnectionStatusTrafficConfiguration | The active connectivity settings for the peering connection based on the settings of the network peerings. |
| `updateStrategy` | string enum | The update strategy determines the update/delete semantics for this peering connection. Values: `CONSENSUS`, `INDEPENDENT`, `UNSPECIFIED`. |

### `NetworkPeeringConnectionStatusConsensusState` fields

| Field | Type | Description |
|---|---|---|
| `deleteStatus` | string enum | The status of the delete request. Values: `DELETE_ACKNOWLEDGED`, `DELETE_STATUS_UNSPECIFIED`, `LOCAL_CANCEL_REQUESTED`, `LOCAL_DELETE_REQUESTED`, `PEER_CANCEL_REQUESTED`, `PEER_DELETE_REQUESTED`. |
| `updateStatus` | string enum | The status of the update request. Values: `IN_SYNC`, `PENDING_LOCAL_ACKNOWLEDMENT`, `PENDING_PEER_ACKNOWLEDGEMENT`, `UPDATE_STATUS_UNSPECIFIED`. |

### `NetworkPeeringConnectionStatusTrafficConfiguration` fields

| Field | Type | Description |
|---|---|---|
| `exportCustomRoutesToPeer` | boolean | Whether custom routes are being exported to the peer network. |
| `exportSubnetRoutesWithPublicIpToPeer` | boolean | Whether subnet routes with public IP ranges are being exported to the peer network. |
| `importCustomRoutesFromPeer` | boolean | Whether custom routes are being imported from the peer network. |
| `importSubnetRoutesWithPublicIpFromPeer` | boolean | Whether subnet routes with public IP ranges are being imported from the peer network. |
| `stackType` | string enum | Which IP version(s) of traffic and routes are being imported or exported between peer networks. Values: `IPV4_IPV6`, `IPV4_ONLY`. |

### `NetworkPerformanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `totalEgressBandwidthTier` | string enum | — Values: `DEFAULT`, `TIER_1`. |

### `NetworkPerformanceConfig` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `externalIpEgressBandwidthTier` | string enum | — Values: `DEFAULT`, `TIER_1`. |
| `totalEgressBandwidthTier` | string enum | — Values: `DEFAULT`, `TIER_1`. |

### `NetworkPoliciesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `networkPolicies` | `array<NetworkPolicy>` | A list of network policies contained in this scope. |
| `warning` | object | Informational warning which replaces the list of network policies when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkPolicy` fields

| Field | Type | Description |
|---|---|---|
| `associations` | `array<NetworkPolicyAssociation>` | Output only. \[Output Only\] A list of associations that belong to this network policy. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#networkPolicy for network policies |
| `name` | string | Name of the resource. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional network policy resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `ruleTupleCount` | integer (int32) | Output only. \[Output Only\] Total count of all network policy rule tuples. A network policy can not exceed a set number of tuples. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `trafficClassificationRules` | `array<NetworkPolicyTrafficClassificationRule>` | Output only. \[Output Only\] A list of traffic classification rules that belong to this policy. |

### `NetworkPolicyAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NetworkPoliciesScopedList>` | A list of NetworkPoliciesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#networkPolicyAggregatedList for lists of network policies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkPolicyAssociation` fields

| Field | Type | Description |
|---|---|---|
| `attachmentTarget` | string | The target that the network policy is attached to. |
| `name` | string | The name for an association. |

### `NetworkPolicyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NetworkPolicy>` | A list of NetworkPolicy resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#networkPolicyList for lists of network policies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkPolicyTrafficClassificationRule` fields

| Field | Type | Description |
|---|---|---|
| `action` | NetworkPolicyTrafficClassificationRuleAction | The Action to perform when the client connection triggers the rule. |
| `description` | string | An optional description for this resource. |
| `disabled` | boolean | Denotes whether the network policy rule is disabled. When set to true, the network policy rule is not enforced and traffic behaves as if it did not exist. If this is unspecified, the network policy rule will be enabled. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#networkPolicyTrafficClassificationRule for network policy traffic classification rules |
| `match` | NetworkPolicyTrafficClassificationRuleMatcher (definitions by version: [`NetworkPolicyTrafficClassificationRuleMatcher` (beta)](#networkpolicytrafficclassificationrulematcher), [`NetworkPolicyTrafficClassificationRuleMatcher` (alpha)](#networkpolicytrafficclassificationrulematcher-alpha)) | A match condition that outgoing traffic is evaluated against. If it evaluates to true, the corresponding 'action' is enforced. |
| `priority` | integer (int32) | An integer indicating the priority of a rule in the list. The priority must be a positive value between 1 and 2147482647. The priority values from 2147482648 to 2147483647 (1000) are reserved for system default network policy rules. Rules are evaluated from highest to lowest priority where 1 is the highest priority and 2147483647 is the lowest priority. |
| `ruleName` | string | An optional name for the rule. This field is not a unique identifier and can be updated. |
| `ruleTupleCount` | integer (int32) | Output only. \[Output Only\] Calculation of the complexity of a single network policy rule. |
| `targetSecureTags` | `array<NetworkPolicyTrafficClassificationRuleSecureTag>` | A list of secure tags that controls which instances the traffic classification rule applies to. If targetSecureTag are specified, then the traffic classification rule applies only to instances in the VPC network that have one of those EFFECTIVE secure tags, if all the targetSecureTag are in INEFFECTIVE state, then this rule will be ignored. targetSecureTag may not be set at the same time as targetServiceAccounts. If neithertargetServiceAccounts nor targetSecureTag are specified, the traffic classification rule applies to all instances on the specified network. Maximum number of target label tags allowed is 256. |
| `targetServiceAccounts` | `array<string>` | A list of service accounts indicating the sets of instances that are applied with this rule. |

### `NetworkPolicyTrafficClassificationRuleAction` fields

| Field | Type | Description |
|---|---|---|
| `dscpMode` | string enum | DSCP mode. When set to AUTO, the DSCP value will be picked automatically based on selected trafficClass. Otherwise,dscpValue needs to be explicitly specified. Values: `AUTO`, `CUSTOM`. |
| `dscpValue` | integer (int32) | Custom DSCP value from 0-63 range. |
| `trafficClass` | string enum | The traffic class that should be applied to the matching packet. Values: `TC1`, `TC2`, `TC3`, `TC4`, `TC5`, `TC6`. |
| `type` | string | Always "apply_traffic_classification" for traffic classification rules. |

### `NetworkPolicyTrafficClassificationRuleMatcher` fields

| Field | Type | Description |
|---|---|---|
| `destIpRanges` | `array<string>` | CIDR IP address range. Maximum number of destination CIDR IP ranges allowed is 5000. |
| `layer4Configs` | `array<NetworkPolicyTrafficClassificationRuleMatcherLayer4Config>` | Pairs of IP protocols and ports that the rule should match. |
| `srcIpRanges` | `array<string>` | CIDR IP address range. Maximum number of source CIDR IP ranges allowed is 5000. |

### `NetworkPolicyTrafficClassificationRuleMatcher` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `destAddressGroups` | `array<string>` | Address groups which should be matched against the traffic destination. Maximum number of destination address groups is 10. Example: projects//locations//addressGroups/. |
| `destIpRanges` | `array<string>` | CIDR IP address range. Maximum number of destination CIDR IP ranges allowed is 5000. |
| `layer4Configs` | `array<NetworkPolicyTrafficClassificationRuleMatcherLayer4Config>` | Pairs of IP protocols and ports that the rule should match. |
| `srcIpRanges` | `array<string>` | CIDR IP address range. Maximum number of source CIDR IP ranges allowed is 5000. |

### `NetworkPolicyTrafficClassificationRuleMatcherLayer4Config` fields

| Field | Type | Description |
|---|---|---|
| `ipProtocol` | string | The IP protocol to which this rule applies. The protocol type is required when creating a traffic classification rule. This value can either be one of the following well known protocol strings (tcp, udp, icmp,esp, ah, ipip,sctp), or the IP protocol number. |
| `ports` | `array<string>` | An optional list of ports to which this rule applies. This field is only applicable for UDP, TCP or SCTP protocol. Each entry must be either an integer or a range. If not specified, this rule applies to connections through any port. Example inputs include: \["22"\],\["80","443"\], and \["12345-12349"\]. |

### `NetworkPolicyTrafficClassificationRuleSecureTag` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the secure tag, created with TagManager's TagValue API. |
| `state` | string enum | Output only. \[Output Only\] State of the secure tag, either `EFFECTIVE` or `INEFFECTIVE`. A secure tag is `INEFFECTIVE` when it is deleted or its network is deleted. Values: `EFFECTIVE`, `INEFFECTIVE`, `STATE_UNSPECIFIED`. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `NetworkPolicyTrafficClassificationRuleMatcher.destAddressGroups`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `ManagedInstance.instanceFlexibilityOverride` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ManagedInstance.instanceTemplate` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ManagedInstance.tag` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ManagedInstanceInstanceHealth.healthState` (alpha) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Please use detailed_health_state field instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `detailedHealthState` (`detailed_health_state` in the description).
- Deprecated: `MetadataCredentialsFromPlugin` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `MutualTls` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `Network.IPv4Range` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated in favor of subnet mode networks."
- Deprecated: `Network.IPv4Range` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated in favor of subnet mode networks."
- Deprecated: `Network.IPv4Range` (beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated in favor of subnet mode networks."
- Deprecated: `Network.IPv4Range` (preview) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated in favor of subnet mode networks."
- Deprecated: `NetworkEndpointGroup.loadBalancer` (alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `NetworkEndpointGroup.loadBalancer` (beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `NetworkEndpointGroupLbNetworkEndpointGroup.defaultPort` (beta, alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `NetworkEndpointGroupLbNetworkEndpointGroup.network` (beta, alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `NetworkEndpointGroupLbNetworkEndpointGroup.subnetwork` (beta, alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `NetworkEndpointGroupLbNetworkEndpointGroup.zone` (beta, alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
