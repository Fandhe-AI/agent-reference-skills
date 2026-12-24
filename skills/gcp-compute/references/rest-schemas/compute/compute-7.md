---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 7/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `InterconnectAttachment` (alpha)

- Represents an Interconnect Attachment (VLAN) resource. You can use Interconnect attachments (VLANS) to connect your Virtual Private Cloud networks to your on-premises networks through an Interconnect. For more information, read Creating VLAN Attachments.
- Version: alpha

### `InterconnectAttachmentAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentConfigurationConstraints`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentConfigurationConstraintsBgpPeerASNRange`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroup`

- An interconnect attachment group resource allows customers to create, analyze, and expand highly available deployments.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupAttachment`

- An Attachment in this AttachmentGroup.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupConfigured`

- \[Output Only\] The redundancy this group is configured to support. The way a user queries what SLA their Attachment gets is by looking at this field of the Attachment's AttachmentGroup.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupConfiguredAvailabilitySLA`

- \[Output Only\] Which SLA this group is configured to support, and why this group does or does not meet that SLA's requirements.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupConfiguredAvailabilitySLAIntendedSlaBlockers`

- \[Output Only\] Reasons why configuration.availabilitySLA.sla differs from intent.availabilitySLA. This list is empty if and only if those are the same.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupIntent`

- The user's intent for this AttachmentGroup. This is the only required field besides the name that must be specified on group creation.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupLogicalStructure`

- \[Output Only\] An analysis of the logical layout of Attachments in this group. Every Attachment in the group is shown once in this structure.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupLogicalStructureRegion`

- \[Output Only\] The regions Attachments in this group are in.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupLogicalStructureRegionMetro`

- \[Output Only\] The metros of Attachments in this group in this region.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupLogicalStructureRegionMetroFacility`

- \[Output Only\] The facilities used for this group's Attachments' Interconnects.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupLogicalStructureRegionMetroFacilityZone`

- \[Output Only\] The zones that Attachments in this group are present in, in the given facilities. This is inherited from their Interconnects.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupsCreateMembers`

- Version: alpha

### `InterconnectAttachmentGroupsCreateMembersInterconnectAttachmentInput`

- Parameters used to create an InterconnectAttachment. This is similar to InterconnectAttachment, but the region field used here is not output only and all other output only fields are excluded.
- Version: alpha

### `InterconnectAttachmentGroupsCreateMembersRequest`

- Version: alpha

### `InterconnectAttachmentGroupsGetOperationalStatusResponse`

- Response for the InterconnectAttachmentGroupsGetOperationalStatusResponse.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupsListResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupsOperationalStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentGroupsOperationalStatusAttachmentStatus`

- The status of one Attachment in the group. List order is arbitrary.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentL2Forwarding`

- L2 Interconnect Attachment related configuration.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentL2ForwardingApplianceMapping`

- Two-level VLAN-to-Appliance mapping rule.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentL2ForwardingApplianceMappingInnerVlanToApplianceMapping`

- The inner VLAN-to-Appliance mapping.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentL2ForwardingGeneveHeader`

- GeneveHeader related configurations.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentList`

- Response to the list request, and contains a list of interconnect attachments.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentParams`

- Additional interconnect attachment parameters.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentPartnerMetadata`

- Informational metadata about Partner attachments from Partners to display to customers. These fields are propagated from PARTNER_PROVIDER attachments to their corresponding PARTNER attachments.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentPrivateInfo`

- Information for an interconnect attachment when this belongs to an interconnect of type DEDICATED.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectAttachmentsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectCircuitInfo`

- Describes a single physical circuit between the Customer and Google. CircuitInfo objects are created by Google, so all fields are output only.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectDiagnostics`

- Diagnostics information about the Interconnect connection, which contains detailed and current technical information about Google's side of the connection.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectDiagnosticsARPEntry`

- Describing the ARP neighbor entries seen on this link
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectDiagnosticsLinkLACPStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectDiagnosticsLinkOpticalPower`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectDiagnosticsLinkStatus`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectDiagnosticsMacsecStatus`

- Describes the status of MACsec encryption on the link.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroup`

- An interconnect group resource allows customers to create, analyze, and expand their redundant connections.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupConfigured`

- \[Output Only\] The status of the group as configured. This has the same structure as the operational field reported by the OperationalStatus method, but does not take into account the operational status of each resource.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupConfiguredTopologyCapability`

- \[Output Only\] How reliable this topology is configured to be, and why this group does or does not meet the requirements for the intended capability.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupConfiguredTopologyCapabilityIntendedCapabilityBlockers`

- \[Output Only\] Reasons why configuration.topologyCapability.sla differs from intent.topologyCapability. This list is empty if and only if those are the same.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupIntent`

- The user's intent for this group. This is the only required field besides the name that must be specified on group creation.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupInterconnect`

- An Interconnect in this InterconnectGroup.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupPhysicalStructure`

- \[Output Only\] An analysis of the physical layout of Interconnects in this group. Every Interconnect in the group is shown once in this structure.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupPhysicalStructureMetros`

- \[Output Only\] The metros Interconnects in this group are in.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupPhysicalStructureMetrosFacilities`

- \[Output Only\] The facilities Interconnects in this metro are present in.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupPhysicalStructureMetrosFacilitiesZones`

- \[Output Only\] The zones that Interconnects in this facility are present in.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupsCreateMembers`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupsCreateMembersInterconnectInput`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupsCreateMembersRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupsGetOperationalStatusResponse`

- Response for the InterconnectGroupsGetOperationalStatusResponse.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupsListResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupsOperationalStatus`

- Request to get the status of the interconnect group with extra detail.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectGroupsOperationalStatusInterconnectStatus`

- The status of one Interconnect in the group. The order is arbitrary.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectList`

- Response to the list request, and contains a list of interconnects.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectLocation`

- Represents an Interconnect Attachment (VLAN) Location resource. You can use this resource to find location details about an Interconnect attachment (VLAN). For more information about interconnect attachments, read Creating VLAN Attachments.
- Version: v1 (same fields in preview, beta)

### `InterconnectLocation` (alpha)

- Represents an Interconnect Attachment (VLAN) Location resource. You can use this resource to find location details about an Interconnect attachment (VLAN). For more information about interconnect attachments, read Creating VLAN Attachments.
- Version: alpha

### `InterconnectLocationCrossSiteInterconnectInfo`

- Information about Cross-Site Interconnect wires which may be created between the containing location and another remote location.
- Version: v1 (same fields in preview, beta)

### `InterconnectLocationCrossSiteInterconnectInfo` (alpha)

- Information about Cross-Site Interconnect wires which may be created between the containing location and another remote location.
- Version: alpha

### `InterconnectLocationList`

- Response to the list request, and contains a list of interconnect locations.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectLocationRegionInfo`

- Information about any potential InterconnectAttachments between an Interconnect at a specific InterconnectLocation, and a specific Cloud Region.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectMacsec`

- Configuration information for enabling Media Access Control security (MACsec) on this Cloud Interconnect connection between Google and your on-premises router.
- Version: v1 (same fields in preview)

### `InterconnectMacsec` (beta)

- Configuration information for enabling Media Access Control security (MACsec) on this Cloud Interconnect connection between Google and your on-premises router.
- Version: beta (same fields in alpha)

### `InterconnectMacsecConfig`

- MACsec configuration information for the Interconnect connection. Contains the generated Connectivity Association Key Name (CKN) and the key (CAK) for this Interconnect connection.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectMacsecConfigPreSharedKey`

- Describes a pre-shared key used to setup MACsec in static connectivity association key (CAK) mode.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectMacsecPreSharedKey`

- Describes a pre-shared key used to setup MACsec in static connectivity association key (CAK) mode.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectOutageNotification`

- Description of a planned outage on this Interconnect.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectParams`

- Additional interconnect parameters.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectRemoteLocation`

- Represents a Cross-Cloud Interconnect Remote Location resource. You can use this resource to find remote location details about an Interconnect attachment (VLAN).
- Version: v1 (same fields in preview, beta)

### `InterconnectRemoteLocation` (alpha)

- Represents a Cross-Cloud Interconnect Remote Location resource. You can use this resource to find remote location details about an Interconnect attachment (VLAN).
- Version: alpha

### `InterconnectRemoteLocationConstraints`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectRemoteLocationConstraintsSubnetLengthRange`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectRemoteLocationList`

- Response to the list request, and contains a list of interconnect remote locations.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectRemoteLocationPermittedConnections`

- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectsGetDiagnosticsResponse`

- Response for the InterconnectsGetDiagnosticsRequest.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectsGetMacsecConfigResponse`

- Response for the InterconnectsGetMacsecConfigRequest.
- Version: v1 (same fields in preview, beta, alpha)

### `InterconnectsSetNameRequest`

- Request to rename an interconnect.
- Version: v1 (same fields in preview, beta, alpha)

### `InternalIpAddress`

- Version: alpha

### `InternalIpOwner`

- Version: alpha

### `Interval`

- Represents a time interval, encoded as a Timestamp start (inclusive) and a Timestamp end (exclusive). The start must be less than or equal to the end. When the start equals the end, the interval is empty (matches no time). When both start and end are unspecified, the interval matches any time.
- Version: v1 (same fields in preview, beta, alpha)

### `IpAddressesList`

- Version: alpha

### `IpOwnerList`

- Contains a list of IP owners.
- Version: alpha

### `Jwt`

- \[Deprecated\] JWT configuration for origin authentication. JWT configuration for origin authentication.
- Version: alpha

### `JwtHeader`

- \[Deprecated\] This message specifies a header location to extract JWT token. This message specifies a header location to extract JWT token.
- Version: alpha

### `License`

- Represents a License resource. A License represents billing and aggregate usage data forpublic andmarketplace images. \*Caution\* This resource is intended for use only by third-party partners who are creatingCloud Marketplace images.
- Version: v1 (same fields in preview, beta, alpha)

### `LicenseCode`

- Represents a License Code resource. A License Code is a unique identifier used to represent alicense resource. \*Caution\* This resource is intended for use only by third-party partners who are creatingCloud Marketplace images.
- Version: v1 (same fields in preview, beta, alpha)

### `LicenseCodeLicenseAlias`

- Version: v1 (same fields in preview, beta, alpha)

### `LicenseParams`

- Additional license params.
- Version: v1 (same fields in preview, beta, alpha)

### `LicenseResourceCommitment`

- Commitment for a particular license resource.
- Version: v1 (same fields in preview, beta, alpha)

### `LicenseResourceRequirements`

- Version: v1 (same fields in preview, beta, alpha)

### `LicensesListResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `ListInstantSnapshotGroups`

- Contains a list of InstantSnapshotGroup resources.
- Version: v1 (same fields in preview, beta, alpha)

### `ListSnapshotGroups`

- Contains a list of SnapshotGroup resources.
- Version: beta (same fields in alpha)

### `ListVmExtensionStatesResponse`

- Version: beta (same fields in alpha)

### `ListVmExtensionsResponse`

- Version: preview (same fields in alpha)

### `LocalDisk`

- Version: v1 (same fields in preview, beta, alpha)

### `LocalizedMessage`

- Provides a localized error message that is safe to return to the user which can be attached to an RPC error.
- Version: v1 (same fields in preview, beta, alpha)

### `LocationPolicy`

- Configuration for location policy among multiple possible locations (e.g. preferences for zone selection among zones in a single region).
- Version: v1 (same fields in preview, beta, alpha)

### `LocationPolicyLocation`

- Version: v1 (same fields in preview, beta)

### `LocationPolicyLocation` (alpha)

- Version: alpha

### `LocationPolicyLocationConstraints`

- Per-zone constraints on location policy for this zone.
- Version: v1 (same fields in preview, beta, alpha)

### `LocationPolicyZoneConfiguration`

- Version: v1 (same fields in preview, beta, alpha)

### `MachineImage`

- Represents a machine image resource. A machine image is a Compute Engine resource that stores all the configuration, metadata, permissions, and data from one or more disks required to create a Virtual machine (VM) instance. For more information, seeMachine images.
- Version: v1 (same fields in preview, beta)

### `MachineImage` (alpha)

- Represents a machine image resource. A machine image is a Compute Engine resource that stores all the configuration, metadata, permissions, and data from one or more disks required to create a Virtual machine (VM) instance. For more information, seeMachine images.
- Version: alpha

### `MachineImageList`

- A list of machine images.
- Version: v1 (same fields in preview, beta, alpha)

### `MachineImageParams`

- Machine Image parameters
- Version: v1 (same fields in beta, alpha)

### `MachineImageParams` (preview)

- Machine Image parameters
- Version: preview

### `MachineType`

- Represents a Machine Type resource. You can use specific machine types for your VM instances based on performance and pricing requirements. For more information, readMachine Types.
- Version: v1 (same fields in preview)

### `MachineType` (alpha)

- Represents a Machine Type resource. You can use specific machine types for your VM instances based on performance and pricing requirements. For more information, readMachine Types.
- Version: alpha

### `MachineType` (beta)

- Represents a Machine Type resource. You can use specific machine types for your VM instances based on performance and pricing requirements. For more information, readMachine Types.
- Version: beta

