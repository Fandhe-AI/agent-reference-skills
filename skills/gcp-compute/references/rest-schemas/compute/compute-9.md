---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 9/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `NetworkProfile`

- NetworkProfile represents a Google managed network profile resource.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkProfileLocation`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkProfileNetworkFeatures`

- Version: v1

### `NetworkProfileNetworkFeatures` (alpha)

- Version: alpha

### `NetworkProfileNetworkFeatures` (beta)

- Version: beta

### `NetworkProfileNetworkFeatures` (preview)

- Version: preview

### `NetworkProfileNetworkFeaturesPredefinedSubnetworkRange`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkProfileProfileType`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworkProfilesListResponse`

- Contains a list of network profiles.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworkRoutingConfig`

- A routing configuration attached to a network resource. The message includes the list of routers associated with the network, and a flag indicating the type of routing behavior to enforce network-wide.
- Version: v1 (same fields in preview, beta, alpha)

### `NetworksAddPeeringRequest`

- Version: v1 (same fields in preview, beta)

### `NetworksAddPeeringRequest` (alpha)

- Version: alpha

### `NetworksCancelRequestRemovePeeringRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworksGetEffectiveFirewallsResponse`

- Version: v1 (same fields in preview)

### `NetworksGetEffectiveFirewallsResponse` (beta)

- Version: beta (same fields in alpha)

### `NetworksGetEffectiveFirewallsResponseEffectiveFirewallPolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworksGetEffectiveFirewallsResponseOrganizationFirewallPolicy`

- A pruned SecurityPolicy containing ID and any applicable firewall rules.
- Version: beta (same fields in alpha)

### `NetworksRemovePeeringRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworksRequestRemovePeeringRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NetworksUpdateNetworkProfileRequest`

- Version: preview

### `NetworksUpdatePeeringRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroup`

- Represents a sole-tenant Node Group resource. A sole-tenant node is a physical server that is dedicated to hosting VM instances only for your specific project. Use sole-tenant nodes to keep your instances physically separated from instances in other projects, or to group your instances together on the same host hardware. For more information, readSole-tenant nodes.
- Version: v1 (same fields in preview)

### `NodeGroup` (alpha)

- Represents a sole-tenant Node Group resource. A sole-tenant node is a physical server that is dedicated to hosting VM instances only for your specific project. Use sole-tenant nodes to keep your instances physically separated from instances in other projects, or to group your instances together on the same host hardware. For more information, readSole-tenant nodes.
- Version: alpha

### `NodeGroup` (beta)

- Represents a sole-tenant Node Group resource. A sole-tenant node is a physical server that is dedicated to hosting VM instances only for your specific project. Use sole-tenant nodes to keep your instances physically separated from instances in other projects, or to group your instances together on the same host hardware. For more information, readSole-tenant nodes.
- Version: beta

### `NodeGroupAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupAutoscalingPolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupList`

- Contains a list of nodeGroups.
- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupMaintenanceWindow`

- Time window specified for daily maintenance operations. GCE's internal maintenance will be performed within this window.
- Version: v1 (same fields in preview, beta)

### `NodeGroupMaintenanceWindow` (alpha)

- Time window specified for daily maintenance operations. GCE's internal maintenance will be performed within this window.
- Version: alpha

### `NodeGroupNode`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupsAddNodesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupsDeleteNodesRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupsListNodes`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupsPerformMaintenanceRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupsSetNodeTemplateRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeGroupsSimulateMaintenanceEventRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeTemplate`

- Represent a sole-tenant Node Template resource. You can use a template to define properties for nodes in a node group. For more information, readCreating node groups and instances.
- Version: v1 (same fields in preview, beta)

### `NodeTemplate` (alpha)

- Represent a sole-tenant Node Template resource. You can use a template to define properties for nodes in a node group. For more information, readCreating node groups and instances.
- Version: alpha

### `NodeTemplateAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeTemplateList`

- Contains a list of node templates.
- Version: v1 (same fields in preview, beta, alpha)

### `NodeTemplateNodeTypeFlexibility`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeTemplatesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeType`

- Represent a sole-tenant Node Type resource. Each node within a node group must have a node type. A node type specifies the total amount of cores and memory for that node. Currently, the only available node type is n1-node-96-624 node type that has 96 vCPUs and 624 GB of memory, available in multiple zones. For more information readNode types.
- Version: v1 (same fields in preview, beta)

### `NodeType` (alpha)

- Represent a sole-tenant Node Type resource. Each node within a node group must have a node type. A node type specifies the total amount of cores and memory for that node. Currently, the only available node type is n1-node-96-624 node type that has 96 vCPUs and 624 GB of memory, available in multiple zones. For more information readNode types.
- Version: alpha

### `NodeTypeAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NodeTypeList`

- Contains a list of node types.
- Version: v1 (same fields in preview, beta, alpha)

### `NodeTypesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `NotificationEndpoint`

- Represents a notification endpoint. A notification endpoint resource defines an endpoint to receive notifications when there are status changes detected by the associated health check service. For more information, see Health checks overview.
- Version: v1 (same fields in preview, beta, alpha)

### `NotificationEndpointAggregatedList`

- Contains a list of NotificationEndpointsScopedList.
- Version: v1 (same fields in preview, beta, alpha)

### `NotificationEndpointGrpcSettings`

- Represents a gRPC setting that describes one gRPC notification endpoint and the retry duration attempting to send notification to this endpoint.
- Version: v1 (same fields in preview, beta, alpha)

### `NotificationEndpointList`

- Version: v1 (same fields in preview, beta, alpha)

### `NotificationEndpointsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `Operation`

- Represents an Operation resource. Google Compute Engine has three Operation resources: \* Global \* Regional \* Zonal You can use an operation resource to manage asynchronous API requests. For more information, readHandling API responses. Operations can be global, regional or zonal. - For global operations, use the `globalOperations` resource. - For regional operations, use the `regionOperations` resource. - For zonal operations, use the `zoneOperations` resource. For more information, read Global, Regional, and Zonal Resources. Note that completed Operation resources have a limited retention period.
- Version: v1 (same fields in beta)

### `Operation` (alpha)

- Represents an Operation resource. Google Compute Engine has three Operation resources: \* Global \* Regional \* Zonal You can use an operation resource to manage asynchronous API requests. For more information, readHandling API responses. Operations can be global, regional or zonal. - For global operations, use the `globalOperations` resource. - For regional operations, use the `regionOperations` resource. - For zonal operations, use the `zoneOperations` resource. For more information, read Global, Regional, and Zonal Resources. Note that completed Operation resources have a limited retention period.
- Version: alpha

### `Operation` (preview)

- Represents an Operation resource. Google Compute Engine has three Operation resources: \* Global \* Regional \* Zonal You can use an operation resource to manage asynchronous API requests. For more information, readHandling API responses. Operations can be global, regional or zonal. - For global operations, use the `globalOperations` resource. - For regional operations, use the `regionOperations` resource. - For zonal operations, use the `zoneOperations` resource. For more information, read Global, Regional, and Zonal Resources. Note that completed Operation resources have a limited retention period.
- Version: preview

### `OperationAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `OperationDetails`

- Version: preview

### `OperationList`

- Contains a list of Operation resources.
- Version: v1 (same fields in preview, beta, alpha)

### `OperationsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `OrganizationRolloutsListResponse`

- Version: beta (same fields in alpha)

### `OrganizationSecurityPoliciesListAssociationsResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `OrganizationVmExtensionPolicyAggregatedListResponse`

- Version: preview (same fields in alpha)

### `OriginAuthenticationMethod`

- \[Deprecated\] Configuration for the origin authentication method. Configuration for the origin authentication method.
- Version: alpha

### `OutlierDetection`

- Settings controlling the eviction of unhealthy hosts from the load balancing pool for the backend service.
- Version: v1 (same fields in preview, beta, alpha)

### `PacketIntervals`

- Next free: 7
- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroring`

- Represents a Packet Mirroring resource. Packet Mirroring clones the traffic of specified instances in your Virtual Private Cloud (VPC) network and forwards it to a collector destination, such as an instance group of an internal TCP/UDP load balancer, for analysis or examination. For more information about setting up Packet Mirroring, seeUsing Packet Mirroring.
- Version: v1 (same fields in preview, beta)

### `PacketMirroring` (alpha)

- Represents a Packet Mirroring resource. Packet Mirroring clones the traffic of specified instances in your Virtual Private Cloud (VPC) network and forwards it to a collector destination, such as an instance group of an internal TCP/UDP load balancer, for analysis or examination. For more information about setting up Packet Mirroring, seeUsing Packet Mirroring.
- Version: alpha

### `PacketMirroringAggregatedList`

- Contains a list of packetMirrorings.
- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringFilter`

- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringForwardingRuleInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringList`

- Contains a list of PacketMirroring resources.
- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringMirroredResourceInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringMirroredResourceInfoInstanceInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringMirroredResourceInfoSubnetInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringNetworkInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `PacketMirroringsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `PartitionFormability`

- Formability of a partition.
- Version: preview

### `PartitionFormabilityStatus`

- Status of a partition formability.
- Version: preview

### `PartnerMetadata`

- Model definition of partner_metadata field. To be used in dedicated Partner Metadata methods and to be inlined in the Instance and InstanceTemplate resources.
- Version: beta (same fields in alpha)

### `PathMatcher`

- A matcher for the path portion of the URL. The BackendService from the longest-matched rule will serve the URL. If no rule was matched, the default service is used.
- Version: v1 (same fields in preview, beta, alpha)

### `PathRule`

- A path-matching rule for a URL. If matched, will use the specifiedBackendService to handle the traffic arriving at this URL.
- Version: v1 (same fields in preview, beta, alpha)

### `PeerAuthenticationMethod`

- \[Deprecated\] Configuration for the peer authentication method. Configuration for the peer authentication method.
- Version: alpha

### `PerInstanceConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `PeriodicPartialMaintenanceSchedule`

- The periodic partial maintenance schedule includes 52 weeks worth of maintenance windows. LINT.IfChange(PeriodicPartialMaintenanceSchedule)
- Version: v1 (same fields in preview, beta, alpha)

### `Permission`

- \[Deprecated\] All fields defined in a permission are ANDed.
- Version: alpha

### `PermissionConstraint`

- Custom constraint that specifies a key and a list of allowed values for Istio attributes.
- Version: alpha

### `PersistentDiskResourceCommitment`

- Commitment for a particular persistent disk resource.
- Version: beta (same fields in alpha)

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in preview, beta, alpha)

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `PreconfiguredWafSet`

- Version: v1 (same fields in preview, beta, alpha)

### `PreservedState`

- Preserved state for a given instance.
- Version: v1 (same fields in preview, beta, alpha)

### `PreservedStatePreservedDisk`

- Version: v1 (same fields in preview, beta, alpha)

### `PreservedStatePreservedNetworkIp`

- Version: v1 (same fields in preview, beta, alpha)

### `PreservedStatePreservedNetworkIpIpAddress`

- Version: v1 (same fields in preview, beta, alpha)

### `PreviewFeature`

- Represents a single Google Compute Engine preview feature.
- Version: v1 (same fields in preview, beta, alpha)

### `PreviewFeatureList`

- Version: v1 (same fields in preview, beta, alpha)

### `PreviewFeatureRolloutOperation`

- Represents the rollout operation
- Version: v1 (same fields in preview, beta, alpha)

### `PreviewFeatureRolloutOperationRolloutInput`

- Represents the input for the rollout operation.
- Version: v1 (same fields in preview, beta, alpha)

### `PreviewFeatureStatus`

- \[Output Only\] The status of the feature.
- Version: v1 (same fields in preview, beta, alpha)

### `PreviewFeatureStatusReleaseStatus`

- \[Output Only\] The release status of the feature.
- Version: v1 (same fields in preview, beta, alpha)

### `Principal`

- \[Deprecated\] All fields defined in a principal are ANDed.
- Version: alpha

### `Project`

- Represents a Project resource. A project is used to organize resources in a Google Cloud Platform environment. For more information, read about the Resource Hierarchy.
- Version: v1

### `Project` (alpha)

- Represents a Project resource. A project is used to organize resources in a Google Cloud Platform environment. For more information, read about the Resource Hierarchy.
- Version: alpha

### `Project` (beta)

- Represents a Project resource. A project is used to organize resources in a Google Cloud Platform environment. For more information, read about the Resource Hierarchy.
- Version: beta

### Shape of `NetworkProfile`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "creationTimestamp": "string",
  "description": "string",
  "features": "NetworkProfileNetworkFeatures",
  "id": "string (uint64)",
  "kind": "string",
  "location": "NetworkProfileLocation",
  "name": "string",
  "profileType": "NetworkProfileProfileType",
  "selfLink": "string",
  "selfLinkWithId": "string"
}
```

### Example `NetworkProfile` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "creationTimestamp": "",
  "description": "",
  "features": {},
  "id": "0",
  "kind": "",
  "location": {},
  "name": "",
  "profileType": {},
  "selfLink": "",
  "selfLinkWithId": ""
}
```

## Options / Props

