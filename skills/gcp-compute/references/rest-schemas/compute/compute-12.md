---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 12/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `RouterBgpPeer` (beta)

- Version: beta

### `RouterBgpPeerBfd`

- Version: v1 (same fields in preview, beta)

### `RouterBgpPeerBfd` (alpha)

- Version: alpha

### `RouterBgpPeerCustomLearnedIpRange`

- Version: v1 (same fields in preview, beta, alpha)

### `RouterInterface`

- Version: v1 (same fields in preview, beta, alpha)

### `RouterList`

- Contains a list of Router resources.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterMd5AuthenticationKey`

- Version: v1 (same fields in preview, beta, alpha)

### `RouterNat`

- Represents a Nat resource. It enables the VMs within the specified subnetworks to access Internet without external IP addresses. It specifies a list of subnetworks (and the ranges within) that want to use NAT. Customers can also provide the external IPs that would be used for NAT. GCP would auto-allocate ephemeral IPs if no external IPs are provided.
- Version: v1 (same fields in preview, beta)

### `RouterNat` (alpha)

- Represents a Nat resource. It enables the VMs within the specified subnetworks to access Internet without external IP addresses. It specifies a list of subnetworks (and the ranges within) that want to use NAT. Customers can also provide the external IPs that would be used for NAT. GCP would auto-allocate ephemeral IPs if no external IPs are provided.
- Version: alpha

### `RouterNatLogConfig`

- Configuration of logging on a NAT.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterNatRule`

- Version: v1 (same fields in preview)

### `RouterNatRule` (beta)

- Version: beta (same fields in alpha)

### `RouterNatRuleAction`

- Version: v1 (same fields in preview, beta, alpha)

### `RouterNatSubnetworkToNat`

- Defines the IP ranges that want to use NAT for a subnetwork.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterNatSubnetworkToNat64`

- Specifies a subnetwork to enable NAT64.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterParams`

- Additional router parameters.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `RouterStatusBgpPeerStatus`

- Version: v1 (same fields in preview)

### `RouterStatusBgpPeerStatus` (beta)

- Version: beta (same fields in alpha)

### `RouterStatusNatStatus`

- Status of a NAT contained in this router.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterStatusNatStatusNatRuleStatus`

- Status of a NAT Rule contained in this NAT.
- Version: v1 (same fields in preview, beta, alpha)

### `RouterStatusResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `RoutersGetNamedSetResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `RoutersGetRoutePolicyResponse`

- Version: v1 (same fields in preview, beta)

### `RoutersGetRoutePolicyResponse` (alpha)

- Version: alpha

### `RoutersListBgpRoutes`

- Version: v1 (same fields in preview, beta, alpha)

### `RoutersListNamedSets`

- Version: v1 (same fields in preview, beta, alpha)

### `RoutersListRoutePolicies`

- Version: v1 (same fields in preview, beta, alpha)

### `RoutersPreviewResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `RoutersScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SSLHealthCheck`

- Version: v1 (same fields in preview, beta, alpha)

### `SavedAttachedDisk`

- DEPRECATED: Please use compute#savedDisk instead. An instance-attached disk resource.
- Version: v1 (same fields in preview, beta)

### `SavedAttachedDisk` (alpha)

- DEPRECATED: Please use compute#savedDisk instead. An instance-attached disk resource.
- Version: alpha

### `SavedDisk`

- An instance-attached disk resource.
- Version: v1 (same fields in preview, beta, alpha)

### `ScalingScheduleStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `Scheduling`

- Sets the scheduling options for an Instance.
- Version: v1 (same fields in preview)

### `Scheduling` (alpha)

- Sets the scheduling options for an Instance.
- Version: alpha

### `Scheduling` (beta)

- Sets the scheduling options for an Instance.
- Version: beta

### `SchedulingGracefulShutdown`

- The configuration for gracefully shutting down the instance.
- Version: v1 (same fields in preview, beta, alpha)

### `SchedulingNodeAffinity`

- Node Affinity: the configuration of desired nodes onto which this Instance could be scheduled.
- Version: v1 (same fields in preview, beta, alpha)

### `SchedulingOnInstanceStopAction`

- Defines the behaviour for instances with the instance_termination_actionSTOP.
- Version: v1 (same fields in preview, beta, alpha)

### `SchedulingVsockMode`

- Message to control the enablement of the vsock device.
- Version: alpha

### `Screenshot`

- An instance's screenshot.
- Version: v1 (same fields in preview, beta, alpha)

### `SdsConfig`

- \[Deprecated\] The configuration to access the SDS server. The configuration to access the SDS server.
- Version: alpha

### `SecurityPoliciesAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPoliciesListPreconfiguredExpressionSetsResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPoliciesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPoliciesWafConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicy`

- Represents a Google Cloud Armor security policy resource. Only external backend services that use load balancers can reference a security policy. For more information, see Google Cloud Armor security policy overview.
- Version: v1

### `SecurityPolicy` (alpha)

- Represents a Google Cloud Armor security policy resource. Only external backend services that use load balancers can reference a security policy. For more information, see Google Cloud Armor security policy overview.
- Version: alpha

### `SecurityPolicy` (beta)

- Represents a Google Cloud Armor security policy resource. Only external backend services that use load balancers can reference a security policy. For more information, see Google Cloud Armor security policy overview.
- Version: beta

### `SecurityPolicy` (preview)

- Represents a Google Cloud Armor security policy resource. Only external backend services that use load balancers can reference a security policy. For more information, see Google Cloud Armor security policy overview.
- Version: preview

### `SecurityPolicyAdaptiveProtectionConfig`

- Configuration options for Cloud Armor Adaptive Protection (CAAP).
- Version: v1 (same fields in preview)

### `SecurityPolicyAdaptiveProtectionConfig` (beta)

- Configuration options for Cloud Armor Adaptive Protection (CAAP).
- Version: beta (same fields in alpha)

### `SecurityPolicyAdaptiveProtectionConfigAutoDeployConfig`

- Configuration options for Adaptive Protection auto-deploy feature.
- Version: beta (same fields in alpha)

### `SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfig`

- Configuration options for L7 DDoS detection. This field is only supported in Global Security Policies of type CLOUD_ARMOR.
- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfigThresholdConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfigThresholdConfigTrafficGranularityConfig`

- Configurations to specifc granular traffic units processed by Adaptive Protection.
- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyAdvancedOptionsConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyAdvancedOptionsConfigJsonCustomConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyAssociation`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyCloudArmorConfig`

- Configuration options for Cloud Armor.
- Version: alpha

### `SecurityPolicyDdosProtectionConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyList`

- Version: v1 (same fields in preview, beta)

### `SecurityPolicyList` (alpha)

- Version: alpha

### `SecurityPolicyParams`

- Additional security policy parameters.
- Version: preview

### `SecurityPolicyRecaptchaOptionsConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyReference`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRule`

- Represents a rule that describes one or more match conditions along with the action to be taken when traffic matches this condition (allow or deny).
- Version: v1 (same fields in preview)

### `SecurityPolicyRule` (alpha)

- Represents a rule that describes one or more match conditions along with the action to be taken when traffic matches this condition (allow or deny).
- Version: alpha

### `SecurityPolicyRule` (beta)

- Represents a rule that describes one or more match conditions along with the action to be taken when traffic matches this condition (allow or deny).
- Version: beta

### `SecurityPolicyRuleHttpHeaderAction`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRuleHttpHeaderActionHttpHeaderOption`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRuleMatcher`

- Represents a match condition that incoming traffic is evaluated against. Exactly one field must be specified.
- Version: v1 (same fields in preview)

### `SecurityPolicyRuleMatcher` (beta)

- Represents a match condition that incoming traffic is evaluated against. Exactly one field must be specified.
- Version: beta (same fields in alpha)

### `SecurityPolicyRuleMatcherConfig`

- Version: v1 (same fields in preview)

### `SecurityPolicyRuleMatcherConfig` (alpha)

- Version: alpha

### `SecurityPolicyRuleMatcherConfig` (beta)

- Version: beta

### `SecurityPolicyRuleMatcherConfigDestinationPort`

- Version: alpha

### `SecurityPolicyRuleMatcherConfigLayer4Config`

- Version: beta (same fields in alpha)

### `SecurityPolicyRuleMatcherExprOptions`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRuleMatcherExprOptionsRecaptchaOptions`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRuleNetworkMatcher`

- Represents a match condition that incoming network traffic is evaluated against.
- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRuleNetworkMatcherUserDefinedFieldMatch`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRulePreconfiguredWafConfig`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRulePreconfiguredWafConfigExclusion`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRulePreconfiguredWafConfigExclusionFieldParams`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRuleRateLimitOptions`

- Version: v1 (same fields in preview)

### `SecurityPolicyRuleRateLimitOptions` (alpha)

- Version: alpha

### `SecurityPolicyRuleRateLimitOptions` (beta)

- Version: beta

### `SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig`

- Version: v1 (same fields in preview)

### `SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig` (beta)

- Version: beta (same fields in alpha)

### `SecurityPolicyRuleRateLimitOptionsRpcStatus`

- Simplified google.rpc.Status type (omitting details).
- Version: alpha

### `SecurityPolicyRuleRateLimitOptionsThreshold`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyRuleRedirectOptions`

- Version: v1 (same fields in preview, beta, alpha)

### `SecurityPolicyUserDefinedField`

- Version: v1 (same fields in preview, beta, alpha)

### `SecuritySettings`

- The authentication and authorization settings for a BackendService.
- Version: v1 (same fields in preview)

### `SecuritySettings` (alpha)

- The authentication and authorization settings for a BackendService.
- Version: alpha

### `SecuritySettings` (beta)

- The authentication and authorization settings for a BackendService.
- Version: beta

### `SerialPortOutput`

- An instance serial console output.
- Version: v1 (same fields in preview, beta, alpha)

### `ServerBinding`

- Version: v1 (same fields in preview, beta, alpha)

### `ServerTlsSettings`

- The TLS settings for the server.
- Version: alpha

### `ServiceAccount`

- A service account.
- Version: v1 (same fields in preview, beta, alpha)

### `ServiceAttachment`

- Represents a ServiceAttachment resource. A service attachment represents a service that a producer has exposed. It encapsulates the load balancer which fronts the service runs and a list of NAT IP ranges that the producers uses to represent the consumers connecting to the service.
- Version: v1

### `ServiceAttachment` (beta)

- Represents a ServiceAttachment resource. A service attachment represents a service that a producer has exposed. It encapsulates the load balancer which fronts the service runs and a list of NAT IP ranges that the producers uses to represent the consumers connecting to the service.
- Version: beta (same fields in alpha)

### `ServiceAttachment` (preview)

- Represents a ServiceAttachment resource. A service attachment represents a service that a producer has exposed. It encapsulates the load balancer which fronts the service runs and a list of NAT IP ranges that the producers uses to represent the consumers connecting to the service.
- Version: preview

### `ServiceAttachmentAggregatedList`

- Contains a list of ServiceAttachmentsScopedList.
- Version: v1 (same fields in preview, beta, alpha)

### `ServiceAttachmentConnectedEndpoint`

- \[Output Only\] A connection connected to this service attachment.
- Version: v1 (same fields in preview, beta)

### `ServiceAttachmentConnectedEndpoint` (alpha)

- \[Output Only\] A connection connected to this service attachment.
- Version: alpha

### `ServiceAttachmentConsumerProjectLimit`

- Version: v1 (same fields in preview, beta, alpha)

### `ServiceAttachmentList`

- Version: v1 (same fields in preview, beta, alpha)

### `ServiceAttachmentTunnelingConfig`

- Use to configure this PSC connection in tunneling mode. In tunneling mode traffic from consumer to producer will be encapsulated as it crosses the VPC boundary and traffic from producer to consumer will be decapsulated in the same manner.
- Version: beta (same fields in alpha)

### `ServiceAttachmentsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `ServiceIntegrationSpec`

- Specifies the parameters to configure an integration with instances.
- Version: alpha

### `ServiceIntegrationSpecBackupDRSpec`

- Specifies parameters to Backup and DR to attach a BackupPlan to a compute instance for managed VM backup.
- Version: alpha

### `SetCommonInstanceMetadataOperationMetadata`

- Version: v1 (same fields in preview, beta, alpha)

### `SetCommonInstanceMetadataOperationMetadataPerLocationOperationInfo`

- Version: v1 (same fields in preview, beta, alpha)

### `ShareSettings`

- The share setting for reservations and sole tenancy node groups.
- Version: v1 (same fields in preview)

### `ShareSettings` (beta)

- The share setting for reservations and sole tenancy node groups.
- Version: beta (same fields in alpha)

### Shape of `RouterBgpPeer` (beta)

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "advertiseMode": "string enum",
  "advertisedGroups": "array<string enum>",
  "advertisedIpRanges": "array<RouterAdvertisedIpRange>",
  "advertisedRoutePriority": "integer (uint32)",
  "bfd": "RouterBgpPeerBfd",
  "customLearnedIpRanges": "array<RouterBgpPeerCustomLearnedIpRange>",
  "customLearnedRoutePriority": "integer (int32)",
  "enable": "string enum",
  "enableIpv4": "boolean",
  "enableIpv6": "boolean",
  "exportPolicies": "array<string>",
  "importPolicies": "array<string>",
  "interfaceName": "string",
  "ipAddress": "string",
  "ipv4NexthopAddress": "string",
  "ipv6NexthopAddress": "string",
  "linkedCustomHardware": "string",
  "managementType": "string enum",
  "md5AuthenticationKeyName": "string",
  "name": "string",
  "peerAsn": "integer (uint32)",
  "peerIpAddress": "string",
  "peerIpv4NexthopAddress": "string",
  "peerIpv6NexthopAddress": "string",
  "routerApplianceInstance": "string"
}
```

### Example `RouterBgpPeer` value (beta)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "advertiseMode": "CUSTOM",
  "advertisedGroups": [],
  "advertisedIpRanges": [],
  "advertisedRoutePriority": 0,
  "bfd": {},
  "customLearnedIpRanges": [],
  "customLearnedRoutePriority": 0,
  "enable": "FALSE",
  "enableIpv4": false,
  "enableIpv6": false,
  "exportPolicies": [],
  "importPolicies": [],
  "interfaceName": "",
  "ipAddress": "",
  "ipv4NexthopAddress": "",
  "ipv6NexthopAddress": "",
  "linkedCustomHardware": "",
  "managementType": "MANAGED_BY_ATTACHMENT",
  "md5AuthenticationKeyName": "",
  "name": "",
  "peerAsn": 0,
  "peerIpAddress": "",
  "peerIpv4NexthopAddress": "",
  "peerIpv6NexthopAddress": "",
  "routerApplianceInstance": ""
}
```

## Options / Props

### `RouterBgpPeer` (beta) fields

