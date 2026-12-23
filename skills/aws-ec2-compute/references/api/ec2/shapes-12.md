---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 12/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L145880-L145890 (shape `TargetStorageTier`, lines 145880-145890 of the model file, verbatim):

```json
    "com.amazonaws.ec2#TargetStorageTier": {
      "type": "enum",
      "members": {
        "archive": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "archive"
          }
        }
      }
    },
```

## Options / Props

### AccessScopePath

- Kind: structure
- Describes a path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [PathStatement](shapes-9.md#pathstatement) | no |  | The source. |
| `Destination` | [PathStatement](shapes-9.md#pathstatement) | no |  | The destination. |
| `ThroughResources` | list<[ThroughResourcesStatement](shapes-12.md#throughresourcesstatement)> | no |  | The through resources. |

### AccessScopePathRequest

- Kind: structure
- Describes a path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [PathStatementRequest](shapes-9.md#pathstatementrequest) | no |  | The source. |
| `Destination` | [PathStatementRequest](shapes-9.md#pathstatementrequest) | no |  | The destination. |
| `ThroughResources` | list<[ThroughResourcesStatementRequest](shapes-12.md#throughresourcesstatementrequest)> | no |  | The through resources. |

### CreateTransitGatewayPeeringAttachmentRequestOptions

- Kind: structure
- Describes whether dynamic routing is enabled or disabled for the transit gateway peering request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicRouting` | [DynamicRoutingValue](shapes-3.md#dynamicroutingvalue) | no |  | Indicates whether dynamic routing is enabled or disabled. |
| `AllowMultipathResilience` | boolean | no |  | Specifies whether you allow multipath resilience for the requester side of the transit gateway peering attachment. Multipath resilience is supported only for inter-Region transit gateway peering attachments between supported Regions. It takes effect only when both the requester and the accepter allow it. If you don't specify this parameter, the default is `false`. |
| `MultipathResilienceMode` | [TransitGatewayPeeringAttachmentMultipathResilienceMode](shapes-12.md#transitgatewaypeeringattachmentmultipathresiliencemode) | no |  | The multipath resilience mode. You can specify this parameter only if `AllowMultipathResilience` is `true`.<br>The following value is valid:<br>- `always-on` – Replicates traffic across multiple network paths while multipath resilience is in effect.<br>If `AllowMultipathResilience` is `true` and you don't specify a mode, the default is `always-on`. |

### FlowLog

- Kind: structure
- Describes a flow log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | no |  | The date and time the flow log was created. |
| `DeliverLogsErrorMessage` | string | no |  | Information about the error that occurred. `Rate limited` indicates that CloudWatch Logs throttling has been applied for one or more network interfaces, or that you've reached the limit on the number of log groups that you can create. `Access error` indicates that the IAM role associated with the flow log does not have sufficient permissions to publish to CloudWatch Logs. `Unknown error` indicates an internal error. |
| `DeliverLogsPermissionArn` | string | no |  | The ARN of the IAM role allows the service to publish logs to CloudWatch Logs. |
| `DeliverCrossAccountRole` | string | no |  | The ARN of the IAM role that allows the service to publish flow logs across accounts. |
| `DeliverLogsStatus` | string | no |  | The status of the logs delivery (`SUCCESS` \| `FAILED`). |
| `FlowLogId` | string | no |  | The ID of the flow log. |
| `FlowLogStatus` | string | no |  | The status of the flow log (`ACTIVE`). |
| `LogGroupName` | string | no |  | The name of the flow log group. |
| `ResourceId` | string | no |  | The ID of the resource being monitored. |
| `TrafficType` | [TrafficType](shapes-12.md#traffictype) | no |  | The type of traffic captured for the flow log. |
| `LogDestinationType` | [LogDestinationType](shapes-7.md#logdestinationtype) | no |  | The type of destination for the flow log data. |
| `LogDestination` | string | no |  | The Amazon Resource Name (ARN) of the destination for the flow log data. |
| `LogFormat` | string | no |  | The format of the flow log record. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the flow log. |
| `MaxAggregationInterval` | integer | no |  | The maximum interval of time, in seconds, during which a flow of packets is captured and aggregated into a flow log record.<br>When a network interface is attached to a [Nitro-based instance](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html), the aggregation interval is always 60 seconds (1 minute) or less, regardless of the specified value.<br>Valid Values: `60` \| `600` |
| `DestinationOptions` | [DestinationOptionsResponse](shapes-2.md#destinationoptionsresponse) | no |  | The destination options. |
| `TagFieldSpecifications` | list<[TagFieldSpecificationResponse](shapes-12.md#tagfieldspecificationresponse)> | no | length 1..3 | The tag configuration associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format. |

### IpamExternalResourceVerificationToken

- Kind: structure
- A verification token is an Amazon Web Services-generated random value that you can use to prove ownership of an external resource. For example, you can use a verification token to validate that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpamExternalResourceVerificationTokenId` | string | no |  | The ID of the token. |
| `IpamExternalResourceVerificationTokenArn` | string | no | length 1..1283 | Token ARN. |
| `IpamId` | string | no |  | The ID of the IPAM that created the token. |
| `IpamArn` | string | no | length 1..1283 | ARN of the IPAM that created the token. |
| `IpamRegion` | string | no |  | Region of the IPAM that created the token. |
| `TokenValue` | string | no |  | Token value. |
| `TokenName` | string | no |  | Token name. |
| `NotAfter` | timestamp | no |  | Token expiration. |
| `Status` | [TokenState](shapes-12.md#tokenstate) | no |  | Token status. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Token tags. |
| `State` | [IpamExternalResourceVerificationTokenState](shapes-6.md#ipamexternalresourceverificationtokenstate) | no |  | Token state. |

### LaunchTemplatePlacement

- Kind: structure
- Describes the placement of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone of the instance. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the instance. |
| `Affinity` | string | no |  | The affinity setting for the instance on the Dedicated Host. |
| `GroupName` | string | no |  | The name of the placement group for the instance. |
| `HostId` | string | no |  | The ID of the Dedicated Host for the instance. |
| `Tenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy of the instance. An instance with a tenancy of `dedicated` runs on single-tenant hardware. |
| `SpreadDomain` | string | no |  | Reserved for future use. |
| `HostResourceGroupArn` | string | no |  | The ARN of the host resource group in which to launch the instances. |
| `PartitionNumber` | integer | no |  | The number of the partition the instance should launch in. Valid only if the placement group strategy is set to `partition`. |
| `GroupId` | string | no |  | The Group ID of the placement group. You must specify the Placement Group Group ID to launch an instance in a shared placement group. |

### LaunchTemplatePlacementRequest

- Kind: structure
- Describes the placement of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone for the instance.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone for the instance.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `Affinity` | string | no |  | The affinity setting for an instance on a Dedicated Host. |
| `GroupName` | string | no |  | The name of the placement group for the instance. |
| `HostId` | string | no |  | The ID of the Dedicated Host for the instance. |
| `Tenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware. |
| `SpreadDomain` | string | no |  | Reserved for future use. |
| `HostResourceGroupArn` | string | no |  | The ARN of the host resource group in which to launch the instances. If you specify a host resource group ARN, omit the Tenancy parameter or set it to `host`. |
| `PartitionNumber` | integer | no |  | The number of the partition the instance should launch in. Valid only if the placement group strategy is set to `partition`. |
| `GroupId` | string | no |  | The Group Id of a placement group. You must specify the Placement Group Group Id to launch an instance in a shared placement group. |

### LoadBalancersConfig

- Kind: structure
- Describes the Classic Load Balancers and target groups to attach to a Spot Fleet request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClassicLoadBalancersConfig` | [ClassicLoadBalancersConfig](shapes-2.md#classicloadbalancersconfig) | no |  | The Classic Load Balancers. |
| `TargetGroupsConfig` | [TargetGroupsConfig](shapes-12.md#targetgroupsconfig) | no |  | The target groups. |

### ModifyTransitGatewayPeeringAttachmentRequestOptions

- Kind: structure
- Contains the options to modify for a transit gateway peering attachment, including multipath resilience settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowMultipathResilience` | boolean | no |  | Specifies whether you allow multipath resilience for your side of the transit gateway peering attachment. Multipath resilience is supported only for inter-Region transit gateway peering attachments between supported Regions. It takes effect only when both the requester and the accepter allow it. If you don't specify this parameter, the current setting doesn't change. |
| `MultipathResilienceMode` | [TransitGatewayPeeringAttachmentMultipathResilienceMode](shapes-12.md#transitgatewaypeeringattachmentmultipathresiliencemode) | no |  | The multipath resilience mode. You can specify this parameter only if `AllowMultipathResilience` is `true`.<br>The following value is valid:<br>- `always-on` – Replicates traffic across multiple network paths while multipath resilience is in effect.<br>If `AllowMultipathResilience` is `true` and you don't specify a mode, the default is `always-on`. |

### NetworkInsightsAccessScopeContent

- Kind: structure
- Describes the Network Access Scope content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeId` | string | no |  | The ID of the Network Access Scope. |
| `MatchPaths` | list<[AccessScopePath](shapes-12.md#accessscopepath)> | no |  | The paths to match. |
| `ExcludePaths` | list<[AccessScopePath](shapes-12.md#accessscopepath)> | no |  | The paths to exclude. |

### Placement

- Kind: structure
- Describes the placement of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the instance.<br>On input, you can specify `AvailabilityZone` or `AvailabilityZoneId`, but not both. If you specify neither one, Amazon EC2 automatically selects an Availability Zone for you.<br>This parameter is not supported for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet). |
| `Affinity` | string | no |  | The affinity setting for the instance on the Dedicated Host.<br>This parameter is not supported for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet) or [ImportInstance](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportInstance.html). |
| `GroupName` | string | no |  | The name of the placement group that the instance is in.<br>On input, you can specify `GroupId` or `GroupName`, but not both. |
| `PartitionNumber` | integer | no |  | The number of the partition that the instance is in. Valid only if the placement group strategy is set to `partition`.<br>This parameter is not supported for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet). |
| `HostId` | string | no |  | The ID of the Dedicated Host on which the instance resides.<br>This parameter is not supported for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet) or [ImportInstance](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportInstance.html). |
| `Tenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy of the instance. An instance with a tenancy of `dedicated` runs on single-tenant hardware.<br>This parameter is not supported for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet). The `host` tenancy is not supported for [ImportInstance](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportInstance.html) or for T3 instances that are configured for the `unlimited` CPU credit option. |
| `SpreadDomain` | string | no |  | Reserved for future use. |
| `HostResourceGroupArn` | string | no |  | The ARN of the host resource group in which to launch the instances.<br>On input, if you specify this parameter, either omit the Tenancy parameter or set it to `host`.<br>This parameter is not supported for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet). |
| `GroupId` | string | no |  | The ID of the placement group that the instance is in.<br>On input, you can specify `GroupId` or `GroupName`, but not both. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the instance.<br>On input, you can specify `AvailabilityZone` or `AvailabilityZoneId`, but not both. If you specify neither one, Amazon EC2 automatically selects an Availability Zone for you.<br>This parameter is not supported for [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet). |

### Snapshot

- Kind: structure
- Describes a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerAlias` | string | no |  | The Amazon Web Services owner alias, from an Amazon-maintained list (`amazon`). This is not the user-configured Amazon Web Services account alias set using the IAM console. |
| `OutpostArn` | string | no |  | The ARN of the Outpost on which the snapshot is stored. For more information, see [Amazon EBS local snapshots on Outposts](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html) in the Amazon EBS User Guide. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the snapshot. |
| `StorageTier` | [StorageTier](shapes-10.md#storagetier) | no |  | The storage tier in which the snapshot is stored. `standard` indicates that the snapshot is stored in the standard snapshot storage tier and that it is ready for use. `archive` indicates that the snapshot is currently archived and that it must be restored before it can be used. |
| `RestoreExpiryTime` | timestamp | no |  | Only for archived snapshots that are temporarily restored. Indicates the date and time when a temporarily restored snapshot will be automatically re-archived. |
| `SseType` | [SSEType](shapes-9.md#ssetype) | no |  | Reserved for future use. |
| `AvailabilityZone` | string | no |  | The Availability Zone or Local Zone of the snapshot. For example, `us-west-1a` (Availability Zone) or `us-west-2-lax-1a` (Local Zone). |
| `TransferType` | [TransferType](shapes-12.md#transfertype) | no |  | Note:<br>Only for snapshot copies.<br>Indicates whether the snapshot copy was created with a standard or time-based snapshot copy operation. Time-based snapshot copy operations complete within the completion duration specified in the request. Standard snapshot copy operations are completed on a best-effort basis.<br>- `standard` - The snapshot copy was created with a standard snapshot copy operation.<br>- `time-based` - The snapshot copy was created with a time-based snapshot copy operation. |
| `CompletionDurationMinutes` | integer | no |  | Note:<br>Only for snapshot copies created with time-based snapshot copy operations.<br>The completion duration requested for the time-based snapshot copy operation. |
| `CompletionTime` | timestamp | no |  | The time stamp when the snapshot was completed. |
| `FullSnapshotSizeInBytes` | long | no |  | The full size of the snapshot, in bytes.<br>Important:<br>This is not the incremental size of the snapshot. This is the full snapshot size and represents the size of all the blocks that were written to the source volume at the time the snapshot was created. |
| `AssociatedKmsKeys` | list<[AssociatedKmsKey](shapes-1.md#associatedkmskey)> | no |  | The additional KMS keys that are associated with the snapshot. |
| `SnapshotId` | string | no |  | The ID of the snapshot. Each snapshot receives a unique identifier when it is created. |
| `VolumeId` | string | no |  | The ID of the volume that was used to create the snapshot. Snapshots created by a copy snapshot operation have an arbitrary volume ID that you should not use for any purpose. |
| `State` | [SnapshotState](shapes-10.md#snapshotstate) | no |  | The snapshot state. |
| `StateMessage` | string | no |  | Encrypted Amazon EBS snapshots are copied asynchronously. If a snapshot copy operation fails (for example, if the proper KMS permissions are not obtained) this field displays error state details to help you diagnose why the error occurred. This parameter is only returned by DescribeSnapshots. |
| `StartTime` | timestamp | no |  | The time stamp when the snapshot was initiated. |
| `Progress` | string | no |  | The progress of the snapshot, as a percentage. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the EBS snapshot. |
| `Description` | string | no |  | The description for the snapshot. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiB. |
| `Encrypted` | boolean | no |  | Indicates whether the snapshot is encrypted. |
| `KmsKeyId` | string | no |  | The Amazon Resource Name (ARN) of the KMS key that was used to protect the volume encryption key for the parent volume. |
| `DataEncryptionKeyId` | string | no |  | The data encryption key identifier for the snapshot. This value is a unique identifier that corresponds to the data encryption key that was used to encrypt the original volume or snapshot copy. Because data encryption keys are inherited by volumes created from snapshots, and vice versa, if snapshots share the same data encryption key identifier, then they belong to the same volume/snapshot lineage. This parameter is only returned by DescribeSnapshots. |

### SnapshotTierStatus

- Kind: structure
- Provides information about a snapshot's storage tier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `VolumeId` | string | no |  | The ID of the volume from which the snapshot was created. |
| `Status` | [SnapshotState](shapes-10.md#snapshotstate) | no |  | The state of the snapshot. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the snapshot. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags that are assigned to the snapshot. |
| `StorageTier` | [StorageTier](shapes-10.md#storagetier) | no |  | The storage tier in which the snapshot is stored. `standard` indicates that the snapshot is stored in the standard snapshot storage tier and that it is ready for use. `archive` indicates that the snapshot is currently archived and that it must be restored before it can be used. |
| `LastTieringStartTime` | timestamp | no |  | The date and time when the last archive or restore process was started. |
| `LastTieringProgress` | integer | no |  | The progress of the last archive or restore process, as a percentage. |
| `LastTieringOperationStatus` | [TieringOperationStatus](shapes-12.md#tieringoperationstatus) | no |  | The status of the last archive or restore process. |
| `LastTieringOperationStatusDetail` | string | no |  | A message describing the status of the last archive or restore process. |
| `ArchivalCompleteTime` | timestamp | no |  | The date and time when the last archive process was completed. |
| `RestoreExpiryTime` | timestamp | no |  | Only for archived snapshots that are temporarily restored. Indicates the date and time when a temporarily restored snapshot will be automatically re-archived. |

### SpotPlacement

- Kind: structure
- Describes Spot Instance placement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone. For example, `us-east-2a`.<br>[Spot Fleet only] To specify multiple Availability Zones, separate them using commas; for example, "`us-east-2a`, `us-east-2b`".<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `GroupName` | string | no |  | The name of the placement group. |
| `Tenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy of the instance (if the instance is running in a VPC). An instance with a tenancy of `dedicated` runs on single-tenant hardware. The `host` tenancy is not supported for Spot Instances. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. For example, `use2-az1`.<br>[Spot Fleet only] To specify multiple Availability Zones, separate them using commas; for example, "`use2-az1`, `use2-bz1`".<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |

### Subnet

- Kind: structure
- Describes a subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneId` | string | no |  | The AZ ID of the subnet. |
| `EnableLniAtDeviceIndex` | integer | no |  | Indicates the device position for local network interfaces in this subnet. For example, `1` indicates local network interfaces in this subnet are the secondary network interface (eth1). |
| `MapCustomerOwnedIpOnLaunch` | boolean | no |  | Indicates whether a network interface created in this subnet (including a network interface created by RunInstances) receives a customer-owned IPv4 address. |
| `CustomerOwnedIpv4Pool` | string | no |  | The customer-owned IPv4 address pool associated with the subnet. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the subnet. |
| `AssignIpv6AddressOnCreation` | boolean | no |  | Indicates whether a network interface created in this subnet (including a network interface created by RunInstances) receives an IPv6 address. |
| `Ipv6CidrBlockAssociationSet` | list<[SubnetIpv6CidrBlockAssociation](shapes-10.md#subnetipv6cidrblockassociation)> | no |  | Information about the IPv6 CIDR blocks associated with the subnet. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the subnet. |
| `SubnetArn` | string | no |  | The Amazon Resource Name (ARN) of the subnet. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `EnableDns64` | boolean | no |  | Indicates whether DNS queries made to the Amazon-provided DNS Resolver in this subnet should return synthetic IPv6 addresses for IPv4-only destinations. |
| `Ipv6Native` | boolean | no |  | Indicates whether this is an IPv6 only subnet. |
| `PrivateDnsNameOptionsOnLaunch` | [PrivateDnsNameOptionsOnLaunch](shapes-8.md#privatednsnameoptionsonlaunch) | no |  | The type of hostnames to assign to instances in the subnet at launch. An instance hostname is based on the IPv4 address or ID of the instance. |
| `BlockPublicAccessStates` | [BlockPublicAccessStates](shapes-1.md#blockpublicaccessstates) | no |  | The state of VPC Block Public Access (BPA). |
| `Type` | string | no |  | Indicates if this is a subnet used with Amazon Elastic VMware Service (EVS). Possible values are `Elastic VMware Service` or no value. For more information about Amazon EVS, see [Amazon Elastic VMware Service API Reference](https://docs.aws.amazon.com/evs/latest/APIReference/Welcome.html). |
| `NetworkFirewallConnectivityType` | [NetworkFirewallConnectivityType](shapes-7.md#networkfirewallconnectivitytype) | no |  | The internet connectivity treatment that the Automated Internet Firewall applies to the subnet. The response includes this value only if the subnet is in a VPC that has a firewall. Possible values:<br>- `az-unsupported`: The firewall doesn't support the subnet's Availability Zone, so it doesn't inspect traffic for the subnet.<br>- `bidirectional`: Provides bidirectional internet connectivity to every network interface that has a public IP association. Any network interface without a public IP cannot communicate with the internet unless a NAT device is explicitly inserted in the path. All inbound and outbound traffic is inspected against your firewall rules.<br>- `exclude`: The firewall doesn't inspect traffic for the subnet. The subnet bypasses the firewall, and its traffic passes directly through the internet gateway.<br>- `flexible`: Sets the connectivity for each network interface in the subnet based on whether it is associated with a public IP address. A network interface with a public IP address gets bidirectional internet connectivity. A network interface without a public IP address gets outbound-only connectivity. All traffic is inspected against your firewall rules.<br>- `outbound-only`: Provides egress-only connectivity for all network interfaces in the subnet. All outbound traffic and inbound responses are inspected against your firewall rules. Unsolicited inbound connections are dropped. For IPv4 traffic, the firewall performs NAT. |
| `SubnetId` | string | no |  | The ID of the subnet. |
| `State` | [SubnetState](shapes-10.md#subnetstate) | no |  | The current state of the subnet.<br>- `failed`: The underlying infrastructure to support the subnet failed to provision as expected.<br>- `failed-insufficient-capacity`: The underlying infrastructure to support the subnet failed to provision due to a shortage of EC2 instance capacity. |
| `VpcId` | string | no |  | The ID of the VPC the subnet is in. |
| `CidrBlock` | string | no |  | The IPv4 CIDR block assigned to the subnet. |
| `AvailableIpAddressCount` | integer | no |  | The number of unused private IPv4 addresses in the subnet. The IPv4 addresses for any stopped instances are considered unavailable. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the subnet. |
| `DefaultForAz` | boolean | no |  | Indicates whether this is the default subnet for the Availability Zone. |
| `MapPublicIpOnLaunch` | boolean | no |  | Indicates whether instances launched in this subnet receive a public IPv4 address.<br>Amazon Web Services charges for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4 Address tab on the [Amazon VPC pricing page](http://aws.amazon.com/vpc/pricing/). |

### SubnetAssociation

- Kind: structure
- Describes the subnet association with the transit gateway multicast domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | The ID of the subnet. |
| `State` | [TransitGatewayMulitcastDomainAssociationState](shapes-12.md#transitgatewaymulitcastdomainassociationstate) | no |  | The state of the subnet association. |

### SubnetCidrReservation

- Kind: structure
- Describes a subnet CIDR reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetCidrReservationId` | string | no |  | The ID of the subnet CIDR reservation. |
| `SubnetId` | string | no |  | The ID of the subnet. |
| `Cidr` | string | no |  | The CIDR that has been reserved. |
| `ReservationType` | [SubnetCidrReservationType](shapes-10.md#subnetcidrreservationtype) | no |  | The type of reservation. |
| `OwnerId` | string | no |  | The ID of the account that owns the subnet CIDR reservation. |
| `Description` | string | no |  | The description assigned to the subnet CIDR reservation. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the subnet CIDR reservation. |

### TagDescription

- Kind: structure
- Describes a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The tag key. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [ResourceType](shapes-9.md#resourcetype) | no |  | The resource type. |
| `Value` | string | no |  | The tag value. |

### TagFieldSpecificationRequest

- Kind: structure
- A single resource's tag configuration associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [TaggableResourceType](shapes-12.md#taggableresourcetype) | no |  | The resource type for the tag keys associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format. |
| `TagKeys` | list<string> | no | length 1..2 | The tag keys on your tagged resources to be displayed by the Flow Logs Amazon EC2 Tags feature fields in your custom log format. |

### TagFieldSpecificationResponse

- Kind: structure
- A single resource's tag configuration associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [TaggableResourceType](shapes-12.md#taggableresourcetype) | no |  | The resource type for the tag keys associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format. |
| `TagKeys` | list<string> | no | length 1..2 | The tag keys on your tagged resources to be displayed by the Flow Logs Amazon EC2 Tags feature fields in your custom log format. |

### TagSpecification

- Kind: structure
- The tags to apply to a resource when the resource is being created. When you specify a tag, you must specify the resource type to tag, otherwise the request will fail.<br>Note:<br>The `Valid Values` lists all the resource types that can be tagged. However, the action you're using might not support tagging all of these resource types. If you try to tag a resource type that is unsupported for the action you're using, you'll get an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-9.md#resourcetype) | no |  | The type of resource to tag on creation. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags to apply to the resource. |

### TaggableResourceType

- Kind: enum

| Value | Description |
|---|---|
| `network-interface` |  |
| `instance` |  |
| `auto-scaling-group` |  |

### TargetCapacitySpecification

- Kind: structure
- The number of units to request. You can choose to set the target capacity in terms of instances or a performance characteristic that is important to your application workload, such as vCPUs, memory, or I/O. If the request type is `maintain`, you can specify a target capacity of 0 and add capacity later.<br>You can use the On-Demand Instance `MaxTotalPrice` parameter, the Spot Instance `MaxTotalPrice`, or both to ensure that your fleet cost does not exceed your budget. If you set a maximum price per hour for the On-Demand Instances and Spot Instances in your request, EC2 Fleet will launch instances until it reaches the maximum amount that you're willing to pay. When the maximum amount you're willing to pay is reached, the fleet stops launching instances even if it hasn’t met the target capacity. The `MaxTotalPrice` parameters are located in [OnDemandOptions](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_OnDemandOptions.html) and [SpotOptions](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SpotOptions).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalTargetCapacity` | integer | no |  | The number of units to request, filled the default target capacity type. |
| `OnDemandTargetCapacity` | integer | no |  | The number of On-Demand units to request. If you specify a target capacity for Spot units, you cannot specify a target capacity for On-Demand units. |
| `SpotTargetCapacity` | integer | no |  | The maximum number of Spot units to launch. If you specify a target capacity for On-Demand units, you cannot specify a target capacity for Spot units. |
| `DefaultTargetCapacityType` | [DefaultTargetCapacityType](shapes-2.md#defaulttargetcapacitytype) | no |  | The default target capacity type. |
| `TargetCapacityUnitType` | [TargetCapacityUnitType](shapes-12.md#targetcapacityunittype) | no |  | The unit for the target capacity. |

### TargetCapacitySpecificationRequest

- Kind: structure
- The number of units to request. You can choose to set the target capacity as the number of instances. Or you can set the target capacity to a performance characteristic that is important to your application workload, such as vCPUs, memory, or I/O. If the request type is `maintain`, you can specify a target capacity of 0 and add capacity later.<br>You can use the On-Demand Instance `MaxTotalPrice` parameter, the Spot Instance `MaxTotalPrice` parameter, or both parameters to ensure that your fleet cost does not exceed your budget. If you set a maximum price per hour for the On-Demand Instances and Spot Instances in your request, EC2 Fleet will launch instances until it reaches the maximum amount that you're willing to pay. When the maximum amount you're willing to pay is reached, the fleet stops launching instances even if it hasn't met the target capacity. The `MaxTotalPrice` parameters are located in [OnDemandOptionsRequest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_OnDemandOptionsRequest) and [SpotOptionsRequest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SpotOptionsRequest).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalTargetCapacity` | integer | yes |  | The number of units to request, filled using the default target capacity type. |
| `OnDemandTargetCapacity` | integer | no |  | The number of On-Demand units to request. |
| `SpotTargetCapacity` | integer | no |  | The number of Spot units to request. |
| `DefaultTargetCapacityType` | [DefaultTargetCapacityType](shapes-2.md#defaulttargetcapacitytype) | no |  | The default target capacity type. |
| `TargetCapacityUnitType` | [TargetCapacityUnitType](shapes-12.md#targetcapacityunittype) | no |  | The unit for the target capacity. You can specify this parameter only when using attributed-based instance type selection.<br>Default: `units` (the number of instances) |

### TargetCapacityUnitType

- Kind: enum

| Value | Description |
|---|---|
| `vcpu` |  |
| `memory-mib` |  |
| `units` |  |

### TargetConfiguration

- Kind: structure
- Information about the Convertible Reserved Instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no |  | The number of instances the Convertible Reserved Instance offering can be applied to. This parameter is reserved and cannot be specified in a request |
| `OfferingId` | string | no |  | The ID of the Convertible Reserved Instance offering. |

### TargetConfigurationRequest

- Kind: structure
- Details about the target configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no |  | The number of instances the Convertible Reserved Instance offering can be applied to. This parameter is reserved and cannot be specified in a request |
| `OfferingId` | string | yes |  | The Convertible Reserved Instance offering ID. |

### TargetGroup

- Kind: structure
- Describes a load balancer target group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the target group. |

### TargetGroupsConfig

- Kind: structure
- Describes the target groups to attach to a Spot Fleet. Spot Fleet registers the running Spot Instances with these target groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroups` | list<[TargetGroup](shapes-12.md#targetgroup)> | no | length 1..5 | One or more target groups. |

### TargetNetwork

- Kind: structure
- Describes a target network associated with a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The ID of the association. |
| `VpcId` | string | no |  | The ID of the VPC in which the target network (subnet) is located. |
| `TargetNetworkId` | string | no |  | The ID of the subnet specified as the target network. |
| `ClientVpnEndpointId` | string | no |  | The ID of the Client VPN endpoint with which the target network is associated. |
| `Status` | [AssociationStatus](shapes-1.md#associationstatus) | no |  | The current state of the target network association. |
| `SecurityGroups` | list<string> | no |  | The IDs of the security groups applied to the target network association. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zone names for the target network association, if the Client VPN endpoint uses a Transit Gateway. |
| `AvailabilityZoneIds` | list<string> | no |  | The Availability Zone IDs for the target network association, if the Client VPN endpoint uses a Transit Gateway. |

### TargetReservationValue

- Kind: structure
- The total value of the new Convertible Reserved Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationValue` | [ReservationValue](shapes-9.md#reservationvalue) | no |  | The total value of the Convertible Reserved Instances that make up the exchange. This is the sum of the list value, remaining upfront price, and additional upfront cost of the exchange. |
| `TargetConfiguration` | [TargetConfiguration](shapes-12.md#targetconfiguration) | no |  | The configuration of the Convertible Reserved Instances that make up the exchange. |

### TargetStorageTier

- Kind: enum

| Value | Description |
|---|---|
| `archive` |  |

### TelemetryStatus

- Kind: enum

| Value | Description |
|---|---|
| `UP` |  |
| `DOWN` |  |

### Tenancy

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `dedicated` |  |
| `host` |  |

### TerminateConnectionStatus

- Kind: structure
- Information about a terminated Client VPN endpoint client connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionId` | string | no |  | The ID of the client connection. |
| `PreviousStatus` | [ClientVpnConnectionStatus](shapes-2.md#clientvpnconnectionstatus) | no |  | The state of the client connection. |
| `CurrentStatus` | [ClientVpnConnectionStatus](shapes-2.md#clientvpnconnectionstatus) | no |  | A message about the status of the client connection, if applicable. |

### ThroughResourcesStatement

- Kind: structure
- Describes a through resource statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceStatement` | [ResourceStatement](shapes-9.md#resourcestatement) | no |  | The resource statement. |

### ThroughResourcesStatementRequest

- Kind: structure
- Describes a through resource statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceStatement` | [ResourceStatementRequest](shapes-9.md#resourcestatementrequest) | no |  | The resource statement. |

### TieringOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `archival-in-progress` |  |
| `archival-completed` |  |
| `archival-failed` |  |
| `temporary-restore-in-progress` |  |
| `temporary-restore-completed` |  |
| `temporary-restore-failed` |  |
| `permanent-restore-in-progress` |  |
| `permanent-restore-completed` |  |
| `permanent-restore-failed` |  |

### TokenState

- Kind: enum

| Value | Description |
|---|---|
| `valid` |  |
| `expired` |  |

### TotalLocalStorageGB

- Kind: structure
- The minimum and maximum amount of total local storage, in GB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no |  | The minimum amount of total local storage, in GB. If this parameter is not specified, there is no minimum limit. |
| `Max` | double | no |  | The maximum amount of total local storage, in GB. If this parameter is not specified, there is no maximum limit. |

### TotalLocalStorageGBRequest

- Kind: structure
- The minimum and maximum amount of total local storage, in GB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no |  | The minimum amount of total local storage, in GB. To specify no minimum limit, omit this parameter. |
| `Max` | double | no |  | The maximum amount of total local storage, in GB. To specify no maximum limit, omit this parameter. |

### TpmSupportValues

- Kind: enum

| Value | Description |
|---|---|
| `v2.0` |  |

### TrafficDirection

- Kind: enum

| Value | Description |
|---|---|
| `ingress` |  |
| `egress` |  |

### TrafficIpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |
| `dual-stack` |  |

### TrafficMirrorFilter

- Kind: structure
- Describes the Traffic Mirror filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterId` | string | no |  | The ID of the Traffic Mirror filter. |
| `IngressFilterRules` | list<[TrafficMirrorFilterRule](shapes-12.md#trafficmirrorfilterrule)> | no |  | Information about the ingress rules that are associated with the Traffic Mirror filter. |
| `EgressFilterRules` | list<[TrafficMirrorFilterRule](shapes-12.md#trafficmirrorfilterrule)> | no |  | Information about the egress rules that are associated with the Traffic Mirror filter. |
| `NetworkServices` | list<[TrafficMirrorNetworkService](shapes-12.md#trafficmirrornetworkservice)> | no |  | The network service traffic that is associated with the Traffic Mirror filter. |
| `Description` | string | no |  | The description of the Traffic Mirror filter. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the Traffic Mirror filter. |

### TrafficMirrorFilterRule

- Kind: structure
- Describes the Traffic Mirror rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterRuleId` | string | no |  | The ID of the Traffic Mirror rule. |
| `TrafficMirrorFilterId` | string | no |  | The ID of the Traffic Mirror filter that the rule is associated with. |
| `TrafficDirection` | [TrafficDirection](shapes-12.md#trafficdirection) | no |  | The traffic direction assigned to the Traffic Mirror rule. |
| `RuleNumber` | integer | no |  | The rule number of the Traffic Mirror rule. |
| `RuleAction` | [TrafficMirrorRuleAction](shapes-12.md#trafficmirrorruleaction) | no |  | The action assigned to the Traffic Mirror rule. |
| `Protocol` | integer | no |  | The protocol assigned to the Traffic Mirror rule. |
| `DestinationPortRange` | [TrafficMirrorPortRange](shapes-12.md#trafficmirrorportrange) | no |  | The destination port range assigned to the Traffic Mirror rule. |
| `SourcePortRange` | [TrafficMirrorPortRange](shapes-12.md#trafficmirrorportrange) | no |  | The source port range assigned to the Traffic Mirror rule. |
| `DestinationCidrBlock` | string | no |  | The destination CIDR block assigned to the Traffic Mirror rule. |
| `SourceCidrBlock` | string | no |  | The source CIDR block assigned to the Traffic Mirror rule. |
| `Description` | string | no |  | The description of the Traffic Mirror rule. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Tags on Traffic Mirroring filter rules. |

### TrafficMirrorFilterRuleField

- Kind: enum

| Value | Description |
|---|---|
| `destination-port-range` |  |
| `source-port-range` |  |
| `protocol` |  |
| `description` |  |

### TrafficMirrorNetworkService

- Kind: enum

| Value | Description |
|---|---|
| `amazon-dns` |  |

### TrafficMirrorPortRange

- Kind: structure
- Describes the Traffic Mirror port range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no |  | The start of the Traffic Mirror port range. This applies to the TCP and UDP protocols. |
| `ToPort` | integer | no |  | The end of the Traffic Mirror port range. This applies to the TCP and UDP protocols. |

### TrafficMirrorPortRangeRequest

- Kind: structure
- Information about the Traffic Mirror filter rule port range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no |  | The first port in the Traffic Mirror port range. This applies to the TCP and UDP protocols. |
| `ToPort` | integer | no |  | The last port in the Traffic Mirror port range. This applies to the TCP and UDP protocols. |

### TrafficMirrorRuleAction

- Kind: enum

| Value | Description |
|---|---|
| `accept` |  |
| `reject` |  |

### TrafficMirrorSession

- Kind: structure
- Describes a Traffic Mirror session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorSessionId` | string | no |  | The ID for the Traffic Mirror session. |
| `TrafficMirrorTargetId` | string | no |  | The ID of the Traffic Mirror target. |
| `TrafficMirrorFilterId` | string | no |  | The ID of the Traffic Mirror filter. |
| `NetworkInterfaceId` | string | no |  | The ID of the Traffic Mirror session's network interface. |
| `OwnerId` | string | no |  | The ID of the account that owns the Traffic Mirror session. |
| `PacketLength` | integer | no |  | The number of bytes in each packet to mirror. These are the bytes after the VXLAN header. To mirror a subset, set this to the length (in bytes) to mirror. For example, if you set this value to 100, then the first 100 bytes that meet the filter criteria are copied to the target. Do not specify this parameter when you want to mirror the entire packet |
| `SessionNumber` | integer | no |  | The session number determines the order in which sessions are evaluated when an interface is used by multiple sessions. The first session with a matching filter is the one that mirrors the packets.<br>Valid values are 1-32766. |
| `VirtualNetworkId` | integer | no |  | The virtual network ID associated with the Traffic Mirror session. |
| `Description` | string | no |  | The description of the Traffic Mirror session. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the Traffic Mirror session. |

### TrafficMirrorSessionField

- Kind: enum

| Value | Description |
|---|---|
| `packet-length` |  |
| `description` |  |
| `virtual-network-id` |  |

### TrafficMirrorTarget

- Kind: structure
- Describes a Traffic Mirror target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorTargetId` | string | no |  | The ID of the Traffic Mirror target. |
| `NetworkInterfaceId` | string | no |  | The network interface ID that is attached to the target. |
| `NetworkLoadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the Network Load Balancer. |
| `Type` | [TrafficMirrorTargetType](shapes-12.md#trafficmirrortargettype) | no |  | The type of Traffic Mirror target. |
| `Description` | string | no |  | Information about the Traffic Mirror target. |
| `OwnerId` | string | no |  | The ID of the account that owns the Traffic Mirror target. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the Traffic Mirror target. |
| `GatewayLoadBalancerEndpointId` | string | no |  | The ID of the Gateway Load Balancer endpoint. |

### TrafficMirrorTargetType

- Kind: enum

| Value | Description |
|---|---|
| `network-interface` |  |
| `network-load-balancer` |  |
| `gateway-load-balancer-endpoint` |  |

### TrafficType

- Kind: enum

| Value | Description |
|---|---|
| `ACCEPT` |  |
| `REJECT` |  |
| `ALL` |  |

### TransferType

- Kind: enum

| Value | Description |
|---|---|
| `time-based` |  |
| `standard` |  |

### TransitGatewayAssociation

- Kind: structure
- Describes an association between a resource attachment and a transit gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | no |  | The ID of the transit gateway route table. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The resource type. Note that the `tgw-peering` resource type has been deprecated. |
| `State` | [TransitGatewayAssociationState](shapes-12.md#transitgatewayassociationstate) | no |  | The state of the association. |

### TransitGatewayAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |

### TransitGatewayAttachment

- Kind: structure
- Describes an attachment between a resource and a transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `TransitGatewayOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway. |
| `ResourceOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The resource type. Note that the `tgw-peering` resource type has been deprecated. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `State` | [TransitGatewayAttachmentState](shapes-12.md#transitgatewayattachmentstate) | no |  | The attachment state. Note that the `initiating` state has been deprecated. |
| `Association` | [TransitGatewayAttachmentAssociation](shapes-12.md#transitgatewayattachmentassociation) | no |  | The association. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the attachment. |
| `NatGatewaySupport` | [TransitGatewayAttachmentNatGatewaySupportState](shapes-12.md#transitgatewayattachmentnatgatewaysupportstate) | no |  | The state of NAT gateway support for the attachment. Only the owner of the transit gateway receives this parameter. |

### TransitGatewayAttachmentAssociation

- Kind: structure
- Describes an association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | no |  | The ID of the route table for the transit gateway. |
| `TransitGatewayPolicyTableId` | string | no |  | The ID of the transit gateway policy table associated with the attachment. |
| `State` | [TransitGatewayAssociationState](shapes-12.md#transitgatewayassociationstate) | no |  | The state of the association. |

### TransitGatewayAttachmentBgpConfiguration

- Kind: structure
- The BGP configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAsn` | long | no |  | The transit gateway Autonomous System Number (ASN). |
| `PeerAsn` | long | no |  | The peer Autonomous System Number (ASN). |
| `TransitGatewayAddress` | string | no |  | The interior BGP peer IP address for the transit gateway. |
| `PeerAddress` | string | no |  | The interior BGP peer IP address for the appliance. |
| `BgpStatus` | [BgpStatus](shapes-1.md#bgpstatus) | no |  | The BGP status. |

### TransitGatewayAttachmentNatGatewaySupportState

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `enabling` |  |
| `disabling` |  |

### TransitGatewayAttachmentNatGatewaySupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### TransitGatewayAttachmentNatSystemRouteSupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### TransitGatewayAttachmentPropagation

- Kind: structure
- Describes a propagation route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | no |  | The ID of the propagation route table. |
| `State` | [TransitGatewayPropagationState](shapes-12.md#transitgatewaypropagationstate) | no |  | The state of the propagation route table. |

### TransitGatewayAttachmentResourceType

- Kind: enum

| Value | Description |
|---|---|
| `vpc` |  |
| `vpn` |  |
| `vpn-concentrator` |  |
| `direct-connect-gateway` |  |
| `connect` |  |
| `peering` |  |
| `tgw-peering` |  |
| `network-function` |  |
| `client-vpn` |  |
| `sse-connect` |  |

### TransitGatewayAttachmentState

- Kind: enum

| Value | Description |
|---|---|
| `initiating` |  |
| `initiatingRequest` |  |
| `pendingAcceptance` |  |
| `rollingBack` |  |
| `pending` |  |
| `available` |  |
| `modifying` |  |
| `deleting` |  |
| `deleted` |  |
| `failed` |  |
| `rejected` |  |
| `rejecting` |  |
| `failing` |  |

### TransitGatewayAttachmentStatusType

- Kind: enum

| Value | Description |
|---|---|
| `pending-acceptance` |  |
| `pending` |  |
| `rejected` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayClientVpnAttachment

- Kind: structure
- Describes a Transit Gateway attachment for a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the Transit Gateway attachment. |
| `TransitGatewayId` | string | no |  | The ID of the Transit Gateway. |
| `ClientVpnEndpointId` | string | no |  | The ID of the Client VPN endpoint. |
| `ClientVpnOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the Client VPN endpoint. |
| `State` | [TransitGatewayAttachmentStatusType](shapes-12.md#transitgatewayattachmentstatustype) | no |  | The state of the Transit Gateway attachment. |
| `CreationTime` | string | no |  | The date and time the Transit Gateway attachment was created. |

### TransitGatewayConfigurationDescribeEndpointStructure

- Kind: structure
- Describes the Transit Gateway configuration for a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | no |  | The ID of the Transit Gateway. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the Transit Gateway attachment. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zone names for the Transit Gateway association. |
| `AvailabilityZoneIds` | list<string> | no |  | The Availability Zone IDs for the Transit Gateway association. |

### TransitGatewayConfigurationInputStructure

- Kind: structure
- The Transit Gateway configuration for a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | no |  | The ID of the Transit Gateway to associate with the Client VPN endpoint. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zone names for the Transit Gateway association. You can specify up to the maximum number of Availability Zones supported by the Transit Gateway. You cannot specify both `AvailabilityZones` and `AvailabilityZoneIds`. |
| `AvailabilityZoneIds` | list<string> | no |  | The Availability Zone IDs for the Transit Gateway association. You can specify up to the maximum number of Availability Zones supported by the Transit Gateway. You cannot specify both `AvailabilityZones` and `AvailabilityZoneIds`. |

### TransitGatewayConnect

- Kind: structure
- Describes a transit gateway Connect attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the Connect attachment. |
| `TransportTransitGatewayAttachmentId` | string | no |  | The ID of the attachment from which the Connect attachment was created. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `State` | [TransitGatewayAttachmentState](shapes-12.md#transitgatewayattachmentstate) | no |  | The state of the attachment. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `Options` | [TransitGatewayConnectOptions](shapes-12.md#transitgatewayconnectoptions) | no |  | The Connect attachment options. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the attachment. |

### TransitGatewayConnectOptions

- Kind: structure
- Describes the Connect attachment options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [ProtocolValue](shapes-8.md#protocolvalue) | no |  | The tunnel protocol. |

### TransitGatewayConnectPeer

- Kind: structure
- Describes a transit gateway Connect peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the Connect attachment. |
| `TransitGatewayConnectPeerId` | string | no |  | The ID of the Connect peer. |
| `State` | [TransitGatewayConnectPeerState](shapes-12.md#transitgatewayconnectpeerstate) | no |  | The state of the Connect peer. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `ConnectPeerConfiguration` | [TransitGatewayConnectPeerConfiguration](shapes-12.md#transitgatewayconnectpeerconfiguration) | no |  | The Connect peer details. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the Connect peer. |

### TransitGatewayConnectPeerConfiguration

- Kind: structure
- Describes the Connect peer details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAddress` | string | no |  | The Connect peer IP address on the transit gateway side of the tunnel. |
| `PeerAddress` | string | no |  | The Connect peer IP address on the appliance side of the tunnel. |
| `InsideCidrBlocks` | list<string> | no |  | The range of interior BGP peer IP addresses. |
| `Protocol` | [ProtocolValue](shapes-8.md#protocolvalue) | no |  | The tunnel protocol. |
| `BgpConfigurations` | list<[TransitGatewayAttachmentBgpConfiguration](shapes-12.md#transitgatewayattachmentbgpconfiguration)> | no |  | The BGP configuration details. |

### TransitGatewayConnectPeerState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayConnectRequestBgpOptions

- Kind: structure
- The BGP options for the Connect attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerAsn` | long | no |  | The peer Autonomous System Number (ASN). |

### TransitGatewayMeteringPayerType

- Kind: enum

| Value | Description |
|---|---|
| `source-attachment-owner` |  |
| `destination-attachment-owner` |  |
| `transit-gateway-owner` |  |

### TransitGatewayMeteringPolicy

- Kind: structure
- Describes a transit gateway metering policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMeteringPolicyId` | string | no |  | The ID of the transit gateway metering policy. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway associated with the metering policy. |
| `MiddleboxAttachmentIds` | list<string> | no |  | The IDs of the middlebox attachments associated with the metering policy. |
| `State` | [TransitGatewayMeteringPolicyState](shapes-12.md#transitgatewaymeteringpolicystate) | no |  | The state of the transit gateway metering policy. |
| `UpdateEffectiveAt` | timestamp | no |  | The date and time when the metering policy update becomes effective. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the transit gateway metering policy. |

### TransitGatewayMeteringPolicyEntry

- Kind: structure
- Describes an entry in a transit gateway metering policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyRuleNumber` | string | no |  | The rule number of the metering policy entry. |
| `MeteredAccount` | [TransitGatewayMeteringPayerType](shapes-12.md#transitgatewaymeteringpayertype) | no |  | The Amazon Web Services account ID to which the metered traffic is attributed. |
| `State` | [TransitGatewayMeteringPolicyEntryState](shapes-12.md#transitgatewaymeteringpolicyentrystate) | no |  | The state of the metering policy entry. |
| `UpdatedAt` | timestamp | no |  | The date and time when the metering policy entry was last updated. |
| `UpdateEffectiveAt` | timestamp | no |  | The date and time when the metering policy entry update becomes effective. |
| `MeteringPolicyRule` | [TransitGatewayMeteringPolicyRule](shapes-12.md#transitgatewaymeteringpolicyrule) | no |  | The metering policy rule that defines traffic matching criteria. |

### TransitGatewayMeteringPolicyEntryState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `deleted` |  |

### TransitGatewayMeteringPolicyRule

- Kind: structure
- Describes the traffic matching criteria for a transit gateway metering policy rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTransitGatewayAttachmentId` | string | no |  | The ID of the source transit gateway attachment. |
| `SourceTransitGatewayAttachmentType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of the source transit gateway attachment. Note that the `tgw-peering` resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type. |
| `SourceCidrBlock` | string | no |  | The source CIDR block for the rule. |
| `SourcePortRange` | string | no |  | The source port range for the rule. |
| `DestinationTransitGatewayAttachmentId` | string | no |  | The ID of the destination transit gateway attachment. |
| `DestinationTransitGatewayAttachmentType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of the destination transit gateway attachment. Note that the `tgw-peering` resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type. |
| `DestinationCidrBlock` | string | no |  | The destination CIDR block for the rule. |
| `DestinationPortRange` | string | no |  | The destination port range for the rule. |
| `Protocol` | string | no |  | The protocol for the rule (1, 6, 17, etc.). |

### TransitGatewayMeteringPolicyState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `deleted` |  |
| `pending` |  |
| `modifying` |  |
| `deleting` |  |

### TransitGatewayMulitcastDomainAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `pendingAcceptance` |  |
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |
| `rejected` |  |
| `failed` |  |

### TransitGatewayMulticastDeregisteredGroupMembers

- Kind: structure
- Describes the deregistered transit gateway multicast group members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `DeregisteredNetworkInterfaceIds` | list<string> | no |  | The network interface IDs of the deregistered members. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |

### TransitGatewayMulticastDeregisteredGroupSources

- Kind: structure
- Describes the deregistered transit gateway multicast group sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `DeregisteredNetworkInterfaceIds` | list<string> | no |  | The network interface IDs of the non-registered members. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |

### TransitGatewayMulticastDomain

- Kind: structure
- Describes the transit gateway multicast domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `TransitGatewayMulticastDomainArn` | string | no |  | The Amazon Resource Name (ARN) of the transit gateway multicast domain. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway multicast domain. |
| `Options` | [TransitGatewayMulticastDomainOptions](shapes-12.md#transitgatewaymulticastdomainoptions) | no |  | The options for the transit gateway multicast domain. |
| `State` | [TransitGatewayMulticastDomainState](shapes-12.md#transitgatewaymulticastdomainstate) | no |  | The state of the transit gateway multicast domain. |
| `CreationTime` | timestamp | no |  | The time the transit gateway multicast domain was created. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the transit gateway multicast domain. |

### TransitGatewayMulticastDomainAssociation

- Kind: structure
- Describes the resources associated with the transit gateway multicast domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of resource, for example a VPC attachment. |
| `ResourceOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway multicast domain association resource. |
| `Subnet` | [SubnetAssociation](shapes-12.md#subnetassociation) | no |  | The subnet associated with the transit gateway multicast domain. |

### TransitGatewayMulticastDomainAssociations

- Kind: structure
- Describes the multicast domain associations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of resource, for example a VPC attachment. |
| `ResourceOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the resource. |
| `Subnets` | list<[SubnetAssociation](shapes-12.md#subnetassociation)> | no |  | The subnets associated with the multicast domain. |

### TransitGatewayMulticastDomainOptions

- Kind: structure
- Describes the options for a transit gateway multicast domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Igmpv2Support` | [Igmpv2SupportValue](shapes-4.md#igmpv2supportvalue) | no |  | Indicates whether Internet Group Management Protocol (IGMP) version 2 is turned on for the transit gateway multicast domain. |
| `StaticSourcesSupport` | [StaticSourcesSupportValue](shapes-10.md#staticsourcessupportvalue) | no |  | Indicates whether support for statically configuring transit gateway multicast group sources is turned on. |
| `AutoAcceptSharedAssociations` | [AutoAcceptSharedAssociationsValue](shapes-1.md#autoacceptsharedassociationsvalue) | no |  | Indicates whether to automatically cross-account subnet associations that are associated with the transit gateway multicast domain. |

### TransitGatewayMulticastDomainState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayMulticastGroup

- Kind: structure
- Describes the transit gateway multicast group resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment. |
| `SubnetId` | string | no |  | The ID of the subnet. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of resource, for example a VPC attachment. |
| `ResourceOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway multicast domain group resource. |
| `NetworkInterfaceId` | string | no |  | The ID of the transit gateway attachment. |
| `GroupMember` | boolean | no |  | Indicates that the resource is a transit gateway multicast group member. |
| `GroupSource` | boolean | no |  | Indicates that the resource is a transit gateway multicast group member. |
| `MemberType` | [MembershipType](shapes-7.md#membershiptype) | no |  | The member type (for example, `static`). |
| `SourceType` | [MembershipType](shapes-7.md#membershiptype) | no |  | The source type. |

### TransitGatewayMulticastRegisteredGroupMembers

- Kind: structure
- Describes the registered transit gateway multicast group members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `RegisteredNetworkInterfaceIds` | list<string> | no |  | The ID of the registered network interfaces. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |

### TransitGatewayMulticastRegisteredGroupSources

- Kind: structure
- Describes the members registered with the transit gateway multicast group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `RegisteredNetworkInterfaceIds` | list<string> | no |  | The IDs of the network interfaces members registered with the transit gateway multicast group. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |

### TransitGatewayNatRule

- Kind: structure
- Contains information about a NAT gateway rule for a transit gateway attachment, including the rule number, the source CIDR block, the translated CIDR block, and the state of the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNumber` | integer | no |  | The rule number. |
| `MatchSourceCidr` | string | no |  | The IPv4 CIDR block of the source addresses to translate. |
| `NatCidr` | string | no |  | The IPv4 CIDR block that the transit gateway translates the source addresses to. |
| `State` | [TransitGatewayNatRuleState](shapes-12.md#transitgatewaynatrulestate) | no |  | The state of the NAT gateway rule. The possible values are:<br>- `pending` - The transit gateway is applying a change to the rule.<br>- `activated` - The rule is in effect because NAT gateway support is enabled for the attachment.<br>- `deactivated` - The rule isn't in effect because NAT gateway support is disabled for the attachment. |

### TransitGatewayNatRuleRequest

- Kind: structure
- Describes a NAT gateway rule to apply to a transit gateway attachment. A NAT gateway rule translates source addresses in the `MatchSourceCidr` range to the corresponding addresses in the `NatCidr` range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNumber` | integer | no |  | The rule number. Valid values are 1 to 32766. Each rule number must be unique within the request. |
| `MatchSourceCidr` | string | no |  | The IPv4 CIDR block of the source addresses to translate. The CIDR block can't overlap the multicast range (`224.0.0.0/4`) or the link-local range (`169.254.0.0/16`). |
| `NatCidr` | string | no |  | The IPv4 CIDR block to translate the source addresses to. The CIDR block must be in a private (RFC 1918) or shared address space (RFC 6598) range, and must have the same prefix length as `MatchSourceCidr`. The CIDR blocks in the rules for an attachment can't overlap each other. |

### TransitGatewayNatRuleState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `activated` |  |
| `deactivated` |  |
| `deleting` |  |

### TransitGatewayNetworkFunctionAttachment

- Kind: structure
- Contains information about a transit gateway network function attachment, including the attachment ID, the transit gateway, the endpoint service, the Availability Zones, and the state of the attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `TransitGatewayOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway. |
| `ResourceOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the attachment. |
| `ResourceId` | string | no |  | The name of the Gateway Load Balancer endpoint service. |
| `AvailabilityZones` | list<string> | no |  | The names of the Availability Zones for the attachment. |
| `AvailabilityZoneIds` | list<string> | no |  | The IDs of the Availability Zones for the attachment. |
| `State` | [TransitGatewayAttachmentState](shapes-12.md#transitgatewayattachmentstate) | no |  | The state of the attachment. |
| `CreationTime` | timestamp | no |  | The date and time the attachment was created. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the attachment. |

### TransitGatewayPeeringAttachment

- Kind: structure
- Describes the transit gateway peering attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway peering attachment. |
| `AccepterTransitGatewayAttachmentId` | string | no |  | The ID of the accepter transit gateway attachment. |
| `RequesterTgwInfo` | [PeeringTgwInfo](shapes-8.md#peeringtgwinfo) | no |  | Information about the requester transit gateway. |
| `AccepterTgwInfo` | [PeeringTgwInfo](shapes-8.md#peeringtgwinfo) | no |  | Information about the accepter transit gateway. |
| `Options` | [TransitGatewayPeeringAttachmentOptions](shapes-12.md#transitgatewaypeeringattachmentoptions) | no |  | Details about the transit gateway peering attachment. |
| `Status` | [PeeringAttachmentStatus](shapes-8.md#peeringattachmentstatus) | no |  | The status of the transit gateway peering attachment. |
| `State` | [TransitGatewayAttachmentState](shapes-12.md#transitgatewayattachmentstate) | no |  | The state of the transit gateway peering attachment. Note that the `initiating` state has been deprecated. |
| `CreationTime` | timestamp | no |  | The time the transit gateway peering attachment was created. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the transit gateway peering attachment. |

### TransitGatewayPeeringAttachmentMultipathResilienceMode

- Kind: enum

| Value | Description |
|---|---|
| `always-on` |  |

### TransitGatewayPeeringAttachmentMultipathResilienceStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `enabled` |  |
| `disabled` |  |

### TransitGatewayPeeringAttachmentOptions

- Kind: structure
- Describes dynamic routing for the transit gateway peering attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicRouting` | [DynamicRoutingValue](shapes-3.md#dynamicroutingvalue) | no |  | Describes whether dynamic routing is enabled or disabled for the transit gateway peering attachment. |
| `RequesterAllowMultipathResilience` | boolean | no |  | Indicates whether the requester allows multipath resilience for the transit gateway peering attachment. |
| `RequesterMultipathResilienceMode` | [TransitGatewayPeeringAttachmentMultipathResilienceMode](shapes-12.md#transitgatewaypeeringattachmentmultipathresiliencemode) | no |  | The multipath resilience mode for the requester. This value is present only when the requester allows multipath resilience. |
| `AccepterAllowMultipathResilience` | boolean | no |  | Indicates whether the accepter allows multipath resilience for the transit gateway peering attachment. |
| `AccepterMultipathResilienceMode` | [TransitGatewayPeeringAttachmentMultipathResilienceMode](shapes-12.md#transitgatewaypeeringattachmentmultipathresiliencemode) | no |  | The multipath resilience mode for the accepter. This value is present only when the accepter allows multipath resilience. |
| `MultipathResilienceStatus` | [TransitGatewayPeeringAttachmentMultipathResilienceStatus](shapes-12.md#transitgatewaypeeringattachmentmultipathresiliencestatus) | no |  | The multipath resilience status of the transit gateway peering attachment. The possible values are:<br>- `enabled` – Both the requester and the accepter allow multipath resilience.<br>- `pending` – Either the requester or the accepter allows multipath resilience, but not both.<br>- `disabled` – Neither the requester nor the accepter allows multipath resilience. |

### TransitGatewayPolicyRule

- Kind: structure
- Describes a rule associated with a transit gateway policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceCidrBlock` | string | no |  | The source CIDR block for the transit gateway policy rule. |
| `SourcePortRange` | string | no |  | The source port or port range for the transit gateway policy rule. |
| `DestinationCidrBlock` | string | no |  | The destination CIDR block for the transit gateway policy rule. |
| `DestinationPortRange` | string | no |  | The destination port or port range for the transit gateway policy rule. |
| `Protocol` | string | no |  | The protocol used by the transit gateway policy rule. |
| `MetaData` | [TransitGatewayPolicyRuleMetaData](shapes-12.md#transitgatewaypolicyrulemetadata) | no |  | The meta data tags used for the transit gateway policy rule. |

### TransitGatewayPolicyRuleMetaData

- Kind: structure
- Describes the meta data tags associated with a transit gateway policy rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetaDataKey` | string | no |  | The key name for the transit gateway policy rule meta data tag. |
| `MetaDataValue` | string | no |  | The value of the key for the transit gateway policy rule meta data tag. |

### TransitGatewayPolicyTable

- Kind: structure
- Describes a transit gateway policy table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | no |  | The ID of the transit gateway policy table. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `State` | [TransitGatewayPolicyTableState](shapes-12.md#transitgatewaypolicytablestate) | no |  | The state of the transit gateway policy table |
| `CreationTime` | timestamp | no |  | The timestamp when the transit gateway policy table was created. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | he key-value pairs associated with the transit gateway policy table. |

### TransitGatewayPolicyTableAssociation

- Kind: structure
- Describes a transit gateway policy table association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | no |  | The ID of the transit gateway policy table. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment. |
| `ResourceId` | string | no |  | The resource ID of the transit gateway attachment. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The resource type for the transit gateway policy table association. |
| `State` | [TransitGatewayAssociationState](shapes-12.md#transitgatewayassociationstate) | no |  | The state of the transit gateway policy table association. |

### TransitGatewayPolicyTableEntry

- Kind: structure
- Describes a transit gateway policy table entry

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyRuleNumber` | string | no |  | The rule number for the transit gateway policy table entry. |
| `PolicyRule` | [TransitGatewayPolicyRule](shapes-12.md#transitgatewaypolicyrule) | no |  | The policy rule associated with the transit gateway policy table. |
| `TargetRouteTableId` | string | no |  | The ID of the target route table. |
| `State` | [TransitGatewayPolicyTableEntryState](shapes-12.md#transitgatewaypolicytableentrystate) | no |  | The state of the transit gateway policy table entry. |

### TransitGatewayPolicyTableEntryState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `deleted` |  |

### TransitGatewayPolicyTableState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### TransitGatewayPrefixListAttachment

- Kind: structure
- Describes a transit gateway prefix list attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `ResourceType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The resource type. Note that the `tgw-peering` resource type has been deprecated. |
| `ResourceId` | string | no |  | The ID of the resource. |

### TransitGatewayPrefixListReference

- Kind: structure
- Describes a prefix list reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | no |  | The ID of the transit gateway route table. |
| `PrefixListId` | string | no |  | The ID of the prefix list. |
| `PrefixListOwnerId` | string | no |  | The ID of the prefix list owner. |
| `State` | [TransitGatewayPrefixListReferenceState](shapes-12.md#transitgatewayprefixlistreferencestate) | no |  | The state of the prefix list reference. |
| `Blackhole` | boolean | no |  | Indicates whether traffic that matches this route is dropped. |
| `TransitGatewayAttachment` | [TransitGatewayPrefixListAttachment](shapes-12.md#transitgatewayprefixlistattachment) | no |  | Information about the transit gateway attachment. |

### TransitGatewayPrefixListReferenceState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `modifying` |  |
| `deleting` |  |

### TransitGatewayPropagationState

- Kind: enum

| Value | Description |
|---|---|
| `enabling` |  |
| `enabled` |  |
| `disabling` |  |
| `disabled` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `TransitGatewayAssociation`: the model description of `ResourceType` says "The resource type. Note that the tgw-peering resource type has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayAttachment`: the model description of `ResourceType` says "The resource type. Note that the tgw-peering resource type has been deprecated."; the model description of `State` says "The attachment state. Note that the initiating state has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayMeteringPolicyRule`: the model description of `SourceTransitGatewayAttachmentType` says "The type of the source transit gateway attachment. Note that the tgw-peering resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type."; the model description of `DestinationTransitGatewayAttachmentType` says "The type of the destination transit gateway attachment. Note that the tgw-peering resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayPeeringAttachment`: the model description of `State` says "The state of the transit gateway peering attachment. Note that the initiating state has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `TransitGatewayPrefixListAttachment`: the model description of `ResourceType` says "The resource type. Note that the tgw-peering resource type has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