### `NetworkProfile` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Output only. \[Output Only\] An optional description of this resource. |
| `features` | NetworkProfileNetworkFeatures (definitions by version: [`NetworkProfileNetworkFeatures` (v1)](#networkprofilenetworkfeatures), [`NetworkProfileNetworkFeatures` (preview)](#networkprofilenetworkfeatures-preview), [`NetworkProfileNetworkFeatures` (beta)](#networkprofilenetworkfeatures-beta), [`NetworkProfileNetworkFeatures` (alpha)](#networkprofilenetworkfeatures-alpha)) | Output only. \[Output Only\] Features supported by the network. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#networkProfile for network profiles. |
| `location` | NetworkProfileLocation | Output only. \[Output Only\] Location to which the network is restricted. |
| `name` | string | Output only. \[Output Only\] Name of the resource. |
| `profileType` | NetworkProfileProfileType | Output only. \[Output Only\] Type of the network profile. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |

### `NetworkProfileLocation` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `scope` | string enum | — Values: `REGION`, `ZONE`. |

### `NetworkProfileNetworkFeatures` fields

| Field | Type | Description |
|---|---|---|
| `addressPurposes` | `array<string enum>` | Specifies what address purposes are supported. If empty, all address purposes are supported. Values: `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `VPC_PEERING`. |
| `allowAddressCreation` | string enum | Specifies whether address creation is allowed. Values: `ADDRESS_CREATION_ALLOWED`, `ADDRESS_CREATION_BLOCKED`. |
| `allowAliasIpRanges` | string enum | Specifies whether alias IP ranges (and secondary address ranges) are allowed. Values: `ALIAS_IP_RANGES_ALLOWED`, `ALIAS_IP_RANGES_BLOCKED`. |
| `allowAutoModeSubnet` | string enum | Specifies whether auto mode subnet creation is allowed. Values: `AUTO_MODE_SUBNET_ALLOWED`, `AUTO_MODE_SUBNET_BLOCKED`. |
| `allowClassDFirewalls` | string enum | Specifies whether firewalls for Class D address ranges are supported. Values: `CLASS_D_FIREWALLS_ALLOWED`, `CLASS_D_FIREWALLS_BLOCKED`. |
| `allowCloudNat` | string enum | Specifies whether cloud NAT creation is allowed. Values: `CLOUD_NAT_ALLOWED`, `CLOUD_NAT_BLOCKED`. |
| `allowCloudRouter` | string enum | Specifies whether cloud router creation is allowed. Values: `CLOUD_ROUTER_ALLOWED`, `CLOUD_ROUTER_BLOCKED`. |
| `allowDefaultNicAttachment` | string enum | Specifies whether default NIC attachment is allowed. Values: `DEFAULT_NIC_ATTACHMENT_ALLOWED`, `DEFAULT_NIC_ATTACHMENT_BLOCKED`. |
| `allowExternalIpAccess` | string enum | Specifies whether VMs are allowed to have external IP access on network interfaces connected to this VPC. Values: `EXTERNAL_IP_ACCESS_ALLOWED`, `EXTERNAL_IP_ACCESS_BLOCKED`. |
| `allowFirewallPolicy` | string enum | Specifies whether firewall policy can be attached to the network. Values: `FIREWALL_POLICY_ALLOWED`, `FIREWALL_POLICY_BLOCKED`. |
| `allowInterconnect` | string enum | Specifies whether Cloud Interconnect creation is allowed. Values: `INTERCONNECT_ALLOWED`, `INTERCONNECT_BLOCKED`. |
| `allowIpForwarding` | string enum | Specifies whether IP forwarding is allowed. Values: `IP_FORWARDING_ALLOWED`, `IP_FORWARDING_BLOCKED`. |
| `allowLoadBalancing` | string enum | Specifies whether cloud load balancing is allowed. Values: `LOAD_BALANCING_ALLOWED`, `LOAD_BALANCING_BLOCKED`. |
| `allowMultiNicInSameNetwork` | string enum | Specifies whether multi-nic in the same network is allowed. Values: `MULTI_NIC_IN_SAME_NETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_NETWORK_BLOCKED`. |
| `allowMultiNicInSameSubnetwork` | string enum | Specifies whether multi-nic in the same subnetwork is allowed. Values: `MULTI_NIC_IN_SAME_SUBNETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_SUBNETWORK_BLOCKED`. |
| `allowMulticast` | string enum | Specifies whether multicast is allowed. Values: `MULTICAST_ALLOWED`, `MULTICAST_BLOCKED`. |
| `allowNcc` | string enum | Specifies whether NCC is allowed. Values: `NCC_ALLOWED`, `NCC_BLOCKED`. |
| `allowNetworkMigration` | string enum | Specifies whether VM network migration is allowed. Values: `NETWORK_MIGRATION_ALLOWED`, `NETWORK_MIGRATION_BLOCKED`. |
| `allowPacketMirroring` | string enum | Specifies whether Packet Mirroring 1.0 is supported. Values: `PACKET_MIRRORING_ALLOWED`, `PACKET_MIRRORING_BLOCKED`. |
| `allowPrivateGoogleAccess` | string enum | Specifies whether private Google access is allowed. Values: `PRIVATE_GOOGLE_ACCESS_ALLOWED`, `PRIVATE_GOOGLE_ACCESS_BLOCKED`. |
| `allowPsc` | string enum | Specifies whether PSC creation is allowed. Values: `PSC_ALLOWED`, `PSC_BLOCKED`. |
| `allowSameNetworkUnicast` | string enum | Specifies whether unicast within the same network is allowed. Values: `SAME_NETWORK_UNICAST_ALLOWED`, `SAME_NETWORK_UNICAST_BLOCKED`. |
| `allowStaticRoutes` | string enum | Specifies whether static route creation is allowed. Values: `STATIC_ROUTES_ALLOWED`, `STATIC_ROUTES_BLOCKED`. |
| `allowSubInterfaces` | string enum | Specifies whether sub interfaces are allowed. Values: `SUBINTERFACES_ALLOWED`, `SUBINTERFACES_BLOCKED`. |
| `allowSubnetworkCreation` | string enum | Specifies whether subnetwork creation is allowed. Values: `SUBNETWORK_CREATION_ALLOWED`, `SUBNETWORK_CREATION_BLOCKED`. |
| `allowVpcFirewallRules` | string enum | Specifies whether VPC firewall rules can be created under the network. Values: `VPC_FIREWALL_RULES_ALLOWED`, `VPC_FIREWALL_RULES_BLOCKED`. |
| `allowVpcPeering` | string enum | Specifies whether VPC peering is allowed. Values: `VPC_PEERING_ALLOWED`, `VPC_PEERING_BLOCKED`. |
| `allowVpn` | string enum | Specifies whether VPN creation is allowed. Values: `VPN_ALLOWED`, `VPN_BLOCKED`. |
| `firewallPolicyTypes` | `array<string enum>` | — Values: `RDMA_ROCE_POLICY`, `ULL_POLICY`, `VPC_POLICY`. |
| `interfaceTypes` | `array<string enum>` | If set, limits the interface types that the network supports. If empty, all interface types are supported. Values: `GVNIC`, `IDPF`, `IRDMA`, `MRDMA`, `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`. |
| `multicast` | string enum | Specifies which type of multicast is supported. Values: `MULTICAST_SDN`, `MULTICAST_ULL`. |
| `predefinedNetworkInternalIpv6Range` | string | Specifies a predefined internal IPv6 range for the network. |
| `predefinedSubnetworkRanges` | `array<NetworkProfileNetworkFeaturesPredefinedSubnetworkRange>` | Predefined subnetwork ranges for the network. |
| `subnetPurposes` | `array<string enum>` | Specifies which subnetwork purposes are supported. Values: `SUBNET_PURPOSE_CUSTOM_HARDWARE`, `SUBNET_PURPOSE_PRIVATE`. |
| `subnetStackTypes` | `array<string enum>` | Specifies which subnetwork stack types are supported. Values: `SUBNET_STACK_TYPE_IPV4_IPV6`, `SUBNET_STACK_TYPE_IPV4_ONLY`, `SUBNET_STACK_TYPE_IPV6_ONLY`. |
| `subnetworkPurposes` | `array<string enum>` | Output only. Specifies which subnetwork purposes are supported. Values: `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `subnetworkStackTypes` | `array<string enum>` | Output only. Specifies which subnetwork stack types are supported. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `unicast` | string enum | Specifies which type of unicast is supported. Values: `UNICAST_SDN`, `UNICAST_ULL`. |

### `NetworkProfileNetworkFeatures` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `addressPurposes` | `array<string enum>` | Specifies what address purposes are supported. If empty, all address purposes are supported. Values: `APPLICATION_AND_PROXY_LOAD_BALANCERS`, `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `SYSTEM_MANAGED`, `VPC_PEERING`. |
| `allowAddressCreation` | string enum | Specifies whether address creation is allowed. Values: `ADDRESS_CREATION_ALLOWED`, `ADDRESS_CREATION_BLOCKED`. |
| `allowAliasIpRanges` | string enum | Specifies whether alias IP ranges (and secondary address ranges) are allowed. Values: `ALIAS_IP_RANGES_ALLOWED`, `ALIAS_IP_RANGES_BLOCKED`. |
| `allowAutoModeSubnet` | string enum | Specifies whether auto mode subnet creation is allowed. Values: `AUTO_MODE_SUBNET_ALLOWED`, `AUTO_MODE_SUBNET_BLOCKED`. |
| `allowClassDFirewalls` | string enum | Specifies whether firewalls for Class D address ranges are supported. Values: `CLASS_D_FIREWALLS_ALLOWED`, `CLASS_D_FIREWALLS_BLOCKED`. |
| `allowCloudNat` | string enum | Specifies whether cloud NAT creation is allowed. Values: `CLOUD_NAT_ALLOWED`, `CLOUD_NAT_BLOCKED`. |
| `allowCloudRouter` | string enum | Specifies whether cloud router creation is allowed. Values: `CLOUD_ROUTER_ALLOWED`, `CLOUD_ROUTER_BLOCKED`. |
| `allowDefaultNicAttachment` | string enum | Specifies whether default NIC attachment is allowed. Values: `DEFAULT_NIC_ATTACHMENT_ALLOWED`, `DEFAULT_NIC_ATTACHMENT_BLOCKED`. |
| `allowExternalIpAccess` | string enum | Specifies whether VMs are allowed to have external IP access on network interfaces connected to this VPC. Values: `EXTERNAL_IP_ACCESS_ALLOWED`, `EXTERNAL_IP_ACCESS_BLOCKED`. |
| `allowFirewallPolicy` | string enum | Specifies whether firewall policy can be attached to the network. Values: `FIREWALL_POLICY_ALLOWED`, `FIREWALL_POLICY_BLOCKED`. |
| `allowInterconnect` | string enum | Specifies whether Cloud Interconnect creation is allowed. Values: `INTERCONNECT_ALLOWED`, `INTERCONNECT_BLOCKED`. |
| `allowIpForwarding` | string enum | Specifies whether IP forwarding is allowed. Values: `IP_FORWARDING_ALLOWED`, `IP_FORWARDING_BLOCKED`. |
| `allowLoadBalancing` | string enum | Specifies whether cloud load balancing is allowed. Values: `LOAD_BALANCING_ALLOWED`, `LOAD_BALANCING_BLOCKED`. |
| `allowMultiNicInSameNetwork` | string enum | Specifies whether multi-nic in the same network is allowed. Values: `MULTI_NIC_IN_SAME_NETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_NETWORK_BLOCKED`. |
| `allowMultiNicInSameSubnetwork` | string enum | Specifies whether multi-nic in the same subnetwork is allowed. Values: `MULTI_NIC_IN_SAME_SUBNETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_SUBNETWORK_BLOCKED`. |
| `allowMulticast` | string enum | Specifies whether multicast is allowed. Values: `MULTICAST_ALLOWED`, `MULTICAST_BLOCKED`. |
| `allowNcc` | string enum | Specifies whether NCC is allowed. Values: `NCC_ALLOWED`, `NCC_BLOCKED`. |
| `allowNetworkMigration` | string enum | Specifies whether VM network migration is allowed. Values: `NETWORK_MIGRATION_ALLOWED`, `NETWORK_MIGRATION_BLOCKED`. |
| `allowPacketMirroring` | string enum | Specifies whether Packet Mirroring 1.0 is supported. Values: `PACKET_MIRRORING_ALLOWED`, `PACKET_MIRRORING_BLOCKED`. |
| `allowPrivateGoogleAccess` | string enum | Specifies whether private Google access is allowed. Values: `PRIVATE_GOOGLE_ACCESS_ALLOWED`, `PRIVATE_GOOGLE_ACCESS_BLOCKED`. |
| `allowPsc` | string enum | Specifies whether PSC creation is allowed. Values: `PSC_ALLOWED`, `PSC_BLOCKED`. |
| `allowSameNetworkUnicast` | string enum | Specifies whether unicast within the same network is allowed. Values: `SAME_NETWORK_UNICAST_ALLOWED`, `SAME_NETWORK_UNICAST_BLOCKED`. |
| `allowStaticRoutes` | string enum | Specifies whether static route creation is allowed. Values: `STATIC_ROUTES_ALLOWED`, `STATIC_ROUTES_BLOCKED`. |
| `allowSubInterfaces` | string enum | Specifies whether sub interfaces are allowed. Values: `SUBINTERFACES_ALLOWED`, `SUBINTERFACES_BLOCKED`. |
| `allowSubnetworkCreation` | string enum | Specifies whether subnetwork creation is allowed. Values: `SUBNETWORK_CREATION_ALLOWED`, `SUBNETWORK_CREATION_BLOCKED`. |
| `allowVpcFirewallRules` | string enum | Specifies whether VPC firewall rules can be created under the network. Values: `VPC_FIREWALL_RULES_ALLOWED`, `VPC_FIREWALL_RULES_BLOCKED`. |
| `allowVpcPeering` | string enum | Specifies whether VPC peering is allowed. Values: `VPC_PEERING_ALLOWED`, `VPC_PEERING_BLOCKED`. |
| `allowVpn` | string enum | Specifies whether VPN creation is allowed. Values: `VPN_ALLOWED`, `VPN_BLOCKED`. |
| `firewallPolicyTypes` | `array<string enum>` | — Values: `RDMA_FALCON_POLICY`, `RDMA_ROCE_POLICY`, `ULL_POLICY`, `VPC_POLICY`. |
| `interfaceTypes` | `array<string enum>` | If set, limits the interface types that the network supports. If empty, all interface types are supported. Values: `GVNIC`, `IDPF`, `IRDMA`, `MRDMA`, `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`. |
| `multicast` | string enum | Specifies which type of multicast is supported. Values: `MULTICAST_SDN`, `MULTICAST_ULL`. |
| `predefinedNetworkInternalIpv6Range` | string | Specifies a predefined internal IPv6 range for the network. |
| `predefinedSubnetworkRanges` | `array<NetworkProfileNetworkFeaturesPredefinedSubnetworkRange>` | Predefined subnetwork ranges for the network. |
| `subnetPurposes` | `array<string enum>` | Specifies which subnetwork purposes are supported. Values: `SUBNET_PURPOSE_CUSTOM_HARDWARE`, `SUBNET_PURPOSE_PRIVATE`. |
| `subnetStackTypes` | `array<string enum>` | Specifies which subnetwork stack types are supported. Values: `SUBNET_STACK_TYPE_IPV4_IPV6`, `SUBNET_STACK_TYPE_IPV4_ONLY`, `SUBNET_STACK_TYPE_IPV6_ONLY`. |
| `subnetworkPurposes` | `array<string enum>` | Output only. Specifies which subnetwork purposes are supported. Values: `AGGREGATE`, `CLOUD_EXTENSION`, `CUSTOM_HARDWARE_LINK`, `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `subnetworkStackTypes` | `array<string enum>` | Output only. Specifies which subnetwork stack types are supported. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `unicast` | string enum | Specifies which type of unicast is supported. Values: `UNICAST_SDN`, `UNICAST_ULL`. |

### `NetworkProfileNetworkFeatures` (beta) fields

| Field | Type | Description |
|---|---|---|
| `addressPurposes` | `array<string enum>` | Specifies what address purposes are supported. If empty, all address purposes are supported. Values: `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0`, `PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `SYSTEM_MANAGED`, `VPC_PEERING`. |
| `allowAddressCreation` | string enum | Specifies whether address creation is allowed. Values: `ADDRESS_CREATION_ALLOWED`, `ADDRESS_CREATION_BLOCKED`. |
| `allowAliasIpRanges` | string enum | Specifies whether alias IP ranges (and secondary address ranges) are allowed. Values: `ALIAS_IP_RANGES_ALLOWED`, `ALIAS_IP_RANGES_BLOCKED`. |
| `allowAutoModeSubnet` | string enum | Specifies whether auto mode subnet creation is allowed. Values: `AUTO_MODE_SUBNET_ALLOWED`, `AUTO_MODE_SUBNET_BLOCKED`. |
| `allowClassDFirewalls` | string enum | Specifies whether firewalls for Class D address ranges are supported. Values: `CLASS_D_FIREWALLS_ALLOWED`, `CLASS_D_FIREWALLS_BLOCKED`. |
| `allowCloudNat` | string enum | Specifies whether cloud NAT creation is allowed. Values: `CLOUD_NAT_ALLOWED`, `CLOUD_NAT_BLOCKED`. |
| `allowCloudRouter` | string enum | Specifies whether cloud router creation is allowed. Values: `CLOUD_ROUTER_ALLOWED`, `CLOUD_ROUTER_BLOCKED`. |
| `allowDefaultNicAttachment` | string enum | Specifies whether default NIC attachment is allowed. Values: `DEFAULT_NIC_ATTACHMENT_ALLOWED`, `DEFAULT_NIC_ATTACHMENT_BLOCKED`. |
| `allowExternalIpAccess` | string enum | Specifies whether VMs are allowed to have external IP access on network interfaces connected to this VPC. Values: `EXTERNAL_IP_ACCESS_ALLOWED`, `EXTERNAL_IP_ACCESS_BLOCKED`. |
| `allowFirewallPolicy` | string enum | Specifies whether firewall policy can be attached to the network. Values: `FIREWALL_POLICY_ALLOWED`, `FIREWALL_POLICY_BLOCKED`. |
| `allowInterconnect` | string enum | Specifies whether Cloud Interconnect creation is allowed. Values: `INTERCONNECT_ALLOWED`, `INTERCONNECT_BLOCKED`. |
| `allowIpForwarding` | string enum | Specifies whether IP forwarding is allowed. Values: `IP_FORWARDING_ALLOWED`, `IP_FORWARDING_BLOCKED`. |
| `allowLoadBalancing` | string enum | Specifies whether cloud load balancing is allowed. Values: `LOAD_BALANCING_ALLOWED`, `LOAD_BALANCING_BLOCKED`. |
| `allowMultiNicInSameNetwork` | string enum | Specifies whether multi-nic in the same network is allowed. Values: `MULTI_NIC_IN_SAME_NETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_NETWORK_BLOCKED`. |
| `allowMultiNicInSameSubnetwork` | string enum | Specifies whether multi-nic in the same subnetwork is allowed. Values: `MULTI_NIC_IN_SAME_SUBNETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_SUBNETWORK_BLOCKED`. |
| `allowMulticast` | string enum | Specifies whether multicast is allowed. Values: `MULTICAST_ALLOWED`, `MULTICAST_BLOCKED`. |
| `allowNcc` | string enum | Specifies whether NCC is allowed. Values: `NCC_ALLOWED`, `NCC_BLOCKED`. |
| `allowNetworkMigration` | string enum | Specifies whether VM network migration is allowed. Values: `NETWORK_MIGRATION_ALLOWED`, `NETWORK_MIGRATION_BLOCKED`. |
| `allowPacketMirroring` | string enum | Specifies whether Packet Mirroring 1.0 is supported. Values: `PACKET_MIRRORING_ALLOWED`, `PACKET_MIRRORING_BLOCKED`. |
| `allowPrivateGoogleAccess` | string enum | Specifies whether private Google access is allowed. Values: `PRIVATE_GOOGLE_ACCESS_ALLOWED`, `PRIVATE_GOOGLE_ACCESS_BLOCKED`. |
| `allowPsc` | string enum | Specifies whether PSC creation is allowed. Values: `PSC_ALLOWED`, `PSC_BLOCKED`. |
| `allowSameNetworkUnicast` | string enum | Specifies whether unicast within the same network is allowed. Values: `SAME_NETWORK_UNICAST_ALLOWED`, `SAME_NETWORK_UNICAST_BLOCKED`. |
| `allowStaticRoutes` | string enum | Specifies whether static route creation is allowed. Values: `STATIC_ROUTES_ALLOWED`, `STATIC_ROUTES_BLOCKED`. |
| `allowSubInterfaces` | string enum | Specifies whether sub interfaces are allowed. Values: `SUBINTERFACES_ALLOWED`, `SUBINTERFACES_BLOCKED`. |
| `allowSubnetworkCreation` | string enum | Specifies whether subnetwork creation is allowed. Values: `SUBNETWORK_CREATION_ALLOWED`, `SUBNETWORK_CREATION_BLOCKED`. |
| `allowVpcFirewallRules` | string enum | Specifies whether VPC firewall rules can be created under the network. Values: `VPC_FIREWALL_RULES_ALLOWED`, `VPC_FIREWALL_RULES_BLOCKED`. |
| `allowVpcPeering` | string enum | Specifies whether VPC peering is allowed. Values: `VPC_PEERING_ALLOWED`, `VPC_PEERING_BLOCKED`. |
| `allowVpn` | string enum | Specifies whether VPN creation is allowed. Values: `VPN_ALLOWED`, `VPN_BLOCKED`. |
| `firewallPolicyTypes` | `array<string enum>` | — Values: `RDMA_FALCON_POLICY`, `RDMA_ROCE_POLICY`, `ULL_POLICY`, `VPC_POLICY`. |
| `interfaceTypes` | `array<string enum>` | If set, limits the interface types that the network supports. If empty, all interface types are supported. Values: `GVNIC`, `IDPF`, `IRDMA`, `MRDMA`, `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`. |
| `multicast` | string enum | Specifies which type of multicast is supported. Values: `MULTICAST_SDN`, `MULTICAST_ULL`. |
| `predefinedNetworkInternalIpv6Range` | string | Specifies a predefined internal IPv6 range for the network. |
| `predefinedSubnetworkRanges` | `array<NetworkProfileNetworkFeaturesPredefinedSubnetworkRange>` | Predefined subnetwork ranges for the network. |
| `subnetPurposes` | `array<string enum>` | Specifies which subnetwork purposes are supported. Values: `SUBNET_PURPOSE_CUSTOM_HARDWARE`, `SUBNET_PURPOSE_PRIVATE`. |
| `subnetStackTypes` | `array<string enum>` | Specifies which subnetwork stack types are supported. Values: `SUBNET_STACK_TYPE_IPV4_IPV6`, `SUBNET_STACK_TYPE_IPV4_ONLY`, `SUBNET_STACK_TYPE_IPV6_ONLY`. |
| `subnetworkPurposes` | `array<string enum>` | Output only. Specifies which subnetwork purposes are supported. Values: `CUSTOM_HARDWARE_LINK`, `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `subnetworkStackTypes` | `array<string enum>` | Output only. Specifies which subnetwork stack types are supported. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `unicast` | string enum | Specifies which type of unicast is supported. Values: `UNICAST_SDN`, `UNICAST_ULL`. |

### `NetworkProfileNetworkFeatures` (preview) fields

| Field | Type | Description |
|---|---|---|
| `addressPurposes` | `array<string enum>` | Specifies what address purposes are supported. If empty, all address purposes are supported. Values: `DNS_RESOLVER`, `GCE_ENDPOINT`, `IPSEC_INTERCONNECT`, `NAT_AUTO`, `PRIVATE_SERVICE_CONNECT`, `SERVERLESS`, `SHARED_LOADBALANCER_VIP`, `VPC_PEERING`. |
| `allowAddressCreation` | string enum | Specifies whether address creation is allowed. Values: `ADDRESS_CREATION_ALLOWED`, `ADDRESS_CREATION_BLOCKED`. |
| `allowAliasIpRanges` | string enum | Specifies whether alias IP ranges (and secondary address ranges) are allowed. Values: `ALIAS_IP_RANGES_ALLOWED`, `ALIAS_IP_RANGES_BLOCKED`. |
| `allowAutoModeSubnet` | string enum | Specifies whether auto mode subnet creation is allowed. Values: `AUTO_MODE_SUBNET_ALLOWED`, `AUTO_MODE_SUBNET_BLOCKED`. |
| `allowClassDFirewalls` | string enum | Specifies whether firewalls for Class D address ranges are supported. Values: `CLASS_D_FIREWALLS_ALLOWED`, `CLASS_D_FIREWALLS_BLOCKED`. |
| `allowCloudNat` | string enum | Specifies whether cloud NAT creation is allowed. Values: `CLOUD_NAT_ALLOWED`, `CLOUD_NAT_BLOCKED`. |
| `allowCloudRouter` | string enum | Specifies whether cloud router creation is allowed. Values: `CLOUD_ROUTER_ALLOWED`, `CLOUD_ROUTER_BLOCKED`. |
| `allowDefaultNicAttachment` | string enum | Specifies whether default NIC attachment is allowed. Values: `DEFAULT_NIC_ATTACHMENT_ALLOWED`, `DEFAULT_NIC_ATTACHMENT_BLOCKED`. |
| `allowExternalIpAccess` | string enum | Specifies whether VMs are allowed to have external IP access on network interfaces connected to this VPC. Values: `EXTERNAL_IP_ACCESS_ALLOWED`, `EXTERNAL_IP_ACCESS_BLOCKED`. |
| `allowFirewallPolicy` | string enum | Specifies whether firewall policy can be attached to the network. Values: `FIREWALL_POLICY_ALLOWED`, `FIREWALL_POLICY_BLOCKED`. |
| `allowInterconnect` | string enum | Specifies whether Cloud Interconnect creation is allowed. Values: `INTERCONNECT_ALLOWED`, `INTERCONNECT_BLOCKED`. |
| `allowIpForwarding` | string enum | Specifies whether IP forwarding is allowed. Values: `IP_FORWARDING_ALLOWED`, `IP_FORWARDING_BLOCKED`. |
| `allowLoadBalancing` | string enum | Specifies whether cloud load balancing is allowed. Values: `LOAD_BALANCING_ALLOWED`, `LOAD_BALANCING_BLOCKED`. |
| `allowMultiNicInSameNetwork` | string enum | Specifies whether multi-nic in the same network is allowed. Values: `MULTI_NIC_IN_SAME_NETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_NETWORK_BLOCKED`. |
| `allowMultiNicInSameSubnetwork` | string enum | Specifies whether multi-nic in the same subnetwork is allowed. Values: `MULTI_NIC_IN_SAME_SUBNETWORK_ALLOWED`, `MULTI_NIC_IN_SAME_SUBNETWORK_BLOCKED`. |
| `allowMulticast` | string enum | Specifies whether multicast is allowed. Values: `MULTICAST_ALLOWED`, `MULTICAST_BLOCKED`. |
| `allowNcc` | string enum | Specifies whether NCC is allowed. Values: `NCC_ALLOWED`, `NCC_BLOCKED`. |
| `allowNetworkMigration` | string enum | Specifies whether VM network migration is allowed. Values: `NETWORK_MIGRATION_ALLOWED`, `NETWORK_MIGRATION_BLOCKED`. |
| `allowPacketMirroring` | string enum | Specifies whether Packet Mirroring 1.0 is supported. Values: `PACKET_MIRRORING_ALLOWED`, `PACKET_MIRRORING_BLOCKED`. |
| `allowPrivateGoogleAccess` | string enum | Specifies whether private Google access is allowed. Values: `PRIVATE_GOOGLE_ACCESS_ALLOWED`, `PRIVATE_GOOGLE_ACCESS_BLOCKED`. |
| `allowPsc` | string enum | Specifies whether PSC creation is allowed. Values: `PSC_ALLOWED`, `PSC_BLOCKED`. |
| `allowSameNetworkUnicast` | string enum | Specifies whether unicast within the same network is allowed. Values: `SAME_NETWORK_UNICAST_ALLOWED`, `SAME_NETWORK_UNICAST_BLOCKED`. |
| `allowStaticRoutes` | string enum | Specifies whether static route creation is allowed. Values: `STATIC_ROUTES_ALLOWED`, `STATIC_ROUTES_BLOCKED`. |
| `allowSubInterfaces` | string enum | Specifies whether sub interfaces are allowed. Values: `SUBINTERFACES_ALLOWED`, `SUBINTERFACES_BLOCKED`. |
| `allowSubnetworkCreation` | string enum | Specifies whether subnetwork creation is allowed. Values: `SUBNETWORK_CREATION_ALLOWED`, `SUBNETWORK_CREATION_BLOCKED`. |
| `allowVpcFirewallRules` | string enum | Specifies whether VPC firewall rules can be created under the network. Values: `VPC_FIREWALL_RULES_ALLOWED`, `VPC_FIREWALL_RULES_BLOCKED`. |
| `allowVpcPeering` | string enum | Specifies whether VPC peering is allowed. Values: `VPC_PEERING_ALLOWED`, `VPC_PEERING_BLOCKED`. |
| `allowVpn` | string enum | Specifies whether VPN creation is allowed. Values: `VPN_ALLOWED`, `VPN_BLOCKED`. |
| `firewallPolicyTypes` | `array<string enum>` | — Values: `NCC_GATEWAY_POLICY`, `RDMA_ROCE_POLICY`, `ULL_POLICY`, `VPC_POLICY`. |
| `interfaceTypes` | `array<string enum>` | If set, limits the interface types that the network supports. If empty, all interface types are supported. Values: `GVNIC`, `IDPF`, `IRDMA`, `MRDMA`, `UNSPECIFIED_NIC_TYPE`, `VIRTIO_NET`. |
| `multicast` | string enum | Specifies which type of multicast is supported. Values: `MULTICAST_SDN`, `MULTICAST_ULL`. |
| `predefinedNetworkInternalIpv6Range` | string | Specifies a predefined internal IPv6 range for the network. |
| `predefinedSubnetworkRanges` | `array<NetworkProfileNetworkFeaturesPredefinedSubnetworkRange>` | Predefined subnetwork ranges for the network. |
| `subnetPurposes` | `array<string enum>` | Specifies which subnetwork purposes are supported. Values: `SUBNET_PURPOSE_CUSTOM_HARDWARE`, `SUBNET_PURPOSE_PRIVATE`. |
| `subnetStackTypes` | `array<string enum>` | Specifies which subnetwork stack types are supported. Values: `SUBNET_STACK_TYPE_IPV4_IPV6`, `SUBNET_STACK_TYPE_IPV4_ONLY`, `SUBNET_STACK_TYPE_IPV6_ONLY`. |
| `subnetworkPurposes` | `array<string enum>` | Output only. Specifies which subnetwork purposes are supported. Values: `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `subnetworkStackTypes` | `array<string enum>` | Output only. Specifies which subnetwork stack types are supported. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `unicast` | string enum | Specifies which type of unicast is supported. Values: `UNICAST_SDN`, `UNICAST_ULL`. |

### `NetworkProfileNetworkFeaturesPredefinedSubnetworkRange` fields

| Field | Type | Description |
|---|---|---|
| `ipv6Range` | string | The IPv6 range of the predefined subnetwork. |
| `namePrefix` | string | The naming prefix of the predefined subnetwork. |

### `NetworkProfileProfileType` fields

| Field | Type | Description |
|---|---|---|
| `networkType` | string enum | — Values: `RDMA`, `ULL`, `VPC`. |
| `rdmaSubtype` | string enum | — Values: `FALCON`, `ROCE`, `ROCE_METAL`. |
| `ullSubtype` | string enum | — Values: `OPERATOR`, `PARTICIPANT`. |
| `vpcSubtype` | string enum | — Values: `REGIONAL`. |

### `NetworkProfilesListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NetworkProfile>` | A list of NetworkProfile resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#networkProfileList for network profiles. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NetworkRoutingConfig` fields

| Field | Type | Description |
|---|---|---|
| `bgpAlwaysCompareMed` | boolean | Enable comparison of Multi-Exit Discriminators (MED) across routes with different neighbor ASNs when using the STANDARD BGP best path selection algorithm. |
| `bgpBestPathSelectionMode` | string enum | The BGP best path selection algorithm to be employed within this network for dynamic routes learned by Cloud Routers. Can be LEGACY (default) or STANDARD. Values: `LEGACY`, `STANDARD`. |
| `bgpInterRegionCost` | string enum | Allows to define a preferred approach for handling inter-region cost in the selection process when using the STANDARD BGP best path selection algorithm. Can be DEFAULT orADD_COST_TO_MED. Values: `ADD_COST_TO_MED`, `DEFAULT`. |
| `effectiveBgpAlwaysCompareMed` | boolean | Output only. \[Output Only\] Effective value of the bgp_always_compare_med field. |
| `effectiveBgpInterRegionCost` | string enum | Output only. \[Output Only\] Effective value of the bgp_inter_region_cost field. Values: `ADD_COST_TO_MED`, `DEFAULT`. |
| `routingMode` | string enum | The network-wide routing mode to use. If set to REGIONAL, this network's Cloud Routers will only advertise routes with subnets of this network in the same region as the router. If set toGLOBAL, this network's Cloud Routers will advertise routes with all subnets of this network, across regions. Values: `GLOBAL`, `REGIONAL`. |

### `NetworksAddPeeringRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoCreateRoutes` | boolean | This field will be deprecated soon. Useexchange_subnet_routes in network_peering instead. Indicates whether full mesh connectivity is created and managed automatically between peered networks. Currently this field should always be true since Google Compute Engine will automatically create and manage subnetwork routes between two networks when peering state isACTIVE. |
| `name` | string | Name of the peering, which should conform to RFC1035. |
| `networkPeering` | NetworkPeering (definition for this version: [`NetworkPeering` (v1, preview, beta)](./compute-8.md#networkpeering)) | Network peering parameters. In order to specify route policies for peering using import and export custom routes, you must specify all peering related parameters (name, peer network,exchange_subnet_routes) in the network_peering field. The corresponding fields in NetworksAddPeeringRequest will be deprecated soon. |
| `peerNetwork` | string | URL of the peer network. It can be either full URL or partial URL. The peer network may belong to a different project. If the partial URL does not contain project, it is assumed that the peer network is in the same project as the current network. |

### `NetworksAddPeeringRequest` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `autoCreateRoutes` | boolean | This field will be deprecated soon. Useexchange_subnet_routes in network_peering instead. Indicates whether full mesh connectivity is created and managed automatically between peered networks. Currently this field should always be true since Google Compute Engine will automatically create and manage subnetwork routes between two networks when peering state isACTIVE. |
| `exportCustomRoutes` | boolean | This field will be deprecated soon. Useexport_custom_routes in network_peering instead. Whether to export the custom routes to peer network. |
| `importCustomRoutes` | boolean | This field will be deprecated soon. Useimport_custom_routes in network_peering instead. Whether to import the custom routes from peer network. |
| `name` | string | Name of the peering, which should conform to RFC1035. |
| `networkPeering` | NetworkPeering (definition for this version: [`NetworkPeering` (alpha)](./compute-8.md#networkpeering-alpha)) | Network peering parameters. In order to specify route policies for peering using import and export custom routes, you must specify all peering related parameters (name, peer network,exchange_subnet_routes) in the network_peering field. The corresponding fields in NetworksAddPeeringRequest will be deprecated soon. |
| `peerNetwork` | string | URL of the peer network. It can be either full URL or partial URL. The peer network may belong to a different project. If the partial URL does not contain project, it is assumed that the peer network is in the same project as the current network. |

### `NetworksCancelRequestRemovePeeringRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the peering, which should conform to RFC1035. |

### `NetworksGetEffectiveFirewallsResponse` fields

| Field | Type | Description |
|---|---|---|
| `firewallPolicys` | `array<NetworksGetEffectiveFirewallsResponseEffectiveFirewallPolicy>` | \[Output Only\] Effective firewalls from firewall policy. It returns Global Network Firewall Policies and Hierarchical Firewall Policies. UseregionNetworkFirewallPolicies.getEffectiveFirewalls to get Regional Network Firewall Policies as well. |
| `firewalls` | `array<Firewall>` (definition for this version: [`Firewall` (v1, preview)](./compute-3.md#firewall)) | Effective firewalls on the network. |

### `NetworksGetEffectiveFirewallsResponse` (beta) fields

| Field | Type | Description |
|---|---|---|
| `firewallPolicys` | `array<NetworksGetEffectiveFirewallsResponseEffectiveFirewallPolicy>` | \[Output Only\] Effective firewalls from firewall policy. It returns Global Network Firewall Policies and Hierarchical Firewall Policies. UseregionNetworkFirewallPolicies.getEffectiveFirewalls to get Regional Network Firewall Policies as well. |
| `firewalls` | `array<Firewall>` (definitions by version: [`Firewall` (beta)](./compute-3.md#firewall-beta), [`Firewall` (alpha)](./compute-3.md#firewall-alpha)) | Effective firewalls on the network. |
| `organizationFirewalls` | `array<NetworksGetEffectiveFirewallsResponseOrganizationFirewallPolicy>` | Effective firewalls from organization policies. |

### `NetworksGetEffectiveFirewallsResponseEffectiveFirewallPolicy` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. \[Output Only\] Deprecated, please use short name instead. The display name of the firewall policy. |
| `name` | string | Output only. \[Output Only\] The name of the firewall policy. |
| `packetMirroringRules` | `array<FirewallPolicyRule>` | Output only. \[Output Only\] The packet mirroring rules that apply to the network. |
| `priority` | integer (int32) | Output only. \[Output only\] Priority of firewall policy association. Not applicable for type=HIERARCHY. |
| `rules` | `array<FirewallPolicyRule>` | \[Output Only\] The rules that apply to the network. |
| `shortName` | string | Output only. \[Output Only\] The short name of the firewall policy. |
| `type` | string enum | Output only. \[Output Only\] The type of the firewall policy. Values: `HIERARCHY`, `NETWORK`, `SYSTEM`, `UNSPECIFIED`. |

### `NetworksGetEffectiveFirewallsResponseOrganizationFirewallPolicy` fields

| Field | Type | Description |
|---|---|---|
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the security policy. This identifier is defined by the server. |
| `rules` | `array<SecurityPolicyRule>` (definitions by version: [`SecurityPolicyRule` (beta)](./compute-12.md#securitypolicyrule-beta), [`SecurityPolicyRule` (alpha)](./compute-12.md#securitypolicyrule-alpha)) | The rules that apply to the network. |

### `NetworksRemovePeeringRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the peering, which should conform to RFC1035. |

### `NetworksRequestRemovePeeringRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the peering, which should conform to RFC1035. |

### `NetworksUpdateNetworkProfileRequest` fields

| Field | Type | Description |
|---|---|---|
| `clearNetworkProfile` | boolean | If true, clear the network profile from the network. |
| `networkProfile` | string | A full or partial URL of the new network profile to apply to this network. For example, the following are valid URLs: - https://www.googleapis.com/compute/{api_version}/projects/{project_id}/global/networkProfiles/{network_profile_name} - projects/{project_id}/global/networkProfiles/{network_profile_name} |

### `NetworksUpdatePeeringRequest` fields

| Field | Type | Description |
|---|---|---|
| `networkPeering` | NetworkPeering (definitions by version: [`NetworkPeering` (v1, preview, beta)](./compute-8.md#networkpeering), [`NetworkPeering` (alpha)](./compute-8.md#networkpeering-alpha)) | — |

### `NodeGroup` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingPolicy` | NodeGroupAutoscalingPolicy | Specifies how autoscaling should behave. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | — |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#nodeGroup for node group. |
| `locationHint` | string | An opaque location hint used to place the Node close to other resources. This field is for use by internal tools that use the public API. The location hint here on the NodeGroup overrides any location_hint present in the NodeTemplate. |
| `maintenanceInterval` | string enum | Specifies the frequency of planned maintenance events. The accepted values are: `AS_NEEDED` and `RECURRENT`. Values: `AS_NEEDED`, `RECURRENT`. |
| `maintenancePolicy` | string enum | Specifies how to handle instances when a node in the group undergoes maintenance. Set to one of: DEFAULT,RESTART_IN_PLACE, or MIGRATE_WITHIN_NODE_GROUP. The default value is DEFAULT. For more information, see Maintenance policies. Values: `DEFAULT`, `MAINTENANCE_POLICY_UNSPECIFIED`, `MIGRATE_WITHIN_NODE_GROUP`, `RESTART_IN_PLACE`. |
| `maintenanceWindow` | NodeGroupMaintenanceWindow (definition for this version: [`NodeGroupMaintenanceWindow` (v1, preview, beta)](#nodegroupmaintenancewindow)) | — |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nodeTemplate` | string | URL of the node template to create the node group from. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (v1, preview)](./compute-12.md#sharesettings)) | Share-settings for the node group |
| `size` | integer (int32) | Output only. \[Output Only\] The total number of nodes in the node group. |
| `status` | string enum | Output only. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `zone` | string | Output only. \[Output Only\] The name of the zone where the node group resides, such as us-central1-a. |

### `NodeGroup` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `autoscalingPolicy` | NodeGroupAutoscalingPolicy | Specifies how autoscaling should behave. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | — |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#nodeGroup for node group. |
| `locationHint` | string | An opaque location hint used to place the Node close to other resources. This field is for use by internal tools that use the public API. The location hint here on the NodeGroup overrides any location_hint present in the NodeTemplate. |
| `maintenanceInterval` | string enum | Specifies the frequency of planned maintenance events. The accepted values are: `AS_NEEDED` and `RECURRENT`. Values: `AS_NEEDED`, `PERIODIC`, `RECURRENT`. |
| `maintenancePolicy` | string enum | Specifies how to handle instances when a node in the group undergoes maintenance. Set to one of: DEFAULT,RESTART_IN_PLACE, or MIGRATE_WITHIN_NODE_GROUP. The default value is DEFAULT. For more information, see Maintenance policies. Values: `DEFAULT`, `MAINTENANCE_POLICY_UNSPECIFIED`, `MIGRATE_WITHIN_NODE_GROUP`, `RESTART_IN_PLACE`. |
| `maintenanceWindow` | NodeGroupMaintenanceWindow (definition for this version: [`NodeGroupMaintenanceWindow` (alpha)](#nodegroupmaintenancewindow-alpha)) | — |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nodeTemplate` | string | URL of the node template to create the node group from. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (beta, alpha)](./compute-12.md#sharesettings-beta)) | Share-settings for the node group |
| `size` | integer (int32) | Output only. \[Output Only\] The total number of nodes in the node group. |
| `status` | string enum | Output only. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `zone` | string | Output only. \[Output Only\] The name of the zone where the node group resides, such as us-central1-a. |

### `NodeGroup` (beta) fields

| Field | Type | Description |
|---|---|---|
| `autoscalingPolicy` | NodeGroupAutoscalingPolicy | Specifies how autoscaling should behave. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | — |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#nodeGroup for node group. |
| `locationHint` | string | An opaque location hint used to place the Node close to other resources. This field is for use by internal tools that use the public API. The location hint here on the NodeGroup overrides any location_hint present in the NodeTemplate. |
| `maintenanceInterval` | string enum | Specifies the frequency of planned maintenance events. The accepted values are: `AS_NEEDED` and `RECURRENT`. Values: `AS_NEEDED`, `PERIODIC`, `RECURRENT`. |
| `maintenancePolicy` | string enum | Specifies how to handle instances when a node in the group undergoes maintenance. Set to one of: DEFAULT,RESTART_IN_PLACE, or MIGRATE_WITHIN_NODE_GROUP. The default value is DEFAULT. For more information, see Maintenance policies. Values: `DEFAULT`, `MAINTENANCE_POLICY_UNSPECIFIED`, `MIGRATE_WITHIN_NODE_GROUP`, `RESTART_IN_PLACE`. |
| `maintenanceWindow` | NodeGroupMaintenanceWindow (definition for this version: [`NodeGroupMaintenanceWindow` (v1, preview, beta)](#nodegroupmaintenancewindow)) | — |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nodeTemplate` | string | URL of the node template to create the node group from. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `shareSettings` | ShareSettings (definition for this version: [`ShareSettings` (beta, alpha)](./compute-12.md#sharesettings-beta)) | Share-settings for the node group |
| `size` | integer (int32) | Output only. \[Output Only\] The total number of nodes in the node group. |
| `status` | string enum | Output only. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `zone` | string | Output only. \[Output Only\] The name of the zone where the node group resides, such as us-central1-a. |

### `NodeGroupAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NodeGroupsScopedList>` | A list of NodeGroupsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Alwayscompute#nodeGroupAggregatedList for aggregated lists of node groups. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeGroupAutoscalingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `maxNodes` | integer (int32) | The maximum number of nodes that the group should have. Must be set if autoscaling is enabled. Maximum value allowed is 100. |
| `minNodes` | integer (int32) | The minimum number of nodes that the group should have. |
| `mode` | string enum | The autoscaling mode. Set to one of: ON, OFF, or ONLY_SCALE_OUT. For more information, see Autoscaler modes. Values: `MODE_UNSPECIFIED`, `OFF`, `ON`, `ONLY_SCALE_OUT`. |

### `NodeGroupList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NodeGroup>` (definitions by version: [`NodeGroup` (v1, preview)](#nodegroup), [`NodeGroup` (beta)](#nodegroup-beta), [`NodeGroup` (alpha)](#nodegroup-alpha)) | A list of NodeGroup resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Always compute#nodeGroupList for lists of node groups. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeGroupMaintenanceWindow` fields

| Field | Type | Description |
|---|---|---|
| `maintenanceDuration` | Duration | Output only. \[Output only\] A predetermined duration for the window, automatically chosen to be the smallest possible in the given scenario. |
| `startTime` | string | Start time of the window. This must be in UTC format that resolves to one of 00:00, 04:00, 08:00,12:00, 16:00, or 20:00. For example, both 13:00-5 and 08:00 are valid. |

### `NodeGroupMaintenanceWindow` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `duration` | string | Output only. \[Output only\] A predetermined duration for the window, automatically chosen to be the smallest possible in the given scenario. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `maintenanceDuration` | Duration | Output only. \[Output only\] A predetermined duration for the window, automatically chosen to be the smallest possible in the given scenario. |
| `startTime` | string | Start time of the window. This must be in UTC format that resolves to one of 00:00, 04:00, 08:00,12:00, 16:00, or 20:00. For example, both 13:00-5 and 08:00 are valid. |

### `NodeGroupNode` fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<AcceleratorConfig>` | Accelerators for this node. |
| `consumedResources` | InstanceConsumptionInfo | Output only. Node resources that are reserved by all instances. |
| `cpuOvercommitType` | string enum | CPU overcommit. Values: `CPU_OVERCOMMIT_TYPE_UNSPECIFIED`, `ENABLED`, `NONE`. |
| `disks` | `array<LocalDisk>` | Local disk configurations. |
| `instanceConsumptionData` | `array<InstanceConsumptionData>` | Output only. Instance data that shows consumed resources on the node. |
| `instances` | `array<string>` | Instances scheduled on this node. |
| `name` | string | The name of the node. |
| `nodeType` | string | The type of this node. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `serverBinding` | ServerBinding | Binding properties for the physical server. |
| `serverId` | string | Server ID associated with this node. |
| `status` | string enum | — Values: `CREATING`, `DELETING`, `INVALID`, `READY`, `REPAIRING`. |
| `totalResources` | InstanceConsumptionInfo | Output only. Total amount of available resources on the node. |
| `upcomingMaintenance` | UpcomingMaintenance (definitions by version: [`UpcomingMaintenance` (v1, preview)](./compute-14.md#upcomingmaintenance), [`UpcomingMaintenance` (beta)](./compute-14.md#upcomingmaintenance-beta), [`UpcomingMaintenance` (alpha)](./compute-14.md#upcomingmaintenance-alpha)) | Output only. \[Output Only\] The information about an upcoming maintenance event. |

### `NodeGroupsAddNodesRequest` fields

| Field | Type | Description |
|---|---|---|
| `additionalNodeCount` | integer (int32) | Count of additional nodes to be added to the node group. |

### `NodeGroupsDeleteNodesRequest` fields

| Field | Type | Description |
|---|---|---|
| `nodes` | `array<string>` | Names of the nodes to delete. |

### `NodeGroupsListNodes` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NodeGroupNode>` | A list of Node resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute.nodeGroupsListNodes for the list of nodes in the specified node group. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeGroupsPerformMaintenanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `nodes` | `array<string>` | \[Required\] List of nodes affected by the call. |
| `startTime` | string | The start time of the schedule. The timestamp is an RFC3339 string. |

### `NodeGroupsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `nodeGroups` | `array<NodeGroup>` (definitions by version: [`NodeGroup` (v1, preview)](#nodegroup), [`NodeGroup` (beta)](#nodegroup-beta), [`NodeGroup` (alpha)](#nodegroup-alpha)) | \[Output Only\] A list of node groups contained in this scope. |
| `warning` | object | \[Output Only\] An informational warning that appears when the nodeGroup list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeGroupsSetNodeTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `nodeTemplate` | string | Full or partial URL of the node template resource to be updated for this node group. |

### `NodeGroupsSimulateMaintenanceEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `nodes` | `array<string>` | Names of the nodes to go under maintenance simulation. |

### `NodeTemplate` fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<AcceleratorConfig>` | — |
| `cpuOvercommitType` | string enum | CPU overcommit. Values: `CPU_OVERCOMMIT_TYPE_UNSPECIFIED`, `ENABLED`, `NONE`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `disks` | `array<LocalDisk>` | — |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#nodeTemplate for node templates. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nodeAffinityLabels` | `map<string, string>` | Labels to use for node affinity, which will be used in instance scheduling. |
| `nodeType` | string | The node type to use for nodes group that are created from this template. |
| `nodeTypeFlexibility` | NodeTemplateNodeTypeFlexibility | Do not use. Instead, use the node_type property. |
| `region` | string | Output only. \[Output Only\] The name of the region where the node template resides, such as us-central1. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `serverBinding` | ServerBinding | Sets the binding properties for the physical server. Valid values include: - \*\[Default\]\* RESTART_NODE_ON_ANY_SERVER: Restarts VMs on any available physical server - RESTART_NODE_ON_MINIMAL_SERVERS: Restarts VMs on the same physical server whenever possible See Sole-tenant node options for more information. |
| `status` | string enum | Output only. \[Output Only\] The status of the node template. One of the following values:CREATING, READY, and DELETING. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `statusMessage` | string | Output only. \[Output Only\] An optional, human-readable explanation of the status. |

### `NodeTemplate` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<AcceleratorConfig>` | — |
| `cpuOvercommitType` | string enum | CPU overcommit. Values: `CPU_OVERCOMMIT_TYPE_UNSPECIFIED`, `ENABLED`, `NONE`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `disks` | `array<LocalDisk>` | — |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#nodeTemplate for node templates. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The resource name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nodeAffinityLabels` | `map<string, string>` | Labels to use for node affinity, which will be used in instance scheduling. |
| `nodeType` | string | The node type to use for nodes group that are created from this template. |
| `nodeTypeFlexibility` | NodeTemplateNodeTypeFlexibility | Do not use. Instead, use the node_type property. |
| `region` | string | Output only. \[Output Only\] The name of the region where the node template resides, such as us-central1. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `serverBinding` | ServerBinding | Sets the binding properties for the physical server. Valid values include: - \*\[Default\]\* RESTART_NODE_ON_ANY_SERVER: Restarts VMs on any available physical server - RESTART_NODE_ON_MINIMAL_SERVERS: Restarts VMs on the same physical server whenever possible See Sole-tenant node options for more information. |
| `status` | string enum | Output only. \[Output Only\] The status of the node template. One of the following values:CREATING, READY, and DELETING. Values: `CREATING`, `DELETING`, `INVALID`, `READY`. |
| `statusMessage` | string | Output only. \[Output Only\] An optional, human-readable explanation of the status. |

### `NodeTemplateAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NodeTemplatesScopedList>` | A list of NodeTemplatesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Alwayscompute#nodeTemplateAggregatedList for aggregated lists of node templates. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeTemplateList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NodeTemplate>` (definitions by version: [`NodeTemplate` (v1, preview, beta)](#nodetemplate), [`NodeTemplate` (alpha)](#nodetemplate-alpha)) | A list of NodeTemplate resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Always compute#nodeTemplateList for lists of node templates. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeTemplateNodeTypeFlexibility` fields

| Field | Type | Description |
|---|---|---|
| `cpus` | string | — |
| `localSsd` | string | — |
| `memory` | string | — |

### `NodeTemplatesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `nodeTemplates` | `array<NodeTemplate>` (definitions by version: [`NodeTemplate` (v1, preview, beta)](#nodetemplate), [`NodeTemplate` (alpha)](#nodetemplate-alpha)) | \[Output Only\] A list of node templates contained in this scope. |
| `warning` | object | \[Output Only\] An informational warning that appears when the node templates list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeType` fields

| Field | Type | Description |
|---|---|---|
| `cpuPlatform` | string | \[Output Only\] The CPU platform used by this node type. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definitions by version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus), [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this node type. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `guestCpus` | integer (int32) | \[Output Only\] The number of virtual CPUs that are available to the node type. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#nodeType for node types. |
| `localSsdGb` | integer (int32) | \[Output Only\] Local SSD available to the node type, defined in GB. |
| `maxVms` | integer (int32) | Output only. \[Output Only\] Maximum number of VMs that can be created for this node type. |
| `memoryMb` | integer (int32) | \[Output Only\] The amount of physical memory available to the node type, defined in MB. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `zone` | string | Output only. \[Output Only\] The name of the zone where the node type resides, such as us-central1-a. |

### `NodeType` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `cpuPlatform` | string | \[Output Only\] The CPU platform used by this node type. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this node type. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `guestCpus` | integer (int32) | \[Output Only\] The number of virtual CPUs that are available to the node type. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#nodeType for node types. |
| `localSsdGb` | integer (int32) | \[Output Only\] Local SSD available to the node type, defined in GB. |
| `maxVms` | integer (int32) | Output only. \[Output Only\] Maximum number of VMs that can be created for this node type. |
| `memoryMb` | integer (int32) | \[Output Only\] The amount of physical memory available to the node type, defined in MB. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `zone` | string | Output only. \[Output Only\] The name of the zone where the node type resides, such as us-central1-a. |

### `NodeTypeAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NodeTypesScopedList>` | A list of NodeTypesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Alwayscompute#nodeTypeAggregatedList for aggregated lists of node types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeTypeList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NodeType>` (definitions by version: [`NodeType` (v1, preview, beta)](#nodetype), [`NodeType` (alpha)](#nodetype-alpha)) | A list of NodeType resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource.Always compute#nodeTypeList for lists of node types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NodeTypesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `nodeTypes` | `array<NodeType>` (definitions by version: [`NodeType` (v1, preview, beta)](#nodetype), [`NodeType` (alpha)](#nodetype-alpha)) | \[Output Only\] A list of node types contained in this scope. |
| `warning` | object | \[Output Only\] An informational warning that appears when the node types list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NotificationEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `grpcSettings` | NotificationEndpointGrpcSettings | Settings of the gRPC notification endpoint including the endpoint URL and the retry duration. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#notificationEndpoint for notification endpoints. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `region` | string | Output only. \[Output Only\] URL of the region where the notification endpoint resides. This field applies only to the regional resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `NotificationEndpointAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, NotificationEndpointsScopedList>` | A list of NotificationEndpointsScopedList resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NotificationEndpointGrpcSettings` fields

| Field | Type | Description |
|---|---|---|
| `authority` | string | Optional. If specified, this field is used to set the authority header by the sender of notifications. See https://tools.ietf.org/html/rfc7540#section-8.1.2.3 |
| `endpoint` | string | Endpoint to which gRPC notifications are sent. This must be a valid gRPCLB DNS name. |
| `payloadName` | string | Optional. If specified, this field is used to populate the "name" field in gRPC requests. |
| `resendInterval` | Duration | Optional. This field is used to configure how often to send a full update of all non-healthy backends. If unspecified, full updates are not sent. If specified, must be in the range between 600 seconds to 3600 seconds. Nanos are disallowed. Can only be set for regional notification endpoints. |
| `retryDurationSec` | integer (uint32) | How much time (in seconds) is spent attempting notification retries until a successful response is received. Default is 30s. Limit is 20m (1200s). Must be a positive number. |

### `NotificationEndpointList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<NotificationEndpoint>` | A list of NotificationEndpoint resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#notificationEndpoint for notification endpoints. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `NotificationEndpointsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `resources` | `array<NotificationEndpoint>` | A list of NotificationEndpoints contained in this scope. |
| `warning` | object | Informational warning which replaces the list of notification endpoints when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `clientOperationId` | string | \[Output Only\] The value of `requestId` if you provided it in the request. Not present otherwise. |
| `creationTimestamp` | string | \[Deprecated\] This field is deprecated. |
| `description` | string | \[Output Only\] A textual description of the operation, which is set when the operation is created. |
| `endTime` | string | \[Output Only\] The time that this operation was completed. This value is inRFC3339 text format. |
| `error` | object | \[Output Only\] If errors are generated during processing of the operation, this field will be populated. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `getHealthOperationMetadata` | GetHealthOperationMetadata | Output only. Metadata for GetHealth operations. |
| `getVersionOperationMetadata` | GetVersionOperationMetadata | — |
| `httpErrorMessage` | string | \[Output Only\] If the operation fails, this field contains the HTTP error message that was returned, such as `NOT FOUND`. |
| `httpErrorStatusCode` | integer (int32) | \[Output Only\] If the operation fails, this field contains the HTTP error status code that was returned. For example, a `404` means the resource was not found. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the operation. This identifier is defined by the server. |
| `insertTime` | string | \[Output Only\] The time that this operation was requested. This value is inRFC3339 text format. |
| `instancesBulkInsertOperationMetadata` | InstancesBulkInsertOperationMetadata | — |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always `compute#operation` for Operation resources. |
| `name` | string | \[Output Only\] Name of the operation. |
| `operationGroupId` | string | Output only. \[Output Only\] An ID that represents a group of operations, such as when a group of operations results from a `bulkInsert` API request. |
| `operationType` | string | \[Output Only\] The type of operation, such as `insert`, `update`, or `delete`, and so on. |
| `progress` | integer (int32) | \[Output Only\] An optional progress indicator that ranges from 0 to 100. There is no requirement that this be linear or support any granularity of operations. This should not be used to guess when the operation will be complete. This number should monotonically increase as the operation progresses. |
| `region` | string | \[Output Only\] The URL of the region where the operation resides. Only applicable when performing regional operations. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `setCommonInstanceMetadataOperationMetadata` | SetCommonInstanceMetadataOperationMetadata | Output only. \[Output Only\] If the operation is for projects.setCommonInstanceMetadata, this field will contain information on all underlying zonal actions and their state. |
| `startTime` | string | \[Output Only\] The time that this operation was started by the server. This value is inRFC3339 text format. |
| `status` | string enum | \[Output Only\] The status of the operation, which can be one of the following: `PENDING`, `RUNNING`, or `DONE`. Values: `DONE`, `PENDING`, `RUNNING`. |
| `statusMessage` | string | \[Output Only\] An optional textual description of the current status of the operation. |
| `targetId` | string (uint64) | \[Output Only\] The unique target ID, which identifies a specific incarnation of the target resource. |
| `targetLink` | string | \[Output Only\] The URL of the resource that the operation modifies. For operations related to creating a snapshot, this points to the disk that the snapshot was created from. |
| `user` | string | \[Output Only\] User who requested the operation, for example: `user@example.com` or `alice_smith_identifier (global/workforcePools/example-com-us-employees)`. |
| `warnings` | `array<object>` | \[Output Only\] If warning messages are generated during processing of the operation, this field will be populated. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |
| `zone` | string | \[Output Only\] The URL of the zone where the operation resides. Only applicable when performing per-zone operations. |

### `Operation` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `clientOperationId` | string | \[Output Only\] The value of `requestId` if you provided it in the request. Not present otherwise. |
| `creationTimestamp` | string | \[Deprecated\] This field is deprecated. |
| `description` | string | \[Output Only\] A textual description of the operation, which is set when the operation is created. |
| `endTime` | string | \[Output Only\] The time that this operation was completed. This value is inRFC3339 text format. |
| `error` | object | \[Output Only\] If errors are generated during processing of the operation, this field will be populated. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `firewallPolicyRuleOperationMetadata` | FirewallPolicyRuleOperationMetadata | Output only. \[Output Only\] Metadata containing the allocated priority from the networkFirewallPolicies.addRule and regionNetworkFirewallPolicies.addRule methods if not explicitly provided by the user. |
| `getHealthOperationMetadata` | GetHealthOperationMetadata | Output only. Metadata for GetHealth operations. |
| `getVersionOperationMetadata` | GetVersionOperationMetadata | — |
| `httpErrorMessage` | string | \[Output Only\] If the operation fails, this field contains the HTTP error message that was returned, such as `NOT FOUND`. |
| `httpErrorStatusCode` | integer (int32) | \[Output Only\] If the operation fails, this field contains the HTTP error status code that was returned. For example, a `404` means the resource was not found. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the operation. This identifier is defined by the server. |
| `insertTime` | string | \[Output Only\] The time that this operation was requested. This value is inRFC3339 text format. |
| `instancesBulkInsertOperationMetadata` | InstancesBulkInsertOperationMetadata | — |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always `compute#operation` for Operation resources. |
| `name` | string | \[Output Only\] Name of the operation. |
| `operationGroupId` | string | Output only. \[Output Only\] An ID that represents a group of operations, such as when a group of operations results from a `bulkInsert` API request. |
| `operationType` | string | \[Output Only\] The type of operation, such as `insert`, `update`, or `delete`, and so on. |
| `progress` | integer (int32) | \[Output Only\] An optional progress indicator that ranges from 0 to 100. There is no requirement that this be linear or support any granularity of operations. This should not be used to guess when the operation will be complete. This number should monotonically increase as the operation progresses. |
| `region` | string | \[Output Only\] The URL of the region where the operation resides. Only applicable when performing regional operations. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `setCommonInstanceMetadataOperationMetadata` | SetCommonInstanceMetadataOperationMetadata | Output only. \[Output Only\] If the operation is for projects.setCommonInstanceMetadata, this field will contain information on all underlying zonal actions and their state. |
| `startTime` | string | \[Output Only\] The time that this operation was started by the server. This value is inRFC3339 text format. |
| `status` | string enum | \[Output Only\] The status of the operation, which can be one of the following: `PENDING`, `RUNNING`, or `DONE`. Values: `DONE`, `PENDING`, `RUNNING`. |
| `statusMessage` | string | \[Output Only\] An optional textual description of the current status of the operation. |
| `targetId` | string (uint64) | \[Output Only\] The unique target ID, which identifies a specific incarnation of the target resource. |
| `targetLink` | string | \[Output Only\] The URL of the resource that the operation modifies. For operations related to creating a snapshot, this points to the disk that the snapshot was created from. |
| `user` | string | \[Output Only\] User who requested the operation, for example: `user@example.com` or `alice_smith_identifier (global/workforcePools/example-com-us-employees)`. |
| `warnings` | `array<object>` | \[Output Only\] If warning messages are generated during processing of the operation, this field will be populated. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |
| `zone` | string | \[Output Only\] The URL of the zone where the operation resides. Only applicable when performing per-zone operations. |

### `Operation` (preview) fields

| Field | Type | Description |
|---|---|---|
| `clientOperationId` | string | \[Output Only\] The value of `requestId` if you provided it in the request. Not present otherwise. |
| `creationTimestamp` | string | \[Deprecated\] This field is deprecated. |
| `description` | string | \[Output Only\] A textual description of the operation, which is set when the operation is created. |
| `details` | OperationDetails | \[Output Only\] Extended details about the operation's execution. |
| `endTime` | string | \[Output Only\] The time that this operation was completed. This value is inRFC3339 text format. |
| `error` | object | \[Output Only\] If errors are generated during processing of the operation, this field will be populated. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `getHealthOperationMetadata` | GetHealthOperationMetadata | Output only. Metadata for GetHealth operations. |
| `getVersionOperationMetadata` | GetVersionOperationMetadata | — |
| `httpErrorMessage` | string | \[Output Only\] If the operation fails, this field contains the HTTP error message that was returned, such as `NOT FOUND`. |
| `httpErrorStatusCode` | integer (int32) | \[Output Only\] If the operation fails, this field contains the HTTP error status code that was returned. For example, a `404` means the resource was not found. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the operation. This identifier is defined by the server. |
| `insertTime` | string | \[Output Only\] The time that this operation was requested. This value is inRFC3339 text format. |
| `instancesBulkInsertOperationMetadata` | InstancesBulkInsertOperationMetadata | — |
| `instancesTroubleshootOperationMetadata` | InstancesTroubleshootOperationMetadata | Output only. \[Output Only\] Operation metadata for instances.troubleshoot. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always `compute#operation` for Operation resources. |
| `name` | string | \[Output Only\] Name of the operation. |
| `operationGroupId` | string | Output only. \[Output Only\] An ID that represents a group of operations, such as when a group of operations results from a `bulkInsert` API request. |
| `operationType` | string | \[Output Only\] The type of operation, such as `insert`, `update`, or `delete`, and so on. |
| `progress` | integer (int32) | \[Output Only\] An optional progress indicator that ranges from 0 to 100. There is no requirement that this be linear or support any granularity of operations. This should not be used to guess when the operation will be complete. This number should monotonically increase as the operation progresses. |
| `region` | string | \[Output Only\] The URL of the region where the operation resides. Only applicable when performing regional operations. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `setCommonInstanceMetadataOperationMetadata` | SetCommonInstanceMetadataOperationMetadata | Output only. \[Output Only\] If the operation is for projects.setCommonInstanceMetadata, this field will contain information on all underlying zonal actions and their state. |
| `startTime` | string | \[Output Only\] The time that this operation was started by the server. This value is inRFC3339 text format. |
| `status` | string enum | \[Output Only\] The status of the operation, which can be one of the following: `PENDING`, `RUNNING`, or `DONE`. Values: `DONE`, `PENDING`, `RUNNING`. |
| `statusMessage` | string | \[Output Only\] An optional textual description of the current status of the operation. |
| `targetId` | string (uint64) | \[Output Only\] The unique target ID, which identifies a specific incarnation of the target resource. |
| `targetLink` | string | \[Output Only\] The URL of the resource that the operation modifies. For operations related to creating a snapshot, this points to the disk that the snapshot was created from. |
| `user` | string | \[Output Only\] User who requested the operation, for example: `user@example.com` or `alice_smith_identifier (global/workforcePools/example-com-us-employees)`. |
| `warnings` | `array<object>` | \[Output Only\] If warning messages are generated during processing of the operation, this field will be populated. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |
| `zone` | string | \[Output Only\] The URL of the zone where the operation resides. Only applicable when performing per-zone operations. |

### `OperationAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `items` | `map<string, OperationsScopedList>` | \[Output Only\] A map of scoped operation lists. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always `compute#operationAggregatedList` for aggregated lists of operations. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger than `maxResults`, use the `nextPageToken` as a value for the query parameter `pageToken` in the next list request. Subsequent list requests will have their own `nextPageToken` to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `OperationDetails` fields

| Field | Type | Description |
|---|---|---|
| `data` | `map<string, any (google.protobuf.Value)>` | Machine readable data from the message. |
| `message` | string | Human or AI readable details on execution of the operation. |

### `OperationList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `items` | `array<Operation>` (definitions by version: [`Operation` (v1, beta)](#operation), [`Operation` (preview)](#operation-preview), [`Operation` (alpha)](#operation-alpha)) | \[Output Only\] A list of Operation resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always `compute#operations` for Operations resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger than `maxResults`, use the `nextPageToken` as a value for the query parameter `pageToken` in the next list request. Subsequent list requests will have their own `nextPageToken` to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `OperationsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `operations` | `array<Operation>` (definitions by version: [`Operation` (v1, beta)](#operation), [`Operation` (preview)](#operation-preview), [`Operation` (alpha)](#operation-alpha)) | \[Output Only\] A list of operations contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of operations when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `OrganizationRolloutsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Rollout>` | A list of Rollout resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `OrganizationSecurityPoliciesListAssociationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `associations` | `array<SecurityPolicyAssociation>` | A list of associations. |
| `kind` | string | Output only. \[Output Only\] Type of securityPolicy associations. Alwayscompute#organizationSecurityPoliciesListAssociations for lists of securityPolicy associations. |

### `OrganizationVmExtensionPolicyAggregatedListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, VmExtensionPoliciesScopedList>` | A list of VmExtensionPoliciesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#OrganizationVmExtensionPolicyAggregatedList for lists of VmExtensionPolicies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `OriginAuthenticationMethod` fields

| Field | Type | Description |
|---|---|---|
| `jwt` | Jwt | — |

### `OutlierDetection` fields

| Field | Type | Description |
|---|---|---|
| `baseEjectionTime` | Duration | The base time that a backend endpoint is ejected for. Defaults to 30000ms or 30s. After a backend endpoint is returned back to the load balancing pool, it can be ejected again in another ejection analysis. Thus, the total ejection time is equal to the base ejection time multiplied by the number of times the backend endpoint has been ejected. Defaults to 30000ms or 30s. |
| `consecutiveErrors` | integer (int32) | Number of consecutive errors before a backend endpoint is ejected from the load balancing pool. When the backend endpoint is accessed over HTTP, a 5xx return code qualifies as an error. Defaults to 5. |
| `consecutiveGatewayFailure` | integer (int32) | The number of consecutive gateway failures (502, 503, 504 status or connection errors that are mapped to one of those status codes) before a consecutive gateway failure ejection occurs. Defaults to 3. |
| `enforcingConsecutiveErrors` | integer (int32) | The percentage chance that a backend endpoint will be ejected when an outlier status is detected through consecutive 5xx. This setting can be used to disable ejection or to ramp it up slowly. Defaults to 0. |
| `enforcingConsecutiveGatewayFailure` | integer (int32) | The percentage chance that a backend endpoint will be ejected when an outlier status is detected through consecutive gateway failures. This setting can be used to disable ejection or to ramp it up slowly. Defaults to 100. |
| `enforcingSuccessRate` | integer (int32) | The percentage chance that a backend endpoint will be ejected when an outlier status is detected through success rate statistics. This setting can be used to disable ejection or to ramp it up slowly. Defaults to 100. Not supported when the backend service uses Serverless NEG. |
| `interval` | Duration | Time interval between ejection analysis sweeps. This can result in both new ejections and backend endpoints being returned to service. The interval is equal to the number of seconds as defined in outlierDetection.interval.seconds plus the number of nanoseconds as defined in outlierDetection.interval.nanos. Defaults to 1 second. |
| `maxEjectionPercent` | integer (int32) | Maximum percentage of backend endpoints in the load balancing pool for the backend service that can be ejected if the ejection conditions are met. Defaults to 50%. |
| `successRateMinimumHosts` | integer (int32) | The number of backend endpoints in the load balancing pool that must have enough request volume to detect success rate outliers. If the number of backend endpoints is fewer than this setting, outlier detection via success rate statistics is not performed for any backend endpoint in the load balancing pool. Defaults to 5. Not supported when the backend service uses Serverless NEG. |
| `successRateRequestVolume` | integer (int32) | The minimum number of total requests that must be collected in one interval (as defined by the interval duration above) to include this backend endpoint in success rate based outlier detection. If the volume is lower than this setting, outlier detection via success rate statistics is not performed for that backend endpoint. Defaults to 100. Not supported when the backend service uses Serverless NEG. |
| `successRateStdevFactor` | integer (int32) | This factor is used to determine the ejection threshold for success rate outlier ejection. The ejection threshold is the difference between the mean success rate, and the product of this factor and the standard deviation of the mean success rate: mean - (stdev \* successRateStdevFactor). This factor is divided by a thousand to get a double. That is, if the desired factor is 1.9, the runtime value should be 1900. Defaults to 1900. Not supported when the backend service uses Serverless NEG. |

### `PacketIntervals` fields

| Field | Type | Description |
|---|---|---|
| `avgMs` | string (int64) | Average observed inter-packet interval in milliseconds. |
| `duration` | string enum | From how long ago in the past these intervals were observed. Values: `DURATION_UNSPECIFIED`, `HOUR`, `MAX`, `MINUTE`. |
| `maxMs` | string (int64) | Maximum observed inter-packet interval in milliseconds. |
| `minMs` | string (int64) | Minimum observed inter-packet interval in milliseconds. |
| `numIntervals` | string (int64) | Number of inter-packet intervals from which these statistics were derived. |
| `type` | string enum | The type of packets for which inter-packet intervals were computed. Values: `LOOPBACK`, `RECEIVE`, `TRANSMIT`, `TYPE_UNSPECIFIED`. |

### `PacketMirroring` fields

| Field | Type | Description |
|---|---|---|
| `collectorIlb` | PacketMirroringForwardingRuleInfo | The Forwarding Rule resource of typeloadBalancingScheme=INTERNAL that will be used as collector for mirrored traffic. The specified forwarding rule must have isMirroringCollector set to true. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enable` | string enum | Indicates whether or not this packet mirroring takes effect. If set to FALSE, this packet mirroring policy will not be enforced on the network. The default is TRUE. Values: `FALSE`, `TRUE`. |
| `filter` | PacketMirroringFilter | Filter for mirrored traffic. If unspecified, all IPv4 traffic is mirrored. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#packetMirroring for packet mirrorings. |
| `mirroredResources` | PacketMirroringMirroredResourceInfo | PacketMirroring mirroredResourceInfos. MirroredResourceInfo specifies a set of mirrored VM instances, subnetworks and/or tags for which traffic from/to all VM instances will be mirrored. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | PacketMirroringNetworkInfo | Specifies the mirrored VPC network. Only packets in this network will be mirrored. All mirrored VMs should have a NIC in the given network. All mirrored subnetworks should belong to the given network. |
| `priority` | integer (uint32) | The priority of applying this configuration. Priority is used to break ties in cases where there is more than one matching rule. In the case of two rules that apply for a given Instance, the one with the lowest-numbered priority value wins. Default value is 1000. Valid range is 0 through 65535. |
| `region` | string | \[Output Only\] URI of the region where the packetMirroring resides. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `PacketMirroring` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `collectorIlb` | PacketMirroringForwardingRuleInfo | The Forwarding Rule resource of typeloadBalancingScheme=INTERNAL that will be used as collector for mirrored traffic. The specified forwarding rule must have isMirroringCollector set to true. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enable` | string enum | Indicates whether or not this packet mirroring takes effect. If set to FALSE, this packet mirroring policy will not be enforced on the network. The default is TRUE. Values: `FALSE`, `TRUE`. |
| `filter` | PacketMirroringFilter | Filter for mirrored traffic. If unspecified, all IPv4 traffic is mirrored. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#packetMirroring for packet mirrorings. |
| `mirroredResources` | PacketMirroringMirroredResourceInfo | PacketMirroring mirroredResourceInfos. MirroredResourceInfo specifies a set of mirrored VM instances, subnetworks and/or tags for which traffic from/to all VM instances will be mirrored. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | PacketMirroringNetworkInfo | Specifies the mirrored VPC network. Only packets in this network will be mirrored. All mirrored VMs should have a NIC in the given network. All mirrored subnetworks should belong to the given network. |
| `priority` | integer (uint32) | The priority of applying this configuration. Priority is used to break ties in cases where there is more than one matching rule. In the case of two rules that apply for a given Instance, the one with the lowest-numbered priority value wins. Default value is 1000. Valid range is 0 through 65535. |
| `region` | string | \[Output Only\] URI of the region where the packetMirroring resides. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |

### `PacketMirroringAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, PacketMirroringsScopedList>` | A list of PacketMirroring resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `PacketMirroringFilter` fields

| Field | Type | Description |
|---|---|---|
| `IPProtocols` | `array<string>` | Protocols that apply as filter on mirrored traffic. If no protocols are specified, all traffic that matches the specified CIDR ranges is mirrored. If neither cidrRanges nor IPProtocols is specified, all IPv4 traffic is mirrored. |
| `cidrRanges` | `array<string>` | One or more IPv4 or IPv6 CIDR ranges that apply as filters on the source (ingress) or destination (egress) IP in the IP header. If no ranges are specified, all IPv4 traffic that matches the specified IPProtocols is mirrored. If neither cidrRanges nor IPProtocols is specified, all IPv4 traffic is mirrored. To mirror all IPv4 and IPv6 traffic, use "0.0.0.0/0,::/0". |
| `direction` | string enum | Direction of traffic to mirror, either INGRESS, EGRESS, or BOTH. The default is BOTH. Values: `BOTH`, `EGRESS`, `INGRESS`. |

### `PacketMirroringForwardingRuleInfo` fields

| Field | Type | Description |
|---|---|---|
| `canonicalUrl` | string | Output only. \[Output Only\] Unique identifier for the forwarding rule; defined by the server. |
| `url` | string | Resource URL to the forwarding rule representing the ILB configured as destination of the mirrored traffic. |

### `PacketMirroringList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<PacketMirroring>` (definitions by version: [`PacketMirroring` (v1, preview, beta)](#packetmirroring), [`PacketMirroring` (alpha)](#packetmirroring-alpha)) | A list of PacketMirroring resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#packetMirroring for packetMirrorings. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `PacketMirroringMirroredResourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<PacketMirroringMirroredResourceInfoInstanceInfo>` | A set of virtual machine instances that are being mirrored. They must live in zones contained in the same region as this packetMirroring. Note that this config will apply only to those network interfaces of the Instances that belong to the network specified in this packetMirroring. You may specify a maximum of 50 Instances. |
| `subnetworks` | `array<PacketMirroringMirroredResourceInfoSubnetInfo>` | A set of subnetworks for which traffic from/to all VM instances will be mirrored. They must live in the same region as this packetMirroring. You may specify a maximum of 5 subnetworks. |
| `tags` | `array<string>` | A set of mirrored tags. Traffic from/to all VM instances that have one or more of these tags will be mirrored. |

### `PacketMirroringMirroredResourceInfoInstanceInfo` fields

| Field | Type | Description |
|---|---|---|
| `canonicalUrl` | string | Output only. \[Output Only\] Unique identifier for the instance; defined by the server. |
| `url` | string | Resource URL to the virtual machine instance which is being mirrored. |

### `PacketMirroringMirroredResourceInfoSubnetInfo` fields

| Field | Type | Description |
|---|---|---|
| `canonicalUrl` | string | Output only. \[Output Only\] Unique identifier for the subnetwork; defined by the server. |
| `url` | string | Resource URL to the subnetwork for which traffic from/to all VM instances will be mirrored. |

### `PacketMirroringNetworkInfo` fields

| Field | Type | Description |
|---|---|---|
| `canonicalUrl` | string | Output only. \[Output Only\] Unique identifier for the network; defined by the server. |
| `url` | string | URL of the network resource. |

### `PacketMirroringsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `packetMirrorings` | `array<PacketMirroring>` (definitions by version: [`PacketMirroring` (v1, preview, beta)](#packetmirroring), [`PacketMirroring` (alpha)](#packetmirroring-alpha)) | A list of packetMirrorings contained in this scope. |
| `warning` | object | Informational warning which replaces the list of packetMirrorings when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `PartitionFormability` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorTopology` | string | Topological shape (e.g., "4x4x4"). |
| `parent` | string | Partition ID of a partition that is a direct parent in the tree hierarchy. In case the partition represents a full cube, it doesn't have a parent field. |
| `partitionId` | string | Identifier for this topological block. |
| `status` | PartitionFormabilityStatus | Output only. Defines the status of the partition. |
| `subblock` | string | The URL of the capacity subblock. |

### `PartitionFormabilityStatus` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorInterconnect` | string | URL of the AcceleratorInterconnect utilizing this partition. |
| `error` | object | Detailed error status if the subblock has wrong or no provisioning. When set, only subblock and error are populated. |
| `error.errors` | `array<object>` | \[Output Only\] The array of errors encountered while processing this operation. |
| `error.errors[].code` | string | \[Output Only\] The error type identifier for this error. |
| `error.errors[].errorDetails` | `array<object>` | \[Output Only\] An optional list of messages that contain the error details. There is a set of defined message types to use for providing details.The syntax depends on the error code. For example, QuotaExceededInfo will have details when the error code is QUOTA_EXCEEDED. |
| `error.errors[].errorDetails[].errorInfo` | ErrorInfo | Error information containing structured domain, reason, and metadata. |
| `error.errors[].errorDetails[].help` | Help | Links and information to help the user resolve the error. |
| `error.errors[].errorDetails[].localizedMessage` | LocalizedMessage | A localized human-readable error message intended for end users. |
| `error.errors[].errorDetails[].quotaInfo` | QuotaExceededInfo | Details about quota limits and metrics when a quota is exceeded. |
| `error.errors[].location` | string | \[Output Only\] Indicates the field in the request that caused the error. This property is optional. |
| `error.errors[].message` | string | \[Output Only\] An optional, human-readable error message. |
| `infrastructureHealth` | string enum | Physical health of the underlying infrastructure. Values: `DEGRADED`, `HEALTHY`, `INFRASTRUCTURE_HEALTH_UNSPECIFIED`, `UNHEALTHY`. |
| `instance` | string | URL of an instance provisioned in a single-host partitionID at the lowest level of the partition tree. Empty if the instance is missing. |
| `instanceState` | string enum | State of the instances within this partition. Values: `INSTANCE_STATE_UNSPECIFIED`, `NOT_READY`, `RUNNING`. |
| `state` | string enum | Current formability state. Values: `NOT_READY`, `READY`, `READY_DEGRADED`, `STATE_UNSPECIFIED`. |
| `usageState` | string enum | Usage state indicating if the partition is occupied. Values: `FREE`, `IN_USE`, `USAGE_STATE_UNSPECIFIED`. |

### `PartnerMetadata` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | Instance-level hash to be used for optimistic locking. |
| `partnerMetadata` | `map<string, StructuredEntries>` | Partner Metadata assigned to the instance. A map from a subdomain to entries map. Subdomain name must be compliant withRFC1035 definition. The total size of all keys and values must be less than 2MB. Subdomain 'metadata.compute.googleapis.com' is reserverd for instance's metadata. |

### `PathMatcher` fields

| Field | Type | Description |
|---|---|---|
| `defaultCustomErrorResponsePolicy` | CustomErrorResponsePolicy | defaultCustomErrorResponsePolicy specifies how the Load Balancer returns error responses when BackendServiceorBackendBucket responds with an error. This policy takes effect at the PathMatcher level and applies only when no policy has been defined for the error code at lower levels likeRouteRule and PathRule within thisPathMatcher. If an error code does not have a policy defined in defaultCustomErrorResponsePolicy, then a policy defined for the error code in UrlMap.defaultCustomErrorResponsePolicy takes effect. For example, consider a UrlMap with the following configuration: - UrlMap.defaultCustomErrorResponsePolicy is configured with policies for 5xx and 4xx errors - A RouteRule for /coming_soon/ is configured for the error code 404. If the request is for www.myotherdomain.com and a404 is encountered, the policy underUrlMap.defaultCustomErrorResponsePolicy takes effect. If a404 response is encountered for the requestwww.example.com/current_events/, the pathMatcher's policy takes effect. If however, the request forwww.example.com/coming_soon/ encounters a 404, the policy in RouteRule.customErrorResponsePolicy takes effect. If any of the requests in this example encounter a 500 error code, the policy atUrlMap.defaultCustomErrorResponsePolicy takes effect. When used in conjunction withpathMatcher.defaultRouteAction.retryPolicy, retries take precedence. Only once all retries are exhausted, thedefaultCustomErrorResponsePolicy is applied. While attempting a retry, if load balancer is successful in reaching the service, the defaultCustomErrorResponsePolicy is ignored and the response from the service is returned to the client. defaultCustomErrorResponsePolicy is supported only for global external Application Load Balancers. |
| `defaultRouteAction` | HttpRouteAction (definitions by version: [`HttpRouteAction` (v1, beta, alpha)](./compute-5.md#httprouteaction), [`HttpRouteAction` (preview)](./compute-5.md#httprouteaction-preview)) | defaultRouteAction takes effect when none of the pathRules or routeRules match. The load balancer performs advanced routing actions, such as URL rewrites and header transformations, before forwarding the request to the selected backend. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. URL maps for classic Application Load Balancers only support the urlRewrite action within a path matcher'sdefaultRouteAction. |
| `defaultService` | string | The full or partial URL to the BackendService resource. This URL is used if none of the pathRules orrouteRules defined by this PathMatcher are matched. For example, the following are all valid URLs to a BackendService resource: - https://www.googleapis.com/compute/v1/projects/project/global/backendServices/backendService - compute/v1/projects/project/global/backendServices/backendService - global/backendServices/backendService If defaultRouteAction is also specified, advanced routing actions, such as URL rewrites, take effect before sending the request to the backend. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. Authorization requires one or more of the following Google IAM permissions on the specified resource default_service: - compute.backendBuckets.use - compute.backendServices.use |
| `defaultUrlRedirect` | HttpRedirectAction | When none of the specified pathRules orrouteRules match, the request is redirected to a URL specified by defaultUrlRedirect. Only one of defaultUrlRedirect, defaultService or defaultRouteAction.weightedBackendService can be set. Not supported when the URL map is bound to a target gRPC proxy. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `headerAction` | HttpHeaderAction | Specifies changes to request and response headers that need to take effect for the selected backend service. HeaderAction specified here are applied after the matchingHttpRouteRule HeaderAction and before theHeaderAction in the UrlMap HeaderAction is not supported for load balancers that have their loadBalancingScheme set to EXTERNAL. Not supported when the URL map is bound to a target gRPC proxy that has validateForProxyless field set to true. |
| `name` | string | The name to which this PathMatcher is referred by theHostRule. |
| `pathRules` | `array<PathRule>` | The list of path rules. Use this list instead of routeRules when routing based on simple path matching is all that's required. A path rule can only include a wildcard character (\*) after a forward slash character ("/"). The order by which path rules are specified does not matter. Matches are always done on the longest-path-first basis. For example: a pathRule with a path /a/b/c/\* will match before /a/b/\* irrespective of the order in which those paths appear in this list. Within a given pathMatcher, only one ofpathRules or routeRules must be set. |
| `routeRules` | `array<HttpRouteRule>` (definitions by version: [`HttpRouteRule` (v1, preview)](./compute-5.md#httprouterule), [`HttpRouteRule` (beta, alpha)](./compute-5.md#httprouterule-beta)) | The list of HTTP route rules. Use this list instead ofpathRules when advanced route matching and routing actions are desired. routeRules are evaluated in order of priority, from the lowest to highest number. Within a given pathMatcher, you can set only one ofpathRules or routeRules. |

### `PathRule` fields

| Field | Type | Description |
|---|---|---|
| `customErrorResponsePolicy` | CustomErrorResponsePolicy | customErrorResponsePolicy specifies how the Load Balancer returns error responses when BackendServiceorBackendBucket responds with an error. If a policy for an error code is not configured for the PathRule, a policy for the error code configured inpathMatcher.defaultCustomErrorResponsePolicy is applied. If one is not specified inpathMatcher.defaultCustomErrorResponsePolicy, the policy configured in UrlMap.defaultCustomErrorResponsePolicy takes effect. For example, consider a UrlMap with the following configuration: - UrlMap.defaultCustomErrorResponsePolicy are configured with policies for 5xx and 4xx errors - A PathRule for /coming_soon/ is configured for the error code 404. If the request is for www.myotherdomain.com and a404 is encountered, the policy underUrlMap.defaultCustomErrorResponsePolicy takes effect. If a404 response is encountered for the requestwww.example.com/current_events/, the pathMatcher's policy takes effect. If however, the request forwww.example.com/coming_soon/ encounters a 404, the policy in PathRule.customErrorResponsePolicy takes effect. If any of the requests in this example encounter a 500 error code, the policy atUrlMap.defaultCustomErrorResponsePolicy takes effect. customErrorResponsePolicy is supported only for global external Application Load Balancers. |
| `paths` | `array<string>` | The list of path patterns to match. Each must start with / and the only place a \* is allowed is at the end following a /. The string fed to the path matcher does not include any text after the first ? or #, and those chars are not allowed here. |
| `routeAction` | HttpRouteAction (definitions by version: [`HttpRouteAction` (v1, beta, alpha)](./compute-5.md#httprouteaction), [`HttpRouteAction` (preview)](./compute-5.md#httprouteaction-preview)) | In response to a matching path, the load balancer performs advanced routing actions, such as URL rewrites and header transformations, before forwarding the request to the selected backend. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. URL maps for classic Application Load Balancers only support the urlRewrite action within a path rule'srouteAction. |
| `service` | string | The full or partial URL of the backend service resource to which traffic is directed if this rule is matched. If routeAction is also specified, advanced routing actions, such as URL rewrites, take effect before sending the request to the backend. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. |
| `urlRedirect` | HttpRedirectAction | When a path pattern is matched, the request is redirected to a URL specified by urlRedirect. Only one of urlRedirect, service orrouteAction.weightedBackendService can be set. Not supported when the URL map is bound to a target gRPC proxy. |

### `PeerAuthenticationMethod` fields

| Field | Type | Description |
|---|---|---|
| `mtls` | MutualTls | Set if mTLS is used for peer authentication. |

### `PerInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | Fingerprint of this per-instance config. This field can be used in optimistic locking. It is ignored when inserting a per-instance config. An up-to-date fingerprint must be provided in order to update an existing per-instance configuration or the field needs to be unset. |
| `name` | string | The name of a per-instance configuration and its corresponding instance. Serves as a merge key during UpdatePerInstanceConfigs operations, that is, if a per-instance configuration with the same name exists then it will be updated, otherwise a new one will be created for the VM instance with the same name. An attempt to create a per-instance configuration for a VM instance that either doesn't exist or is not part of the group will result in an error. |
| `preservedState` | PreservedState | The intended preserved state for the given instance. Does not contain preserved state generated from a stateful policy. |
| `status` | string enum | The status of applying this per-instance configuration on the corresponding managed instance. Values: `APPLYING`, `DELETING`, `EFFECTIVE`, `NONE`, `UNAPPLIED`, `UNAPPLIED_DELETION`. |

### `PeriodicPartialMaintenanceSchedule` fields

| Field | Type | Description |
|---|---|---|
| `subType` | string enum | The maintenance type in which the zone is during the given window. Values: `MAINTENANCE_SUBTYPE_UNSPECIFIED`, `MAINTENANCE_TYPE_CUSTOMER_MAINTENANCE`, `MAINTENANCE_TYPE_DISRUPTIVE_UPGRADE`, `MAINTENANCE_TYPE_STABLE`, `MAINTENANCE_TYPE_TRANSITION`. |
| `targetResource` | string | The target resource that the maintenance window is for. For example, "projects/my-project/zones/us-central1-a". |
| `type` | string enum | — Values: `MAINTENANCE_TYPE_UNSPECIFIED`, `PRIVATE_ZONE_MAINTENANCE`. |
| `windowEndTime` | DateTime | The end civil timestamp of the window (not inclusive). This contains a time zone. |
| `windowStartTime` | DateTime | The start civil timestamp of the window. This contains a time zone. |

### `Permission` fields

| Field | Type | Description |
|---|---|---|
| `constraints` | `array<PermissionConstraint>` | Extra custom constraints. The constraints are ANDed together. |
| `hosts` | `array<string>` | Used in Ingress or Egress Gateway cases to specify hosts that the policy applies to. Exact match, prefix match, and suffix match are supported. |
| `methods` | `array<string>` | HTTP method. |
| `notHosts` | `array<string>` | Negate of hosts. Specifies exclusions. |
| `notMethods` | `array<string>` | Negate of methods. Specifies exclusions. |
| `notPaths` | `array<string>` | Negate of paths. Specifies exclusions. |
| `notPorts` | `array<string>` | Negate of ports. Specifies exclusions. |
| `paths` | `array<string>` | HTTP request paths or gRPC methods. Exact match, prefix match, and suffix match are supported. |
| `ports` | `array<string>` | Port names or numbers. |

### `PermissionConstraint` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Key of the constraint. |
| `values` | `array<string>` | A list of allowed values. |

### `PersistentDiskResourceCommitment` fields

| Field | Type | Description |
|---|---|---|
| `amount` | string (int64) | Required. The amount of the resource to commit to, in GiB. |
| `dimensionType` | string enum | The specific dimension of the product for this amount. Values: `CAPACITY_OPTIMIZED`, `DIMENSION_TYPE_UNSPECIFIED`, `READ_OPTIMIZED`, `WRITE_OPTIMIZED`. |
| `productType` | string enum | The PD product being committed to. All entries in a Commitment.persistent_disk_resources list must have the same product_type. Values: `HYPERDISK_EXAPOOL_BALANCED`, `HYPERDISK_EXAPOOL_THROUGHPUT`, `PRODUCT_TYPE_UNSPECIFIED`. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `PreconfiguredWafSet` fields

| Field | Type | Description |
|---|---|---|
| `expressionSets` | `array<WafExpressionSet>` | List of entities that are currently supported for WAF rules. |

### `PreservedState` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `map<string, PreservedStatePreservedDisk>` | Preserved disks defined for this instance. This map is keyed with the device names of the disks. |
| `externalIPs` | `map<string, PreservedStatePreservedNetworkIp>` | Preserved external IPs defined for this instance. This map is keyed with the name of the network interface. |
| `internalIPs` | `map<string, PreservedStatePreservedNetworkIp>` | Preserved internal IPs defined for this instance. This map is keyed with the name of the network interface. |
| `metadata` | `map<string, string>` | Preserved metadata defined for this instance. |

### `PreservedStatePreservedDisk` fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | string enum | These stateful disks will never be deleted during autohealing, update, instance recreate operations. This flag is used to configure if the disk should be deleted after it is no longer used by the group, e.g. when the given instance or the whole MIG is deleted. Note: disks attached in READ_ONLY mode cannot be auto-deleted. Values: `NEVER`, `ON_PERMANENT_INSTANCE_DELETION`. |
| `mode` | string enum | The mode in which to attach this disk, either READ_WRITE orREAD_ONLY. If not specified, the default is to attach the disk in READ_WRITE mode. Values: `READ_ONLY`, `READ_WRITE`. |
| `source` | string | The URL of the disk resource that is stateful and should be attached to the VM instance. |

### `PreservedStatePreservedNetworkIp` fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | string enum | These stateful IPs will never be released during autohealing, update or VM instance recreate operations. This flag is used to configure if the IP reservation should be deleted after it is no longer used by the group, e.g. when the given instance or the whole group is deleted. Values: `NEVER`, `ON_PERMANENT_INSTANCE_DELETION`. |
| `ipAddress` | PreservedStatePreservedNetworkIpIpAddress | Ip address representation |

### `PreservedStatePreservedNetworkIpIpAddress` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | The URL of the reservation for this IP address. |
| `literal` | string | An IPv4 internal network address to assign to the instance for this network interface. |

### `PreviewFeature` fields

| Field | Type | Description |
|---|---|---|
| `activationStatus` | string enum | Specifies whether the feature is enabled or disabled. Values: `ACTIVATION_STATE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Output only. \[Output Only\] Description of the feature. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] The type of the feature. Always "compute#previewFeature" for preview features. |
| `name` | string | Name of the feature. |
| `rolloutOperation` | PreviewFeatureRolloutOperation | Rollout operation of the feature. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `status` | PreviewFeatureStatus | Output only. \[Output only\] Status of the feature. |

### `PreviewFeatureList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<PreviewFeature>` | A list of PreviewFeature resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `PreviewFeatureRolloutOperation` fields

| Field | Type | Description |
|---|---|---|
| `rolloutInput` | PreviewFeatureRolloutOperationRolloutInput | Input only. The input for the rollout operation. |

### `PreviewFeatureRolloutOperationRolloutInput` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the rollout plan Ex. organizations//locations/global/rolloutPlans/ Ex. folders//locations/global/rolloutPlans/ Ex. projects//locations/global/rolloutPlans/. |
| `predefinedRolloutPlan` | string enum | Predefined rollout plan. Values: `ROLLOUT_PLAN_FAST_ROLLOUT`, `ROLLOUT_PLAN_TWO_DAY_ROLLOUT`, `ROLLOUT_PLAN_UNSPECIFIED`. |

### `PreviewFeatureStatus` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. \[Output Only\] The description of the feature. |
| `helpLink` | string | Output only. \[Output Only\] Link to the public documentation for the feature. |
| `releaseStatus` | PreviewFeatureStatusReleaseStatus | — |

### `PreviewFeatureStatusReleaseStatus` fields

| Field | Type | Description |
|---|---|---|
| `stage` | string enum | Output only. \[Output Only\] The stage of the feature. Values: `DEPRECATED`, `GA`, `PREVIEW`, `STAGE_UNSPECIFIED`. |
| `updateDate` | Date | Output only. The last date when a feature transitioned between ReleaseStatuses. |

### `Principal` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string | An expression to specify custom condition. |
| `groups` | `array<string>` | The groups the principal belongs to. Exact match, prefix match, and suffix match are supported. |
| `ips` | `array<string>` | IPv4 or IPv6 address or range (In CIDR format) |
| `namespaces` | `array<string>` | The namespaces. Exact match, prefix match, and suffix match are supported. |
| `notGroups` | `array<string>` | Negate of groups. Specifies exclusions. |
| `notIps` | `array<string>` | Negate of IPs. Specifies exclusions. |
| `notNamespaces` | `array<string>` | Negate of namespaces. Specifies exclusions. |
| `notUsers` | `array<string>` | Negate of users. Specifies exclusions. |
| `properties` | `map<string, string>` | A map of Istio attribute to expected values. Exact match, prefix match, and suffix match are supported for values. For example, `request.headers[version]: "v1"`. The properties are ANDed together. |
| `users` | `array<string>` | The user names/IDs or service accounts. Exact match, prefix match, and suffix match are supported. |

### `Project` fields

| Field | Type | Description |
|---|---|---|
| `cloudArmorTier` | string enum | Output only. \[Output Only\] The Cloud Armor tier for this project. It can be one of the following values: CA_STANDARD,CA_ENTERPRISE_PAYGO. If this field is not specified, it is assumed to beCA_STANDARD. Values: `CA_ENTERPRISE_ANNUAL`, `CA_ENTERPRISE_PAYGO`, `CA_STANDARD`. |
| `commonInstanceMetadata` | Metadata | Metadata key/value pairs available to all instances contained in this project. See Custom metadata for more information. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultNetworkTier` | string enum | This signifies the default network tier used for configuring resources of the project and can only take the following values:PREMIUM, STANDARD. Initially the default network tier is PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `defaultServiceAccount` | string | \[Output Only\] Default service account used by VMs running in this project. |
| `description` | string | An optional textual description of the resource. |
| `enabledFeatures` | `array<string>` | An optional list of restricted features enabled for use on this project. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. This is \*not\* the project ID, and is just a unique ID used by Compute Engine to identify resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#project for projects. |
| `name` | string | The project ID. For example: my-example-project. Use the project ID to make requests to Compute Engine. |
| `quotas` | `array<Quota>` (definition for this version: [`Quota` (v1)](./compute-10.md#quota)) | \[Output Only\] Quotas assigned to this project. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `usageExportLocation` | UsageExportLocation | An optional naming prefix for daily usage reports and the Google Cloud Storage bucket where they are stored. |
| `vmDnsSetting` | string enum | Output only. \[Output Only\] Default internal DNS setting used by VMs running in this project. Values: `GLOBAL_DEFAULT`, `UNSPECIFIED_VM_DNS_SETTING`, `ZONAL_DEFAULT`, `ZONAL_ONLY`. |
| `xpnProjectStatus` | string enum | \[Output Only\] The role this project has in a shared VPC configuration. Currently, only projects with the host role, which is specified by the value HOST, are differentiated. Values: `HOST`, `UNSPECIFIED_XPN_PROJECT_STATUS`. |

### `Project` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `cloudArmorTier` | string enum | Output only. \[Output Only\] The Cloud Armor tier for this project. It can be one of the following values: CA_STANDARD,CA_ENTERPRISE_PAYGO. If this field is not specified, it is assumed to beCA_STANDARD. Values: `CA_ENTERPRISE_ANNUAL`, `CA_ENTERPRISE_PAYGO`, `CA_STANDARD`. |
| `commonInstanceMetadata` | Metadata | Metadata key/value pairs available to all instances contained in this project. See Custom metadata for more information. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultNetworkTier` | string enum | This signifies the default network tier used for configuring resources of the project and can only take the following values:PREMIUM, STANDARD. Initially the default network tier is PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `defaultServiceAccount` | string | \[Output Only\] Default service account used by VMs running in this project. |
| `description` | string | An optional textual description of the resource. |
| `enabledFeatures` | `array<string>` | An optional list of restricted features enabled for use on this project. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. This is \*not\* the project ID, and is just a unique ID used by Compute Engine to identify resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#project for projects. |
| `managedProtectionTier` | string enum | Output only. \[Output Only\] The Cloud Armor Managed Protection (CAMP) tier for this project. It can be one of the following values:CA_STANDARD, CAMP_PLUS_PAYGO. If this field is not specified, it is assumed to beCA_STANDARD. Values: `CAMP_PLUS_ANNUAL`, `CAMP_PLUS_PAYGO`, `CA_STANDARD`. |
| `name` | string | The project ID. For example: my-example-project. Use the project ID to make requests to Compute Engine. |
| `quotas` | `array<Quota>` (definition for this version: [`Quota` (alpha)](./compute-10.md#quota-alpha)) | \[Output Only\] Quotas assigned to this project. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `usageExportLocation` | UsageExportLocation | An optional naming prefix for daily usage reports and the Google Cloud Storage bucket where they are stored. |
| `vmDnsSetting` | string enum | Output only. \[Output Only\] Default internal DNS setting used by VMs running in this project. Values: `GLOBAL_DEFAULT`, `UNSPECIFIED_VM_DNS_SETTING`, `ZONAL_DEFAULT`, `ZONAL_ONLY`. |
| `xpnProjectStatus` | string enum | \[Output Only\] The role this project has in a shared VPC configuration. Currently, only projects with the host role, which is specified by the value HOST, are differentiated. Values: `HOST`, `UNSPECIFIED_XPN_PROJECT_STATUS`. |

### `Project` (beta) fields

| Field | Type | Description |
|---|---|---|
| `cloudArmorTier` | string enum | Output only. \[Output Only\] The Cloud Armor tier for this project. It can be one of the following values: CA_STANDARD,CA_ENTERPRISE_PAYGO. If this field is not specified, it is assumed to beCA_STANDARD. Values: `CA_ENTERPRISE_ANNUAL`, `CA_ENTERPRISE_PAYGO`, `CA_STANDARD`. |
| `commonInstanceMetadata` | Metadata | Metadata key/value pairs available to all instances contained in this project. See Custom metadata for more information. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `defaultNetworkTier` | string enum | This signifies the default network tier used for configuring resources of the project and can only take the following values:PREMIUM, STANDARD. Initially the default network tier is PREMIUM. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `defaultServiceAccount` | string | \[Output Only\] Default service account used by VMs running in this project. |
| `description` | string | An optional textual description of the resource. |
| `enabledFeatures` | `array<string>` | An optional list of restricted features enabled for use on this project. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. This is \*not\* the project ID, and is just a unique ID used by Compute Engine to identify resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#project for projects. |
| `managedProtectionTier` | string enum | Output only. \[Output Only\] The Cloud Armor Managed Protection (CAMP) tier for this project. It can be one of the following values:CA_STANDARD, CAMP_PLUS_PAYGO. If this field is not specified, it is assumed to beCA_STANDARD. Values: `CAMP_PLUS_ANNUAL`, `CAMP_PLUS_PAYGO`, `CA_STANDARD`. |
| `name` | string | The project ID. For example: my-example-project. Use the project ID to make requests to Compute Engine. |
| `quotas` | `array<Quota>` (definition for this version: [`Quota` (beta)](./compute-10.md#quota-beta)) | \[Output Only\] Quotas assigned to this project. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `usageExportLocation` | UsageExportLocation | An optional naming prefix for daily usage reports and the Google Cloud Storage bucket where they are stored. |
| `vmDnsSetting` | string enum | Output only. \[Output Only\] Default internal DNS setting used by VMs running in this project. Values: `GLOBAL_DEFAULT`, `UNSPECIFIED_VM_DNS_SETTING`, `ZONAL_DEFAULT`, `ZONAL_ONLY`. |
| `xpnProjectStatus` | string enum | \[Output Only\] The role this project has in a shared VPC configuration. Currently, only projects with the host role, which is specified by the value HOST, are differentiated. Values: `HOST`, `UNSPECIFIED_XPN_PROJECT_STATUS`. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `PathMatcher.pathRules`, `PreviewFeatureRolloutOperationRolloutInput.name`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `NetworksGetEffectiveFirewallsResponseEffectiveFirewallPolicy.displayName` (v1, preview, beta, alpha) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "\[Output Only\] Deprecated, please use short name instead."
- Deprecated: `NodeGroupMaintenanceWindow.duration` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `Operation.creationTimestamp` (v1, beta) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `Operation.creationTimestamp` (alpha) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `Operation.creationTimestamp` (preview) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `OriginAuthenticationMethod` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `PeerAuthenticationMethod` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `Permission` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `Principal` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