### `MachineTypeAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### Shape of `InterconnectAttachment` (alpha)

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "adminEnabled": "boolean",
  "attachmentGroup": "string",
  "bandwidth": "string enum",
  "candidateCloudRouterIpAddress": "string",
  "candidateCloudRouterIpv6Address": "string",
  "candidateCustomerRouterIpAddress": "string",
  "candidateCustomerRouterIpv6Address": "string",
  "candidateIpv6Subnets": "array<string>",
  "candidateSubnets": "array<string>",
  "cloudRouterIpAddress": "string",
  "cloudRouterIpv6Address": "string",
  "cloudRouterIpv6InterfaceId": "string",
  "configurationConstraints": "InterconnectAttachmentConfigurationConstraints",
  "creationTimestamp": "string",
  "customerRouterIpAddress": "string",
  "customerRouterIpv6Address": "string",
  "customerRouterIpv6InterfaceId": "string",
  "dataplaneVersion": "integer (int32)",
  "description": "string",
  "edgeAvailabilityDomain": "string enum",
  "encryption": "string enum",
  "googleReferenceId": "string",
  "id": "string (uint64)",
  "interconnect": "string",
  "ipsecInternalAddresses": "array<string>",
  "kind": "string",
  "l2Forwarding": "InterconnectAttachmentL2Forwarding",
  "labelFingerprint": "string (byte)",
  "labels": "map<string, string>",
  "mtu": "integer (int32)",
  "multicastEnabled": "boolean",
  "name": "string",
  "operationalStatus": "string enum",
  "pairingKey": "string",
  "params": "InterconnectAttachmentParams",
  "partnerAsn": "string (int64)",
  "partnerMetadata": "InterconnectAttachmentPartnerMetadata",
  "privateInterconnectInfo": "InterconnectAttachmentPrivateInfo",
  "region": "string",
  "remoteService": "string",
  "router": "string",
  "satisfiesPzs": "boolean",
  "selfLink": "string",
  "selfLinkWithId": "string",
  "stackType": "string enum",
  "state": "string enum",
  "subnetLength": "integer (int32)",
  "type": "string enum",
  "vlanTag8021q": "integer (int32)"
}
```

### Example `InterconnectAttachment` value (alpha)

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`googleReferenceId`; see the table and Notes).

```json
{
  "adminEnabled": false,
  "attachmentGroup": "",
  "bandwidth": "BPS_100G",
  "candidateCloudRouterIpAddress": "",
  "candidateCloudRouterIpv6Address": "",
  "candidateCustomerRouterIpAddress": "",
  "candidateCustomerRouterIpv6Address": "",
  "candidateIpv6Subnets": [],
  "candidateSubnets": [],
  "cloudRouterIpAddress": "",
  "cloudRouterIpv6Address": "",
  "cloudRouterIpv6InterfaceId": "",
  "configurationConstraints": {},
  "creationTimestamp": "",
  "customerRouterIpAddress": "",
  "customerRouterIpv6Address": "",
  "customerRouterIpv6InterfaceId": "",
  "dataplaneVersion": 0,
  "description": "",
  "edgeAvailabilityDomain": "AVAILABILITY_DOMAIN_1",
  "encryption": "IPSEC",
  "id": "0",
  "interconnect": "",
  "ipsecInternalAddresses": [],
  "kind": "",
  "l2Forwarding": {},
  "labelFingerprint": "",
  "labels": {},
  "mtu": 0,
  "multicastEnabled": false,
  "name": "",
  "operationalStatus": "OS_ACTIVE",
  "pairingKey": "",
  "params": {},
  "partnerAsn": "0",
  "partnerMetadata": {},
  "privateInterconnectInfo": {},
  "region": "",
  "remoteService": "",
  "router": "",
  "satisfiesPzs": false,
  "selfLink": "",
  "selfLinkWithId": "",
  "stackType": "IPV4_IPV6",
  "state": "ACTIVE",
  "subnetLength": 0,
  "type": "DEDICATED",
  "vlanTag8021q": 0
}
```

## Options / Props

### `InterconnectAttachment` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Determines whether this Attachment will carry packets. Not present for PARTNER_PROVIDER. |
| `attachmentGroup` | string | Output only. \[Output Only\] URL of the AttachmentGroup that includes this Attachment. |
| `bandwidth` | string enum | Provisioned bandwidth capacity for the interconnect attachment. For attachments of type DEDICATED, the user can set the bandwidth. For attachments of type PARTNER, the Google Partner that is operating the interconnect must set the bandwidth. Output only for PARTNER type, mutable for PARTNER_PROVIDER and DEDICATED, and can take one of the following values: - BPS_50M: 50 Mbit/s - BPS_100M: 100 Mbit/s - BPS_200M: 200 Mbit/s - BPS_300M: 300 Mbit/s - BPS_400M: 400 Mbit/s - BPS_500M: 500 Mbit/s - BPS_1G: 1 Gbit/s - BPS_2G: 2 Gbit/s - BPS_5G: 5 Gbit/s - BPS_10G: 10 Gbit/s - BPS_20G: 20 Gbit/s - BPS_50G: 50 Gbit/s - BPS_100G: 100 Gbit/s - BPS_400G: 400 Gbit/s Values: `BPS_100G`, `BPS_100M`, `BPS_10G`, `BPS_1G`, `BPS_200M`, `BPS_20G`, `BPS_2G`, `BPS_300M`, `BPS_400G`, `BPS_400M`, `BPS_500M`, `BPS_50G`, `BPS_50M`, `BPS_5G`. |
| `candidateCloudRouterIpAddress` | string | Single IPv4 address + prefix length to be configured on the cloud router interface for this interconnect attachment. - Both candidate_cloud_router_ip_address and candidate_customer_router_ip_address fields must be set or both must be unset. - Prefix length of both candidate_cloud_router_ip_address and candidate_customer_router_ip_address must be the same. - Max prefix length is 31. |
| `candidateCloudRouterIpv6Address` | string | Single IPv6 address + prefix length to be configured on the cloud router interface for this interconnect attachment. - Both candidate_cloud_router_ipv6_address and candidate_customer_router_ipv6_address fields must be set or both must be unset. - Prefix length of both candidate_cloud_router_ipv6_address and candidate_customer_router_ipv6_address must be the same. - Max prefix length is 126. |
| `candidateCustomerRouterIpAddress` | string | Single IPv4 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `candidateCustomerRouterIpv6Address` | string | Single IPv6 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `candidateIpv6Subnets` | `array<string>` | This field is not available. |
| `candidateSubnets` | `array<string>` | Input only. Up to 16 candidate prefixes that can be used to restrict the allocation of cloudRouterIpAddress and customerRouterIpAddress for this attachment. All prefixes must be within link-local address space (169.254.0.0/16) and must be /29 or shorter (/28, /27, etc). Google will attempt to select an unused /29 from the supplied candidate prefix(es). The request will fail if all possible /29s are in use on Google's edge. If not supplied, Google will randomly select an unused /29 from all of link-local space. |
| `cloudRouterIpAddress` | string | Output only. \[Output Only\] IPv4 address + prefix length to be configured on Cloud Router Interface for this interconnect attachment. |
| `cloudRouterIpv6Address` | string | Output only. \[Output Only\] IPv6 address + prefix length to be configured on Cloud Router Interface for this interconnect attachment. |
| `cloudRouterIpv6InterfaceId` | string | This field is not available. |
| `configurationConstraints` | InterconnectAttachmentConfigurationConstraints | Output only. \[Output Only\] Constraints for this attachment, if any. The attachment does not work if these constraints are not met. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customerRouterIpAddress` | string | Output only. \[Output Only\] IPv4 address + prefix length to be configured on the customer router subinterface for this interconnect attachment. |
| `customerRouterIpv6Address` | string | Output only. \[Output Only\] IPv6 address + prefix length to be configured on the customer router subinterface for this interconnect attachment. |
| `customerRouterIpv6InterfaceId` | string | This field is not available. |
| `dataplaneVersion` | integer (int32) | Output only. \[Output Only\] Dataplane version for this InterconnectAttachment. This field is only present for Dataplane version 2 and higher. Absence of this field in the API output indicates that the Dataplane is version 1. |
| `description` | string | An optional description of this resource. |
| `edgeAvailabilityDomain` | string enum | Input only. Desired availability domain for the attachment. Only available for type PARTNER, at creation time, and can take one of the following values: - AVAILABILITY_DOMAIN_ANY - AVAILABILITY_DOMAIN_1 - AVAILABILITY_DOMAIN_2 For improved reliability, customers should configure a pair of attachments, one per availability domain. The selected availability domain will be provided to the Partner via the pairing key, so that the provisioned circuit will lie in the specified domain. If not specified, the value will default to AVAILABILITY_DOMAIN_ANY. Values: `AVAILABILITY_DOMAIN_1`, `AVAILABILITY_DOMAIN_2`, `AVAILABILITY_DOMAIN_ANY`. |
| `encryption` | string enum | Indicates the user-supplied encryption option of this VLAN attachment (interconnectAttachment). Can only be specified at attachment creation for PARTNER or DEDICATED attachments. Possible values are: - NONE - This is the default value, which means that the VLAN attachment carries unencrypted traffic. VMs are able to send traffic to, or receive traffic from, such a VLAN attachment. - IPSEC - The VLAN attachment carries only encrypted traffic that is encrypted by an IPsec device, such as an HA VPN gateway or third-party IPsec VPN. VMs cannot directly send traffic to, or receive traffic from, such a VLAN attachment. To use \*HA VPN over Cloud Interconnect\*, the VLAN attachment must be created with this option. Values: `IPSEC`, `NONE`. |
| `googleReferenceId` | string | Output only. \[Output Only\] Google reference ID, to be used when raising support tickets with Google or otherwise to debug backend connectivity issues. \[Deprecated\] This field is not used. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `interconnect` | string | URL of the underlying Interconnect object that this attachment's traffic will traverse through. |
| `ipsecInternalAddresses` | `array<string>` | A list of URLs of addresses that have been reserved for the VLAN attachment. Used only for the VLAN attachment that has the encryption option as IPSEC. The addresses must be regional internal IP address ranges. When creating an HA VPN gateway over the VLAN attachment, if the attachment is configured to use a regional internal IP address, then the VPN gateway's IP address is allocated from the IP address range specified here. For example, if the HA VPN gateway's interface 0 is paired to this VLAN attachment, then a regional internal IP address for the VPN gateway interface 0 will be allocated from the IP address specified for this VLAN attachment. If this field is not specified when creating the VLAN attachment, then later on when creating an HA VPN gateway on this VLAN attachment, the HA VPN gateway's IP address is allocated from the regional external IP address pool. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#interconnectAttachment for interconnect attachments. |
| `l2Forwarding` | InterconnectAttachmentL2Forwarding | L2 Interconnect Attachment related config. This field is required if the type is L2_DEDICATED. The configuration specifies how VLAN tags (like dot1q, qinq, or dot1ad) within L2 packets are mapped to the destination appliances IP addresses. The packet is then encapsulated with the appliance IP address and sent to the edge appliance. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this InterconnectAttachment, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an InterconnectAttachment. |
| `labels` | `map<string, string>` | Labels for this resource. These can only be added or modified by thesetLabels method. Each label key/value pair must comply withRFC1035. Label values may be empty. |
| `mtu` | integer (int32) | Maximum Transmission Unit (MTU), in bytes, of packets passing through this interconnect attachment. Valid values are 1440, 1460, 1500, and 8896. If not specified, the value will default to 1440. |
| `multicastEnabled` | boolean | Whether or not to permit multicast traffic for this attachment. Multicast packets will be dropped if this is not enabled. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `operationalStatus` | string enum | Output only. \[Output Only\] The current status of whether or not this interconnect attachment is functional, which can take one of the following values: - OS_ACTIVE: The attachment has been turned up and is ready to use. - OS_UNPROVISIONED: The attachment is not ready to use yet, because turnup is not complete. Values: `OS_ACTIVE`, `OS_UNPROVISIONED`. |
| `pairingKey` | string | \[Output only for type PARTNER. Input only for PARTNER_PROVIDER. Not present for DEDICATED\]. The opaque identifier of a PARTNER attachment used to initiate provisioning with a selected partner. Of the form "XXXXX/region/domain" |
| `params` | InterconnectAttachmentParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `partnerAsn` | string (int64) | Optional BGP ASN for the router supplied by a Layer 3 Partner if they configured BGP on behalf of the customer. Output only for PARTNER type, input only for PARTNER_PROVIDER, not available for DEDICATED. |
| `partnerMetadata` | InterconnectAttachmentPartnerMetadata | Informational metadata about Partner attachments from Partners to display to customers. Output only for PARTNER type, mutable for PARTNER_PROVIDER, not available for DEDICATED. |
| `privateInterconnectInfo` | InterconnectAttachmentPrivateInfo | Output only. \[Output Only\] Information specific to an InterconnectAttachment. This property is populated if the interconnect that this is attached to is of type DEDICATED. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional interconnect attachment resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |
| `remoteService` | string | Output only. \[Output Only\] If the attachment is on a Cross-Cloud Interconnect connection, this field contains the interconnect's remote location service provider. Example values: "Amazon Web Services" "Microsoft Azure". The field is set only for attachments on Cross-Cloud Interconnect connections. Its value is copied from the InterconnectRemoteLocation remoteService field. |
| `router` | string | URL of the Cloud Router to be used for dynamic routing. This router must be in the same region as this InterconnectAttachment. The InterconnectAttachment will automatically connect the Interconnect to the network & region within which the Cloud Router is configured. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `stackType` | string enum | The stack type for this interconnect attachment to identify whether the IPv6 feature is enabled or not. If not specified, IPV4_ONLY will be used. This field can be both set at interconnect attachments creation and update interconnect attachment operations. Values: `IPV4_IPV6`, `IPV4_ONLY`. |
| `state` | string enum | Output only. \[Output Only\] The current state of this attachment's functionality. Enum values ACTIVE and UNPROVISIONED are shared by DEDICATED/PRIVATE, PARTNER, and PARTNER_PROVIDER interconnect attachments, while enum values PENDING_PARTNER, PARTNER_REQUEST_RECEIVED, and PENDING_CUSTOMER are used for only PARTNER and PARTNER_PROVIDER interconnect attachments. This state can take one of the following values: - ACTIVE: The attachment has been turned up and is ready to use. - UNPROVISIONED: The attachment is not ready to use yet, because turnup is not complete. - PENDING_PARTNER: A newly-created PARTNER attachment that has not yet been configured on the Partner side. - PARTNER_REQUEST_RECEIVED: A PARTNER attachment is in the process of provisioning after a PARTNER_PROVIDER attachment was created that references it. - PENDING_CUSTOMER: A PARTNER or PARTNER_PROVIDER attachment that is waiting for a customer to activate it. - DEFUNCT: The attachment was deleted externally and is no longer functional. This could be because the associated Interconnect was removed, or because the other side of a Partner attachment was deleted. Values: `ACTIVE`, `DEFUNCT`, `PARTNER_REQUEST_RECEIVED`, `PENDING_CUSTOMER`, `PENDING_PARTNER`, `STATE_UNSPECIFIED`, `UNPROVISIONED`. |
| `subnetLength` | integer (int32) | Input only. Length of the IPv4 subnet mask. Allowed values: - 29 (default) - 30 The default value is 29, except for Cross-Cloud Interconnect connections that use an InterconnectRemoteLocation with a constraints.subnetLengthRange.min equal to 30. For example, connections that use an Azure remote location fall into this category. In these cases, the default value is 30, and requesting 29 returns an error. Where both 29 and 30 are allowed, 29 is preferred, because it gives Google Cloud Support more debugging visibility. |
| `type` | string enum | The type of interconnect attachment this is, which can take one of the following values: - DEDICATED: an attachment to a Dedicated Interconnect. - PARTNER: an attachment to a Partner Interconnect, created by the customer. - PARTNER_PROVIDER: an attachment to a Partner Interconnect, created by the partner. - L2_DEDICATED: a L2 attachment to a Dedicated Interconnect. Values: `DEDICATED`, `L2_DEDICATED`, `PARTNER`, `PARTNER_PROVIDER`. |
| `vlanTag8021q` | integer (int32) | The IEEE 802.1Q VLAN tag for this attachment, in the range 2-4093. Only specified at creation time. |

