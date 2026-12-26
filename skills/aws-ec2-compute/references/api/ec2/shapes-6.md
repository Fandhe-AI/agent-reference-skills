---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 6/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L100357-L100367 (shape `InterruptionType`, lines 100357-100367 of the model file, verbatim):

```json
    "com.amazonaws.ec2#InterruptionType": {
      "type": "enum",
      "members": {
        "adhoc": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "adhoc"
          }
        }
      }
    },
```

## Options / Props

### ExternalAuthorityConfiguration

- Kind: structure
- The configuration that links an Amazon VPC IPAM scope to an external authority system. It specifies the type of external system and the external resource identifier that identifies your account or instance in that system.<br>For more information, see [Integrate VPC IPAM with Infoblox infrastructure](https://docs.aws.amazon.com/vpc/latest/ipam/integrate-infoblox-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [IpamScopeExternalAuthorityType](shapes-6.md#ipamscopeexternalauthoritytype) | no |  | The type of external authority. |
| `ExternalResourceIdentifier` | string | no |  | The identifier for the external resource managing this scope. For Infoblox integrations, this is the Infoblox resource identifier in the format `<version>.identity.account.<entity_realm>.<entity_id>`. |

### FleetCapacityReservation

- Kind: structure
- Information about a Capacity Reservation in a Capacity Reservation Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which the Capacity Reservation reserves capacity. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type for which the Capacity Reservation reserves capacity. |
| `InstancePlatform` | [CapacityReservationInstancePlatform](shapes-2.md#capacityreservationinstanceplatform) | no |  | The type of operating system for which the Capacity Reservation reserves capacity. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which the Capacity Reservation reserves capacity. |
| `TotalInstanceCount` | integer | no |  | The total number of instances for which the Capacity Reservation reserves capacity. |
| `FulfilledCapacity` | double | no |  | The number of capacity units fulfilled by the Capacity Reservation. For more information, see [Total target capacity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#target-capacity) in the Amazon EC2 User Guide. |
| `EbsOptimized` | boolean | no |  | Indicates whether the Capacity Reservation reserves capacity for EBS-optimized instance types. |
| `CreateDate` | timestamp | no |  | The date and time at which the Capacity Reservation was created. |
| `Weight` | double | no | range 0.001..99.999 | The weight of the instance type in the Capacity Reservation Fleet. For more information, see [Instance type weight](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#instance-weight) in the Amazon EC2 User Guide. |
| `Priority` | integer | no | range 0.. | The priority of the instance type in the Capacity Reservation Fleet. For more information, see [Instance type priority](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#instance-priority) in the Amazon EC2 User Guide. |

### InstanceTypeHypervisor

- Kind: enum

| Value | Description |
|---|---|
| `nitro` |  |
| `xen` |  |

### InstanceTypeInfoFromInstanceRequirements

- Kind: structure
- The list of instance types with the specified instance attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no |  | The matching instance type. |

### InstanceTypeItem

- Kind: structure
- An instance type name or wildcard pattern in an instance type specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no |  | The instance type or wildcard pattern (for example, `t3.*` or `m5.large`). |

### InstanceTypeSpecification

- Kind: structure
- Describes the instance type compatibility rules for an AMI, including lists of supported and unsupported instance type patterns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportedInstanceTypes` | list<[InstanceTypeItem](shapes-6.md#instancetypeitem)> | no |  | The instance types that the AMI supports. |
| `UnsupportedInstanceTypes` | list<[InstanceTypeItem](shapes-6.md#instancetypeitem)> | no |  | The instance types that the AMI does not support. |

### InstanceTypeSpecificationRequest

- Kind: structure
- The instance type specification for an AMI, which contains lists of supported and unsupported instance types that define which instance types are compatible with the AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportedInstanceTypes` | list<string> | no | length 0..100 | The instance types that the AMI supports. You can specify instance type names or use wildcard patterns (for example, `t3.*`).<br>Constraints: Maximum 100 entries. Each entry must be 1-24 characters and match the pattern `^[A-Za-z0-9_.*-]+$`. Consecutive wildcard characters (`**`) are not allowed. Entries must be unique within each list and across both lists; duplicate entries cause the request to fail. |
| `UnsupportedInstanceTypes` | list<string> | no | length 0..100 | The instance types that the AMI does not support. You can specify instance type names or use wildcard patterns (for example, `t3.*`).<br>Constraints: Maximum 100 entries. Each entry must be 1-24 characters and match the pattern `^[A-Za-z0-9_.*-]+$`. Consecutive wildcard characters (`**`) are not allowed. Entries must be unique within each list and across both lists; duplicate entries cause the request to fail. |

### InstanceUsage

- Kind: structure
- Information about the Capacity Reservation usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The ID of the Amazon Web Services account that is making use of the Capacity Reservation. |
| `UsedInstanceCount` | integer | no |  | The number of instances the Amazon Web Services account currently has in the Capacity Reservation. |

### InterfacePermissionType

- Kind: enum

| Value | Description |
|---|---|
| `INSTANCE-ATTACH` |  |
| `EIP-ASSOCIATE` |  |

### InterfaceProtocolType

- Kind: enum

| Value | Description |
|---|---|
| `VLAN` |  |
| `GRE` |  |

### InternetGatewayAttachment

- Kind: structure
- Describes the attachment of a VPC to an internet gateway or an egress-only internet gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The current state of the attachment. For an internet gateway, the state is `available` when attached to a VPC; otherwise, this value is not returned. |
| `VpcId` | string | no |  | The ID of the VPC. |

### InternetGatewayBlockMode

- Kind: enum

| Value | Description |
|---|---|
| `off` |  |
| `block-bidirectional` |  |
| `block-ingress` |  |

### InternetGatewayExclusionMode

- Kind: enum

| Value | Description |
|---|---|
| `allow-bidirectional` |  |
| `allow-egress` |  |

### InterruptibleCapacityReservationAllocationStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `updating` |  |
| `canceling` |  |
| `canceled` |  |
| `failed` |  |

### InterruptionInfo

- Kind: structure
- Contains information about how and when instances in an interruptible reservation can be terminated when capacity is reclaimed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceCapacityReservationId` | string | no |  | The ID of the source Capacity Reservation from which the interruptible reservation was created. |
| `InterruptionType` | [InterruptionType](shapes-6.md#interruptiontype) | no |  | The interruption type that determines how instances are terminated when capacity is reclaimed. |

### InterruptionType

- Kind: enum

| Value | Description |
|---|---|
| `adhoc` |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |
| `ipv6` |  |

### IpRange

- Kind: structure
- Describes an IPv4 address range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the security group rule that references this IPv4 address range.<br>Constraints: Up to 255 characters in length. Allowed characters are a-z, A-Z, 0-9, spaces, and .\_-:/()#,@[]+=&;{}!$\* |
| `CidrIp` | string | no |  | The IPv4 address range. You can either specify a CIDR block or a source security group, not both. To specify a single IPv4 address, use the /32 prefix length.<br>Note:<br>Amazon Web Services [canonicalizes](https://en.wikipedia.org/wiki/Canonicalization) IPv4 and IPv6 CIDRs. For example, if you specify 100.68.0.18/18 for the CIDR block, Amazon Web Services canonicalizes the CIDR block to 100.68.0.0/18. Any subsequent DescribeSecurityGroups and DescribeSecurityGroupRules calls will return the canonicalized form of the CIDR block. Additionally, if you attempt to add another rule with the non-canonical form of the CIDR (such as 100.68.0.18/18) and there is already a rule for the canonicalized form of the CIDR block (such as 100.68.0.0/18), the API throws an duplicate rule error. |

### IpScopeEnum

- Kind: enum

| Value | Description |
|---|---|
| `private` |  |

### IpSource

- Kind: enum

| Value | Description |
|---|---|
| `amazon` |  |
| `byoip` |  |
| `none` |  |

### IpVersionEnum

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### IpamAddressHistoryRecord

- Kind: structure
- The historical record of a CIDR within an IPAM scope. For more information, see [View the history of IP addresses](https://docs.aws.amazon.com/vpc/latest/ipam/view-history-cidr-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceOwnerId` | string | no |  | The ID of the resource owner. |
| `ResourceRegion` | string | no |  | The Amazon Web Services Region of the resource. |
| `ResourceType` | [IpamAddressHistoryResourceType](shapes-6.md#ipamaddresshistoryresourcetype) | no |  | The type of the resource. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceCidr` | string | no |  | The CIDR of the resource. |
| `ResourceName` | string | no |  | The name of the resource. |
| `ResourceComplianceStatus` | [IpamComplianceStatus](shapes-6.md#ipamcompliancestatus) | no |  | The compliance status of a resource. For more information on compliance statuses, see [Monitor CIDR usage by resource](https://docs.aws.amazon.com/vpc/latest/ipam/monitor-cidr-compliance-ipam.html) in the Amazon VPC IPAM User Guide. |
| `ResourceOverlapStatus` | [IpamOverlapStatus](shapes-6.md#ipamoverlapstatus) | no |  | The overlap status of an IPAM resource. The overlap status tells you if the CIDR for a resource overlaps with another CIDR in the scope. For more information on overlap statuses, see [Monitor CIDR usage by resource](https://docs.aws.amazon.com/vpc/latest/ipam/monitor-cidr-compliance-ipam.html) in the Amazon VPC IPAM User Guide. |
| `VpcId` | string | no |  | The VPC ID of the resource. |
| `SampledStartTime` | timestamp | no |  | Sampled start time of the resource-to-CIDR association within the IPAM scope. Changes are picked up in periodic snapshots, so the start time may have occurred before this specific time. |
| `SampledEndTime` | timestamp | no |  | Sampled end time of the resource-to-CIDR association within the IPAM scope. Changes are picked up in periodic snapshots, so the end time may have occurred before this specific time. |

### IpamAddressHistoryResourceType

- Kind: enum

| Value | Description |
|---|---|
| `eip` |  |
| `vpc` |  |
| `subnet` |  |
| `network-interface` |  |
| `instance` |  |

### IpamAssociatedResourceDiscoveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `not-found` |  |

### IpamByoipAdvertisementType

- Kind: enum
- The advertisement type of a BYOIP route.

| Value | Description |
|---|---|
| `regional` |  |
| `global` |  |

### IpamByoipCidrState

- Kind: enum
- The state of a BYOIP CIDR.

| Value | Description |
|---|---|
| `advertised` |  |
| `deprovisioned` |  |
| `failed-deprovision` |  |
| `failed-provision` |  |
| `pending-advertising` |  |
| `pending-deprovision` |  |
| `pending-provision` |  |
| `pending-withdrawal` |  |
| `provisioned` |  |
| `provisioned-not-publicly-advertisable` |  |

### IpamCidrAuthorizationContext

- Kind: structure
- A signed document that proves that you are authorized to bring the specified IP address range to Amazon using BYOIP.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The plain-text authorization message for the prefix and account. |
| `Signature` | string | no |  | The signed authorization message for the prefix and account. |

### IpamComplianceStatus

- Kind: enum

| Value | Description |
|---|---|
| `compliant` |  |
| `noncompliant` |  |
| `unmanaged` |  |
| `ignored` |  |

### IpamDiscoveredAccount

- Kind: structure
- An IPAM discovered account. A discovered account is an Amazon Web Services account that is monitored under a resource discovery. If you have integrated IPAM with Amazon Web Services Organizations, all accounts in the organization are discovered accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The account ID. |
| `DiscoveryRegion` | string | no |  | The Amazon Web Services Region that the account information is returned from. An account can be discovered in multiple regions and will have a separate discovered account for each Region. |
| `FailureReason` | [IpamDiscoveryFailureReason](shapes-6.md#ipamdiscoveryfailurereason) | no |  | The resource discovery failure reason. |
| `LastAttemptedDiscoveryTime` | timestamp | no |  | The last attempted resource discovery time. |
| `LastSuccessfulDiscoveryTime` | timestamp | no |  | The last successful resource discovery time. |
| `OrganizationalUnitId` | string | no |  | The ID of an Organizational Unit in Amazon Web Services Organizations. |

### IpamDiscoveredPublicAddress

- Kind: structure
- A public IP Address discovered by IPAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpamResourceDiscoveryId` | string | no |  | The resource discovery ID. |
| `AddressRegion` | string | no |  | The Region of the resource the IP address is assigned to. |
| `Address` | string | no |  | The IP address. |
| `AddressOwnerId` | string | no |  | The ID of the owner of the resource the IP address is assigned to. |
| `AddressAllocationId` | string | no |  | The allocation ID of the resource the IP address is assigned to. |
| `AssociationStatus` | [IpamPublicAddressAssociationStatus](shapes-6.md#ipampublicaddressassociationstatus) | no |  | The association status. |
| `AddressType` | [IpamPublicAddressType](shapes-6.md#ipampublicaddresstype) | no |  | The IP address type. |
| `Service` | [IpamPublicAddressAwsService](shapes-6.md#ipampublicaddressawsservice) | no |  | The Amazon Web Services service associated with the IP address. |
| `ServiceResource` | string | no |  | The resource ARN or ID. |
| `VpcId` | string | no |  | The ID of the VPC that the resource with the assigned IP address is in. |
| `SubnetId` | string | no |  | The ID of the subnet that the resource with the assigned IP address is in. |
| `PublicIpv4PoolId` | string | no |  | The ID of the public IPv4 pool that the resource with the assigned IP address is from. |
| `NetworkInterfaceId` | string | no |  | The network interface ID of the resource with the assigned IP address. |
| `NetworkInterfaceDescription` | string | no |  | The description of the network interface that IP address is assigned to. |
| `InstanceId` | string | no |  | The instance ID of the instance the assigned IP address is assigned to. |
| `Tags` | [IpamPublicAddressTags](shapes-6.md#ipampublicaddresstags) | no |  | Tags associated with the IP address. |
| `NetworkBorderGroup` | string | no |  | The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see [Local Zone availability](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html#byoip-zone-avail) in the Amazon EC2 User Guide. |
| `SecurityGroups` | list<[IpamPublicAddressSecurityGroup](shapes-6.md#ipampublicaddresssecuritygroup)> | no |  | Security groups associated with the resource that the IP address is assigned to. |
| `SampleTime` | timestamp | no |  | The last successful resource discovery time. |

### IpamDiscoveredResourceCidr

- Kind: structure
- An IPAM discovered resource CIDR. A discovered resource is a resource CIDR monitored under a resource discovery. The following resources can be discovered: VPCs, Public IPv4 pools, VPC subnets, and Elastic IP addresses. The discovered resource CIDR is the IP address range in CIDR notation that is associated with the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpamResourceDiscoveryId` | string | no |  | The resource discovery ID. |
| `ResourceRegion` | string | no |  | The resource Region. |
| `ResourceId` | string | no |  | The resource ID. |
| `ResourceOwnerId` | string | no |  | The resource owner ID. |
| `ResourceCidr` | string | no |  | The resource CIDR. |
| `IpSource` | [IpamResourceCidrIpSource](shapes-6.md#ipamresourcecidripsource) | no |  | The source that allocated the IP address space. `byoip` or `amazon` indicates public IP address space allocated by Amazon or space that you have allocated with Bring your own IP (BYOIP). `none` indicates private space. |
| `ResourceType` | [IpamResourceType](shapes-6.md#ipamresourcetype) | no |  | The resource type. |
| `ResourceTags` | list<[IpamResourceTag](shapes-6.md#ipamresourcetag)> | no |  | The resource tags. |
| `IpUsage` | double | no |  | The percentage of IP address space in use. To convert the decimal to a percentage, multiply the decimal by 100. Note the following:<br>- For resources that are VPCs, this is the percentage of IP address space in the VPC that's taken up by subnet CIDRs.<br>- For resources that are subnets, if the subnet has an IPv4 CIDR provisioned to it, this is the percentage of IPv4 address space in the subnet that's in use. If the subnet has an IPv6 CIDR provisioned to it, the percentage of IPv6 address space in use is not represented. The percentage of IPv6 address space in use cannot currently be calculated.<br>- For resources that are public IPv4 pools, this is the percentage of IP address space in the pool that's been allocated to Elastic IP addresses (EIPs). |
| `VpcId` | string | no |  | The VPC ID. |
| `SubnetId` | string | no |  | The subnet ID. |
| `NetworkInterfaceAttachmentStatus` | [IpamNetworkInterfaceAttachmentStatus](shapes-6.md#ipamnetworkinterfaceattachmentstatus) | no |  | For elastic network interfaces, this is the status of whether or not the elastic network interface is attached. |
| `SampleTime` | timestamp | no |  | The last successful resource discovery time. |
| `AvailabilityZoneId` | string | no |  | The Availability Zone ID. |

### IpamDiscoveredRoute

- Kind: structure
- Contains information about a BGP route discovered by IPAM resource discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpamResourceDiscoveryId` | string | no |  | The ID of the IPAM resource discovery that discovered the route. |
| `ResourceRegion` | string | no |  | The Amazon Web Services Region where the route was discovered. |
| `ResourceOwnerId` | string | no |  | The ID of the resource owner. |
| `Cidr` | string | no |  | The IP address prefix of the discovered route in CIDR notation. |
| `Asn` | string | no |  | The Autonomous System Number (ASN) that originates the route. |
| `State` | [IpamByoipCidrState](shapes-6.md#ipambyoipcidrstate) | no |  | The state of the BYOIP CIDR. Possible values:<br>- `advertised` - The CIDR is being advertised.<br>- `deprovisioned` - The CIDR has been deprovisioned.<br>- `failed-deprovision` - Deprovisioning failed.<br>- `failed-provision` - Provisioning failed.<br>- `pending-deprovision` - Deprovisioning is in progress.<br>- `pending-provision` - Provisioning is in progress.<br>- `provisioned` - The CIDR is provisioned.<br>- `provisioned-not-publicly-advertisable` - The CIDR is provisioned but not publicly advertisable. |
| `AdvertisementType` | [IpamByoipAdvertisementType](shapes-6.md#ipambyoipadvertisementtype) | no |  | The advertisement type of the route. Possible values:<br>- `regional` - The IP address is advertised from a single location (regional services such as Amazon EC2).<br>- `global` - The IP address is advertised from multiple global locations simultaneously (global services such as Amazon CloudFront). |
| `NetworkBorderGroup` | string | no |  | The network border group for the route. |
| `PoolId` | string | no |  | The ID of the BYOIP pool associated with the route. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool associated with the route. |
| `SampleTime` | timestamp | no |  | The time when the route was last sampled. |

### IpamDiscoveryFailureCode

- Kind: enum

| Value | Description |
|---|---|
| `assume-role-failure` |  |
| `throttling-failure` |  |
| `unauthorized-failure` |  |

### IpamDiscoveryFailureReason

- Kind: structure
- The discovery failure reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [IpamDiscoveryFailureCode](shapes-6.md#ipamdiscoveryfailurecode) | no |  | The discovery failure code.<br>- `assume-role-failure` - IPAM could not assume the Amazon Web Services IAM service-linked role. This could be because of any of the following:<br>- SLR has not been created yet and IPAM is still creating it.<br>- You have opted-out of the IPAM home Region.<br>- Account you are using as your IPAM account has been suspended.<br>- `throttling-failure` - IPAM account is already using the allotted transactions per second and IPAM is receiving a throttling error when assuming the Amazon Web Services IAM SLR.<br>- `unauthorized-failure` - Amazon Web Services account making the request is not authorized. For more information, see [AuthFailure](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html) in the Amazon Elastic Compute Cloud API Reference. |
| `Message` | string | no |  | The discovery failure message. |

### IpamExternalResourceVerificationTokenState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### IpamInternetRegistryAssociationAsn

- Kind: structure
- Contains information about an Autonomous System Number (ASN) registered at an internet registry and associated with an IPAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Asn` | string | no |  | The Autonomous System Number. |
| `LastObservedAt` | timestamp | no |  | The time when the ASN was last observed at the internet registry. |

### IpamInternetRegistryAssociationCidr

- Kind: structure
- Contains information about an IP address CIDR registered at an internet registry and associated with an IPAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The IP address prefix in CIDR notation. |
| `LastObservedAt` | timestamp | no |  | The time when the CIDR was last observed at the internet registry. |

### IpamInternetRegistryAssociationState

- Kind: enum
- The state of an IPAM internet registry association.

| Value | Description |
|---|---|
| `pending-enable` |  |
| `create-in-progress` |  |
| `create-failed` |  |
| `enable-in-progress` |  |
| `enable-complete` |  |
| `enable-failed` |  |
| `disable-in-progress` |  |
| `disable-complete` |  |
| `disable-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### IpamManagementState

- Kind: enum

| Value | Description |
|---|---|
| `managed` |  |
| `unmanaged` |  |
| `ignored` |  |

### IpamMeteredAccount

- Kind: enum

| Value | Description |
|---|---|
| `ipam-owner` |  |
| `resource-owner` |  |

### IpamNetworkInterfaceAttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `in-use` |  |

### IpamOperatingRegion

- Kind: structure
- The operating Regions for an IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions.<br>For more information about operating Regions, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The name of the operating Region. |

### IpamOrganizationalUnitExclusion

- Kind: structure
- If your IPAM is integrated with Amazon Web Services Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts in that OU exclusion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationsEntityPath` | string | no |  | An Amazon Web Services Organizations entity path. For more information on the entity path, see [Understand the Amazon Web Services Organizations entity path](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data-orgs.html#access_policies_access-advisor-viewing-orgs-entity-path) in the Amazon Web Services Identity and Access Management User Guide. |

### IpamOverlapStatus

- Kind: enum

| Value | Description |
|---|---|
| `overlapping` |  |
| `nonoverlapping` |  |
| `ignored` |  |

### IpamPolicyAllocationRule

- Kind: structure
- Information about an IPAM policy allocation rule.<br>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIpamPoolId` | string | no |  | The ID of the source IPAM pool for the allocation rule.<br>An IPAM pool is a collection of IP addresses in IPAM that can be allocated to Amazon Web Services resources. |

### IpamPolicyAllocationRuleRequest

- Kind: structure
- Information about a requested IPAM policy allocation rule.<br>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIpamPoolId` | string | no |  | The ID of the source IPAM pool for the requested allocation rule.<br>An IPAM pool is a collection of IP addresses in IPAM that can be allocated to Amazon Web Services resources. |

### IpamPolicyDocument

- Kind: structure
- Information about an IPAM policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpamPolicyId` | string | no |  | The ID of the IPAM policy. |
| `Locale` | string | no |  | The locale of the IPAM policy document. |
| `ResourceType` | [IpamPolicyResourceType](shapes-6.md#ipampolicyresourcetype) | no |  | The resource type of the IPAM policy document.<br>The Amazon Web Services service or resource type that can use IP addresses through IPAM policies. Supported services and resource types include:<br>- Elastic IP addresses<br>- Application Load Balancers<br>- Network Load Balancers<br>- Amazon RDS<br>- NAT gateways in regional availability mode<br>- Lambda Network Connector<br>- Automated Internet Firewall |
| `AllocationRules` | list<[IpamPolicyAllocationRule](shapes-6.md#ipampolicyallocationrule)> | no |  | The allocation rules in the IPAM policy document.<br>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses. |

### IpamPolicyManagedBy

- Kind: enum

| Value | Description |
|---|---|
| `account` |  |
| `delegated-administrator-for-ipam` |  |

### IpamPolicyOrganizationTarget

- Kind: structure
- The Amazon Web Services Organizations target for an IPAM policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationTargetId` | string | no |  | The ID of the Amazon Web Services Organizations target.<br>A target can be an individual Amazon Web Services account or an entity within an Amazon Web Services Organization to which an IPAM policy can be applied. |

### IpamPolicyResourceType

- Kind: enum

| Value | Description |
|---|---|
| `alb` |  |
| `eip` |  |
| `rds` |  |
| `rnat` |  |
| `lambda-network-connector` |  |
| `igw-firewall` |  |
| `nlb` |  |

### IpamPolicyState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamPoolAllocationResourceType

- Kind: enum

| Value | Description |
|---|---|
| `ipam-pool` |  |
| `vpc` |  |
| `ec2-public-ipv4-pool` |  |
| `custom` |  |
| `subnet` |  |
| `eip` |  |
| `anycast-ip-list` |  |
| `virtual-edge-network-gateway-allowed-advertisement` |  |

### IpamPoolAwsService

- Kind: enum

| Value | Description |
|---|---|
| `ec2` |  |
| `global-services` |  |
| `virtual-edge-network` |  |

### IpamPoolCidr

- Kind: structure
- A CIDR provisioned to an IPAM pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The CIDR provisioned to the IPAM pool. A CIDR is a representation of an IP address and its associated network mask (or netmask) and refers to a range of IP addresses. An IPv4 CIDR example is `10.24.34.0/23`. An IPv6 CIDR example is `2001:DB8::/32`. |
| `State` | [IpamPoolCidrState](shapes-6.md#ipampoolcidrstate) | no |  | The state of the CIDR. |
| `FailureReason` | [IpamPoolCidrFailureReason](shapes-6.md#ipampoolcidrfailurereason) | no |  | Details related to why an IPAM pool CIDR failed to be provisioned. |
| `IpamPoolCidrId` | string | no |  | The IPAM pool CIDR ID. |
| `NetmaskLength` | integer | no |  | The netmask length of the CIDR you'd like to provision to a pool. Can be used for provisioning Amazon-provided IPv6 CIDRs to top-level pools and for provisioning CIDRs to pools with source pools. Cannot be used to provision BYOIP CIDRs to top-level pools. "NetmaskLength" or "Cidr" is required. |

### IpamPoolCidrFailureCode

- Kind: enum

| Value | Description |
|---|---|
| `cidr-not-available` |  |
| `limit-exceeded` |  |

### IpamPoolCidrFailureReason

- Kind: structure
- Details related to why an IPAM pool CIDR failed to be provisioned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [IpamPoolCidrFailureCode](shapes-6.md#ipampoolcidrfailurecode) | no |  | An error code related to why an IPAM pool CIDR failed to be provisioned. |
| `Message` | string | no |  | A message related to why an IPAM pool CIDR failed to be provisioned. |

### IpamPoolCidrState

- Kind: enum

| Value | Description |
|---|---|
| `pending-provision` |  |
| `provisioned` |  |
| `failed-provision` |  |
| `pending-deprovision` |  |
| `deprovisioned` |  |
| `failed-deprovision` |  |
| `pending-import` |  |
| `failed-import` |  |

### IpamPoolPublicIpSource

- Kind: enum

| Value | Description |
|---|---|
| `amazon` |  |
| `byoip` |  |

### IpamPoolSourceResource

- Kind: structure
- The resource used to provision CIDRs to a resource planning pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The source resource ID. |
| `ResourceType` | [IpamPoolSourceResourceType](shapes-6.md#ipampoolsourceresourcetype) | no |  | The source resource type. |
| `ResourceRegion` | string | no |  | The source resource Region. |
| `ResourceOwner` | string | no |  | The source resource owner. |

### IpamPoolSourceResourceRequest

- Kind: structure
- The resource used to provision CIDRs to a resource planning pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The source resource ID. |
| `ResourceType` | [IpamPoolSourceResourceType](shapes-6.md#ipampoolsourceresourcetype) | no |  | The source resource type. |
| `ResourceRegion` | string | no |  | The source resource Region. |
| `ResourceOwner` | string | no |  | The source resource owner. |

### IpamPoolSourceResourceType

- Kind: enum

| Value | Description |
|---|---|
| `vpc` |  |

### IpamPoolState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamPrefixListResolverRule

- Kind: structure
- Describes a CIDR selection rule.<br>CIDR selection rules define the business logic for selecting CIDRs from IPAM. If a CIDR matches any of the rules, it will be included. If a rule has multiple conditions, the CIDR has to match every condition of that rule. You can create a prefix list resolver without any CIDR selection rules, but it will generate empty versions (containing no CIDRs) until you add rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleType` | [IpamPrefixListResolverRuleType](shapes-6.md#ipamprefixlistresolverruletype) | no |  | The type of CIDR selection rule. Valid values include `include` for selecting CIDRs that match the conditions, and `exclude` for excluding CIDRs that match the conditions. |
| `StaticCidr` | string | no |  | A fixed list of CIDRs that do not change (like a manual list replicated across Regions). |
| `IpamScopeId` | string | no |  | The ID of the IPAM scope from which to select CIDRs. This determines whether to select from public or private IP address space. |
| `ResourceType` | [IpamResourceType](shapes-6.md#ipamresourcetype) | no |  | For rules of type `ipam-resource-cidr`, this is the resource type. |
| `Conditions` | list<[IpamPrefixListResolverRuleCondition](shapes-6.md#ipamprefixlistresolverrulecondition)> | no |  | The conditions that determine which CIDRs are selected by this rule. Conditions specify criteria such as resource type, tags, account IDs, and Regions. |

### IpamPrefixListResolverRuleCondition

- Kind: structure
- Describes a condition within a CIDR selection rule. Conditions define the criteria for selecting CIDRs from IPAM's database based on resource attributes.<br>CIDR selection rules define the business logic for selecting CIDRs from IPAM. If a CIDR matches any of the rules, it will be included. If a rule has multiple conditions, the CIDR has to match every condition of that rule. You can create a prefix list resolver without any CIDR selection rules, but it will generate empty versions (containing no CIDRs) until you add rules.<br>There are three rule types. Only 2 of the 3 rule types support conditions - IPAM pool CIDR and Scope resource CIDR. Static CIDR rules cannot have conditions.<br>- Static CIDR: A fixed list of CIDRs that do not change (like a manual list replicated across Regions)<br>- IPAM pool CIDR: CIDRs from specific IPAM pools (like all CIDRs from your IPAM production pool)<br>If you choose this option, choose the following:<br>- IPAM scope: Select the IPAM scope to search for resources<br>- Conditions:<br>- Property<br>- IPAM pool ID: Select an IPAM pool that contains the resources<br>- CIDR (like 10.24.34.0/23)<br>- Operation: Equals/Not equals<br>- Value: The value on which to match the condition<br>- Scope resource CIDR: CIDRs from Amazon Web Services resources like VPCs, subnets, EIPs within an IPAM scope<br>If you choose this option, choose the following:<br>- IPAM scope: Select the IPAM scope to search for resources<br>- Resource type: Select a resource, like a VPC or subnet.<br>- Conditions:<br>- Property:<br>- Resource ID: The unique ID of a resource (like vpc-1234567890abcdef0)<br>- Resource owner (like 111122223333)<br>- Resource region (like us-east-1)<br>- Resource tag (like key: name, value: dev-vpc-1)<br>- CIDR (like 10.24.34.0/23)<br>- Operation: Equals/Not equals<br>- Value: The value on which to match the condition

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | [IpamPrefixListResolverRuleConditionOperation](shapes-6.md#ipamprefixlistresolverruleconditionoperation) | no |  | The operation to perform when evaluating this condition. Valid values include `equals`, `not-equals`, `contains`, and `not-contains`. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool to match against. This condition selects CIDRs that belong to the specified IPAM pool. |
| `ResourceId` | string | no |  | The ID of the Amazon Web Services resource to match against. This condition selects CIDRs associated with the specified resource. |
| `ResourceOwner` | string | no |  | The Amazon Web Services account ID that owns the resources to match against. This condition selects CIDRs from resources owned by the specified account. |
| `ResourceRegion` | string | no |  | The Amazon Web Services Region where the resources are located. This condition selects CIDRs from resources in the specified Region. |
| `ResourceTag` | [IpamResourceTag](shapes-6.md#ipamresourcetag) | no |  | A tag key-value pair to match against. This condition selects CIDRs from resources that have the specified tag. |
| `Cidr` | string | no |  | A CIDR block to match against. This condition selects CIDRs that fall within or match the specified CIDR range. |

### IpamPrefixListResolverRuleConditionOperation

- Kind: enum

| Value | Description |
|---|---|
| `equals` |  |
| `not-equals` |  |
| `subnet-of` |  |

### IpamPrefixListResolverRuleType

- Kind: enum

| Value | Description |
|---|---|
| `static-cidr` |  |
| `ipam-resource-cidr` |  |
| `ipam-pool-cidr` |  |

### IpamPrefixListResolverState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamPrefixListResolverTargetState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `sync-in-progress` |  |
| `sync-complete` |  |
| `sync-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamPrefixListResolverVersion

- Kind: structure
- Describes a version of an IPAM prefix list resolver.<br>Each version is a snapshot of what CIDRs matched your rules at that moment in time. The version number increments every time the CIDR list changes due to infrastructure changes.<br>Version example:<br>Initial State (Version 1)<br>Production environment:<br>- vpc-prod-web (10.1.0.0/16) - tagged env=prod<br>- vpc-prod-db (10.2.0.0/16) - tagged env=prod<br>Resolver rule: Include all VPCs tagged env=prod<br>Version 1 CIDRs: 10.1.0.0/16, 10.2.0.0/16<br>Infrastructure Change (Version 2)<br>New VPC added:<br>- vpc-prod-api (10.3.0.0/16) - tagged env=prod<br>IPAM automatically detects the change and creates a new version.<br>Version 2 CIDRs: 10.1.0.0/16, 10.2.0.0/16, 10.3.0.0/16

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | long | no |  | The version number of the IPAM prefix list resolver.<br>Each version is a snapshot of what CIDRs matched your rules at that moment in time. The version number increments every time the CIDR list changes due to infrastructure changes. |

### IpamPrefixListResolverVersionCreationStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `success` |  |
| `failure` |  |

### IpamPrefixListResolverVersionEntry

- Kind: structure
- Describes a CIDR entry in a specific version of an IPAM prefix list resolver. This represents a CIDR that was selected and synchronized at a particular point in time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The CIDR block that was selected and synchronized in this resolver version. |

### IpamPublicAddressAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `associated` |  |
| `disassociated` |  |

### IpamPublicAddressAwsService

- Kind: enum

| Value | Description |
|---|---|
| `nat-gateway` |  |
| `database-migration-service` |  |
| `redshift` |  |
| `elastic-container-service` |  |
| `relational-database-service` |  |
| `site-to-site-vpn` |  |
| `load-balancer` |  |
| `global-accelerator` |  |
| `cloudfront` |  |
| `other` |  |

### IpamPublicAddressSecurityGroup

- Kind: structure
- The security group that the resource with the public IP address is in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no |  | The security group's name. |
| `GroupId` | string | no |  | The security group's ID. |

### IpamPublicAddressTag

- Kind: structure
- A tag for a public IP address discovered by IPAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The tag's key. |
| `Value` | string | no |  | The tag's value. |

### IpamPublicAddressTags

- Kind: structure
- Tags for a public IP address discovered by IPAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EipTags` | list<[IpamPublicAddressTag](shapes-6.md#ipampublicaddresstag)> | no |  | Tags for an Elastic IP address. |

### IpamPublicAddressType

- Kind: enum

| Value | Description |
|---|---|
| `service-managed-ip` |  |
| `service-managed-byoip` |  |
| `amazon-owned-eip` |  |
| `amazon-owned-contig` |  |
| `byoip` |  |
| `ec2-public-ip` |  |
| `anycast-ip-list-ip` |  |

### IpamResourceCidr

- Kind: structure
- The CIDR for an IPAM resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpamId` | string | no |  | The IPAM ID for an IPAM resource. |
| `IpamScopeId` | string | no |  | The scope ID for an IPAM resource. |
| `IpamPoolId` | string | no |  | The pool ID for an IPAM resource. |
| `ResourceRegion` | string | no |  | The Amazon Web Services Region for an IPAM resource. |
| `ResourceOwnerId` | string | no |  | The Amazon Web Services account number of the owner of an IPAM resource. |
| `ResourceId` | string | no |  | The ID of an IPAM resource. |
| `ResourceName` | string | no |  | The name of an IPAM resource. |
| `ResourceCidr` | string | no |  | The CIDR for an IPAM resource. |
| `ResourceType` | [IpamResourceType](shapes-6.md#ipamresourcetype) | no |  | The type of IPAM resource. |
| `ResourceTags` | list<[IpamResourceTag](shapes-6.md#ipamresourcetag)> | no |  | The tags for an IPAM resource. |
| `IpUsage` | double | no |  | The percentage of IP address space in use. To convert the decimal to a percentage, multiply the decimal by 100. Note the following:<br>- For resources that are VPCs, this is the percentage of IP address space in the VPC that's taken up by subnet CIDRs.<br>- For resources that are subnets, if the subnet has an IPv4 CIDR provisioned to it, this is the percentage of IPv4 address space in the subnet that's in use. If the subnet has an IPv6 CIDR provisioned to it, the percentage of IPv6 address space in use is not represented. The percentage of IPv6 address space in use cannot currently be calculated.<br>- For resources that are public IPv4 pools, this is the percentage of IP address space in the pool that's been allocated to Elastic IP addresses (EIPs). |
| `ComplianceStatus` | [IpamComplianceStatus](shapes-6.md#ipamcompliancestatus) | no |  | The compliance status of the IPAM resource. For more information on compliance statuses, see [Monitor CIDR usage by resource](https://docs.aws.amazon.com/vpc/latest/ipam/monitor-cidr-compliance-ipam.html) in the Amazon VPC IPAM User Guide. |
| `ManagementState` | [IpamManagementState](shapes-6.md#ipammanagementstate) | no |  | The management state of the resource. For more information about management states, see [Monitor CIDR usage by resource](https://docs.aws.amazon.com/vpc/latest/ipam/monitor-cidr-compliance-ipam.html) in the Amazon VPC IPAM User Guide. |
| `OverlapStatus` | [IpamOverlapStatus](shapes-6.md#ipamoverlapstatus) | no |  | The overlap status of an IPAM resource. The overlap status tells you if the CIDR for a resource overlaps with another CIDR in the scope. For more information on overlap statuses, see [Monitor CIDR usage by resource](https://docs.aws.amazon.com/vpc/latest/ipam/monitor-cidr-compliance-ipam.html) in the Amazon VPC IPAM User Guide. |
| `VpcId` | string | no |  | The ID of a VPC. |
| `AvailabilityZoneId` | string | no |  | The Availability Zone ID. |

### IpamResourceCidrIpSource

- Kind: enum

| Value | Description |
|---|---|
| `amazon` |  |
| `byoip` |  |
| `none` |  |

### IpamResourceDiscoveryAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associate-in-progress` |  |
| `associate-complete` |  |
| `associate-failed` |  |
| `disassociate-in-progress` |  |
| `disassociate-complete` |  |
| `disassociate-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamResourceDiscoveryState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamResourceTag

- Kind: structure
- The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value. |
| `Value` | string | no |  | The value of the tag. |

### IpamResourceType

- Kind: enum

| Value | Description |
|---|---|
| `vpc` |  |
| `subnet` |  |
| `eip` |  |
| `public-ipv4-pool` |  |
| `ipv6-pool` |  |
| `eni` |  |
| `anycast-ip-list` |  |

### IpamRouteOriginAuthorization

- Kind: structure
- Contains information about a Route Origin Authorization (ROA) published in the RPKI. A ROA cryptographically attests that a specific ASN is authorized to originate a specific IP address prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Asn` | string | no |  | The Autonomous System Number (ASN) authorized by the ROA. |
| `Prefix` | string | no |  | The IP address prefix authorized by the ROA in CIDR notation. |
| `MaxLength` | integer | no |  | The maximum prefix length that the ASN is authorized to announce. |
| `Match` | boolean | no |  | Specifies whether the ROA matches the route announcement. |
| `Expiration` | timestamp | no |  | The expiration date of the ROA. |

### IpamRouteOriginAuthorizationInfo

- Kind: structure
- Contains information about a Route Origin Authorization (ROA) currently published in the RPKI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The IP address prefix in CIDR notation authorized by the ROA. |
| `Asn` | string | no |  | The Autonomous System Number (ASN) authorized to originate the prefix. |
| `MaxLength` | integer | no |  | The maximum prefix length that the ASN is authorized to announce. |

### IpamRouteOverlap

- Kind: structure
- Contains information about an overlapping route detected for a BYOIP prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | The overlapping IP address prefix in CIDR notation. |
| `Asn` | string | no |  | The ASN originating the overlapping route. |
| `DetectedAt` | timestamp | no |  | The time when the overlap was detected. |

### IpamRouteProtectionFinding

- Kind: structure
- Contains information about a route protection finding, including the RPKI validation status of a BYOIP route announcement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceOwnerId` | string | no |  | The ID of the resource owner. |
| `ResourceRegion` | string | no |  | The Amazon Web Services Region of the resource. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool associated with the finding. |
| `Cidr` | string | no |  | The IP address prefix in CIDR notation. |
| `State` | [IpamByoipCidrState](shapes-6.md#ipambyoipcidrstate) | no |  | The state of the BYOIP CIDR. Possible values:<br>- `advertised` - The CIDR is being advertised.<br>- `deprovisioned` - The CIDR has been deprovisioned.<br>- `failed-deprovision` - Deprovisioning failed.<br>- `failed-provision` - Provisioning failed.<br>- `pending-deprovision` - Deprovisioning is in progress.<br>- `pending-provision` - Provisioning is in progress.<br>- `provisioned` - The CIDR is provisioned.<br>- `provisioned-not-publicly-advertisable` - The CIDR is provisioned but not publicly advertisable. |
| `AdvertisementType` | [IpamByoipAdvertisementType](shapes-6.md#ipambyoipadvertisementtype) | no |  | The advertisement type. Possible values:<br>- `regional` - The IP address is advertised from a single location (regional services such as Amazon EC2).<br>- `global` - The IP address is advertised from multiple global locations simultaneously (global services such as Amazon CloudFront). |
| `NetworkBorderGroup` | string | no |  | The network border group. |
| `PoolId` | string | no |  | The ID of the BYOIP pool. |
| `Asn` | string | no |  | The Autonomous System Number (ASN) that originates the route. |
| `RpkiStatus` | [IpamRpkiStatus](shapes-6.md#ipamrpkistatus) | no |  | The RPKI validation status of the route. Possible values:<br>- `valid` - The route has a matching ROA that covers the prefix and origin ASN.<br>- `invalid` - The route has a ROA for the prefix, but the origin ASN or prefix length does not match.<br>- `unknown` - No ROA exists for the prefix, so RPKI validation cannot be performed. |
| `RpkiStrength` | [IpamRpkiStrength](shapes-6.md#ipamrpkistrength) | no |  | The RPKI enforcement strength for the route. Possible values:<br>- `strict` - Invalid routes are rejected.<br>- `permissive` - Invalid routes are accepted but flagged. |
| `Roas` | list<[IpamRouteOriginAuthorization](shapes-6.md#ipamrouteoriginauthorization)> | no |  | The Route Origin Authorizations (ROAs) that cover the prefix. |
| `RouteOverlaps` | list<[IpamRouteOverlap](shapes-6.md#ipamrouteoverlap)> | no | length 0..100 | The overlapping routes detected for this prefix. |
| `SampleTime` | timestamp | no |  | The time when the route was last sampled. |
| `RoaSampleTime` | timestamp | no |  | The time when the ROA data was last sampled. |

### IpamRoutingPolicyRegistration

- Kind: structure
- Contains information about a routing policy registration that represents a Route Origin Authorization (ROA) managed through IPAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The IP address prefix in CIDR notation authorized by the ROA. |
| `Asns` | list<string> | no |  | The Autonomous System Numbers (ASNs) authorized to originate the prefix. |
| `PermitMoreSpecificAnnouncements` | boolean | no |  | Specifies whether to permit more specific route announcements than the CIDR prefix. When enabled, ASNs can announce sub-prefixes of the authorized CIDR up to the specified maximum length. Default: `false`. |
| `MaxLength` | integer | no | range 0..48 | The maximum prefix length that the ASNs are authorized to announce. |
| `Description` | string | no |  | The description of the routing policy registration. |
| `LatestDeltaId` | string | no |  | The ID of the most recent delta that modified this registration. |
| `State` | [IpamRoutingPolicyRegistrationState](shapes-6.md#ipamroutingpolicyregistrationstate) | no |  | The state of the routing policy registration. Valid values: `pending-activate` \| `activate-failed` \| `create-in-progress` \| `create-complete` \| `update-in-progress` \| `update-complete` \| `delete-in-progress` \| `delete-complete` \| `disable-complete`. |

### IpamRoutingPolicyRegistrationDelta

- Kind: structure
- Contains information about a routing policy registration change, including the changes applied and their publication state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeltaId` | string | no |  | The unique identifier of the delta. |
| `DeltaJson` | string | no |  | The JSON specification describing the changes applied in this delta. |
| `State` | [IpamRoutingPolicyRegistrationDeltaState](shapes-6.md#ipamroutingpolicyregistrationdeltastate) | no |  | The state of the delta. Valid values: `pending` \| `published` \| `failed`. |
| `StateMessage` | string | no |  | A message describing the current state, including error information if the delta failed. |

### IpamRoutingPolicyRegistrationDeltaState

- Kind: enum
- The state of a routing policy registration delta.

| Value | Description |
|---|---|
| `pending` |  |
| `published` |  |
| `failed` |  |

### IpamRoutingPolicyRegistrationState

- Kind: enum
- The state of a routing policy registration.

| Value | Description |
|---|---|
| `pending-activate` |  |
| `activate-failed` |  |
| `create-in-progress` |  |
| `create-complete` |  |
| `update-in-progress` |  |
| `update-complete` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `disable-complete` |  |

### IpamRpkiStatus

- Kind: enum
- The RPKI validation status of a BGP route.

| Value | Description |
|---|---|
| `valid` |  |
| `invalid` |  |
| `unknown` |  |

### IpamRpkiStrength

- Kind: enum
- The RPKI enforcement strength for route protection.

| Value | Description |
|---|---|
| `strict` |  |
| `permissive` |  |

### IpamScopeExternalAuthorityConfiguration

- Kind: structure
- The configuration that links an Amazon VPC IPAM scope to an external authority system. It specifies the type of external system and the external resource identifier that identifies your account or instance in that system.<br>In IPAM, an external authority is a third-party IP address management system that provides CIDR blocks when you provision address space for top-level IPAM pools. This allows you to use your existing IP management system to control which address ranges are allocated to Amazon Web Services while using Amazon VPC IPAM to manage subnets within those ranges.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [IpamScopeExternalAuthorityType](shapes-6.md#ipamscopeexternalauthoritytype) | no |  | The type of external authority managing this scope. Currently supports `Infoblox` for integration with Infoblox Universal DDI. |
| `ExternalResourceIdentifier` | string | no |  | The identifier for the external resource managing this scope. For Infoblox integrations, this is the Infoblox resource identifier in the format `<version>.identity.account.<entity_realm>.<entity_id>`. |

### IpamScopeExternalAuthorityType

- Kind: enum

| Value | Description |
|---|---|
| `infoblox` |  |

### IpamScopeState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamScopeType

- Kind: enum

| Value | Description |
|---|---|
| `public` |  |
| `private` |  |

### IpamState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `isolate-in-progress` |  |
| `isolate-complete` |  |
| `restore-in-progress` |  |

### IpamTier

- Kind: enum

| Value | Description |
|---|---|
| `free` |  |
| `advanced` |  |

### Ipv4PrefixSpecification

- Kind: structure
- Describes an IPv4 prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefix` | string | no |  | The IPv4 prefix. For information, see [Assigning prefixes to network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-prefix-eni.html) in the Amazon EC2 User Guide. |

### Ipv4PrefixSpecificationRequest

- Kind: structure
- Describes the IPv4 prefix option for a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefix` | string | no |  | The IPv4 prefix. For information, see [Assigning prefixes to network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-prefix-eni.html) in the Amazon EC2 User Guide. |

### Ipv4PrefixSpecificationResponse

- Kind: structure
- Information about the IPv4 delegated prefixes assigned to a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefix` | string | no |  | The IPv4 delegated prefixes assigned to the network interface. |

### Ipv6AddressAttribute

- Kind: enum

| Value | Description |
|---|---|
| `public` |  |
| `private` |  |

### Ipv6CidrAssociation

- Kind: structure
- Describes an IPv6 CIDR block association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Cidr` | string | no |  | The IPv6 CIDR block. |
| `AssociatedResource` | string | no |  | The resource that's associated with the IPv6 CIDR block. |

### Ipv6CidrBlock

- Kind: structure
- Describes an IPv6 CIDR block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block. |

### Ipv6PrefixSpecification

- Kind: structure
- Describes the IPv6 prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Prefix` | string | no |  | The IPv6 prefix. |

### Ipv6PrefixSpecificationRequest

- Kind: structure
- Describes the IPv6 prefix option for a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Prefix` | string | no |  | The IPv6 prefix. |

### Ipv6PrefixSpecificationResponse

- Kind: structure
- Information about the IPv6 delegated prefixes assigned to a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Prefix` | string | no |  | The IPv6 delegated prefixes assigned to the network interface. |

### Ipv6Range

- Kind: structure
- Describes an IPv6 address range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the security group rule that references this IPv6 address range.<br>Constraints: Up to 255 characters in length. Allowed characters are a-z, A-Z, 0-9, spaces, and .\_-:/()#,@[]+=&;{}!$\* |
| `CidrIpv6` | string | no |  | The IPv6 address range. You can either specify a CIDR block or a source security group, not both. To specify a single IPv6 address, use the /128 prefix length.<br>Note:<br>Amazon Web Services [canonicalizes](https://en.wikipedia.org/wiki/Canonicalization) IPv4 and IPv6 CIDRs. For example, if you specify 100.68.0.18/18 for the CIDR block, Amazon Web Services canonicalizes the CIDR block to 100.68.0.0/18. Any subsequent DescribeSecurityGroups and DescribeSecurityGroupRules calls will return the canonicalized form of the CIDR block. Additionally, if you attempt to add another rule with the non-canonical form of the CIDR (such as 100.68.0.18/18) and there is already a rule for the canonicalized form of the CIDR block (such as 100.68.0.0/18), the API throws an duplicate rule error. |

### Ipv6SupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### KeyFormat

- Kind: enum

| Value | Description |
|---|---|
| `pem` |  |
| `ppk` |  |

### KeyType

- Kind: enum

| Value | Description |
|---|---|
| `rsa` |  |
| `ed25519` |  |

### LastError

- Kind: structure
- The last error that occurred for a VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message for the VPC endpoint error. |
| `Code` | string | no |  | The error code for the VPC endpoint error. |

### LaunchTemplateAutoRecoveryState

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `disabled` |  |

### LaunchTemplateCapacityReservationSpecificationRequest

- Kind: structure
- Describes an instance's Capacity Reservation targeting option. You can specify only one option at a time. Use the `CapacityReservationPreference` parameter to configure the instance to run in On-Demand capacity or to run in any `open` Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). Use the `CapacityReservationTarget` parameter to explicitly target a specific Capacity Reservation or a Capacity Reservation group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | [CapacityReservationPreference](shapes-2.md#capacityreservationpreference) | no |  | Indicates the instance's Capacity Reservation preferences. Possible preferences include:<br>- `capacity-reservations-only` - The instance will only run in a Capacity Reservation or Capacity Reservation group. If capacity isn't available, the instance will fail to launch.<br>- `open` - The instance can run in any `open` Capacity Reservation that has matching attributes (instance type, platform, Availability Zone, tenancy).<br>- `none` - The instance avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand capacity. |
| `CapacityReservationTarget` | [CapacityReservationTarget](shapes-2.md#capacityreservationtarget) | no |  | Information about the target Capacity Reservation or Capacity Reservation group. |

### LaunchTemplateCapacityReservationSpecificationResponse

- Kind: structure
- Information about the Capacity Reservation targeting option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | [CapacityReservationPreference](shapes-2.md#capacityreservationpreference) | no |  | Indicates the instance's Capacity Reservation preferences. Possible preferences include:<br>- `open` - The instance can run in any `open` Capacity Reservation that has matching attributes (instance type, platform, Availability Zone).<br>- `none` - The instance avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand capacity. |
| `CapacityReservationTarget` | [CapacityReservationTargetResponse](shapes-2.md#capacityreservationtargetresponse) | no |  | Information about the target Capacity Reservation or Capacity Reservation group. |

### LaunchTemplateElasticInferenceAccelerator

- Kind: structure
- Note:<br>Amazon Elastic Inference is no longer available.<br>Describes an elastic inference accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes |  | The type of elastic inference accelerator. The possible values are eia1.medium, eia1.large, and eia1.xlarge. |
| `Count` | integer | no | range 1.. | The number of elastic inference accelerators to attach to the instance. |

### LaunchTemplateElasticInferenceAcceleratorResponse

- Kind: structure
- Note:<br>Amazon Elastic Inference is no longer available.<br>Describes an elastic inference accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type of elastic inference accelerator. The possible values are eia1.medium, eia1.large, and eia1.xlarge. |
| `Count` | integer | no |  | The number of elastic inference accelerators to attach to the instance. |

### LaunchTemplateEnaSrdSpecification

- Kind: structure
- ENA Express uses Amazon Web Services Scalable Reliable Datagram (SRD) technology to increase the maximum bandwidth used per stream and minimize tail latency of network traffic between EC2 instances. With ENA Express, you can communicate between two EC2 instances in the same subnet within the same account, or in different accounts. Both sending and receiving instances must have ENA Express enabled.<br>To improve the reliability of network packet delivery, ENA Express reorders network packets on the receiving end by default. However, some UDP-based applications are designed to handle network packets that are out of order to reduce the overhead for packet delivery at the network layer. When ENA Express is enabled, you can specify whether UDP network traffic uses it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdEnabled` | boolean | no |  | Indicates whether ENA Express is enabled for the network interface. |
| `EnaSrdUdpSpecification` | [LaunchTemplateEnaSrdUdpSpecification](shapes-6.md#launchtemplateenasrdudpspecification) | no |  | Configures ENA Express for UDP network traffic. |

### LaunchTemplateEnaSrdUdpSpecification

- Kind: structure
- ENA Express is compatible with both TCP and UDP transport protocols. When it's enabled, TCP traffic automatically uses it. However, some UDP-based applications are designed to handle network packets that are out of order, without a need for retransmission, such as live video broadcasting or other near-real-time applications. For UDP traffic, you can specify whether to use ENA Express, based on your application environment needs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdUdpEnabled` | boolean | no |  | Indicates whether UDP traffic to and from the instance uses ENA Express. To specify this setting, you must first enable ENA Express. |

### LaunchTemplateEnclaveOptions

- Kind: structure
- Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | If this parameter is set to `true`, the instance is enabled for Amazon Web Services Nitro Enclaves; otherwise, it is not enabled for Amazon Web Services Nitro Enclaves. |

### LaunchTemplateEnclaveOptionsRequest

- Kind: structure
- Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves. For more information, see [What is Nitro Enclaves?](https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave.html) in the Amazon Web Services Nitro Enclaves User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | To enable the instance for Amazon Web Services Nitro Enclaves, set this parameter to `true`. |

### LaunchTemplateErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `launchTemplateIdDoesNotExist` |  |
| `launchTemplateIdMalformed` |  |
| `launchTemplateNameDoesNotExist` |  |
| `launchTemplateNameMalformed` |  |
| `launchTemplateVersionDoesNotExist` |  |
| `unexpectedError` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Source inconsistency: the model documentation of `IpamPrefixListResolverRule.RuleType` says "Valid values include `include` for selecting CIDRs that match the conditions, and `exclude` for excluding CIDRs that match the conditions."; the Amazon EC2 API Reference (IpamPrefixListResolverRule, `ruleType`) (https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_IpamPrefixListResolverRule.html, retrieved 2026-12-13) states "Valid Values: `static-cidr | ipam-resource-cidr | ipam-pool-cidr`"; the member targets the enum `IpamPrefixListResolverRuleType` of the same model, whose only values are `static-cidr`, `ipam-resource-cidr` and `ipam-pool-cidr` (no `include` or `exclude`); the API Reference page repeats the model text above its Valid Values line. The table keeps the model text.
- Source inconsistency: the model documentation of `IpamPrefixListResolverRuleCondition.Operation` says "Valid values include `equals`, `not-equals`, `contains`, and `not-contains`."; the Amazon EC2 API Reference (IpamPrefixListResolverRuleCondition, `operation`) (https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_IpamPrefixListResolverRuleCondition.html, retrieved 2026-12-13) states "Valid Values: `equals | not-equals | subnet-of`"; the member targets the enum `IpamPrefixListResolverRuleConditionOperation` of the same model, whose only values are `equals`, `not-equals` and `subnet-of` (no `contains` or `not-contains`, and `subnet-of` is not named in the description); the API Reference page repeats the model text above its Valid Values line. The table keeps the model text.

## Related

- [README](README.md)
