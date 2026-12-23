---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 9/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L131269-L131279 (shape `ReservedCapacityAllocationStrategy`, lines 131269-131279 of the model file, verbatim):

```json
    "com.amazonaws.ec2#ReservedCapacityAllocationStrategy": {
      "type": "enum",
      "members": {
        "PRIORITIZED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "prioritized"
          }
        }
      }
    },
```

## Options / Props

### AdditionalDetail

- Kind: structure
- Describes an additional detail for a path analysis. For more information, see [Reachability Analyzer additional detail codes](https://docs.aws.amazon.com/vpc/latest/reachability/additional-detail-codes.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalDetailType` | string | no |  | The additional detail code. |
| `Component` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The path component. |
| `VpcEndpointService` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The VPC endpoint service. |
| `RuleOptions` | list<[RuleOption](shapes-9.md#ruleoption)> | no |  | The rule options. |
| `RuleGroupTypePairs` | list<[RuleGroupTypePair](shapes-9.md#rulegrouptypepair)> | no |  | The rule group type. |
| `RuleGroupRuleOptionsPairs` | list<[RuleGroupRuleOptionsPair](shapes-9.md#rulegroupruleoptionspair)> | no |  | The rule options. |
| `ServiceName` | string | no |  | The name of the VPC endpoint service. |
| `LoadBalancers` | list<[AnalysisComponent](shapes-1.md#analysiscomponent)> | no |  | The load balancers. |

### AttributeSummary

- Kind: structure
- A summary report for the attribute across all Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the attribute. |
| `MostFrequentValue` | string | no |  | The configuration value that is most frequently observed for the attribute. |
| `NumberOfMatchedAccounts` | integer | no |  | The number of accounts with the same configuration value for the attribute that is most frequently observed. |
| `NumberOfUnmatchedAccounts` | integer | no |  | The number of accounts with a configuration value different from the most frequently observed value for the attribute. |
| `RegionalSummaries` | list<[RegionalSummary](shapes-9.md#regionalsummary)> | no |  | The summary report for each Region for the attribute. |

### CapacityManagerDimension

- Kind: structure
- Represents dimension values for capacity metrics, including resource identifiers, geographic information, and reservation details used for grouping and filtering capacity data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceRegion` | string | no |  | The Amazon Web Services Region where the capacity resource is located. |
| `AvailabilityZoneId` | string | no |  | The unique identifier of the Availability Zone where the capacity resource is located. |
| `AccountId` | string | no |  | The Amazon Web Services account ID that owns the capacity resource. |
| `AccountName` | string | no |  | The name of the Amazon Web Services account that owns the capacity resource. This dimension is only available when Organizations access is enabled for Capacity Manager. |
| `InstanceFamily` | string | no |  | The EC2 instance family of the capacity resource. |
| `InstanceType` | string | no |  | The specific EC2 instance type of the capacity resource. |
| `InstancePlatform` | string | no |  | The platform or operating system of the instance. |
| `ReservationArn` | string | no |  | The Amazon Resource Name (ARN) of the capacity reservation. This provides a unique identifier that can be used across Amazon Web Services services to reference the specific reservation. |
| `ReservationId` | string | no |  | The unique identifier of the capacity reservation. |
| `ReservationType` | [ReservationType](shapes-9.md#reservationtype) | no |  | The type of capacity reservation. |
| `ReservationCreateTimestamp` | timestamp | no |  | The timestamp when the capacity reservation was originally created, in milliseconds since epoch. This differs from the start timestamp as reservations can be created before they become active. |
| `ReservationStartTimestamp` | timestamp | no |  | The timestamp when the capacity reservation becomes active and available for use, in milliseconds since epoch. This is when the reservation begins providing capacity. |
| `ReservationEndTimestamp` | timestamp | no |  | The timestamp when the capacity reservation expires and is no longer available, in milliseconds since epoch. After this time, the reservation will not provide any capacity. |
| `ReservationEndDateType` | [ReservationEndDateType](shapes-9.md#reservationenddatetype) | no |  | The type of end date for the capacity reservation. This indicates whether the reservation has a fixed end date, is open-ended, or follows a specific termination pattern. |
| `Tenancy` | [CapacityTenancy](shapes-2.md#capacitytenancy) | no |  | The tenancy of the EC2 instances associated with this capacity dimension. Valid values are 'default' for shared tenancy, 'dedicated' for dedicated instances, or 'host' for dedicated hosts. |
| `ReservationState` | [ReservationState](shapes-9.md#reservationstate) | no |  | The current state of the capacity reservation. |
| `ReservationInstanceMatchCriteria` | string | no |  | The instance matching criteria for the capacity reservation, determining how instances are matched to the reservation. |
| `ReservationUnusedFinancialOwner` | string | no |  | The Amazon Web Services account ID that is financially responsible for unused capacity reservation costs. |
| `Tags` | list<[CapacityManagerTagDimension](shapes-1.md#capacitymanagertagdimension)> | no |  | The tags associated with the capacity resource, represented as key-value pairs. Only tags that have been activated for monitoring via `UpdateCapacityManagerMonitoredTagKeys` are included. |

### DeleteLaunchTemplateVersionsResponseErrorItem

- Kind: structure
- Describes a launch template version that could not be deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template. |
| `LaunchTemplateName` | string | no |  | The name of the launch template. |
| `VersionNumber` | long | no |  | The version number of the launch template. |
| `ResponseError` | [ResponseError](shapes-9.md#responseerror) | no |  | Information about the error. |

### InstanceSecondaryInterface

- Kind: structure
- Describes a secondary interface attached to an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [InstanceSecondaryInterfaceAttachment](shapes-4.md#instancesecondaryinterfaceattachment) | no |  | The attachment information for the secondary interface. |
| `MacAddress` | string | no |  | The MAC address of the secondary interface. |
| `SecondaryInterfaceId` | string | no |  | The ID of the secondary interface. |
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the secondary interface. |
| `PrivateIpAddresses` | list<[InstanceSecondaryInterfacePrivateIpAddress](shapes-4.md#instancesecondaryinterfaceprivateipaddress)> | no |  | The private IPv4 addresses associated with the secondary interface. |
| `SourceDestCheck` | boolean | no |  | Indicates whether source/destination checking is enabled. |
| `Status` | [SecondaryInterfaceStatus](shapes-9.md#secondaryinterfacestatus) | no |  | The status of the secondary interface. |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `SecondaryNetworkId` | string | no |  | The ID of the secondary network. |
| `InterfaceType` | [SecondaryInterfaceType](shapes-9.md#secondaryinterfacetype) | no |  | The type of secondary interface. |
| `Ipv6Addresses` | list<[InstanceSecondaryInterfaceIpv6Address](shapes-4.md#instancesecondaryinterfaceipv6address)> | no |  | The IPv6 addresses associated with the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. A secondary interface in an IPv6 secondary subnet has only IPv6 addresses. |
| `VlanMode` | [SecondaryInterfaceVlanMode](shapes-9.md#secondaryinterfacevlanmode) | no |  | The VLAN mode of the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |

### InstanceSecondaryInterfaceSpecificationRequest

- Kind: structure
- Describes a secondary interface specification for launching an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Indicates whether the secondary interface is deleted when the instance is terminated.<br>The only supported value for this field is `true`. |
| `DeviceIndex` | integer | no |  | The device index for the secondary interface attachment. |
| `PrivateIpAddresses` | list<[InstanceSecondaryInterfacePrivateIpAddressRequest](shapes-4.md#instancesecondaryinterfaceprivateipaddressrequest)> | no |  | The private IPv4 addresses to assign to the secondary interface. |
| `PrivateIpAddressCount` | integer | no |  | The number of private IPv4 addresses to assign to the secondary interface. |
| `Ipv6Addresses` | list<[InstanceSecondaryInterfaceIpv6AddressRequest](shapes-4.md#instancesecondaryinterfaceipv6addressrequest)> | no |  | The IPv6 addresses to assign to the secondary interface. You can specify this parameter only for a secondary interface in an IPv6 secondary subnet. You can't specify both `Ipv6Addresses` and `Ipv6AddressCount`. Supported only for `virtual-edge` secondary networks. |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to assign to the secondary interface. The value must be greater than 0. You can specify this parameter only for a secondary interface in an IPv6 secondary subnet. You can't specify both `Ipv6Addresses` and `Ipv6AddressCount`. Supported only for `virtual-edge` secondary networks. |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `InterfaceType` | [SecondaryInterfaceType](shapes-9.md#secondaryinterfacetype) | no |  | The type of secondary interface. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. The network card must support secondary interfaces. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues to create for the secondary interface. The value must be a power of 2 and can't exceed the maximum for each interface. The total for the interfaces on a network card can't exceed the network card's maximum. If you don't specify a value, Amazon EC2 uses the network card's default. Supported only for `virtual-edge` secondary networks. |
| `VlanMode` | [SecondaryInterfaceVlanMode](shapes-9.md#secondaryinterfacevlanmode) | no |  | The VLAN mode of the secondary interface. Required for secondary interfaces in `virtual-edge` secondary networks, and not supported for secondary interfaces in `rdma` secondary networks. |

### IpamPrefixListResolverRuleConditionRequest

- Kind: structure
- Describes a condition used when creating or modifying resolver rules.<br>CIDR selection rules define the business logic for selecting CIDRs from IPAM. If a CIDR matches any of the rules, it will be included. If a rule has multiple conditions, the CIDR has to match every condition of that rule. You can create a prefix list resolver without any CIDR selection rules, but it will generate empty versions (containing no CIDRs) until you add rules.<br>There are three rule types. Only 2 of the 3 rule types support conditions - IPAM pool CIDR and Scope resource CIDR. Static CIDR rules cannot have conditions.<br>- Static CIDR: A fixed list of CIDRs that do not change (like a manual list replicated across Regions)<br>- IPAM pool CIDR: CIDRs from specific IPAM pools (like all CIDRs from your IPAM production pool)<br>If you choose this option, choose the following:<br>- IPAM scope: Select the IPAM scope to search for resources<br>- Conditions:<br>- Property<br>- IPAM pool ID: Select an IPAM pool that contains the resources<br>- CIDR (like 10.24.34.0/23)<br>- Operation: Equals/Not equals<br>- Value: The value on which to match the condition<br>- Scope resource CIDR: CIDRs from Amazon Web Services resources like VPCs, subnets, EIPs within an IPAM scope<br>If you choose this option, choose the following:<br>- IPAM scope: Select the IPAM scope to search for resources<br>- Resource type: Select a resource, like a VPC or subnet.<br>- Conditions:<br>- Property:<br>- Resource ID: The unique ID of a resource (like vpc-1234567890abcdef0)<br>- Resource owner (like 111122223333)<br>- Resource region (like us-east-1)<br>- Resource tag (like key: name, value: dev-vpc-1)<br>- CIDR (like 10.24.34.0/23)<br>- Operation: Equals/Not equals<br>- Value: The value on which to match the condition

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | [IpamPrefixListResolverRuleConditionOperation](shapes-6.md#ipamprefixlistresolverruleconditionoperation) | yes |  | The operation to perform when evaluating this condition. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool to match against. This condition selects CIDRs that belong to the specified IPAM pool. |
| `ResourceId` | string | no |  | The ID of the Amazon Web Services resource to match against. This condition selects CIDRs associated with the specified resource. |
| `ResourceOwner` | string | no |  | The Amazon Web Services account ID that owns the resources to match against. This condition selects CIDRs from resources owned by the specified account. |
| `ResourceRegion` | string | no |  | The Amazon Web Services Region where the resources are located. This condition selects CIDRs from resources in the specified Region. |
| `ResourceTag` | [RequestIpamResourceTag](shapes-9.md#requestipamresourcetag) | no |  | A tag key-value pair to match against. This condition selects CIDRs from resources that have the specified tag. |
| `Cidr` | string | no |  | A CIDR block to match against. This condition selects CIDRs that fall within or match the specified CIDR range. |

### IpamPrefixListResolverRuleRequest

- Kind: structure
- Describes a CIDR selection rule to include in a request. This is used when creating or modifying resolver rules.<br>CIDR selection rules define the business logic for selecting CIDRs from IPAM. If a CIDR matches any of the rules, it will be included. If a rule has multiple conditions, the CIDR has to match every condition of that rule. You can create a prefix list resolver without any CIDR selection rules, but it will generate empty versions (containing no CIDRs) until you add rules.<br>There are three rule types. Only 2 of the 3 rule types support conditions - IPAM pool CIDR and Scope resource CIDR. Static CIDR rules cannot have conditions.<br>- Static CIDR: A fixed list of CIDRs that do not change (like a manual list replicated across Regions)<br>- IPAM pool CIDR: CIDRs from specific IPAM pools (like all CIDRs from your IPAM production pool)<br>If you choose this option, choose the following:<br>- IPAM scope: Select the IPAM scope to search for resources<br>- Conditions:<br>- Property<br>- IPAM pool ID: Select an IPAM pool that contains the resources<br>- CIDR (like 10.24.34.0/23)<br>- Operation: Equals/Not equals<br>- Value: The value on which to match the condition<br>- Scope resource CIDR: CIDRs from Amazon Web Services resources like VPCs, subnets, EIPs within an IPAM scope<br>If you choose this option, choose the following:<br>- IPAM scope: Select the IPAM scope to search for resources<br>- Resource type: Select a resource, like a VPC or subnet.<br>- Conditions:<br>- Property:<br>- Resource ID: The unique ID of a resource (like vpc-1234567890abcdef0)<br>- Resource owner (like 111122223333)<br>- Resource region (like us-east-1)<br>- Resource tag (like key: name, value: dev-vpc-1)<br>- CIDR (like 10.24.34.0/23)<br>- Operation: Equals/Not equals<br>- Value: The value on which to match the condition

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleType` | [IpamPrefixListResolverRuleType](shapes-6.md#ipamprefixlistresolverruletype) | yes |  | The type of CIDR selection rule. Valid values include `include` for selecting CIDRs that match the conditions, and `exclude` for excluding CIDRs that match the conditions. |
| `StaticCidr` | string | no |  | A fixed list of CIDRs that do not change (like a manual list replicated across Regions). |
| `IpamScopeId` | string | no |  | The ID of the IPAM scope from which to select CIDRs. This determines whether to select from public or private IP address space. |
| `ResourceType` | [IpamResourceType](shapes-6.md#ipamresourcetype) | no |  | For rules of type `ipam-resource-cidr`, this is the resource type. |
| `Conditions` | list<[IpamPrefixListResolverRuleConditionRequest](shapes-9.md#ipamprefixlistresolverruleconditionrequest)> | no |  | The conditions that determine which CIDRs are selected by this rule. Conditions specify criteria such as resource type, tags, account IDs, and Regions. |

### LaunchTemplateInstanceSecondaryInterfaceSpecification

- Kind: structure
- Describes a secondary interface specification in a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Indicates whether the secondary interface is deleted when the instance is terminated.<br>The only supported value for this field is `true`. |
| `DeviceIndex` | integer | no |  | The device index for the secondary interface attachment. |
| `PrivateIpAddresses` | list<[SecondaryInterfacePrivateIpAddressSpecification](shapes-9.md#secondaryinterfaceprivateipaddressspecification)> | no |  | The private IPv4 addresses to assign to the secondary interface.<br>If you specify `privateIpAddresses` you cannot specify `privateIpAddressCount` |
| `PrivateIpAddressCount` | integer | no |  | The number of private IPv4 addresses to assign to the secondary interface.<br>If you specify `privateIpAddressCount` you cannot specify `privateIpAddresses` |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `InterfaceType` | [SecondaryInterfaceType](shapes-9.md#secondaryinterfacetype) | no |  | The type of secondary interface. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `Ipv6Addresses` | list<[LaunchTemplateSecondaryInterfaceIpv6Address](shapes-7.md#launchtemplatesecondaryinterfaceipv6address)> | no |  | The IPv6 addresses to assign to the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to assign to the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues to create for the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |
| `VlanMode` | [SecondaryInterfaceVlanMode](shapes-9.md#secondaryinterfacevlanmode) | no |  | The VLAN mode of the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |

### LaunchTemplateInstanceSecondaryInterfaceSpecificationRequest

- Kind: structure
- Describes a secondary interface specification for a launch template request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Indicates whether the secondary interface is deleted when the instance is terminated.<br>The only supported value for this field is `true`. |
| `DeviceIndex` | integer | no |  | The device index for the secondary interface attachment. |
| `PrivateIpAddresses` | list<[SecondaryInterfacePrivateIpAddressSpecificationRequest](shapes-9.md#secondaryinterfaceprivateipaddressspecificationrequest)> | no |  | The private IPv4 addresses to assign to the secondary interface. |
| `PrivateIpAddressCount` | integer | no |  | The number of private IPv4 addresses to assign to the secondary interface. |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `InterfaceType` | [SecondaryInterfaceType](shapes-9.md#secondaryinterfacetype) | no |  | The type of secondary interface. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `Ipv6Addresses` | list<[LaunchTemplateSecondaryInterfaceIpv6AddressRequest](shapes-7.md#launchtemplatesecondaryinterfaceipv6addressrequest)> | no |  | The IPv6 addresses to assign to the secondary interface. When you launch an instance from the launch template, the same rules apply as for `Ipv6Addresses` in InstanceSecondaryInterfaceSpecificationRequest. |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to assign to the secondary interface. When you launch an instance from the launch template, the same rules apply as for `Ipv6AddressCount` in InstanceSecondaryInterfaceSpecificationRequest. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues to create for the secondary interface. When you launch an instance from the launch template, the same rules apply as for `EnaQueueCount` in InstanceSecondaryInterfaceSpecificationRequest. |
| `VlanMode` | [SecondaryInterfaceVlanMode](shapes-9.md#secondaryinterfacevlanmode) | no |  | The VLAN mode of the secondary interface. When you launch an instance from the launch template, the same rules apply as for `VlanMode` in InstanceSecondaryInterfaceSpecificationRequest. |

### MetricDataResult

- Kind: structure
- Contains a single data point from a capacity metrics query, including the dimension values, timestamp, and metric values for that specific combination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimension` | [CapacityManagerDimension](shapes-9.md#capacitymanagerdimension) | no |  | The dimension values that identify this specific data point, such as account ID, region, and instance family. |
| `Timestamp` | timestamp | no |  | The timestamp for this data point, indicating when the capacity usage occurred. |
| `MetricValues` | list<[MetricValue](shapes-7.md#metricvalue)> | no |  | The metric values and statistics for this data point, containing the actual capacity usage numbers. |

### NetworkAclEntry

- Kind: structure
- Describes an entry in a network ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no |  | The IPv4 network range to allow or deny, in CIDR notation. |
| `Egress` | boolean | no |  | Indicates whether the rule is an egress rule (applied to traffic leaving the subnet). |
| `IcmpTypeCode` | [IcmpTypeCode](shapes-4.md#icmptypecode) | no |  | ICMP protocol: The ICMP type and code. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 network range to allow or deny, in CIDR notation. |
| `PortRange` | [PortRange](shapes-8.md#portrange) | no |  | TCP or UDP protocols: The range of ports the rule applies to. |
| `Protocol` | string | no |  | The protocol number. A value of "-1" means all protocols. |
| `RuleAction` | [RuleAction](shapes-9.md#ruleaction) | no |  | Indicates whether to allow or deny the traffic that matches the rule. |
| `RuleNumber` | integer | no |  | The rule number for the entry. ACL entries are processed in ascending order by rule number. |

### PathRequestFilter

- Kind: structure
- Describes a set of filters for a path analysis. Use path filters to scope the analysis when there can be multiple resulting paths.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAddress` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The source IPv4 address. |
| `SourcePortRange` | [RequestFilterPortRange](shapes-9.md#requestfilterportrange) | no |  | The source port range. |
| `DestinationAddress` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The destination IPv4 address. |
| `DestinationPortRange` | [RequestFilterPortRange](shapes-9.md#requestfilterportrange) | no |  | The destination port range. |

### PathStatement

- Kind: structure
- Describes a path statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PacketHeaderStatement` | [PacketHeaderStatement](shapes-8.md#packetheaderstatement) | no |  | The packet header statement. |
| `ResourceStatement` | [ResourceStatement](shapes-9.md#resourcestatement) | no |  | The resource statement. |

### PathStatementRequest

- Kind: structure
- Describes a path statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PacketHeaderStatement` | [PacketHeaderStatementRequest](shapes-8.md#packetheaderstatementrequest) | no |  | The packet header statement. |
| `ResourceStatement` | [ResourceStatementRequest](shapes-9.md#resourcestatementrequest) | no |  | The resource statement. |

### ReferencedSecurityGroup

- Kind: structure
- Describes the security group that is referenced in the security group rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The ID of the security group. |
| `PeeringStatus` | string | no |  | The status of a VPC peering connection, if applicable. |
| `UserId` | string | no |  | The Amazon Web Services account ID. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `VpcPeeringConnectionId` | string | no |  | The ID of the VPC peering connection (if applicable). |

### Region

- Kind: structure
- Describes a Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInStatus` | string | no |  | The Region opt-in status. The possible values are `opt-in-not-required`, `opted-in`, and `not-opted-in`. |
| `Geography` | list<[RegionGeography](shapes-9.md#regiongeography)> | no |  | The geography information for the Region. The geography is returned as a list. |
| `RegionName` | string | no |  | The name of the Region. |
| `Endpoint` | string | no |  | The Region service endpoint. |

### RegionGeography

- Kind: structure
- Describes the geography information for a Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the geography, for example, `United States of America`. |

### RegionalSummary

- Kind: structure
- A summary report for the attribute for a Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The Amazon Web Services Region. |
| `NumberOfMatchedAccounts` | integer | no |  | The number of accounts in the Region with the same configuration value for the attribute that is most frequently observed. |
| `NumberOfUnmatchedAccounts` | integer | no |  | The number of accounts in the Region with a configuration value different from the most frequently observed value for the attribute. |

### RegisterInstanceTagAttributeRequest

- Kind: structure
- Information about the tag keys to register for the current Region. You can either specify individual tag keys or register all tag keys in the current Region. You must specify either `IncludeAllTagsOfInstance` or `InstanceTagKeys` in the request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeAllTagsOfInstance` | boolean | no |  | Indicates whether to register all tag keys in the current Region. Specify `true` to register all tag keys. |
| `InstanceTagKeys` | list<string> | no |  | The tag keys to register. |

### RemoveIpamOperatingRegion

- Kind: structure
- Remove an operating Region from an IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions.<br>For more information about operating Regions, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the Amazon VPC IPAM User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The name of the operating Region you want to remove. |

### RemoveIpamOrganizationalUnitExclusion

- Kind: structure
- Remove an Organizational Unit (OU) exclusion to your IPAM. If your IPAM is integrated with Amazon Web Services Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts in that OU exclusion. There is a limit on the number of exclusions you can create. For more information, see [Quotas for your IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationsEntityPath` | string | no |  | An Amazon Web Services Organizations entity path. Build the path for the OU(s) using Amazon Web Services Organizations IDs separated by a `/`. Include all child OUs by ending the path with `/*`.<br>- Example 1<br>- Path to a child OU: `o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-ghi0-awsccccc/ou-jkl0-awsddddd/`<br>- In this example, `o-a1b2c3d4e5` is the organization ID, `r-f6g7h8i9j0example` is the root ID , `ou-ghi0-awsccccc` is an OU ID, and `ou-jkl0-awsddddd` is a child OU ID.<br>- IPAM will not manage the IP addresses in accounts in the child OU.<br>- Example 2<br>- Path where all child OUs will be part of the exclusion: `o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-ghi0-awsccccc/*`<br>- In this example, IPAM will not manage the IP addresses in accounts in the OU (`ou-ghi0-awsccccc`) or in accounts in any OUs that are children of the OU.<br>For more information on how to construct an entity path, see [Understand the Amazon Web Services Organizations entity path](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data-orgs.html#access_policies_access-advisor-viewing-orgs-entity-path) in the Amazon Web Services Identity and Access Management User Guide. |

### RemovePrefixListEntry

- Kind: structure
- An entry for a prefix list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | The CIDR block. |

### ReplaceRootVolumeTaskState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `in-progress` |  |
| `failing` |  |
| `succeeded` |  |
| `failed` |  |
| `failed-detached` |  |

### ReplacementStrategy

- Kind: enum

| Value | Description |
|---|---|
| `launch` |  |
| `launch-before-terminate` |  |

### ReportInstanceReasonCodes

- Kind: enum

| Value | Description |
|---|---|
| `instance-stuck-in-state` |  |
| `unresponsive` |  |
| `not-accepting-credentials` |  |
| `password-not-available` |  |
| `performance-network` |  |
| `performance-instance-store` |  |
| `performance-ebs-volume` |  |
| `performance-other` |  |
| `other` |  |

### ReportState

- Kind: enum

| Value | Description |
|---|---|
| `running` |  |
| `cancelled` |  |
| `complete` |  |
| `error` |  |

### ReportStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `impaired` |  |

### RequestFilterPortRange

- Kind: structure
- Describes a port range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no | range 0..65535 | The first port in the range. |
| `ToPort` | integer | no | range 0..65535 | The last port in the range. |

### RequestIpamResourceTag

- Kind: structure
- A tag on an IPAM resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `Value` | string | no |  | The value for the tag. |

### ReservationEndDateType

- Kind: enum

| Value | Description |
|---|---|
| `limited` |  |
| `unlimited` |  |

### ReservationFleetInstanceSpecification

- Kind: structure
- Information about an instance type to use in a Capacity Reservation Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type for which the Capacity Reservation Fleet reserves capacity. |
| `InstancePlatform` | [CapacityReservationInstancePlatform](shapes-2.md#capacityreservationinstanceplatform) | no |  | The type of operating system for which the Capacity Reservation Fleet reserves capacity. |
| `Weight` | double | no | range 0.001..99.999 | The number of capacity units provided by the specified instance type. This value, together with the total target capacity that you specify for the Fleet determine the number of instances for which the Fleet reserves capacity. Both values are based on units that make sense for your workload. For more information, see [Total target capacity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#target-capacity) in the Amazon EC2 User Guide. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which the Capacity Reservation Fleet reserves the capacity. A Capacity Reservation Fleet can't span Availability Zones. All instance type specifications that you specify for the Fleet must use the same Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which the Capacity Reservation Fleet reserves the capacity. A Capacity Reservation Fleet can't span Availability Zones. All instance type specifications that you specify for the Fleet must use the same Availability Zone. |
| `EbsOptimized` | boolean | no |  | Indicates whether the Capacity Reservation Fleet supports EBS-optimized instances types. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using EBS-optimized instance types. |
| `Priority` | integer | no | range 0.. | The priority to assign to the instance type. This value is used to determine which of the instance types specified for the Fleet should be prioritized for use. A lower value indicates a high priority. For more information, see [Instance type priority](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#instance-priority) in the Amazon EC2 User Guide. |

### ReservationState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `expired` |  |
| `cancelled` |  |
| `scheduled` |  |
| `pending` |  |
| `failed` |  |
| `delayed` |  |
| `unsupported` |  |
| `payment-pending` |  |
| `payment-failed` |  |
| `retired` |  |

### ReservationType

- Kind: enum

| Value | Description |
|---|---|
| `capacity-block` |  |
| `odcr` |  |

### ReservationValue

- Kind: structure
- The cost associated with the Reserved Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HourlyPrice` | string | no |  | The hourly rate of the reservation. |
| `RemainingTotalValue` | string | no |  | The balance of the total value (the sum of remainingUpfrontValue + hourlyPrice \* number of hours remaining). |
| `RemainingUpfrontValue` | string | no |  | The remaining upfront cost of the reservation. |

### ReservedCapacityAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `prioritized` |  |

### ReservedCapacityFallbackMarketType

- Kind: enum

| Value | Description |
|---|---|
| `on-demand` |  |

### ReservedCapacityFallbackOptions

- Kind: structure
- Describes the fallback behavior for an EC2 Fleet that uses reserved capacity when the reserved capacity is not enough to meet the target capacity. If you don't specify fallback options, EC2 Fleet does not fall back to any other market type after the specified reservation types are exhausted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarketTypes` | list<[ReservedCapacityFallbackMarketType](shapes-9.md#reservedcapacityfallbackmarkettype)> | no |  | The instance purchasing options to fall back to when the reserved capacity is not enough to meet the target capacity. The only supported value is `on-demand`, which launches On-Demand Instances to fulfill the remaining target capacity. |

### ReservedCapacityFallbackOptionsRequest

- Kind: structure
- Describes the fallback behavior for an EC2 Fleet that uses reserved capacity when the reserved capacity is not enough to meet the target capacity. If you don't specify fallback options, EC2 Fleet does not fall back to any other market type after the specified reservation types are exhausted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarketTypes` | list<[ReservedCapacityFallbackMarketType](shapes-9.md#reservedcapacityfallbackmarkettype)> | no |  | The instance purchasing options to fall back to when the reserved capacity is not enough to meet the target capacity. The only supported value is `on-demand`, which launches On-Demand Instances to fulfill the remaining target capacity. |

### ReservedCapacityOptions

- Kind: structure
- Defines EC2 Fleet preferences for utilizing reserved capacity when `DefaultTargetCapacityType` is set to `reserved-capacity`. EC2 Fleet can fulfill reserved capacity using On-Demand Capacity Reservations, Capacity Blocks for ML, and interruptible Capacity Reservations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [ReservedCapacityAllocationStrategy](shapes-9.md#reservedcapacityallocationstrategy) | no |  | The strategy that determines the order in which EC2 Fleet launches instances across the reservation types that you specify. The only supported value is `prioritized`, which launches instances in the priority order that you specify in your launch template overrides. If you don't specify an allocation strategy, instances are launched in a random order. |
| `ReservationTypes` | list<[FleetReservationType](shapes-3.md#fleetreservationtype)> | no |  | The types of Capacity Reservations used for fulfilling the EC2 Fleet request. |
| `ReservedCapacityFallbackOptions` | [ReservedCapacityFallbackOptions](shapes-9.md#reservedcapacityfallbackoptions) | no |  | The fallback behavior for the EC2 Fleet when there is not enough reserved capacity available to meet the target capacity. |

### ReservedCapacityOptionsRequest

- Kind: structure
- Defines EC2 Fleet preferences for utilizing reserved capacity when `DefaultTargetCapacityType` is set to `reserved-capacity`. EC2 Fleet can fulfill reserved capacity using On-Demand Capacity Reservations, Capacity Blocks for ML, and interruptible Capacity Reservations.<br>Note:<br>This configuration can only be used if the EC2 Fleet is of type `instant`.<br>When you specify `ReservedCapacityOptions`, you must also set `DefaultTargetCapacityType` to `reserved-capacity` in the `TargetCapacitySpecification`.<br>For more information about interruptible Capacity Reservations, see [Launch instances into an interruptible Capacity Reservation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-launch-instances-interruptible-cr-walkthrough.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [ReservedCapacityAllocationStrategy](shapes-9.md#reservedcapacityallocationstrategy) | no |  | The strategy that determines the order in which EC2 Fleet launches instances across the reservation types that you specify. The only supported value is `prioritized`, which launches instances in the priority order that you specify in your launch template overrides. If you don't specify an allocation strategy, instances are launched in a random order. |
| `ReservationTypes` | list<[FleetReservationType](shapes-3.md#fleetreservationtype)> | no |  | The types of Capacity Reservations to use for fulfilling the EC2 Fleet request. This is an ordered list: EC2 Fleet attempts to launch instances into each Capacity Reservation type in the order that you specify them before moving on to the next type. |
| `CapacityReservationTarget` | [FleetCapacityReservationTargetRequest](shapes-3.md#fleetcapacityreservationtargetrequest) | no |  | The Capacity Reservations or Capacity Reservation Resource Groups to use for fulfilling the EC2 Fleet request. You can specify Capacity Reservation IDs or a Capacity Reservation Resource Group ARN, but not both. |
| `ReservedCapacityFallbackOptions` | [ReservedCapacityFallbackOptionsRequest](shapes-9.md#reservedcapacityfallbackoptionsrequest) | no |  | The fallback behavior for the EC2 Fleet when there is not enough reserved capacity available to meet the target capacity. This member takes a `ReservedCapacityFallbackOptionsRequest` structure, in which you set `MarketTypes` to the instance purchasing options to fall back to. |

### ReservedInstanceLimitPrice

- Kind: structure
- Describes the limit price of a Reserved Instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amount` | double | no |  | Used for Reserved Instance Marketplace offerings. Specifies the limit price on the total order (instanceCount \* price). |
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency in which the `limitPrice` amount is specified. At this time, the only supported currency is `USD`. |

### ReservedInstanceReservationValue

- Kind: structure
- The total value of the Convertible Reserved Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationValue` | [ReservationValue](shapes-9.md#reservationvalue) | no |  | The total value of the Convertible Reserved Instance that you are exchanging. |
| `ReservedInstanceId` | string | no |  | The ID of the Convertible Reserved Instance that you are exchanging. |

### ReservedInstanceState

- Kind: enum

| Value | Description |
|---|---|
| `payment-pending` |  |
| `active` |  |
| `payment-failed` |  |
| `retired` |  |
| `queued` |  |
| `queued-deleted` |  |

### ReservedInstancesId

- Kind: structure
- Describes the ID of a Reserved Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesId` | string | no |  | The ID of the Reserved Instance. |

### ResetFpgaImageAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `loadPermission` |  |

### ResetImageAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `launchPermission` |  |

### ResourceStatement

- Kind: structure
- Describes a resource statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<string> | no |  | The resources. |
| `ResourceTypes` | list<string> | no |  | The resource types. |

### ResourceStatementRequest

- Kind: structure
- Describes a resource statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<string> | no |  | The resources. |
| `ResourceTypes` | list<string> | no |  | The resource types. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `capacity-reservation` |  |
| `client-vpn-endpoint` |  |
| `customer-gateway` |  |
| `carrier-gateway` |  |
| `coip-pool` |  |
| `declarative-policies-report` |  |
| `dedicated-host` |  |
| `dhcp-options` |  |
| `egress-only-internet-gateway` |  |
| `elastic-ip` |  |
| `elastic-gpu` |  |
| `export-image-task` |  |
| `export-instance-task` |  |
| `fca-policy` |  |
| `fleet` |  |
| `fpga-image` |  |
| `host-reservation` |  |
| `image` |  |
| `image-usage-report` |  |
| `import-image-task` |  |
| `import-snapshot-task` |  |
| `instance` |  |
| `instance-event-window` |  |
| `internet-gateway` |  |
| `ipam` |  |
| `ipam-pool` |  |
| `ipam-scope` |  |
| `ipv4pool-ec2` |  |
| `ipv6pool-ec2` |  |
| `key-pair` |  |
| `launch-template` |  |
| `local-gateway` |  |
| `local-gateway-route-table` |  |
| `local-gateway-virtual-interface` |  |
| `local-gateway-virtual-interface-group` |  |
| `local-gateway-route-table-vpc-association` |  |
| `local-gateway-route-table-virtual-interface-group-association` |  |
| `natgateway` |  |
| `network-acl` |  |
| `network-interface` |  |
| `network-insights-analysis` |  |
| `network-insights-path` |  |
| `network-insights-access-scope` |  |
| `network-insights-access-scope-analysis` |  |
| `outpost-lag` |  |
| `placement-group` |  |
| `prefix-list` |  |
| `replace-root-volume-task` |  |
| `reserved-instances` |  |
| `route-table` |  |
| `security-group` |  |
| `security-group-rule` |  |
| `service-link-virtual-interface` |  |
| `snapshot` |  |
| `spot-fleet-request` |  |
| `spot-instances-request` |  |
| `subnet` |  |
| `subnet-cidr-reservation` |  |
| `traffic-mirror-filter` |  |
| `traffic-mirror-session` |  |
| `traffic-mirror-target` |  |
| `transit-gateway` |  |
| `transit-gateway-attachment` |  |
| `transit-gateway-connect-peer` |  |
| `transit-gateway-multicast-domain` |  |
| `transit-gateway-policy-table` |  |
| `transit-gateway-metering-policy` |  |
| `transit-gateway-route-table` |  |
| `transit-gateway-route-table-announcement` |  |
| `volume` |  |
| `vpc` |  |
| `vpc-endpoint` |  |
| `vpc-endpoint-connection` |  |
| `vpc-endpoint-service` |  |
| `vpc-endpoint-service-permission` |  |
| `vpc-peering-connection` |  |
| `vpn-connection` |  |
| `vpn-gateway` |  |
| `vpc-flow-log` |  |
| `capacity-reservation-fleet` |  |
| `traffic-mirror-filter-rule` |  |
| `vpc-endpoint-connection-device-type` |  |
| `verified-access-instance` |  |
| `verified-access-group` |  |
| `verified-access-endpoint` |  |
| `verified-access-policy` |  |
| `verified-access-trust-provider` |  |
| `vpn-connection-device-type` |  |
| `vpc-block-public-access-exclusion` |  |
| `vpc-encryption-control` |  |
| `route-server` |  |
| `route-server-endpoint` |  |
| `route-server-peer` |  |
| `ipam-resource-discovery` |  |
| `ipam-resource-discovery-association` |  |
| `instance-connect-endpoint` |  |
| `verified-access-endpoint-target` |  |
| `ipam-external-resource-verification-token` |  |
| `capacity-block` |  |
| `mac-modification-task` |  |
| `ipam-prefix-list-resolver` |  |
| `ipam-policy` |  |
| `ipam-prefix-list-resolver-target` |  |
| `ipam-internet-registry-association` |  |
| `secondary-interface` |  |
| `secondary-network` |  |
| `secondary-subnet` |  |
| `capacity-manager-data-export` |  |
| `vpn-concentrator` |  |
| `ipam-pool-allocation` |  |
| `capacity-reservation-cancellation-quote` |  |
| `application-status-check` |  |
| `capacity-reservation-modification-quote` |  |
| `secondary-network-acl` |  |
| `secondary-network-acl-association` |  |
| `metric-category` |  |
| `virtual-edge-network-gateway` |  |
| `virtual-edge-network-gateway-route-table` |  |
| `virtual-edge-network-gateway-route-table-association` |  |
| `virtual-edge-network-route-server-peer` |  |

### ResourceTypeOption

- Kind: structure
- The options that affect the scope of the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionName` | [ImageReferenceOptionName](shapes-4.md#imagereferenceoptionname) | no |  | The name of the option.<br>- For `ec2:Instance`:<br>Specify `state-name` - The current state of the EC2 instance.<br>- For `ec2:LaunchTemplate`:<br>Specify `version-depth` - The number of launch template versions to check, starting from the most recent version. |
| `OptionValues` | list<string> | no |  | A value for the specified option.<br>- For `state-name`:<br>- Valid values: `pending` \| `running` \| `shutting-down` \| `terminated` \| `stopping` \| `stopped`<br>- Default: All states<br>- For `version-depth`:<br>- Valid values: Integers between `1` and `10000`<br>- Default: `10` |

### ResourceTypeRequest

- Kind: structure
- A resource type to check for image references. Associated options can also be specified if the resource type is an EC2 instance or launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ImageReferenceResourceType](shapes-4.md#imagereferenceresourcetype) | no |  | The resource type. |
| `ResourceTypeOptions` | list<[ResourceTypeOption](shapes-9.md#resourcetypeoption)> | no |  | The options that affect the scope of the response. Valid only when `ResourceType` is `ec2:Instance` or `ec2:LaunchTemplate`. |

### ResponseError

- Kind: structure
- Describes the error that's returned when you cannot delete a launch template version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [LaunchTemplateErrorCode](shapes-6.md#launchtemplateerrorcode) | no |  | The error code. |
| `Message` | string | no |  | The error message, if applicable. |

### RevokedSecurityGroupRule

- Kind: structure
- A security group rule removed with [RevokeSecurityGroupEgress](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RevokeSecurityGroupEgress.html) or [RevokeSecurityGroupIngress](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RevokeSecurityGroupIngress.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupRuleId` | string | no |  | A security group rule ID. |
| `GroupId` | string | no |  | A security group ID. |
| `IsEgress` | boolean | no |  | Defines if a security group rule is an outbound rule. |
| `IpProtocol` | string | no |  | The security group rule's protocol. |
| `FromPort` | integer | no |  | The 'from' port number of the security group rule. |
| `ToPort` | integer | no |  | The 'to' port number of the security group rule. |
| `CidrIpv4` | string | no |  | The IPv4 CIDR of the traffic source. |
| `CidrIpv6` | string | no |  | The IPv6 CIDR of the traffic source. |
| `PrefixListId` | string | no |  | The ID of a prefix list that's the traffic source. |
| `ReferencedGroupId` | string | no |  | The ID of a referenced security group. |
| `Description` | string | no |  | A description of the revoked security group rule. |

### Rir

- Kind: enum
- The Regional Internet Registry (RIR).

| Value | Description |
|---|---|
| `ripe` |  |
| `apnic` |  |
| `arin` |  |
| `lacnic` |  |
| `nicbr` |  |

### RootDeviceType

- Kind: enum

| Value | Description |
|---|---|
| `ebs` |  |
| `instance-store` |  |

### Route

- Kind: structure
- Describes a route in a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no |  | The IPv4 CIDR block used for the destination match. |
| `DestinationIpv6CidrBlock` | string | no |  | The IPv6 CIDR block used for the destination match. |
| `DestinationPrefixListId` | string | no |  | The prefix of the Amazon Web Services service. |
| `EgressOnlyInternetGatewayId` | string | no |  | The ID of the egress-only internet gateway. |
| `GatewayId` | string | no |  | The ID of a gateway attached to your VPC. |
| `InstanceId` | string | no |  | The ID of a NAT instance in your VPC. |
| `InstanceOwnerId` | string | no |  | The ID of Amazon Web Services account that owns the instance. |
| `NatGatewayId` | string | no |  | The ID of a NAT gateway. |
| `TransitGatewayId` | string | no |  | The ID of a transit gateway. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `CarrierGatewayId` | string | no |  | The ID of the carrier gateway. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `Origin` | [RouteOrigin](shapes-9.md#routeorigin) | no |  | Describes how the route was created.<br>- `CreateRouteTable` - The route was automatically created when the route table was created.<br>- `CreateRoute` - The route was manually added to the route table.<br>- `EnableVgwRoutePropagation` - The route was propagated by route propagation.<br>- `Advertisement` - The route was created dynamically by Amazon VPC Route Server. |
| `State` | [RouteState](shapes-9.md#routestate) | no |  | The state of the route. The `blackhole` state indicates that the route's target isn't available (for example, the specified gateway isn't attached to the VPC, or the specified NAT instance has been terminated). |
| `VpcPeeringConnectionId` | string | no |  | The ID of a VPC peering connection. |
| `CoreNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the core network. |
| `OdbNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB network. |
| `IpAddress` | string | no |  | The next hop IP address for routes propagated by VPC Route Server into VPC route tables. |
| `IgwFirewall` | [IgwFirewall](shapes-4.md#igwfirewall) | no |  | Information about the Automated Internet Firewall that inspects traffic for this route. The response includes this value only for routes that target an internet gateway or egress-only internet gateway in a VPC that has a firewall. The route target remains the internet gateway or egress-only internet gateway. |

### RouteOrigin

- Kind: enum

| Value | Description |
|---|---|
| `CreateRouteTable` |  |
| `CreateRoute` |  |
| `EnableVgwRoutePropagation` |  |
| `Advertisement` |  |

### RouteServerAssociation

- Kind: structure
- Describes the association between a route server and a VPC.<br>A route server association is the connection established between a route server and a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | no |  | The ID of the associated route server. |
| `VpcId` | string | no |  | The ID of the associated VPC. |
| `State` | [RouteServerAssociationState](shapes-9.md#routeserverassociationstate) | no |  | The current state of the association. |

### RouteServerAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |

### RouteServerBfdState

- Kind: enum

| Value | Description |
|---|---|
| `up` |  |
| `down` |  |

### RouteServerBfdStatus

- Kind: structure
- The current status of Bidirectional Forwarding Detection (BFD) for a BGP session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [RouteServerBfdState](shapes-9.md#routeserverbfdstate) | no |  | The operational status of the BFD session. |

### RouteServerBgpOptions

- Kind: structure
- The BGP configuration options for a route server peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerAsn` | long | no |  | The Border Gateway Protocol (BGP) Autonomous System Number (ASN) for the appliance. Valid values are from 1 to 4294967295. We recommend using a private ASN in the 64512–65534 (16-bit ASN) or 4200000000–4294967294 (32-bit ASN) range. |
| `PeerLivenessDetection` | [RouteServerPeerLivenessMode](shapes-9.md#routeserverpeerlivenessmode) | no |  | The liveness detection protocol used for the BGP peer.<br>The requested liveness detection protocol for the BGP peer.<br>- `bgp-keepalive`: The standard BGP keep alive mechanism ([RFC4271](https://www.rfc-editor.org/rfc/rfc4271#page-21)) that is stable but may take longer to fail-over in cases of network impact or router failure.<br>- `bfd`: An additional Bidirectional Forwarding Detection (BFD) protocol ([RFC5880](https://www.rfc-editor.org/rfc/rfc5880)) that enables fast failover by using more sensitive liveness detection.<br>Defaults to `bgp-keepalive`. |

### RouteServerBgpOptionsRequest

- Kind: structure
- The BGP configuration options requested for a route server peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerAsn` | long | yes |  | The Border Gateway Protocol (BGP) Autonomous System Number (ASN) for the appliance. Valid values are from 1 to 4294967295. We recommend using a private ASN in the 64512–65534 (16-bit ASN) or 4200000000–4294967294 (32-bit ASN) range. |
| `PeerLivenessDetection` | [RouteServerPeerLivenessMode](shapes-9.md#routeserverpeerlivenessmode) | no |  | The requested liveness detection protocol for the BGP peer.<br>- `bgp-keepalive`: The standard BGP keep alive mechanism ([RFC4271](https://www.rfc-editor.org/rfc/rfc4271#page-21)) that is stable but may take longer to fail-over in cases of network impact or router failure.<br>- `bfd`: An additional Bidirectional Forwarding Detection (BFD) protocol ([RFC5880](https://www.rfc-editor.org/rfc/rfc5880)) that enables fast failover by using more sensitive liveness detection.<br>Defaults to `bgp-keepalive`. |

### RouteServerBgpState

- Kind: enum

| Value | Description |
|---|---|
| `up` |  |
| `down` |  |

### RouteServerBgpStatus

- Kind: structure
- The current status of a BGP session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [RouteServerBgpState](shapes-9.md#routeserverbgpstate) | no |  | The operational status of the BGP session. The status enables you to monitor session liveness if you lack monitoring on your router/appliance. |

### RouteServerEndpointState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |
| `failing` |  |
| `failed` |  |
| `delete-failed` |  |

### RouteServerPeerLivenessMode

- Kind: enum

| Value | Description |
|---|---|
| `bfd` |  |
| `bgp-keepalive` |  |

### RouteServerPeerState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |
| `failing` |  |
| `failed` |  |

### RouteServerPersistRoutesAction

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |
| `reset` |  |

### RouteServerPersistRoutesState

- Kind: enum

| Value | Description |
|---|---|
| `enabling` |  |
| `enabled` |  |
| `resetting` |  |
| `disabling` |  |
| `disabled` |  |
| `modifying` |  |

### RouteServerPropagation

- Kind: structure
- Describes the route propagation configuration between a route server and a route table.<br>When enabled, route server propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route propagation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | no |  | The ID of the route server configured for route propagation. |
| `RouteTableId` | string | no |  | The ID of the route table configured for route server propagation. |
| `State` | [RouteServerPropagationState](shapes-9.md#routeserverpropagationstate) | no |  | The current state of route propagation. |

### RouteServerPropagationState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |

### RouteServerRoute

- Kind: structure
- Describes a route in the route server's routing database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerEndpointId` | string | no |  | The ID of the route server endpoint that received this route. |
| `RouteServerPeerId` | string | no |  | The ID of the route server peer that advertised this route. |
| `RouteInstallationDetails` | list<[RouteServerRouteInstallationDetail](shapes-9.md#routeserverrouteinstallationdetail)> | no |  | Details about the installation status of this route in route tables. |
| `RouteStatus` | [RouteServerRouteStatus](shapes-9.md#routeserverroutestatus) | no |  | The current status of the route in the routing database. Values are `in-rib` or `in-fib` depending on if the routes are in the RIB or the FIB database.<br>The [Routing Information Base (RIB)](https://en.wikipedia.org/wiki/Routing_table) serves as a database that stores all the routing information and network topology data collected by a router or routing system, such as routes learned from BGP peers. The RIB is constantly updated as new routing information is received or existing routes change. This ensures that the route server always has the most current view of the network topology and can make optimal routing decisions.<br>The [Forwarding Information Base (FIB)](https://en.wikipedia.org/wiki/Forwarding_information_base) serves as a forwarding table for what route server has determined are the best-path routes in the RIB after evaluating all available routing information and policies. The FIB routes are installed on the route tables. The FIB is recomputed whenever there are changes to the RIB. |
| `Prefix` | string | no |  | The destination CIDR block of the route. |
| `AsPaths` | list<string> | no |  | The AS path attributes of the BGP route. |
| `Med` | integer | no |  | The Multi-Exit Discriminator (MED) value of the BGP route. |
| `NextHopIp` | string | no |  | The IP address for the next hop. |

### RouteServerRouteInstallationDetail

- Kind: structure
- Describes the installation status of a route in a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteTableId` | string | no |  | The ID of the route table where the route is being installed. |
| `RouteInstallationStatus` | [RouteServerRouteInstallationStatus](shapes-9.md#routeserverrouteinstallationstatus) | no |  | The current installation status of the route in the route table. |
| `RouteInstallationStatusReason` | string | no |  | The reason for the current installation status of the route. |

### RouteServerRouteInstallationStatus

- Kind: enum

| Value | Description |
|---|---|
| `installed` |  |
| `rejected` |  |

### RouteServerRouteStatus

- Kind: enum

| Value | Description |
|---|---|
| `in-rib` |  |
| `in-fib` |  |

### RouteServerState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `modifying` |  |
| `deleting` |  |
| `deleted` |  |

### RouteState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `blackhole` |  |
| `filtered` |  |

### RouteTableAssociation

- Kind: structure
- Describes an association between a route table and a subnet or gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Main` | boolean | no |  | Indicates whether this is the main route table. |
| `RouteTableAssociationId` | string | no |  | The ID of the association. |
| `RouteTableId` | string | no |  | The ID of the route table. |
| `SubnetId` | string | no |  | The ID of the subnet. A subnet ID is not returned for an implicit association. |
| `GatewayId` | string | no |  | The ID of the internet gateway or virtual private gateway. |
| `PublicIpv4Pool` | string | no |  | The ID of a public IPv4 pool. A public IPv4 pool is a pool of IPv4 addresses that you've brought to Amazon Web Services with BYOIP. |
| `AssociationState` | [RouteTableAssociationState](shapes-9.md#routetableassociationstate) | no |  | The state of the association. |

### RouteTableAssociationState

- Kind: structure
- Describes the state of an association between a route table and a subnet or gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [RouteTableAssociationStateCode](shapes-9.md#routetableassociationstatecode) | no |  | The state of the association. |
| `StatusMessage` | string | no |  | The status message, if applicable. |

### RouteTableAssociationStateCode

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |
| `failed` |  |

### RuleAction

- Kind: enum

| Value | Description |
|---|---|
| `allow` |  |
| `deny` |  |

### RuleGroupRuleOptionsPair

- Kind: structure
- Describes the rule options for a stateful rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupArn` | string | no | length 1..1283 | The ARN of the rule group. |
| `RuleOptions` | list<[RuleOption](shapes-9.md#ruleoption)> | no |  | The rule options. |

### RuleGroupTypePair

- Kind: structure
- Describes the type of a stateful rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupArn` | string | no | length 1..1283 | The ARN of the rule group. |
| `RuleGroupType` | string | no |  | The rule group type. The possible values are `Domain List` and `Suricata`. |

### RuleOption

- Kind: structure
- Describes additional settings for a stateful rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Keyword` | string | no |  | The Suricata keyword. |
| `Settings` | list<string> | no |  | The settings for the keyword. |

### RunInstancesMonitoringEnabled

- Kind: structure
- Describes the monitoring of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricCategoryIds` | list<string> | no |  | The IDs of the metric categories to associate with the instance. To specify metric categories, you must also enable detailed monitoring. |
| `Enabled` | boolean | yes |  | Indicates whether detailed monitoring is enabled. Otherwise, basic monitoring is enabled. |

### S3ObjectTag

- Kind: structure
- The tags to apply to the AMI object that will be stored in the Amazon S3 bucket. For more information, see [Categorizing your storage using tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html) in the Amazon Simple Storage Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of the tag.<br>Constraints: Tag keys are case-sensitive and can be up to 128 Unicode characters in length. May not begin with `aws`:. |
| `Value` | string | no |  | The value of the tag.<br>Constraints: Tag values are case-sensitive and can be up to 256 Unicode characters in length. |

### S3Storage

- Kind: structure
- Describes the storage parameters for Amazon S3 and Amazon S3 buckets for an instance store-backed AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSAccessKeyId` | string | no |  | The access key ID of the owner of the bucket. Before you specify a value for your access key ID, review and follow the guidance in [Best Practices for Amazon Web Services accounts](https://docs.aws.amazon.com/accounts/latest/reference/best-practices.html) in the Account ManagementReference Guide. |
| `Bucket` | string | no |  | The bucket in which to store the AMI. You can specify a bucket that you already own or a new bucket that Amazon EC2 creates on your behalf. If you specify a bucket that belongs to someone else, Amazon EC2 returns an error. |
| `Prefix` | string | no |  | The beginning of the file name of the AMI. |
| `UploadPolicy` | blob | no | sensitive | An Amazon S3 upload policy that gives Amazon EC2 permission to upload items into Amazon S3 on your behalf. |
| `UploadPolicySignature` | string | no | sensitive | The signature of the JSON document. |

### SSEType

- Kind: enum

| Value | Description |
|---|---|
| `sse-ebs` |  |
| `sse-kms` |  |
| `none` |  |

### Schedule

- Kind: enum

| Value | Description |
|---|---|
| `hourly` |  |

### ScheduledInstance

- Kind: structure
- Describes a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `CreateDate` | timestamp | no |  | The date when the Scheduled Instance was purchased. |
| `HourlyPrice` | string | no |  | The hourly price for a single instance. |
| `InstanceCount` | integer | no |  | The number of instances. |
| `InstanceType` | string | no |  | The instance type. |
| `NetworkPlatform` | string | no |  | The network platform. |
| `NextSlotStartTime` | timestamp | no |  | The time for the next schedule to start. |
| `Platform` | string | no |  | The platform (`Linux/UNIX` or `Windows`). |
| `PreviousSlotEndTime` | timestamp | no |  | The time that the previous schedule ended or will end. |
| `Recurrence` | [ScheduledInstanceRecurrence](shapes-9.md#scheduledinstancerecurrence) | no |  | The schedule recurrence. |
| `ScheduledInstanceId` | string | no |  | The Scheduled Instance ID. |
| `SlotDurationInHours` | integer | no |  | The number of hours in the schedule. |
| `TermEndDate` | timestamp | no |  | The end date for the Scheduled Instance. |
| `TermStartDate` | timestamp | no |  | The start date for the Scheduled Instance. |
| `TotalScheduledInstanceHours` | integer | no |  | The total number of hours for a single instance for the entire term. |

### ScheduledInstanceAvailability

- Kind: structure
- Describes a schedule that is available for your Scheduled Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailableInstanceCount` | integer | no |  | The number of available instances. |
| `FirstSlotStartTime` | timestamp | no |  | The time period for the first schedule to start. |
| `HourlyPrice` | string | no |  | The hourly price for a single instance. |
| `InstanceType` | string | no |  | The instance type. You can specify one of the C3, C4, M4, or R3 instance types. |
| `MaxTermDurationInDays` | integer | no |  | The maximum term. The only possible value is 365 days. |
| `MinTermDurationInDays` | integer | no |  | The minimum term. The only possible value is 365 days. |
| `NetworkPlatform` | string | no |  | The network platform. |
| `Platform` | string | no |  | The platform (`Linux/UNIX` or `Windows`). |
| `PurchaseToken` | string | no |  | The purchase token. This token expires in two hours. |
| `Recurrence` | [ScheduledInstanceRecurrence](shapes-9.md#scheduledinstancerecurrence) | no |  | The schedule recurrence. |
| `SlotDurationInHours` | integer | no |  | The number of hours in the schedule. |
| `TotalScheduledInstanceHours` | integer | no |  | The total number of hours for a single instance for the entire term. |

### ScheduledInstanceRecurrence

- Kind: structure
- Describes the recurring schedule for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Frequency` | string | no |  | The frequency (`Daily`, `Weekly`, or `Monthly`). |
| `Interval` | integer | no |  | The interval quantity. The interval unit depends on the value of `frequency`. For example, every 2 weeks or every 2 months. |
| `OccurrenceDaySet` | list<integer> | no |  | The days. For a monthly schedule, this is one or more days of the month (1-31). For a weekly schedule, this is one or more days of the week (1-7, where 1 is Sunday). |
| `OccurrenceRelativeToEnd` | boolean | no |  | Indicates whether the occurrence is relative to the end of the specified week or month. |
| `OccurrenceUnit` | string | no |  | The unit for `occurrenceDaySet` (`DayOfWeek` or `DayOfMonth`). |

### ScheduledInstanceRecurrenceRequest

- Kind: structure
- Describes the recurring schedule for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Frequency` | string | no |  | The frequency (`Daily`, `Weekly`, or `Monthly`). |
| `Interval` | integer | no |  | The interval quantity. The interval unit depends on the value of `Frequency`. For example, every 2 weeks or every 2 months. |
| `OccurrenceDays` | list<integer> | no |  | The days. For a monthly schedule, this is one or more days of the month (1-31). For a weekly schedule, this is one or more days of the week (1-7, where 1 is Sunday). You can't specify this value with a daily schedule. If the occurrence is relative to the end of the month, you can specify only a single day. |
| `OccurrenceRelativeToEnd` | boolean | no |  | Indicates whether the occurrence is relative to the end of the specified week or month. You can't specify this value with a daily schedule. |
| `OccurrenceUnit` | string | no |  | The unit for `OccurrenceDays` (`DayOfWeek` or `DayOfMonth`). This value is required for a monthly schedule. You can't specify `DayOfWeek` with a weekly schedule. You can't specify this value with a daily schedule. |

### ScheduledInstancesBlockDeviceMapping

- Kind: structure
- Describes a block device mapping for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no |  | The device name (for example, `/dev/sdh` or `xvdh`). |
| `Ebs` | [ScheduledInstancesEbs](shapes-9.md#scheduledinstancesebs) | no |  | Parameters used to set up EBS volumes automatically when the instance is launched. |
| `NoDevice` | string | no |  | To omit the device from the block device mapping, specify an empty string. |
| `VirtualName` | string | no |  | The virtual device name (`ephemeral`N). Instance store volumes are numbered starting from 0. An instance type with two available instance store volumes can specify mappings for `ephemeral0` and `ephemeral1`. The number of available instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume.<br>Constraints: For M3 instances, you must specify instance store volumes in the block device mapping for the instance. When you launch an M3 instance, we ignore any instance store volumes specified in the block device mapping for the AMI. |

### ScheduledInstancesEbs

- Kind: structure
- Describes an EBS volume for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Indicates whether the volume is deleted on instance termination. |
| `Encrypted` | boolean | no |  | Indicates whether the volume is encrypted. You can attached encrypted volumes only to instances that support them. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS) to provision for a `gp3`, `io1`, or `io2` volume. |
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiB.<br>Default: If you're creating the volume from a snapshot and don't specify a volume size, the default is the snapshot size. |
| `VolumeType` | string | no |  | The volume type.<br>Default: `gp2` |

### ScheduledInstancesIamInstanceProfile

- Kind: structure
- Describes an IAM instance profile for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN). |
| `Name` | string | no |  | The name. |

### ScheduledInstancesIpv6Address

- Kind: structure
- Describes an IPv6 address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |

### ScheduledInstancesLaunchSpecification

- Kind: structure
- Describes the launch specification for a Scheduled Instance.<br>If you are launching the Scheduled Instance in EC2-VPC, you must specify the ID of the subnet. You can specify the subnet using either `SubnetId` or `NetworkInterface`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockDeviceMappings` | list<[ScheduledInstancesBlockDeviceMapping](shapes-9.md#scheduledinstancesblockdevicemapping)> | no |  | The block device mapping entries. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instances are optimized for EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS-optimized instance.<br>Default: `false` |
| `IamInstanceProfile` | [ScheduledInstancesIamInstanceProfile](shapes-9.md#scheduledinstancesiaminstanceprofile) | no |  | The IAM instance profile. |
| `ImageId` | string | yes |  | The ID of the Amazon Machine Image (AMI). |
| `InstanceType` | string | no |  | The instance type. |
| `KernelId` | string | no |  | The ID of the kernel. |
| `KeyName` | string | no |  | The name of the key pair. |
| `Monitoring` | [ScheduledInstancesMonitoring](shapes-9.md#scheduledinstancesmonitoring) | no |  | Enable or disable monitoring for the instances. |
| `NetworkInterfaces` | list<[ScheduledInstancesNetworkInterface](shapes-9.md#scheduledinstancesnetworkinterface)> | no |  | The network interfaces. |
| `Placement` | [ScheduledInstancesPlacement](shapes-9.md#scheduledinstancesplacement) | no |  | The placement information. |
| `RamdiskId` | string | no |  | The ID of the RAM disk. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups. |
| `SubnetId` | string | no |  | The ID of the subnet in which to launch the instances. |
| `UserData` | string | no |  | The base64-encoded MIME user data. |

### ScheduledInstancesMonitoring

- Kind: structure
- Describes whether monitoring is enabled for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether monitoring is enabled. |

### ScheduledInstancesNetworkInterface

- Kind: structure
- Describes a network interface for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociatePublicIpAddress` | boolean | no |  | Indicates whether to assign a public IPv4 address to instances launched in a VPC. The public IPv4 address can only be assigned to a network interface for eth0, and can only be assigned to a new network interface, not an existing one. You cannot specify more than one network interface in the request. If launching into a default subnet, the default value is `true`.<br>Amazon Web Services charges for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4 Address tab on the [Amazon VPC pricing page](http://aws.amazon.com/vpc/pricing/). |
| `DeleteOnTermination` | boolean | no |  | Indicates whether to delete the interface when the instance is terminated. |
| `Description` | string | no |  | The description. |
| `DeviceIndex` | integer | no |  | The index of the device for the network interface attachment. |
| `Groups` | list<string> | no |  | The IDs of the security groups. |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to assign to the network interface. The IPv6 addresses are automatically selected from the subnet range. |
| `Ipv6Addresses` | list<[ScheduledInstancesIpv6Address](shapes-9.md#scheduledinstancesipv6address)> | no |  | The specific IPv6 addresses from the subnet range. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `PrivateIpAddress` | string | no |  | The IPv4 address of the network interface within the subnet. |
| `PrivateIpAddressConfigs` | list<[ScheduledInstancesPrivateIpAddressConfig](shapes-9.md#scheduledinstancesprivateipaddressconfig)> | no |  | The private IPv4 addresses. |
| `SecondaryPrivateIpAddressCount` | integer | no |  | The number of secondary private IPv4 addresses. |
| `SubnetId` | string | no |  | The ID of the subnet. |

### ScheduledInstancesPlacement

- Kind: structure
- Describes the placement for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `GroupName` | string | no |  | The name of the placement group. |

### ScheduledInstancesPrivateIpAddressConfig

- Kind: structure
- Describes a private IPv4 address for a Scheduled Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | boolean | no |  | Indicates whether this is a primary IPv4 address. Otherwise, this is a secondary IPv4 address. |
| `PrivateIpAddress` | string | no |  | The IPv4 address. |

### SecondaryInterfaceAttachment

- Kind: structure
- Describes the attachment of a secondary interface to an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentId` | string | no |  | The ID of the attachment. |
| `AttachTime` | timestamp | no |  | The timestamp when the attachment was created. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the secondary interface is deleted when the instance is terminated.<br>The only supported value for this field is `true`. |
| `DeviceIndex` | integer | no |  | The device index of the secondary interface. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues for the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |
| `InstanceId` | string | no |  | The ID of the instance to which the secondary interface is attached. |
| `InstanceOwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the instance. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `Status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The attachment state. |

### SecondaryInterfaceIpv4Address

- Kind: structure
- Describes a private IPv4 address for a secondary interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateIpAddress` | string | no |  | The private IPv4 address. |

### SecondaryInterfaceIpv6Address

- Kind: structure
- Describes an IPv6 address assigned to a secondary interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |

### SecondaryInterfacePrivateIpAddressSpecification

- Kind: structure
- Describes a private IPv4 address specification for a secondary interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateIpAddress` | string | no |  | The private IPv4 address. |

### SecondaryInterfacePrivateIpAddressSpecificationRequest

- Kind: structure
- Describes a private IPv4 address specification for a secondary interface request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateIpAddress` | string | no |  | The private IPv4 address. |

### SecondaryInterfaceStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `in-use` |  |

### SecondaryInterfaceType

- Kind: enum

| Value | Description |
|---|---|
| `secondary` |  |

### SecondaryInterfaceVlanMode

- Kind: enum

| Value | Description |
|---|---|
| `access` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Source inconsistency: the model documentation of `IpamPrefixListResolverRuleRequest.RuleType` says "Valid values include `include` for selecting CIDRs that match the conditions, and `exclude` for excluding CIDRs that match the conditions."; the Amazon EC2 API Reference (IpamPrefixListResolverRuleRequest, `RuleType`) (https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_IpamPrefixListResolverRuleRequest.html, retrieved 2026-12-13) states "Valid Values: `static-cidr | ipam-resource-cidr | ipam-pool-cidr`"; the member targets the enum `IpamPrefixListResolverRuleType` of the same model, whose only values are `static-cidr`, `ipam-resource-cidr` and `ipam-pool-cidr` (no `include` or `exclude`); the API Reference page repeats the model text above its Valid Values line. The table keeps the model text.

## Related

- [README](README.md)