### `InterconnectAttachmentAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, InterconnectAttachmentsScopedList>` | A list of InterconnectAttachmentsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#interconnectAttachmentAggregatedList for aggregated lists of interconnect attachments. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectAttachmentConfigurationConstraints` fields

| Field | Type | Description |
|---|---|---|
| `bgpMd5` | string enum | Output only. \[Output Only\] Whether the attachment's BGP session requires/allows/disallows BGP MD5 authentication. This can take one of the following values: MD5_OPTIONAL, MD5_REQUIRED, MD5_UNSUPPORTED. For example, a Cross-Cloud Interconnect connection to a remote cloud provider that requires BGP MD5 authentication has the interconnectRemoteLocation attachment_configuration_constraints.bgp_md5 field set to MD5_REQUIRED, and that property is propagated to the attachment. Similarly, if BGP MD5 is MD5_UNSUPPORTED, an error is returned if MD5 is requested. Values: `MD5_OPTIONAL`, `MD5_REQUIRED`, `MD5_UNSUPPORTED`. |
| `bgpPeerAsnRanges` | `array<InterconnectAttachmentConfigurationConstraintsBgpPeerASNRange>` | Output only. \[Output Only\] List of ASN ranges that the remote location is known to support. Formatted as an array of inclusive ranges {min: min-value, max: max-value}. For example, \[{min: 123, max: 123}, {min: 64512, max: 65534}\] allows the peer ASN to be 123 or anything in the range 64512-65534. This field is only advisory. Although the API accepts other ranges, these are the ranges that we recommend. |

### `InterconnectAttachmentConfigurationConstraintsBgpPeerASNRange` fields

| Field | Type | Description |
|---|---|---|
| `max` | integer (uint32) | — |
| `min` | integer (uint32) | — |

### `InterconnectAttachmentGroup` fields

| Field | Type | Description |
|---|---|---|
| `attachments` | `map<string, InterconnectAttachmentGroupAttachment>` | Attachments in the AttachmentGroup. Keys are arbitrary user-specified strings. Users are encouraged, but not required, to use their preferred format for resource links as keys. Note that there are add-members and remove-members methods in gcloud. The size of this map is limited by an "Attachments per group" quota. |
| `configured` | InterconnectAttachmentGroupConfigured | Output only. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `etag` | string | Opaque system-generated token that uniquely identifies the configuration. If provided when patching a configuration in update mode, the provided token must match the current token or the update is rejected. This provides a reliable means of doing read-modify-write (optimistic locking) as described byAIP 154. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `intent` | InterconnectAttachmentGroupIntent | — |
| `interconnectGroup` | string | The URL of an InterconnectGroup that groups these Attachments' Interconnects. Customers do not need to set this unless directed by Google Support. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#interconnectAttachmentGroup. |
| `logicalStructure` | InterconnectAttachmentGroupLogicalStructure | Output only. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `InterconnectAttachmentGroupAttachment` fields

| Field | Type | Description |
|---|---|---|
| `attachment` | string | — |

### `InterconnectAttachmentGroupConfigured` fields

| Field | Type | Description |
|---|---|---|
| `availabilitySla` | InterconnectAttachmentGroupConfiguredAvailabilitySLA | Output only. |

### `InterconnectAttachmentGroupConfiguredAvailabilitySLA` fields

| Field | Type | Description |
|---|---|---|
| `effectiveSla` | string enum | Output only. Values: `EFFECTIVE_SLA_UNSPECIFIED`, `NO_SLA`, `PRODUCTION_CRITICAL`, `PRODUCTION_NON_CRITICAL`. |
| `intendedSlaBlockers` | `array<InterconnectAttachmentGroupConfiguredAvailabilitySLAIntendedSlaBlockers>` | Output only. |

### `InterconnectAttachmentGroupConfiguredAvailabilitySLAIntendedSlaBlockers` fields

| Field | Type | Description |
|---|---|---|
| `attachments` | `array<string>` | Output only. \[Output Only\] URLs of any particular Attachments to explain this blocker in more detail. |
| `blockerType` | string enum | Output only. Values: `BLOCKER_TYPE_UNSPECIFIED`, `INCOMPATIBLE_METROS`, `INCOMPATIBLE_REGIONS`, `MISSING_GLOBAL_ROUTING`, `NO_ATTACHMENTS`, `NO_ATTACHMENTS_IN_METRO_AND_ZONE`, `OTHER`. |
| `documentationLink` | string | Output only. \[Output Only\] The url of Google Cloud public documentation explaining this requirement. This is set for every type of requirement. |
| `explanation` | string | Output only. \[Output Only\] A human-readable explanation of this requirement and why it's not met. This is set for every type of requirement. |
| `metros` | `array<string>` | Output only. \[Output Only\] Metros used to explain this blocker in more detail. These are three-letter lowercase strings like "iad". This will be set for some blockers (like NO_ATTACHMENTS_IN_METRO_AND_ZONE) but does not apply to others. |
| `regions` | `array<string>` | Output only. \[Output Only\] Regions used to explain this blocker in more detail. These are region names formatted like "us-central1". This will be set for some blockers (like INCOMPATIBLE_REGIONS) but does not apply to others. |
| `zones` | `array<string>` | Output only. \[Output Only\] Zones used to explain this blocker in more detail. Format is "zone1" and/or "zone2". This will be set for some blockers (like MISSING_ZONE) but does not apply to others. |

### `InterconnectAttachmentGroupIntent` fields

| Field | Type | Description |
|---|---|---|
| `availabilitySla` | string enum | — Values: `AVAILABILITY_SLA_UNSPECIFIED`, `NO_SLA`, `PRODUCTION_CRITICAL`, `PRODUCTION_NON_CRITICAL`. |

### `InterconnectAttachmentGroupLogicalStructure` fields

| Field | Type | Description |
|---|---|---|
| `regions` | `array<InterconnectAttachmentGroupLogicalStructureRegion>` | Output only. |

### `InterconnectAttachmentGroupLogicalStructureRegion` fields

| Field | Type | Description |
|---|---|---|
| `metros` | `array<InterconnectAttachmentGroupLogicalStructureRegionMetro>` | Output only. |
| `region` | string | Output only. \[Output Only\] The name of a region, like "us-central1". |

### `InterconnectAttachmentGroupLogicalStructureRegionMetro` fields

| Field | Type | Description |
|---|---|---|
| `facilities` | `array<InterconnectAttachmentGroupLogicalStructureRegionMetroFacility>` | Output only. |
| `metro` | string | Output only. \[Output Only\] The name of the metro, as a three-letter lowercase string like "iad". This is the first component of the location of an Interconnect. |

### `InterconnectAttachmentGroupLogicalStructureRegionMetroFacility` fields

| Field | Type | Description |
|---|---|---|
| `facility` | string | Output only. \[Output Only\] The name of a facility, like "iad-1234". |
| `zones` | `array<InterconnectAttachmentGroupLogicalStructureRegionMetroFacilityZone>` | Output only. |

### `InterconnectAttachmentGroupLogicalStructureRegionMetroFacilityZone` fields

| Field | Type | Description |
|---|---|---|
| `attachments` | `array<string>` | Output only. \[Output Only\] URLs of Attachments in the given zone, to the given region, on Interconnects in the given facility and metro. Every Attachment in the AG has such an entry. |
| `zone` | string | Output only. \[Output Only\] The name of a zone, either "zone1" or "zone2". |

### `InterconnectAttachmentGroupsCreateMembers` fields

| Field | Type | Description |
|---|---|---|
| `attachments` | `array<InterconnectAttachmentGroupsCreateMembersInterconnectAttachmentInput>` | Parameters for the specific Attachments to create. |
| `intentMismatchBehavior` | string enum | How to behave when configured.availabilitySLA.effectiveSLA would not equal intent.availabilitySLA after this call. Values: `CREATE`, `REJECT`, `UNSPECIFIED`. |
| `templateAttachment` | InterconnectAttachmentGroupsCreateMembersInterconnectAttachmentInput | Default parameters for the Attachments to create in this call. |

### `InterconnectAttachmentGroupsCreateMembersInterconnectAttachmentInput` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Determines whether this Attachment will carry packets. Not present for PARTNER_PROVIDER. |
| `bandwidth` | string enum | Provisioned bandwidth capacity for the interconnect attachment. For attachments of type DEDICATED, the user can set the bandwidth. For attachments of type PARTNER, the Google Partner that is operating the interconnect must set the bandwidth. Output only for PARTNER type, mutable for PARTNER_PROVIDER and DEDICATED, and can take one of the following values: - BPS_50M: 50 Mbit/s - BPS_100M: 100 Mbit/s - BPS_200M: 200 Mbit/s - BPS_300M: 300 Mbit/s - BPS_400M: 400 Mbit/s - BPS_500M: 500 Mbit/s - BPS_1G: 1 Gbit/s - BPS_2G: 2 Gbit/s - BPS_5G: 5 Gbit/s - BPS_10G: 10 Gbit/s - BPS_20G: 20 Gbit/s - BPS_50G: 50 Gbit/s - BPS_100G: 100 Gbit/s - BPS_400G: 400 Gbit/s Values: `BPS_100G`, `BPS_100M`, `BPS_10G`, `BPS_1G`, `BPS_200M`, `BPS_20G`, `BPS_2G`, `BPS_300M`, `BPS_400G`, `BPS_400M`, `BPS_500M`, `BPS_50G`, `BPS_50M`, `BPS_5G`. |
| `candidateCloudRouterIpAddress` | string | Single IPv4 address + prefix length to be configured on the cloud router interface for this interconnect attachment. - Both candidate_cloud_router_ip_address and candidate_customer_router_ip_address fields must be set or both must be unset. - Prefix length of both candidate_cloud_router_ip_address and candidate_customer_router_ip_address must be the same. - Max prefix length is 31. |
| `candidateCloudRouterIpv6Address` | string | Single IPv6 address + prefix length to be configured on the cloud router interface for this interconnect attachment. - Both candidate_cloud_router_ipv6_address and candidate_customer_router_ipv6_address fields must be set or both must be unset. - Prefix length of both candidate_cloud_router_ipv6_address and candidate_customer_router_ipv6_address must be the same. - Max prefix length is 126. |
| `candidateCustomerRouterIpAddress` | string | Single IPv4 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `candidateCustomerRouterIpv6Address` | string | Single IPv6 address + prefix length to be configured on the customer router interface for this interconnect attachment. |
| `candidateIpv6Subnets` | `array<string>` | This field is not available. |
| `candidateSubnets` | `array<string>` | Input only. Up to 16 candidate prefixes that can be used to restrict the allocation of cloudRouterIpAddress and customerRouterIpAddress for this attachment. All prefixes must be within link-local address space (169.254.0.0/16) and must be /29 or shorter (/28, /27, etc). Google will attempt to select an unused /29 from the supplied candidate prefix(es). The request will fail if all possible /29s are in use on Google's edge. If not supplied, Google will randomly select an unused /29 from all of link-local space. |
| `cloudRouterIpv6InterfaceId` | string | This field is not available. |
| `customerRouterIpv6InterfaceId` | string | This field is not available. |
| `description` | string | An optional description of this resource. |
| `edgeAvailabilityDomain` | string enum | Input only. Desired availability domain for the attachment. Only available for type PARTNER, at creation time, and can take one of the following values: - AVAILABILITY_DOMAIN_ANY - AVAILABILITY_DOMAIN_1 - AVAILABILITY_DOMAIN_2 For improved reliability, customers should configure a pair of attachments, one per availability domain. The selected availability domain will be provided to the Partner via the pairing key, so that the provisioned circuit will lie in the specified domain. If not specified, the value will default to AVAILABILITY_DOMAIN_ANY. Values: `AVAILABILITY_DOMAIN_1`, `AVAILABILITY_DOMAIN_2`, `AVAILABILITY_DOMAIN_ANY`. |
| `encryption` | string enum | Indicates the user-supplied encryption option of this VLAN attachment (interconnectAttachment). Can only be specified at attachment creation for PARTNER or DEDICATED attachments. Possible values are: - alpha - This is the default value, which means that the VLAN attachment carries unencrypted traffic. VMs are able to send traffic to, or receive traffic from, such a VLAN attachment. - IPSEC - The VLAN attachment carries only encrypted traffic that is encrypted by an IPsec device, such as an HA VPN gateway or third-party IPsec VPN. VMs cannot directly send traffic to, or receive traffic from, such a VLAN attachment. To use \*HA VPN over Cloud Interconnect\*, the VLAN attachment must be created with this option. Values: `IPSEC`, `NONE`. |
| `interconnect` | string | URL of the underlying Interconnect object that this attachment's traffic will traverse through. |
| `ipsecInternalAddresses` | `array<string>` | A list of URLs of addresses that have been reserved for the VLAN attachment. Used only for the VLAN attachment that has the encryption option as IPSEC. The addresses must be regional internal IP address ranges. When creating an HA VPN gateway over the VLAN attachment, if the attachment is configured to use a regional internal IP address, then the VPN gateway's IP address is allocated from the IP address range specified here. For example, if the HA VPN gateway's interface 0 is paired to this VLAN attachment, then a regional internal IP address for the VPN gateway interface 0 will be allocated from the IP address specified for this VLAN attachment. If this field is not specified when creating the VLAN attachment, then later on when creating an HA VPN gateway on this VLAN attachment, the HA VPN gateway's IP address is allocated from the regional external IP address pool. |
| `l2Forwarding` | InterconnectAttachmentL2Forwarding | L2 Interconnect Attachment related config. This field is required if the type is L2_DEDICATED. The configuration specifies how VLAN tags (like dot1q, qinq, or dot1ad) within L2 packets are mapped to the destination appliances IP addresses. The packet is then encapsulated with the appliance IP address and sent to the edge appliance. |
| `mtu` | integer (int32) | Maximum Transmission Unit (MTU), in bytes, of packets passing through this interconnect attachment. Valid values are 1440, 1460, 1500, or 8896. If not specified, the value will default to 1440. |
| `multicastEnabled` | boolean | Whether or not to permit multicast traffic for this attachment. Multicast packets will be dropped if this is not enabled. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. Must be set on either the template_attachment or on each specific attachment. If set, the name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `pairingKey` | string | \[Output only for type PARTNER. Input only for PARTNER_PROVIDER. Not present for DEDICATED\]. The opaque identifier of a PARTNER attachment used to initiate provisioning with a selected partner. Of the form "XXXXX/region/domain" |
| `partnerAsn` | string (int64) | Optional BGP ASN for the router supplied by a Layer 3 Partner if they configured BGP on behalf of the customer. Output only for PARTNER type, input only for PARTNER_PROVIDER, not available for DEDICATED. |
| `partnerMetadata` | InterconnectAttachmentPartnerMetadata | Informational metadata about Partner attachments from Partners to display to customers. Output only for PARTNER type, mutable for PARTNER_PROVIDER, not available for DEDICATED. |
| `region` | string | The region that the Attachment is in. |
| `router` | string | URL of the Cloud Router to be used for dynamic routing. This router must be in the same region as this InterconnectAttachment. The InterconnectAttachment will automatically connect the Interconnect to the network & region within which the Cloud Router is configured. |
| `stackType` | string enum | The stack type for this interconnect attachment to identify whether the IPv6 feature is enabled or not. If not specified, IPV4_ONLY will be used. This field can be both set at interconnect attachments creation and update interconnect attachment operations. Values: `IPV4_IPV6`, `IPV4_ONLY`. |
| `subnetLength` | integer (int32) | Input only. Length of the IPv4 subnet mask. Allowed values: - 29 (default) - 30 The default value is 29, except for Cross-Cloud Interconnect connections that use an InterconnectRemoteLocation with a constraints.subnetLengthRange.min equal to 30. For example, connections that use an Azure remote location fall into this category. In these cases, the default value is 30, and requesting 29 returns an error. Where both 29 and 30 are allowed, 29 is preferred, because it gives Google Cloud Support more debugging visibility. |
| `type` | string enum | The type of interconnect attachment this is, which can take one of the following values: - DEDICATED: an attachment to a Dedicated Interconnect. - PARTNER: an attachment to a Partner Interconnect, created by the customer. - PARTNER_PROVIDER: an attachment to a Partner Interconnect, created by the partner. Values: `DEDICATED`, `L2_DEDICATED`, `PARTNER`, `PARTNER_PROVIDER`. |
| `vlanTag8021q` | integer (int32) | The IEEE 802.1Q VLAN tag for this attachment, in the range 2-4093. Only specified at creation time. |