| Field | Type | Description |
|---|---|---|
| `advertiseMode` | string enum | User-specified flag to indicate which mode to use for advertisement. Values: `CUSTOM`, `DEFAULT`. |
| `advertisedGroups` | `array<string enum>` | User-specified list of prefix groups to advertise in custom mode, which currently supports the following option: - ALL_SUBNETS: Advertises all of the router's own VPC subnets. This excludes any routes learned for subnets that use VPC Network Peering. Note that this field can only be populated if advertise_mode is CUSTOM and overrides the list defined for the router (in the "bgp" message). These groups are advertised in addition to any specified prefixes. Leave this field blank to advertise no custom groups. Values: `ALL_SUBNETS`. |
| `advertisedIpRanges` | `array<RouterAdvertisedIpRange>` | User-specified list of individual IP ranges to advertise in custom mode. This field can only be populated if advertise_mode is CUSTOM and overrides the list defined for the router (in the "bgp" message). These IP ranges are advertised in addition to any specified groups. Leave this field blank to advertise no custom IP ranges. |
| `advertisedRoutePriority` | integer (uint32) | The priority of routes advertised to this BGP peer. Where there is more than one matching route of maximum length, the routes with the lowest priority value win. |
| `bfd` | RouterBgpPeerBfd (definition for this version: [`RouterBgpPeerBfd` (v1, preview, beta)](#routerbgppeerbfd)) | BFD configuration for the BGP peering. |
| `customLearnedIpRanges` | `array<RouterBgpPeerCustomLearnedIpRange>` | A list of user-defined custom learned route IP address ranges for a BGP session. |
| `customLearnedRoutePriority` | integer (int32) | The user-defined custom learned route priority for a BGP session. This value is applied to all custom learned route ranges for the session. You can choose a value from `0` to `65335`. If you don't provide a value, Google Cloud assigns a priority of `100` to the ranges. |
| `enable` | string enum | The status of the BGP peer connection. If set to FALSE, any active session with the peer is terminated and all associated routing information is removed. If set to TRUE, the peer connection can be established with routing information. The default is TRUE. Values: `FALSE`, `TRUE`. |
| `enableIpv4` | boolean | Enable IPv4 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 4. |
| `enableIpv6` | boolean | Enable IPv6 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 6. |
| `exportPolicies` | `array<string>` | List of export policies applied to this peer, in the order they must be evaluated. The name must correspond to an existing policy that has ROUTE_POLICY_TYPE_EXPORT type. |
| `importPolicies` | `array<string>` | List of import policies applied to this peer, in the order they must be evaluated. The name must correspond to an existing policy that has ROUTE_POLICY_TYPE_IMPORT type. |
| `interfaceName` | string | Name of the interface the BGP peer is associated with. |
| `ipAddress` | string | IP address of the interface inside Google Cloud Platform. |
| `ipv4NexthopAddress` | string | IPv4 address of the interface inside Google Cloud Platform. |
| `ipv6NexthopAddress` | string | IPv6 address of the interface inside Google Cloud Platform. |
| `linkedCustomHardware` | string | The linked custom hardware resource. The URI of the custom hardware link attachment is where you will establish the BGP session from the Cloud Router. This link attachment must reside in the same subnetwork as the associated router interface. |
| `managementType` | string enum | Output only. \[Output Only\] The resource that configures and manages this BGP peer. - MANAGED_BY_USER is the default value and can be managed by you or other users - MANAGED_BY_ATTACHMENT is a BGP peer that is configured and managed by Cloud Interconnect, specifically by an InterconnectAttachment of type PARTNER. Google automatically creates, updates, and deletes this type of BGP peer when the PARTNER InterconnectAttachment is created, updated, or deleted. Values: `MANAGED_BY_ATTACHMENT`, `MANAGED_BY_USER`. |
| `md5AuthenticationKeyName` | string | Present if MD5 authentication is enabled for the peering. Must be the name of one of the entries in the Router.md5_authentication_keys. The field must comply with RFC1035. |
| `name` | string | Name of this BGP peer. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `peerAsn` | integer (uint32) | Peer BGP Autonomous System Number (ASN). Each BGP interface may use a different value. |
| `peerIpAddress` | string | IP address of the BGP interface outside Google Cloud Platform. |
| `peerIpv4NexthopAddress` | string | IPv4 address of the BGP interface outside Google Cloud Platform. |
| `peerIpv6NexthopAddress` | string | IPv6 address of the BGP interface outside Google Cloud Platform. |
| `routerApplianceInstance` | string | URI of the VM instance that is used as third-party router appliances such as Next Gen Firewalls, Virtual Routers, or Router Appliances. The VM instance must be located in zones contained in the same region as this Cloud Router. The VM instance is the peer side of the BGP session. |

### `RouterBgpPeerBfd` fields

| Field | Type | Description |
|---|---|---|
| `minReceiveInterval` | integer (uint32) | The minimum interval, in milliseconds, between BFD control packets received from the peer router. The actual value is negotiated between the two routers and is equal to the greater of this value and the transmit interval of the other router. If set, this value must be between 1000 and 30000. The default is 1000. |
| `minTransmitInterval` | integer (uint32) | The minimum interval, in milliseconds, between BFD control packets transmitted to the peer router. The actual value is negotiated between the two routers and is equal to the greater of this value and the corresponding receive interval of the other router. If set, this value must be between 1000 and 30000. The default is 1000. |
| `multiplier` | integer (uint32) | The number of consecutive BFD packets that must be missed before BFD declares that a peer is unavailable. If set, the value must be a value between 5 and 16. The default is 5. |
| `sessionInitializationMode` | string enum | The BFD session initialization mode for this BGP peer. If set to ACTIVE, the Cloud Router will initiate the BFD session for this BGP peer. If set to PASSIVE, the Cloud Router will wait for the peer router to initiate the BFD session for this BGP peer. If set to DISABLED, BFD is disabled for this BGP peer. The default is DISABLED. Values: `ACTIVE`, `DISABLED`, `PASSIVE`. |

### `RouterBgpPeerBfd` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `minReceiveInterval` | integer (uint32) | The minimum interval, in milliseconds, between BFD control packets received from the peer router. The actual value is negotiated between the two routers and is equal to the greater of this value and the transmit interval of the other router. If set, this value must be between 1000 and 30000. The default is 1000. |
| `minTransmitInterval` | integer (uint32) | The minimum interval, in milliseconds, between BFD control packets transmitted to the peer router. The actual value is negotiated between the two routers and is equal to the greater of this value and the corresponding receive interval of the other router. If set, this value must be between 1000 and 30000. The default is 1000. |
| `mode` | string enum | The BFD session initialization mode for this BGP peer. If set to ACTIVE, the Cloud Router will initiate the BFD session for this BGP peer. If set to PASSIVE, the Cloud Router will wait for the peer router to initiate the BFD session for this BGP peer. If set to DISABLED, BFD is disabled for this BGP peer. The default is PASSIVE. Values: `ACTIVE`, `DISABLED`, `PASSIVE`. |
| `multiplier` | integer (uint32) | The number of consecutive BFD packets that must be missed before BFD declares that a peer is unavailable. If set, the value must be a value between 5 and 16. The default is 5. |
| `packetMode` | string enum | The BFD packet mode for this BGP peer. If set to CONTROL_AND_ECHO, BFD echo mode is enabled for this BGP peer. In this mode, if the peer router also has BFD echo mode enabled, BFD echo packets will be sent to the other router. If the peer router does not have BFD echo mode enabled, only control packets will be sent. If set to CONTROL_ONLY, BFD echo mode is disabled for this BGP peer. If this router and the peer router have a multihop connection, this should be set to CONTROL_ONLY as BFD echo mode is only supported on singlehop connections. The default is CONTROL_AND_ECHO. Values: `CONTROL_AND_ECHO`, `CONTROL_ONLY`. |
| `sessionInitializationMode` | string enum | The BFD session initialization mode for this BGP peer. If set to ACTIVE, the Cloud Router will initiate the BFD session for this BGP peer. If set to PASSIVE, the Cloud Router will wait for the peer router to initiate the BFD session for this BGP peer. If set to DISABLED, BFD is disabled for this BGP peer. The default is DISABLED. Values: `ACTIVE`, `DISABLED`, `PASSIVE`. |
| `slowTimerInterval` | integer (uint32) | The minimum interval, in milliseconds, between BFD control packets transmitted to and received from the peer router when BFD echo mode is enabled on both routers. The actual transmit and receive intervals are negotiated between the two routers and are equal to the greater of this value and the corresponding interval on the other router. If set, this value must be between 1000 and 30000. The default is 5000. |

### `RouterBgpPeerCustomLearnedIpRange` fields

| Field | Type | Description |
|---|---|---|
| `range` | string | The custom learned route IP address range. Must be a valid CIDR-formatted prefix. If an IP address is provided without a subnet mask, it is interpreted as, for IPv4, a `/32` singular IP address range, and, for IPv6, `/128`. |

### `RouterInterface` fields

| Field | Type | Description |
|---|---|---|
| `ipRange` | string | IP address and range of the interface. - For Internet Protocol version 4 (IPv4), the IP range must be in theRFC3927 link-local IP address space. The value must be a CIDR-formatted string, for example, 169.254.0.1/30. Note: Do not truncate the IP address, as it represents the IP address of the interface. - For Internet Protocol version 6 (IPv6), the value must be a unique local address (ULA) range from fdff:1::/64 with a mask length of 126 or less. This value should be a CIDR-formatted string, for example, fdff:1::1/112. Within the router's VPC, this IPv6 prefix will be reserved exclusively for this connection and cannot be used for any other purpose. |
| `ipVersion` | string enum | IP version of this interface. Values: `IPV4`, `IPV6`. |
| `linkedInterconnectAttachment` | string | URI of the linked Interconnect attachment. It must be in the same region as the router. Each interface can have one linked resource, which can be a VPN tunnel, an Interconnect attachment, or a subnetwork. |
| `linkedVpnTunnel` | string | URI of the linked VPN tunnel, which must be in the same region as the router. Each interface can have one linked resource, which can be a VPN tunnel, an Interconnect attachment, or a subnetwork. |
| `managementType` | string enum | Output only. \[Output Only\] The resource that configures and manages this interface. - MANAGED_BY_USER is the default value and can be managed directly by users. - MANAGED_BY_ATTACHMENT is an interface that is configured and managed by Cloud Interconnect, specifically, by an InterconnectAttachment of type PARTNER. Google automatically creates, updates, and deletes this type of interface when the PARTNER InterconnectAttachment is created, updated, or deleted. Values: `MANAGED_BY_ATTACHMENT`, `MANAGED_BY_USER`. |
| `name` | string | Name of this interface entry. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `privateIpAddress` | string | The regional private internal IP address that is used to establish BGP sessions to a VM instance acting as a third-party Router Appliance, such as a Next Gen Firewall, a Virtual Router, or an SD-WAN VM. |
| `redundantInterface` | string | Name of the interface that will be redundant with the current interface you are creating. The redundantInterface must belong to the same Cloud Router as the interface here. To establish the BGP session to a Router Appliance VM, you must create two BGP peers. The two BGP peers must be attached to two separate interfaces that are redundant with each other. The redundant_interface must be 1-63 characters long, and comply withRFC1035. Specifically, the redundant_interface must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `subnetwork` | string | The URI of the subnetwork resource that this interface belongs to, which must be in the same region as the Cloud Router. When you establish a BGP session to a VM instance using this interface, the VM instance must belong to the same subnetwork as the subnetwork specified here. |

### `RouterList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Router>` (definitions by version: [`Router` (v1, preview)](./compute-11.md#router), [`Router` (beta)](./compute-11.md#router-beta), [`Router` (alpha)](./compute-11.md#router-alpha)) | A list of Router resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#router for routers. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RouterMd5AuthenticationKey` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | \[Input only\] Value of the key. For patch and update calls, it can be skipped to copy the value from the previous configuration. This is allowed if the key with the same name existed before the operation. Maximum length is 80 characters. Can only contain printable ASCII characters. |
| `name` | string | Name used to identify the key. Must be unique within a router. Must be referenced by exactly one bgpPeer. Must comply withRFC1035. |

### `RouterNat` fields

| Field | Type | Description |
|---|---|---|
| `autoNetworkTier` | string enum | The network tier to use when automatically reserving NAT IP addresses. Must be one of: PREMIUM, STANDARD. If not specified, then the current project-level default tier is used. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `drainNatIps` | `array<string>` | A list of URLs of the IP resources to be drained. These IPs must be valid static external IPs that have been assigned to the NAT. These IPs should be used for updating/patching a NAT only. |
| `effectiveTcpTimeWaitTimeoutSec` | integer (int32) | Output only. Effective timeout (in seconds) for TCP connections that are in TIME_WAIT state. This value is equal to tcp_time_wait_timeout_sec. If tcp_time_wait_timeout_sec isn't set, the effective timeout is 30s or 120s. The field is output only. |
| `enableDynamicPortAllocation` | boolean | Enable Dynamic Port Allocation. If not specified, it is disabled by default. If set to true, - Dynamic Port Allocation will be enabled on this NAT config. - enableEndpointIndependentMapping cannot be set to true. - If minPorts is set, minPortsPerVm must be set to a power of two greater than or equal to 32. If minPortsPerVm is not set, a minimum of 32 ports will be allocated to a VM from this NAT config. |
| `enableEndpointIndependentMapping` | boolean | — |
| `endpointTypes` | `array<string enum>` | List of NAT-ted endpoint types supported by the Nat Gateway. If the list is empty, then it will be equivalent to include ENDPOINT_TYPE_VM Values: `ENDPOINT_TYPE_MANAGED_PROXY_LB`, `ENDPOINT_TYPE_SWG`, `ENDPOINT_TYPE_VM`. |
| `icmpIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for ICMP connections. Defaults to 30s if not set. |
| `logConfig` | RouterNatLogConfig | Configure logging on this NAT. |
| `maxPortsPerVm` | integer (int32) | Maximum number of ports allocated to a VM from this NAT config when Dynamic Port Allocation is enabled. If Dynamic Port Allocation is not enabled, this field has no effect. If Dynamic Port Allocation is enabled, and this field is set, it must be set to a power of two greater than minPortsPerVm, or 64 if minPortsPerVm is not set. If Dynamic Port Allocation is enabled and this field is not set, a maximum of 65536 ports will be allocated to a VM from this NAT config. |
| `minPortsPerVm` | integer (int32) | Minimum number of ports allocated to a VM from this NAT config. If not set, a default number of ports is allocated to a VM. This is rounded up to the nearest power of 2. For example, if the value of this field is 50, at least 64 ports are allocated to a VM. |
| `name` | string | Unique name of this Nat service. The name must be 1-63 characters long and comply withRFC1035. |
| `nat64Subnetworks` | `array<RouterNatSubnetworkToNat64>` | List of Subnetwork resources whose traffic should be translated by NAT64 Gateway. It is used only when LIST_OF_IPV6_SUBNETWORKS is selected for the SubnetworkIpRangeToNat64Option above. |
| `natIpAllocateOption` | string enum | Specify the NatIpAllocateOption, which can take one of the following values: - MANUAL_ONLY: Uses only Nat IP addresses provided by customers. When there are not enough specified Nat IPs, the Nat service fails for new VMs. - AUTO_ONLY: Nat IPs are allocated by Google Cloud Platform; customers can't specify any Nat IPs. When choosing AUTO_ONLY, then nat_ip should be empty. Values: `AUTO_ONLY`, `MANUAL_ONLY`. |
| `natIps` | `array<string>` | A list of URLs of the IP resources used for this Nat service. These IP addresses must be valid static external IP addresses assigned to the project. |
| `rules` | `array<RouterNatRule>` (definitions by version: [`RouterNatRule` (v1, preview)](#routernatrule), [`RouterNatRule` (beta, alpha)](#routernatrule-beta)) | A list of rules associated with this NAT. |
| `sourceSubnetworkIpRangesToNat` | string enum | Specify the Nat option, which can take one of the following values: - ALL_SUBNETWORKS_ALL_IP_RANGES: All of the IP ranges in every Subnetwork are allowed to Nat. - ALL_SUBNETWORKS_ALL_PRIMARY_IP_RANGES: All of the primary IP ranges in every Subnetwork are allowed to Nat. - LIST_OF_SUBNETWORKS: A list of Subnetworks are allowed to Nat (specified in the field subnetwork below) The default is SUBNETWORK_IP_RANGE_TO_NAT_OPTION_UNSPECIFIED. Note that if this field contains ALL_SUBNETWORKS_ALL_IP_RANGES then there should not be any other Router.Nat section in any Router for this network in this region. Values: `ALL_SUBNETWORKS_ALL_IP_RANGES`, `ALL_SUBNETWORKS_ALL_PRIMARY_IP_RANGES`, `LIST_OF_SUBNETWORKS`. |
| `sourceSubnetworkIpRangesToNat64` | string enum | Specify the Nat option for NAT64, which can take one of the following values: - ALL_IPV6_SUBNETWORKS: All of the IP ranges in every Subnetwork are allowed to Nat. - LIST_OF_IPV6_SUBNETWORKS: A list of Subnetworks are allowed to Nat (specified in the field nat64_subnetwork below) The default is NAT64_OPTION_UNSPECIFIED. Note that if this field contains NAT64_ALL_V6_SUBNETWORKS no other Router.Nat section in this region can also enable NAT64 for any Subnetworks in this network. Other Router.Nat sections can still be present to enable NAT44 only. Values: `ALL_IPV6_SUBNETWORKS`, `LIST_OF_IPV6_SUBNETWORKS`. |
| `subnetworks` | `array<RouterNatSubnetworkToNat>` | A list of Subnetwork resources whose traffic should be translated by NAT Gateway. It is used only when LIST_OF_SUBNETWORKS is selected for the SubnetworkIpRangeToNatOption above. |
| `tcpEstablishedIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for TCP established connections. Defaults to 1200s if not set. |
| `tcpTimeWaitTimeoutSec` | integer (int32) | Timeout (in seconds) for TCP connections that are in TIME_WAIT state. Defaults to 120s if not set. |
| `tcpTransitoryIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for TCP transitory connections. Defaults to 30s if not set. |
| `type` | string enum | Indicates whether this NAT is used for public or private IP translation. If unspecified, it defaults to PUBLIC. Values: `PRIVATE`, `PUBLIC`. |
| `udpIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for UDP connections. Defaults to 30s if not set. |

### `RouterNat` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `autoNetworkTier` | string enum | The network tier to use when automatically reserving NAT IP addresses. Must be one of: PREMIUM, STANDARD. If not specified, then the current project-level default tier is used. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `drainNatIps` | `array<string>` | A list of URLs of the IP resources to be drained. These IPs must be valid static external IPs that have been assigned to the NAT. These IPs should be used for updating/patching a NAT only. |
| `effectiveTcpTimeWaitTimeoutSec` | integer (int32) | Output only. Effective timeout (in seconds) for TCP connections that are in TIME_WAIT state. This value is equal to tcp_time_wait_timeout_sec. If tcp_time_wait_timeout_sec isn't set, the effective timeout is 30s or 120s. The field is output only. |
| `enableDynamicPortAllocation` | boolean | Enable Dynamic Port Allocation. If not specified, it is disabled by default. If set to true, - Dynamic Port Allocation will be enabled on this NAT config. - enableEndpointIndependentMapping cannot be set to true. - If minPorts is set, minPortsPerVm must be set to a power of two greater than or equal to 32. If minPortsPerVm is not set, a minimum of 32 ports will be allocated to a VM from this NAT config. |
| `enableEndpointIndependentMapping` | boolean | — |
| `endpointTypes` | `array<string enum>` | List of NAT-ted endpoint types supported by the Nat Gateway. If the list is empty, then it will be equivalent to include ENDPOINT_TYPE_VM Values: `ENDPOINT_TYPE_MANAGED_PROXY_LB`, `ENDPOINT_TYPE_SWG`, `ENDPOINT_TYPE_VM`. |
| `icmpIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for ICMP connections. Defaults to 30s if not set. |
| `logConfig` | RouterNatLogConfig | Configure logging on this NAT. |
| `maxPortsPerVm` | integer (int32) | Maximum number of ports allocated to a VM from this NAT config when Dynamic Port Allocation is enabled. If Dynamic Port Allocation is not enabled, this field has no effect. If Dynamic Port Allocation is enabled, and this field is set, it must be set to a power of two greater than minPortsPerVm, or 64 if minPortsPerVm is not set. If Dynamic Port Allocation is enabled and this field is not set, a maximum of 65536 ports will be allocated to a VM from this NAT config. |
| `minPortsPerVm` | integer (int32) | Minimum number of ports allocated to a VM from this NAT config. If not set, a default number of ports is allocated to a VM. This is rounded up to the nearest power of 2. For example, if the value of this field is 50, at least 64 ports are allocated to a VM. |
| `name` | string | Unique name of this Nat service. The name must be 1-63 characters long and comply withRFC1035. |
| `nat64Subnetworks` | `array<RouterNatSubnetworkToNat64>` | List of Subnetwork resources whose traffic should be translated by NAT64 Gateway. It is used only when LIST_OF_IPV6_SUBNETWORKS is selected for the SubnetworkIpRangeToNat64Option above. |
| `natIpAllocateOption` | string enum | Specify the NatIpAllocateOption, which can take one of the following values: - MANUAL_ONLY: Uses only Nat IP addresses provided by customers. When there are not enough specified Nat IPs, the Nat service fails for new VMs. - AUTO_ONLY: Nat IPs are allocated by Google Cloud Platform; customers can't specify any Nat IPs. When choosing AUTO_ONLY, then nat_ip should be empty. Values: `AUTO_ONLY`, `MANUAL_ONLY`. |
| `natIps` | `array<string>` | A list of URLs of the IP resources used for this Nat service. These IP addresses must be valid static external IP addresses assigned to the project. |
| `rules` | `array<RouterNatRule>` (definition for this version: [`RouterNatRule` (beta, alpha)](#routernatrule-beta)) | A list of rules associated with this NAT. |
| `sourceSubnetworkIpRangesToNat` | string enum | Specify the Nat option, which can take one of the following values: - ALL_SUBNETWORKS_ALL_IP_RANGES: All of the IP ranges in every Subnetwork are allowed to Nat. - ALL_SUBNETWORKS_ALL_PRIMARY_IP_RANGES: All of the primary IP ranges in every Subnetwork are allowed to Nat. - LIST_OF_SUBNETWORKS: A list of Subnetworks are allowed to Nat (specified in the field subnetwork below) The default is SUBNETWORK_IP_RANGE_TO_NAT_OPTION_UNSPECIFIED. Note that if this field contains ALL_SUBNETWORKS_ALL_IP_RANGES then there should not be any other Router.Nat section in any Router for this network in this region. Values: `ALL_SUBNETWORKS_ALL_IP_RANGES`, `ALL_SUBNETWORKS_ALL_PRIMARY_IP_RANGES`, `LIST_OF_SUBNETWORKS`. |
| `sourceSubnetworkIpRangesToNat64` | string enum | Specify the Nat option for NAT64, which can take one of the following values: - ALL_IPV6_SUBNETWORKS: All of the IP ranges in every Subnetwork are allowed to Nat. - LIST_OF_IPV6_SUBNETWORKS: A list of Subnetworks are allowed to Nat (specified in the field nat64_subnetwork below) The default is NAT64_OPTION_UNSPECIFIED. Note that if this field contains NAT64_ALL_V6_SUBNETWORKS no other Router.Nat section in this region can also enable NAT64 for any Subnetworks in this network. Other Router.Nat sections can still be present to enable NAT44 only. Values: `ALL_IPV6_SUBNETWORKS`, `LIST_OF_IPV6_SUBNETWORKS`. |
| `subnetworks` | `array<RouterNatSubnetworkToNat>` | A list of Subnetwork resources whose traffic should be translated by NAT Gateway. It is used only when LIST_OF_SUBNETWORKS is selected for the SubnetworkIpRangeToNatOption above. |
| `tcpEstablishedIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for TCP established connections. Defaults to 1200s if not set. |
| `tcpTimeWaitTimeoutSec` | integer (int32) | Timeout (in seconds) for TCP connections that are in TIME_WAIT state. Defaults to 120s if not set. |
| `tcpTransitoryIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for TCP transitory connections. Defaults to 30s if not set. |
| `type` | string enum | Indicates whether this NAT is used for public or private IP translation. If unspecified, it defaults to PUBLIC. Values: `PRIVATE`, `PUBLIC`. |
| `udpIdleTimeoutSec` | integer (int32) | Timeout (in seconds) for UDP connections. Defaults to 30s if not set. |

### `RouterNatLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Indicates whether or not to export logs. This is false by default. |
| `filter` | string enum | Specify the desired filtering of logs on this NAT. If unspecified, logs are exported for all connections handled by this NAT. This option can take one of the following values: - ERRORS_ONLY: Export logs only for connection failures. - TRANSLATIONS_ONLY: Export logs only for successful connections. - ALL: Export logs for all connections, successful and unsuccessful. Values: `ALL`, `ERRORS_ONLY`, `TRANSLATIONS_ONLY`. |

### `RouterNatRule` fields

| Field | Type | Description |
|---|---|---|
| `action` | RouterNatRuleAction | The action to be enforced for traffic that matches this rule. |
| `description` | string | An optional description of this rule. |
| `match` | string | CEL expression that specifies the match condition that egress traffic from a VM is evaluated against. If it evaluates to true, the corresponding `action` is enforced. The following examples are valid match expressions for public NAT: `inIpRange(destination.ip, '1.1.0.0/16') \|\| inIpRange(destination.ip, '2.2.0.0/16')` `destination.ip == '1.1.0.1' \|\| destination.ip == '8.8.8.8'` The following examples are valid match expressions for private NAT: (NAT 44) `nexthop.hub == '//networkconnectivity.googleapis.com/projects/my-project/locations/global/hubs/hub-1'` `nexthop.is_hybrid` (NAT 64) `isIPv6(source.ip)` |
| `ruleNumber` | integer (uint32) | An integer uniquely identifying a rule in the list. The rule number must be a positive value between 0 and 65000, and must be unique among rules within a NAT. |

### `RouterNatRule` (beta) fields

| Field | Type | Description |
|---|---|---|
| `action` | RouterNatRuleAction | The action to be enforced for traffic that matches this rule. |
| `description` | string | An optional description of this rule. |
| `match` | string | CEL expression that specifies the match condition that egress traffic from a VM is evaluated against. If it evaluates to true, the corresponding `action` is enforced. The following examples are valid match expressions for public NAT: `inIpRange(destination.ip, '1.1.0.0/16') \|\| inIpRange(destination.ip, '2.2.0.0/16')` `destination.ip == '1.1.0.1' \|\| destination.ip == '8.8.8.8'` The following examples are valid match expressions for private NAT: (NAT 44) `nexthop.hub == '//networkconnectivity.googleapis.com/projects/my-project/locations/global/hubs/hub-1'` `nexthop.is_hybrid` (NAT 64) `isIPv6(source.ip)` |
| `ruleNumber` | integer (uint32) | An integer uniquely identifying a rule in the list. The rule number must be a positive value between 0 and 65000, and must be unique among rules within a NAT. |
| `sourceWorkloadIdentities` | `array<string>` | A list of source workload identities. |

### `RouterNatRuleAction` fields

| Field | Type | Description |
|---|---|---|
| `sourceNatActiveIps` | `array<string>` | A list of URLs of the IP resources used for this NAT rule. These IP addresses must be valid static external IP addresses assigned to the project. This field is used for public NAT. |
| `sourceNatActiveRanges` | `array<string>` | A list of URLs of the subnetworks used as source ranges for this NAT Rule. These subnetworks must have purpose set to PRIVATE_NAT. This field is used for private NAT. |
| `sourceNatDrainIps` | `array<string>` | A list of URLs of the IP resources to be drained. These IPs must be valid static external IPs that have been assigned to the NAT. These IPs should be used for updating/patching a NAT rule only. This field is used for public NAT. |
| `sourceNatDrainRanges` | `array<string>` | A list of URLs of subnetworks representing source ranges to be drained. This is only supported on patch/update, and these subnetworks must have previously been used as active ranges in this NAT Rule. This field is used for private NAT. |

### `RouterNatSubnetworkToNat` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | URL for the subnetwork resource that will use NAT. |
| `secondaryIpRangeNames` | `array<string>` | A list of the secondary ranges of the Subnetwork that are allowed to use NAT. This can be populated only if "LIST_OF_SECONDARY_IP_RANGES" is one of the values in source_ip_ranges_to_nat. |
| `sourceIpRangesToNat` | `array<string enum>` | Specify the options for NAT ranges in the Subnetwork. All options of a single value are valid except NAT_IP_RANGE_OPTION_UNSPECIFIED. The only valid option with multiple values is: \["PRIMARY_IP_RANGE", "LIST_OF_SECONDARY_IP_RANGES"\] Default: \[ALL_IP_RANGES\] Values: `ALL_IP_RANGES`, `LIST_OF_SECONDARY_IP_RANGES`, `PRIMARY_IP_RANGE`. |

### `RouterNatSubnetworkToNat64` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | URL for the subnetwork resource that will use NAT64. |

### `RouterParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `RouterStatus` fields

| Field | Type | Description |
|---|---|---|
| `bestRoutes` | `array<Route>` (definitions by version: [`Route` (v1, preview, beta)](./compute-11.md#route), [`Route` (alpha)](./compute-11.md#route-alpha)) | A list of the best dynamic routes for this Cloud Router's Virtual Private Cloud (VPC) network in the same region as this Cloud Router. Lists all of the best routes per prefix that are programmed into this region's VPC data plane. When global dynamic routing mode is turned on in the VPC network, this list can include cross-region dynamic routes from Cloud Routers in other regions. |
| `bestRoutesForRouter` | `array<Route>` (definitions by version: [`Route` (v1, preview, beta)](./compute-11.md#route), [`Route` (alpha)](./compute-11.md#route-alpha)) | A list of the best BGP routes learned by this Cloud Router. It is possible that routes listed might not be programmed into the data plane, if the Google Cloud control plane finds a more optimal route for a prefix than a route learned by this Cloud Router. |
| `bgpPeerStatus` | `array<RouterStatusBgpPeerStatus>` (definitions by version: [`RouterStatusBgpPeerStatus` (v1, preview)](#routerstatusbgppeerstatus), [`RouterStatusBgpPeerStatus` (beta, alpha)](#routerstatusbgppeerstatus-beta)) | — |
| `natStatus` | `array<RouterStatusNatStatus>` | — |
| `nccGateway` | string | URI of the ncc_gateway to which this router associated. |
| `network` | string | URI of the network to which this router belongs. |

### `RouterStatusBgpPeerStatus` fields

| Field | Type | Description |
|---|---|---|
| `advertisedRoutes` | `array<Route>` (definition for this version: [`Route` (v1, preview, beta)](./compute-11.md#route)) | Routes that were advertised to the remote BGP peer |
| `bfdStatus` | BfdStatus (definition for this version: [`BfdStatus` (v1, preview, beta)](./compute-2.md#bfdstatus)) | — |
| `depreferenced` | boolean | Output only. \[Output Only\] Indicates whether the BGP peer is in a depreferenced state. |
| `enableIpv4` | boolean | Output only. Enable IPv4 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 4. |
| `enableIpv6` | boolean | Output only. Enable IPv6 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 6. |
| `ipAddress` | string | Output only. IP address of the local BGP interface. |
| `ipv4NexthopAddress` | string | Output only. IPv4 address of the local BGP interface. |
| `ipv6NexthopAddress` | string | Output only. IPv6 address of the local BGP interface. |
| `linkedVpnTunnel` | string | Output only. URL of the VPN tunnel that this BGP peer controls. |
| `md5AuthEnabled` | boolean | Informs whether MD5 authentication is enabled on this BGP peer. |
| `name` | string | Output only. Name of this BGP peer. Unique within the Routers resource. |
| `numLearnedRoutes` | integer (uint32) | Output only. Number of routes learned from the remote BGP Peer. |
| `peerIpAddress` | string | Output only. IP address of the remote BGP interface. |
| `peerIpv4NexthopAddress` | string | Output only. IPv4 address of the remote BGP interface. |
| `peerIpv6NexthopAddress` | string | Output only. IPv6 address of the remote BGP interface. |
| `routerApplianceInstance` | string | Output only. \[Output only\] URI of the VM instance that is used as third-party router appliances such as Next Gen Firewalls, Virtual Routers, or Router Appliances. The VM instance is the peer side of the BGP session. |
| `state` | string | Output only. The state of the BGP session. For a list of possible values for this field, seeBGP session states. |
| `status` | string enum | Output only. Status of the BGP peer: {UP, DOWN} Values: `DOWN`, `UNKNOWN`, `UP`. |
| `statusReason` | string enum | Indicates why particular status was returned. Values: `IPV4_PEER_ON_IPV6_ONLY_CONNECTION`, `IPV6_PEER_ON_IPV4_ONLY_CONNECTION`, `MD5_AUTH_INTERNAL_PROBLEM`, `STATUS_REASON_UNSPECIFIED`. |
| `uptime` | string | Output only. Time this session has been up. Format: 14 years, 51 weeks, 6 days, 23 hours, 59 minutes, 59 seconds |
| `uptimeSeconds` | string | Output only. Time this session has been up, in seconds. Format: 145 |

### `RouterStatusBgpPeerStatus` (beta) fields

| Field | Type | Description |
|---|---|---|
| `advertisedRoutes` | `array<Route>` (definitions by version: [`Route` (v1, preview, beta)](./compute-11.md#route), [`Route` (alpha)](./compute-11.md#route-alpha)) | Routes that were advertised to the remote BGP peer |
| `bfdStatus` | BfdStatus (definitions by version: [`BfdStatus` (v1, preview, beta)](./compute-2.md#bfdstatus), [`BfdStatus` (alpha)](./compute-2.md#bfdstatus-alpha)) | — |
| `depreferenced` | boolean | Output only. \[Output Only\] Indicates whether the BGP peer is in a depreferenced state. |
| `enableIpv4` | boolean | Output only. Enable IPv4 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 4. |
| `enableIpv6` | boolean | Output only. Enable IPv6 traffic over BGP Peer. It is enabled by default if the peerIpAddress is version 6. |
| `ipAddress` | string | Output only. IP address of the local BGP interface. |
| `ipv4NexthopAddress` | string | Output only. IPv4 address of the local BGP interface. |
| `ipv6NexthopAddress` | string | Output only. IPv6 address of the local BGP interface. |
| `linkedCustomHardware` | string | Output only. The URI of the linked custom hardware resource, CustomHardwareLinkAttachment. This CustomHardwareLinkAttachment resource is the one that will establish the BGP session from the Cloud Router. |
| `linkedVpnTunnel` | string | Output only. URL of the VPN tunnel that this BGP peer controls. |
| `md5AuthEnabled` | boolean | Informs whether MD5 authentication is enabled on this BGP peer. |
| `name` | string | Output only. Name of this BGP peer. Unique within the Routers resource. |
| `numLearnedRoutes` | integer (uint32) | Output only. Number of routes learned from the remote BGP Peer. |
| `peerIpAddress` | string | Output only. IP address of the remote BGP interface. |
| `peerIpv4NexthopAddress` | string | Output only. IPv4 address of the remote BGP interface. |
| `peerIpv6NexthopAddress` | string | Output only. IPv6 address of the remote BGP interface. |
| `routerApplianceInstance` | string | Output only. \[Output only\] URI of the VM instance that is used as third-party router appliances such as Next Gen Firewalls, Virtual Routers, or Router Appliances. The VM instance is the peer side of the BGP session. |
| `state` | string | Output only. The state of the BGP session. For a list of possible values for this field, seeBGP session states. |
| `status` | string enum | Output only. Status of the BGP peer: {UP, DOWN} Values: `DOWN`, `UNKNOWN`, `UP`. |
| `statusReason` | string enum | Indicates why particular status was returned. Values: `IPV4_PEER_ON_IPV6_ONLY_CONNECTION`, `IPV6_PEER_ON_IPV4_ONLY_CONNECTION`, `MD5_AUTH_INTERNAL_PROBLEM`, `STATUS_REASON_UNSPECIFIED`. |
| `uptime` | string | Output only. Time this session has been up. Format: 14 years, 51 weeks, 6 days, 23 hours, 59 minutes, 59 seconds |
| `uptimeSeconds` | string | Output only. Time this session has been up, in seconds. Format: 145 |

### `RouterStatusNatStatus` fields

| Field | Type | Description |
|---|---|---|
| `autoAllocatedNatIps` | `array<string>` | Output only. A list of IPs auto-allocated for NAT. Example: \["1.1.1.1", "129.2.16.89"\] |
| `drainAutoAllocatedNatIps` | `array<string>` | Output only. A list of IPs auto-allocated for NAT that are in drain mode. Example: \["1.1.1.1", "179.12.26.133"\]. |
| `drainUserAllocatedNatIps` | `array<string>` | Output only. A list of IPs user-allocated for NAT that are in drain mode. Example: \["1.1.1.1", "179.12.26.133"\]. |
| `minExtraNatIpsNeeded` | integer (int32) | Output only. The number of extra IPs to allocate. This will be greater than 0 only if user-specified IPs are NOT enough to allow all configured VMs to use NAT. This value is meaningful only when auto-allocation of NAT IPs is \*not\* used. |
| `name` | string | Output only. Unique name of this NAT. |
| `numVmEndpointsWithNatMappings` | integer (int32) | Output only. Number of VM endpoints (i.e., Nics) that can use NAT. |
| `ruleStatus` | `array<RouterStatusNatStatusNatRuleStatus>` | Status of rules in this NAT. |
| `userAllocatedNatIpResources` | `array<string>` | Output only. A list of fully qualified URLs of reserved IP address resources. |
| `userAllocatedNatIps` | `array<string>` | Output only. A list of IPs user-allocated for NAT. They will be raw IP strings like "179.12.26.133". |

### `RouterStatusNatStatusNatRuleStatus` fields

| Field | Type | Description |
|---|---|---|
| `activeNatIps` | `array<string>` | Output only. A list of active IPs for NAT. Example: \["1.1.1.1", "179.12.26.133"\]. |
| `drainNatIps` | `array<string>` | Output only. A list of IPs for NAT that are in drain mode. Example: \["1.1.1.1", "179.12.26.133"\]. |
| `minExtraIpsNeeded` | integer (int32) | Output only. The number of extra IPs to allocate. This will be greater than 0 only if the existing IPs in this NAT Rule are NOT enough to allow all configured VMs to use NAT. |
| `numVmEndpointsWithNatMappings` | integer (int32) | Output only. Number of VM endpoints (i.e., NICs) that have NAT Mappings from this NAT Rule. |
| `ruleNumber` | integer (int32) | Output only. Rule number of the rule. |

### `RouterStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | Output only. Type of resource. |
| `result` | RouterStatus | — |

### `RoutersGetNamedSetResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `resource` | NamedSet | — |

### `RoutersGetRoutePolicyResponse` fields

| Field | Type | Description |
|---|---|---|
| `resource` | RoutePolicy | — |

### `RoutersGetRoutePolicyResponse` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `resource` | RoutePolicy | — |

### `RoutersListBgpRoutes` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#routersListBgpRoutes for lists of bgp routes. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `result` | `array<BgpRoute>` | \[Output Only\] A list of bgp routes. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RoutersListNamedSets` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#routersListNamedSets for lists of named sets. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `result` | `array<NamedSet>` | \[Output Only\] A list of named sets. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RoutersListRoutePolicies` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#routersListRoutePolicies for lists of route policies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `result` | `array<RoutePolicy>` | \[Output Only\] A list of route policies. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `RoutersPreviewResponse` fields

| Field | Type | Description |
|---|---|---|
| `resource` | Router (definitions by version: [`Router` (v1, preview)](./compute-11.md#router), [`Router` (beta)](./compute-11.md#router-beta), [`Router` (alpha)](./compute-11.md#router-alpha)) | Preview of given router. |

### `RoutersScopedList` fields

| Field | Type | Description |
|---|---|---|
| `routers` | `array<Router>` (definitions by version: [`Router` (v1, preview)](./compute-11.md#router), [`Router` (beta)](./compute-11.md#router-beta), [`Router` (alpha)](./compute-11.md#router-alpha)) | A list of routers contained in this scope. |
| `warning` | object | Informational warning which replaces the list of routers when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SSLHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 443. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `request` | string | Instructs the health check prober to send this exact ASCII string, up to 1024 bytes in length, after establishing the TCP connection and SSL handshake. |
| `response` | string | Creates a content-based SSL health check. In addition to establishing a TCP connection and the TLS handshake, you can configure the health check to pass only when the backend sends this exact response ASCII string, up to 1024 bytes in length. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-ssl-tcp |

### `SavedAttachedDisk` fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | boolean | Specifies whether the disk will be auto-deleted when the instance is deleted (but not when the disk is detached from the instance). |
| `boot` | boolean | Indicates that this is a boot disk. The virtual machine will use the first partition of the disk for its root filesystem. |
| `deviceName` | string | Specifies the name of the disk attached to the source instance. |
| `diskEncryptionKey` | CustomerEncryptionKey | The encryption key for the disk. |
| `diskSizeGb` | string (int64) | The size of the disk in base-2 GB. |
| `diskType` | string | Output only. \[Output Only\] URL of the disk type resource. For example:projects/project/zones/zone/diskTypes/pd-standard or pd-ssd |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `index` | integer (int32) | Output only. Specifies zero-based index of the disk that is attached to the source instance. |
| `interface` | string enum | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. Values: `NVME`, `SCSI`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#attachedDisk for attached disks. |
| `licenses` | `array<string>` | Output only. \[Output Only\] Any valid publicly visible licenses. |
| `mode` | string enum | The mode in which this disk is attached to the source instance, eitherREAD_WRITE or READ_ONLY. Values: `READ_ONLY`, `READ_WRITE`. |
| `source` | string | Specifies a URL of the disk attached to the source instance. |
| `storageBytes` | string (int64) | Output only. \[Output Only\] A size of the storage used by the disk's snapshot by this machine image. |
| `storageBytesStatus` | string enum | Output only. \[Output Only\] An indicator whether storageBytes is in a stable state or it is being adjusted as a result of shared storage reallocation. This status can either be UPDATING, meaning the size of the snapshot is being updated, or UP_TO_DATE, meaning the size of the snapshot is up-to-date. Values: `UPDATING`, `UP_TO_DATE`. |
| `type` | string enum | Specifies the type of the attached disk, either SCRATCH orPERSISTENT. Values: `PERSISTENT`, `SCRATCH`. |

### `SavedAttachedDisk` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | boolean | Specifies whether the disk will be auto-deleted when the instance is deleted (but not when the disk is detached from the instance). |
| `boot` | boolean | Indicates that this is a boot disk. The virtual machine will use the first partition of the disk for its root filesystem. |
| `deviceName` | string | Specifies the name of the disk attached to the source instance. |
| `diskEncryptionKey` | CustomerEncryptionKey | The encryption key for the disk. |
| `diskSizeGb` | string (int64) | The size of the disk in base-2 GB. |
| `diskType` | string | Output only. \[Output Only\] URL of the disk type resource. For example:projects/project/zones/zone/diskTypes/pd-standard or pd-ssd |
| `guestOsFeatures` | `array<GuestOsFeature>` | A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `index` | integer (int32) | Output only. Specifies zero-based index of the disk that is attached to the source instance. |
| `interface` | string enum | Specifies the disk interface to use for attaching this disk, which is either SCSI or NVME. Values: `NVDIMM`, `NVME`, `SCSI`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#attachedDisk for attached disks. |
| `licenses` | `array<string>` | Output only. \[Output Only\] Any valid publicly visible licenses. |
| `mode` | string enum | The mode in which this disk is attached to the source instance, eitherREAD_WRITE or READ_ONLY. Values: `READ_ONLY`, `READ_WRITE`. |
| `source` | string | Specifies a URL of the disk attached to the source instance. |
| `storageBytes` | string (int64) | Output only. \[Output Only\] A size of the storage used by the disk's snapshot by this machine image. |
| `storageBytesStatus` | string enum | Output only. \[Output Only\] An indicator whether storageBytes is in a stable state or it is being adjusted as a result of shared storage reallocation. This status can either be UPDATING, meaning the size of the snapshot is being updated, or UP_TO_DATE, meaning the size of the snapshot is up-to-date. Values: `UPDATING`, `UP_TO_DATE`. |
| `type` | string enum | Specifies the type of the attached disk, either SCRATCH orPERSISTENT. Values: `PERSISTENT`, `SCRATCH`. |

### `SavedDisk` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the attached disk. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#savedDisk for attached disks. |
| `sourceDisk` | string | Output only. Specifies a URL of the disk attached to the source instance. |
| `storageBytes` | string (int64) | Output only. \[Output Only\] Size of the individual disk snapshot used by this machine image. |
| `storageBytesStatus` | string enum | Output only. \[Output Only\] An indicator whether storageBytes is in a stable state or it is being adjusted as a result of shared storage reallocation. This status can either be UPDATING, meaning the size of the snapshot is being updated, or UP_TO_DATE, meaning the size of the snapshot is up-to-date. Values: `UPDATING`, `UP_TO_DATE`. |

### `ScalingScheduleStatus` fields

| Field | Type | Description |
|---|---|---|
| `lastStartTime` | string | \[Output Only\] The last time the scaling schedule became active. Note: this is a timestamp when a schedule actually became active, not when it was planned to do so. The timestamp is in RFC3339 text format. |
| `nextStartTime` | string | \[Output Only\] The next time the scaling schedule is to become active. Note: this is a timestamp when a schedule is planned to run, but the actual time might be slightly different. The timestamp is in RFC3339 text format. |
| `state` | string enum | \[Output Only\] The current state of a scaling schedule. Values: `ACTIVE`, `DISABLED`, `OBSOLETE`, `READY`. |

### `Scheduling` fields

| Field | Type | Description |
|---|---|---|
| `automaticRestart` | boolean | Specifies whether the instance should be automatically restarted if it is terminated by Compute Engine (not terminated by a user). You can only set the automatic restart option for standard instances.Preemptible instances cannot be automatically restarted. By default, this is set to true so an instance is automatically restarted if it is terminated by Compute Engine. |
| `availabilityDomain` | integer (int32) | Specifies the availability domain to place the instance in. The value must be a number between 1 and the number of availability domains specified in the spread placement policy attached to the instance. |
| `exposeHostTopology` | boolean | This optional flag exposes the hashed physical host ID in the ResourceStatus resource of the VM. |
| `gracefulShutdown` | SchedulingGracefulShutdown | — |
| `hostErrorTimeoutSeconds` | integer (int32) | Specify the time in seconds for host error detection, the value must be within the range of \[90, 330\] with the increment of 30, if unset, the default behavior of host error recovery will be used. |
| `instanceTerminationAction` | string enum | Specifies the termination action for the instance. Values: `DELETE`, `INSTANCE_TERMINATION_ACTION_UNSPECIFIED`, `STOP`. |
| `localSsdRecoveryTimeout` | Duration | Specifies the maximum amount of time a Local Ssd Vm should wait while recovery of the Local Ssd state is attempted. Its value should be in between 0 and 168 hours with hour granularity and the default value being 1 hour. |
| `locationHint` | string | An opaque location hint used to place the instance close to other resources. This field is for use by internal tools that use the public API. |
| `maxRunDuration` | Duration | Specifies the max run duration for the given instance. If specified, the instance termination action will be performed at the end of the run duration. |
| `minNodeCpus` | integer (int32) | The minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. |
| `nodeAffinities` | `array<SchedulingNodeAffinity>` | A set of node affinity and anti-affinity configurations. Refer toConfiguring node affinity for more information. Overrides reservationAffinity. |
| `onHostMaintenance` | string enum | Defines the maintenance behavior for this instance. For standard instances, the default behavior is MIGRATE. Forpreemptible instances, the default and only possible behavior is TERMINATE. For more information, see Set VM host maintenance policy. Values: `MIGRATE`, `TERMINATE`. |
| `onInstanceStopAction` | SchedulingOnInstanceStopAction | — |
| `preemptible` | boolean | Defines whether the instance is preemptible. This can only be set during instance creation or while the instance isstopped and therefore, in a `TERMINATED` state. SeeInstance Life Cycle for more information on the possible instance states. |
| `preemptionNoticeDuration` | Duration | Specifies the Metadata Service preemption notice duration before the GCE ACPI G2 Soft Off signal is triggered for Spot VMs only. If not specified, there will be no wait before the G2 Soft Off signal is triggered. |
| `protectionTier` | string enum | Protection tier for the workload which specifies the workload expectations in the event of infrastructure failures at data center (e.g. power and/or cooling failures). Values: `PROTECTION_TIER_CAPACITY_OPTIMIZED`, `PROTECTION_TIER_STANDARD`, `PROTECTION_TIER_UNSPECIFIED`. |
| `provisioningModel` | string enum | Specifies the provisioning model of the instance. Values: `FLEX_START`, `RESERVATION_BOUND`, `SPOT`, `STANDARD`. |
| `skipGuestOsShutdown` | boolean | Defines whether GCE ACPI G2 Soft Off signal should be skipped during shutdown operation of VM. Default is false, meaning there will be 120 seconds between GCE ACPI G2 Soft Off and ACPI G3 Mechanical Off for Standard VMs and 30 seconds for Spot VMs. |
| `terminationTime` | string | Specifies the timestamp, when the instance will be terminated, inRFC3339 text format. If specified, the instance termination action will be performed at the termination time. |

### `Scheduling` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `automaticRestart` | boolean | Specifies whether the instance should be automatically restarted if it is terminated by Compute Engine (not terminated by a user). You can only set the automatic restart option for standard instances.Preemptible instances cannot be automatically restarted. By default, this is set to true so an instance is automatically restarted if it is terminated by Compute Engine. |
| `availabilityDomain` | integer (int32) | Specifies the availability domain to place the instance in. The value must be a number between 1 and the number of availability domains specified in the spread placement policy attached to the instance. |
| `currentCpus` | integer (int32) | Current number of vCPUs available for VM. 0 or unset means default vCPUs of the current machine type. |
| `currentMemoryMb` | string (int64) | Current amount of memory (in MB) available for VM. 0 or unset means default amount of memory of the current machine type. |
| `exposeHostTopology` | boolean | This optional flag exposes the hashed physical host ID in the ResourceStatus resource of the VM. |
| `gracefulShutdown` | SchedulingGracefulShutdown | — |
| `hostErrorTimeoutSeconds` | integer (int32) | Specify the time in seconds for host error detection, the value must be within the range of \[90, 330\] with the increment of 30, if unset, the default behavior of host error recovery will be used. |
| `instanceTerminationAction` | string enum | Specifies the termination action for the instance. Values: `DELETE`, `INSTANCE_TERMINATION_ACTION_UNSPECIFIED`, `STOP`. |
| `latencyTolerant` | boolean | Defines whether the instance is tolerant of higher cpu latency. This can only be set during instance creation, or when the instance is not currently running. It must not be set if thepreemptible option is also set. |
| `localSsdRecoveryTimeout` | Duration | Specifies the maximum amount of time a Local Ssd Vm should wait while recovery of the Local Ssd state is attempted. Its value should be in between 0 and 168 hours with hour granularity and the default value being 1 hour. |
| `locationHint` | string | An opaque location hint used to place the instance close to other resources. This field is for use by internal tools that use the public API. |
| `maintenanceFreezeDurationHours` | integer (int32) | Specifies the number of hours after VM instance creation where the VM won't be scheduled for maintenance. |
| `maintenanceInterval` | string enum | Specifies the frequency of planned maintenance events. The accepted values are: `PERIODIC`. Values: `AS_NEEDED`, `PERIODIC`, `RECURRENT`. |
| `maxRunDuration` | Duration | Specifies the max run duration for the given instance. If specified, the instance termination action will be performed at the end of the run duration. |
| `minNodeCpus` | integer (int32) | The minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. |
| `nodeAffinities` | `array<SchedulingNodeAffinity>` | A set of node affinity and anti-affinity configurations. Refer toConfiguring node affinity for more information. Overrides reservationAffinity. |
| `onHostMaintenance` | string enum | Defines the maintenance behavior for this instance. For standard instances, the default behavior is MIGRATE. Forpreemptible instances, the default and only possible behavior is TERMINATE. For more information, see Set VM host maintenance policy. Values: `MIGRATE`, `TERMINATE`. |
| `onInstanceStopAction` | SchedulingOnInstanceStopAction | — |
| `preemptible` | boolean | Defines whether the instance is preemptible. This can only be set during instance creation or while the instance isstopped and therefore, in a `TERMINATED` state. SeeInstance Life Cycle for more information on the possible instance states. |
| `preemptionNoticeDuration` | Duration | Specifies the Metadata Service preemption notice duration before the GCE ACPI G2 Soft Off signal is triggered for Spot VMs only. If not specified, there will be no wait before the G2 Soft Off signal is triggered. |
| `provisioningModel` | string enum | Specifies the provisioning model of the instance. Values: `FLEX_START`, `RESERVATION_BOUND`, `SPOT`, `STANDARD`. |
| `shutdownTimeout` | Duration | DEPRECATED: please use skipGuestOsShutdown. Timeout between GCE ACPI G2 Soft Off and ACPI G3 Mechanical Off during shutdown operation of VM. For Standard VMs values between 0s and 120s are allowed. For Spot and Preemptible VMs supported values are between 0s and 30s. If no value is specified for shutdownDuration, default values are 90s for Standard VMs and 30s for Spot/Preemptible VMs. |
| `skipGuestOsShutdown` | boolean | Defines whether GCE ACPI G2 Soft Off signal should be skipped during shutdown operation of VM. Default is false, meaning there will be 120 seconds between GCE ACPI G2 Soft Off and ACPI G3 Mechanical Off for Standard VMs and 30 seconds for Spot VMs. |
| `terminationTime` | string | Specifies the timestamp, when the instance will be terminated, inRFC3339 text format. If specified, the instance termination action will be performed at the termination time. |
| `vsockMode` | SchedulingVsockMode | The vsock mode of the instance. |
| `windowsLicenseOptimizationMode` | string enum | Represents the Windows Server License Optimization Mode of the VM. If unspecified, the default mode is `OFF`. Values: `AUTO`, `BALANCED`, `COST_OPTIMIZED`, `MANAGED`, `OFF`, `PERFORMANCE`, `UNSPECIFIED`. `UNSPECIFIED` defaults to `OFF`. |

### `Scheduling` (beta) fields

| Field | Type | Description |
|---|---|---|
| `automaticRestart` | boolean | Specifies whether the instance should be automatically restarted if it is terminated by Compute Engine (not terminated by a user). You can only set the automatic restart option for standard instances.Preemptible instances cannot be automatically restarted. By default, this is set to true so an instance is automatically restarted if it is terminated by Compute Engine. |
| `availabilityDomain` | integer (int32) | Specifies the availability domain to place the instance in. The value must be a number between 1 and the number of availability domains specified in the spread placement policy attached to the instance. |
| `exposeHostTopology` | boolean | This optional flag exposes the hashed physical host ID in the ResourceStatus resource of the VM. |
| `gracefulShutdown` | SchedulingGracefulShutdown | — |
| `hostErrorTimeoutSeconds` | integer (int32) | Specify the time in seconds for host error detection, the value must be within the range of \[90, 330\] with the increment of 30, if unset, the default behavior of host error recovery will be used. |
| `instanceTerminationAction` | string enum | Specifies the termination action for the instance. Values: `DELETE`, `INSTANCE_TERMINATION_ACTION_UNSPECIFIED`, `STOP`. |
| `localSsdRecoveryTimeout` | Duration | Specifies the maximum amount of time a Local Ssd Vm should wait while recovery of the Local Ssd state is attempted. Its value should be in between 0 and 168 hours with hour granularity and the default value being 1 hour. |
| `locationHint` | string | An opaque location hint used to place the instance close to other resources. This field is for use by internal tools that use the public API. |
| `maintenanceFreezeDurationHours` | integer (int32) | Specifies the number of hours after VM instance creation where the VM won't be scheduled for maintenance. |
| `maintenanceInterval` | string enum | Specifies the frequency of planned maintenance events. The accepted values are: `PERIODIC`. Values: `AS_NEEDED`, `PERIODIC`, `RECURRENT`. |
| `maxRunDuration` | Duration | Specifies the max run duration for the given instance. If specified, the instance termination action will be performed at the end of the run duration. |
| `minNodeCpus` | integer (int32) | The minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. |
| `nodeAffinities` | `array<SchedulingNodeAffinity>` | A set of node affinity and anti-affinity configurations. Refer toConfiguring node affinity for more information. Overrides reservationAffinity. |
| `onHostMaintenance` | string enum | Defines the maintenance behavior for this instance. For standard instances, the default behavior is MIGRATE. Forpreemptible instances, the default and only possible behavior is TERMINATE. For more information, see Set VM host maintenance policy. Values: `MIGRATE`, `TERMINATE`. |
| `onInstanceStopAction` | SchedulingOnInstanceStopAction | — |
| `preemptible` | boolean | Defines whether the instance is preemptible. This can only be set during instance creation or while the instance isstopped and therefore, in a `TERMINATED` state. SeeInstance Life Cycle for more information on the possible instance states. |
| `preemptionNoticeDuration` | Duration | Specifies the Metadata Service preemption notice duration before the GCE ACPI G2 Soft Off signal is triggered for Spot VMs only. If not specified, there will be no wait before the G2 Soft Off signal is triggered. |
| `provisioningModel` | string enum | Specifies the provisioning model of the instance. Values: `FLEX_START`, `RESERVATION_BOUND`, `SPOT`, `STANDARD`. |
| `skipGuestOsShutdown` | boolean | Defines whether GCE ACPI G2 Soft Off signal should be skipped during shutdown operation of VM. Default is false, meaning there will be 120 seconds between GCE ACPI G2 Soft Off and ACPI G3 Mechanical Off for Standard VMs and 30 seconds for Spot VMs. |
| `terminationTime` | string | Specifies the timestamp, when the instance will be terminated, inRFC3339 text format. If specified, the instance termination action will be performed at the termination time. |

### `SchedulingGracefulShutdown` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Opts-in for graceful shutdown. |
| `maxDuration` | Duration | The time allotted for the instance to gracefully shut down. If the graceful shutdown isn't complete after this time, then the instance transitions to the STOPPING state. |

### `SchedulingNodeAffinity` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Corresponds to the label key of Node resource. |
| `operator` | string enum | Defines the operation of node selection. Valid operators areIN for affinity and NOT_IN for anti-affinity. Values: `IN`, `NOT_IN`, `OPERATOR_UNSPECIFIED`. |
| `values` | `array<string>` | Corresponds to the label values of Node resource. |

### `SchedulingOnInstanceStopAction` fields

| Field | Type | Description |
|---|---|---|
| `discardLocalSsd` | boolean | If true, the contents of any attached Local SSD disks will be discarded else, the Local SSD data will be preserved when the instance is stopped at the end of the run duration/termination time. |

### `SchedulingVsockMode` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | — Values: `DISABLED`, `ENABLED`, `VSOCK_MODE_UNSPECIFIED`. |

### `Screenshot` fields

| Field | Type | Description |
|---|---|---|
| `contents` | string | \[Output Only\] The Base64-encoded screenshot data. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#screenshot for the screenshots. |

### `SdsConfig` fields

| Field | Type | Description |
|---|---|---|
| `grpcServiceConfig` | GrpcServiceConfig | The configuration to access the SDS server over GRPC. |

### `SecurityPoliciesAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, SecurityPoliciesScopedList>` | A list of SecurityPoliciesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#securityPolicyAggregatedList for lists of Security Policies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SecurityPoliciesListPreconfiguredExpressionSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `preconfiguredExpressionSets` | SecurityPoliciesWafConfig | — |

### `SecurityPoliciesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `securityPolicies` | `array<SecurityPolicy>` (definitions by version: [`SecurityPolicy` (v1)](#securitypolicy), [`SecurityPolicy` (preview)](#securitypolicy-preview), [`SecurityPolicy` (beta)](#securitypolicy-beta), [`SecurityPolicy` (alpha)](#securitypolicy-alpha)) | A list of SecurityPolicies contained in this scope. |
| `warning` | object | Informational warning which replaces the list of security policies when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SecurityPoliciesWafConfig` fields

| Field | Type | Description |
|---|---|---|
| `wafRules` | PreconfiguredWafSet | — |

### `SecurityPolicy` fields

| Field | Type | Description |
|---|---|---|
| `adaptiveProtectionConfig` | SecurityPolicyAdaptiveProtectionConfig (definition for this version: [`SecurityPolicyAdaptiveProtectionConfig` (v1, preview)](#securitypolicyadaptiveprotectionconfig)) | — |
| `advancedOptionsConfig` | SecurityPolicyAdvancedOptionsConfig | — |
| `associations` | `array<SecurityPolicyAssociation>` | A list of associations that belong to this policy. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `ddosProtectionConfig` | SecurityPolicyDdosProtectionConfig | — |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Specifies a fingerprint for this resource, which is essentially a hash of the metadata's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update metadata. You must always provide an up-to-date fingerprint hash in order to update or change metadata, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make get() request to the security policy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#securityPolicyfor security policies |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this security policy, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the security policy. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `parent` | string | Output only. \[Output Only\] The parent of the security policy. |
| `recaptchaOptionsConfig` | SecurityPolicyRecaptchaOptionsConfig | — |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional security policy resides. This field is not applicable to global security policies. |
| `rules` | `array<SecurityPolicyRule>` (definition for this version: [`SecurityPolicyRule` (v1, preview)](#securitypolicyrule)) | A list of rules that belong to this policy. There must always be a default rule which is a rule with priority 2147483647 and match all condition (for the match condition this means match "\*" for srcIpRanges and for the networkMatch condition every field must be either match "\*" or not set). If no rules are provided when creating a security policy, a default rule with action "allow" will be added. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `shortName` | string | User-provided name of the organization security policy. The name should be unique in the organization in which the security policy is created. This should only be used when SecurityPolicyType is CLOUD_ARMOR. The name must be 1-63 characters long, and comply with https://www.ietf.org/rfc/rfc1035.txt. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `type` | string enum | The type indicates the intended use of the security policy. - CLOUD_ARMOR: Cloud Armor backend security policies can be configured to filter incoming HTTP requests targeting backend services. They filter requests before they hit the origin servers. - CLOUD_ARMOR_EDGE: Cloud Armor edge security policies can be configured to filter incoming HTTP requests targeting backend services (including Cloud CDN-enabled) as well as backend buckets (Cloud Storage). They filter requests before the request is served from Google's cache. - CLOUD_ARMOR_INTERNAL_SERVICE (preview only): Cloud Armor internal service policies can be configured to filter HTTP requests targeting services managed by Traffic Director in a service mesh. They filter requests before the request is served from the application. - CLOUD_ARMOR_NETWORK: Cloud Armor network policies can be configured to filter packets targeting network load balancing resources such as backend services, target pools, target instances, and instances with external IPs. They filter requests before the request is served from the application. This field can be set only at resource creation time. Values: `CLOUD_ARMOR`, `CLOUD_ARMOR_EDGE`, `CLOUD_ARMOR_NETWORK`. |
| `userDefinedFields` | `array<SecurityPolicyUserDefinedField>` | Definitions of user-defined fields for CLOUD_ARMOR_NETWORK policies. A user-defined field consists of up to 4 bytes extracted from a fixed offset in the packet, relative to the IPv4, IPv6, TCP, or UDP header, with an optional mask to select certain bits. Rules may then specify matching values for these fields. Example: userDefinedFields: - name: "ipv4_fragment_offset" base: IPV4 offset: 6 size: 2 mask: "0x1fff" |

### `SecurityPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `adaptiveProtectionConfig` | SecurityPolicyAdaptiveProtectionConfig (definition for this version: [`SecurityPolicyAdaptiveProtectionConfig` (beta, alpha)](#securitypolicyadaptiveprotectionconfig-beta)) | — |
| `advancedOptionsConfig` | SecurityPolicyAdvancedOptionsConfig | — |
| `associations` | `array<SecurityPolicyAssociation>` | A list of associations that belong to this policy. |
| `cloudArmorConfig` | SecurityPolicyCloudArmorConfig | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `ddosProtectionConfig` | SecurityPolicyDdosProtectionConfig | — |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `displayName` | string | User-provided name of the organization security policy. The name should be unique in the organization in which the security policy is created. This should only be used when SecurityPolicyType is FIREWALL. The name must be 1-63 characters long, and comply with https://www.ietf.org/rfc/rfc1035.txt. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `fingerprint` | string (byte) | Specifies a fingerprint for this resource, which is essentially a hash of the metadata's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update metadata. You must always provide an up-to-date fingerprint hash in order to update or change metadata, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make get() request to the security policy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#securityPolicyfor security policies |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this security policy, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the security policy. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `parent` | string | Output only. \[Output Only\] The parent of the security policy. |
| `recaptchaOptionsConfig` | SecurityPolicyRecaptchaOptionsConfig | — |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional security policy resides. This field is not applicable to global security policies. |
| `ruleTupleCount` | integer (int32) | Output only. \[Output Only\] Total count of all security policy rule tuples. A security policy can not exceed a set number of tuples. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `rules` | `array<SecurityPolicyRule>` (definition for this version: [`SecurityPolicyRule` (alpha)](#securitypolicyrule-alpha)) | A list of rules that belong to this policy. There must always be a default rule which is a rule with priority 2147483647 and match all condition (for the match condition this means match "\*" for srcIpRanges and for the networkMatch condition every field must be either match "\*" or not set). If no rules are provided when creating a security policy, a default rule with action "allow" will be added. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `shortName` | string | User-provided name of the organization security policy. The name should be unique in the organization in which the security policy is created. This should only be used when SecurityPolicyType is CLOUD_ARMOR. The name must be 1-63 characters long, and comply with https://www.ietf.org/rfc/rfc1035.txt. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `type` | string enum | The type indicates the intended use of the security policy. - CLOUD_ARMOR: Cloud Armor backend security policies can be configured to filter incoming HTTP requests targeting backend services. They filter requests before they hit the origin servers. - CLOUD_ARMOR_EDGE: Cloud Armor edge security policies can be configured to filter incoming HTTP requests targeting backend services (including Cloud CDN-enabled) as well as backend buckets (Cloud Storage). They filter requests before the request is served from Google's cache. - CLOUD_ARMOR_INTERNAL_SERVICE (preview only): Cloud Armor internal service policies can be configured to filter HTTP requests targeting services managed by Traffic Director in a service mesh. They filter requests before the request is served from the application. - CLOUD_ARMOR_NETWORK: Cloud Armor network policies can be configured to filter packets targeting network load balancing resources such as backend services, target pools, target instances, and instances with external IPs. They filter requests before the request is served from the application. This field can be set only at resource creation time. Values: `CLOUD_ARMOR`, `CLOUD_ARMOR_EDGE`, `CLOUD_ARMOR_INTERNAL_SERVICE`, `CLOUD_ARMOR_NETWORK`, `FIREWALL`. |
| `userDefinedFields` | `array<SecurityPolicyUserDefinedField>` | Definitions of user-defined fields for CLOUD_ARMOR_NETWORK policies. A user-defined field consists of up to 4 bytes extracted from a fixed offset in the packet, relative to the IPv4, IPv6, TCP, or UDP header, with an optional mask to select certain bits. Rules may then specify matching values for these fields. Example: userDefinedFields: - name: "ipv4_fragment_offset" base: IPV4 offset: 6 size: 2 mask: "0x1fff" |

### `SecurityPolicy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `adaptiveProtectionConfig` | SecurityPolicyAdaptiveProtectionConfig (definition for this version: [`SecurityPolicyAdaptiveProtectionConfig` (beta, alpha)](#securitypolicyadaptiveprotectionconfig-beta)) | — |
| `advancedOptionsConfig` | SecurityPolicyAdvancedOptionsConfig | — |
| `associations` | `array<SecurityPolicyAssociation>` | A list of associations that belong to this policy. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `ddosProtectionConfig` | SecurityPolicyDdosProtectionConfig | — |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `displayName` | string | User-provided name of the organization security policy. The name should be unique in the organization in which the security policy is created. This should only be used when SecurityPolicyType is FIREWALL. The name must be 1-63 characters long, and comply with https://www.ietf.org/rfc/rfc1035.txt. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `fingerprint` | string (byte) | Specifies a fingerprint for this resource, which is essentially a hash of the metadata's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update metadata. You must always provide an up-to-date fingerprint hash in order to update or change metadata, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make get() request to the security policy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#securityPolicyfor security policies |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this security policy, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the security policy. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `parent` | string | Output only. \[Output Only\] The parent of the security policy. |
| `recaptchaOptionsConfig` | SecurityPolicyRecaptchaOptionsConfig | — |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional security policy resides. This field is not applicable to global security policies. |
| `ruleTupleCount` | integer (int32) | Output only. \[Output Only\] Total count of all security policy rule tuples. A security policy can not exceed a set number of tuples. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `rules` | `array<SecurityPolicyRule>` (definition for this version: [`SecurityPolicyRule` (beta)](#securitypolicyrule-beta)) | A list of rules that belong to this policy. There must always be a default rule which is a rule with priority 2147483647 and match all condition (for the match condition this means match "\*" for srcIpRanges and for the networkMatch condition every field must be either match "\*" or not set). If no rules are provided when creating a security policy, a default rule with action "allow" will be added. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `shortName` | string | User-provided name of the organization security policy. The name should be unique in the organization in which the security policy is created. This should only be used when SecurityPolicyType is CLOUD_ARMOR. The name must be 1-63 characters long, and comply with https://www.ietf.org/rfc/rfc1035.txt. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `type` | string enum | The type indicates the intended use of the security policy. - CLOUD_ARMOR: Cloud Armor backend security policies can be configured to filter incoming HTTP requests targeting backend services. They filter requests before they hit the origin servers. - CLOUD_ARMOR_EDGE: Cloud Armor edge security policies can be configured to filter incoming HTTP requests targeting backend services (including Cloud CDN-enabled) as well as backend buckets (Cloud Storage). They filter requests before the request is served from Google's cache. - CLOUD_ARMOR_INTERNAL_SERVICE (preview only): Cloud Armor internal service policies can be configured to filter HTTP requests targeting services managed by Traffic Director in a service mesh. They filter requests before the request is served from the application. - CLOUD_ARMOR_NETWORK: Cloud Armor network policies can be configured to filter packets targeting network load balancing resources such as backend services, target pools, target instances, and instances with external IPs. They filter requests before the request is served from the application. This field can be set only at resource creation time. Values: `CLOUD_ARMOR`, `CLOUD_ARMOR_EDGE`, `CLOUD_ARMOR_INTERNAL_SERVICE`, `CLOUD_ARMOR_NETWORK`, `FIREWALL`. |
| `userDefinedFields` | `array<SecurityPolicyUserDefinedField>` | Definitions of user-defined fields for CLOUD_ARMOR_NETWORK policies. A user-defined field consists of up to 4 bytes extracted from a fixed offset in the packet, relative to the IPv4, IPv6, TCP, or UDP header, with an optional mask to select certain bits. Rules may then specify matching values for these fields. Example: userDefinedFields: - name: "ipv4_fragment_offset" base: IPV4 offset: 6 size: 2 mask: "0x1fff" |

### `SecurityPolicy` (preview) fields

| Field | Type | Description |
|---|---|---|
| `adaptiveProtectionConfig` | SecurityPolicyAdaptiveProtectionConfig (definition for this version: [`SecurityPolicyAdaptiveProtectionConfig` (v1, preview)](#securitypolicyadaptiveprotectionconfig)) | — |
| `advancedOptionsConfig` | SecurityPolicyAdvancedOptionsConfig | — |
| `associations` | `array<SecurityPolicyAssociation>` | A list of associations that belong to this policy. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `ddosProtectionConfig` | SecurityPolicyDdosProtectionConfig | — |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Specifies a fingerprint for this resource, which is essentially a hash of the metadata's contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update metadata. You must always provide an up-to-date fingerprint hash in order to update or change metadata, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make get() request to the security policy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#securityPolicyfor security policies |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this security policy, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the security policy. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | SecurityPolicyParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `parent` | string | Output only. \[Output Only\] The parent of the security policy. |
| `recaptchaOptionsConfig` | SecurityPolicyRecaptchaOptionsConfig | — |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional security policy resides. This field is not applicable to global security policies. |
| `rules` | `array<SecurityPolicyRule>` (definition for this version: [`SecurityPolicyRule` (v1, preview)](#securitypolicyrule)) | A list of rules that belong to this policy. There must always be a default rule which is a rule with priority 2147483647 and match all condition (for the match condition this means match "\*" for srcIpRanges and for the networkMatch condition every field must be either match "\*" or not set). If no rules are provided when creating a security policy, a default rule with action "allow" will be added. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `shortName` | string | User-provided name of the organization security policy. The name should be unique in the organization in which the security policy is created. This should only be used when SecurityPolicyType is CLOUD_ARMOR. The name must be 1-63 characters long, and comply with https://www.ietf.org/rfc/rfc1035.txt. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `type` | string enum | The type indicates the intended use of the security policy. - CLOUD_ARMOR: Cloud Armor backend security policies can be configured to filter incoming HTTP requests targeting backend services. They filter requests before they hit the origin servers. - CLOUD_ARMOR_EDGE: Cloud Armor edge security policies can be configured to filter incoming HTTP requests targeting backend services (including Cloud CDN-enabled) as well as backend buckets (Cloud Storage). They filter requests before the request is served from Google's cache. - CLOUD_ARMOR_INTERNAL_SERVICE (preview only): Cloud Armor internal service policies can be configured to filter HTTP requests targeting services managed by Traffic Director in a service mesh. They filter requests before the request is served from the application. - CLOUD_ARMOR_NETWORK: Cloud Armor network policies can be configured to filter packets targeting network load balancing resources such as backend services, target pools, target instances, and instances with external IPs. They filter requests before the request is served from the application. This field can be set only at resource creation time. Values: `CLOUD_ARMOR`, `CLOUD_ARMOR_EDGE`, `CLOUD_ARMOR_NETWORK`. |
| `userDefinedFields` | `array<SecurityPolicyUserDefinedField>` | Definitions of user-defined fields for CLOUD_ARMOR_NETWORK policies. A user-defined field consists of up to 4 bytes extracted from a fixed offset in the packet, relative to the IPv4, IPv6, TCP, or UDP header, with an optional mask to select certain bits. Rules may then specify matching values for these fields. Example: userDefinedFields: - name: "ipv4_fragment_offset" base: IPV4 offset: 6 size: 2 mask: "0x1fff" |

### `SecurityPolicyAdaptiveProtectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `layer7DdosDefenseConfig` | SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfig | If set to true, enables Cloud Armor Machine Learning. |

### `SecurityPolicyAdaptiveProtectionConfig` (beta) fields

| Field | Type | Description |
|---|---|---|
| `autoDeployConfig` | SecurityPolicyAdaptiveProtectionConfigAutoDeployConfig | — |
| `layer7DdosDefenseConfig` | SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfig | If set to true, enables Cloud Armor Machine Learning. |

### `SecurityPolicyAdaptiveProtectionConfigAutoDeployConfig` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | — |
| `expirationSec` | integer (int32) | — |
| `impactedBaselineThreshold` | number (float) | — |
| `loadThreshold` | number (float) | — |

### `SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfig` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | If set to true, enables CAAP for L7 DDoS detection. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `ruleVisibility` | string enum | Rule visibility can be one of the following: STANDARD - opaque rules. (default) PREMIUM - transparent rules. This field is only supported in Global Security Policies of type CLOUD_ARMOR. Values: `PREMIUM`, `STANDARD`. |
| `thresholdConfigs` | `array<SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfigThresholdConfig>` | Configuration options for layer7 adaptive protection for various customizable thresholds. |

### `SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfigThresholdConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoDeployConfidenceThreshold` | number (float) | — |
| `autoDeployExpirationSec` | integer (int32) | — |
| `autoDeployImpactedBaselineThreshold` | number (float) | — |
| `autoDeployLoadThreshold` | number (float) | — |
| `detectionAbsoluteQps` | number (float) | — |
| `detectionLoadThreshold` | number (float) | — |
| `detectionRelativeToBaselineQps` | number (float) | — |
| `name` | string | The name must be 1-63 characters long, and comply withRFC1035. The name must be unique within the security policy. |
| `trafficGranularityConfigs` | `array<SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfigThresholdConfigTrafficGranularityConfig>` | Configuration options for enabling Adaptive Protection to operate on specified granular traffic units. |

### `SecurityPolicyAdaptiveProtectionConfigLayer7DdosDefenseConfigThresholdConfigTrafficGranularityConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableEachUniqueValue` | boolean | If enabled, traffic matching each unique value for the specified type constitutes a separate traffic unit. It can only be set to true if `value` is empty. |
| `type` | string enum | Type of this configuration. Values: `HTTP_HEADER_HOST`, `HTTP_PATH`, `UNSPECIFIED_TYPE`. |
| `value` | string | Requests that match this value constitute a granular traffic unit. |

### `SecurityPolicyAdvancedOptionsConfig` fields

| Field | Type | Description |
|---|---|---|
| `jsonCustomConfig` | SecurityPolicyAdvancedOptionsConfigJsonCustomConfig | Custom configuration to apply the JSON parsing. Only applicable when json_parsing is set to STANDARD. |
| `jsonParsing` | string enum | — Values: `DISABLED`, `STANDARD`, `STANDARD_WITH_GRAPHQL`. |
| `logLevel` | string enum | — Values: `NORMAL`, `VERBOSE`. |
| `requestBodyInspectionSize` | string | The maximum request size chosen by the customer with Waf enabled. Values supported are "8KB", "16KB, "32KB", "48KB" and "64KB". Values are case insensitive. |
| `userIpRequestHeaders` | `array<string>` | An optional list of case-insensitive request header names to use for resolving the callers client IP address. |

### `SecurityPolicyAdvancedOptionsConfigJsonCustomConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentTypes` | `array<string>` | A list of custom Content-Type header values to apply the JSON parsing. As per RFC 1341, a Content-Type header value has the following format: Content-Type := type "/" subtype \*\[";" parameter\] When configuring a custom Content-Type header value, only the type/subtype needs to be specified, and the parameters should be excluded. |

### `SecurityPolicyAssociation` fields

| Field | Type | Description |
|---|---|---|
| `attachmentId` | string | The resource that the security policy is attached to. |
| `displayName` | string | Output only. \[Output Only\] The display name of the security policy of the association. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `excludedFolders` | `array<string>` | A list of folders to exclude from the security policy. |
| `excludedProjects` | `array<string>` | A list of projects to exclude from the security policy. |
| `name` | string | The name for an association. |
| `securityPolicyId` | string | Output only. \[Output Only\] The security policy ID of the association. |
| `shortName` | string | Output only. \[Output Only\] The short name of the security policy of the association. |

### `SecurityPolicyCloudArmorConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableMl` | boolean | If set to true, enables Cloud Armor Machine Learning. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `SecurityPolicyDdosProtectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `ddosAdaptiveProtection` | string enum | — Values: `DDOS_ADAPTIVE_PROTECTION_UNSPECIFIED`, `DISABLED`, `ENABLED`, `PREVIEW`, `UNSPECIFIED_ADAPTIVE_PROTECTION` (deprecated, see Notes). |
| `ddosImpactedBaselineThreshold` | number (float) | DDoS Protection for Network Load Balancers (and VMs with public IPs) builds DDoS mitigations that minimize collateral damage. It quantifies this as the fraction of a non-abuse baseline that's inadvertently blocked. Rules whose collateral damage exceeds ddosImpactedBaselineThreshold will not be deployed. Using a lower value will prioritize keeping collateral damage low, possibly at the cost of its effectiveness in rate limiting some or all of the attack. It should typically be unset, so Advanced DDoS (and Adaptive Protection) uses the best mitigation it can find. Setting the threshold is advised if there are logs for false positive detections with high collateral damage, and will cause Advanced DDoS to attempt to find a less aggressive rule that satisfies the constraint. If a suitable rule cannot be found, the system falls back to either no mitigation for smaller attacks or broader network throttles for larger ones. |
| `ddosProtection` | string enum | — Values: `ADVANCED`, `ADVANCED_PREVIEW`, `STANDARD`. |

### `SecurityPolicyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<SecurityPolicy>` (definitions by version: [`SecurityPolicy` (v1)](#securitypolicy), [`SecurityPolicy` (preview)](#securitypolicy-preview), [`SecurityPolicy` (beta)](#securitypolicy-beta)) | A list of SecurityPolicy resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#securityPolicyList for listsof securityPolicies |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SecurityPolicyList` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<SecurityPolicy>` (definition for this version: [`SecurityPolicy` (alpha)](#securitypolicy-alpha)) | A list of SecurityPolicy resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#securityPolicyList for listsof securityPolicies |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SecurityPolicyParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `SecurityPolicyRecaptchaOptionsConfig` fields

| Field | Type | Description |
|---|---|---|
| `redirectSiteKey` | string | An optional field to supply a reCAPTCHA site key to be used for all the rules using the redirect action with the type of GOOGLE_RECAPTCHA under the security policy. The specified site key needs to be created from the reCAPTCHA API. The user is responsible for the validity of the specified site key. If not specified, a Google-managed site key is used. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |

### `SecurityPolicyReference` fields

| Field | Type | Description |
|---|---|---|
| `securityPolicy` | string | — |

### `SecurityPolicyRule` fields

| Field | Type | Description |
|---|---|---|
| `action` | string | The Action to perform when the rule is matched. The following are the valid actions: - allow: allow access to target. - deny(STATUS): deny access to target, returns the HTTP response code specified. Valid values for `STATUS` are 403, 404, and 502. - rate_based_ban: limit client traffic to the configured threshold and ban the client if the traffic exceeds the threshold. Configure parameters for this action in RateLimitOptions. Requires rate_limit_options to be set. - redirect: redirect to a different target. This can either be an internal reCAPTCHA redirect, or an external URL-based redirect via a 302 response. Parameters for this action can be configured via redirectOptions. This action is only supported in Global Security Policies of type CLOUD_ARMOR. - throttle: limit client traffic to the configured threshold. Configure parameters for this action in rateLimitOptions. Requires rate_limit_options to be set for this. - fairshare (preview only): when traffic reaches the threshold limit, requests from the clients matching this rule begin to be rate-limited using the Fair Share algorithm. This action is only allowed in security policies of type `CLOUD_ARMOR_INTERNAL_SERVICE`. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `headerAction` | SecurityPolicyRuleHttpHeaderAction | Optional, additional actions that are performed on headers. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#securityPolicyRule for security policy rules |
| `match` | SecurityPolicyRuleMatcher (definition for this version: [`SecurityPolicyRuleMatcher` (v1, preview)](#securitypolicyrulematcher)) | A match condition that incoming traffic is evaluated against. If it evaluates to true, the corresponding 'action' is enforced. |
| `networkMatch` | SecurityPolicyRuleNetworkMatcher | A match condition that incoming packets are evaluated against for CLOUD_ARMOR_NETWORK security policies. If it matches, the corresponding 'action' is enforced. The match criteria for a rule consists of built-in match fields (like 'srcIpRanges') and potentially multiple user-defined match fields ('userDefinedFields'). Field values may be extracted directly from the packet or derived from it (e.g. 'srcRegionCodes'). Some fields may not be present in every packet (e.g. 'srcPorts'). A user-defined field is only present if the base header is found in the packet and the entire field is in bounds. Each match field may specify which values can match it, listing one or more ranges, prefixes, or exact values that are considered a match for the field. A field value must be present in order to match a specified match field. If no match values are specified for a match field, then any field value is considered to match it, and it's not required to be present. For strings specifying '\*' is also equivalent to match all. For a packet to match a rule, all specified match fields must match the corresponding field values derived from the packet. Example: networkMatch: srcIpRanges: - "192.0.2.0/24" - "198.51.100.0/24" userDefinedFields: - name: "ipv4_fragment_offset" values: - "1-0x1fff" The above match condition matches packets with a source IP in 192.0.2.0/24 or 198.51.100.0/24 and a user-defined field named "ipv4_fragment_offset" with a value between 1 and 0x1fff inclusive. |
| `preconfiguredWafConfig` | SecurityPolicyRulePreconfiguredWafConfig | Preconfigured WAF configuration to be applied for the rule. If the rule does not evaluate preconfigured WAF rules, i.e., if evaluatePreconfiguredWaf() is not used, this field will have no effect. |
| `preview` | boolean | If set to true, the specified action is not enforced. |
| `priority` | integer (int32) | An integer indicating the priority of a rule in the list. The priority must be a positive value between 0 and 2147483647. Rules are evaluated from highest to lowest priority where 0 is the highest priority and 2147483647 is the lowest priority. |
| `rateLimitOptions` | SecurityPolicyRuleRateLimitOptions (definition for this version: [`SecurityPolicyRuleRateLimitOptions` (v1, preview)](#securitypolicyruleratelimitoptions)) | Must be specified if the action is "rate_based_ban" or "throttle" or "fairshare". Cannot be specified for any other actions. |
| `redirectOptions` | SecurityPolicyRuleRedirectOptions | Parameters defining the redirect action. Cannot be specified for any other actions. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |

### `SecurityPolicyRule` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `action` | string | The Action to perform when the rule is matched. The following are the valid actions: - allow: allow access to target. - deny(STATUS): deny access to target, returns the HTTP response code specified. Valid values for `STATUS` are 403, 404, and 502. - rate_based_ban: limit client traffic to the configured threshold and ban the client if the traffic exceeds the threshold. Configure parameters for this action in RateLimitOptions. Requires rate_limit_options to be set. - redirect: redirect to a different target. This can either be an internal reCAPTCHA redirect, or an external URL-based redirect via a 302 response. Parameters for this action can be configured via redirectOptions. This action is only supported in Global Security Policies of type CLOUD_ARMOR. - throttle: limit client traffic to the configured threshold. Configure parameters for this action in rateLimitOptions. Requires rate_limit_options to be set for this. - fairshare (preview only): when traffic reaches the threshold limit, requests from the clients matching this rule begin to be rate-limited using the Fair Share algorithm. This action is only allowed in security policies of type `CLOUD_ARMOR_INTERNAL_SERVICE`. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `direction` | string enum | The direction in which this rule applies. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `EGRESS`, `INGRESS`. |
| `enableLogging` | boolean | Denotes whether to enable logging for a particular rule. If logging is enabled, logs will be exported to the configured export destination in Stackdriver. Logs may be exported to BigQuery or Pub/Sub. Note: you cannot enable logging on "goto_next" rules. This field may only be specified when the versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `headerAction` | SecurityPolicyRuleHttpHeaderAction | Optional, additional actions that are performed on headers. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#securityPolicyRule for security policy rules |
| `match` | SecurityPolicyRuleMatcher (definition for this version: [`SecurityPolicyRuleMatcher` (beta, alpha)](#securitypolicyrulematcher-beta)) | A match condition that incoming traffic is evaluated against. If it evaluates to true, the corresponding 'action' is enforced. |
| `networkMatch` | SecurityPolicyRuleNetworkMatcher | A match condition that incoming packets are evaluated against for CLOUD_ARMOR_NETWORK security policies. If it matches, the corresponding 'action' is enforced. The match criteria for a rule consists of built-in match fields (like 'srcIpRanges') and potentially multiple user-defined match fields ('userDefinedFields'). Field values may be extracted directly from the packet or derived from it (e.g. 'srcRegionCodes'). Some fields may not be present in every packet (e.g. 'srcPorts'). A user-defined field is only present if the base header is found in the packet and the entire field is in bounds. Each match field may specify which values can match it, listing one or more ranges, prefixes, or exact values that are considered a match for the field. A field value must be present in order to match a specified match field. If no match values are specified for a match field, then any field value is considered to match it, and it's not required to be present. For strings specifying '\*' is also equivalent to match all. For a packet to match a rule, all specified match fields must match the corresponding field values derived from the packet. Example: networkMatch: srcIpRanges: - "192.0.2.0/24" - "198.51.100.0/24" userDefinedFields: - name: "ipv4_fragment_offset" values: - "1-0x1fff" The above match condition matches packets with a source IP in 192.0.2.0/24 or 198.51.100.0/24 and a user-defined field named "ipv4_fragment_offset" with a value between 1 and 0x1fff inclusive. |
| `preconfiguredWafConfig` | SecurityPolicyRulePreconfiguredWafConfig | Preconfigured WAF configuration to be applied for the rule. If the rule does not evaluate preconfigured WAF rules, i.e., if evaluatePreconfiguredWaf() is not used, this field will have no effect. |
| `preview` | boolean | If set to true, the specified action is not enforced. |
| `priority` | integer (int32) | An integer indicating the priority of a rule in the list. The priority must be a positive value between 0 and 2147483647. Rules are evaluated from highest to lowest priority where 0 is the highest priority and 2147483647 is the lowest priority. |
| `rateLimitOptions` | SecurityPolicyRuleRateLimitOptions (definition for this version: [`SecurityPolicyRuleRateLimitOptions` (alpha)](#securitypolicyruleratelimitoptions-alpha)) | Must be specified if the action is "rate_based_ban" or "throttle" or "fairshare". Cannot be specified for any other actions. |
| `redirectOptions` | SecurityPolicyRuleRedirectOptions | Parameters defining the redirect action. Cannot be specified for any other actions. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `redirectTarget` | string | This must be specified for redirect actions. Cannot be specified for any other actions. |
| `ruleManagedProtectionTier` | string enum | Output only. \[Output Only\] The minimum Cloud Armor subscription required for this rule. \[Deprecated\] Use requiredManagedProtectionTiers instead. Values: `CAMP_PLUS_ANNUAL`, `CAMP_PLUS_PAYGO`, `CA_STANDARD`. |
| `ruleNumber` | string (int64) | Identifier for the rule. This is only unique within the given security policy. This can only be set during rule creation, if rule number is not specified it will be generated by the server. |
| `ruleTupleCount` | integer (int32) | Output only. \[Output Only\] Calculation of the complexity of a single firewall security policy rule. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `targetResources` | `array<string>` | A list of network resource URLs to which this rule applies. This field allows you to control which network's VMs get this rule. If this field is left blank, all VMs within the organization will receive the rule. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `targetServiceAccounts` | `array<string>` | A list of service accounts indicating the sets of instances that are applied with this rule. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `SecurityPolicyRule` (beta) fields

| Field | Type | Description |
|---|---|---|
| `action` | string | The Action to perform when the rule is matched. The following are the valid actions: - allow: allow access to target. - deny(STATUS): deny access to target, returns the HTTP response code specified. Valid values for `STATUS` are 403, 404, and 502. - rate_based_ban: limit client traffic to the configured threshold and ban the client if the traffic exceeds the threshold. Configure parameters for this action in RateLimitOptions. Requires rate_limit_options to be set. - redirect: redirect to a different target. This can either be an internal reCAPTCHA redirect, or an external URL-based redirect via a 302 response. Parameters for this action can be configured via redirectOptions. This action is only supported in Global Security Policies of type CLOUD_ARMOR. - throttle: limit client traffic to the configured threshold. Configure parameters for this action in rateLimitOptions. Requires rate_limit_options to be set for this. - fairshare (preview only): when traffic reaches the threshold limit, requests from the clients matching this rule begin to be rate-limited using the Fair Share algorithm. This action is only allowed in security policies of type `CLOUD_ARMOR_INTERNAL_SERVICE`. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `direction` | string enum | The direction in which this rule applies. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `EGRESS`, `INGRESS`. |
| `enableLogging` | boolean | Denotes whether to enable logging for a particular rule. If logging is enabled, logs will be exported to the configured export destination in Stackdriver. Logs may be exported to BigQuery or Pub/Sub. Note: you cannot enable logging on "goto_next" rules. This field may only be specified when the versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `headerAction` | SecurityPolicyRuleHttpHeaderAction | Optional, additional actions that are performed on headers. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#securityPolicyRule for security policy rules |
| `match` | SecurityPolicyRuleMatcher (definition for this version: [`SecurityPolicyRuleMatcher` (beta, alpha)](#securitypolicyrulematcher-beta)) | A match condition that incoming traffic is evaluated against. If it evaluates to true, the corresponding 'action' is enforced. |
| `networkMatch` | SecurityPolicyRuleNetworkMatcher | A match condition that incoming packets are evaluated against for CLOUD_ARMOR_NETWORK security policies. If it matches, the corresponding 'action' is enforced. The match criteria for a rule consists of built-in match fields (like 'srcIpRanges') and potentially multiple user-defined match fields ('userDefinedFields'). Field values may be extracted directly from the packet or derived from it (e.g. 'srcRegionCodes'). Some fields may not be present in every packet (e.g. 'srcPorts'). A user-defined field is only present if the base header is found in the packet and the entire field is in bounds. Each match field may specify which values can match it, listing one or more ranges, prefixes, or exact values that are considered a match for the field. A field value must be present in order to match a specified match field. If no match values are specified for a match field, then any field value is considered to match it, and it's not required to be present. For strings specifying '\*' is also equivalent to match all. For a packet to match a rule, all specified match fields must match the corresponding field values derived from the packet. Example: networkMatch: srcIpRanges: - "192.0.2.0/24" - "198.51.100.0/24" userDefinedFields: - name: "ipv4_fragment_offset" values: - "1-0x1fff" The above match condition matches packets with a source IP in 192.0.2.0/24 or 198.51.100.0/24 and a user-defined field named "ipv4_fragment_offset" with a value between 1 and 0x1fff inclusive. |
| `preconfiguredWafConfig` | SecurityPolicyRulePreconfiguredWafConfig | Preconfigured WAF configuration to be applied for the rule. If the rule does not evaluate preconfigured WAF rules, i.e., if evaluatePreconfiguredWaf() is not used, this field will have no effect. |
| `preview` | boolean | If set to true, the specified action is not enforced. |
| `priority` | integer (int32) | An integer indicating the priority of a rule in the list. The priority must be a positive value between 0 and 2147483647. Rules are evaluated from highest to lowest priority where 0 is the highest priority and 2147483647 is the lowest priority. |
| `rateLimitOptions` | SecurityPolicyRuleRateLimitOptions (definition for this version: [`SecurityPolicyRuleRateLimitOptions` (beta)](#securitypolicyruleratelimitoptions-beta)) | Must be specified if the action is "rate_based_ban" or "throttle" or "fairshare". Cannot be specified for any other actions. |
| `redirectOptions` | SecurityPolicyRuleRedirectOptions | Parameters defining the redirect action. Cannot be specified for any other actions. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `ruleNumber` | string (int64) | Identifier for the rule. This is only unique within the given security policy. This can only be set during rule creation, if rule number is not specified it will be generated by the server. |
| `ruleTupleCount` | integer (int32) | Output only. \[Output Only\] Calculation of the complexity of a single firewall security policy rule. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `targetResources` | `array<string>` | A list of network resource URLs to which this rule applies. This field allows you to control which network's VMs get this rule. If this field is left blank, all VMs within the organization will receive the rule. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `targetServiceAccounts` | `array<string>` | A list of service accounts indicating the sets of instances that are applied with this rule. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `SecurityPolicyRuleHttpHeaderAction` fields

| Field | Type | Description |
|---|---|---|
| `requestHeadersToAdds` | `array<SecurityPolicyRuleHttpHeaderActionHttpHeaderOption>` | The list of request headers to add or overwrite if they're already present. |

### `SecurityPolicyRuleHttpHeaderActionHttpHeaderOption` fields

| Field | Type | Description |
|---|---|---|
| `headerName` | string | The name of the header to set. |
| `headerValue` | string | The value to set the named header to. |

### `SecurityPolicyRuleMatcher` fields

| Field | Type | Description |
|---|---|---|
| `config` | SecurityPolicyRuleMatcherConfig (definition for this version: [`SecurityPolicyRuleMatcherConfig` (v1, preview)](#securitypolicyrulematcherconfig)) | The configuration options available when specifying versioned_expr. This field must be specified if versioned_expr is specified and cannot be specified if versioned_expr is not specified. |
| `expr` | Expr | User defined CEVAL expression. A CEVAL expression is used to specify match criteria such as origin.ip, source.region_code and contents in the request header. Expressions containing `evaluateThreatIntelligence` require a Cloud Armor Enterprise subscription and are not supported in Edge Policies nor in Regional Policies. Expressions containing `evaluatePreconfiguredExpr('sourceiplist-*')` require a Cloud Armor Enterprise subscription and are only supported in Global Security Policies. |
| `exprOptions` | SecurityPolicyRuleMatcherExprOptions | The configuration options available when specifying a user defined CEVAL expression (i.e., 'expr'). |
| `versionedExpr` | string enum | Preconfigured versioned expression. If this field is specified, config must also be specified. Available preconfigured expressions along with their requirements are: SRC_IPS_V1 - must specify the corresponding src_ip_range field in config. Values: `SRC_IPS_V1`. |

### `SecurityPolicyRuleMatcher` (beta) fields

| Field | Type | Description |
|---|---|---|
| `config` | SecurityPolicyRuleMatcherConfig (definitions by version: [`SecurityPolicyRuleMatcherConfig` (beta)](#securitypolicyrulematcherconfig-beta), [`SecurityPolicyRuleMatcherConfig` (alpha)](#securitypolicyrulematcherconfig-alpha)) | The configuration options available when specifying versioned_expr. This field must be specified if versioned_expr is specified and cannot be specified if versioned_expr is not specified. |
| `expr` | Expr | User defined CEVAL expression. A CEVAL expression is used to specify match criteria such as origin.ip, source.region_code and contents in the request header. Expressions containing `evaluateThreatIntelligence` require a Cloud Armor Enterprise subscription and are not supported in Edge Policies nor in Regional Policies. Expressions containing `evaluatePreconfiguredExpr('sourceiplist-*')` require a Cloud Armor Enterprise subscription and are only supported in Global Security Policies. |
| `exprOptions` | SecurityPolicyRuleMatcherExprOptions | The configuration options available when specifying a user defined CEVAL expression (i.e., 'expr'). |
| `versionedExpr` | string enum | Preconfigured versioned expression. If this field is specified, config must also be specified. Available preconfigured expressions along with their requirements are: SRC_IPS_V1 - must specify the corresponding src_ip_range field in config. Values: `FIREWALL`, `SRC_IPS_V1`. |

### `SecurityPolicyRuleMatcherConfig` fields

| Field | Type | Description |
|---|---|---|
| `srcIpRanges` | `array<string>` | CIDR IP address range. Maximum number of src_ip_ranges allowed is 10. |

### `SecurityPolicyRuleMatcherConfig` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `destIpRanges` | `array<string>` | CIDR IP address range. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `destPorts` | `array<SecurityPolicyRuleMatcherConfigDestinationPort>` | Pairs of IP protocols and ports that the rule should match. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `layer4Configs` | `array<SecurityPolicyRuleMatcherConfigLayer4Config>` | Pairs of IP protocols and ports that the rule should match. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `srcIpRanges` | `array<string>` | CIDR IP address range. Maximum number of src_ip_ranges allowed is 10. |

### `SecurityPolicyRuleMatcherConfig` (beta) fields

| Field | Type | Description |
|---|---|---|
| `destIpRanges` | `array<string>` | CIDR IP address range. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `layer4Configs` | `array<SecurityPolicyRuleMatcherConfigLayer4Config>` | Pairs of IP protocols and ports that the rule should match. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `srcIpRanges` | `array<string>` | CIDR IP address range. Maximum number of src_ip_ranges allowed is 10. |

### `SecurityPolicyRuleMatcherConfigDestinationPort` fields

| Field | Type | Description |
|---|---|---|
| `ipProtocol` | string | The IP protocol to which this rule applies. The protocol type is required when creating a firewall rule. This value can either be one of the following well known protocol strings (tcp,udp, icmp, esp,ah, ipip, sctp), or the IP protocol number. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `ports` | `array<string>` | An optional list of ports to which this rule applies. This field is only applicable for UDP or TCP protocol. Each entry must be either an integer or a range. If not specified, this rule applies to connections through any port. Example inputs include: \["22"\],\["80","443"\], and \["12345-12349"\]. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `SecurityPolicyRuleMatcherConfigLayer4Config` fields

| Field | Type | Description |
|---|---|---|
| `ipProtocol` | string | The IP protocol to which this rule applies. The protocol type is required when creating a firewall rule. This value can either be one of the following well known protocol strings (tcp,udp, icmp, esp,ah, ipip, sctp), or the IP protocol number. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `ports` | `array<string>` | An optional list of ports to which this rule applies. This field is only applicable for UDP or TCP protocol. Each entry must be either an integer or a range. If not specified, this rule applies to connections through any port. Example inputs include: \["22"\],\["80","443"\], and \["12345-12349"\]. This field may only be specified when versioned_expr is set to FIREWALL. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `SecurityPolicyRuleMatcherExprOptions` fields

| Field | Type | Description |
|---|---|---|
| `recaptchaOptions` | SecurityPolicyRuleMatcherExprOptionsRecaptchaOptions | reCAPTCHA configuration options to be applied for the rule. If the rule does not evaluate reCAPTCHA tokens, this field has no effect. |

### `SecurityPolicyRuleMatcherExprOptionsRecaptchaOptions` fields

| Field | Type | Description |
|---|---|---|
| `actionTokenSiteKeys` | `array<string>` | A list of site keys to be used during the validation of reCAPTCHA action-tokens. The provided site keys need to be created from reCAPTCHA API under the same project where the security policy is created. |
| `sessionTokenSiteKeys` | `array<string>` | A list of site keys to be used during the validation of reCAPTCHA session-tokens. The provided site keys need to be created from reCAPTCHA API under the same project where the security policy is created. |

### `SecurityPolicyRuleNetworkMatcher` fields

| Field | Type | Description |
|---|---|---|
| `destIpRanges` | `array<string>` | Destination IPv4/IPv6 addresses or CIDR prefixes, in standard text format. |
| `destPorts` | `array<string>` | Destination port numbers for TCP/UDP/SCTP. Each element can be a 16-bit unsigned decimal number (e.g. "80") or range (e.g. "0-1023"). |
| `ipProtocols` | `array<string>` | IPv4 protocol / IPv6 next header (after extension headers). Each element can be an 8-bit unsigned decimal number (e.g. "6"), range (e.g. "253-254"), or one of the following protocol names: "tcp", "udp", "icmp", "esp", "ah", "ipip", or "sctp". |
| `srcAsns` | `array<integer (uint32)>` | BGP Autonomous System Number associated with the source IP address. |
| `srcIpRanges` | `array<string>` | Source IPv4/IPv6 addresses or CIDR prefixes, in standard text format. |
| `srcPorts` | `array<string>` | Source port numbers for TCP/UDP/SCTP. Each element can be a 16-bit unsigned decimal number (e.g. "80") or range (e.g. "0-1023"). |
| `srcRegionCodes` | `array<string>` | Two-letter ISO 3166-1 alpha-2 country code associated with the source IP address. |
| `userDefinedFields` | `array<SecurityPolicyRuleNetworkMatcherUserDefinedFieldMatch>` | User-defined fields. Each element names a defined field and lists the matching values for that field. |

### `SecurityPolicyRuleNetworkMatcherUserDefinedFieldMatch` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the user-defined field, as given in the definition. |
| `values` | `array<string>` | Matching values of the field. Each element can be a 32-bit unsigned decimal or hexadecimal (starting with "0x") number (e.g. "64") or range (e.g. "0x400-0x7ff"). |

### `SecurityPolicyRulePreconfiguredWafConfig` fields

| Field | Type | Description |
|---|---|---|
| `exclusions` | `array<SecurityPolicyRulePreconfiguredWafConfigExclusion>` | A list of exclusions to apply during preconfigured WAF evaluation. |

### `SecurityPolicyRulePreconfiguredWafConfigExclusion` fields

| Field | Type | Description |
|---|---|---|
| `requestBodiesToExclude` | `array<SecurityPolicyRulePreconfiguredWafConfigExclusionFieldParams>` | A list of request body fields to be excluded from inspection during preconfigured WAF evaluation. |
| `requestCookiesToExclude` | `array<SecurityPolicyRulePreconfiguredWafConfigExclusionFieldParams>` | A list of request cookie names whose value will be excluded from inspection during preconfigured WAF evaluation. |
| `requestHeadersToExclude` | `array<SecurityPolicyRulePreconfiguredWafConfigExclusionFieldParams>` | A list of request header names whose value will be excluded from inspection during preconfigured WAF evaluation. |
| `requestQueryParamsToExclude` | `array<SecurityPolicyRulePreconfiguredWafConfigExclusionFieldParams>` | A list of request query parameter names whose value will be excluded from inspection during preconfigured WAF evaluation. Note that the parameter can be in the query string or in the POST body. |
| `requestUrisToExclude` | `array<SecurityPolicyRulePreconfiguredWafConfigExclusionFieldParams>` | A list of request URIs from the request line to be excluded from inspection during preconfigured WAF evaluation. When specifying this field, the query or fragment part should be excluded. |
| `targetRuleIds` | `array<string>` | A list of target rule IDs under the WAF rule set to apply the preconfigured WAF exclusion. If omitted, it refers to all the rule IDs under the WAF rule set. |
| `targetRuleSet` | string | Target WAF rule set to apply the preconfigured WAF exclusion. |

### `SecurityPolicyRulePreconfiguredWafConfigExclusionFieldParams` fields

| Field | Type | Description |
|---|---|---|
| `op` | string enum | The match operator for the field. Values: `CONTAINS`, `ENDS_WITH`, `EQUALS`, `EQUALS_ANY`, `STARTS_WITH`. |
| `val` | string | The value of the field. |

### `SecurityPolicyRuleRateLimitOptions` fields

| Field | Type | Description |
|---|---|---|
| `banDurationSec` | integer (int32) | Can only be specified if the action for the rule is "rate_based_ban". If specified, determines the time (in seconds) the traffic will continue to be banned by the rate limit after the rate falls below the threshold. |
| `banThreshold` | SecurityPolicyRuleRateLimitOptionsThreshold | Can only be specified if the action for the rule is "rate_based_ban". If specified, the key will be banned for the configured 'ban_duration_sec' when the number of requests that exceed the 'rate_limit_threshold' also exceed this 'ban_threshold'. |
| `conformAction` | string | Action to take for requests that are under the configured rate limit threshold. Valid option is "allow" only. |
| `enforceOnKey` | string enum | Determines the key to enforce the rate_limit_threshold on. Possible values are: - ALL: A single rate limit threshold is applied to all the requests matching this rule. This is the default value if "enforceOnKey" is not configured. - IP: The source IP address of the request is the key. Each IP has this limit enforced separately. - HTTP_HEADER: The value of the HTTP header whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the header value. If no such header is present in the request, the key type defaults toALL. - XFF_IP: The first IP address (i.e. the originating client IP address) specified in the list of IPs under X-Forwarded-For HTTP header. If no such header is present or the value is not a valid IP, the key defaults to the source IP address of the request i.e. key type IP. - HTTP_COOKIE: The value of the HTTP cookie whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the cookie value. If no such cookie is present in the request, the key type defaults toALL. - HTTP_PATH: The URL path of the HTTP request. The key value is truncated to the first 128 bytes. - SNI: Server name indication in the TLS session of the HTTPS request. The key value is truncated to the first 128 bytes. The key type defaults to ALL on a HTTP session. - REGION_CODE: The country/region from which the request originates. - TLS_JA3_FINGERPRINT: JA3 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. - USER_IP: The IP address of the originating client, which is resolved based on "userIpRequestHeaders" configured with the security policy. If there is no "userIpRequestHeaders" configuration or an IP address cannot be resolved from it, the key type defaults toIP. - ASN: The autonomous system number of the originating client. If not available, the key type defaults toALL. - TLS_JA4_FINGERPRINT: JA4 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. For "fairshare" action, this value is limited to ALL i.e. a single rate limit threshold is enforced for all the requests matching the rule. Values: `ALL`, `ASN`, `HTTP_COOKIE`, `HTTP_HEADER`, `HTTP_PATH`, `IP`, `REGION_CODE`, `SNI`, `TLS_JA3_FINGERPRINT`, `TLS_JA4_FINGERPRINT`, `USER_IP`, `XFF_IP`. |
| `enforceOnKeyConfigs` | `array<SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig>` (definition for this version: [`SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig` (v1, preview)](#securitypolicyruleratelimitoptionsenforceonkeyconfig)) | If specified, any combination of values of enforce_on_key_type/enforce_on_key_name is treated as the key on which ratelimit threshold/action is enforced. You can specify up to 3 enforce_on_key_configs. If enforce_on_key_configs is specified, enforce_on_key must not be specified. |
| `enforceOnKeyName` | string | Rate limit key name applicable only for the following key types: HTTP_HEADER -- Name of the HTTP header whose value is taken as the key value. HTTP_COOKIE -- Name of the HTTP cookie whose value is taken as the key value. |
| `exceedAction` | string | Action to take for requests that are above the configured rate limit threshold, to either deny with a specified HTTP response code, or redirect to a different endpoint. Valid options are `deny(STATUS)`, where valid values for `STATUS` are 403, 404, 429, and 502, and `redirect`, where the redirect parameters come from `exceedRedirectOptions` below. The `redirect` action is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `exceedRedirectOptions` | SecurityPolicyRuleRedirectOptions | Parameters defining the redirect action that is used as the exceed action. Cannot be specified if the exceed action is not redirect. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `rateLimitThreshold` | SecurityPolicyRuleRateLimitOptionsThreshold | Threshold at which to begin ratelimiting. |

### `SecurityPolicyRuleRateLimitOptions` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `banDurationSec` | integer (int32) | Can only be specified if the action for the rule is "rate_based_ban". If specified, determines the time (in seconds) the traffic will continue to be banned by the rate limit after the rate falls below the threshold. |
| `banThreshold` | SecurityPolicyRuleRateLimitOptionsThreshold | Can only be specified if the action for the rule is "rate_based_ban". If specified, the key will be banned for the configured 'ban_duration_sec' when the number of requests that exceed the 'rate_limit_threshold' also exceed this 'ban_threshold'. |
| `conformAction` | string | Action to take for requests that are under the configured rate limit threshold. Valid option is "allow" only. |
| `enforceOnKey` | string enum | Determines the key to enforce the rate_limit_threshold on. Possible values are: - ALL: A single rate limit threshold is applied to all the requests matching this rule. This is the default value if "enforceOnKey" is not configured. - IP: The source IP address of the request is the key. Each IP has this limit enforced separately. - HTTP_HEADER: The value of the HTTP header whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the header value. If no such header is present in the request, the key type defaults toALL. - XFF_IP: The first IP address (i.e. the originating client IP address) specified in the list of IPs under X-Forwarded-For HTTP header. If no such header is present or the value is not a valid IP, the key defaults to the source IP address of the request i.e. key type IP. - HTTP_COOKIE: The value of the HTTP cookie whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the cookie value. If no such cookie is present in the request, the key type defaults toALL. - HTTP_PATH: The URL path of the HTTP request. The key value is truncated to the first 128 bytes. - SNI: Server name indication in the TLS session of the HTTPS request. The key value is truncated to the first 128 bytes. The key type defaults to ALL on a HTTP session. - REGION_CODE: The country/region from which the request originates. - TLS_JA3_FINGERPRINT: JA3 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. - USER_IP: The IP address of the originating client, which is resolved based on "userIpRequestHeaders" configured with the security policy. If there is no "userIpRequestHeaders" configuration or an IP address cannot be resolved from it, the key type defaults toIP. - ASN: The autonomous system number of the originating client. If not available, the key type defaults toALL. - TLS_JA4_FINGERPRINT: JA4 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. For "fairshare" action, this value is limited to ALL i.e. a single rate limit threshold is enforced for all the requests matching the rule. Values: `ALL`, `ALL_IPS` (deprecated, see Notes), `ASN`, `HTTP_COOKIE`, `HTTP_HEADER`, `HTTP_PATH`, `IP`, `REGION_CODE`, `SNI`, `TLS_JA3_FINGERPRINT`, `TLS_JA4_FINGERPRINT`, `USER_IP`, `XFF_IP`. |
| `enforceOnKeyConfigs` | `array<SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig>` (definition for this version: [`SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig` (beta, alpha)](#securitypolicyruleratelimitoptionsenforceonkeyconfig-beta)) | If specified, any combination of values of enforce_on_key_type/enforce_on_key_name is treated as the key on which ratelimit threshold/action is enforced. You can specify up to 3 enforce_on_key_configs. If enforce_on_key_configs is specified, enforce_on_key must not be specified. |
| `enforceOnKeyName` | string | Rate limit key name applicable only for the following key types: HTTP_HEADER -- Name of the HTTP header whose value is taken as the key value. HTTP_COOKIE -- Name of the HTTP cookie whose value is taken as the key value. |
| `exceedAction` | string | Action to take for requests that are above the configured rate limit threshold, to either deny with a specified HTTP response code, or redirect to a different endpoint. Valid options are `deny(STATUS)`, where valid values for `STATUS` are 403, 404, 429, and 502, and `redirect`, where the redirect parameters come from `exceedRedirectOptions` below. The `redirect` action is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `exceedActionRpcStatus` | SecurityPolicyRuleRateLimitOptionsRpcStatus | Specified gRPC response status for proxyless gRPC requests that are above the configured rate limit threshold |
| `exceedRedirectOptions` | SecurityPolicyRuleRedirectOptions | Parameters defining the redirect action that is used as the exceed action. Cannot be specified if the exceed action is not redirect. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `rateLimitThreshold` | SecurityPolicyRuleRateLimitOptionsThreshold | Threshold at which to begin ratelimiting. |

### `SecurityPolicyRuleRateLimitOptions` (beta) fields

| Field | Type | Description |
|---|---|---|
| `banDurationSec` | integer (int32) | Can only be specified if the action for the rule is "rate_based_ban". If specified, determines the time (in seconds) the traffic will continue to be banned by the rate limit after the rate falls below the threshold. |
| `banThreshold` | SecurityPolicyRuleRateLimitOptionsThreshold | Can only be specified if the action for the rule is "rate_based_ban". If specified, the key will be banned for the configured 'ban_duration_sec' when the number of requests that exceed the 'rate_limit_threshold' also exceed this 'ban_threshold'. |
| `conformAction` | string | Action to take for requests that are under the configured rate limit threshold. Valid option is "allow" only. |
| `enforceOnKey` | string enum | Determines the key to enforce the rate_limit_threshold on. Possible values are: - ALL: A single rate limit threshold is applied to all the requests matching this rule. This is the default value if "enforceOnKey" is not configured. - IP: The source IP address of the request is the key. Each IP has this limit enforced separately. - HTTP_HEADER: The value of the HTTP header whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the header value. If no such header is present in the request, the key type defaults toALL. - XFF_IP: The first IP address (i.e. the originating client IP address) specified in the list of IPs under X-Forwarded-For HTTP header. If no such header is present or the value is not a valid IP, the key defaults to the source IP address of the request i.e. key type IP. - HTTP_COOKIE: The value of the HTTP cookie whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the cookie value. If no such cookie is present in the request, the key type defaults toALL. - HTTP_PATH: The URL path of the HTTP request. The key value is truncated to the first 128 bytes. - SNI: Server name indication in the TLS session of the HTTPS request. The key value is truncated to the first 128 bytes. The key type defaults to ALL on a HTTP session. - REGION_CODE: The country/region from which the request originates. - TLS_JA3_FINGERPRINT: JA3 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. - USER_IP: The IP address of the originating client, which is resolved based on "userIpRequestHeaders" configured with the security policy. If there is no "userIpRequestHeaders" configuration or an IP address cannot be resolved from it, the key type defaults toIP. - ASN: The autonomous system number of the originating client. If not available, the key type defaults toALL. - TLS_JA4_FINGERPRINT: JA4 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. For "fairshare" action, this value is limited to ALL i.e. a single rate limit threshold is enforced for all the requests matching the rule. Values: `ALL`, `ALL_IPS` (deprecated, see Notes), `ASN`, `HTTP_COOKIE`, `HTTP_HEADER`, `HTTP_PATH`, `IP`, `REGION_CODE`, `SNI`, `TLS_JA3_FINGERPRINT`, `TLS_JA4_FINGERPRINT`, `USER_IP`, `XFF_IP`. |
| `enforceOnKeyConfigs` | `array<SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig>` (definition for this version: [`SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig` (beta, alpha)](#securitypolicyruleratelimitoptionsenforceonkeyconfig-beta)) | If specified, any combination of values of enforce_on_key_type/enforce_on_key_name is treated as the key on which ratelimit threshold/action is enforced. You can specify up to 3 enforce_on_key_configs. If enforce_on_key_configs is specified, enforce_on_key must not be specified. |
| `enforceOnKeyName` | string | Rate limit key name applicable only for the following key types: HTTP_HEADER -- Name of the HTTP header whose value is taken as the key value. HTTP_COOKIE -- Name of the HTTP cookie whose value is taken as the key value. |
| `exceedAction` | string | Action to take for requests that are above the configured rate limit threshold, to either deny with a specified HTTP response code, or redirect to a different endpoint. Valid options are `deny(STATUS)`, where valid values for `STATUS` are 403, 404, 429, and 502, and `redirect`, where the redirect parameters come from `exceedRedirectOptions` below. The `redirect` action is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `exceedRedirectOptions` | SecurityPolicyRuleRedirectOptions | Parameters defining the redirect action that is used as the exceed action. Cannot be specified if the exceed action is not redirect. This field is only supported in Global Security Policies of type CLOUD_ARMOR. |
| `rateLimitThreshold` | SecurityPolicyRuleRateLimitOptionsThreshold | Threshold at which to begin ratelimiting. |

### `SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig` fields

| Field | Type | Description |
|---|---|---|
| `enforceOnKeyName` | string | Rate limit key name applicable only for the following key types: HTTP_HEADER -- Name of the HTTP header whose value is taken as the key value. HTTP_COOKIE -- Name of the HTTP cookie whose value is taken as the key value. |
| `enforceOnKeyType` | string enum | Determines the key to enforce the rate_limit_threshold on. Possible values are: - ALL: A single rate limit threshold is applied to all the requests matching this rule. This is the default value if "enforceOnKeyConfigs" is not configured. - IP: The source IP address of the request is the key. Each IP has this limit enforced separately. - HTTP_HEADER: The value of the HTTP header whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the header value. If no such header is present in the request, the key type defaults toALL. - XFF_IP: The first IP address (i.e. the originating client IP address) specified in the list of IPs under X-Forwarded-For HTTP header. If no such header is present or the value is not a valid IP, the key defaults to the source IP address of the request i.e. key type IP. - HTTP_COOKIE: The value of the HTTP cookie whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the cookie value. If no such cookie is present in the request, the key type defaults toALL. - HTTP_PATH: The URL path of the HTTP request. The key value is truncated to the first 128 bytes. - SNI: Server name indication in the TLS session of the HTTPS request. The key value is truncated to the first 128 bytes. The key type defaults to ALL on a HTTP session. - REGION_CODE: The country/region from which the request originates. - TLS_JA3_FINGERPRINT: JA3 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. - USER_IP: The IP address of the originating client, which is resolved based on "userIpRequestHeaders" configured with the security policy. If there is no "userIpRequestHeaders" configuration or an IP address cannot be resolved from it, the key type defaults toIP. - ASN: The autonomous system number of the originating client. If not available, the key type defaults toALL. - TLS_JA4_FINGERPRINT: JA4 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. Values: `ALL`, `ASN`, `HTTP_COOKIE`, `HTTP_HEADER`, `HTTP_PATH`, `IP`, `REGION_CODE`, `SNI`, `TLS_JA3_FINGERPRINT`, `TLS_JA4_FINGERPRINT`, `USER_IP`, `XFF_IP`. |

### `SecurityPolicyRuleRateLimitOptionsEnforceOnKeyConfig` (beta) fields

| Field | Type | Description |
|---|---|---|
| `enforceOnKeyName` | string | Rate limit key name applicable only for the following key types: HTTP_HEADER -- Name of the HTTP header whose value is taken as the key value. HTTP_COOKIE -- Name of the HTTP cookie whose value is taken as the key value. |
| `enforceOnKeyType` | string enum | Determines the key to enforce the rate_limit_threshold on. Possible values are: - ALL: A single rate limit threshold is applied to all the requests matching this rule. This is the default value if "enforceOnKeyConfigs" is not configured. - IP: The source IP address of the request is the key. Each IP has this limit enforced separately. - HTTP_HEADER: The value of the HTTP header whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the header value. If no such header is present in the request, the key type defaults toALL. - XFF_IP: The first IP address (i.e. the originating client IP address) specified in the list of IPs under X-Forwarded-For HTTP header. If no such header is present or the value is not a valid IP, the key defaults to the source IP address of the request i.e. key type IP. - HTTP_COOKIE: The value of the HTTP cookie whose name is configured under "enforceOnKeyName". The key value is truncated to the first 128 bytes of the cookie value. If no such cookie is present in the request, the key type defaults toALL. - HTTP_PATH: The URL path of the HTTP request. The key value is truncated to the first 128 bytes. - SNI: Server name indication in the TLS session of the HTTPS request. The key value is truncated to the first 128 bytes. The key type defaults to ALL on a HTTP session. - REGION_CODE: The country/region from which the request originates. - TLS_JA3_FINGERPRINT: JA3 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. - USER_IP: The IP address of the originating client, which is resolved based on "userIpRequestHeaders" configured with the security policy. If there is no "userIpRequestHeaders" configuration or an IP address cannot be resolved from it, the key type defaults toIP. - ASN: The autonomous system number of the originating client. If not available, the key type defaults toALL. - TLS_JA4_FINGERPRINT: JA4 TLS/SSL fingerprint if the client connects using HTTPS, HTTP/2 or HTTP/3. If not available, the key type defaults to ALL. Values: `ALL`, `ALL_IPS` (deprecated, see Notes), `ASN`, `HTTP_COOKIE`, `HTTP_HEADER`, `HTTP_PATH`, `IP`, `REGION_CODE`, `SNI`, `TLS_JA3_FINGERPRINT`, `TLS_JA4_FINGERPRINT`, `USER_IP`, `XFF_IP`. |

### `SecurityPolicyRuleRateLimitOptionsRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `message` | string | A developer-facing error message, which should be in English. |

### `SecurityPolicyRuleRateLimitOptionsThreshold` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Number of HTTP(S) requests for calculating the threshold. |
| `intervalSec` | integer (int32) | Interval over which the threshold is computed. |

### `SecurityPolicyRuleRedirectOptions` fields

| Field | Type | Description |
|---|---|---|
| `target` | string | Target for the redirect action. This is required if the type is EXTERNAL_302 and cannot be specified for GOOGLE_RECAPTCHA. |
| `type` | string enum | Type of the redirect action. Possible values are: - GOOGLE_RECAPTCHA: redirect to reCAPTCHA for manual challenge assessment. - EXTERNAL_302: redirect to a different URL via a 302 response. Values: `EXTERNAL_302`, `GOOGLE_RECAPTCHA`. |

### `SecurityPolicyUserDefinedField` fields

| Field | Type | Description |
|---|---|---|
| `base` | string enum | The base relative to which 'offset' is measured. Possible values are: - IPV4: Points to the beginning of the IPv4 header. - IPV6: Points to the beginning of the IPv6 header. - TCP: Points to the beginning of the TCP header, skipping over any IPv4 options or IPv6 extension headers. Not present for non-first fragments. - UDP: Points to the beginning of the UDP header, skipping over any IPv4 options or IPv6 extension headers. Not present for non-first fragments. required Values: `IPV4`, `IPV6`, `TCP`, `UDP`. |
| `mask` | string | If specified, apply this mask (bitwise AND) to the field to ignore bits before matching. Encoded as a hexadecimal number (starting with "0x"). The last byte of the field (in network byte order) corresponds to the least significant byte of the mask. |
| `name` | string | The name of this field. Must be unique within the policy. |
| `offset` | integer (int32) | Offset of the first byte of the field (in network byte order) relative to 'base'. |
| `size` | integer (int32) | Size of the field in bytes. Valid values: 1-4. |

### `SecuritySettings` fields

| Field | Type | Description |
|---|---|---|
| `awsV4Authentication` | AWSV4Signature | The configuration needed to generate a signature for access to private storage buckets that support AWS's Signature Version 4 for authentication. Allowed only for INTERNET_IP_PORT and INTERNET_FQDN_PORT NEG backends. |
| `clientTlsPolicy` | string | Optional. A URL referring to a networksecurity.ClientTlsPolicy resource that describes how clients should authenticate with this service's backends. clientTlsPolicy only applies to a globalBackendService with the loadBalancingScheme set to INTERNAL_SELF_MANAGED. If left blank, communications are not encrypted. |
| `subjectAltNames` | `array<string>` | Optional. A list of Subject Alternative Names (SANs) that the client verifies during a mutual TLS handshake with an server/endpoint for thisBackendService. When the server presents its X.509 certificate to the client, the client inspects the certificate'ssubjectAltName field. If the field contains one of the specified values, the communication continues. Otherwise, it fails. This additional check enables the client to verify that the server is authorized to run the requested service. Note that the contents of the server certificate's subjectAltName field are configured by the Public Key Infrastructure which provisions server identities. Only applies to a global BackendService withloadBalancingScheme set to INTERNAL_SELF_MANAGED. Only applies when BackendService has an attachedclientTlsPolicy with clientCertificate (mTLS mode). |

### `SecuritySettings` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `authentication` | string | \[Deprecated\] Use clientTlsPolicy instead. |
| `authenticationPolicy` | AuthenticationPolicy | \[Deprecated\] Authentication policy defines what authentication methods can be accepted on backends, and if authenticated, which method/certificate will set the request principal. request principal. |
| `authorizationConfig` | AuthorizationConfig | \[Deprecated\] Authorization config defines the Role Based Access Control (RBAC) config. Authorization config defines the Role Based Access Control (RBAC) config. |
| `awsV4Authentication` | AWSV4Signature | The configuration needed to generate a signature for access to private storage buckets that support AWS's Signature Version 4 for authentication. Allowed only for INTERNET_IP_PORT and INTERNET_FQDN_PORT NEG backends. |
| `clientTlsPolicy` | string | Optional. A URL referring to a networksecurity.ClientTlsPolicy resource that describes how clients should authenticate with this service's backends. clientTlsPolicy only applies to a globalBackendService with the loadBalancingScheme set to INTERNAL_SELF_MANAGED. If left blank, communications are not encrypted. |
| `clientTlsSettings` | ClientTlsSettings | \[Deprecated\] TLS Settings for the backend service. |
| `subjectAltNames` | `array<string>` | Optional. A list of Subject Alternative Names (SANs) that the client verifies during a mutual TLS handshake with an server/endpoint for thisBackendService. When the server presents its X.509 certificate to the client, the client inspects the certificate'ssubjectAltName field. If the field contains one of the specified values, the communication continues. Otherwise, it fails. This additional check enables the client to verify that the server is authorized to run the requested service. Note that the contents of the server certificate's subjectAltName field are configured by the Public Key Infrastructure which provisions server identities. Only applies to a global BackendService withloadBalancingScheme set to INTERNAL_SELF_MANAGED. Only applies when BackendService has an attachedclientTlsPolicy with clientCertificate (mTLS mode). |

### `SecuritySettings` (beta) fields

| Field | Type | Description |
|---|---|---|
| `authentication` | string | \[Deprecated\] Use clientTlsPolicy instead. |
| `awsV4Authentication` | AWSV4Signature | The configuration needed to generate a signature for access to private storage buckets that support AWS's Signature Version 4 for authentication. Allowed only for INTERNET_IP_PORT and INTERNET_FQDN_PORT NEG backends. |
| `clientTlsPolicy` | string | Optional. A URL referring to a networksecurity.ClientTlsPolicy resource that describes how clients should authenticate with this service's backends. clientTlsPolicy only applies to a globalBackendService with the loadBalancingScheme set to INTERNAL_SELF_MANAGED. If left blank, communications are not encrypted. |
| `subjectAltNames` | `array<string>` | Optional. A list of Subject Alternative Names (SANs) that the client verifies during a mutual TLS handshake with an server/endpoint for thisBackendService. When the server presents its X.509 certificate to the client, the client inspects the certificate'ssubjectAltName field. If the field contains one of the specified values, the communication continues. Otherwise, it fails. This additional check enables the client to verify that the server is authorized to run the requested service. Note that the contents of the server certificate's subjectAltName field are configured by the Public Key Infrastructure which provisions server identities. Only applies to a global BackendService withloadBalancingScheme set to INTERNAL_SELF_MANAGED. Only applies when BackendService has an attachedclientTlsPolicy with clientCertificate (mTLS mode). |

### `SerialPortOutput` fields

| Field | Type | Description |
|---|---|---|
| `contents` | string | \[Output Only\] The contents of the console output. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#serialPortOutput for serial port output. |
| `next` | string (int64) | \[Output Only\] The position of the next byte of content, regardless of whether the content exists, following the output returned in the `contents` property. Use this value in the next request as the start parameter. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `start` | string (int64) | The starting byte position of the output that was returned. This should match the start parameter sent with the request. If the serial console output exceeds the size of the buffer (1 MB), older output is overwritten by newer content. The output start value will indicate the byte position of the output that was returned, which might be different than the `start` value that was specified in the request. |

### `ServerBinding` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | — Values: `RESTART_NODE_ON_ANY_SERVER`, `RESTART_NODE_ON_MINIMAL_SERVERS`, `SERVER_BINDING_TYPE_UNSPECIFIED`. |

### `ServerTlsSettings` fields

| Field | Type | Description |
|---|---|---|
| `proxyTlsContext` | TlsContext | Configures the mechanism to obtain security certificates and identity information. |
| `subjectAltNames` | `array<string>` | A list of alternate names to verify the subject identity in the certificate presented by the client. |
| `tlsMode` | string enum | Indicates whether connections should be secured using TLS. The value of this field determines how TLS is enforced. This field can be set to one of the following: - SIMPLE Secure connections with standard TLS semantics. - MUTUAL Secure connections to the backends using mutual TLS by presenting client certificates for authentication. Values: `INVALID`, `MUTUAL`, `SIMPLE`. |

### `ServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Email address of the service account. |
| `scopes` | `array<string>` | The list of scopes to be made available for this service account. |

### `ServiceAttachment` fields

| Field | Type | Description |
|---|---|---|
| `connectedEndpoints` | `array<ServiceAttachmentConnectedEndpoint>` (definition for this version: [`ServiceAttachmentConnectedEndpoint` (v1, preview, beta)](#serviceattachmentconnectedendpoint)) | Output only. \[Output Only\] An array of connections for all the consumers connected to this service attachment. |
| `connectionPreference` | string enum | The connection preference of service attachment. The value can be set to ACCEPT_AUTOMATIC. An ACCEPT_AUTOMATIC service attachment is one that always accepts the connection from consumer forwarding rules. Values: `ACCEPT_AUTOMATIC`, `ACCEPT_MANUAL`, `CONNECTION_PREFERENCE_UNSPECIFIED`. |
| `consumerAcceptLists` | `array<ServiceAttachmentConsumerProjectLimit>` | Specifies which consumer projects or networks are allowed to connect to the service attachment. Each project or network has a connection limit. A given service attachment can manage connections at either the project or network level. Therefore, both the accept and reject lists for a given service attachment must contain either only projects or only networks or only endpoints. |
| `consumerRejectLists` | `array<string>` | Specifies a list of projects or networks that are not allowed to connect to this service attachment. The project can be specified using its project ID or project number and the network can be specified using its URL. A given service attachment can manage connections at either the project or network level. Therefore, both the reject and accept lists for a given service attachment must contain either only projects or only networks. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `domainNames` | `array<string>` | If specified, the domain name will be used during the integration between the PSC connected endpoints and the Cloud DNS. For example, this is a valid domain name: "p.mycompany.com.". Current max number of domain names supported is 1. |
| `enableProxyProtocol` | boolean | If true, enable the proxy protocol which is for supplying client TCP/IP address data in TCP connections that traverse proxies on their way to destination servers. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a ServiceAttachment. An up-to-date fingerprint must be provided in order to patch/update the ServiceAttachment; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the ServiceAttachment. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#serviceAttachment for service attachments. |
| `metadata` | `map<string, string>` | Metadata of the service attachment. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `natIpsPerEndpoint` | integer (uint32) | The number of NAT IP addresses to be allocated per connected endpoint. If not specified, the default value is 1. |
| `natSubnets` | `array<string>` | An array of URLs where each entry is the URL of a subnet provided by the service producer to use for NAT in this service attachment. |
| `producerForwardingRule` | string | The URL of a forwarding rule with loadBalancingScheme INTERNAL\* that is serving the endpoint identified by this service attachment. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `propagatedConnectionLimit` | integer (uint32) | The maximum number of propagated Private Service Connect connections that can be established to this service attachment from the following resources: - If the connection preference is ACCEPT_MANUAL, the limit applies to each project, network, or endpoint that is listed in the consumer accept list. - If the connection preference is ACCEPT_AUTOMATIC, the limit applies to each project that contains a connected endpoint. If unspecified, the default propagated connection limit is 250. |
| `pscServiceAttachmentId` | Uint128 | Output only. \[Output Only\] An 128-bit global unique ID of the PSC service attachment. |
| `reconcileConnections` | boolean | This flag determines whether a consumer accept/reject list change can reconcile the statuses of existing ACCEPTED or REJECTED PSC endpoints. - If false, connection policy update will only affect existing PENDING PSC endpoints. Existing ACCEPTED/REJECTED endpoints will remain untouched regardless how the connection policy is modified . - If true, update will affect both PENDING and ACCEPTED/REJECTED PSC endpoints. For example, an ACCEPTED PSC endpoint will be moved to REJECTED if its project is added to the reject list. For newly created service attachment, this boolean defaults to false. |
| `region` | string | Output only. \[Output Only\] URL of the region where the service attachment resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `targetService` | string | The URL of a service serving the endpoint identified by this service attachment. |

### `ServiceAttachment` (beta) fields

| Field | Type | Description |
|---|---|---|
| `connectedEndpoints` | `array<ServiceAttachmentConnectedEndpoint>` (definitions by version: [`ServiceAttachmentConnectedEndpoint` (v1, preview, beta)](#serviceattachmentconnectedendpoint), [`ServiceAttachmentConnectedEndpoint` (alpha)](#serviceattachmentconnectedendpoint-alpha)) | Output only. \[Output Only\] An array of connections for all the consumers connected to this service attachment. |
| `connectionPreference` | string enum | The connection preference of service attachment. The value can be set to ACCEPT_AUTOMATIC. An ACCEPT_AUTOMATIC service attachment is one that always accepts the connection from consumer forwarding rules. Values: `ACCEPT_AUTOMATIC`, `ACCEPT_MANUAL`, `CONNECTION_PREFERENCE_UNSPECIFIED`. |
| `consumerAcceptLists` | `array<ServiceAttachmentConsumerProjectLimit>` | Specifies which consumer projects or networks are allowed to connect to the service attachment. Each project or network has a connection limit. A given service attachment can manage connections at either the project or network level. Therefore, both the accept and reject lists for a given service attachment must contain either only projects or only networks or only endpoints. |
| `consumerRejectLists` | `array<string>` | Specifies a list of projects or networks that are not allowed to connect to this service attachment. The project can be specified using its project ID or project number and the network can be specified using its URL. A given service attachment can manage connections at either the project or network level. Therefore, both the reject and accept lists for a given service attachment must contain either only projects or only networks. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `domainNames` | `array<string>` | If specified, the domain name will be used during the integration between the PSC connected endpoints and the Cloud DNS. For example, this is a valid domain name: "p.mycompany.com.". Current max number of domain names supported is 1. |
| `enableProxyProtocol` | boolean | If true, enable the proxy protocol which is for supplying client TCP/IP address data in TCP connections that traverse proxies on their way to destination servers. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a ServiceAttachment. An up-to-date fingerprint must be provided in order to patch/update the ServiceAttachment; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the ServiceAttachment. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#serviceAttachment for service attachments. |
| `metadata` | `map<string, string>` | Metadata of the service attachment. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `natIpsPerEndpoint` | integer (uint32) | The number of NAT IP addresses to be allocated per connected endpoint. If not specified, the default value is 1. |
| `natSubnets` | `array<string>` | An array of URLs where each entry is the URL of a subnet provided by the service producer to use for NAT in this service attachment. |
| `producerForwardingRule` | string | The URL of a forwarding rule with loadBalancingScheme INTERNAL\* that is serving the endpoint identified by this service attachment. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `propagatedConnectionLimit` | integer (uint32) | The maximum number of propagated Private Service Connect connections that can be established to this service attachment from the following resources: - If the connection preference is ACCEPT_MANUAL, the limit applies to each project, network, or endpoint that is listed in the consumer accept list. - If the connection preference is ACCEPT_AUTOMATIC, the limit applies to each project that contains a connected endpoint. If unspecified, the default propagated connection limit is 250. |
| `pscServiceAttachmentId` | Uint128 | Output only. \[Output Only\] An 128-bit global unique ID of the PSC service attachment. |
| `reconcileConnections` | boolean | This flag determines whether a consumer accept/reject list change can reconcile the statuses of existing ACCEPTED or REJECTED PSC endpoints. - If false, connection policy update will only affect existing PENDING PSC endpoints. Existing ACCEPTED/REJECTED endpoints will remain untouched regardless how the connection policy is modified . - If true, update will affect both PENDING and ACCEPTED/REJECTED PSC endpoints. For example, an ACCEPTED PSC endpoint will be moved to REJECTED if its project is added to the reject list. For newly created service attachment, this boolean defaults to false. |
| `region` | string | Output only. \[Output Only\] URL of the region where the service attachment resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `targetService` | string | The URL of a service serving the endpoint identified by this service attachment. |
| `tunnelingConfig` | ServiceAttachmentTunnelingConfig | When a tunneling config is set on this service attachment it will encapsulate traffic between consumer and producer. When tunneling is enabled: - nat_subnets must be unset - enable_proxy_protocol must be false - producer_forwarding_rule must be a L4 ILB. - |

### `ServiceAttachment` (preview) fields

| Field | Type | Description |
|---|---|---|
| `connectedEndpoints` | `array<ServiceAttachmentConnectedEndpoint>` (definition for this version: [`ServiceAttachmentConnectedEndpoint` (v1, preview, beta)](#serviceattachmentconnectedendpoint)) | Output only. \[Output Only\] An array of connections for all the consumers connected to this service attachment. |
| `connectionPreference` | string enum | The connection preference of service attachment. The value can be set to ACCEPT_AUTOMATIC. An ACCEPT_AUTOMATIC service attachment is one that always accepts the connection from consumer forwarding rules. Values: `ACCEPT_AUTOMATIC`, `ACCEPT_MANUAL`, `CONNECTION_PREFERENCE_UNSPECIFIED`. |
| `consumerAcceptLists` | `array<ServiceAttachmentConsumerProjectLimit>` | Specifies which consumer projects or networks are allowed to connect to the service attachment. Each project or network has a connection limit. A given service attachment can manage connections at either the project or network level. Therefore, both the accept and reject lists for a given service attachment must contain either only projects or only networks or only endpoints. |
| `consumerRejectLists` | `array<string>` | Specifies a list of projects or networks that are not allowed to connect to this service attachment. The project can be specified using its project ID or project number and the network can be specified using its URL. A given service attachment can manage connections at either the project or network level. Therefore, both the reject and accept lists for a given service attachment must contain either only projects or only networks. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `domainNames` | `array<string>` | If specified, the domain name will be used during the integration between the PSC connected endpoints and the Cloud DNS. For example, this is a valid domain name: "p.mycompany.com.". Current max number of domain names supported is 1. |
| `enableProxyProtocol` | boolean | If true, enable the proxy protocol which is for supplying client TCP/IP address data in TCP connections that traverse proxies on their way to destination servers. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a ServiceAttachment. An up-to-date fingerprint must be provided in order to patch/update the ServiceAttachment; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the ServiceAttachment. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#serviceAttachment for service attachments. |
| `metadata` | `map<string, string>` | Metadata of the service attachment. |
| `mode` | string enum | Optional. The connection mode of the service attachment. Values: `DIRECT`, `MODE_UNSPECIFIED`, `NAT`. `MODE_UNSPECIFIED` defaults to `NAT`. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `natIpsPerEndpoint` | integer (uint32) | The number of NAT IP addresses to be allocated per connected endpoint. If not specified, the default value is 1. |
| `natSubnets` | `array<string>` | An array of URLs where each entry is the URL of a subnet provided by the service producer to use for NAT in this service attachment. |
| `producerForwardingRule` | string | The URL of a forwarding rule with loadBalancingScheme INTERNAL\* that is serving the endpoint identified by this service attachment. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `propagatedConnectionLimit` | integer (uint32) | The maximum number of propagated Private Service Connect connections that can be established to this service attachment from the following resources: - If the connection preference is ACCEPT_MANUAL, the limit applies to each project, network, or endpoint that is listed in the consumer accept list. - If the connection preference is ACCEPT_AUTOMATIC, the limit applies to each project that contains a connected endpoint. If unspecified, the default propagated connection limit is 250. |
| `pscServiceAttachmentId` | Uint128 | Output only. \[Output Only\] An 128-bit global unique ID of the PSC service attachment. |
| `reconcileConnections` | boolean | This flag determines whether a consumer accept/reject list change can reconcile the statuses of existing ACCEPTED or REJECTED PSC endpoints. - If false, connection policy update will only affect existing PENDING PSC endpoints. Existing ACCEPTED/REJECTED endpoints will remain untouched regardless how the connection policy is modified . - If true, update will affect both PENDING and ACCEPTED/REJECTED PSC endpoints. For example, an ACCEPTED PSC endpoint will be moved to REJECTED if its project is added to the reject list. For newly created service attachment, this boolean defaults to false. |
| `region` | string | Output only. \[Output Only\] URL of the region where the service attachment resides. This field applies only to the region resource. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `targetService` | string | The URL of a service serving the endpoint identified by this service attachment. |

### `ServiceAttachmentAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, ServiceAttachmentsScopedList>` | A list of ServiceAttachmentsScopedList resources. |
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

### `ServiceAttachmentConnectedEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `consumerNetwork` | string | The url of the consumer network. |
| `endpoint` | string | The url of a connected endpoint. |
| `endpointWithId` | string | The url of a connected endpoint with resource id. |
| `natIps` | `array<string>` | NAT IPs of the connected PSC endpoint and those of other endpoints propagated from it. |
| `propagatedConnectionCount` | integer (uint32) | The number of consumer Network Connectivity Center spokes that the connected Private Service Connect endpoint has propagated to. |
| `pscConnectionId` | string (uint64) | The PSC connection id of the connected endpoint. |
| `status` | string enum | The status of a connected endpoint to this service attachment. Values: `ACCEPTED`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `STATUS_UNSPECIFIED`. |

### `ServiceAttachmentConnectedEndpoint` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `consumerNetwork` | string | The url of the consumer network. |
| `endpoint` | string | The url of a connected endpoint. |
| `endpointWithId` | string | The url of a connected endpoint with resource id. |
| `natIps` | `array<string>` | NAT IPs of the connected PSC endpoint and those of other endpoints propagated from it. |
| `propagatedConnectionCount` | integer (uint32) | The number of consumer Network Connectivity Center spokes that the connected Private Service Connect endpoint has propagated to. |
| `pscConnectionId` | string (uint64) | The PSC connection id of the connected endpoint. |
| `status` | string enum | The status of a connected endpoint to this service attachment. Values: `ACCEPTED`, `ACCEPTED_LIMITED_CAPACITY`, `CLOSED`, `NEEDS_ATTENTION`, `PENDING`, `REJECTED`, `STATUS_UNSPECIFIED`. |

### `ServiceAttachmentConsumerProjectLimit` fields

| Field | Type | Description |
|---|---|---|
| `connectionLimit` | integer (uint32) | The value of the limit to set. For endpoint_url, the limit should be no more than 1. |
| `endpointUrl` | string | The URL for the PSC endpoint to accept |
| `networkUrl` | string | The network URL for the network to set the limit for. |
| `projectIdOrNum` | string | The project id or number for the project to set the limit for. |

### `ServiceAttachmentList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<ServiceAttachment>` (definitions by version: [`ServiceAttachment` (v1)](#serviceattachment), [`ServiceAttachment` (preview)](#serviceattachment-preview), [`ServiceAttachment` (beta, alpha)](#serviceattachment-beta)) | A list of ServiceAttachment resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#serviceAttachment for service attachments. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ServiceAttachmentTunnelingConfig` fields

| Field | Type | Description |
|---|---|---|
| `encapsulationProfile` | string enum | Specify the encapsulation protocol and what metadata to include in incoming encapsulated packet headers. Values: `GENEVE_SECURITY_V1`, `UNSPECIFIED_ENCAPSULATION_PROFILE`. |
| `routingMode` | string enum | How this Service Attachment will treat traffic sent to the tunnel_ip, destined for the consumer network. Values: `PACKET_INJECTION`, `STANDARD_ROUTING`, `UNSPECIFIED_ROUTING_MODE`. |

### `ServiceAttachmentsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `serviceAttachments` | `array<ServiceAttachment>` (definitions by version: [`ServiceAttachment` (v1)](#serviceattachment), [`ServiceAttachment` (preview)](#serviceattachment-preview), [`ServiceAttachment` (beta, alpha)](#serviceattachment-beta)) | A list of ServiceAttachments contained in this scope. |
| `warning` | object | Informational warning which replaces the list of service attachments when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ServiceIntegrationSpec` fields

| Field | Type | Description |
|---|---|---|
| `backupDr` | ServiceIntegrationSpecBackupDRSpec | — |

### `ServiceIntegrationSpecBackupDRSpec` fields

| Field | Type | Description |
|---|---|---|
| `plan` | string | The BackupPlan resource to attach to the instance. Specified as a resource reference in instances, and regional instance templates, and as just the plan name in global instance templates |

### `SetCommonInstanceMetadataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `clientOperationId` | string | \[Output Only\] The client operation id. |
| `perLocationOperations` | `map<string, SetCommonInstanceMetadataOperationMetadataPerLocationOperationInfo>` | \[Output Only\] Status information per location (location name is key). Example key: zones/us-central1-a |

### `SetCommonInstanceMetadataOperationMetadataPerLocationOperationInfo` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | \[Output Only\] If state is `ABANDONED` or `FAILED`, this field is populated. |
| `state` | string enum | \[Output Only\] Status of the action, which can be one of the following: `PROPAGATING`, `PROPAGATED`, `ABANDONED`, `FAILED`, or `DONE`. Values: `ABANDONED`, `DONE`, `FAILED`, `PROPAGATED`, `PROPAGATING`, `UNSPECIFIED`. |

### `ShareSettings` fields

| Field | Type | Description |
|---|---|---|
| `projectMap` | `map<string, ShareSettingsProjectConfig>` | A map of project id and project config. This is only valid when share_type's value is SPECIFIC_PROJECTS. |
| `shareType` | string enum | Type of sharing for this shared-reservation Values: `LOCAL`, `ORGANIZATION`, `SHARE_TYPE_UNSPECIFIED`, `SPECIFIC_PROJECTS`. |

### `ShareSettings` (beta) fields

| Field | Type | Description |
|---|---|---|
| `folderMap` | `map<string, ShareSettingsFolderConfig>` | A map of folder id and folder config to specify consumer projects for this shared-reservation. This is only valid when share_type's value is DIRECT_PROJECTS_UNDER_SPECIFIC_FOLDERS. Folder id should be a string of number, and without "folders/" prefix. |
| `projectMap` | `map<string, ShareSettingsProjectConfig>` | A map of project id and project config. This is only valid when share_type's value is SPECIFIC_PROJECTS. |
| `projects` | `array<string>` | A List of Project names to specify consumer projects for this shared-reservation. This is only valid when share_type's value is SPECIFIC_PROJECTS. |
| `shareType` | string enum | Type of sharing for this shared-reservation Values: `DIRECT_PROJECTS_UNDER_SPECIFIC_FOLDERS`, `LOCAL`, `ORGANIZATION`, `SHARE_TYPE_UNSPECIFIED`, `SPECIFIC_PROJECTS`. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `SecurityPolicyAdvancedOptionsConfigJsonCustomConfig.contentTypes`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `SavedAttachedDisk` (v1, preview, beta) (the schema; its Discovery description). Replacement or status stated in the description: "DEPRECATED: Please use compute#savedDisk instead."
- Deprecated: `SavedAttachedDisk` (alpha) (the schema; its Discovery description). Replacement or status stated in the description: "DEPRECATED: Please use compute#savedDisk instead."
- Deprecated: `Scheduling.shutdownTimeout` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: please use skipGuestOsShutdown."
- Deprecated: `SdsConfig` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `SecurityPolicy.cloudArmorConfig` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicy.displayName` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicy.ruleTupleCount` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicy.displayName` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicy.ruleTupleCount` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyAssociation.displayName` (v1, preview, beta, alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyCloudArmorConfig.enableMl` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.direction` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.enableLogging` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.ruleManagedProtectionTier` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Use requiredManagedProtectionTiers instead."
- Deprecated: `SecurityPolicyRule.ruleTupleCount` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.targetResources` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.targetServiceAccounts` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.direction` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.enableLogging` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.ruleTupleCount` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.targetResources` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRule.targetServiceAccounts` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfig.destIpRanges` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfig.destPorts` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfig.layer4Configs` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfig.destIpRanges` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfig.layer4Configs` (beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfigDestinationPort.ipProtocol` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfigDestinationPort.ports` (alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfigLayer4Config.ipProtocol` (beta, alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecurityPolicyRuleMatcherConfigLayer4Config.ports` (beta, alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SecuritySettings.authentication` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Use clientTlsPolicy instead."
- Deprecated: `SecuritySettings.authenticationPolicy` (alpha) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SecuritySettings.authorizationConfig` (alpha) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SecuritySettings.clientTlsSettings` (alpha) (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SecuritySettings.authentication` (beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "\[Deprecated\] Use clientTlsPolicy instead."
- Deprecated: `ServiceAttachment.producerForwardingRule` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ServiceAttachment.producerForwardingRule` (beta, alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ServiceAttachment.producerForwardingRule` (preview) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
