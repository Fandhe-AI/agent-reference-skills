---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 13/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L153183-L153193 (shape `VerifiedAccessEndpointAttachmentType`, lines 153183-153193 of the model file, verbatim):

```json
    "com.amazonaws.ec2#VerifiedAccessEndpointAttachmentType": {
      "type": "enum",
      "members": {
        "vpc": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "vpc"
          }
        }
      }
    },
```

## Options / Props

### AccessScopeAnalysisFinding

- Kind: structure
- Describes a finding for a Network Access Scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysisId` | string | no |  | The ID of the Network Access Scope analysis. |
| `NetworkInsightsAccessScopeId` | string | no |  | The ID of the Network Access Scope. |
| `FindingId` | string | no |  | The ID of the finding. |
| `FindingComponents` | list<[PathComponent](shapes-13.md#pathcomponent)> | no |  | The finding components. |

### CapacityReservationFleet

- Kind: structure
- Information about a Capacity Reservation Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationFleetId` | string | no |  | The ID of the Capacity Reservation Fleet. |
| `CapacityReservationFleetArn` | string | no |  | The ARN of the Capacity Reservation Fleet. |
| `State` | [CapacityReservationFleetState](shapes-1.md#capacityreservationfleetstate) | no |  | The state of the Capacity Reservation Fleet. Possible states include:<br>- `submitted` - The Capacity Reservation Fleet request has been submitted and Amazon Elastic Compute Cloud is preparing to create the Capacity Reservations.<br>- `modifying` - The Capacity Reservation Fleet is being modified. The Fleet remains in this state until the modification is complete.<br>- `active` - The Capacity Reservation Fleet has fulfilled its total target capacity and it is attempting to maintain this capacity. The Fleet remains in this state until it is modified or deleted.<br>- `partially_fulfilled` - The Capacity Reservation Fleet has partially fulfilled its total target capacity. There is insufficient Amazon EC2 to fulfill the total target capacity. The Fleet is attempting to asynchronously fulfill its total target capacity.<br>- `expiring` - The Capacity Reservation Fleet has reach its end date and it is in the process of expiring. One or more of its Capacity reservations might still be active.<br>- `expired` - The Capacity Reservation Fleet has reach its end date. The Fleet and its Capacity Reservations are expired. The Fleet can't create new Capacity Reservations.<br>- `cancelling` - The Capacity Reservation Fleet is in the process of being cancelled. One or more of its Capacity reservations might still be active.<br>- `cancelled` - The Capacity Reservation Fleet has been manually cancelled. The Fleet and its Capacity Reservations are cancelled and the Fleet can't create new Capacity Reservations.<br>- `failed` - The Capacity Reservation Fleet failed to reserve capacity for the specified instance types. |
| `TotalTargetCapacity` | integer | no |  | The total number of capacity units for which the Capacity Reservation Fleet reserves capacity. For more information, see [Total target capacity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#target-capacity) in the Amazon EC2 User Guide. |
| `TotalFulfilledCapacity` | double | no |  | The capacity units that have been fulfilled. |
| `Tenancy` | [FleetCapacityReservationTenancy](shapes-3.md#fleetcapacityreservationtenancy) | no |  | The tenancy of the Capacity Reservation Fleet. Tenancies include:<br>- `default` - The Capacity Reservation Fleet is created on hardware that is shared with other Amazon Web Services accounts.<br>- `dedicated` - The Capacity Reservation Fleet is created on single-tenant hardware that is dedicated to a single Amazon Web Services account. |
| `EndDate` | timestamp | no |  | The date and time at which the Capacity Reservation Fleet expires. |
| `CreateTime` | timestamp | no |  | The date and time at which the Capacity Reservation Fleet was created. |
| `InstanceMatchCriteria` | [FleetInstanceMatchCriteria](shapes-3.md#fleetinstancematchcriteria) | no |  | Indicates the type of instance launches that the Capacity Reservation Fleet accepts. All Capacity Reservations in the Fleet inherit this instance matching criteria.<br>Currently, Capacity Reservation Fleets support `open` instance matching criteria only. This means that instances that have matching attributes (instance type, platform, and Availability Zone) run in the Capacity Reservations automatically. Instances do not need to explicitly target a Capacity Reservation Fleet to use its reserved capacity. |
| `AllocationStrategy` | string | no |  | The strategy used by the Capacity Reservation Fleet to determine which of the specified instance types to use. For more information, see For more information, see [Allocation strategy](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#allocation-strategy) in the Amazon EC2 User Guide. |
| `InstanceTypeSpecifications` | list<[FleetCapacityReservation](shapes-6.md#fleetcapacityreservation)> | no |  | Information about the instance types for which to reserve the capacity. |
| `InstanceRequirements` | [InstanceRequirementsRequest](shapes-13.md#instancerequirementsrequest) | no |  | Reserved for internal use. |
| `AvailabilityZone` | string | no |  | Reserved for internal use. |
| `AvailabilityZoneId` | string | no |  | Reserved for internal use. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the Capacity Reservation Fleet. |

### CreateVerifiedAccessEndpointCidrOptions

- Kind: structure
- Describes the CIDR options for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The protocol. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. |
| `Cidr` | string | no |  | The CIDR. |
| `PortRanges` | list<[CreateVerifiedAccessEndpointPortRange](shapes-2.md#createverifiedaccessendpointportrange)> | no |  | The port ranges. |

### CreateVerifiedAccessEndpointEniOptions

- Kind: structure
- Describes the network interface options when creating an Amazon Web Services Verified Access endpoint using the `network-interface` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The IP protocol. |
| `Port` | integer | no | range 1..65535 | The IP port number. |
| `PortRanges` | list<[CreateVerifiedAccessEndpointPortRange](shapes-2.md#createverifiedaccessendpointportrange)> | no |  | The port ranges. |

### CreateVerifiedAccessEndpointLoadBalancerOptions

- Kind: structure
- Describes the load balancer options when creating an Amazon Web Services Verified Access endpoint using the `load-balancer` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The IP protocol. |
| `Port` | integer | no | range 1..65535 | The IP port number. |
| `LoadBalancerArn` | string | no |  | The ARN of the load balancer. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. You can specify only one subnet per Availability Zone. |
| `PortRanges` | list<[CreateVerifiedAccessEndpointPortRange](shapes-2.md#createverifiedaccessendpointportrange)> | no |  | The port ranges. |

### CreateVerifiedAccessEndpointRdsOptions

- Kind: structure
- Describes the RDS options for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The protocol. |
| `Port` | integer | no | range 1..65535 | The port. |
| `RdsDbInstanceArn` | string | no |  | The ARN of the RDS instance. |
| `RdsDbClusterArn` | string | no |  | The ARN of the DB cluster. |
| `RdsDbProxyArn` | string | no |  | The ARN of the RDS proxy. |
| `RdsEndpoint` | string | no |  | The RDS endpoint. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. You can specify only one subnet per Availability Zone. |

### Explanation

- Kind: structure
- Describes an explanation code for an unreachable path. For more information, see [Reachability Analyzer explanation codes](https://docs.aws.amazon.com/vpc/latest/reachability/explanation-codes.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Acl` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The network ACL. |
| `AclRule` | [AnalysisAclRule](shapes-8.md#analysisaclrule) | no |  | The network ACL rule. |
| `Address` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The IPv4 address, in CIDR notation. |
| `Addresses` | list<string> | no |  | The IPv4 addresses, in CIDR notation. |
| `AttachedTo` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The resource to which the component is attached. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones. |
| `AvailabilityZoneIds` | list<string> | no |  | The IDs of the Availability Zones. |
| `Cidrs` | list<string> | no |  | The CIDR ranges. |
| `Component` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The component. |
| `CustomerGateway` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The customer gateway. |
| `Destination` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The destination. |
| `DestinationVpc` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The destination VPC. |
| `Direction` | string | no |  | The direction. The following are the possible values:<br>- egress<br>- ingress |
| `ExplanationCode` | string | no |  | The explanation code. |
| `IngressRouteTable` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The route table. |
| `InternetGateway` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The internet gateway. |
| `LoadBalancerArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the load balancer. |
| `ClassicLoadBalancerListener` | [AnalysisLoadBalancerListener](shapes-1.md#analysisloadbalancerlistener) | no |  | The listener for a Classic Load Balancer. |
| `LoadBalancerListenerPort` | integer | no | range 0..65535 | The listener port of the load balancer. |
| `LoadBalancerTarget` | [AnalysisLoadBalancerTarget](shapes-1.md#analysisloadbalancertarget) | no |  | The target. |
| `LoadBalancerTargetGroup` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The target group. |
| `LoadBalancerTargetGroups` | list<[AnalysisComponent](shapes-1.md#analysiscomponent)> | no |  | The target groups. |
| `LoadBalancerTargetPort` | integer | no | range 0..65535 | The target port. |
| `ElasticLoadBalancerListener` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The load balancer listener. |
| `MissingComponent` | string | no |  | The missing component. |
| `NatGateway` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The NAT gateway. |
| `NetworkInterface` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The network interface. |
| `PacketField` | string | no |  | The packet field. |
| `VpcPeeringConnection` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The VPC peering connection. |
| `Port` | integer | no | range 0..65535 | The port. |
| `PortRanges` | list<[PortRange](shapes-8.md#portrange)> | no |  | The port ranges. |
| `PrefixList` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The prefix list. |
| `Protocols` | list<string> | no |  | The protocols. |
| `RouteTableRoute` | [AnalysisRouteTableRoute](shapes-1.md#analysisroutetableroute) | no |  | The route table route. |
| `RouteTable` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The route table. |
| `SecurityGroup` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The security group. |
| `SecurityGroupRule` | [AnalysisSecurityGroupRule](shapes-8.md#analysissecuritygrouprule) | no |  | The security group rule. |
| `SecurityGroups` | list<[AnalysisComponent](shapes-1.md#analysiscomponent)> | no |  | The security groups. |
| `SourceVpc` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The source VPC. |
| `State` | string | no |  | The state. |
| `Subnet` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The subnet. |
| `SubnetRouteTable` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The route table for the subnet. |
| `Vpc` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The component VPC. |
| `VpcEndpoint` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The VPC endpoint. |
| `VpnConnection` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The VPN connection. |
| `VpnGateway` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The VPN gateway. |
| `TransitGateway` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The transit gateway. |
| `TransitGatewayRouteTable` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The transit gateway route table. |
| `TransitGatewayRouteTableRoute` | [TransitGatewayRouteTableRoute](shapes-13.md#transitgatewayroutetableroute) | no |  | The transit gateway route table route. |
| `TransitGatewayPolicyTable` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The transit gateway policy table. |
| `TransitGatewayPolicyTableEntry` | [AnalysisTransitGatewayPolicyTableEntry](shapes-8.md#analysistransitgatewaypolicytableentry) | no |  | The transit gateway policy table entry. |
| `TransitGatewayAttachment` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The transit gateway attachment. |
| `ComponentAccount` | string | no | pattern `^\d{12}$` | The Amazon Web Services account for the component. |
| `ComponentRegion` | string | no | pattern `^[a-z]{2}-[a-z]+-[1-9]+$` | The Region for the component. |
| `FirewallStatelessRule` | [FirewallStatelessRule](shapes-8.md#firewallstatelessrule) | no |  | The Network Firewall stateless rule. |
| `FirewallStatefulRule` | [FirewallStatefulRule](shapes-8.md#firewallstatefulrule) | no |  | The Network Firewall stateful rule. |

### ImageDiskContainer

- Kind: structure
- Describes the disk container object for an import image task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | The description of the disk image. |
| `DeviceName` | string | no |  | The block device mapping for the disk. |
| `Format` | string | no |  | The format of the disk image being imported.<br>Valid values: `OVA` \| `VHD` \| `VHDX` \| `VMDK` \| `RAW` |
| `SnapshotId` | string | no |  | The ID of the EBS snapshot to be used for importing the snapshot. |
| `Url` | string | no | sensitive | The URL to the Amazon S3-based disk image being imported. The URL can either be a https URL (https://..) or an Amazon S3 URL (s3://..) |
| `UserBucket` | [UserBucket](shapes-13.md#userbucket) | no |  | The S3 bucket for the disk image. |

### ImportImageTask

- Kind: structure
- Describes an import image task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Architecture` | string | no |  | The architecture of the virtual machine.<br>Valid values: `i386` \| `x86_64` \| `arm64` |
| `Description` | string | no |  | A description of the import task. |
| `Encrypted` | boolean | no |  | Indicates whether the image is encrypted. |
| `Hypervisor` | string | no |  | The target hypervisor for the import task.<br>Valid values: `xen` |
| `ImageId` | string | no |  | The ID of the Amazon Machine Image (AMI) of the imported virtual machine. |
| `ImportTaskId` | string | no |  | The ID of the import image task. |
| `KmsKeyId` | string | no |  | The identifier for the KMS key that was used to create the encrypted image. |
| `LicenseType` | string | no |  | The license type of the virtual machine. |
| `Platform` | string | no |  | The description string for the import image task. |
| `Progress` | string | no |  | The percentage of progress of the import image task. |
| `SnapshotDetails` | list<[SnapshotDetail](shapes-13.md#snapshotdetail)> | no |  | Information about the snapshots. |
| `Status` | string | no |  | A brief status for the import image task. |
| `StatusMessage` | string | no |  | A descriptive status message for the import image task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the import image task. |
| `LicenseSpecifications` | list<[ImportImageLicenseConfigurationResponse](shapes-4.md#importimagelicenseconfigurationresponse)> | no |  | The ARNs of the license configurations that are associated with the import image task. |
| `UsageOperation` | string | no |  | The usage operation value. |
| `BootMode` | [BootModeValues](shapes-1.md#bootmodevalues) | no |  | The boot mode of the virtual machine. |

### ImportInstanceLaunchSpecification

- Kind: structure
- Describes the launch specification for VM import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Architecture` | [ArchitectureValues](shapes-1.md#architecturevalues) | no |  | The architecture of the instance. |
| `GroupNames` | list<string> | no |  | The security group names. |
| `GroupIds` | list<string> | no |  | The security group IDs. |
| `AdditionalInfo` | string | no |  | Reserved. |
| `UserData` | [UserData](shapes-13.md#userdata) | no | sensitive | The Base64-encoded user data to make available to the instance. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. For more information about the instance types that you can import, see [Instance Types](https://docs.aws.amazon.com/vm-import/latest/userguide/vmie_prereqs.html#vmimport-instance-types) in the VM Import/Export User Guide. |
| `Placement` | [Placement](shapes-12.md#placement) | no |  | The placement information for the instance. |
| `Monitoring` | boolean | no |  | Indicates whether monitoring is enabled. |
| `SubnetId` | string | no |  | [EC2-VPC] The ID of the subnet in which to launch the instance. |
| `InstanceInitiatedShutdownBehavior` | [ShutdownBehavior](shapes-10.md#shutdownbehavior) | no |  | Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown). |
| `PrivateIpAddress` | string | no |  | [EC2-VPC] An available IP address from the IP address range of the subnet. |

### ImportSnapshotTask

- Kind: structure
- Describes an import snapshot task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the import snapshot task. |
| `ImportTaskId` | string | no |  | The ID of the import snapshot task. |
| `SnapshotTaskDetail` | [SnapshotTaskDetail](shapes-13.md#snapshottaskdetail) | no |  | Describes an import snapshot task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the import snapshot task. |

### InstanceFamilyCreditSpecification

- Kind: structure
- Describes the default credit option for CPU usage of a burstable performance instance family.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceFamily` | [UnlimitedSupportedInstanceFamily](shapes-13.md#unlimitedsupportedinstancefamily) | no |  | The instance family. |
| `CpuCredits` | string | no |  | The default credit option for CPU usage of the instance family. Valid values are `standard` and `unlimited`. |

### InstanceRequirements

- Kind: structure
- The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with these attributes.<br>You must specify `VCpuCount` and `MemoryMiB`. All other attributes are optional. Any unspecified optional attribute is set to its default.<br>When you specify multiple attributes, you get instance types that satisfy all of the specified attributes. If you specify multiple values for an attribute, you get instance types that satisfy any of the specified values.<br>To limit the list of instance types from which Amazon EC2 can identify matching instance types, you can use one of the following parameters, but not both in the same request:<br>- `AllowedInstanceTypes` - The instance types to include in the list. All other instance types are ignored, even if they match your specified attributes.<br>- `ExcludedInstanceTypes` - The instance types to exclude from the list, even if they match your specified attributes.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`.<br>Attribute-based instance type selection is only supported when using Auto Scaling groups, EC2 Fleet, and Spot Fleet to launch instances. If you plan to use the launch template in the [launch instance wizard](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-instance-wizard.html) or with the [RunInstances API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html), you can't specify `InstanceRequirements`.<br>For more information, see [Create mixed instances group using attribute-based instance type selection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-mixed-instances-group-attribute-based-instance-type-selection.html) in the Amazon EC2 Auto Scaling User Guide, and also [Specify attributes for instance type selection for EC2 Fleet or Spot Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html) and [Spot placement score](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-placement-score.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VCpuCount` | [VCpuCountRange](shapes-13.md#vcpucountrange) | no |  | The minimum and maximum number of vCPUs. |
| `MemoryMiB` | [MemoryMiB](shapes-7.md#memorymib) | no |  | The minimum and maximum amount of memory, in MiB. |
| `CpuManufacturers` | list<[CpuManufacturer](shapes-2.md#cpumanufacturer)> | no |  | The CPU manufacturers to include.<br>- For instance types with Intel CPUs, specify `intel`.<br>- For instance types with AMD CPUs, specify `amd`.<br>- For instance types with Amazon Web Services CPUs, specify `amazon-web-services`.<br>- For instance types with Apple CPUs, specify `apple`.<br>Note:<br>Don't confuse the CPU manufacturer with the CPU architecture. Instances will be launched with a compatible CPU architecture based on the Amazon Machine Image (AMI) that you specify in your launch template.<br>Default: Any manufacturer |
| `MemoryGiBPerVCpu` | [MemoryGiBPerVCpu](shapes-7.md#memorygibpervcpu) | no |  | The minimum and maximum amount of memory per vCPU, in GiB.<br>Default: No minimum or maximum limits |
| `ExcludedInstanceTypes` | list<string> | no | length 0..400 | The instance types to exclude.<br>You can use strings with one or more wild cards, represented by an asterisk (`*`), to exclude an instance type, size, or generation. The following are examples: `m5.8xlarge`, `c5*.*`, `m5a.*`, `r*`, `*3*`.<br>For example, if you specify `c5*`,Amazon EC2 will exclude the entire C5 instance family, which includes all C5a and C5n instance types. If you specify `m5a.*`, Amazon EC2 will exclude all the M5a instance types, but not the M5n instance types.<br>Note:<br>If you specify `ExcludedInstanceTypes`, you can't specify `AllowedInstanceTypes`.<br>Default: No excluded instance types |
| `InstanceGenerations` | list<[InstanceGeneration](shapes-4.md#instancegeneration)> | no |  | Indicates whether current or previous generation instance types are included. The current generation instance types are recommended for use. Current generation instance types are typically the latest two to three generations in each instance family. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide.<br>For current generation instance types, specify `current`.<br>For previous generation instance types, specify `previous`.<br>Default: Current and previous generation instance types |
| `SpotMaxPricePercentageOverLowestPrice` | integer | no |  | [Price protection] The price protection threshold for Spot Instances, as a percentage higher than an identified Spot price. The identified Spot price is the Spot price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified Spot price is from the lowest priced current generation instance types, and failing that, from the lowest priced previous generation instance types that match your attributes. When Amazon EC2 selects instance types with your attributes, it will exclude instance types whose Spot price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>If you set `TargetCapacityUnitType` to `vcpu` or `memory-mib`, the price protection threshold is applied based on the per-vCPU or per-memory price instead of the per-instance price.<br>This parameter is not supported for [GetSpotPlacementScores](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetSpotPlacementScores.html) and [GetInstanceTypesFromInstanceRequirements](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceTypesFromInstanceRequirements.html).<br>Note:<br>Only one of `SpotMaxPricePercentageOverLowestPrice` or `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` can be specified. If you don't specify either, Amazon EC2 will automatically apply optimal price protection to consistently select from a wide range of instance types. To indicate no price protection threshold for Spot Instances, meaning you want to consider all instance types that match your attributes, include one of these parameters and specify a high value, such as `999999`.<br>Default: `100` |
| `OnDemandMaxPricePercentageOverLowestPrice` | integer | no |  | [Price protection] The price protection threshold for On-Demand Instances, as a percentage higher than an identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. When Amazon EC2 selects instance types with your attributes, it will exclude instance types whose price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>To turn off price protection, specify a high value, such as `999999`.<br>This parameter is not supported for [GetSpotPlacementScores](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetSpotPlacementScores.html) and [GetInstanceTypesFromInstanceRequirements](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceTypesFromInstanceRequirements.html).<br>Note:<br>If you set `TargetCapacityUnitType` to `vcpu` or `memory-mib`, the price protection threshold is applied based on the per-vCPU or per-memory price instead of the per-instance price.<br>Default: `20` |
| `BareMetal` | [BareMetal](shapes-1.md#baremetal) | no |  | Indicates whether bare metal instance types must be included, excluded, or required.<br>- To include bare metal instance types, specify `included`.<br>- To require only bare metal instance types, specify `required`.<br>- To exclude bare metal instance types, specify `excluded`.<br>Default: `excluded` |
| `BurstablePerformance` | [BurstablePerformance](shapes-1.md#burstableperformance) | no |  | Indicates whether burstable performance T instance types are included, excluded, or required. For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html).<br>- To include burstable performance instance types, specify `included`.<br>- To require only burstable performance instance types, specify `required`.<br>- To exclude burstable performance instance types, specify `excluded`.<br>Default: `excluded` |
| `RequireHibernateSupport` | boolean | no |  | Indicates whether instance types must support hibernation for On-Demand Instances.<br>This parameter is not supported for [GetSpotPlacementScores](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetSpotPlacementScores.html).<br>Default: `false` |
| `NetworkInterfaceCount` | [NetworkInterfaceCount](shapes-7.md#networkinterfacecount) | no |  | The minimum and maximum number of network interfaces.<br>Default: No minimum or maximum limits |
| `LocalStorage` | [LocalStorage](shapes-7.md#localstorage) | no |  | Indicates whether instance types with instance store volumes are included, excluded, or required. For more information, [Amazon EC2 instance store](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html) in the Amazon EC2 User Guide.<br>- To include instance types with instance store volumes, specify `included`.<br>- To require only instance types with instance store volumes, specify `required`.<br>- To exclude instance types with instance store volumes, specify `excluded`.<br>Default: `included` |
| `LocalStorageTypes` | list<[LocalStorageType](shapes-7.md#localstoragetype)> | no |  | The type of local storage that is required.<br>- For instance types with hard disk drive (HDD) storage, specify `hdd`.<br>- For instance types with solid state drive (SSD) storage, specify `ssd`.<br>Default: `hdd` and `ssd` |
| `TotalLocalStorageGB` | [TotalLocalStorageGB](shapes-12.md#totallocalstoragegb) | no |  | The minimum and maximum amount of total local storage, in GB.<br>Default: No minimum or maximum limits |
| `BaselineEbsBandwidthMbps` | [BaselineEbsBandwidthMbps](shapes-1.md#baselineebsbandwidthmbps) | no |  | The minimum and maximum baseline bandwidth to Amazon EBS, in Mbps. For more information, see [Amazon EBS–optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide.<br>Default: No minimum or maximum limits |
| `AcceleratorTypes` | list<[AcceleratorType](shapes-1.md#acceleratortype)> | no |  | The accelerator types that must be on the instance type.<br>- For instance types with FPGA accelerators, specify `fpga`.<br>- For instance types with GPU accelerators, specify `gpu`.<br>- For instance types with Inference accelerators, specify `inference`.<br>- For instance types with Media accelerators, specify `media`.<br>Default: Any accelerator type |
| `AcceleratorCount` | [AcceleratorCount](shapes-1.md#acceleratorcount) | no |  | The minimum and maximum number of accelerators (GPUs, FPGAs, or Amazon Web Services Inferentia chips) on an instance.<br>To exclude accelerator-enabled instance types, set `Max` to `0`.<br>Default: No minimum or maximum limits |
| `AcceleratorManufacturers` | list<[AcceleratorManufacturer](shapes-1.md#acceleratormanufacturer)> | no |  | Indicates whether instance types must have accelerators by specific manufacturers.<br>- For instance types with Amazon Web Services devices, specify `amazon-web-services`.<br>- For instance types with AMD devices, specify `amd`.<br>- For instance types with Habana devices, specify `habana`.<br>- For instance types with NVIDIA devices, specify `nvidia`.<br>- For instance types with Xilinx devices, specify `xilinx`.<br>Default: Any manufacturer |
| `AcceleratorNames` | list<[AcceleratorName](shapes-1.md#acceleratorname)> | no |  | The accelerators that must be on the instance type.<br>- For instance types with NVIDIA A10G GPUs, specify `a10g`.<br>- For instance types with NVIDIA A100 GPUs, specify `a100`.<br>- For instance types with NVIDIA H100 GPUs, specify `h100`.<br>- For instance types with Amazon Web Services Inferentia chips, specify `inferentia`.<br>- For instance types with Amazon Web Services Inferentia2 chips, specify `inferentia2`.<br>- For instance types with Habana Gaudi HL-205 GPUs, specify `gaudi-hl-205`.<br>- For instance types with NVIDIA GRID K520 GPUs, specify `k520`.<br>- For instance types with NVIDIA K80 GPUs, specify `k80`.<br>- For instance types with NVIDIA L4 GPUs, specify `l4`.<br>- For instance types with NVIDIA L40S GPUs, specify `l40s`.<br>- For instance types with NVIDIA M60 GPUs, specify `m60`.<br>- For instance types with AMD Radeon Pro V520 GPUs, specify `radeon-pro-v520`.<br>- For instance types with Amazon Web Services Trainium chips, specify `trainium`.<br>- For instance types with Amazon Web Services Trainium2 chips, specify `trainium2`.<br>- For instance types with NVIDIA T4 GPUs, specify `t4`.<br>- For instance types with NVIDIA T4G GPUs, specify `t4g`.<br>- For instance types with Xilinx U30 cards, specify `u30`.<br>- For instance types with Xilinx VU9P FPGAs, specify `vu9p`.<br>- For instance types with NVIDIA V100 GPUs, specify `v100`.<br>Default: Any accelerator |
| `AcceleratorTotalMemoryMiB` | [AcceleratorTotalMemoryMiB](shapes-1.md#acceleratortotalmemorymib) | no |  | The minimum and maximum amount of total accelerator memory, in MiB.<br>Default: No minimum or maximum limits |
| `NetworkBandwidthGbps` | [NetworkBandwidthGbps](shapes-7.md#networkbandwidthgbps) | no |  | The minimum and maximum amount of network bandwidth, in gigabits per second (Gbps).<br>Default: No minimum or maximum limits |
| `AllowedInstanceTypes` | list<string> | no | length 0..400 | The instance types to apply your specified attributes against. All other instance types are ignored, even if they match your specified attributes.<br>You can use strings with one or more wild cards, represented by an asterisk (`*`), to allow an instance type, size, or generation. The following are examples: `m5.8xlarge`, `c5*.*`, `m5a.*`, `r*`, `*3*`.<br>For example, if you specify `c5*`,Amazon EC2 will allow the entire C5 instance family, which includes all C5a and C5n instance types. If you specify `m5a.*`, Amazon EC2 will allow all the M5a instance types, but not the M5n instance types.<br>Note:<br>If you specify `AllowedInstanceTypes`, you can't specify `ExcludedInstanceTypes`.<br>Default: All instance types |
| `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` | integer | no |  | [Price protection] The price protection threshold for Spot Instances, as a percentage of an identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified price is from the lowest priced current generation instance types, and failing that, from the lowest priced previous generation instance types that match your attributes. When Amazon EC2 selects instance types with your attributes, it will exclude instance types whose price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>If you set `TargetCapacityUnitType` to `vcpu` or `memory-mib`, the price protection threshold is based on the per vCPU or per memory price instead of the per instance price.<br>Note:<br>Only one of `SpotMaxPricePercentageOverLowestPrice` or `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` can be specified. If you don't specify either, Amazon EC2 will automatically apply optimal price protection to consistently select from a wide range of instance types. To indicate no price protection threshold for Spot Instances, meaning you want to consider all instance types that match your attributes, include one of these parameters and specify a high value, such as `999999`. |
| `BaselinePerformanceFactors` | [BaselinePerformanceFactors](shapes-8.md#baselineperformancefactors) | no |  | The baseline performance to consider, using an instance family as a baseline reference. The instance family establishes the lowest acceptable level of performance. Amazon EC2 uses this baseline to guide instance type selection, but there is no guarantee that the selected instance types will always exceed the baseline for every application. Currently, this parameter only supports CPU performance as a baseline performance factor. For more information, see [Performance protection](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html#ec2fleet-abis-performance-protection) in the Amazon EC2 User Guide. |
| `RequireEncryptionInTransit` | boolean | no |  | Specifies whether instance types must support encrypting in-transit traffic between instances. For more information, including the supported instance types, see [Encryption in transit](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html#encryption-transit) in the Amazon EC2 User Guide.<br>Default: `false` |

### InstanceRequirementsRequest

- Kind: structure
- The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with these attributes.<br>You must specify `VCpuCount` and `MemoryMiB`. All other attributes are optional. Any unspecified optional attribute is set to its default.<br>When you specify multiple attributes, you get instance types that satisfy all of the specified attributes. If you specify multiple values for an attribute, you get instance types that satisfy any of the specified values.<br>To limit the list of instance types from which Amazon EC2 can identify matching instance types, you can use one of the following parameters, but not both in the same request:<br>- `AllowedInstanceTypes` - The instance types to include in the list. All other instance types are ignored, even if they match your specified attributes.<br>- `ExcludedInstanceTypes` - The instance types to exclude from the list, even if they match your specified attributes.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`.<br>Attribute-based instance type selection is only supported when using Auto Scaling groups, EC2 Fleet, and Spot Fleet to launch instances. If you plan to use the launch template in the [launch instance wizard](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-instance-wizard.html), or with the [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html) API or [AWS::EC2::Instance](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-ec2-instance.html) Amazon Web Services CloudFormation resource, you can't specify `InstanceRequirements`.<br>For more information, see [Specify attributes for instance type selection for EC2 Fleet or Spot Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html) and [Spot placement score](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-placement-score.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VCpuCount` | [VCpuCountRangeRequest](shapes-13.md#vcpucountrangerequest) | yes |  | The minimum and maximum number of vCPUs. |
| `MemoryMiB` | [MemoryMiBRequest](shapes-7.md#memorymibrequest) | yes |  | The minimum and maximum amount of memory, in MiB. |
| `CpuManufacturers` | list<[CpuManufacturer](shapes-2.md#cpumanufacturer)> | no |  | The CPU manufacturers to include.<br>- For instance types with Intel CPUs, specify `intel`.<br>- For instance types with AMD CPUs, specify `amd`.<br>- For instance types with Amazon Web Services CPUs, specify `amazon-web-services`.<br>- For instance types with Apple CPUs, specify `apple`.<br>Note:<br>Don't confuse the CPU manufacturer with the CPU architecture. Instances will be launched with a compatible CPU architecture based on the Amazon Machine Image (AMI) that you specify in your launch template.<br>Default: Any manufacturer |
| `MemoryGiBPerVCpu` | [MemoryGiBPerVCpuRequest](shapes-7.md#memorygibpervcpurequest) | no |  | The minimum and maximum amount of memory per vCPU, in GiB.<br>Default: No minimum or maximum limits |
| `ExcludedInstanceTypes` | list<string> | no | length 0..400 | The instance types to exclude.<br>You can use strings with one or more wild cards, represented by an asterisk (`*`), to exclude an instance family, type, size, or generation. The following are examples: `m5.8xlarge`, `c5*.*`, `m5a.*`, `r*`, `*3*`.<br>For example, if you specify `c5*`,Amazon EC2 will exclude the entire C5 instance family, which includes all C5a and C5n instance types. If you specify `m5a.*`, Amazon EC2 will exclude all the M5a instance types, but not the M5n instance types.<br>Note:<br>If you specify `ExcludedInstanceTypes`, you can't specify `AllowedInstanceTypes`.<br>Default: No excluded instance types |
| `InstanceGenerations` | list<[InstanceGeneration](shapes-4.md#instancegeneration)> | no |  | Indicates whether current or previous generation instance types are included. The current generation instance types are recommended for use. Current generation instance types are typically the latest two to three generations in each instance family. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide.<br>For current generation instance types, specify `current`.<br>For previous generation instance types, specify `previous`.<br>Default: Current and previous generation instance types |
| `SpotMaxPricePercentageOverLowestPrice` | integer | no |  | [Price protection] The price protection threshold for Spot Instances, as a percentage higher than an identified Spot price. The identified Spot price is the Spot price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified Spot price is from the lowest priced current generation instance types, and failing that, from the lowest priced previous generation instance types that match your attributes. When Amazon EC2 selects instance types with your attributes, it will exclude instance types whose Spot price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>If you set `TargetCapacityUnitType` to `vcpu` or `memory-mib`, the price protection threshold is applied based on the per-vCPU or per-memory price instead of the per-instance price.<br>This parameter is not supported for [GetSpotPlacementScores](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetSpotPlacementScores.html) and [GetInstanceTypesFromInstanceRequirements](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceTypesFromInstanceRequirements.html).<br>Note:<br>Only one of `SpotMaxPricePercentageOverLowestPrice` or `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` can be specified. If you don't specify either, Amazon EC2 will automatically apply optimal price protection to consistently select from a wide range of instance types. To indicate no price protection threshold for Spot Instances, meaning you want to consider all instance types that match your attributes, include one of these parameters and specify a high value, such as `999999`.<br>Default: `100` |
| `OnDemandMaxPricePercentageOverLowestPrice` | integer | no |  | [Price protection] The price protection threshold for On-Demand Instances, as a percentage higher than an identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. When Amazon EC2 selects instance types with your attributes, it will exclude instance types whose price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>To indicate no price protection threshold, specify a high value, such as `999999`.<br>This parameter is not supported for [GetSpotPlacementScores](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetSpotPlacementScores.html) and [GetInstanceTypesFromInstanceRequirements](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceTypesFromInstanceRequirements.html).<br>Note:<br>If you set `TargetCapacityUnitType` to `vcpu` or `memory-mib`, the price protection threshold is applied based on the per-vCPU or per-memory price instead of the per-instance price.<br>Default: `20` |
| `BareMetal` | [BareMetal](shapes-1.md#baremetal) | no |  | Indicates whether bare metal instance types must be included, excluded, or required.<br>- To include bare metal instance types, specify `included`.<br>- To require only bare metal instance types, specify `required`.<br>- To exclude bare metal instance types, specify `excluded`.<br>Default: `excluded` |
| `BurstablePerformance` | [BurstablePerformance](shapes-1.md#burstableperformance) | no |  | Indicates whether burstable performance T instance types are included, excluded, or required. For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html).<br>- To include burstable performance instance types, specify `included`.<br>- To require only burstable performance instance types, specify `required`.<br>- To exclude burstable performance instance types, specify `excluded`.<br>Default: `excluded` |
| `RequireHibernateSupport` | boolean | no |  | Indicates whether instance types must support hibernation for On-Demand Instances.<br>This parameter is not supported for [GetSpotPlacementScores](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetSpotPlacementScores.html).<br>Default: `false` |
| `NetworkInterfaceCount` | [NetworkInterfaceCountRequest](shapes-7.md#networkinterfacecountrequest) | no |  | The minimum and maximum number of network interfaces.<br>Default: No minimum or maximum limits |
| `LocalStorage` | [LocalStorage](shapes-7.md#localstorage) | no |  | Indicates whether instance types with instance store volumes are included, excluded, or required. For more information, [Amazon EC2 instance store](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html) in the Amazon EC2 User Guide.<br>- To include instance types with instance store volumes, specify `included`.<br>- To require only instance types with instance store volumes, specify `required`.<br>- To exclude instance types with instance store volumes, specify `excluded`.<br>Default: `included` |
| `LocalStorageTypes` | list<[LocalStorageType](shapes-7.md#localstoragetype)> | no |  | The type of local storage that is required.<br>- For instance types with hard disk drive (HDD) storage, specify `hdd`.<br>- For instance types with solid state drive (SSD) storage, specify `ssd`.<br>Default: `hdd` and `ssd` |
| `TotalLocalStorageGB` | [TotalLocalStorageGBRequest](shapes-12.md#totallocalstoragegbrequest) | no |  | The minimum and maximum amount of total local storage, in GB.<br>Default: No minimum or maximum limits |
| `BaselineEbsBandwidthMbps` | [BaselineEbsBandwidthMbpsRequest](shapes-1.md#baselineebsbandwidthmbpsrequest) | no |  | The minimum and maximum baseline bandwidth to Amazon EBS, in Mbps. For more information, see [Amazon EBS–optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide.<br>Default: No minimum or maximum limits |
| `AcceleratorTypes` | list<[AcceleratorType](shapes-1.md#acceleratortype)> | no |  | The accelerator types that must be on the instance type.<br>- For instance types with FPGA accelerators, specify `fpga`.<br>- For instance types with GPU accelerators, specify `gpu`.<br>- For instance types with Inference accelerators, specify `inference`.<br>- For instance types with Media accelerators, specify `media`.<br>Default: Any accelerator type |
| `AcceleratorCount` | [AcceleratorCountRequest](shapes-1.md#acceleratorcountrequest) | no |  | The minimum and maximum number of accelerators (GPUs, FPGAs, or Amazon Web Services Inferentia chips) on an instance.<br>To exclude accelerator-enabled instance types, set `Max` to `0`.<br>Default: No minimum or maximum limits |
| `AcceleratorManufacturers` | list<[AcceleratorManufacturer](shapes-1.md#acceleratormanufacturer)> | no |  | Indicates whether instance types must have accelerators by specific manufacturers.<br>- For instance types with Amazon Web Services devices, specify `amazon-web-services`.<br>- For instance types with AMD devices, specify `amd`.<br>- For instance types with Habana devices, specify `habana`.<br>- For instance types with NVIDIA devices, specify `nvidia`.<br>- For instance types with Xilinx devices, specify `xilinx`.<br>Default: Any manufacturer |
| `AcceleratorNames` | list<[AcceleratorName](shapes-1.md#acceleratorname)> | no |  | The accelerators that must be on the instance type.<br>- For instance types with NVIDIA A10G GPUs, specify `a10g`.<br>- For instance types with NVIDIA A100 GPUs, specify `a100`.<br>- For instance types with NVIDIA H100 GPUs, specify `h100`.<br>- For instance types with Amazon Web Services Inferentia chips, specify `inferentia`.<br>- For instance types with Amazon Web Services Inferentia2 chips, specify `inferentia2`.<br>- For instance types with Habana Gaudi HL-205 GPUs, specify `gaudi-hl-205`.<br>- For instance types with NVIDIA GRID K520 GPUs, specify `k520`.<br>- For instance types with NVIDIA K80 GPUs, specify `k80`.<br>- For instance types with NVIDIA L4 GPUs, specify `l4`.<br>- For instance types with NVIDIA L40S GPUs, specify `l40s`.<br>- For instance types with NVIDIA M60 GPUs, specify `m60`.<br>- For instance types with AMD Radeon Pro V520 GPUs, specify `radeon-pro-v520`.<br>- For instance types with Amazon Web Services Trainium chips, specify `trainium`.<br>- For instance types with Amazon Web Services Trainium2 chips, specify `trainium2`.<br>- For instance types with NVIDIA T4 GPUs, specify `t4`.<br>- For instance types with NVIDIA T4G GPUs, specify `t4g`.<br>- For instance types with Xilinx U30 cards, specify `u30`.<br>- For instance types with Xilinx VU9P FPGAs, specify `vu9p`.<br>- For instance types with NVIDIA V100 GPUs, specify `v100`.<br>Default: Any accelerator |
| `AcceleratorTotalMemoryMiB` | [AcceleratorTotalMemoryMiBRequest](shapes-1.md#acceleratortotalmemorymibrequest) | no |  | The minimum and maximum amount of total accelerator memory, in MiB.<br>Default: No minimum or maximum limits |
| `NetworkBandwidthGbps` | [NetworkBandwidthGbpsRequest](shapes-7.md#networkbandwidthgbpsrequest) | no |  | The minimum and maximum amount of baseline network bandwidth, in gigabits per second (Gbps). For more information, see [Amazon EC2 instance network bandwidth](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-network-bandwidth.html) in the Amazon EC2 User Guide.<br>Default: No minimum or maximum limits |
| `AllowedInstanceTypes` | list<string> | no | length 0..400 | The instance types to apply your specified attributes against. All other instance types are ignored, even if they match your specified attributes.<br>You can use strings with one or more wild cards, represented by an asterisk (`*`), to allow an instance type, size, or generation. The following are examples: `m5.8xlarge`, `c5*.*`, `m5a.*`, `r*`, `*3*`.<br>For example, if you specify `c5*`,Amazon EC2 will allow the entire C5 instance family, which includes all C5a and C5n instance types. If you specify `m5a.*`, Amazon EC2 will allow all the M5a instance types, but not the M5n instance types.<br>Note:<br>If you specify `AllowedInstanceTypes`, you can't specify `ExcludedInstanceTypes`.<br>Default: All instance types |
| `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` | integer | no |  | [Price protection] The price protection threshold for Spot Instances, as a percentage of an identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified price is from the lowest priced current generation instance types, and failing that, from the lowest priced previous generation instance types that match your attributes. When Amazon EC2 selects instance types with your attributes, it will exclude instance types whose price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>If you set `TargetCapacityUnitType` to `vcpu` or `memory-mib`, the price protection threshold is based on the per vCPU or per memory price instead of the per instance price.<br>Note:<br>Only one of `SpotMaxPricePercentageOverLowestPrice` or `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` can be specified. If you don't specify either, Amazon EC2 will automatically apply optimal price protection to consistently select from a wide range of instance types. To indicate no price protection threshold for Spot Instances, meaning you want to consider all instance types that match your attributes, include one of these parameters and specify a high value, such as `999999`. |
| `BaselinePerformanceFactors` | [BaselinePerformanceFactorsRequest](shapes-8.md#baselineperformancefactorsrequest) | no |  | The baseline performance to consider, using an instance family as a baseline reference. The instance family establishes the lowest acceptable level of performance. Amazon EC2 uses this baseline to guide instance type selection, but there is no guarantee that the selected instance types will always exceed the baseline for every application. Currently, this parameter only supports CPU performance as a baseline performance factor. For more information, see [Performance protection](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html#ec2fleet-abis-performance-protection) in the Amazon EC2 User Guide. |
| `RequireEncryptionInTransit` | boolean | no |  | Specifies whether instance types must support encrypting in-transit traffic between instances. For more information, including the supported instance types, see [Encryption in transit](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html#encryption-transit) in the Amazon EC2 User Guide.<br>Default: `false` |

### IpPermission

- Kind: structure
- Describes the permissions for a security group rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpProtocol` | string | no |  | The IP protocol name (`tcp`, `udp`, `icmp`, `icmpv6`) or number (see [Protocol Numbers](http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)).<br>Use `-1` to specify all protocols. When authorizing security group rules, specifying `-1` or a protocol number other than `tcp`, `udp`, `icmp`, or `icmpv6` allows traffic on all ports, regardless of any port range you specify. For `tcp`, `udp`, and `icmp`, you must specify a port range. For `icmpv6`, the port range is optional; if you omit the port range, traffic for all types and codes is allowed. |
| `FromPort` | integer | no |  | If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP type or -1 (all ICMP types). |
| `ToPort` | integer | no |  | If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP code or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP codes). |
| `UserIdGroupPairs` | list<[UserIdGroupPair](shapes-13.md#useridgrouppair)> | no |  | The security group and Amazon Web Services account ID pairs. |
| `IpRanges` | list<[IpRange](shapes-6.md#iprange)> | no |  | The IPv4 address ranges. |
| `Ipv6Ranges` | list<[Ipv6Range](shapes-6.md#ipv6range)> | no |  | The IPv6 address ranges. |
| `PrefixListIds` | list<[PrefixListId](shapes-8.md#prefixlistid)> | no |  | The prefix list IDs. |

### LaunchTemplateConfig

- Kind: structure
- Describes a launch template and overrides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateSpecification` | [FleetLaunchTemplateSpecification](shapes-3.md#fleetlaunchtemplatespecification) | no |  | The launch template to use. Make sure that the launch template does not contain the `NetworkInterfaceId` parameter because you can't specify a network interface ID in a Spot Fleet. |
| `Overrides` | list<[LaunchTemplateOverrides](shapes-13.md#launchtemplateoverrides)> | no |  | Any parameters that you specify override the same parameters in the launch template. |

### LaunchTemplateOverrides

- Kind: structure
- Describes overrides for a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `SpotPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter. |
| `SubnetId` | string | no |  | The ID of the subnet in which to launch the instances. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which to launch the instances. For example, `us-east-2a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `WeightedCapacity` | double | no |  | The number of units provided by the specified instance type. These are the same units that you chose to set the target capacity in terms of instances, or a performance characteristic such as vCPUs, memory, or I/O.<br>If the target capacity divided by this value is not a whole number, Amazon EC2 rounds the number of instances to the next whole number. If this value is not specified, the default is 1.<br>Note:<br>When specifying weights, the price used in the `lowestPrice` and `priceCapacityOptimized` allocation strategies is per unit hour (where the instance price is divided by the specified weight). However, if all the specified weights are above the requested `TargetCapacity`, resulting in only 1 instance being launched, the price used is per instance hour. |
| `Priority` | double | no |  | The priority for the launch template override. The highest priority is launched first.<br>If `OnDemandAllocationStrategy` is set to `prioritized`, Spot Fleet uses priority to determine which launch template override to use first in fulfilling On-Demand capacity.<br>If the Spot `AllocationStrategy` is set to `capacityOptimizedPrioritized`, Spot Fleet uses priority on a best-effort basis to determine which launch template override to use in fulfilling Spot capacity, but optimizes for capacity first.<br>Valid values are whole numbers starting at `0`. The lower the number, the higher the priority. If no number is set, the launch template override has the lowest priority. You can set the same priority for different launch template overrides. |
| `InstanceRequirements` | [InstanceRequirements](shapes-13.md#instancerequirements) | no |  | The instance requirements. When you specify instance requirements, Amazon EC2 will identify instance types with the provided requirements, and then use your On-Demand and Spot allocation strategies to launch instances from these instance types, in the same way as when you specify a list of instance types.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which to launch the instances. For example, `use2-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |

### ModifyVerifiedAccessEndpointEniOptions

- Kind: structure
- Describes the options when modifying a Verified Access endpoint with the `network-interface` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The IP protocol. |
| `Port` | integer | no | range 1..65535 | The IP port number. |
| `PortRanges` | list<[ModifyVerifiedAccessEndpointPortRange](shapes-7.md#modifyverifiedaccessendpointportrange)> | no |  | The port ranges. |

### ModifyVerifiedAccessEndpointLoadBalancerOptions

- Kind: structure
- Describes a load balancer when creating an Amazon Web Services Verified Access endpoint using the `load-balancer` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. |
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The IP protocol. |
| `Port` | integer | no | range 1..65535 | The IP port number. |
| `PortRanges` | list<[ModifyVerifiedAccessEndpointPortRange](shapes-7.md#modifyverifiedaccessendpointportrange)> | no |  | The port ranges. |

### NetworkInsightsAnalysis

- Kind: structure
- Describes a network insights analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAnalysisId` | string | no |  | The ID of the network insights analysis. |
| `NetworkInsightsAnalysisArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the network insights analysis. |
| `NetworkInsightsPathId` | string | no |  | The ID of the path. |
| `AdditionalAccounts` | list<string> | no |  | The member accounts that contain resources that the path can traverse. |
| `FilterInArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the resources that the path must traverse. |
| `FilterOutArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the resources that the path must ignore. |
| `StartDate` | timestamp | no |  | The time the analysis started. |
| `Status` | [AnalysisStatus](shapes-1.md#analysisstatus) | no |  | The status of the network insights analysis. |
| `StatusMessage` | string | no |  | The status message, if the status is `failed`. |
| `WarningMessage` | string | no |  | The warning message. |
| `NetworkPathFound` | boolean | no |  | Indicates whether the destination is reachable from the source. |
| `ForwardPathComponents` | list<[PathComponent](shapes-13.md#pathcomponent)> | no |  | The components in the path from source to destination. |
| `ReturnPathComponents` | list<[PathComponent](shapes-13.md#pathcomponent)> | no |  | The components in the path from destination to source. |
| `Explanations` | list<[Explanation](shapes-13.md#explanation)> | no |  | The explanations. For more information, see [Reachability Analyzer explanation codes](https://docs.aws.amazon.com/vpc/latest/reachability/explanation-codes.html). |
| `AlternatePathHints` | list<[AlternatePathHint](shapes-1.md#alternatepathhint)> | no |  | Potential intermediate components. |
| `SuggestedAccounts` | list<string> | no |  | Potential intermediate accounts. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |

### PathComponent

- Kind: structure
- Describes a path component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SequenceNumber` | integer | no |  | The sequence number. |
| `AclRule` | [AnalysisAclRule](shapes-8.md#analysisaclrule) | no |  | The network ACL rule. |
| `AttachedTo` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The resource to which the path component is attached. |
| `Component` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The component. |
| `DestinationVpc` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The destination VPC. |
| `OutboundHeader` | [AnalysisPacketHeader](shapes-8.md#analysispacketheader) | no |  | The outbound header. |
| `InboundHeader` | [AnalysisPacketHeader](shapes-8.md#analysispacketheader) | no |  | The inbound header. |
| `RouteTableRoute` | [AnalysisRouteTableRoute](shapes-1.md#analysisroutetableroute) | no |  | The route table route. |
| `SecurityGroupRule` | [AnalysisSecurityGroupRule](shapes-8.md#analysissecuritygrouprule) | no |  | The security group rule. |
| `SourceVpc` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The source VPC. |
| `Subnet` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The subnet. |
| `Vpc` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The component VPC. |
| `AdditionalDetails` | list<[AdditionalDetail](shapes-9.md#additionaldetail)> | no |  | The additional details. |
| `TransitGateway` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The transit gateway. |
| `TransitGatewayRouteTableRoute` | [TransitGatewayRouteTableRoute](shapes-13.md#transitgatewayroutetableroute) | no |  | The route in a transit gateway route table. |
| `TransitGatewayPolicyTableEntry` | [AnalysisTransitGatewayPolicyTableEntry](shapes-8.md#analysistransitgatewaypolicytableentry) | no |  | The entry in a transit gateway policy table. |
| `Explanations` | list<[Explanation](shapes-13.md#explanation)> | no |  | The explanation codes. |
| `ElasticLoadBalancerListener` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | The load balancer listener. |
| `FirewallStatelessRule` | [FirewallStatelessRule](shapes-8.md#firewallstatelessrule) | no |  | The Network Firewall stateless rule. |
| `FirewallStatefulRule` | [FirewallStatefulRule](shapes-8.md#firewallstatefulrule) | no |  | The Network Firewall stateful rule. |
| `ServiceName` | string | no |  | The name of the VPC endpoint service. |

### SecurityGroup

- Kind: structure
- Describes a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The ID of the security group. |
| `IpPermissionsEgress` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The outbound rules associated with the security group. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the security group. |
| `VpcId` | string | no |  | The ID of the VPC for the security group. |
| `SecurityGroupArn` | string | no |  | The ARN of the security group. |
| `MaxRules` | integer | no |  | The maximum number of inbound or outbound rules for the security group. |
| `MaxRulesUpdate` | [MaxRulesUpdate](shapes-15.md#maxrulesupdate) | no |  | The status of the most recent update to `MaxRules` for the security group. This information is present while an update is in progress and for a limited time after it completes or fails. Setting `MaxRules` when you create a security group also counts as an update. To find the current value, check `maxRules`. |
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the security group. |
| `GroupName` | string | no |  | The name of the security group. |
| `Description` | string | no |  | A description of the security group. |
| `IpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The inbound rules associated with the security group. |

### SnapshotDetail

- Kind: structure
- Describes the snapshot created from the imported disk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the snapshot. |
| `DeviceName` | string | no |  | The block device mapping for the snapshot. |
| `DiskImageSize` | double | no |  | The size of the disk in the snapshot, in GiB. |
| `Format` | string | no |  | The format of the disk image from which the snapshot is created. |
| `Progress` | string | no |  | The percentage of progress for the task. |
| `SnapshotId` | string | no |  | The snapshot ID of the disk being imported. |
| `Status` | string | no |  | A brief status of the snapshot creation. |
| `StatusMessage` | string | no |  | A detailed status message for the snapshot creation. |
| `Url` | string | no | sensitive | The URL used to access the disk image. |
| `UserBucket` | [UserBucketDetails](shapes-13.md#userbucketdetails) | no |  | The Amazon S3 bucket for the disk image. |

### SnapshotDiskContainer

- Kind: structure
- The disk container object for the import snapshot request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | The description of the disk image being imported. |
| `Format` | string | no |  | The format of the disk image being imported.<br>Valid values: `VHD` \| `VMDK` \| `RAW` |
| `Url` | string | no | sensitive | The URL to the Amazon S3-based disk image being imported. It can either be a https URL (https://..) or an Amazon S3 URL (s3://..). |
| `UserBucket` | [UserBucket](shapes-13.md#userbucket) | no |  | The Amazon S3 bucket for the disk image. |

### SnapshotTaskDetail

- Kind: structure
- Details about the import snapshot task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | The description of the disk image being imported. |
| `DiskImageSize` | double | no |  | The size of the disk in the snapshot, in GiB. |
| `Encrypted` | boolean | no |  | Indicates whether the snapshot is encrypted. |
| `Format` | string | no |  | The format of the disk image from which the snapshot is created. |
| `KmsKeyId` | string | no |  | The identifier for the KMS key that was used to create the encrypted snapshot. |
| `Progress` | string | no |  | The percentage of completion for the import snapshot task. |
| `SnapshotId` | string | no |  | The snapshot ID of the disk being imported. |
| `Status` | string | no |  | A brief status for the import snapshot task. |
| `StatusMessage` | string | no |  | A detailed status message for the import snapshot task. |
| `Url` | string | no | sensitive | The URL of the disk image from which the snapshot is created. |
| `UserBucket` | [UserBucketDetails](shapes-13.md#userbucketdetails) | no |  | The Amazon S3 bucket for the disk image. |

### StaleIpPermission

- Kind: structure
- Describes a stale rule in a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no |  | If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP type or -1 (all ICMP types). |
| `IpProtocol` | string | no |  | The IP protocol name (`tcp`, `udp`, `icmp`, `icmpv6`) or number (see [Protocol Numbers)](http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml). |
| `IpRanges` | list<string> | no |  | The IP ranges. Not applicable for stale security group rules. |
| `PrefixListIds` | list<string> | no |  | The prefix list IDs. Not applicable for stale security group rules. |
| `ToPort` | integer | no |  | If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP code or -1 (all ICMP codes). |
| `UserIdGroupPairs` | list<[UserIdGroupPair](shapes-13.md#useridgrouppair)> | no |  | The security group pairs. Returns the ID of the referenced security group and VPC, and the ID and status of the VPC peering connection. |

### StaleSecurityGroup

- Kind: structure
- Describes a stale security group (a security group that contains stale rules).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | The description of the security group. |
| `GroupId` | string | no |  | The ID of the security group. |
| `GroupName` | string | no |  | The name of the security group. |
| `StaleIpPermissions` | list<[StaleIpPermission](shapes-13.md#staleippermission)> | no |  | Information about the stale inbound rules in the security group. |
| `StaleIpPermissionsEgress` | list<[StaleIpPermission](shapes-13.md#staleippermission)> | no |  | Information about the stale outbound rules in the security group. |
| `VpcId` | string | no |  | The ID of the VPC for the security group. |

### TransitGatewayPropagation

- Kind: structure
- Describes route propagation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The resource type. Note that the `tgw-peering` resource type has been deprecated. |
| `TransitGatewayRouteTableId` | string | no |  | The ID of the transit gateway route table. |
| `State` | [TransitGatewayPropagationState](shapes-12.md#transitgatewaypropagationstate) | no |  | The state. |
| `TransitGatewayRouteTableAnnouncementId` | string | no |  | The ID of the transit gateway route table announcement. |

### TransitGatewayRequestPolicyRule

- Kind: structure
- The matching criteria for a transit gateway policy table entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceCidrBlock` | string | no |  | The source CIDR block for the policy rule. |
| `SourcePortRange` | string | no |  | The source port or port range for the policy rule. You can specify a port range only when `Protocol` is `6` (TCP) or `17` (UDP); for all other protocols, this value must be `*`. |
| `DestinationCidrBlock` | string | no |  | The destination CIDR block for the policy rule. |
| `DestinationPortRange` | string | no |  | The destination port or port range for the policy rule. You can specify a port range only when `Protocol` is `6` (TCP) or `17` (UDP); for all other protocols, this value must be `*`. |
| `Protocol` | string | no |  | The protocol for the policy rule. Valid values are `1` (ICMP), `6` (TCP), `17` (UDP), `47` (GRE), or `*` for all protocols. |
| `MetaData` | [TransitGatewayRequestPolicyRuleMetaData](shapes-13.md#transitgatewayrequestpolicyrulemetadata) | no |  | The metadata key-value pair for the policy rule. |

### TransitGatewayRequestPolicyRuleMetaData

- Kind: structure
- A metadata key-value pair for a transit gateway policy rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetaDataKey` | string | no |  | The key of the metadata pair for the policy rule. |
| `MetaDataValue` | string | no |  | The value of the metadata pair for the policy rule. |

### TransitGatewayRoute

- Kind: structure
- Describes a route for a transit gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no |  | The CIDR block used for destination matches. |
| `PrefixListId` | string | no |  | The ID of the prefix list used for destination matches. |
| `TransitGatewayRouteTableAnnouncementId` | string | no |  | The ID of the transit gateway route table announcement. |
| `TransitGatewayAttachments` | list<[TransitGatewayRouteAttachment](shapes-13.md#transitgatewayrouteattachment)> | no |  | The attachments. |
| `Type` | [TransitGatewayRouteType](shapes-13.md#transitgatewayroutetype) | no |  | The route type. |
| `State` | [TransitGatewayRouteState](shapes-13.md#transitgatewayroutestate) | no |  | The state of the route. |

### TransitGatewayRouteAttachment

- Kind: structure
- Describes a route attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The ID of the resource. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The resource type. Note that the `tgw-peering` resource type has been deprecated. |

### TransitGatewayRouteState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `blackhole` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayRouteTable

- Kind: structure
- Describes a transit gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | no |  | The ID of the transit gateway route table. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `State` | [TransitGatewayRouteTableState](shapes-13.md#transitgatewayroutetablestate) | no |  | The state of the transit gateway route table. |
| `DefaultAssociationRouteTable` | boolean | no |  | Indicates whether this is the default association route table for the transit gateway. |
| `DefaultPropagationRouteTable` | boolean | no |  | Indicates whether this is the default propagation route table for the transit gateway. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the route table. |

### TransitGatewayRouteTableAnnouncement

- Kind: structure
- Describes a transit gateway route table announcement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableAnnouncementId` | string | no |  | The ID of the transit gateway route table announcement. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `CoreNetworkId` | string | no |  | The ID of the core network for the transit gateway route table announcement. |
| `PeerTransitGatewayId` | string | no |  | The ID of the peer transit gateway. |
| `PeerCoreNetworkId` | string | no |  | The ID of the core network ID for the peer. |
| `PeeringAttachmentId` | string | no |  | The ID of the peering attachment. |
| `AnnouncementDirection` | [TransitGatewayRouteTableAnnouncementDirection](shapes-13.md#transitgatewayroutetableannouncementdirection) | no |  | The direction for the route table announcement. |
| `TransitGatewayRouteTableId` | string | no |  | The ID of the transit gateway route table. |
| `State` | [TransitGatewayRouteTableAnnouncementState](shapes-13.md#transitgatewayroutetableannouncementstate) | no |  | The state of the transit gateway announcement. |
| `CreationTime` | timestamp | no |  | The timestamp when the transit gateway route table announcement was created. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The key-value pairs associated with the route table announcement. |

### TransitGatewayRouteTableAnnouncementDirection

- Kind: enum

| Value | Description |
|---|---|
| `outgoing` |  |
| `incoming` |  |

### TransitGatewayRouteTableAnnouncementState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `pending` |  |
| `failing` |  |
| `failed` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayRouteTableAssociation

- Kind: structure
- Describes an association between a route table and a resource attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The resource type. Note that the `tgw-peering` resource type has been deprecated. |
| `State` | [TransitGatewayAssociationState](shapes-12.md#transitgatewayassociationstate) | no |  | The state of the association. |

### TransitGatewayRouteTablePropagation

- Kind: structure
- Describes a route table propagation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of resource. Note that the `tgw-peering` resource type has been deprecated. |
| `State` | [TransitGatewayPropagationState](shapes-12.md#transitgatewaypropagationstate) | no |  | The state of the resource. |
| `TransitGatewayRouteTableAnnouncementId` | string | no |  | The ID of the transit gateway route table announcement. |

### TransitGatewayRouteTableRoute

- Kind: structure
- Describes a route in a transit gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidr` | string | no |  | The CIDR block used for destination matches. |
| `State` | string | no |  | The state of the route. |
| `RouteOrigin` | string | no |  | The route origin. The following are the possible values:<br>- static<br>- propagated |
| `PrefixListId` | string | no |  | The ID of the prefix list. |
| `AttachmentId` | string | no |  | The ID of the route attachment. |
| `ResourceId` | string | no |  | The ID of the resource for the route attachment. |
| `ResourceType` | string | no |  | The resource type for the route attachment. |

### TransitGatewayRouteTableState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayRouteType

- Kind: enum

| Value | Description |
|---|---|
| `static` |  |
| `propagated` |  |
| `system` |  |

### TransitGatewayState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `modifying` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayVpcAttachment

- Kind: structure
- Describes a VPC attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `VpcOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the VPC. |
| `State` | [TransitGatewayAttachmentState](shapes-12.md#transitgatewayattachmentstate) | no |  | The state of the VPC attachment. Note that the `initiating` state has been deprecated. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `Options` | [TransitGatewayVpcAttachmentOptions](shapes-13.md#transitgatewayvpcattachmentoptions) | no |  | The VPC attachment options. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the VPC attachment. |

### TransitGatewayVpcAttachmentOptions

- Kind: structure
- Describes the VPC attachment options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsSupport` | [DnsSupportValue](shapes-2.md#dnssupportvalue) | no |  | Indicates whether DNS support is enabled. |
| `SecurityGroupReferencingSupport` | [SecurityGroupReferencingSupportValue](shapes-10.md#securitygroupreferencingsupportvalue) | no |  | Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group management.<br>This option is enabled by default.<br>For more information about security group referencing, see [Security group referencing](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html#vpc-attachment-security) in the Amazon Web Services Transit Gateways Guide. |
| `Ipv6Support` | [Ipv6SupportValue](shapes-6.md#ipv6supportvalue) | no |  | Indicates whether IPv6 support is disabled. |
| `ApplianceModeSupport` | [ApplianceModeSupportValue](shapes-1.md#appliancemodesupportvalue) | no |  | Indicates whether appliance mode support is enabled. |

### TransportProtocol

- Kind: enum

| Value | Description |
|---|---|
| `tcp` |  |
| `udp` |  |

### TrunkInterfaceAssociation

- Kind: structure
- Information about an association between a branch network interface with a trunk network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The ID of the association. |
| `BranchInterfaceId` | string | no |  | The ID of the branch network interface. |
| `TrunkInterfaceId` | string | no |  | The ID of the trunk network interface. |
| `InterfaceProtocol` | [InterfaceProtocolType](shapes-6.md#interfaceprotocoltype) | no |  | The interface protocol. Valid values are `VLAN` and `GRE`. |
| `VlanId` | integer | no |  | The ID of the VLAN when you use the VLAN protocol. |
| `GreKey` | integer | no |  | The application key when you use the GRE protocol. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the trunk interface association. |

### TrustProviderType

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `device` |  |

### TunnelInsideIpVersion

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### UnlimitedSupportedInstanceFamily

- Kind: enum

| Value | Description |
|---|---|
| `t2` |  |
| `t3` |  |
| `t3a` |  |
| `t4g` |  |
| `t8i` |  |
| `t9g` |  |

### UnsuccessfulAssociationResponseObject

- Kind: structure
- Describes an unsuccessful application status check association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | no |  | The ID of the application status check. |
| `AssociationType` | string | no |  | The type of association. Valid values: `EC2TAG` and `INSTANCE_ID`. |
| `AssociationValue` | string | no |  | The association value. For `EC2TAG`, the value is formatted as `key=value`. For `INSTANCE_ID`, the value is the instance ID. |
| `Reason` | string | no |  | The reason the association failed. |

### UnsuccessfulInstanceCreditSpecificationErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `InvalidInstanceID.Malformed` |  |
| `InvalidInstanceID.NotFound` |  |
| `IncorrectInstanceState` |  |
| `InstanceCreditSpecification.NotSupported` |  |

### UnsuccessfulInstanceCreditSpecificationItem

- Kind: structure
- Describes the burstable performance instance whose credit option for CPU usage was not modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `Error` | [UnsuccessfulInstanceCreditSpecificationItemError](shapes-13.md#unsuccessfulinstancecreditspecificationitemerror) | no |  | The applicable error for the burstable performance instance whose credit option for CPU usage was not modified. |

### UnsuccessfulInstanceCreditSpecificationItemError

- Kind: structure
- Information about the error for the burstable performance instance whose credit option for CPU usage was not modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [UnsuccessfulInstanceCreditSpecificationErrorCode](shapes-13.md#unsuccessfulinstancecreditspecificationerrorcode) | no |  | The error code. |
| `Message` | string | no |  | The applicable error message. |

### UnsuccessfulItem

- Kind: structure
- Information about items that were not successfully processed in a batch call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [UnsuccessfulItemError](shapes-13.md#unsuccessfulitemerror) | no |  | Information about the error. |
| `ResourceId` | string | no |  | The ID of the resource. |

### UnsuccessfulItemError

- Kind: structure
- Information about the error that occurred. For more information about errors, see [Error codes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code. |
| `Message` | string | no |  | The error message accompanying the error code. |

### UnsuccessfulSuppressionResponseObject

- Kind: structure
- Describes an unsuccessful application status check suppression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `SuppressAt` | timestamp | no |  | The date and time when suppression was attempted. |
| `ResumeAt` | timestamp | no |  | The date and time when health checks would have resumed. |
| `Reason` | string | no |  | The reason the suppression failed. |

### UsageClassType

- Kind: enum

| Value | Description |
|---|---|
| `spot` |  |
| `on-demand` |  |
| `capacity-block` |  |

### UserBucket

- Kind: structure
- Describes the Amazon S3 bucket for the disk image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no |  | The name of the Amazon S3 bucket where the disk image is located. |
| `S3Key` | string | no |  | The file name of the disk image. |

### UserBucketDetails

- Kind: structure
- Describes the Amazon S3 bucket for the disk image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no |  | The Amazon S3 bucket from which the disk image was created. |
| `S3Key` | string | no |  | The file name of the disk image. |

### UserData

- Kind: structure
- Describes the user data for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | string | no |  | The user data. If you are using an Amazon Web Services SDK or command line tool, Base64-encoding is performed for you, and you can load the text from a file. Otherwise, you must provide Base64-encoded text. |

### UserIdGroupPair

- Kind: structure
- Describes a security group and Amazon Web Services account ID pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the security group rule that references this user ID group pair.<br>Constraints: Up to 255 characters in length. Allowed characters are a-z, A-Z, 0-9, spaces, and .\_-:/()#,@[]+=;{}!$\* |
| `UserId` | string | no |  | The ID of an Amazon Web Services account.<br>For a referenced security group in another VPC, the account ID of the referenced security group is returned in the response. If the referenced security group is deleted, this value is not returned. |
| `GroupName` | string | no |  | [Default VPC] The name of the security group. For a security group in a nondefault VPC, use the security group ID.<br>For a referenced security group in another VPC, this value is not returned if the referenced security group is deleted. |
| `GroupId` | string | no |  | The ID of the security group. |
| `VpcId` | string | no |  | The ID of the VPC for the referenced security group, if applicable. |
| `VpcPeeringConnectionId` | string | no |  | The ID of the VPC peering connection, if applicable. |
| `PeeringStatus` | string | no |  | The status of a VPC peering connection, if applicable. |

### UserTrustProviderType

- Kind: enum

| Value | Description |
|---|---|
| `iam-identity-center` |  |
| `oidc` |  |

### VCpuCountRange

- Kind: structure
- The minimum and maximum number of vCPUs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum number of vCPUs. If the value is `0`, there is no minimum limit. |
| `Max` | integer | no |  | The maximum number of vCPUs. If this parameter is not specified, there is no maximum limit. |

### VCpuCountRangeRequest

- Kind: structure
- The minimum and maximum number of vCPUs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | yes |  | The minimum number of vCPUs. To specify no minimum limit, specify `0`. |
| `Max` | integer | no |  | The maximum number of vCPUs. To specify no maximum limit, omit this parameter. |

### VCpuInfo

- Kind: structure
- Describes the vCPU configurations for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultVCpus` | integer | no |  | The default number of vCPUs for the instance type. |
| `DefaultCores` | integer | no |  | The default number of cores for the instance type. |
| `DefaultThreadsPerCore` | integer | no |  | The default number of threads per core for the instance type. |
| `ValidCores` | list<integer> | no |  | The valid number of cores that can be configured for the instance type. |
| `ValidThreadsPerCore` | list<integer> | no |  | The valid number of threads per core that can be configured for the instance type. |

### ValidationError

- Kind: structure
- The error code and error message that is returned for a parameter or parameter combination that is not valid when a new launch template or new version of a launch template is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code that indicates why the parameter or parameter combination is not valid. For more information about error codes, see [Error codes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html). |
| `Message` | string | no |  | The error message that describes why the parameter or parameter combination is not valid. For more information about error messages, see [Error codes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html). |

### ValidationWarning

- Kind: structure
- The error codes and error messages that are returned for the parameters or parameter combinations that are not valid when a new launch template or new version of a launch template is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Errors` | list<[ValidationError](shapes-13.md#validationerror)> | no |  | The error codes and error messages. |

### VerificationMethod

- Kind: enum

| Value | Description |
|---|---|
| `remarks-x509` |  |
| `dns-token` |  |

### VerifiedAccessEndpoint

- Kind: structure
- An Amazon Web Services Verified Access endpoint specifies the application that Amazon Web Services Verified Access provides access to. It must be attached to an Amazon Web Services Verified Access group. An Amazon Web Services Verified Access endpoint must also have an attached access policy before you attached it to a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | no |  | The ID of the Amazon Web Services Verified Access instance. |
| `VerifiedAccessGroupId` | string | no |  | The ID of the Amazon Web Services Verified Access group. |
| `VerifiedAccessEndpointId` | string | no |  | The ID of the Amazon Web Services Verified Access endpoint. |
| `ApplicationDomain` | string | no |  | The DNS name for users to reach your application. |
| `EndpointType` | [VerifiedAccessEndpointType](shapes-13.md#verifiedaccessendpointtype) | no |  | The type of Amazon Web Services Verified Access endpoint. Incoming application requests will be sent to an IP address, load balancer or a network interface depending on the endpoint type specified. |
| `AttachmentType` | [VerifiedAccessEndpointAttachmentType](shapes-13.md#verifiedaccessendpointattachmenttype) | no |  | The type of attachment used to provide connectivity between the Amazon Web Services Verified Access endpoint and the application. |
| `DomainCertificateArn` | string | no |  | The ARN of a public TLS/SSL certificate imported into or created with ACM. |
| `EndpointDomain` | string | no |  | A DNS name that is generated for the endpoint. |
| `DeviceValidationDomain` | string | no |  | Returned if endpoint has a device trust provider attached. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups for the endpoint. |
| `LoadBalancerOptions` | [VerifiedAccessEndpointLoadBalancerOptions](shapes-13.md#verifiedaccessendpointloadbalanceroptions) | no |  | The load balancer details if creating the Amazon Web Services Verified Access endpoint as `load-balancer`type. |
| `NetworkInterfaceOptions` | [VerifiedAccessEndpointEniOptions](shapes-13.md#verifiedaccessendpointenioptions) | no |  | The options for network-interface type endpoint. |
| `Status` | [VerifiedAccessEndpointStatus](shapes-13.md#verifiedaccessendpointstatus) | no |  | The endpoint status. |
| `Description` | string | no |  | A description for the Amazon Web Services Verified Access endpoint. |
| `CreationTime` | string | no |  | The creation time. |
| `LastUpdatedTime` | string | no |  | The last updated time. |
| `DeletionTime` | string | no |  | The deletion time. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |
| `SseSpecification` | [VerifiedAccessSseSpecificationResponse](shapes-13.md#verifiedaccessssespecificationresponse) | no |  | The options in use for server side encryption. |
| `RdsOptions` | [VerifiedAccessEndpointRdsOptions](shapes-13.md#verifiedaccessendpointrdsoptions) | no |  | The options for an RDS endpoint. |
| `CidrOptions` | [VerifiedAccessEndpointCidrOptions](shapes-13.md#verifiedaccessendpointcidroptions) | no |  | The options for a CIDR endpoint. |

### VerifiedAccessEndpointAttachmentType

- Kind: enum

| Value | Description |
|---|---|
| `vpc` |  |

### VerifiedAccessEndpointCidrOptions

- Kind: structure
- Describes the CIDR options for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The CIDR. |
| `PortRanges` | list<[VerifiedAccessEndpointPortRange](shapes-13.md#verifiedaccessendpointportrange)> | no |  | The port ranges. |
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The protocol. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. |

### VerifiedAccessEndpointEniOptions

- Kind: structure
- Options for a network-interface type endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The IP protocol. |
| `Port` | integer | no | range 1..65535 | The IP port number. |
| `PortRanges` | list<[VerifiedAccessEndpointPortRange](shapes-13.md#verifiedaccessendpointportrange)> | no |  | The port ranges. |

### VerifiedAccessEndpointLoadBalancerOptions

- Kind: structure
- Describes a load balancer when creating an Amazon Web Services Verified Access endpoint using the `load-balancer` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The IP protocol. |
| `Port` | integer | no | range 1..65535 | The IP port number. |
| `LoadBalancerArn` | string | no |  | The ARN of the load balancer. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. |
| `PortRanges` | list<[VerifiedAccessEndpointPortRange](shapes-13.md#verifiedaccessendpointportrange)> | no |  | The port ranges. |

### VerifiedAccessEndpointPortRange

- Kind: structure
- Describes a port range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no | range 1..65535 | The start of the port range. |
| `ToPort` | integer | no | range 1..65535 | The end of the port range. |

### VerifiedAccessEndpointProtocol

- Kind: enum

| Value | Description |
|---|---|
| `http` |  |
| `https` |  |
| `tcp` |  |

### VerifiedAccessEndpointRdsOptions

- Kind: structure
- Describes the RDS options for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [VerifiedAccessEndpointProtocol](shapes-13.md#verifiedaccessendpointprotocol) | no |  | The protocol. |
| `Port` | integer | no | range 1..65535 | The port. |
| `RdsDbInstanceArn` | string | no |  | The ARN of the RDS instance. |
| `RdsDbClusterArn` | string | no |  | The ARN of the DB cluster. |
| `RdsDbProxyArn` | string | no |  | The ARN of the RDS proxy. |
| `RdsEndpoint` | string | no |  | The RDS endpoint. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. |

### VerifiedAccessEndpointStatus

- Kind: structure
- Describes the status of a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [VerifiedAccessEndpointStatusCode](shapes-13.md#verifiedaccessendpointstatuscode) | no |  | The status code of the Verified Access endpoint. |
| `Message` | string | no |  | The status message of the Verified Access endpoint. |

### VerifiedAccessEndpointStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `updating` |  |
| `deleting` |  |
| `deleted` |  |

### VerifiedAccessEndpointTarget

- Kind: structure
- Describes the targets for the specified Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessEndpointId` | string | no |  | The ID of the Verified Access endpoint. |
| `VerifiedAccessEndpointTargetIpAddress` | string | no |  | The IP address of the target. |
| `VerifiedAccessEndpointTargetDns` | string | no |  | The DNS name of the target. |

### VerifiedAccessEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `load-balancer` |  |
| `network-interface` |  |
| `rds` |  |
| `cidr` |  |

### VerifiedAccessGroup

- Kind: structure
- Describes a Verified Access group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessGroupId` | string | no |  | The ID of the Verified Access group. |
| `VerifiedAccessInstanceId` | string | no |  | The ID of the Amazon Web Services Verified Access instance. |
| `Description` | string | no |  | A description for the Amazon Web Services Verified Access group. |
| `Owner` | string | no |  | The Amazon Web Services account number that owns the group. |
| `VerifiedAccessGroupArn` | string | no |  | The ARN of the Verified Access group. |
| `CreationTime` | string | no |  | The creation time. |
| `LastUpdatedTime` | string | no |  | The last updated time. |
| `DeletionTime` | string | no |  | The deletion time. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |
| `SseSpecification` | [VerifiedAccessSseSpecificationResponse](shapes-13.md#verifiedaccessssespecificationresponse) | no |  | The options in use for server side encryption. |

### VerifiedAccessInstance

- Kind: structure
- Describes a Verified Access instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | no |  | The ID of the Amazon Web Services Verified Access instance. |
| `Description` | string | no |  | A description for the Amazon Web Services Verified Access instance. |
| `VerifiedAccessTrustProviders` | list<[VerifiedAccessTrustProviderCondensed](shapes-13.md#verifiedaccesstrustprovidercondensed)> | no |  | The IDs of the Amazon Web Services Verified Access trust providers. |
| `CreationTime` | string | no |  | The creation time. |
| `LastUpdatedTime` | string | no |  | The last updated time. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |
| `FipsEnabled` | boolean | no |  | Indicates whether support for Federal Information Processing Standards (FIPS) is enabled on the instance. |
| `CidrEndpointsCustomSubDomain` | [VerifiedAccessInstanceCustomSubDomain](shapes-13.md#verifiedaccessinstancecustomsubdomain) | no |  | The custom subdomain. |

### VerifiedAccessInstanceCustomSubDomain

- Kind: structure
- Describes a custom subdomain for a network CIDR endpoint for Verified Access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubDomain` | string | no |  | The subdomain. |
| `Nameservers` | list<string> | no |  | The name servers. |

### VerifiedAccessInstanceLoggingConfiguration

- Kind: structure
- Describes logging options for an Amazon Web Services Verified Access instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | no |  | The ID of the Amazon Web Services Verified Access instance. |
| `AccessLogs` | [VerifiedAccessLogs](shapes-13.md#verifiedaccesslogs) | no |  | Details about the logging options. |

### VerifiedAccessInstanceOpenVpnClientConfiguration

- Kind: structure
- Describes a set of routes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Config` | string | no |  | The base64-encoded Open VPN client configuration. |
| `Routes` | list<[VerifiedAccessInstanceOpenVpnClientConfigurationRoute](shapes-13.md#verifiedaccessinstanceopenvpnclientconfigurationroute)> | no |  | The routes. |

### VerifiedAccessInstanceOpenVpnClientConfigurationRoute

- Kind: structure
- Describes a route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The CIDR block. |

### VerifiedAccessInstanceUserTrustProviderClientConfiguration

- Kind: structure
- Describes the trust provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [UserTrustProviderType](shapes-13.md#usertrustprovidertype) | no |  | The trust provider type. |
| `Scopes` | string | no |  | The set of user claims to be requested from the IdP. |
| `Issuer` | string | no |  | The OIDC issuer identifier of the IdP. |
| `AuthorizationEndpoint` | string | no |  | The authorization endpoint of the IdP. |
| `PublicSigningKeyEndpoint` | string | no |  | The public signing key endpoint. |
| `TokenEndpoint` | string | no |  | The token endpoint of the IdP. |
| `UserInfoEndpoint` | string | no |  | The user info endpoint of the IdP. |
| `ClientId` | string | no |  | The OAuth 2.0 client identifier. |
| `ClientSecret` | string | no | sensitive | The OAuth 2.0 client secret. |
| `PkceEnabled` | boolean | no |  | Indicates whether Proof of Key Code Exchange (PKCE) is enabled. |

### VerifiedAccessLogCloudWatchLogsDestination

- Kind: structure
- Options for CloudWatch Logs as a logging destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether logging is enabled. |
| `DeliveryStatus` | [VerifiedAccessLogDeliveryStatus](shapes-13.md#verifiedaccesslogdeliverystatus) | no |  | The delivery status for access logs. |
| `LogGroup` | string | no |  | The ID of the CloudWatch Logs log group. |

### VerifiedAccessLogCloudWatchLogsDestinationOptions

- Kind: structure
- Options for CloudWatch Logs as a logging destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Indicates whether logging is enabled. |
| `LogGroup` | string | no |  | The ID of the CloudWatch Logs log group. |

### VerifiedAccessLogDeliveryStatus

- Kind: structure
- Describes a log delivery status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [VerifiedAccessLogDeliveryStatusCode](shapes-13.md#verifiedaccesslogdeliverystatuscode) | no |  | The status code. |
| `Message` | string | no |  | The status message. |

### VerifiedAccessLogDeliveryStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `success` |  |
| `failed` |  |

### VerifiedAccessLogKinesisDataFirehoseDestination

- Kind: structure
- Options for Kinesis as a logging destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether logging is enabled. |
| `DeliveryStatus` | [VerifiedAccessLogDeliveryStatus](shapes-13.md#verifiedaccesslogdeliverystatus) | no |  | The delivery status. |
| `DeliveryStream` | string | no |  | The ID of the delivery stream. |

### VerifiedAccessLogKinesisDataFirehoseDestinationOptions

- Kind: structure
- Describes Amazon Kinesis Data Firehose logging options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Indicates whether logging is enabled. |
| `DeliveryStream` | string | no |  | The ID of the delivery stream. |

### VerifiedAccessLogOptions

- Kind: structure
- Options for Verified Access logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [VerifiedAccessLogS3DestinationOptions](shapes-13.md#verifiedaccesslogs3destinationoptions) | no |  | Sends Verified Access logs to Amazon S3. |
| `CloudWatchLogs` | [VerifiedAccessLogCloudWatchLogsDestinationOptions](shapes-13.md#verifiedaccesslogcloudwatchlogsdestinationoptions) | no |  | Sends Verified Access logs to CloudWatch Logs. |
| `KinesisDataFirehose` | [VerifiedAccessLogKinesisDataFirehoseDestinationOptions](shapes-13.md#verifiedaccesslogkinesisdatafirehosedestinationoptions) | no |  | Sends Verified Access logs to Kinesis. |
| `LogVersion` | string | no |  | The logging version.<br>Valid values: `ocsf-0.1` \| `ocsf-1.0.0-rc.2` |
| `IncludeTrustContext` | boolean | no |  | Indicates whether to include trust data sent by trust providers in the logs. |

### VerifiedAccessLogS3Destination

- Kind: structure
- Options for Amazon S3 as a logging destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether logging is enabled. |
| `DeliveryStatus` | [VerifiedAccessLogDeliveryStatus](shapes-13.md#verifiedaccesslogdeliverystatus) | no |  | The delivery status. |
| `BucketName` | string | no |  | The bucket name. |
| `Prefix` | string | no |  | The bucket prefix. |
| `BucketOwner` | string | no |  | The Amazon Web Services account number that owns the bucket. |

### VerifiedAccessLogS3DestinationOptions

- Kind: structure
- Options for Amazon S3 as a logging destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Indicates whether logging is enabled. |
| `BucketName` | string | no |  | The bucket name. |
| `Prefix` | string | no |  | The bucket prefix. |
| `BucketOwner` | string | no |  | The ID of the Amazon Web Services account that owns the Amazon S3 bucket. |

### VerifiedAccessLogs

- Kind: structure
- Describes the options for Verified Access logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [VerifiedAccessLogS3Destination](shapes-13.md#verifiedaccesslogs3destination) | no |  | Amazon S3 logging options. |
| `CloudWatchLogs` | [VerifiedAccessLogCloudWatchLogsDestination](shapes-13.md#verifiedaccesslogcloudwatchlogsdestination) | no |  | CloudWatch Logs logging destination. |
| `KinesisDataFirehose` | [VerifiedAccessLogKinesisDataFirehoseDestination](shapes-13.md#verifiedaccesslogkinesisdatafirehosedestination) | no |  | Kinesis logging destination. |
| `LogVersion` | string | no |  | The log version. |
| `IncludeTrustContext` | boolean | no |  | Indicates whether trust data is included in the logs. |

### VerifiedAccessSseSpecificationRequest

- Kind: structure
- Verified Access provides server side encryption by default to data at rest using Amazon Web Services-owned KMS keys. You also have the option of using customer managed KMS keys, which can be specified using the options below.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerManagedKeyEnabled` | boolean | no |  | Enable or disable the use of customer managed KMS keys for server side encryption.<br>Valid values: `True` \| `False` |
| `KmsKeyArn` | string | no |  | The ARN of the KMS key. |

### VerifiedAccessSseSpecificationResponse

- Kind: structure
- The options in use for server side encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerManagedKeyEnabled` | boolean | no |  | Indicates whether customer managed KMS keys are in use for server side encryption.<br>Valid values: `True` \| `False` |
| `KmsKeyArn` | string | no |  | The ARN of the KMS key. |

### VerifiedAccessTrustProvider

- Kind: structure
- Describes a Verified Access trust provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessTrustProviderId` | string | no |  | The ID of the Amazon Web Services Verified Access trust provider. |
| `Description` | string | no |  | A description for the Amazon Web Services Verified Access trust provider. |
| `TrustProviderType` | [TrustProviderType](shapes-13.md#trustprovidertype) | no |  | The type of Verified Access trust provider. |
| `UserTrustProviderType` | [UserTrustProviderType](shapes-13.md#usertrustprovidertype) | no |  | The type of user-based trust provider. |
| `DeviceTrustProviderType` | [DeviceTrustProviderType](shapes-2.md#devicetrustprovidertype) | no |  | The type of device-based trust provider. |
| `OidcOptions` | [OidcOptions](shapes-8.md#oidcoptions) | no |  | The options for an OpenID Connect-compatible user-identity trust provider. |
| `DeviceOptions` | [DeviceOptions](shapes-2.md#deviceoptions) | no |  | The options for device-identity trust provider. |
| `PolicyReferenceName` | string | no |  | The identifier to be used when working with policy rules. |
| `CreationTime` | string | no |  | The creation time. |
| `LastUpdatedTime` | string | no |  | The last updated time. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |
| `SseSpecification` | [VerifiedAccessSseSpecificationResponse](shapes-13.md#verifiedaccessssespecificationresponse) | no |  | The options in use for server side encryption. |
| `NativeApplicationOidcOptions` | [NativeApplicationOidcOptions](shapes-7.md#nativeapplicationoidcoptions) | no |  | The OpenID Connect (OIDC) options. |

### VerifiedAccessTrustProviderCondensed

- Kind: structure
- Condensed information about a trust provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessTrustProviderId` | string | no |  | The ID of the trust provider. |
| `Description` | string | no |  | The description of trust provider. |
| `TrustProviderType` | [TrustProviderType](shapes-13.md#trustprovidertype) | no |  | The type of trust provider (user- or device-based). |
| `UserTrustProviderType` | [UserTrustProviderType](shapes-13.md#usertrustprovidertype) | no |  | The type of user-based trust provider. |
| `DeviceTrustProviderType` | [DeviceTrustProviderType](shapes-2.md#devicetrustprovidertype) | no |  | The type of device-based trust provider. |

### VgwTelemetry

- Kind: structure
- Describes telemetry for a VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptedRouteCount` | integer | no |  | The number of accepted routes. |
| `LastStatusChange` | timestamp | no |  | The date and time of the last change in status. This field is updated when changes in IKE (Phase 1), IPSec (Phase 2), or BGP status are detected. |
| `OutsideIpAddress` | string | no |  | The Internet-routable IP address of the virtual private gateway's outside interface. |
| `Status` | [TelemetryStatus](shapes-12.md#telemetrystatus) | no |  | The status of the VPN tunnel. |
| `StatusMessage` | string | no |  | If an error occurs, a description of the error. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the VPN tunnel endpoint certificate. |

### VirtualEdgeNetworkGatewayAllowedAdvertisementState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Mentions deprecation: members of the data type `TransitGatewayPropagation`: the model description of `ResourceType` says "The resource type. Note that the tgw-peering resource type has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayRouteAttachment`: the model description of `ResourceType` says "The resource type. Note that the tgw-peering resource type has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayRouteTableAssociation`: the model description of `ResourceType` says "The resource type. Note that the tgw-peering resource type has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayRouteTablePropagation`: the model description of `ResourceType` says "The type of resource. Note that the tgw-peering resource type has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayVpcAttachment`: the model description of `State` says "The state of the VPC attachment. Note that the initiating state has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