### `InterconnectAttachmentGroupsCreateMembersRequest` fields

| Field | Type | Description |
|---|---|---|
| `request` | InterconnectAttachmentGroupsCreateMembers | — |

### `InterconnectAttachmentGroupsGetOperationalStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `result` | InterconnectAttachmentGroupsOperationalStatus | — |

### `InterconnectAttachmentGroupsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InterconnectAttachmentGroup>` | A list of InterconnectAttachmentGroup resources. |
| `kind` | string | Output only. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectAttachmentGroupsOperationalStatus` fields

| Field | Type | Description |
|---|---|---|
| `attachmentStatuses` | `array<InterconnectAttachmentGroupsOperationalStatusAttachmentStatus>` | Output only. |
| `configured` | InterconnectAttachmentGroupConfigured | Output only. |
| `groupStatus` | string enum | Output only. Summarizes the status of the group. Values: `DEGRADED`, `FULLY_DOWN`, `FULLY_UP`, `UNSPECIFIED`. |
| `intent` | InterconnectAttachmentGroupIntent | Output only. |
| `operational` | InterconnectAttachmentGroupConfigured | Output only. The operational state of the group, including only active Attachments. |

### `InterconnectAttachmentGroupsOperationalStatusAttachmentStatus` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Output only. Whether this Attachment is enabled. This becomes false when the customer drains their Attachment. |
| `attachment` | string | Output only. The URL of the Attachment being described. |
| `isActive` | string enum | Output only. Whether this Attachment is participating in the redundant configuration. This will be ACTIVE if and only if the status below is CONNECTION_UP. Any INACTIVE Attachments are excluded from the analysis that generates operational.availabilitySLA. Values: `ACTIVE`, `INACTIVE`, `UNSPECIFIED`. |
| `status` | string enum | Output only. Whether this Attachment is active, and if so, whether BGP is up. Values: `ATTACHMENT_STATUS_UNKNOWN`, `CONNECTION_DISABLED`, `CONNECTION_DOWN`, `CONNECTION_UP`, `DEFUNCT`, `IPSEC_CONFIGURATION_NEEDED_STATUS`, `IPSEC_READY_TO_RESUME_FLOW_STATUS`, `IPV4_DOWN_IPV6_UP`, `IPV4_UP_IPV6_DOWN`, `PARTNER_REQUEST_RECEIVED`, `PENDING_CUSTOMER`, `PENDING_PARTNER`, `PROVISIONED`, `ROUTER_CONFIGURATION_BROKEN`, `UNPROVISIONED`. |

### `InterconnectAttachmentL2Forwarding` fields

| Field | Type | Description |
|---|---|---|
| `applianceMappings` | `map<string, InterconnectAttachmentL2ForwardingApplianceMapping>` | Optional. A map of VLAN tags to appliances and optional inner mapping rules. If VLANs are not explicitly mapped to any appliance, the defaultApplianceIpAddress is used. Each VLAN tag can be a single number or a range of numbers in the range of 1 to 4094, e.g., "1" or "4001-4094". Non-empty and non-overlapping VLAN tag ranges are enforced, and violating operations will be rejected. The VLAN tags in the Ethernet header must use an ethertype value of 0x88A8 or 0x8100. |
| `defaultApplianceIpAddress` | string | Optional. A single IPv4 or IPv6 address used as the default destination IP when there is no VLAN mapping result found. Unset field (null-value) indicates the unmatched packet should be dropped. |
| `geneveHeader` | InterconnectAttachmentL2ForwardingGeneveHeader | Optional. It represents the structure of a Geneve (Generic Network Virtualization Encapsulation) header, as defined in RFC8926. It encapsulates packets from various protocols (e.g., Ethernet, IPv4, IPv6) for use in network virtualization environments. |
| `network` | string | Required. Resource URL of the network to which this attachment belongs. |
| `tunnelEndpointIpAddress` | string | Required. A single IPv4 or IPv6 address. This address will be used as the source IP address for packets sent to the appliances, and must be used as the destination IP address for packets that should be sent out through this attachment. |

### `InterconnectAttachmentL2ForwardingApplianceMapping` fields

| Field | Type | Description |
|---|---|---|
| `applianceIpAddress` | string | Optional. A single IPv4 or IPv6 address used as the destination IP address for ingress packets that match on a VLAN tag, but do not match a more specific inner VLAN tag. Unset field (null-value) indicates both VLAN tags are required to be mapped. Otherwise, defaultApplianceIpAddress is used. |
| `innerVlanToApplianceMappings` | `array<InterconnectAttachmentL2ForwardingApplianceMappingInnerVlanToApplianceMapping>` | Optional. Used to match against the inner VLAN when the packet contains two VLAN tags. A list of mapping rules from inner VLAN tags to IP addresses. If the inner VLAN is not explicitly mapped to an IP address range, the applianceIpAddress is used. |
| `name` | string | Optional. The name of this appliance mapping rule. |

### `InterconnectAttachmentL2ForwardingApplianceMappingInnerVlanToApplianceMapping` fields

| Field | Type | Description |
|---|---|---|
| `innerApplianceIpAddress` | string | Required in this object. A single IPv4 or IPv6 address used as the destination IP address for ingress packets that match on both VLAN tags. |
| `innerVlanTags` | `array<string>` | Required in this object. Used to match the inner VLAN tag on the packet. Each entry can be a single number or a range of numbers in the range of 1 to 4094, e.g., \["1", "4001-4094"\] is valid. Non-empty and Non-overlapping VLAN tag ranges are enforced, and violating operations will be rejected. The inner VLAN tags must have an ethertype value of 0x8100. |

### `InterconnectAttachmentL2ForwardingGeneveHeader` fields

| Field | Type | Description |
|---|---|---|
| `vni` | integer (uint32) | Optional. VNI is a 24-bit unique virtual network identifier, from 0 to 16,777,215. |

### `InterconnectAttachmentList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InterconnectAttachment>` (definitions by version: [`InterconnectAttachment` (v1, preview, beta)](./compute-6.md#interconnectattachment), [`InterconnectAttachment` (alpha)](#interconnectattachment-alpha)) | A list of InterconnectAttachment resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#interconnectAttachmentList for lists of interconnect attachments. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectAttachmentParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `InterconnectAttachmentPartnerMetadata` fields

| Field | Type | Description |
|---|---|---|
| `interconnectName` | string | Plain text name of the Interconnect this attachment is connected to, as displayed in the Partner's portal. For instance "Chicago 1". This value may be validated to match approved Partner values. |
| `partnerName` | string | Plain text name of the Partner providing this attachment. This value may be validated to match approved Partner values. |
| `portalUrl` | string | URL of the Partner's portal for this Attachment. Partners may customise this to be a deep link to the specific resource on the Partner portal. This value may be validated to match approved Partner values. |

### `InterconnectAttachmentPrivateInfo` fields

| Field | Type | Description |
|---|---|---|
| `tag8021q` | integer (uint32) | \[Output Only\] 802.1q encapsulation tag to be used for traffic between Google and the customer, going to and from this network and region. |

### `InterconnectAttachmentsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `interconnectAttachments` | `array<InterconnectAttachment>` (definitions by version: [`InterconnectAttachment` (v1, preview, beta)](./compute-6.md#interconnectattachment), [`InterconnectAttachment` (alpha)](#interconnectattachment-alpha)) | A list of interconnect attachments contained in this scope. |
| `warning` | object | Informational warning which replaces the list of addresses when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectCircuitInfo` fields

| Field | Type | Description |
|---|---|---|
| `customerDemarcId` | string | Customer-side demarc ID for this circuit. |
| `googleCircuitId` | string | Google-assigned unique ID for this circuit. Assigned at circuit turn-up. |
| `googleDemarcId` | string | Google-side demarc ID for this circuit. Assigned at circuit turn-up and provided by Google to the customer in the LOA. |

### `InterconnectDiagnostics` fields

| Field | Type | Description |
|---|---|---|
| `arpCaches` | `array<InterconnectDiagnosticsARPEntry>` | A list of InterconnectDiagnostics.ARPEntry objects, describing individual neighbors currently seen by the Google router in the ARP cache for the Interconnect. This will be empty when the Interconnect is not bundled. |
| `bundleAggregationType` | string enum | The aggregation type of the bundle interface. Values: `BUNDLE_AGGREGATION_TYPE_LACP`, `BUNDLE_AGGREGATION_TYPE_STATIC`. |
| `bundleOperationalStatus` | string enum | The operational status of the bundle interface. Values: `BUNDLE_OPERATIONAL_STATUS_DOWN`, `BUNDLE_OPERATIONAL_STATUS_UP`. |
| `links` | `array<InterconnectDiagnosticsLinkStatus>` | A list of InterconnectDiagnostics.LinkStatus objects, describing the status for each link on the Interconnect. |
| `macAddress` | string | The MAC address of the Interconnect's bundle interface. |

### `InterconnectDiagnosticsARPEntry` fields

| Field | Type | Description |
|---|---|---|
| `ipAddress` | string | The IP address of this ARP neighbor. |
| `macAddress` | string | The MAC address of this ARP neighbor. |

### `InterconnectDiagnosticsLinkLACPStatus` fields

| Field | Type | Description |
|---|---|---|
| `googleSystemId` | string | System ID of the port on Google's side of the LACP exchange. |
| `neighborSystemId` | string | System ID of the port on the neighbor's side of the LACP exchange. |
| `state` | string enum | The state of a LACP link, which can take one of the following values: - ACTIVE: The link is configured and active within the bundle. - DETACHED: The link is not configured within the bundle. This means that the rest of the object should be empty. Values: `ACTIVE`, `DETACHED`. |

### `InterconnectDiagnosticsLinkOpticalPower` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | The status of the current value when compared to the warning and alarm levels for the receiving or transmitting transceiver. Possible states include: - OK: The value has not crossed a warning threshold. - LOW_WARNING: The value has crossed below the low warning threshold. - HIGH_WARNING: The value has crossed above the high warning threshold. - LOW_ALARM: The value has crossed below the low alarm threshold. - HIGH_ALARM: The value has crossed above the high alarm threshold. Values: `HIGH_ALARM`, `HIGH_WARNING`, `LOW_ALARM`, `LOW_WARNING`, `OK`. |
| `value` | number (float) | Value of the current receiving or transmitting optical power, read in dBm. Take a known good optical value, give it a 10% margin and trigger warnings relative to that value. In general, a -7dBm warning and a -11dBm alarm are good optical value estimates for most links. |

### `InterconnectDiagnosticsLinkStatus` fields

| Field | Type | Description |
|---|---|---|
| `arpCaches` | `array<InterconnectDiagnosticsARPEntry>` | A list of InterconnectDiagnostics.ARPEntry objects, describing the ARP neighbor entries seen on this link. This will be empty if the link is bundled |
| `circuitId` | string | The unique ID for this link assigned during turn up by Google. |
| `googleDemarc` | string | The Demarc address assigned by Google and provided in the LoA. |
| `lacpStatus` | InterconnectDiagnosticsLinkLACPStatus | — |
| `macsec` | InterconnectDiagnosticsMacsecStatus | Describes the status of MACsec encryption on this link. |
| `operationalStatus` | string enum | The operational status of the link. Values: `LINK_OPERATIONAL_STATUS_DOWN`, `LINK_OPERATIONAL_STATUS_UP`. |
| `receivingOpticalPower` | InterconnectDiagnosticsLinkOpticalPower | An InterconnectDiagnostics.LinkOpticalPower object, describing the current value and status of the received light level. |
| `transmittingOpticalPower` | InterconnectDiagnosticsLinkOpticalPower | An InterconnectDiagnostics.LinkOpticalPower object, describing the current value and status of the transmitted light level. |

### `InterconnectDiagnosticsMacsecStatus` fields

| Field | Type | Description |
|---|---|---|
| `ckn` | string | Indicates the Connectivity Association Key Name (CKN) currently being used if MACsec is operational. |
| `operational` | boolean | Indicates whether or not MACsec is operational on this link. |

### `InterconnectGroup` fields

| Field | Type | Description |
|---|---|---|
| `configured` | InterconnectGroupConfigured | Output only. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `etag` | string | Opaque system-generated token that uniquely identifies the configuration. If provided when patching a configuration in update mode, the provided token must match the current token or the update is rejected. This provides a reliable means of doing read-modify-write (optimistic locking) as described by AIP 154. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `intent` | InterconnectGroupIntent | — |
| `interconnects` | `map<string, InterconnectGroupInterconnect>` | Interconnects in the InterconnectGroup. Keys are arbitrary user-specified strings. Users are encouraged, but not required, to use their preferred format for resource links as keys. Note that there are add-members and remove-members methods in gcloud. The size of this map is limited by an "Interconnects per group" quota. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#InterconnectGroup |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `physicalStructure` | InterconnectGroupPhysicalStructure | Output only. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |

### `InterconnectGroupConfigured` fields

| Field | Type | Description |
|---|---|---|
| `topologyCapability` | InterconnectGroupConfiguredTopologyCapability | Output only. |

### `InterconnectGroupConfiguredTopologyCapability` fields

| Field | Type | Description |
|---|---|---|
| `intendedCapabilityBlockers` | `array<InterconnectGroupConfiguredTopologyCapabilityIntendedCapabilityBlockers>` | Output only. |
| `supportedSla` | string enum | Output only. Values: `NO_SLA`, `PRODUCTION_CRITICAL`, `PRODUCTION_NON_CRITICAL`, `UNSPECIFIED`. |

### `InterconnectGroupConfiguredTopologyCapabilityIntendedCapabilityBlockers` fields

| Field | Type | Description |
|---|---|---|
| `blockerType` | string enum | Output only. Values: `INCOMPATIBLE_METROS`, `NOT_AVAILABLE`, `NO_INTERCONNECTS`, `NO_INTERCONNECTS_IN_METRO_AND_ZONE`, `OTHER`, `UNSPECIFIED`. |
| `documentationLink` | string | Output only. \[Output Only\] The url of Google Cloud public documentation explaining this requirement. This is set for every type of requirement. |
| `explanation` | string | Output only. \[Output Only\] A human-readable explanation of this requirement and why it's not met. This is set for every type of requirement. |
| `facilities` | `array<string>` | Output only. \[Output Only\] Facilities used to explain this blocker in more detail. Like physicalStructure.metros.facilities.facility, this is a numeric string like "5467". |
| `interconnects` | `array<string>` | Output only. \[Output Only\] Interconnects used to explain this blocker in more detail. |
| `metros` | `array<string>` | Output only. \[Output Only\] Metros used to explain this blocker in more detail. These are three-letter lowercase strings like "iad". A blocker like INCOMPATIBLE_METROS will specify the problematic metros in this field. |
| `zones` | `array<string>` | Output only. \[Output Only\] Zones used to explain this blocker in more detail. Zone names are "zone1" and/or "zone2". |

### `InterconnectGroupIntent` fields

| Field | Type | Description |
|---|---|---|
| `topologyCapability` | string enum | — Values: `NO_SLA`, `PRODUCTION_CRITICAL`, `PRODUCTION_NON_CRITICAL`, `UNSPECIFIED`. |

### `InterconnectGroupInterconnect` fields

| Field | Type | Description |
|---|---|---|
| `interconnect` | string | The URL of an Interconnect in this group. All Interconnects in the group are unique. |

### `InterconnectGroupPhysicalStructure` fields

| Field | Type | Description |
|---|---|---|
| `metros` | `array<InterconnectGroupPhysicalStructureMetros>` | Output only. |

### `InterconnectGroupPhysicalStructureMetros` fields

| Field | Type | Description |
|---|---|---|
| `facilities` | `array<InterconnectGroupPhysicalStructureMetrosFacilities>` | Output only. |
| `metro` | string | Output only. \[Output Only\] The name of the metro, as a three-letter lowercase string like "iad". This is the first component of the location of Interconnects underneath this. |

### `InterconnectGroupPhysicalStructureMetrosFacilities` fields

| Field | Type | Description |
|---|---|---|
| `facility` | string | Output only. \[Output Only\] The ID of this facility, as a numeric string like "5467". This is the third component of the location of Interconnects in this facility. |
| `zones` | `array<InterconnectGroupPhysicalStructureMetrosFacilitiesZones>` | Output only. |

### `InterconnectGroupPhysicalStructureMetrosFacilitiesZones` fields

| Field | Type | Description |
|---|---|---|
| `interconnects` | `array<string>` | Output only. \[Output Only\] URLs of Interconnects in this redundancy group in the given metro, facility, and zone. |
| `zone` | string | Output only. \[Output Only\] The name of the zone, either "zone1" or "zone2". This is the second component of the location of Interconnects in this facility. |

### `InterconnectGroupsCreateMembers` fields

| Field | Type | Description |
|---|---|---|
| `intentMismatchBehavior` | string enum | How to behave when configured.topologyCapability.supportedSLA would not equal intent.topologyCapability after this call. Values: `CREATE`, `REJECT`, `UNSPECIFIED`. |
| `interconnects` | `array<InterconnectGroupsCreateMembersInterconnectInput>` | — |
| `templateInterconnect` | InterconnectGroupsCreateMembersInterconnectInput | Parameters for the Interconnects to create. |

### `InterconnectGroupsCreateMembersInterconnectInput` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Administrative status of the interconnect. When this is set to true, the Interconnect is functional and can carry traffic. When set to false, no packets can be carried over the interconnect and no BGP routes are exchanged over it. By default, the status is set to true. |
| `customerName` | string | Customer name, to put in the Letter of Authorization as the party authorized to request a crossconnect. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `facility` | string | A zone-free location to use for all Interconnects created in this call, like "iad-1234". |
| `interconnectType` | string enum | Type of interconnect, which can take one of the following values: - PARTNER: A partner-managed interconnection shared between customers though a partner. - DEDICATED: A dedicated physical interconnection with the customer. Note that a value IT_PRIVATE has been deprecated in favor of DEDICATED. Values: `DEDICATED`, `IT_PRIVATE`, `PARTNER`. |
| `linkType` | string enum | Type of link requested, which can take one of the following values: - LINK_TYPE_ETHERNET_10G_LR: A 10G Ethernet with LR optics - LINK_TYPE_ETHERNET_100G_LR: A 100G Ethernet with LR optics. - LINK_TYPE_ETHERNET_400G_LR4: A 400G Ethernet with LR4 optics. Note that this field indicates the speed of each of the links in the bundle, not the speed of the entire bundle. Values: `LINK_TYPE_ETHERNET_100G_LR`, `LINK_TYPE_ETHERNET_10G_LR`, `LINK_TYPE_ETHERNET_400G_LR4`. |
| `name` | string | Name of the Interconnects to be created. This must be specified on the template and/or on each individual interconnect. The name, if not empty, must be 1-63 characters long, and comply with RFC1035. Specifically, any nonempty name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `nocContactEmail` | string | Email address to contact the customer NOC for operations and maintenance notifications regarding this Interconnect. If specified, this will be used for notifications in addition to all other forms described, such as Cloud Monitoring logs alerting and Cloud Notifications. This field is required for users who sign up for Cloud Interconnect using workforce identity federation. |
| `remoteLocation` | string | Indicates that this is a Cross-Cloud Interconnect. This field specifies the location outside of Google's network that the interconnect is connected to. |
| `requestedFeatures` | `array<string enum>` | Optional. List of features requested for this Interconnect connection, which can take one of the following values: - IF_MACSEC: If specified, then the connection is created on MACsec capable hardware ports. If not specified, non-MACsec capable ports will also be considered. - IF_CROSS_SITE_NETWORK: If specified, then the connection is created exclusively for Cross-Site Networking. The connection can not be used for Cross-Site Networking unless this feature is specified. Values: `IF_CROSS_SITE_NETWORK`, `IF_L2_FORWARDING`, `IF_MACSEC`. |
| `requestedLinkCount` | integer (int32) | Target number of physical links in the link bundle, as requested by the customer. |

### `InterconnectGroupsCreateMembersRequest` fields

| Field | Type | Description |
|---|---|---|
| `request` | InterconnectGroupsCreateMembers | — |

### `InterconnectGroupsGetOperationalStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `result` | InterconnectGroupsOperationalStatus | — |

### `InterconnectGroupsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InterconnectGroup>` | A list of InterconnectGroup resources. |
| `kind` | string | Output only. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectGroupsOperationalStatus` fields

| Field | Type | Description |
|---|---|---|
| `configured` | InterconnectGroupConfigured | Output only. The configuration analysis, as returned by Get. |
| `groupStatus` | string enum | Output only. Summarizes the status of the group. Values: `DEGRADED`, `FULLY_DOWN`, `FULLY_UP`, `GROUPS_STATUS_UNSPECIFIED`. |
| `intent` | InterconnectGroupIntent | Output only. The intent of the resource, as returned by Get. |
| `interconnectStatuses` | `array<InterconnectGroupsOperationalStatusInterconnectStatus>` | Output only. |
| `operational` | InterconnectGroupConfigured | Output only. The operational state of the group, including only active Interconnects. |

### `InterconnectGroupsOperationalStatusInterconnectStatus` fields

| Field | Type | Description |
|---|---|---|
| `adminEnabled` | boolean | Output only. Whether the Interconnect is enabled. |
| `diagnostics` | InterconnectDiagnostics | Output only. The diagnostics of the Interconnect, as returned by the existing get-diagnostics method. |
| `interconnect` | string | Output only. The URL of the Interconnect being described. |
| `isActive` | string enum | Output only. Whether this interconnect is participating in the redundant configuration. Values: `ACTIVE`, `INACTIVE`, `IS_ACTIVE_UNSPECIFIED`. |

### `InterconnectList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Interconnect>` | A list of Interconnect resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#interconnectList for lists of interconnects. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectLocation` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Output only. \[Output Only\] The postal address of the Point of Presence, each line in the address is separated by a newline character. |
| `availabilityZone` | string | \[Output Only\] Availability zone for this InterconnectLocation. Within a metropolitan area (metro), maintenance will not be simultaneously scheduled in more than one availability zone. Example: "zone1" or "zone2". |
| `availableFeatures` | `array<string enum>` | \[Output only\] List of features available at this InterconnectLocation, which can take one of the following values: - IF_MACSEC - IF_CROSS_SITE_NETWORK Values: `IF_CROSS_SITE_NETWORK`, `IF_L2_FORWARDING`, `IF_MACSEC`. |
| `availableLinkTypes` | `array<string enum>` | \[Output only\] List of link types available at this InterconnectLocation, which can take one of the following values: - LINK_TYPE_ETHERNET_10G_LR - LINK_TYPE_ETHERNET_100G_LR - LINK_TYPE_ETHERNET_400G_LR4 Values: `LINK_TYPE_ETHERNET_100G_LR`, `LINK_TYPE_ETHERNET_10G_LR`, `LINK_TYPE_ETHERNET_400G_LR4`. |
| `city` | string | \[Output Only\] Metropolitan area designator that indicates which city an interconnect is located. For example: "Chicago, IL", "Amsterdam, Netherlands". |
| `continent` | string enum | \[Output Only\] Continent for this location, which can take one of the following values: - AFRICA - ASIA_PAC - EUROPE - NORTH_AMERICA - SOUTH_AMERICA Values: `AFRICA`, `ASIA_PAC`, `C_AFRICA`, `C_ASIA_PAC`, `C_EUROPE`, `C_NORTH_AMERICA`, `C_SOUTH_AMERICA`, `EUROPE`, `NORTH_AMERICA`, `SOUTH_AMERICA`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `crossSiteInterconnectInfos` | `array<InterconnectLocationCrossSiteInterconnectInfo>` (definition for this version: [`InterconnectLocationCrossSiteInterconnectInfo` (v1, preview, beta)](#interconnectlocationcrosssiteinterconnectinfo)) | \[Output Only\] A list of InterconnectLocation.CrossSiteInterconnectInfo objects, that describe where Cross-Site Interconnect wires may connect to from this location and associated connection parameters. Cross-Site Interconnect isn't allowed to locations which are not listed. |
| `description` | string | Output only. \[Output Only\] An optional description of the resource. |
| `facilityProvider` | string | Output only. \[Output Only\] The name of the provider for this facility (e.g., EQUINIX). |
| `facilityProviderFacilityId` | string | Output only. \[Output Only\] A provider-assigned Identifier for this facility (e.g., Ashburn-DC1). |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#interconnectLocation for interconnect locations. |
| `name` | string | Output only. \[Output Only\] Name of the resource. |
| `peeringdbFacilityId` | string | Output only. \[Output Only\] The peeringdb identifier for this facility (corresponding with a netfac type in peeringdb). |
| `regionInfos` | `array<InterconnectLocationRegionInfo>` | Output only. \[Output Only\] A list of InterconnectLocation.RegionInfo objects, that describe parameters pertaining to the relation between this InterconnectLocation and various Google Cloud regions. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `singleRegionProductionCriticalPeerLocations` | `array<string>` | Output only. \[Output Only\] URLs of the other locations that can pair up with this location to support Single-Region 99.99% SLA. E.g. iad-zone1-1 and iad-zone2-5467 are Single-Region 99.99% peer locations of each other. |
| `status` | string enum | \[Output Only\] The status of this InterconnectLocation, which can take one of the following values: - CLOSED: The InterconnectLocation is closed and is unavailable for provisioning new Interconnects. - AVAILABLE: The InterconnectLocation is available for provisioning new Interconnects. Values: `AVAILABLE`, `CLOSED`. |
| `supportsPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |

### `InterconnectLocation` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Output only. \[Output Only\] The postal address of the Point of Presence, each line in the address is separated by a newline character. |
| `availabilityZone` | string | \[Output Only\] Availability zone for this InterconnectLocation. Within a metropolitan area (metro), maintenance will not be simultaneously scheduled in more than one availability zone. Example: "zone1" or "zone2". |
| `availableFeatures` | `array<string enum>` | \[Output only\] List of features available at this InterconnectLocation, which can take one of the following values: - IF_MACSEC - IF_CROSS_SITE_NETWORK Values: `IF_CROSS_SITE_NETWORK`, `IF_L2_FORWARDING`, `IF_MACSEC`. |
| `availableLinkTypes` | `array<string enum>` | \[Output only\] List of link types available at this InterconnectLocation, which can take one of the following values: - LINK_TYPE_ETHERNET_10G_LR - LINK_TYPE_ETHERNET_100G_LR - LINK_TYPE_ETHERNET_400G_LR4 Values: `LINK_TYPE_ETHERNET_100G_LR`, `LINK_TYPE_ETHERNET_10G_LR`, `LINK_TYPE_ETHERNET_400G_LR4`. |
| `city` | string | \[Output Only\] Metropolitan area designator that indicates which city an interconnect is located. For example: "Chicago, IL", "Amsterdam, Netherlands". |
| `continent` | string enum | \[Output Only\] Continent for this location, which can take one of the following values: - AFRICA - ASIA_PAC - EUROPE - NORTH_AMERICA - SOUTH_AMERICA Values: `AFRICA`, `ASIA_PAC`, `C_AFRICA`, `C_ASIA_PAC`, `C_EUROPE`, `C_NORTH_AMERICA`, `C_SOUTH_AMERICA`, `EUROPE`, `NORTH_AMERICA`, `SOUTH_AMERICA`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `crossSiteInterconnectInfos` | `array<InterconnectLocationCrossSiteInterconnectInfo>` (definition for this version: [`InterconnectLocationCrossSiteInterconnectInfo` (alpha)](#interconnectlocationcrosssiteinterconnectinfo-alpha)) | \[Output Only\] A list of InterconnectLocation.CrossSiteInterconnectInfo objects, that describe where Cross-Site Interconnect wires may connect to from this location and associated connection parameters. Cross-Site Interconnect isn't allowed to locations which are not listed. |
| `description` | string | Output only. \[Output Only\] An optional description of the resource. |
| `facilityProvider` | string | Output only. \[Output Only\] The name of the provider for this facility (e.g., EQUINIX). |
| `facilityProviderFacilityId` | string | Output only. \[Output Only\] A provider-assigned Identifier for this facility (e.g., Ashburn-DC1). |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#interconnectLocation for interconnect locations. |
| `name` | string | Output only. \[Output Only\] Name of the resource. |
| `peeringdbFacilityId` | string | Output only. \[Output Only\] The peeringdb identifier for this facility (corresponding with a netfac type in peeringdb). |
| `regionInfos` | `array<InterconnectLocationRegionInfo>` | Output only. \[Output Only\] A list of InterconnectLocation.RegionInfo objects, that describe parameters pertaining to the relation between this InterconnectLocation and various Google Cloud regions. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `singleRegionProductionCriticalPeerLocations` | `array<string>` | Output only. \[Output Only\] URLs of the other locations that can pair up with this location to support Single-Region 99.99% SLA. E.g. iad-zone1-1 and iad-zone2-5467 are Single-Region 99.99% peer locations of each other. |
| `status` | string enum | \[Output Only\] The status of this InterconnectLocation, which can take one of the following values: - CLOSED: The InterconnectLocation is closed and is unavailable for provisioning new Interconnects. - AVAILABLE: The InterconnectLocation is available for provisioning new Interconnects. Values: `AVAILABLE`, `CLOSED`. |
| `supportsPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |

### `InterconnectLocationCrossSiteInterconnectInfo` fields

| Field | Type | Description |
|---|---|---|
| `city` | string | Output only. The remote location for Cross-Site Interconnect wires. This specifies an InterconnectLocation city (metropolitan area designator), which itself may match multiple InterconnectLocations. |
| `maxDynamicPathBandwidthGbps` | string (int64) | Output only. The maximum unmetered bandwidth for dynamic paths allowable per WireGroup for this metro. |
| `maxFixedPathBandwidthGbps` | string (int64) | Output only. The maximum unmetered bandwidth for fixed paths allowable per WireGroup for this metro. |

### `InterconnectLocationCrossSiteInterconnectInfo` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `city` | string | Output only. The remote location for Cross-Site Interconnect wires. This specifies an InterconnectLocation city (metropolitan area designator), which itself may match multiple InterconnectLocations. |
| `maxDynamicPathBandwidthGbps` | string (int64) | Output only. The maximum unmetered bandwidth for dynamic paths allowable per WireGroup for this metro. |
| `maxFixedPathBandwidthGbps` | string (int64) | Output only. The maximum unmetered bandwidth for fixed paths allowable per WireGroup for this metro. |
| `maxSingleFlowGbps` | integer (int32) | Output only. The maximum gbps for a single flow to this metro. This limits the total bandwidth which may be configured per wire. |

### `InterconnectLocationList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InterconnectLocation>` (definitions by version: [`InterconnectLocation` (v1, preview, beta)](#interconnectlocation), [`InterconnectLocation` (alpha)](#interconnectlocation-alpha)) | A list of InterconnectLocation resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#interconnectLocationList for lists of interconnect locations. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectLocationRegionInfo` fields

| Field | Type | Description |
|---|---|---|
| `expectedRttMs` | string (int64) | Output only. Expected round-trip time in milliseconds, from this InterconnectLocation to a VM in this region. |
| `l2ForwardingEnabled` | boolean | Output only. Identifies whether L2 Interconnect Attachments can be created in this region for interconnects that are in this location. |
| `locationPresence` | string enum | Output only. Identifies the network presence of this location. Values: `GLOBAL`, `LOCAL_REGION`, `LP_GLOBAL`, `LP_LOCAL_REGION`. |
| `region` | string | Output only. URL for the region of this location. |

### `InterconnectMacsec` fields

| Field | Type | Description |
|---|---|---|
| `failOpen` | boolean | If set to true, the Interconnect connection is configured with ashould-secure MACsec security policy, that allows the Google router to fallback to cleartext traffic if the MKA session cannot be established. By default, the Interconnect connection is configured with amust-secure security policy that drops all traffic if the MKA session cannot be established with your router. |
| `preSharedKeys` | `array<InterconnectMacsecPreSharedKey>` | Required. A keychain placeholder describing a set of named key objects along with their start times. A MACsec CKN/CAK is generated for each key in the key chain. Google router automatically picks the key with the most recent startTime when establishing or re-establishing a MACsec secure link. |

### `InterconnectMacsec` (beta) fields

| Field | Type | Description |
|---|---|---|
| `failOpen` | boolean | If set to true, the Interconnect connection is configured with ashould-secure MACsec security policy, that allows the Google router to fallback to cleartext traffic if the MKA session cannot be established. By default, the Interconnect connection is configured with amust-secure security policy that drops all traffic if the MKA session cannot be established with your router. |
| `interconnectKeyGroup` | string | Optional. URL of the InterconnectKeyGroup resource to use for MACsec, in the format: projects/{project}/locations/{region}/interconnectKeyGroups/{interconnectKeyGroup}. |
| `preSharedKeys` | `array<InterconnectMacsecPreSharedKey>` | Required. A keychain placeholder describing a set of named key objects along with their start times. A MACsec CKN/CAK is generated for each key in the key chain. Google router automatically picks the key with the most recent startTime when establishing or re-establishing a MACsec secure link. |

### `InterconnectMacsecConfig` fields

| Field | Type | Description |
|---|---|---|
| `preSharedKeys` | `array<InterconnectMacsecConfigPreSharedKey>` | A keychain placeholder describing a set of named key objects along with their start times. A MACsec CKN/CAK is generated for each key in the key chain. Google router automatically picks the key with the most recent startTime when establishing or re-establishing a MACsec secure link. |

### `InterconnectMacsecConfigPreSharedKey` fields

| Field | Type | Description |
|---|---|---|
| `cak` | string | An auto-generated Connectivity Association Key (CAK) for this key. |
| `ckn` | string | An auto-generated Connectivity Association Key Name (CKN) for this key. |
| `name` | string | User provided name for this pre-shared key. |
| `startTime` | string | User provided timestamp on or after which this key is valid. |

### `InterconnectMacsecPreSharedKey` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. A name for this pre-shared key. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `startTime` | string | A RFC3339 timestamp on or after which the key is valid. startTime can be in the future. If the keychain has a single key, startTime can be omitted. If the keychain has multiple keys, startTime is mandatory for each key. The start times of keys must be in increasing order. The start times of two consecutive keys must be at least 6 hours apart. |

### `InterconnectOutageNotification` fields

| Field | Type | Description |
|---|---|---|
| `affectedCircuits` | `array<string>` | If issue_type is IT_PARTIAL_OUTAGE, a list of the Google-side circuit IDs that will be affected. |
| `description` | string | A description about the purpose of the outage. |
| `endTime` | string (int64) | Scheduled end time for the outage (milliseconds since Unix epoch). |
| `issueType` | string enum | Form this outage is expected to take, which can take one of the following values: - OUTAGE: The Interconnect may be completely out of service for some or all of the specified window. - PARTIAL_OUTAGE: Some circuits comprising the Interconnect as a whole should remain up, but with reduced bandwidth. Note that the versions of this enum prefixed with "IT\_" have been deprecated in favor of the unprefixed values. Values: `IT_OUTAGE`, `IT_PARTIAL_OUTAGE`, `OUTAGE`, `PARTIAL_OUTAGE`. |
| `name` | string | Unique identifier for this outage notification. |
| `source` | string enum | The party that generated this notification, which can take the following value: - GOOGLE: this notification as generated by Google. Note that the value of NSRC_GOOGLE has been deprecated in favor of GOOGLE. Values: `GOOGLE`, `NSRC_GOOGLE`. |
| `startTime` | string (int64) | Scheduled start time for the outage (milliseconds since Unix epoch). |
| `state` | string enum | State of this notification, which can take one of the following values: - ACTIVE: This outage notification is active. The event could be in the past, present, or future. See start_time and end_time for scheduling. - CANCELLED: The outage associated with this notification was cancelled before the outage was due to start. - COMPLETED: The outage associated with this notification is complete. Note that the versions of this enum prefixed with "NS\_" have been deprecated in favor of the unprefixed values. Values: `ACTIVE`, `CANCELLED`, `COMPLETED`, `NS_ACTIVE`, `NS_CANCELED`. |

### `InterconnectParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. \* Inconsistent format is not supported. For instance: {"tagKeys/333" : "tagValues/444", "123/env" : "prod"} is invalid. |

### `InterconnectRemoteLocation` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Output only. \[Output Only\] The postal address of the Point of Presence, each line in the address is separated by a newline character. |
| `attachmentConfigurationConstraints` | InterconnectAttachmentConfigurationConstraints | Output only. \[Output Only\] Subset of fields from InterconnectAttachment's \|configurationConstraints\| field that apply to all attachments for this remote location. |
| `city` | string | Output only. \[Output Only\] Metropolitan area designator that indicates which city an interconnect is located. For example: "Chicago, IL", "Amsterdam, Netherlands". |
| `constraints` | InterconnectRemoteLocationConstraints | Output only. \[Output Only\] Constraints on the parameters for creating Cross-Cloud Interconnect and associated InterconnectAttachments. |
| `continent` | string enum | Output only. \[Output Only\] Continent for this location, which can take one of the following values: - AFRICA - ASIA_PAC - EUROPE - NORTH_AMERICA - SOUTH_AMERICA Values: `AFRICA`, `ASIA_PAC`, `EUROPE`, `NORTH_AMERICA`, `SOUTH_AMERICA`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Output only. \[Output Only\] An optional description of the resource. |
| `facilityProvider` | string | Output only. \[Output Only\] The name of the provider for this facility (e.g., EQUINIX). |
| `facilityProviderFacilityId` | string | Output only. \[Output Only\] A provider-assigned Identifier for this facility (e.g., Ashburn-DC1). |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#interconnectRemoteLocation for interconnect remote locations. |
| `lacp` | string enum | Output only. \[Output Only\] Link Aggregation Control Protocol (LACP) constraints, which can take one of the following values: LACP_SUPPORTED, LACP_UNSUPPORTED Values: `LACP_SUPPORTED`, `LACP_UNSUPPORTED`. |
| `maxLagSize100Gbps` | integer (int32) | Output only. \[Output Only\] The maximum number of 100 Gbps ports supported in a link aggregation group (LAG). When linkType is 100 Gbps, requestedLinkCount cannot exceed max_lag_size_100_gbps. |
| `maxLagSize10Gbps` | integer (int32) | Output only. \[Output Only\] The maximum number of 10 Gbps ports supported in a link aggregation group (LAG). When linkType is 10 Gbps, requestedLinkCount cannot exceed max_lag_size_10_gbps. |
| `maxLagSize400Gbps` | integer (int32) | Output only. \[Output Only\] The maximum number of 400 Gbps ports supported in a link aggregation group (LAG). When linkType is 400 Gbps, requestedLinkCount cannot exceed max_lag_size_400_gbps. |
| `name` | string | Output only. \[Output Only\] Name of the resource. |
| `peeringdbFacilityId` | string | Output only. \[Output Only\] The peeringdb identifier for this facility (corresponding with a netfac type in peeringdb). |
| `permittedConnections` | `array<InterconnectRemoteLocationPermittedConnections>` | Output only. \[Output Only\] Permitted connections. |
| `remoteService` | string | Output only. \[Output Only\] Indicates the service provider present at the remote location. Example values: "Amazon Web Services", "Microsoft Azure". |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `status` | string enum | Output only. \[Output Only\] The status of this InterconnectRemoteLocation, which can take one of the following values: - CLOSED: The InterconnectRemoteLocation is closed and is unavailable for provisioning new Cross-Cloud Interconnects. - AVAILABLE: The InterconnectRemoteLocation is available for provisioning new Cross-Cloud Interconnects. Values: `AVAILABLE`, `CLOSED`. |

### `InterconnectRemoteLocation` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Output only. \[Output Only\] The postal address of the Point of Presence, each line in the address is separated by a newline character. |
| `attachmentConfigurationConstraints` | InterconnectAttachmentConfigurationConstraints | Output only. \[Output Only\] Subset of fields from InterconnectAttachment's \|configurationConstraints\| field that apply to all attachments for this remote location. |
| `city` | string | Output only. \[Output Only\] Metropolitan area designator that indicates which city an interconnect is located. For example: "Chicago, IL", "Amsterdam, Netherlands". |
| `constraints` | InterconnectRemoteLocationConstraints | Output only. \[Output Only\] Constraints on the parameters for creating Cross-Cloud Interconnect and associated InterconnectAttachments. |
| `continent` | string enum | Output only. \[Output Only\] Continent for this location, which can take one of the following values: - AFRICA - ASIA_PAC - EUROPE - NORTH_AMERICA - SOUTH_AMERICA Values: `AFRICA`, `ASIA_PAC`, `EUROPE`, `NORTH_AMERICA`, `SOUTH_AMERICA`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Output only. \[Output Only\] An optional description of the resource. |
| `facilityProvider` | string | Output only. \[Output Only\] The name of the provider for this facility (e.g., EQUINIX). |
| `facilityProviderFacilityId` | string | Output only. \[Output Only\] A provider-assigned Identifier for this facility (e.g., Ashburn-DC1). |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#interconnectRemoteLocation for interconnect remote locations. |
| `lacp` | string enum | Output only. \[Output Only\] Link Aggregation Control Protocol (LACP) constraints, which can take one of the following values: LACP_SUPPORTED, LACP_UNSUPPORTED Values: `LACP_SUPPORTED`, `LACP_UNSUPPORTED`. |
| `maxLagSize100Gbps` | integer (int32) | Output only. \[Output Only\] The maximum number of 100 Gbps ports supported in a link aggregation group (LAG). When linkType is 100 Gbps, requestedLinkCount cannot exceed max_lag_size_100_gbps. |
| `maxLagSize10Gbps` | integer (int32) | Output only. \[Output Only\] The maximum number of 10 Gbps ports supported in a link aggregation group (LAG). When linkType is 10 Gbps, requestedLinkCount cannot exceed max_lag_size_10_gbps. |
| `maxLagSize400Gbps` | integer (int32) | Output only. \[Output Only\] The maximum number of 400 Gbps ports supported in a link aggregation group (LAG). When linkType is 400 Gbps, requestedLinkCount cannot exceed max_lag_size_400_gbps. |
| `name` | string | Output only. \[Output Only\] Name of the resource. |
| `peeringdbFacilityId` | string | Output only. \[Output Only\] The peeringdb identifier for this facility (corresponding with a netfac type in peeringdb). |
| `permittedConnections` | `array<InterconnectRemoteLocationPermittedConnections>` | Output only. \[Output Only\] Permitted connections. |
| `remoteService` | string | Output only. \[Output Only\] Indicates the service provider present at the remote location. Example values: "Amazon Web Services", "Microsoft Azure". |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `status` | string enum | Output only. \[Output Only\] The status of this InterconnectRemoteLocation, which can take one of the following values: - CLOSED: The InterconnectRemoteLocation is closed and is unavailable for provisioning new Cross-Cloud Interconnects. - AVAILABLE: The InterconnectRemoteLocation is available for provisioning new Cross-Cloud Interconnects. Values: `AVAILABLE`, `CLOSED`. |

### `InterconnectRemoteLocationConstraints` fields

| Field | Type | Description |
|---|---|---|
| `portPairRemoteLocation` | string enum | Output only. \[Output Only\] Port pair remote location constraints, which can take one of the following values: PORT_PAIR_UNCONSTRAINED_REMOTE_LOCATION, PORT_PAIR_MATCHING_REMOTE_LOCATION. Google Cloud API refers only to individual ports, but the UI uses this field when ordering a pair of ports, to prevent users from accidentally ordering something that is incompatible with their cloud provider. Specifically, when ordering a redundant pair of Cross-Cloud Interconnect ports, and one of them uses a remote location with portPairMatchingRemoteLocation set to matching, the UI requires that both ports use the same remote location. Values: `PORT_PAIR_MATCHING_REMOTE_LOCATION`, `PORT_PAIR_UNCONSTRAINED_REMOTE_LOCATION`. |
| `portPairVlan` | string enum | Output only. \[Output Only\] Port pair VLAN constraints, which can take one of the following values: PORT_PAIR_UNCONSTRAINED_VLAN, PORT_PAIR_MATCHING_VLAN Values: `PORT_PAIR_MATCHING_VLAN`, `PORT_PAIR_UNCONSTRAINED_VLAN`. |
| `subnetLengthRange` | InterconnectRemoteLocationConstraintsSubnetLengthRange | Output only. \[Output Only\] \[min-length, max-length\] The minimum and maximum value (inclusive) for the IPv4 subnet length. For example, an interconnectRemoteLocation for Azure has {min: 30, max: 30} because Azure requires /30 subnets. This range specifies the values supported by both cloud providers. Interconnect currently supports /29 and /30 IPv4 subnet lengths. If a remote cloud has no constraint on IPv4 subnet length, the range would thus be {min: 29, max: 30}. |

### `InterconnectRemoteLocationConstraintsSubnetLengthRange` fields

| Field | Type | Description |
|---|---|---|
| `max` | integer (int32) | — |
| `min` | integer (int32) | — |

### `InterconnectRemoteLocationList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InterconnectRemoteLocation>` (definitions by version: [`InterconnectRemoteLocation` (v1, preview, beta)](#interconnectremotelocation), [`InterconnectRemoteLocation` (alpha)](#interconnectremotelocation-alpha)) | A list of InterconnectRemoteLocation resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#interconnectRemoteLocationList for lists of interconnect remote locations. |
| `nextPageToken` | string | \[Output Only\] This token lets you get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `InterconnectRemoteLocationPermittedConnections` fields

| Field | Type | Description |
|---|---|---|
| `interconnectLocation` | string | Output only. \[Output Only\] URL of an Interconnect location that is permitted to connect to this Interconnect remote location. |

### `InterconnectsGetDiagnosticsResponse` fields

| Field | Type | Description |
|---|---|---|
| `result` | InterconnectDiagnostics | — |

### `InterconnectsGetMacsecConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `result` | InterconnectMacsecConfig | — |

### `InterconnectsSetNameRequest` fields

| Field | Type | Description |
|---|---|---|
| `currentName` | string | The current name of the interconnect. The name must be 1-63 characters long, and comply with RFC1035. |
| `name` | string | The new name of the interconnect. The name must be 1-63 characters long, and comply with RFC1035. |

### `InternalIpAddress` fields

| Field | Type | Description |
|---|---|---|
| `cidr` | string | IP CIDR address or range. |
| `owner` | string | The owner of the internal IP address. |
| `purpose` | string | The purpose of the internal IP address if applicable. |
| `region` | string | The region of the internal IP address if applicable. |
| `type` | string enum | The type of the internal IP address. Values: `PEER_RESERVED`, `PEER_USED`, `REMOTE_RESERVED`, `REMOTE_USED`, `RESERVED`, `SUBNETWORK`, `TYPE_UNSPECIFIED`. |

### `InternalIpOwner` fields

| Field | Type | Description |
|---|---|---|
| `ipCidrRange` | string | IP CIDR range being owned. |
| `owners` | `array<string>` | URLs of the IP owners of the IP CIDR range. |
| `systemOwned` | boolean | Whether this IP CIDR range is reserved for system use. |

### `Interval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `startTime` | string (google-datetime) | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |

### `IpAddressesList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InternalIpAddress>` | A list of InternalIpAddress resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#ipAddressesList for IP addresses lists. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `IpOwnerList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InternalIpOwner>` | A list of InternalIpOwner resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#ipOwnerList for lists of IP owners. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `Jwt` fields

| Field | Type | Description |
|---|---|---|
| `audiences` | `array<string>` | A JWT containing any of these audiences will be accepted. The service name will be accepted if audiences is empty. Examples: bookstore_android.apps.googleusercontent.com, bookstore_web.apps.googleusercontent.com |
| `issuer` | string | Identifies the issuer that issued the JWT, which is usually a URL or an email address. Examples: https://securetoken.google.com, 1234567-compute@developer.gserviceaccount.com |
| `jwksPublicKeys` | string | The provider's public key set to validate the signature of the JWT. |
| `jwtHeaders` | `array<JwtHeader>` | jwt_headers and jwt_params define where to extract the JWT from an HTTP request. If no explicit location is specified, the following default locations are tried in order: 1. The Authorization header using the Bearer schema. See `here `\_. Example: Authorization: Bearer . 2. `access_token` query parameter. See `this `\_ Multiple JWTs can be verified for a request. Each JWT has to be extracted from the locations its issuer specified or from the default locations. This field is set if JWT is sent in a request header. This field specifies the header name. For example, if `header=x-goog-iap-jwt-assertion`, the header format will be x-goog-iap-jwt-assertion: . |
| `jwtParams` | `array<string>` | This field is set if JWT is sent in a query parameter. This field specifies the query parameter name. For example, if jwt_params\[0\] is jwt_token, the JWT format in the query parameter is /path?jwt_token=. |

### `JwtHeader` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The HTTP header name. |
| `valuePrefix` | string | The value prefix. The value format is "value_prefix" For example, for "Authorization: Bearer ", value_prefix="Bearer " with a space at the end. |

### `License` fields

| Field | Type | Description |
|---|---|---|
| `allowedReplacementLicenses` | `array<string>` | Specifies licenseCodes of licenses that can replace this license. Note: such replacements are allowed even if removable_from_disk is false. |
| `appendableToDisk` | boolean | If true, this license can be appended to an existing disk's set of licenses. |
| `chargesUseFee` | boolean | \[Output Only\] Deprecated. This field no longer reflects whether a license charges a usage fee. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional textual description of the resource; provided by the client when the resource is created. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `incompatibleLicenses` | `array<string>` | Specifies licenseCodes of licenses that are incompatible with this license. If a license is incompatible with this license, it cannot be attached to the same disk or image. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#license for licenses. |
| `licenseCode` | string (uint64) | \[Output Only\] The unique code used to attach this license to images, snapshots, and disks. |
| `minimumRetention` | Duration | If set, this license will be unable to be removed or replaced once attached to a disk until the minimum_retention period has passed. |
| `multiTenantOnly` | boolean | If true, this license can only be used on VMs on multi tenant nodes. |
| `name` | string | Name of the resource. The name must be 1-63 characters long and comply withRFC1035. |
| `osLicense` | boolean | If true, indicates this is an OS license. Only one OS license can be attached to a disk or image at a time. |
| `params` | LicenseParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `removableFromDisk` | boolean | If true, this license can be removed from a disk's set of licenses, with no replacement license needed. |
| `requiredCoattachedLicenses` | `array<string>` | Specifies the set of permissible coattached licenseCodes of licenses that satisfy the coattachment requirement of this license. At least one license from the set must be attached to the same disk or image as this license. |
| `resourceRequirements` | LicenseResourceRequirements | \[Input Only\] Deprecated. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `soleTenantOnly` | boolean | If true, this license can only be used on VMs on sole tenant nodes. |
| `transferable` | boolean | If false, licenses will not be copied from the source resource when creating an image from a disk, disk from snapshot, or snapshot from disk. |
| `updateTimestamp` | string | Output only. \[Output Only\] Last update timestamp inRFC3339 text format. |

### `LicenseCode` fields

| Field | Type | Description |
|---|---|---|
| `allowedReplacementLicenses` | `array<string>` | Specifies licenseCodes of licenses that can replace this license. Note: such replacements are allowed even if removable_from_disk is false. |
| `appendableToDisk` | boolean | If true, this license can be appended to an existing disk's set of licenses. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Output only. \[Output Only\] Description of this License Code. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `incompatibleLicenses` | `array<string>` | Specifies licenseCodes of licenses that are incompatible with this license. If a license is incompatible with this license, it cannot be attached to the same disk or image. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#licenseCode for licenses. |
| `licenseAlias` | `array<LicenseCodeLicenseAlias>` | \[Output Only\] URL and description aliases of Licenses with the same License Code. |
| `minimumRetention` | Duration | If set, this license will be unable to be removed or replaced once attached to a disk until the minimum_retention period has passed. |
| `multiTenantOnly` | boolean | If true, this license can only be used on VMs on multi tenant nodes. |
| `name` | string | Output only. \[Output Only\] Name of the resource. The name is 1-20 characters long and must be a valid 64 bit integer. |
| `osLicense` | boolean | If true, indicates this is an OS license. Only one OS license can be attached to a disk or image at a time. |
| `removableFromDisk` | boolean | If true, this license can be removed from a disk's set of licenses, with no replacement license needed. |
| `requiredCoattachedLicenses` | `array<string>` | Specifies the set of permissible coattached licenseCodes of licenses that satisfy the coattachment requirement of this license. At least one license from the set must be attached to the same disk or image as this license. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `soleTenantOnly` | boolean | If true, this license can only be used on VMs on sole tenant nodes. |
| `state` | string enum | Output only. \[Output Only\] Current state of this License Code. Values: `DISABLED`, `ENABLED`, `RESTRICTED`, `STATE_UNSPECIFIED`, `TERMINATED`. |
| `transferable` | boolean | Output only. \[Output Only\] If true, the license will remain attached when creating images or snapshots from disks. Otherwise, the license is not transferred. |
| `updateTimestamp` | string | Output only. \[Output Only\] Last update timestamp inRFC3339 text format. |

### `LicenseCodeLicenseAlias` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. \[Output Only\] Description of this License Code. |
| `selfLink` | string | Output only. \[Output Only\] URL of license corresponding to this License Code. |

### `LicenseParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the license. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `LicenseResourceCommitment` fields

| Field | Type | Description |
|---|---|---|
| `amount` | string (int64) | The number of licenses you plan to purchase. |
| `coresPerLicense` | string | The number of cores per license. |
| `license` | string | The applicable license URI. |

### `LicenseResourceRequirements` fields

| Field | Type | Description |
|---|---|---|
| `minGuestCpuCount` | integer (int32) | \[Input Only\] Deprecated. This field no longer reflects the minimum number of guest cpus required to use the Instance. |
| `minMemoryMb` | integer (int32) | \[Input Only\] Deprecated. This field no longer reflects the minimum memory required to use the Instance. |

### `LicensesListResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<License>` | A list of License resources. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ListInstantSnapshotGroups` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<InstantSnapshotGroup>` | A list of InstantSnapshotGroup resources. |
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

### `ListSnapshotGroups` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<SnapshotGroup>` | A list of SnapshotGroup resources. |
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

### `ListVmExtensionStatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Output only. Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a VmExtensionPolicy. An up-to-date fingerprint must be provided in order to update the VmExtensionPolicy. To see the latest value of the fingerprint, make a get() request to retrieve a VmExtensionPolicy. |
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `array<VmExtensionState>` | Output only. A list of VM extension policy resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. Unreachable resources. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `ListVmExtensionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Output only. Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a VmExtensionPolicy. An up-to-date fingerprint must be provided in order to update the VmExtensionPolicy. To see the latest value of the fingerprint, make a get() request to retrieve a VmExtensionPolicy. |
| `id` | string | Output only. Unique identifier for the resource; defined by the server. |
| `items` | `array<VmExtension>` | Output only. A list of VM extensions. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | Output only. This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. Unreachable resources. |
| `warning` | object | Output only. Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `LocalDisk` fields

| Field | Type | Description |
|---|---|---|
| `diskCount` | integer (int32) | Specifies the number of such disks. |
| `diskSizeGb` | integer (int32) | Specifies the size of the disk in base-2 GB. |
| `diskType` | string | Specifies the desired disk type on the node. This disk type must be a local storage type (e.g.: local-ssd). Note that for nodeTemplates, this should be the name of the disk type and not its URL. |

### `LocalizedMessage` fields

| Field | Type | Description |
|---|---|---|
| `locale` | string | The locale used following the specification defined at https://www.rfc-editor.org/rfc/bcp/bcp47.txt. Examples are: "en-US", "fr-CH", "es-MX" |
| `message` | string | The localized error message in the above locale. |

### `LocationPolicy` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `map<string, LocationPolicyLocation>` (definitions by version: [`LocationPolicyLocation` (v1, preview, beta)](#locationpolicylocation), [`LocationPolicyLocation` (alpha)](#locationpolicylocation-alpha)) | Location configurations mapped by location name. Currently only zone names are supported and must be represented as valid internal URLs, such as zones/us-central1-a. The bulkInsert operation doesn't create instances in an AI zone, even if an AI zone is available in the specified region. For example, if you set a DENY preference for us-central1-a, Compute Engine will consider us-central1-b and us-central1-c for instance creation, but not us-central1-ai1a. Also, you can't use the locations\[\] configuration to allow instance creation in an AI zone. To include an AI zone in bulkInsert operations, use the locationPolicy.zones\[\] field. |
| `targetShape` | string enum | Strategy for distributing VMs across zones in a region. Values: `ANY`, `ANY_SINGLE_ZONE`, `BALANCED`. |
| `zones` | `array<LocationPolicyZoneConfiguration>` | The bulkInsert operation applies any preferences set in the locations field to the specific zones listed in the zones field if the same zones are specified in both fields. |

### `LocationPolicyLocation` fields

| Field | Type | Description |
|---|---|---|
| `constraints` | LocationPolicyLocationConstraints | Constraints that the caller requires on the result distribution in this zone. |
| `preference` | string enum | Preference for a given location. Set to either ALLOW orDENY. Values: `ALLOW`, `DENY`, `PREFERENCE_UNSPECIFIED`. |

### `LocationPolicyLocation` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `constraints` | LocationPolicyLocationConstraints | Constraints that the caller requires on the result distribution in this zone. |
| `names` | `array<string>` | Names of resources to be put in the location. Must contain unique, correct resource names. If used, targetShape must be left unset. |
| `preference` | string enum | Preference for a given location. Set to either ALLOW orDENY. Values: `ALLOW`, `DENY`, `PREFERENCE_UNSPECIFIED`. |

### `LocationPolicyLocationConstraints` fields

| Field | Type | Description |
|---|---|---|
| `maxCount` | integer (int32) | Maximum number of items that are allowed to be placed in this zone. The value must be non-negative. |

### `LocationPolicyZoneConfiguration` fields

| Field | Type | Description |
|---|---|---|
| `zone` | string | The URL of the zone. The zone must exist in the region where the request is called. Zones must be represented as valid partial URLs, such as zones/us-central1-a. |

### `MachineImage` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this machine image inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `guestFlush` | boolean | \[Input Only\] Whether to attempt an application consistent machine image by informing the OS to prepare for the snapshot process. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this machine image. The server defines this identifier. |
| `instanceProperties` | InstanceProperties (definitions by version: [`InstanceProperties` (v1)](./compute-6.md#instanceproperties), [`InstanceProperties` (preview)](./compute-6.md#instanceproperties-preview), [`InstanceProperties` (beta)](./compute-6.md#instanceproperties-beta)) | \[Output Only\] Properties of source instance |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#machineImage for machine image. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this machine image, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the machine image. |
| `labels` | `map<string, string>` | Labels to apply to this machine image. These can be later modified by the setLabels method. |
| `machineImageEncryptionKey` | CustomerEncryptionKey | Encrypts the machine image using acustomer-supplied encryption key. After you encrypt a machine image using a customer-supplied key, you must provide the same key if you use the machine image later. For example, you must provide the encryption key when you create an instance from the encrypted machine image in a future request. Customer-supplied encryption keys do not protect access to metadata of the machine image. If you do not provide an encryption key when creating the machine image, then the machine image will be encrypted using an automatically generated key and you do not need to provide a key to use the machine image later. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | MachineImageParams (definitions by version: [`MachineImageParams` (v1, beta, alpha)](#machineimageparams), [`MachineImageParams` (preview)](#machineimageparams-preview)) | Input only. \[Input Only\] Additional parameters that are passed in the request, but are not persisted in the resource. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `savedDisks` | `array<SavedDisk>` | Output only. An array of Machine Image specific properties for disks attached to the source instance |
| `selfLink` | string | Output only. \[Output Only\] The URL for this machine image. The server defines this URL. |
| `sourceDiskEncryptionKeys` | `array<SourceDiskEncryptionKey>` | \[Input Only\] Thecustomer-supplied encryption key of the disks attached to the source instance. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceInstance` | string | The source instance used to create the machine image. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance |
| `sourceInstanceProperties` | SourceInstanceProperties | Output only. \[Output Only\] DEPRECATED: Please use instance_properties instead for source instance related properties. New properties will not be added to this field. REST JSON field name of the replacement (a separate field with its own type; see its row): `instanceProperties` (`instance_properties` in the description). |
| `status` | string enum | Output only. \[Output Only\] The status of the machine image. One of the following values:INVALID, CREATING, READY,DELETING, and UPLOADING. Values: `CREATING`, `DELETING`, `INVALID`, `READY`, `UPLOADING`. |
| `storageLocations` | `array<string>` | The regional or multi-regional Cloud Storage bucket location where themachine image is stored. |
| `totalStorageBytes` | string (int64) | Output only. \[Output Only\] Total size of the storage used by the machine image. |

### `MachineImage` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] The creation timestamp for this machine image inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `guestFlush` | boolean | \[Input Only\] Whether to attempt an application consistent machine image by informing the OS to prepare for the snapshot process. |
| `id` | string (uint64) | Output only. \[Output Only\] A unique identifier for this machine image. The server defines this identifier. |
| `instanceProperties` | InstanceProperties (definition for this version: [`InstanceProperties` (alpha)](./compute-6.md#instanceproperties-alpha)) | \[Output Only\] Properties of source instance |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#machineImage for machine image. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this machine image, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels. To see the latest fingerprint, make get() request to the machine image. |
| `labels` | `map<string, string>` | Labels to apply to this machine image. These can be later modified by the setLabels method. |
| `machineImageEncryptionKey` | CustomerEncryptionKey | Encrypts the machine image using acustomer-supplied encryption key. After you encrypt a machine image using a customer-supplied key, you must provide the same key if you use the machine image later. For example, you must provide the encryption key when you create an instance from the encrypted machine image in a future request. Customer-supplied encryption keys do not protect access to metadata of the machine image. If you do not provide an encryption key when creating the machine image, then the machine image will be encrypted using an automatically generated key and you do not need to provide a key to use the machine image later. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | MachineImageParams (definition for this version: [`MachineImageParams` (v1, beta, alpha)](#machineimageparams)) | Input only. \[Input Only\] Additional parameters that are passed in the request, but are not persisted in the resource. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `savedDisks` | `array<SavedDisk>` | Output only. An array of Machine Image specific properties for disks attached to the source instance |
| `selfLink` | string | Output only. \[Output Only\] The URL for this machine image. The server defines this URL. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `sourceDiskEncryptionKeys` | `array<SourceDiskEncryptionKey>` | \[Input Only\] Thecustomer-supplied encryption key of the disks attached to the source instance. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceInstance` | string | The source instance used to create the machine image. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instances/instance - projects/project/zones/zone/instances/instance |
| `sourceInstanceProperties` | SourceInstanceProperties | Output only. \[Output Only\] DEPRECATED: Please use instance_properties instead for source instance related properties. New properties will not be added to this field. REST JSON field name of the replacement (a separate field with its own type; see its row): `instanceProperties` (`instance_properties` in the description). |
| `status` | string enum | Output only. \[Output Only\] The status of the machine image. One of the following values:INVALID, CREATING, READY,DELETING, and UPLOADING. Values: `CREATING`, `DELETING`, `INVALID`, `READY`, `UPLOADING`. |
| `storageLocations` | `array<string>` | The regional or multi-regional Cloud Storage bucket location where themachine image is stored. |
| `totalStorageBytes` | string (int64) | Output only. \[Output Only\] Total size of the storage used by the machine image. |

### `MachineImageList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<MachineImage>` (definitions by version: [`MachineImage` (v1, preview, beta)](./compute-7.md#machineimage), [`MachineImage` (alpha)](#machineimage-alpha)) | A list of MachineImage resources. |
| `kind` | string | Output only. \[Output Only\] The resource type, which is alwayscompute#machineImagesListResponse for machine image lists. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `MachineImageParams` fields

| Field | Type | Description |
|---|---|---|
| `excludedDisks` | `array<string>` | Input only. Specifies the list of disk device names that must be excluded from the new machine image. |
| `includedDisks` | `array<string>` | Input only. Specifies the list of disk device names that must be included with the new machine image. |
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the machine image. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `MachineImageParams` (preview) fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the machine image. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `MachineType` fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<object>` | \[Output Only\] A list of accelerator configurations assigned to this machine type. |
| `accelerators[].guestAcceleratorCount` | integer (int32) | Number of accelerator cards exposed to the guest. |
| `accelerators[].guestAcceleratorType` | string | The accelerator type resource name, not a full URL, e.g.nvidia-tesla-t4. |
| `architecture` | string enum | \[Output Only\] The architecture of the machine type. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `bundledLocalSsds` | BundledLocalSsds | \[Output Only\] The configuration of bundled local SSD for the machine type. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus)) | \[Output Only\] The deprecation status associated with this machine type. Only applicable if the machine type is unavailable. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `guestCpus` | integer (int32) | \[Output Only\] The number of virtual CPUs that are available to the instance. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `imageSpaceGb` | integer (int32) | \[Deprecated\] This property is deprecated and will never be populated with any relevant values. |
| `isSharedCpu` | boolean | \[Output Only\] Whether this machine type has a shared CPU. SeeShared-core machine types for more information. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#machineType for machine types. |
| `maximumPersistentDisks` | integer (int32) | \[Output Only\] Maximum persistent disks allowed. |
| `maximumPersistentDisksSizeGb` | string (int64) | \[Output Only\] Maximum total persistent disks size (GB) allowed. |
| `memoryMb` | integer (int32) | \[Output Only\] The amount of physical memory available to the instance, defined in MB. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `zone` | string | \[Output Only\] The name of the zone where the machine type resides, such as us-central1-a. |

### `MachineType` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<object>` | \[Output Only\] A list of accelerator configurations assigned to this machine type. |
| `accelerators[].guestAcceleratorCount` | integer (int32) | Number of accelerator cards exposed to the guest. |
| `accelerators[].guestAcceleratorType` | string | The accelerator type resource name, not a full URL, e.g.nvidia-tesla-t4. |
| `architecture` | string enum | \[Output Only\] The architecture of the machine type. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `bundledLocalSsds` | BundledLocalSsds | \[Output Only\] The configuration of bundled local SSD for the machine type. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this machine type. Only applicable if the machine type is unavailable. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `guestCpus` | integer (int32) | \[Output Only\] The number of virtual CPUs that are available to the instance. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `isSharedCpu` | boolean | \[Output Only\] Whether this machine type has a shared CPU. SeeShared-core machine types for more information. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#machineType for machine types. |
| `maximumPersistentDisks` | integer (int32) | \[Output Only\] Maximum persistent disks allowed. |
| `maximumPersistentDisksSizeGb` | string (int64) | \[Output Only\] Maximum total persistent disks size (GB) allowed. |
| `memoryMb` | integer (int32) | \[Output Only\] The amount of physical memory available to the instance, defined in MB. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `zone` | string | \[Output Only\] The name of the zone where the machine type resides, such as us-central1-a. |

### `MachineType` (beta) fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<object>` | \[Output Only\] A list of accelerator configurations assigned to this machine type. |
| `accelerators[].guestAcceleratorCount` | integer (int32) | Number of accelerator cards exposed to the guest. |
| `accelerators[].guestAcceleratorType` | string | The accelerator type resource name, not a full URL, e.g.nvidia-tesla-t4. |
| `architecture` | string enum | \[Output Only\] The architecture of the machine type. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `bundledLocalSsds` | BundledLocalSsds | \[Output Only\] The configuration of bundled local SSD for the machine type. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definition for this version: [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this machine type. Only applicable if the machine type is unavailable. |
| `description` | string | \[Output Only\] An optional textual description of the resource. |
| `guestCpus` | integer (int32) | \[Output Only\] The number of virtual CPUs that are available to the instance. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `isSharedCpu` | boolean | \[Output Only\] Whether this machine type has a shared CPU. SeeShared-core machine types for more information. |
| `kind` | string | Output only. \[Output Only\] The type of the resource. Alwayscompute#machineType for machine types. |
| `maximumPersistentDisks` | integer (int32) | \[Output Only\] Maximum persistent disks allowed. |
| `maximumPersistentDisksSizeGb` | string (int64) | \[Output Only\] Maximum total persistent disks size (GB) allowed. |
| `memoryMb` | integer (int32) | \[Output Only\] The amount of physical memory available to the instance, defined in MB. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `zone` | string | \[Output Only\] The name of the zone where the machine type resides, such as us-central1-a. |

### `MachineTypeAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, MachineTypesScopedList>` | A list of MachineTypesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#machineTypeAggregatedList for aggregated lists of machine types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the official docs (the Discovery text above is verbatim): the `encryption` description of `InterconnectAttachmentGroupsCreateMembersInterconnectAttachmentInput` (compute `alpha` Discovery document) names the default, unencrypted value `alpha`, but the field's enum is `IPSEC` and `NONE` only; the `enumDescriptions` entry for `NONE` reads "This is the default value, which means the Interconnect Attachment will carry unencrypted traffic", so the unencrypted default is `NONE`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `InterconnectAttachment.googleReferenceId` (alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `Jwt` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `JwtHeader` (alpha) (the schema; its Discovery description). The Discovery document states no replacement.
- Deprecated: `MachineImage.sourceInstanceProperties` (v1, preview, beta) (its Discovery description). Replacement or status stated in the description: "\[Output Only\] DEPRECATED: Please use instance_properties instead for source instance related properties." REST JSON field name of the replacement (a separate field with its own type; see its row): `instanceProperties` (`instance_properties` in the description).
- Deprecated: `MachineImage.sourceInstanceProperties` (alpha) (its Discovery description). Replacement or status stated in the description: "\[Output Only\] DEPRECATED: Please use instance_properties instead for source instance related properties." REST JSON field name of the replacement (a separate field with its own type; see its row): `instanceProperties` (`instance_properties` in the description).
- Deprecated: `MachineType.imageSpaceGb` (v1, preview) (its Discovery description). The Discovery document states no replacement.
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
