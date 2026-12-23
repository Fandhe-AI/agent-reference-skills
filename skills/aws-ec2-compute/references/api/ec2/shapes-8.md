---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 8/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L124360-L124370 (shape `PayerResponsibility`, lines 124360-124370 of the model file, verbatim):

```json
    "com.amazonaws.ec2#PayerResponsibility": {
      "type": "enum",
      "members": {
        "ServiceOwner": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ServiceOwner"
          }
        }
      }
    },
```

## Options / Props

### AddedPrincipal

- Kind: structure
- Describes a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalType` | [PrincipalType](shapes-8.md#principaltype) | no |  | The type of principal. |
| `Principal` | string | no |  | The Amazon Resource Name (ARN) of the principal. |
| `ServicePermissionId` | string | no |  | The ID of the service permission. |
| `ServiceId` | string | no |  | The ID of the service. |
| `PermissionType` | [PermissionType](shapes-8.md#permissiontype) | no |  | The type of permission granted to the principal. |

### AddressAttribute

- Kind: structure
- The attributes associated with an Elastic IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicIp` | string | no |  | The public IP address. |
| `AllocationId` | string | no |  | [EC2-VPC] The allocation ID. |
| `PtrRecord` | string | no |  | The pointer (PTR) record for the IP address. |
| `PtrRecordUpdate` | [PtrUpdateStatus](shapes-8.md#ptrupdatestatus) | no |  | The updated PTR record for the IP address. |

### AnalysisAclRule

- Kind: structure
- Describes a network access control (ACL) rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The IPv4 address range, in CIDR notation. |
| `Egress` | boolean | no |  | Indicates whether the rule is an outbound rule. |
| `PortRange` | [PortRange](shapes-8.md#portrange) | no |  | The range of ports. |
| `Protocol` | string | no |  | The protocol. |
| `RuleAction` | string | no |  | Indicates whether to allow or deny traffic that matches the rule. |
| `RuleNumber` | integer | no |  | The rule number. |

### AnalysisPacketHeader

- Kind: structure
- Describes a header. Reflects any changes made by a component as traffic passes through. The fields of an inbound header are null except for the first component of a path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationAddresses` | list<string> | no |  | The destination addresses. |
| `DestinationPortRanges` | list<[PortRange](shapes-8.md#portrange)> | no |  | The destination port ranges. |
| `Protocol` | string | no |  | The protocol. |
| `SourceAddresses` | list<string> | no |  | The source addresses. |
| `SourcePortRanges` | list<[PortRange](shapes-8.md#portrange)> | no |  | The source port ranges. |

### AnalysisSecurityGroupRule

- Kind: structure
- Describes a security group rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The IPv4 address range, in CIDR notation. |
| `Direction` | string | no |  | The direction. The following are the possible values:<br>- egress<br>- ingress |
| `SecurityGroupId` | string | no |  | The security group ID. |
| `PortRange` | [PortRange](shapes-8.md#portrange) | no |  | The port range. |
| `PrefixListId` | string | no |  | The prefix list ID. |
| `Protocol` | string | no |  | The protocol name. |

### AnalysisTransitGatewayPolicyTableEntry

- Kind: structure
- Describes an entry in a transit gateway policy table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNumber` | integer | no |  | The rule number for the policy table entry. Entries are evaluated in ascending order of rule number. |
| `Protocol` | string | no |  | The protocol number. A value of `-1` means that the entry matches all protocols. |
| `SourceCidr` | string | no |  | The source CIDR block. If this value is not present, the entry matches any source address. |
| `DestinationCidr` | string | no |  | The destination CIDR block. If this value is not present, the entry matches any destination address. |
| `SourcePortRange` | [PortRange](shapes-8.md#portrange) | no |  | The source port range. If this value is not present, the entry matches any source port. |
| `DestinationPortRange` | [PortRange](shapes-8.md#portrange) | no |  | The destination port range. If this value is not present, the entry matches any destination port. |
| `TargetRouteTableId` | string | no |  | The ID of the transit gateway route table to which the entry routes matching traffic. |

### AthenaIntegration

- Kind: structure
- Describes integration options for Amazon Athena.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationResultS3DestinationArn` | string | yes |  | The location in Amazon S3 to store the generated CloudFormation template. |
| `PartitionLoadFrequency` | [PartitionLoadFrequency](shapes-8.md#partitionloadfrequency) | yes |  | The schedule for adding new partitions to the table. |
| `PartitionStartDate` | timestamp | no |  | The start date for the partition. |
| `PartitionEndDate` | timestamp | no |  | The end date for the partition. |

### BaselinePerformanceFactors

- Kind: structure
- The baseline performance to consider, using an instance family as a baseline reference. The instance family establishes the lowest acceptable level of performance. Amazon EC2 uses this baseline to guide instance type selection, but there is no guarantee that the selected instance types will always exceed the baseline for every application.<br>Currently, this parameter only supports CPU performance as a baseline performance factor. For example, specifying `c6i` would use the CPU performance of the `c6i` family as the baseline reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cpu` | [CpuPerformanceFactor](shapes-8.md#cpuperformancefactor) | no |  | The CPU performance to consider, using an instance family as the baseline reference. |

### BaselinePerformanceFactorsRequest

- Kind: structure
- The baseline performance to consider, using an instance family as a baseline reference. The instance family establishes the lowest acceptable level of performance. Amazon EC2 uses this baseline to guide instance type selection, but there is no guarantee that the selected instance types will always exceed the baseline for every application.<br>Currently, this parameter only supports CPU performance as a baseline performance factor. For example, specifying `c6i` would use the CPU performance of the `c6i` family as the baseline reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cpu` | [CpuPerformanceFactorRequest](shapes-8.md#cpuperformancefactorrequest) | no |  | The CPU performance to consider, using an instance family as the baseline reference. |

### CpuPerformanceFactor

- Kind: structure
- The CPU performance to consider, using an instance family as the baseline reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `References` | list<[PerformanceFactorReference](shapes-8.md#performancefactorreference)> | no |  | Specify an instance family to use as the baseline reference for CPU performance. All instance types that match your specified attributes will be compared against the CPU performance of the referenced instance family, regardless of CPU manufacturer or architecture differences.<br>Note:<br>Currently, only one instance family can be specified in the list. |

### CpuPerformanceFactorRequest

- Kind: structure
- The CPU performance to consider, using an instance family as the baseline reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `References` | list<[PerformanceFactorReferenceRequest](shapes-8.md#performancefactorreferencerequest)> | no |  | Specify an instance family to use as the baseline reference for CPU performance. All instance types that match your specified attributes will be compared against the CPU performance of the referenced instance family, regardless of CPU manufacturer or architecture differences.<br>Note:<br>Currently, only one instance family can be specified in the list. |

### CreateTransitGatewayConnectRequestOptions

- Kind: structure
- The options for a Connect attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [ProtocolValue](shapes-8.md#protocolvalue) | yes |  | The tunnel protocol. |

### CreateVolumePermission

- Kind: structure
- Describes the user or group to be added or removed from the list of create volume permissions for a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | no |  | The ID of the Amazon Web Services account to be added or removed. |
| `Group` | [PermissionGroup](shapes-8.md#permissiongroup) | no |  | The group to be added or removed. The possible value is `all`. |

### CreateVolumePermissionModifications

- Kind: structure
- Describes modifications to the list of create volume permissions for a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Add` | list<[CreateVolumePermission](shapes-8.md#createvolumepermission)> | no |  | Adds the specified Amazon Web Services account ID or group to the list. |
| `Remove` | list<[CreateVolumePermission](shapes-8.md#createvolumepermission)> | no |  | Removes the specified Amazon Web Services account ID or group from the list. |

### EbsInstanceBlockDevice

- Kind: structure
- Describes a parameter used to set up an EBS volume in a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachTime` | timestamp | no |  | The time stamp when the attachment initiated. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the volume is deleted on instance termination. |
| `Status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The attachment state. |
| `VolumeId` | string | no |  | The ID of the EBS volume. |
| `AssociatedResource` | string | no |  | The ARN of the Amazon Web Services-managed resource to which the volume is attached. |
| `VolumeOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the volume.<br>This parameter is returned only for volumes that are attached to Amazon Web Services-managed resources. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the EBS volume. |
| `EbsCardIndex` | integer | no |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | Reserved for future use. |
| `TrimState` | [TrimState](shapes-15.md#trimstate) | no |  | A read-only value that indicates whether the volume is reporting TRIM support to the operating system for this attachment. Amazon EBS sets this value from the volume's `TrimOnAttach` setting when the volume attaches, and the value doesn't change for the life of the attachment. You can't set `TrimState` directly. To change it, modify `TrimOnAttach`, then detach and reattach the volume. For volumes with Multi-Attach enabled, each attachment has its own `TrimState`. This value isn't returned for unattached volumes.<br>Valid values:<br>- `enabled`: The volume reports TRIM support to the operating system.<br>- `disabled`: The volume does not report TRIM support to the operating system. |

### FirewallStatefulRule

- Kind: structure
- Describes a stateful rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupArn` | string | no | length 1..1283 | The ARN of the stateful rule group. |
| `Sources` | list<string> | no |  | The source IP addresses, in CIDR notation. |
| `Destinations` | list<string> | no |  | The destination IP addresses, in CIDR notation. |
| `SourcePorts` | list<[PortRange](shapes-8.md#portrange)> | no |  | The source ports. |
| `DestinationPorts` | list<[PortRange](shapes-8.md#portrange)> | no |  | The destination ports. |
| `Protocol` | string | no |  | The protocol. |
| `RuleAction` | string | no |  | The rule action. The possible values are `pass`, `drop`, and `alert`. |
| `Direction` | string | no |  | The direction. The possible values are `FORWARD` and `ANY`. |

### FirewallStatelessRule

- Kind: structure
- Describes a stateless rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupArn` | string | no | length 1..1283 | The ARN of the stateless rule group. |
| `Sources` | list<string> | no |  | The source IP addresses, in CIDR notation. |
| `Destinations` | list<string> | no |  | The destination IP addresses, in CIDR notation. |
| `SourcePorts` | list<[PortRange](shapes-8.md#portrange)> | no |  | The source ports. |
| `DestinationPorts` | list<[PortRange](shapes-8.md#portrange)> | no |  | The destination ports. |
| `Protocols` | list<integer> | no |  | The protocols. |
| `RuleAction` | string | no |  | The rule action. The possible values are `pass`, `drop`, and `forward_to_site`. |
| `Priority` | integer | no | range -1..65535 | The rule priority. |

### FlexCostAllocationPolicyVersion

- Kind: structure
- Describes a version of a flex cost allocation policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyId` | string | no | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the policy. |
| `Version` | integer | no | range 1..2147483647 | The version number. |
| `NetworkResourceType` | [FlexCostAllocationNetworkResourceType](shapes-3.md#flexcostallocationnetworkresourcetype) | no |  | The type of network resource that the policy applies to. |
| `NatFcaPolicyDocument` | [NatFlexCostAllocationPolicyDocument](shapes-7.md#natflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for NAT gateways. |
| `InstanceFcaPolicyDocument` | [InstanceFlexCostAllocationPolicyDocument](shapes-4.md#instanceflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for EC2 instances. |
| `PcxFcaPolicyDocument` | [PcxFlexCostAllocationPolicyDocument](shapes-8.md#pcxflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for Amazon VPC peering connections. |
| `ShowBackEnabled` | boolean | no |  | Indicates whether showback reporting is enabled for this version of the policy. |
| `Description` | string | no |  | The description of this version of the policy. |
| `ExpectedEffectiveAt` | timestamp | no |  | The date and time when this version of the policy is expected to apply to network traffic. |
| `CreatedAt` | timestamp | no |  | The date and time when this version of the policy was created. |

### FpgaImageAttribute

- Kind: structure
- Describes an Amazon FPGA image (AFI) attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FpgaImageId` | string | no |  | The ID of the AFI. |
| `Name` | string | no |  | The name of the AFI. |
| `Description` | string | no |  | The description of the AFI. |
| `LoadPermissions` | list<[LoadPermission](shapes-8.md#loadpermission)> | no |  | The load permissions. |
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> | no |  | The product codes. |

### HostOffering

- Kind: structure
- Details about the Dedicated Host Reservation offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency of the offering. |
| `Duration` | integer | no |  | The duration of the offering (in seconds). |
| `HourlyPrice` | string | no |  | The hourly price of the offering. |
| `InstanceFamily` | string | no |  | The instance family of the offering. |
| `OfferingId` | string | no |  | The ID of the offering. |
| `PaymentOption` | [PaymentOption](shapes-8.md#paymentoption) | no |  | The available payment option. |
| `UpfrontPrice` | string | no |  | The upfront price of the offering. Does not apply to No Upfront offerings. |

### ImportInstanceTaskDetails

- Kind: structure
- Describes an import instance task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the task. |
| `InstanceId` | string | no |  | The ID of the instance. |
| `Platform` | [PlatformValues](shapes-8.md#platformvalues) | no |  | The instance operating system. |
| `Volumes` | list<[ImportInstanceVolumeDetailItem](shapes-4.md#importinstancevolumedetailitem)> | no |  | The volumes. |

### InstanceNetworkInterface

- Kind: structure
- Describes a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Association` | [InstanceNetworkInterfaceAssociation](shapes-4.md#instancenetworkinterfaceassociation) | no |  | The association information for an Elastic IPv4 associated with the network interface. |
| `Attachment` | [InstanceNetworkInterfaceAttachment](shapes-4.md#instancenetworkinterfaceattachment) | no |  | The network interface attachment. |
| `Description` | string | no |  | The description. |
| `Groups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> | no |  | The security groups. |
| `Ipv6Addresses` | list<[InstanceIpv6Address](shapes-4.md#instanceipv6address)> | no |  | The IPv6 addresses associated with the network interface. |
| `MacAddress` | string | no |  | The MAC address. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that created the network interface. |
| `PrivateDnsName` | string | no |  | The private DNS name. |
| `PrivateIpAddress` | string | no |  | The IPv4 address of the network interface within the subnet. |
| `PrivateIpAddresses` | list<[InstancePrivateIpAddress](shapes-4.md#instanceprivateipaddress)> | no |  | The private IPv4 addresses associated with the network interface. |
| `SourceDestCheck` | boolean | no |  | Indicates whether source/destination checking is enabled. |
| `Status` | [NetworkInterfaceStatus](shapes-7.md#networkinterfacestatus) | no |  | The status of the network interface. |
| `SubnetId` | string | no |  | The ID of the subnet. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `InterfaceType` | string | no |  | The type of network interface.<br>Valid values: `interface` \| `efa` \| `efa-only` \| `evs` \| `trunk` |
| `Ipv4Prefixes` | list<[InstanceIpv4Prefix](shapes-4.md#instanceipv4prefix)> | no |  | The IPv4 delegated prefixes that are assigned to the network interface. |
| `Ipv6Prefixes` | list<[InstanceIpv6Prefix](shapes-4.md#instanceipv6prefix)> | no |  | The IPv6 delegated prefixes that are assigned to the network interface. |
| `ConnectionTrackingConfiguration` | [ConnectionTrackingSpecificationResponse](shapes-2.md#connectiontrackingspecificationresponse) | no |  | A security group connection tracking configuration that enables you to set the timeout for connection tracking on an Elastic network interface. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the network interface. |

### InstanceNetworkInterfaceSpecification

- Kind: structure
- Describes a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociatePublicIpAddress` | boolean | no |  | Indicates whether to assign a public IPv4 address to an instance you launch in a VPC. The public IP address can only be assigned to a network interface for eth0, and can only be assigned to a new network interface, not an existing one. You cannot specify more than one network interface in the request. If launching into a default subnet, the default value is `true`.<br>Amazon Web Services charges for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4 Address tab on the [Amazon VPC pricing page](http://aws.amazon.com/vpc/pricing/). |
| `DeleteOnTermination` | boolean | no |  | If set to `true`, the interface is deleted when the instance is terminated. You can specify `true` only if creating a new network interface when launching an instance. |
| `Description` | string | no |  | The description of the network interface. Applies only if creating a network interface when launching an instance. |
| `DeviceIndex` | integer | no |  | The position of the network interface in the attachment order. A primary network interface has a device index of 0.<br>If you specify a network interface when launching an instance, you must specify the device index. |
| `Groups` | list<string> | no |  | The IDs of the security groups for the network interface. Applies only if creating a network interface when launching an instance. |
| `Ipv6AddressCount` | integer | no |  | A number of IPv6 addresses to assign to the network interface. Amazon EC2 chooses the IPv6 addresses from the range of the subnet. You cannot specify this option and the option to assign specific IPv6 addresses in the same request. You can specify this option if you've specified a minimum number of instances to launch. |
| `Ipv6Addresses` | list<[InstanceIpv6Address](shapes-4.md#instanceipv6address)> | no |  | The IPv6 addresses to assign to the network interface. You cannot specify this option and the option to assign a number of IPv6 addresses in the same request. You cannot specify this option if you've specified a minimum number of instances to launch. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface.<br>If you are creating a Spot Fleet, omit this parameter because you can’t specify a network interface ID in a launch specification. |
| `PrivateIpAddress` | string | no |  | The private IPv4 address of the network interface. Applies only if creating a network interface when launching an instance. You cannot specify this option if you're launching more than one instance in a [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html) request. |
| `PrivateIpAddresses` | list<[PrivateIpAddressSpecification](shapes-8.md#privateipaddressspecification)> | no |  | The private IPv4 addresses to assign to the network interface. Only one private IPv4 address can be designated as primary. You cannot specify this option if you're launching more than one instance in a [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html) request. |
| `SecondaryPrivateIpAddressCount` | integer | no |  | The number of secondary private IPv4 addresses. You can’t specify this parameter and also specify a secondary private IP address using the `PrivateIpAddress` parameter. |
| `SubnetId` | string | no |  | The ID of the subnet associated with the network interface. Applies only if creating a network interface when launching an instance. |
| `AssociateCarrierIpAddress` | boolean | no |  | Indicates whether to assign a carrier IP address to the network interface.<br>You can only assign a carrier IP address to a network interface that is in a subnet in a Wavelength Zone. For more information about carrier IP addresses, see [Carrier IP address](https://docs.aws.amazon.com/wavelength/latest/developerguide/how-wavelengths-work.html#provider-owned-ip) in the Amazon Web Services Wavelength Developer Guide. |
| `InterfaceType` | string | no |  | The type of network interface.<br>If you specify `efa-only`, do not assign any IP addresses to the network interface. EFA-only network interfaces do not support IP addresses.<br>Valid values: `interface` \| `efa` \| `efa-only` |
| `NetworkCardIndex` | integer | no |  | The index of the network card. Some instance types support multiple network cards. The primary network interface must be assigned to network card index 0. The default is network card index 0.<br>If you are using [RequestSpotInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotInstances.html) to create Spot Instances, omit this parameter because you can’t specify the network card index when using this API. To specify the network card index, use [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |
| `Ipv4Prefixes` | list<[Ipv4PrefixSpecificationRequest](shapes-6.md#ipv4prefixspecificationrequest)> | no |  | The IPv4 delegated prefixes to be assigned to the network interface. You cannot use this option if you use the `Ipv4PrefixCount` option. |
| `Ipv4PrefixCount` | integer | no |  | The number of IPv4 delegated prefixes to be automatically assigned to the network interface. You cannot use this option if you use the `Ipv4Prefix` option. |
| `Ipv6Prefixes` | list<[Ipv6PrefixSpecificationRequest](shapes-6.md#ipv6prefixspecificationrequest)> | no |  | The IPv6 delegated prefixes to be assigned to the network interface. You cannot use this option if you use the `Ipv6PrefixCount` option. |
| `Ipv6PrefixCount` | integer | no |  | The number of IPv6 delegated prefixes to be automatically assigned to the network interface. You cannot use this option if you use the `Ipv6Prefix` option. |
| `PrimaryIpv6` | boolean | no |  | The primary IPv6 address of the network interface. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. For more information about primary IPv6 addresses, see [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |
| `EnaSrdSpecification` | [EnaSrdSpecificationRequest](shapes-3.md#enasrdspecificationrequest) | no |  | Specifies the ENA Express settings for the network interface that's attached to the instance. |
| `ConnectionTrackingSpecification` | [ConnectionTrackingSpecificationRequest](shapes-2.md#connectiontrackingspecificationrequest) | no |  | A security group connection tracking specification that enables you to set the timeout for connection tracking on an Elastic network interface. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues to be created with the instance. |

### IntegrateServices

- Kind: structure
- Describes service integrations with VPC Flow logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AthenaIntegrations` | list<[AthenaIntegration](shapes-8.md#athenaintegration)> | no | length 1..10 | Information about the integration with Amazon Athena. |

### LaunchPermission

- Kind: structure
- Describes a launch permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationArn` | string | no |  | The Amazon Resource Name (ARN) of an organization. |
| `OrganizationalUnitArn` | string | no |  | The Amazon Resource Name (ARN) of an organizational unit (OU). |
| `UserId` | string | no |  | The Amazon Web Services account ID.<br>Constraints: Up to 10 000 account IDs can be specified in a single request. |
| `Group` | [PermissionGroup](shapes-8.md#permissiongroup) | no |  | The name of the group. |

### LaunchPermissionModifications

- Kind: structure
- Describes a launch permission modification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Add` | list<[LaunchPermission](shapes-8.md#launchpermission)> | no |  | The Amazon Web Services account ID, organization ARN, or OU ARN to add to the list of launch permissions for the AMI. |
| `Remove` | list<[LaunchPermission](shapes-8.md#launchpermission)> | no |  | The Amazon Web Services account ID, organization ARN, or OU ARN to remove from the list of launch permissions for the AMI. |

### LaunchTemplateInstanceNetworkInterfaceSpecification

- Kind: structure
- Describes a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociateCarrierIpAddress` | boolean | no |  | Indicates whether to associate a Carrier IP address with eth0 for a new network interface.<br>Use this option when you launch an instance in a Wavelength Zone and want to associate a Carrier IP address with the network interface. For more information about Carrier IP addresses, see [Carrier IP address](https://docs.aws.amazon.com/wavelength/latest/developerguide/how-wavelengths-work.html#provider-owned-ip) in the Wavelength Developer Guide. |
| `AssociatePublicIpAddress` | boolean | no |  | Indicates whether to associate a public IPv4 address with eth0 for a new network interface.<br>Amazon Web Services charges for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4 Address tab on the [Amazon VPC pricing page](http://aws.amazon.com/vpc/pricing/). |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the network interface is deleted when the instance is terminated. |
| `Description` | string | no |  | A description for the network interface. |
| `DeviceIndex` | integer | no |  | The device index for the network interface attachment. |
| `Groups` | list<string> | no |  | The IDs of one or more security groups. |
| `InterfaceType` | string | no |  | The type of network interface. |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses for the network interface. |
| `Ipv6Addresses` | list<[InstanceIpv6Address](shapes-4.md#instanceipv6address)> | no |  | The IPv6 addresses for the network interface. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `PrivateIpAddress` | string | no |  | The primary private IPv4 address of the network interface. |
| `PrivateIpAddresses` | list<[PrivateIpAddressSpecification](shapes-8.md#privateipaddressspecification)> | no |  | One or more private IPv4 addresses. |
| `SecondaryPrivateIpAddressCount` | integer | no |  | The number of secondary private IPv4 addresses for the network interface. |
| `SubnetId` | string | no |  | The ID of the subnet for the network interface. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `Ipv4Prefixes` | list<[Ipv4PrefixSpecificationResponse](shapes-6.md#ipv4prefixspecificationresponse)> | no |  | One or more IPv4 prefixes assigned to the network interface. |
| `Ipv4PrefixCount` | integer | no |  | The number of IPv4 prefixes that Amazon Web Services automatically assigned to the network interface. |
| `Ipv6Prefixes` | list<[Ipv6PrefixSpecificationResponse](shapes-6.md#ipv6prefixspecificationresponse)> | no |  | One or more IPv6 prefixes assigned to the network interface. |
| `Ipv6PrefixCount` | integer | no |  | The number of IPv6 prefixes that Amazon Web Services automatically assigned to the network interface. |
| `PrimaryIpv6` | boolean | no |  | The primary IPv6 address of the network interface. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. For more information about primary IPv6 addresses, see [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |
| `EnaSrdSpecification` | [LaunchTemplateEnaSrdSpecification](shapes-6.md#launchtemplateenasrdspecification) | no |  | Contains the ENA Express settings for instances launched from your launch template. |
| `ConnectionTrackingSpecification` | [ConnectionTrackingSpecification](shapes-2.md#connectiontrackingspecification) | no |  | A security group connection tracking specification that enables you to set the timeout for connection tracking on an Elastic network interface. For more information, see [Idle connection tracking timeout](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues created with the instance. |

### LaunchTemplateInstanceNetworkInterfaceSpecificationRequest

- Kind: structure
- The parameters for a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociateCarrierIpAddress` | boolean | no |  | Associates a Carrier IP address with eth0 for a new network interface.<br>Use this option when you launch an instance in a Wavelength Zone and want to associate a Carrier IP address with the network interface. For more information about Carrier IP addresses, see [Carrier IP addresses](https://docs.aws.amazon.com/wavelength/latest/developerguide/how-wavelengths-work.html#provider-owned-ip) in the Wavelength Developer Guide. |
| `AssociatePublicIpAddress` | boolean | no |  | Associates a public IPv4 address with eth0 for a new network interface.<br>Amazon Web Services charges for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4 Address tab on the [Amazon VPC pricing page](http://aws.amazon.com/vpc/pricing/). |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the network interface is deleted when the instance is terminated. |
| `Description` | string | no |  | A description for the network interface. |
| `DeviceIndex` | integer | no |  | The device index for the network interface attachment. The primary network interface has a device index of 0. Each network interface is of type `interface`, you must specify a device index. If you create a launch template that includes secondary network interfaces but not a primary network interface, then you must add a primary network interface as a launch parameter when you launch an instance from the template. |
| `Groups` | list<string> | no |  | The IDs of one or more security groups. |
| `InterfaceType` | string | no |  | The type of network interface. To create an Elastic Fabric Adapter (EFA), specify `efa` or `efa`. For more information, see [Elastic Fabric Adapter for AI/ML and HPC workloads on Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html) in the Amazon EC2 User Guide.<br>If you are not creating an EFA, specify `interface` or omit this parameter.<br>If you specify `efa-only`, do not assign any IP addresses to the network interface. EFA-only network interfaces do not support IP addresses.<br>Valid values: `interface` \| `efa` \| `efa-only` |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to assign to a network interface. Amazon EC2 automatically selects the IPv6 addresses from the subnet range. You can't use this option if specifying specific IPv6 addresses. |
| `Ipv6Addresses` | list<[InstanceIpv6AddressRequest](shapes-4.md#instanceipv6addressrequest)> | no |  | One or more specific IPv6 addresses from the IPv6 CIDR block range of your subnet. You can't use this option if you're specifying a number of IPv6 addresses. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `PrivateIpAddress` | string | no |  | The primary private IPv4 address of the network interface. |
| `PrivateIpAddresses` | list<[PrivateIpAddressSpecification](shapes-8.md#privateipaddressspecification)> | no |  | One or more private IPv4 addresses. |
| `SecondaryPrivateIpAddressCount` | integer | no |  | The number of secondary private IPv4 addresses to assign to a network interface. |
| `SubnetId` | string | no |  | The ID of the subnet for the network interface. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. Some instance types support multiple network cards. The primary network interface must be assigned to network card index 0. The default is network card index 0. |
| `Ipv4Prefixes` | list<[Ipv4PrefixSpecificationRequest](shapes-6.md#ipv4prefixspecificationrequest)> | no |  | One or more IPv4 prefixes to be assigned to the network interface. You cannot use this option if you use the `Ipv4PrefixCount` option. |
| `Ipv4PrefixCount` | integer | no |  | The number of IPv4 prefixes to be automatically assigned to the network interface. You cannot use this option if you use the `Ipv4Prefix` option. |
| `Ipv6Prefixes` | list<[Ipv6PrefixSpecificationRequest](shapes-6.md#ipv6prefixspecificationrequest)> | no |  | One or more IPv6 prefixes to be assigned to the network interface. You cannot use this option if you use the `Ipv6PrefixCount` option. |
| `Ipv6PrefixCount` | integer | no |  | The number of IPv6 prefixes to be automatically assigned to the network interface. You cannot use this option if you use the `Ipv6Prefix` option. |
| `PrimaryIpv6` | boolean | no |  | The primary IPv6 address of the network interface. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. For more information about primary IPv6 addresses, see [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |
| `EnaSrdSpecification` | [EnaSrdSpecificationRequest](shapes-3.md#enasrdspecificationrequest) | no |  | Configure ENA Express settings for your launch template. |
| `ConnectionTrackingSpecification` | [ConnectionTrackingSpecificationRequest](shapes-2.md#connectiontrackingspecificationrequest) | no |  | A security group connection tracking specification that enables you to set the timeout for connection tracking on an Elastic network interface. For more information, see [Idle connection tracking timeout](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues to be created with the instance. |

### LoadPermission

- Kind: structure
- Describes a load permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | no |  | The Amazon Web Services account ID. |
| `Group` | [PermissionGroup](shapes-8.md#permissiongroup) | no |  | The name of the group. |

### LoadPermissionModifications

- Kind: structure
- Describes modifications to the load permissions of an Amazon FPGA image (AFI).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Add` | list<[LoadPermissionRequest](shapes-8.md#loadpermissionrequest)> | no |  | The load permissions to add. |
| `Remove` | list<[LoadPermissionRequest](shapes-8.md#loadpermissionrequest)> | no |  | The load permissions to remove. |

### LoadPermissionRequest

- Kind: structure
- Describes a load permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Group` | [PermissionGroup](shapes-8.md#permissiongroup) | no |  | The name of the group. |
| `UserId` | string | no |  | The Amazon Web Services account ID. |

### NetworkInterfaceType

- Kind: enum

| Value | Description |
|---|---|
| `interface` |  |
| `natGateway` |  |
| `efa` |  |
| `efa-only` |  |
| `trunk` |  |
| `load_balancer` |  |
| `network_load_balancer` |  |
| `vpc_endpoint` |  |
| `branch` |  |
| `transit_gateway` |  |
| `lambda` |  |
| `quicksight` |  |
| `global_accelerator_managed` |  |
| `api_gateway_managed` |  |
| `gateway_load_balancer` |  |
| `gateway_load_balancer_endpoint` |  |
| `iot_rules_managed` |  |
| `aws_codestar_connections_managed` |  |

### NetworkProtocolEnum

- Kind: enum

| Value | Description |
|---|---|
| `http` |  |
| `https` |  |

### NeuronDeviceCoreInfo

- Kind: structure
- Describes the cores available to the neuron accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of cores available to the neuron accelerator. |
| `Version` | integer | no |  | The version of the neuron accelerator. |

### NeuronDeviceInfo

- Kind: structure
- Describes the neuron accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of neuron accelerators for the instance type. |
| `Name` | string | no |  | The name of the neuron accelerator. |
| `CoreInfo` | [NeuronDeviceCoreInfo](shapes-8.md#neurondevicecoreinfo) | no |  | Describes the cores available to each neuron accelerator. |
| `MemoryInfo` | [NeuronDeviceMemoryInfo](shapes-8.md#neurondevicememoryinfo) | no |  | Describes the memory available to each neuron accelerator. |

### NeuronDeviceMemoryInfo

- Kind: structure
- Describes the memory available to the neuron accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMiB` | integer | no |  | The size of the memory available to the neuron accelerator, in MiB. |

### NeuronInfo

- Kind: structure
- Describes the neuron accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NeuronDevices` | list<[NeuronDeviceInfo](shapes-8.md#neurondeviceinfo)> | no |  | Describes the neuron accelerators for the instance type. |
| `TotalNeuronDeviceMemoryInMiB` | integer | no |  | The total size of the memory for the neuron accelerators for the instance type, in MiB. |

### NewDhcpConfiguration

- Kind: structure
- Describes a DHCP configuration option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The name of a DHCP option. |
| `Values` | list<string> | no |  | The values for the DHCP option. |

### NitroEnclavesSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |

### NitroTpmInfo

- Kind: structure
- Describes the supported NitroTPM versions for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportedVersions` | list<string> | no |  | Indicates the supported NitroTPM versions. |

### NitroTpmSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |

### OfferingClassType

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `convertible` |  |

### OfferingTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `Heavy Utilization` |  |
| `Medium Utilization` |  |
| `Light Utilization` |  |
| `No Upfront` |  |
| `Partial Upfront` |  |
| `All Upfront` |  |

### OidcOptions

- Kind: structure
- Describes the options for an OpenID Connect-compatible user-identity trust provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issuer` | string | no |  | The OIDC issuer. |
| `AuthorizationEndpoint` | string | no |  | The OIDC authorization endpoint. |
| `TokenEndpoint` | string | no |  | The OIDC token endpoint. |
| `UserInfoEndpoint` | string | no |  | The OIDC user info endpoint. |
| `ClientId` | string | no |  | The client identifier. |
| `ClientSecret` | string | no | sensitive | The client secret. |
| `Scope` | string | no |  | The OpenID Connect (OIDC) scope specified. |

### OnDemandAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `lowestPrice` |  |
| `prioritized` |  |

### OnDemandOptions

- Kind: structure
- Describes the configuration of On-Demand Instances in an EC2 Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [FleetOnDemandAllocationStrategy](shapes-3.md#fleetondemandallocationstrategy) | no |  | The strategy that determines the order of the launch template overrides to use in fulfilling On-Demand capacity.<br>`lowest-price` - EC2 Fleet uses price to determine the order, launching the lowest price first.<br>`prioritized` - EC2 Fleet uses the priority that you assigned to each launch template override, launching the highest priority first.<br>Default: `lowest-price` |
| `CapacityReservationOptions` | [CapacityReservationOptions](shapes-3.md#capacityreservationoptions) | no |  | The strategy for using unused Capacity Reservations for fulfilling On-Demand capacity.<br>Supported only for fleets of type `instant`. |
| `SingleInstanceType` | boolean | no |  | Indicates that the fleet uses a single instance type to launch all On-Demand Instances in the fleet.<br>Supported only for fleets of type `instant`. |
| `SingleAvailabilityZone` | boolean | no |  | Indicates that the fleet launches all On-Demand Instances into a single Availability Zone.<br>Supported only for fleets of type `instant`. |
| `MinTargetCapacity` | integer | no |  | The minimum target capacity for On-Demand Instances in the fleet. If this minimum capacity isn't reached, no instances are launched.<br>Constraints: Maximum value of `1000`. Supported only for fleets of type `instant`.<br>At least one of the following must be specified: `SingleAvailabilityZone` \| `SingleInstanceType` |
| `MaxTotalPrice` | string | no |  | The maximum amount per hour for On-Demand Instances that you're willing to pay.<br>Note:<br>If your fleet includes T instances that are configured as `unlimited`, and if their average CPU usage exceeds the baseline utilization, you will incur a charge for surplus credits. The `maxTotalPrice` does not account for surplus credits, and, if you use surplus credits, your final cost might be higher than what you specified for `maxTotalPrice`. For more information, see [Surplus credits can incur charges](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode-concepts.html#unlimited-mode-surplus-credits) in the Amazon EC2 User Guide. |

### OnDemandOptionsRequest

- Kind: structure
- Describes the configuration of On-Demand Instances in an EC2 Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [FleetOnDemandAllocationStrategy](shapes-3.md#fleetondemandallocationstrategy) | no |  | The strategy that determines the order of the launch template overrides to use in fulfilling On-Demand capacity.<br>`lowest-price` - EC2 Fleet uses price to determine the order, launching the lowest price first.<br>`prioritized` - EC2 Fleet uses the priority that you assigned to each launch template override, launching the highest priority first.<br>Default: `lowest-price` |
| `CapacityReservationOptions` | [CapacityReservationOptionsRequest](shapes-3.md#capacityreservationoptionsrequest) | no |  | The strategy for using unused Capacity Reservations for fulfilling On-Demand capacity.<br>Supported only for fleets of type `instant`. |
| `SingleInstanceType` | boolean | no |  | Indicates that the fleet uses a single instance type to launch all On-Demand Instances in the fleet.<br>Supported only for fleets of type `instant`. |
| `SingleAvailabilityZone` | boolean | no |  | Indicates that the fleet launches all On-Demand Instances into a single Availability Zone.<br>Supported only for fleets of type `instant`. |
| `MinTargetCapacity` | integer | no |  | The minimum target capacity for On-Demand Instances in the fleet. If this minimum capacity isn't reached, no instances are launched.<br>Constraints: Maximum value of `1000`. Supported only for fleets of type `instant`.<br>At least one of the following must be specified: `SingleAvailabilityZone` \| `SingleInstanceType` |
| `MaxTotalPrice` | string | no |  | The maximum amount per hour for On-Demand Instances that you're willing to pay.<br>Note:<br>If your fleet includes T instances that are configured as `unlimited`, and if their average CPU usage exceeds the baseline utilization, you will incur a charge for surplus credits. The `MaxTotalPrice` does not account for surplus credits, and, if you use surplus credits, your final cost might be higher than what you specified for `MaxTotalPrice`. For more information, see [Surplus credits can incur charges](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode-concepts.html#unlimited-mode-surplus-credits) in the Amazon EC2 User Guide. |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `add` |  |
| `remove` |  |

### OperatorRequest

- Kind: structure
- The service provider that manages the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | string | no |  | The service provider that manages the resource. |

### OperatorResponse

- Kind: structure
- Describes whether the resource is managed by a service provider and, if so, describes the service provider that manages it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Managed` | boolean | no |  | If `true`, the resource is managed by a service provider. |
| `Principal` | string | no |  | If `managed` is `true`, then the principal is returned. The principal is the service provider that manages the resource. |
| `HiddenByDefault` | boolean | no |  | If `true`, the resource is hidden by default based on the managed resource visibility settings for the account. |

### OutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `csv` |  |
| `parquet` |  |

### PacketHeaderStatement

- Kind: structure
- Describes a packet header statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAddresses` | list<string> | no |  | The source addresses. |
| `DestinationAddresses` | list<string> | no |  | The destination addresses. |
| `SourcePorts` | list<string> | no |  | The source ports. |
| `DestinationPorts` | list<string> | no |  | The destination ports. |
| `SourcePrefixLists` | list<string> | no |  | The source prefix lists. |
| `DestinationPrefixLists` | list<string> | no |  | The destination prefix lists. |
| `Protocols` | list<[Protocol](shapes-8.md#protocol)> | no |  | The protocols. |

### PacketHeaderStatementRequest

- Kind: structure
- Describes a packet header statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAddresses` | list<string> | no |  | The source addresses. |
| `DestinationAddresses` | list<string> | no |  | The destination addresses. |
| `SourcePorts` | list<string> | no |  | The source ports. |
| `DestinationPorts` | list<string> | no |  | The destination ports. |
| `SourcePrefixLists` | list<string> | no |  | The source prefix lists. |
| `DestinationPrefixLists` | list<string> | no |  | The destination prefix lists. |
| `Protocols` | list<[Protocol](shapes-8.md#protocol)> | no |  | The protocols. |

### PartitionLoadFrequency

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `daily` |  |
| `weekly` |  |
| `monthly` |  |

### PathFilter

- Kind: structure
- Describes a set of filters for a path analysis. Use path filters to scope the analysis when there can be multiple resulting paths.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAddress` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The source IPv4 address. |
| `SourcePortRange` | [FilterPortRange](shapes-3.md#filterportrange) | no |  | The source port range. |
| `DestinationAddress` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The destination IPv4 address. |
| `DestinationPortRange` | [FilterPortRange](shapes-3.md#filterportrange) | no |  | The destination port range. |

### PayerResponsibility

- Kind: enum

| Value | Description |
|---|---|
| `ServiceOwner` |  |

### PayerResponsibilityEntry

- Kind: structure
- Describes a payer responsibility setting for a VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [PayerResponsibilityScope](shapes-8.md#payerresponsibilityscope) | no |  | The scope of usage/charges. |
| `PayerResponsibilityType` | [PayerResponsibilityType](shapes-8.md#payerresponsibilitytype) | no |  | The Amazon Web Services account to which the usage is charged. |

### PayerResponsibilityScope

- Kind: enum

| Value | Description |
|---|---|
| `vpc-endpoint-charges` |  |
| `resource-gateway-charges` |  |

### PayerResponsibilityType

- Kind: enum

| Value | Description |
|---|---|
| `vpc-endpoint-account` |  |
| `resource-gateway-account` |  |
| `vpc-endpoint-service-account` |  |

### PaymentOption

- Kind: enum

| Value | Description |
|---|---|
| `AllUpfront` |  |
| `PartialUpfront` |  |
| `NoUpfront` |  |

### PciId

- Kind: structure
- Describes the data that identifies an Amazon FPGA image (AFI) on the PCI bus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceId` | string | no |  | The ID of the device. |
| `VendorId` | string | no |  | The ID of the vendor. |
| `SubsystemId` | string | no |  | The ID of the subsystem. |
| `SubsystemVendorId` | string | no |  | The ID of the vendor for the subsystem. |

### PcxFlexCostAllocationPolicyDocument

- Kind: structure
- Describes the cost allocation policy document for Amazon VPC peering connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportingGranularity` | list<[FlexCostAllocationReportingGranularity](shapes-3.md#flexcostallocationreportinggranularity)> | yes | length 1..1 | The resource granularity level at which networking costs are allocated. This parameter is required. Specify exactly one value. Valid values are `eni`, `ec2`, `subnet`, `vpc`, `account`, `peering-id`, and `cidr`. |
| `Dimensions` | list<[FlexCostAllocationCostDimension](shapes-3.md#flexcostallocationcostdimension)> | yes | length 1..2 | The cost dimensions to report. This parameter is required. The only valid value is `data-transfer`. |
| `CidrRangeSpecifications` | [FlexCostAllocationCidrRangeSpecifications](shapes-3.md#flexcostallocationcidrrangespecifications) | no |  | The CIDR range mappings to use for cost allocation. Specify this value when `ReportingGranularity` is `cidr`, and omit it otherwise. |

### PeeringAttachmentStatus

- Kind: structure
- The status of the transit gateway peering attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The status code. |
| `Message` | string | no |  | The status message, if applicable. |

### PeeringConnectionOptions

- Kind: structure
- Describes the VPC peering connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowDnsResolutionFromRemoteVpc` | boolean | no |  | If true, the public DNS hostnames of instances in the specified VPC resolve to private IP addresses when queried from instances in the peer VPC. |
| `AllowEgressFromLocalClassicLinkToRemoteVpc` | boolean | no |  | Deprecated. |
| `AllowEgressFromLocalVpcToRemoteClassicLink` | boolean | no |  | Deprecated. |
| `AllowMultipathResilience` | boolean | no |  | Indicates whether this side of the VPC peering connection allows multipath resilience. |
| `MultipathResilienceMode` | [MultipathResilienceMode](shapes-7.md#multipathresiliencemode) | no |  | The multipath resilience mode for this side of the VPC peering connection. This value is present only when this side allows multipath resilience. |

### PeeringConnectionOptionsRequest

- Kind: structure
- The VPC peering connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowDnsResolutionFromRemoteVpc` | boolean | no |  | If true, enables a local VPC to resolve public DNS hostnames to private IP addresses when queried from instances in the peer VPC. |
| `AllowEgressFromLocalClassicLinkToRemoteVpc` | boolean | no |  | Deprecated. |
| `AllowEgressFromLocalVpcToRemoteClassicLink` | boolean | no |  | Deprecated. |
| `AllowMultipathResilience` | boolean | no |  | Specifies whether you allow multipath resilience for this side of the VPC peering connection. Multipath resilience is supported only for inter-Region VPC peering connections between supported Regions. It takes effect only when both the requester and the accepter allow it. If you don't specify this parameter, the current setting doesn't change. |
| `MultipathResilienceMode` | [MultipathResilienceMode](shapes-7.md#multipathresiliencemode) | no |  | The multipath resilience mode. You can specify this parameter only if `AllowMultipathResilience` is `true`.<br>The following value is valid:<br>- `always-on` – Replicates traffic across multiple network paths while multipath resilience is in effect.<br>If `AllowMultipathResilience` is `true` and you don't specify a mode, the default is `always-on`. |

### PeeringTgwInfo

- Kind: structure
- Information about the transit gateway in the peering attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `CoreNetworkId` | string | no |  | The ID of the core network where the transit gateway peer is located. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway. |
| `Region` | string | no |  | The Region of the transit gateway. |

### PerformanceFactorReference

- Kind: structure
- Specify an instance family to use as the baseline reference for CPU performance. All instance types that match your specified attributes will be compared against the CPU performance of the referenced instance family, regardless of CPU manufacturer or architecture.<br>Note:<br>Currently, only one instance family can be specified in the list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceFamily` | string | no |  | The instance family to use as a baseline reference.<br>Note:<br>Ensure that you specify the correct value for the instance family. The instance family is everything before the period (`.`) in the instance type name. For example, in the instance type `c6i.large`, the instance family is `c6i`, not `c6`. For more information, see [Amazon EC2 instance type naming conventions](https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-type-names.html) in Amazon EC2 Instance Types.<br>The following instance families are not supported for performance protection:<br>- `c1`<br>- `g3` \| `g3s`<br>- `hpc7g`<br>- `m1` \| `m2`<br>- `mac1` \| `mac2` \| `mac2-m1ultra` \| `mac2-m2` \| `mac2-m2pro`<br>- `p3dn` \| `p4d` \| `p5`<br>- `t1`<br>- `u-12tb1` \| `u-18tb1` \| `u-24tb1` \| `u-3tb1` \| `u-6tb1` \| `u-9tb1` \| `u7i-12tb` \| `u7in-16tb` \| `u7in-24tb` \| `u7in-32tb`<br>If you enable performance protection by specifying a supported instance family, the returned instance types will exclude the above unsupported instance families.<br>If you specify an unsupported instance family as a value for baseline performance, the API returns an empty response for [GetInstanceTypesFromInstanceRequirements](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceTypesFromInstanceRequirements) and an exception for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet), [RequestSpotFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotFleet), [ModifyFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyFleet), and [ModifySpotFleetRequest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifySpotFleetRequest). |

### PerformanceFactorReferenceRequest

- Kind: structure
- Specify an instance family to use as the baseline reference for CPU performance. All instance types that match your specified attributes will be compared against the CPU performance of the referenced instance family, regardless of CPU manufacturer or architecture.<br>Note:<br>Currently, only one instance family can be specified in the list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceFamily` | string | no |  | The instance family to use as a baseline reference.<br>Note:<br>Ensure that you specify the correct value for the instance family. The instance family is everything before the period (`.`) in the instance type name. For example, in the instance type `c6i.large`, the instance family is `c6i`, not `c6`. For more information, see [Amazon EC2 instance type naming conventions](https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-type-names.html) in Amazon EC2 Instance Types.<br>The following instance families are not supported for performance protection:<br>- `c1`<br>- `g3` \| `g3s`<br>- `hpc7g`<br>- `m1` \| `m2`<br>- `mac1` \| `mac2` \| `mac2-m1ultra` \| `mac2-m2` \| `mac2-m2pro`<br>- `p3dn` \| `p4d` \| `p5`<br>- `t1`<br>- `u-12tb1` \| `u-18tb1` \| `u-24tb1` \| `u-3tb1` \| `u-6tb1` \| `u-9tb1` \| `u7i-12tb` \| `u7in-16tb` \| `u7in-24tb` \| `u7in-32tb`<br>If you enable performance protection by specifying a supported instance family, the returned instance types will exclude the above unsupported instance families.<br>If you specify an unsupported instance family as a value for baseline performance, the API returns an empty response for [GetInstanceTypesFromInstanceRequirements](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceTypesFromInstanceRequirements) and an exception for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet), [RequestSpotFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotFleet), [ModifyFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyFleet), and [ModifySpotFleetRequest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifySpotFleetRequest). |

### PeriodType

- Kind: enum

| Value | Description |
|---|---|
| `five-minutes` |  |
| `fifteen-minutes` |  |
| `one-hour` |  |
| `three-hours` |  |
| `one-day` |  |
| `one-week` |  |

### PermissionGroup

- Kind: enum

| Value | Description |
|---|---|
| `all` |  |

### PermissionType

- Kind: enum

| Value | Description |
|---|---|
| `vpc-endpoint` |  |
| `transit-gateway-attachment` |  |

### Phase1DHGroupNumbersListValue

- Kind: structure
- The Diffie-Hellmann group number for phase 1 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | The Diffie-Hellmann group number. |

### Phase1DHGroupNumbersRequestListValue

- Kind: structure
- Specifies a Diffie-Hellman group number for the VPN tunnel for phase 1 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | The Diffie-Hellmann group number. |

### Phase1EncryptionAlgorithmsListValue

- Kind: structure
- The encryption algorithm for phase 1 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The value for the encryption algorithm. |

### Phase1EncryptionAlgorithmsRequestListValue

- Kind: structure
- Specifies the encryption algorithm for the VPN tunnel for phase 1 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The value for the encryption algorithm. |

### Phase1IntegrityAlgorithmsListValue

- Kind: structure
- The integrity algorithm for phase 1 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The value for the integrity algorithm. |

### Phase1IntegrityAlgorithmsRequestListValue

- Kind: structure
- Specifies the integrity algorithm for the VPN tunnel for phase 1 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The value for the integrity algorithm. |

### Phase2DHGroupNumbersListValue

- Kind: structure
- The Diffie-Hellmann group number for phase 2 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | The Diffie-Hellmann group number. |

### Phase2DHGroupNumbersRequestListValue

- Kind: structure
- Specifies a Diffie-Hellman group number for the VPN tunnel for phase 2 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | The Diffie-Hellmann group number. |

### Phase2EncryptionAlgorithmsListValue

- Kind: structure
- The encryption algorithm for phase 2 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The encryption algorithm. |

### Phase2EncryptionAlgorithmsRequestListValue

- Kind: structure
- Specifies the encryption algorithm for the VPN tunnel for phase 2 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The encryption algorithm. |

### Phase2IntegrityAlgorithmsListValue

- Kind: structure
- The integrity algorithm for phase 2 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The integrity algorithm. |

### Phase2IntegrityAlgorithmsRequestListValue

- Kind: structure
- Specifies the integrity algorithm for the VPN tunnel for phase 2 IKE negotiations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The integrity algorithm. |

### PhcSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |

### PlacementGroupInfo

- Kind: structure
- Describes the placement group support of the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportedStrategies` | list<[PlacementGroupStrategy](shapes-8.md#placementgroupstrategy)> | no |  | The supported placement group types. |

### PlacementGroupState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### PlacementGroupStrategy

- Kind: enum

| Value | Description |
|---|---|
| `cluster` |  |
| `partition` |  |
| `spread` |  |

### PlacementResponse

- Kind: structure
- Describes the placement of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no |  | The name of the placement group that the instance is in. |

### PlacementStrategy

- Kind: enum

| Value | Description |
|---|---|
| `cluster` |  |
| `spread` |  |
| `partition` |  |
| `precision-time` |  |

### PlatformValues

- Kind: enum

| Value | Description |
|---|---|
| `Windows` |  |

### PoolCidrBlock

- Kind: structure
- Describes a CIDR block for an address pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The CIDR block. |

### PortRange

- Kind: structure
- Describes a range of ports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | integer | no |  | The first port in the range. |
| `To` | integer | no |  | The last port in the range. |

### PrefixList

- Kind: structure
- Describes prefixes for Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidrs` | list<string> | no |  | The IP address range of the Amazon Web Services service. |
| `PrefixListId` | string | no |  | The ID of the prefix. |
| `PrefixListName` | string | no |  | The name of the prefix. |

### PrefixListAssociation

- Kind: structure
- Describes the resource with which a prefix list is associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceOwner` | string | no |  | The owner of the resource. |

### PrefixListEntry

- Kind: structure
- Describes a prefix list entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The CIDR block. |
| `Description` | string | no |  | The description. |

### PrefixListId

- Kind: structure
- Describes a prefix list ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the security group rule that references this prefix list ID.<br>Constraints: Up to 255 characters in length. Allowed characters are a-z, A-Z, 0-9, spaces, and .\_-:/()#,@[]+=;{}!$\* |
| `PrefixListId` | string | no |  | The ID of the prefix. |

### PrefixListState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |
| `restore-in-progress` |  |
| `restore-complete` |  |
| `restore-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### PriceSchedule

- Kind: structure
- Describes the price for a Reserved Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Active` | boolean | no |  | The current price schedule, as determined by the term remaining for the Reserved Instance in the listing.<br>A specific price schedule is always in effect, but only one price schedule can be active at any time. Take, for example, a Reserved Instance listing that has five months remaining in its term. When you specify price schedules for five months and two months, this means that schedule 1, covering the first three months of the remaining term, will be active during months 5, 4, and 3. Then schedule 2, covering the last two months of the term, will be active for months 2 and 1. |
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency for transacting the Reserved Instance resale. At this time, the only supported currency is `USD`. |
| `Price` | double | no |  | The fixed price for the term. |
| `Term` | long | no |  | The number of months remaining in the reservation. For example, 2 is the second to the last month before the capacity reservation expires. |

### PriceScheduleSpecification

- Kind: structure
- Describes the price for a Reserved Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Term` | long | no |  | The number of months remaining in the reservation. For example, 2 is the second to the last month before the capacity reservation expires. |
| `Price` | double | no |  | The fixed price for the term. |
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency for transacting the Reserved Instance resale. At this time, the only supported currency is `USD`. |

### PricingDetail

- Kind: structure
- Describes a Reserved Instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of reservations available for the price. |
| `Price` | double | no |  | The price per instance. |

### PrincipalIdFormat

- Kind: structure
- PrincipalIdFormat description

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | PrincipalIdFormatARN description |
| `Statuses` | list<[IdFormat](shapes-4.md#idformat)> | no |  | PrincipalIdFormatStatuses description |

### PrincipalType

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `Service` |  |
| `OrganizationUnit` |  |
| `Account` |  |
| `User` |  |
| `Role` |  |

### PrivateDnsDetails

- Kind: structure
- Information about the Private DNS name for interface endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateDnsName` | string | no |  | The private DNS name assigned to the VPC endpoint service. |

### PrivateDnsNameConfiguration

- Kind: structure
- Information about the private DNS name for the service endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [DnsNameState](shapes-2.md#dnsnamestate) | no |  | The verification state of the VPC endpoint service.<br>Consumers of the endpoint service can use the private name only when the state is `verified`. |
| `Type` | string | no |  | The endpoint service verification type, for example TXT. |
| `Value` | string | no |  | The value the service provider adds to the private DNS name domain record before verification. |
| `Name` | string | no |  | The name of the record subdomain the service provider needs to create. The service provider adds the `value` text to the `name`. |

### PrivateDnsNameOptionsOnLaunch

- Kind: structure
- Describes the options for instance hostnames.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostnameType` | [HostnameType](shapes-4.md#hostnametype) | no |  | The type of hostname for EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the instance IPv4 address. For IPv6 only subnets, an instance DNS name must be based on the instance ID. For dual-stack subnets, you can specify whether DNS names use the instance IPv4 address or the instance ID. |
| `EnableResourceNameDnsARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `EnableResourceNameDnsAAAARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostname with DNS AAAA records. |

### PrivateDnsNameOptionsRequest

- Kind: structure
- Describes the options for instance hostnames.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostnameType` | [HostnameType](shapes-4.md#hostnametype) | no |  | The type of hostname for EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the instance IPv4 address. For IPv6 only subnets, an instance DNS name must be based on the instance ID. For dual-stack subnets, you can specify whether DNS names use the instance IPv4 address or the instance ID. |
| `EnableResourceNameDnsARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `EnableResourceNameDnsAAAARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records. |

### PrivateDnsNameOptionsResponse

- Kind: structure
- Describes the options for instance hostnames.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostnameType` | [HostnameType](shapes-4.md#hostnametype) | no |  | The type of hostname to assign to an instance. |
| `EnableResourceNameDnsARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `EnableResourceNameDnsAAAARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records. |

### PrivateIpAddressSpecification

- Kind: structure
- Describes a secondary private IPv4 address for a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | boolean | no |  | Indicates whether the private IPv4 address is the primary private IPv4 address. Only one IPv4 address can be designated as primary. |
| `PrivateIpAddress` | string | no |  | The private IPv4 address. |

### ProductCode

- Kind: structure
- Describes a product code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductCodeId` | string | no |  | The product code. |
| `ProductCodeType` | [ProductCodeValues](shapes-8.md#productcodevalues) | no |  | The type of product code. |

### ProductCodeValues

- Kind: enum

| Value | Description |
|---|---|
| `devpay` |  |
| `marketplace` |  |

### PropagatingVgw

- Kind: structure
- Describes a virtual private gateway propagating route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayId` | string | no |  | The ID of the virtual private gateway. |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `tcp` |  |
| `udp` |  |

### ProtocolValue

- Kind: enum

| Value | Description |
|---|---|
| `gre` |  |

### ProvisionedBandwidth

- Kind: structure
- Reserved. If you need to sustain traffic greater than the [documented limits](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-gateways), contact Amazon Web Services Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisionTime` | timestamp | no |  | Reserved. |
| `Provisioned` | string | no |  | Reserved. |
| `RequestTime` | timestamp | no |  | Reserved. |
| `Requested` | string | no |  | Reserved. |
| `Status` | string | no |  | Reserved. |

### PtrUpdateStatus

- Kind: structure
- The status of an updated pointer (PTR) record for an Elastic IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The value for the PTR record update. |
| `Status` | string | no |  | The status of the PTR record update. |
| `Reason` | string | no |  | The reason for the PTR record update. |

### PublicIpDnsNameOptions

- Kind: structure
- Public hostname type options. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsHostnameType` | string | no |  | The public hostname type. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide. |
| `PublicIpv4DnsName` | string | no |  | An IPv4-enabled public hostname for a network interface. Requests from within the VPC resolve to the private primary IPv4 address of the network interface. Requests from the internet resolve to the public IPv4 address of the network interface. |
| `PublicIpv6DnsName` | string | no |  | An IPv6-enabled public hostname for a network interface. Requests from within the VPC or from the internet resolve to the IPv6 GUA of the network interface. |
| `PublicDualStackDnsName` | string | no |  | A dual-stack public hostname for a network interface. Requests from within the VPC resolve to both the private IPv4 address and the IPv6 Global Unicast Address of the network interface. Requests from the internet resolve to both the public IPv4 and the IPv6 GUA address of the network interface. |

### PublicIpDnsOption

- Kind: enum

| Value | Description |
|---|---|
| `public-dual-stack-dns-name` |  |
| `public-ipv4-dns-name` |  |
| `public-ipv6-dns-name` |  |

### PublicIpv4PoolRange

- Kind: structure
- Describes an address range of an IPv4 address pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirstAddress` | string | no |  | The first IP address in the range. |
| `LastAddress` | string | no |  | The last IP address in the range. |
| `AddressCount` | integer | no |  | The number of addresses in the range. |
| `AvailableAddressCount` | integer | no |  | The number of available addresses in the range. |

### Purchase

- Kind: structure
- Describes the result of the purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency in which the `UpfrontPrice` and `HourlyPrice` amounts are specified. At this time, the only supported currency is `USD`. |
| `Duration` | integer | no |  | The duration of the reservation's term in seconds. |
| `HostIdSet` | list<string> | no |  | The IDs of the Dedicated Hosts associated with the reservation. |
| `HostReservationId` | string | no |  | The ID of the reservation. |
| `HourlyPrice` | string | no |  | The hourly price of the reservation per hour. |
| `InstanceFamily` | string | no |  | The instance family on the Dedicated Host that the reservation can be associated with. |
| `PaymentOption` | [PaymentOption](shapes-8.md#paymentoption) | no |  | The payment option for the reservation. |
| `UpfrontPrice` | string | no |  | The upfront price of the reservation. |

### PurchaseRequest

- Kind: structure
- Describes a request to purchase Scheduled Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | yes |  | The number of instances. |
| `PurchaseToken` | string | yes |  | The purchase token. |

### RIProductDescription

- Kind: enum

| Value | Description |
|---|---|
| `Linux/UNIX` |  |
| `Linux/UNIX (Amazon VPC)` |  |
| `Windows` |  |
| `Windows (Amazon VPC)` |  |

### RebootMigrationSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |

### RecurringCharge

- Kind: structure
- Describes a recurring charge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amount` | double | no |  | The amount of the recurring charge. |
| `Frequency` | [RecurringChargeFrequency](shapes-8.md#recurringchargefrequency) | no |  | The frequency of the recurring charge. |

### RecurringChargeFrequency

- Kind: enum

| Value | Description |
|---|---|
| `Hourly` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `PeeringConnectionOptions`: the model description of `AllowEgressFromLocalClassicLinkToRemoteVpc` says "Deprecated."; the model description of `AllowEgressFromLocalVpcToRemoteClassicLink` says "Deprecated.".
- Deprecated: members of the data type `PeeringConnectionOptionsRequest`: the model description of `AllowEgressFromLocalClassicLinkToRemoteVpc` says "Deprecated."; the model description of `AllowEgressFromLocalVpcToRemoteClassicLink` says "Deprecated.".

## Related

- [README](README.md)
