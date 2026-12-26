---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 15/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L12058-L12068 (shape `AwsOrganizationsFeature`, lines 12058-12068 of the model file, verbatim):

```json
    "com.amazonaws.ec2#AwsOrganizationsFeature": {
      "type": "enum",
      "members": {
        "IMAGE_ORGANIZATION_PATH_STAMPING": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "image-organization-path-stamping"
          }
        }
      }
    },
```

## Options / Props

### AccountVpcEncryptionControl

- Kind: structure
- Describes the account-level VPC Encryption Control configuration, including its mode, state, and exclusions.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [AccountVpcEncryptionControlState](shapes-1.md#accountvpcencryptioncontrolstate) | no |  | The current state of the account-level VPC Encryption Control configuration. |
| `Mode` | [AccountVpcEncryptionControlMode](shapes-1.md#accountvpcencryptioncontrolmode) | no |  | The encryption mode for the account-level VPC Encryption Control configuration. |
| `Exclusions` | [AccountVpcEncryptionControlExclusions](shapes-15.md#accountvpcencryptioncontrolexclusions) | no |  | Information about the traffic exclusions for the account-level VPC Encryption Control configuration. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) | no |  | The entity that manages the account-level VPC Encryption Control configuration. |
| `LastUpdateTimestamp` | timestamp | no |  | The date and time when the account-level VPC Encryption Control configuration was last updated. |

### AccountVpcEncryptionControlExclusions

- Kind: structure
- Describes the exclusion configurations for the various resource types in the account-level VPC Encryption Control configuration.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InternetGateway` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for internet gateway resource. |
| `EgressOnlyInternetGateway` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for egress-only internet gateway resource. |
| `NatGateway` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for NAT gateway resource. |
| `VirtualPrivateGateway` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for virtual private gateway resource. |
| `VpcPeering` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for VPC peering connection resource. |
| `Lambda` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for Lambda service. |
| `VpcLattice` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for VPC Lattice service. |
| `ElasticFileSystem` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for Elastic File System service. |
| `GlobalAccelerator` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for Amazon Web Services Global Accelerator. |
| `ApiGatewayV2` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The exclusion configuration for Amazon API Gateway V2. |

### ActiveVpnTunnelStatus

- Kind: structure
- Contains information about the current security configuration of an active VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Phase1EncryptionAlgorithm` | string | no |  | The encryption algorithm negotiated in Phase 1 IKE negotiations. |
| `Phase2EncryptionAlgorithm` | string | no |  | The encryption algorithm negotiated in Phase 2 IKE negotiations. |
| `Phase1IntegrityAlgorithm` | string | no |  | The integrity algorithm negotiated in Phase 1 IKE negotiations. |
| `Phase2IntegrityAlgorithm` | string | no |  | The integrity algorithm negotiated in Phase 2 IKE negotiations. |
| `Phase1DHGroup` | integer | no |  | The Diffie-Hellman group number being used in Phase 1 IKE negotiations. |
| `Phase2DHGroup` | integer | no |  | The Diffie-Hellman group number being used in Phase 2 IKE negotiations. |
| `IkeVersion` | string | no |  | The version of the Internet Key Exchange (IKE) protocol being used. |
| `ProvisioningStatus` | [VpnTunnelProvisioningStatus](shapes-15.md#vpntunnelprovisioningstatus) | no |  | The current provisioning status of the VPN tunnel. |
| `ProvisioningStatusReason` | string | no |  | The reason for the current provisioning status. |
| `Phase1AdditionalKeyExchanges` | list<[ActiveVpnTunnelAdditionalKeyExchange](shapes-1.md#activevpntunneladditionalkeyexchange)> | no |  | The additional key exchanges negotiated in Phase 1 IKE negotiations. |
| `Phase2AdditionalKeyExchanges` | list<[ActiveVpnTunnelAdditionalKeyExchange](shapes-1.md#activevpntunneladditionalkeyexchange)> | no |  | The additional key exchanges negotiated in Phase 2 IKE negotiations. |

### AwsOrganizationsFeature

- Kind: enum

| Value | Description |
|---|---|
| `image-organization-path-stamping` |  |

### AwsOrganizationsFeatureStateValue

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### CapacityReservation

- Kind: structure
- Describes a Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the Capacity Reservation. |
| `CapacityReservationArn` | string | no |  | The Amazon Resource Name (ARN) of the Capacity Reservation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which the capacity is reserved. |
| `InstanceType` | string | no |  | The type of instance for which the Capacity Reservation reserves capacity. |
| `InstancePlatform` | [CapacityReservationInstancePlatform](shapes-2.md#capacityreservationinstanceplatform) | no |  | The type of operating system for which the Capacity Reservation reserves capacity. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which the capacity is reserved. |
| `Tenancy` | [CapacityReservationTenancy](shapes-2.md#capacityreservationtenancy) | no |  | Indicates the tenancy of the Capacity Reservation. A Capacity Reservation can have one of the following tenancy settings:<br>- `default` - The Capacity Reservation is created on hardware that is shared with other Amazon Web Services accounts.<br>- `dedicated` - The Capacity Reservation is created on single-tenant hardware that is dedicated to a single Amazon Web Services account. |
| `TotalInstanceCount` | integer | no |  | The total number of instances for which the Capacity Reservation reserves capacity. |
| `AvailableInstanceCount` | integer | no |  | The remaining capacity. Indicates the number of instances that can be launched in the Capacity Reservation. |
| `EbsOptimized` | boolean | no |  | Indicates whether the Capacity Reservation supports EBS-optimized instances. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS- optimized instance. |
| `EphemeralStorage` | boolean | no |  | Deprecated. |
| `State` | [CapacityReservationState](shapes-2.md#capacityreservationstate) | no |  | The current state of the Capacity Reservation. A Capacity Reservation can be in one of the following states:<br>- `active` - The capacity is available for use.<br>- `expired` - The Capacity Reservation expired automatically at the date and time specified in your reservation request. The reserved capacity is no longer available for your use.<br>- `cancelled` - The Capacity Reservation was canceled. The reserved capacity is no longer available for your use.<br>- `pending` - The Capacity Reservation request was successful but the capacity provisioning is still pending.<br>- `failed` - The Capacity Reservation request has failed. A request can fail due to request parameters that are not valid, capacity constraints, or instance limit constraints. You can view a failed request for 60 minutes.<br>- `scheduled` - (Future-dated Capacity Reservations) The future-dated Capacity Reservation request was approved and the Capacity Reservation is scheduled for delivery on the requested start date.<br>- `payment-pending` - (Capacity Blocks) The upfront payment has not been processed yet.<br>- `payment-failed` - (Capacity Blocks) The upfront payment was not processed in the 12-hour time frame. Your Capacity Block was released.<br>- `assessing` - (Future-dated Capacity Reservations) Amazon EC2 is assessing your request for a future-dated Capacity Reservation.<br>- `delayed` - (Future-dated Capacity Reservations) Amazon EC2 encountered a delay in provisioning the requested future-dated Capacity Reservation. Amazon EC2 is unable to deliver the requested capacity by the requested start date and time.<br>- `unsupported` - (Future-dated Capacity Reservations) Amazon EC2 can't support the future-dated Capacity Reservation request due to capacity constraints. You can view unsupported requests for 30 days. The Capacity Reservation will not be delivered.<br>- `cancelling` - (Future-dated Capacity Reservations) The Capacity Reservation is being cancelled. Capacity has been released but charges continue for the commitment wind-down period. The reservation transitions to `cancelled` when the wind-down completes. |
| `StartDate` | timestamp | no |  | The date and time the Capacity Reservation was started. |
| `EndDate` | timestamp | no |  | The date and time the Capacity Reservation expires. When a Capacity Reservation expires, the reserved capacity is released and you can no longer launch instances into it. The Capacity Reservation's state changes to `expired` when it reaches its end date and time. |
| `EndDateType` | [EndDateType](shapes-3.md#enddatetype) | no |  | Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following end types:<br>- `unlimited` - The Capacity Reservation remains active until you explicitly cancel it.<br>- `limited` - The Capacity Reservation expires automatically at a specified date and time. |
| `InstanceMatchCriteria` | [InstanceMatchCriteria](shapes-4.md#instancematchcriteria) | no |  | Indicates the type of instance launches that the Capacity Reservation accepts. The options include:<br>- `open` - The Capacity Reservation accepts all instances that have matching attributes (instance type, platform, and Availability Zone). Instances that have matching attributes launch into the Capacity Reservation automatically without specifying any additional parameters.<br>- `targeted` - The Capacity Reservation only accepts instances that have matching attributes (instance type, platform, and Availability Zone), and explicitly target the Capacity Reservation. This ensures that only permitted instances can use the reserved capacity. |
| `CreateDate` | timestamp | no |  | The date and time the Capacity Reservation was created. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the Capacity Reservation. |
| `OutpostArn` | string | no | pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The Amazon Resource Name (ARN) of the Outpost on which the Capacity Reservation was created. |
| `CapacityReservationFleetId` | string | no |  | The ID of the Capacity Reservation Fleet to which the Capacity Reservation belongs. Only valid for Capacity Reservations that were created by a Capacity Reservation Fleet. |
| `PlacementGroupArn` | string | no | pattern `^arn:aws([a-z-]+)?:ec2:[a-z\d-]+:\d{12}:placement-group/^.{1,255}$` | The Amazon Resource Name (ARN) of the cluster placement group in which the Capacity Reservation was created. For more information, see [Capacity Reservations for cluster placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-cpg.html) in the Amazon EC2 User Guide. |
| `CapacityAllocations` | list<[CapacityAllocation](shapes-1.md#capacityallocation)> | no |  | Information about instance capacity usage. |
| `ReservationType` | [CapacityReservationType](shapes-2.md#capacityreservationtype) | no |  | The type of Capacity Reservation. |
| `UnusedReservationBillingOwnerId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account to which billing of the unused capacity of the Capacity Reservation is assigned. |
| `CommitmentInfo` | [CapacityReservationCommitmentInfo](shapes-1.md#capacityreservationcommitmentinfo) | no |  | Information about your commitment for a future-dated Capacity Reservation. |
| `DeliveryPreference` | [CapacityReservationDeliveryPreference](shapes-1.md#capacityreservationdeliverypreference) | no |  | The delivery method for a future-dated Capacity Reservation. `incremental` indicates that the requested capacity is delivered in addition to any running instances and reserved capacity that you have in your account at the requested date and time. |
| `CapacityBlockId` | string | no |  | The ID of the Capacity Block. |
| `Interruptible` | boolean | no |  | Indicates whether this Capacity Reservation is interruptible, meaning instances may be terminated when the owner reclaims capacity. |
| `InterruptibleCapacityAllocation` | [InterruptibleCapacityAllocation](shapes-15.md#interruptiblecapacityallocation) | no |  | Contains allocation details for interruptible reservations, including current allocated instances and target instance counts within the interruptibleCapacityAllocation object. |
| `InterruptionInfo` | [InterruptionInfo](shapes-6.md#interruptioninfo) | no |  | Information about the interruption configuration and association with the source reservation for interruptible Capacity Reservations. |
| `AdjustmentStatus` | [CapacityReservationAdjustmentStatus](shapes-1.md#capacityreservationadjustmentstatus) | no |  | The status of the most recent modification to the Capacity Reservation. A Capacity Reservation can have one of the following adjustment statuses:<br>- `requested` - The modification was requested and is being processed.<br>- `applied` - The modification was applied to the Capacity Reservation.<br>- `rejected` - The modification was not applied and the Capacity Reservation keeps its existing configuration.<br>This field is not returned if the Capacity Reservation has never been modified. |
| `AdjustmentDetails` | [CapacityReservationAdjustmentDetails](shapes-1.md#capacityreservationadjustmentdetails) | no |  | The configuration that the Capacity Reservation will have after the requested adjustment is applied. |
| `OriginalStartDate` | timestamp | no |  | The start date that you originally requested for the Capacity Reservation, in the ISO8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). This value doesn't change when you push out the start date. |
| `ZeroSizePreference` | [ZeroSizePreference](shapes-15.md#zerosizepreference) | no |  | The zero-size preference configured for the interruptible Capacity Reservation. A value of `retain` keeps the interruptible Capacity Reservation active at zero capacity when you reduce its allocation to zero. A value of `default` cancels the interruptible Capacity Reservation when you reduce its allocation to zero. |
| `LaunchStatus` | [CapacityReservationLaunchStatus](shapes-2.md#capacityreservationlaunchstatus) | no |  | Note:<br>Only supported for UltraServers.<br>Indicates whether you can launch instances into the Capacity Reservation. A Capacity Reservation can have the following launch statuses:<br>- `launchable` - You can launch instances into the Capacity Reservation.<br>- `unlaunchable` - You can't launch instances into the Capacity Reservation. For example, the Capacity Reservation is not active. |

### ClientVpnEndpoint

- Kind: structure
- Describes a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | no |  | The ID of the Client VPN endpoint. |
| `Description` | string | no |  | A brief description of the endpoint. |
| `Status` | [ClientVpnEndpointStatus](shapes-2.md#clientvpnendpointstatus) | no |  | The current state of the Client VPN endpoint. |
| `CreationTime` | string | no |  | The date and time the Client VPN endpoint was created. |
| `DeletionTime` | string | no |  | The date and time the Client VPN endpoint was deleted, if applicable. |
| `DnsName` | string | no |  | The DNS name to be used by clients when connecting to the Client VPN endpoint. |
| `ClientCidrBlock` | string | no |  | The IPv4 address range, in CIDR notation, from which client IP addresses are assigned. |
| `DnsServers` | list<string> | no |  | Information about the DNS servers to be used for DNS resolution. |
| `SplitTunnel` | boolean | no |  | Indicates whether split-tunnel is enabled in the Client VPN endpoint.<br>For information about split-tunnel VPN endpoints, see [Split-Tunnel Client VPN endpoint](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/split-tunnel-vpn.html) in the Client VPN Administrator Guide. |
| `VpnProtocol` | [VpnProtocol](shapes-15.md#vpnprotocol) | no |  | The protocol used by the VPN session. |
| `TransportProtocol` | [TransportProtocol](shapes-13.md#transportprotocol) | no |  | The transport protocol used by the Client VPN endpoint. |
| `VpnPort` | integer | no |  | The port number for the Client VPN endpoint. |
| `AssociatedTargetNetworks` | list<[AssociatedTargetNetwork](shapes-1.md#associatedtargetnetwork)> | no | deprecated: This property is deprecated. To view the target networks associated with a Client VPN endpoint, call DescribeClientVpnTargetNetworks and inspect the clientVpnTargetNetworks response element. | Information about the associated target networks. A target network is a subnet in a VPC. |
| `ServerCertificateArn` | string | no |  | The ARN of the server certificate. |
| `AuthenticationOptions` | list<[ClientVpnAuthentication](shapes-3.md#clientvpnauthentication)> | no |  | Information about the authentication method used by the Client VPN endpoint. |
| `ConnectionLogOptions` | [ConnectionLogResponseOptions](shapes-2.md#connectionlogresponseoptions) | no |  | Information about the client connection logging options for the Client VPN endpoint. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the Client VPN endpoint. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups for the target network. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `SelfServicePortalUrl` | string | no |  | The URL of the self-service portal. |
| `ClientConnectOptions` | [ClientConnectResponseOptions](shapes-2.md#clientconnectresponseoptions) | no |  | The options for managing connection authorization for new client connections. |
| `SessionTimeoutHours` | integer | no |  | The maximum VPN session duration time in hours.<br>Valid values: `8 \| 10 \| 12 \| 24`<br>Default value: `24` |
| `ClientLoginBannerOptions` | [ClientLoginBannerResponseOptions](shapes-2.md#clientloginbannerresponseoptions) | no |  | Options for enabling a customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established. |
| `ClientRouteEnforcementOptions` | [ClientRouteEnforcementResponseOptions](shapes-2.md#clientrouteenforcementresponseoptions) | no |  | Client route enforcement is a feature of the Client VPN service that helps enforce administrator defined routes on devices connected through the VPN. T his feature helps improve your security posture by ensuring that network traffic originating from a connected client is not inadvertently sent outside the VPN tunnel.<br>Client route enforcement works by monitoring the route table of a connected device for routing policy changes to the VPN connection. If the feature detects any VPN routing policy modifications, it will automatically force an update to the route table, reverting it back to the expected route configurations. |
| `DisconnectOnSessionTimeout` | boolean | no |  | Indicates whether the client VPN session is disconnected after the maximum `sessionTimeoutHours` is reached. If `true`, users are prompted to reconnect client VPN. If `false`, client VPN attempts to reconnect automatically. The default value is `true`. |
| `EndpointIpAddressType` | [EndpointIpAddressType](shapes-3.md#endpointipaddresstype) | no |  | The IP address type of the Client VPN endpoint. Possible values are `ipv4` for IPv4 addressing only, `ipv6` for IPv6 addressing only, or `dual-stack`for both IPv4 and IPv6 addressing. |
| `TrafficIpAddressType` | [TrafficIpAddressType](shapes-12.md#trafficipaddresstype) | no |  | The IP address type of the Client VPN endpoint. Possible values are either `ipv4` for IPv4 addressing only, `ipv6` for IPv6 addressing only, or `dual-stack` for both IPv4 and IPv6 addressing. |
| `TransitGatewayConfiguration` | [TransitGatewayConfigurationDescribeEndpointStructure](shapes-12.md#transitgatewayconfigurationdescribeendpointstructure) | no |  | The Transit Gateway configuration for the Client VPN endpoint. |
| `DevicePostureOptions` | [DevicePostureResponseOptions](shapes-2.md#devicepostureresponseoptions) | no |  | The device trust providers configured for the Client VPN endpoint, if applicable. |

### FailoverAvailabilityZone

- Kind: structure
- Describes an Availability Zone by both its name and ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The name of the Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |

### FailoverReadiness

- Kind: enum

| Value | Description |
|---|---|
| `ready` |  |
| `not-ready` |  |
| `insufficient-data` |  |

### InstanceBlockDeviceMapping

- Kind: structure
- Describes a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no |  | The device name. |
| `Ebs` | [EbsInstanceBlockDevice](shapes-8.md#ebsinstanceblockdevice) | no |  | Parameters used to automatically set up EBS volumes when the instance is launched. |

### InstanceEventWindow

- Kind: structure
- The event window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceEventWindowId` | string | no |  | The ID of the event window. |
| `TimeRanges` | list<[InstanceEventWindowTimeRange](shapes-15.md#instanceeventwindowtimerange)> | no |  | One or more time ranges defined for the event window. |
| `Name` | string | no |  | The name of the event window. |
| `CronExpression` | string | no |  | The cron expression defined for the event window. |
| `AssociationTarget` | [InstanceEventWindowAssociationTarget](shapes-11.md#instanceeventwindowassociationtarget) | no |  | One or more targets associated with the event window. |
| `State` | [InstanceEventWindowState](shapes-4.md#instanceeventwindowstate) | no |  | The current state of the event window. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The instance tags associated with the event window. |

### InstanceEventWindowTimeRange

- Kind: structure
- The start day and time and the end day and time of the time range, in UTC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartWeekDay` | [WeekDay](shapes-15.md#weekday) | no |  | The day on which the time range begins. |
| `StartHour` | integer | no | range 0..23 | The hour when the time range begins. |
| `EndWeekDay` | [WeekDay](shapes-15.md#weekday) | no |  | The day on which the time range ends. |
| `EndHour` | integer | no | range 0..23 | The hour when the time range ends. |

### InstanceEventWindowTimeRangeRequest

- Kind: structure
- The start day and time and the end day and time of the time range, in UTC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartWeekDay` | [WeekDay](shapes-15.md#weekday) | no |  | The day on which the time range begins. |
| `StartHour` | integer | no | range 0..23 | The hour when the time range begins. |
| `EndWeekDay` | [WeekDay](shapes-15.md#weekday) | no |  | The day on which the time range ends. |
| `EndHour` | integer | no | range 0..23 | The hour when the time range ends. |

### InterruptibleCapacityAllocation

- Kind: structure
- Represents the allocation of capacity from a source reservation to an interruptible reservation, tracking current and target instance counts for allocation management.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no |  | The current number of instances allocated to the interruptible reservation. |
| `TargetInstanceCount` | integer | no |  | After your modify request, the requested number of instances allocated to interruptible reservation. |
| `Status` | [InterruptibleCapacityReservationAllocationStatus](shapes-6.md#interruptiblecapacityreservationallocationstatus) | no |  | The current status of the allocation (updating during reclamation, active when complete). |
| `InterruptibleCapacityReservationId` | string | no |  | The ID of the interruptible Capacity Reservation created from the allocation. |
| `InterruptionType` | [InterruptionType](shapes-6.md#interruptiontype) | no |  | The type of interruption policy applied to the interruptible reservation. |
| `ZeroSizePreference` | [ZeroSizePreference](shapes-15.md#zerosizepreference) | no |  | Specifies how Amazon EC2 handles the interruptible Capacity Reservation when you reduce its allocation to zero instances. A value of `retain` keeps the interruptible Capacity Reservation active at zero capacity so that you can allocate instances to it again later. A value of `default` cancels the interruptible Capacity Reservation and returns the capacity to your source Capacity Reservation. |

### MaxRulesUpdate

- Kind: structure
- Describes the status and requested value of an update to the maximum number of inbound or outbound rules (`MaxRules`) for a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | The requested `MaxRules` value. This value isn't present if the update removes `MaxRules` from the security group, or if you set `MaxRules` when you created the security group. |
| `Status` | [MaxRulesUpdateStatusCode](shapes-15.md#maxrulesupdatestatuscode) | no |  | The status of the update can be one of the following:<br>- `modify-in-progress`: The update is in progress.<br>- `modify-complete`: The update succeeded.<br>- `modify-failed`: The update failed. For the reason, see `message`. |
| `Message` | string | no |  | The reason that the update failed. This value is present only if the status is `modify-failed`. |

### MaxRulesUpdateStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `modify-in-progress` |  |
| `modify-complete` |  |
| `modify-failed` |  |

### ModifyTransitGatewayOptions

- Kind: structure
- The transit gateway options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddTransitGatewayCidrBlocks` | list<string> | no |  | Adds IPv4 or IPv6 CIDR blocks for the transit gateway. Must be a size /24 CIDR block or larger for IPv4, or a size /64 CIDR block or larger for IPv6. |
| `RemoveTransitGatewayCidrBlocks` | list<string> | no |  | Removes CIDR blocks for the transit gateway. |
| `VpnEcmpSupport` | [VpnEcmpSupportValue](shapes-15.md#vpnecmpsupportvalue) | no |  | Enable or disable Equal Cost Multipath Protocol support. |
| `DnsSupport` | [DnsSupportValue](shapes-2.md#dnssupportvalue) | no |  | Enable or disable DNS support. |
| `SecurityGroupReferencingSupport` | [SecurityGroupReferencingSupportValue](shapes-10.md#securitygroupreferencingsupportvalue) | no |  | Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group management.<br>This option is disabled by default.<br>For more information about security group referencing, see [Security group referencing](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html#vpc-attachment-security) in the Amazon Web Services Transit Gateways Guide. |
| `AutoAcceptSharedAttachments` | [AutoAcceptSharedAttachmentsValue](shapes-1.md#autoacceptsharedattachmentsvalue) | no |  | Enable or disable automatic acceptance of attachment requests. |
| `DefaultRouteTableAssociation` | [DefaultRouteTableAssociationValue](shapes-2.md#defaultroutetableassociationvalue) | no |  | Enable or disable automatic association with the default association route table. |
| `AssociationDefaultRouteTableId` | string | no |  | The ID of the default association route table. |
| `DefaultRouteTablePropagation` | [DefaultRouteTablePropagationValue](shapes-2.md#defaultroutetablepropagationvalue) | no |  | Indicates whether resource attachments automatically propagate routes to the default propagation route table. Enabled by default. If `defaultRouteTablePropagation` is set to `enable`, Amazon Web Services Transit Gateway will create the default transit gateway route table. |
| `PropagationDefaultRouteTableId` | string | no |  | The ID of the default propagation route table. |
| `AmazonSideAsn` | long | no |  | A private Autonomous System Number (ASN) for the Amazon side of a BGP session. The range is 64512 to 65534 for 16-bit ASNs and 4200000000 to 4294967294 for 32-bit ASNs.<br>The modify ASN operation is not allowed on a transit gateway if it has the following attachments:<br>- Dynamic VPN<br>- Static VPN<br>- Direct Connect Gateway<br>- Connect<br>- VPN Concentrator<br>- Client VPN<br>You must first delete all transit gateway attachments configured prior to modifying the ASN on the transit gateway. |
| `EncryptionSupport` | [EncryptionSupportOptionValue](shapes-3.md#encryptionsupportoptionvalue) | no |  | Enable or disable encryption support for VPC Encryption Control. |

### ModifyVpnTunnelOptionsSpecification

- Kind: structure
- The Amazon Web Services Site-to-Site VPN tunnel options to modify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TunnelInsideCidr` | string | no |  | The range of inside IPv4 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN connections that use the same virtual private gateway.<br>Constraints: A size /30 CIDR block from the `169.254.0.0/16` range. The following CIDR blocks are reserved and cannot be used:<br>- `169.254.0.0/30`<br>- `169.254.1.0/30`<br>- `169.254.2.0/30`<br>- `169.254.3.0/30`<br>- `169.254.4.0/30`<br>- `169.254.5.0/30`<br>- `169.254.169.252/30` |
| `TunnelInsideIpv6Cidr` | string | no |  | The range of inside IPv6 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN connections that use the same transit gateway.<br>Constraints: A size /126 CIDR block from the local `fd00::/8` range. |
| `PreSharedKey` | string | no | sensitive | The pre-shared key (PSK) to establish initial authentication between the virtual private gateway and the customer gateway.<br>Constraints: Allowed characters are alphanumeric characters, periods (.), and underscores (\_). Must be between 8 and 64 characters in length and cannot start with zero (0). |
| `Phase1LifetimeSeconds` | integer | no |  | The lifetime for phase 1 of the IKE negotiation, in seconds.<br>Constraints: A value between 900 and 28,800.<br>Default: `28800` |
| `Phase2LifetimeSeconds` | integer | no |  | The lifetime for phase 2 of the IKE negotiation, in seconds.<br>Constraints: A value between 900 and 3,600. The value must be less than the value for `Phase1LifetimeSeconds`.<br>Default: `3600` |
| `RekeyMarginTimeSeconds` | integer | no |  | The margin time, in seconds, before the phase 2 lifetime expires, during which the Amazon Web Services side of the VPN connection performs an IKE rekey. The exact time of the rekey is randomly selected based on the value for `RekeyFuzzPercentage`.<br>Constraints: A value between 60 and half of `Phase2LifetimeSeconds`.<br>Default: `270` |
| `RekeyFuzzPercentage` | integer | no |  | The percentage of the rekey window (determined by `RekeyMarginTimeSeconds`) during which the rekey time is randomly selected.<br>Constraints: A value between 0 and 100.<br>Default: `100` |
| `ReplayWindowSize` | integer | no |  | The number of packets in an IKE replay window.<br>Constraints: A value between 64 and 2048.<br>Default: `1024` |
| `DPDTimeoutSeconds` | integer | no |  | The number of seconds after which a DPD timeout occurs. A DPD timeout of 40 seconds means that the VPN endpoint will consider the peer dead 30 seconds after the first failed keep-alive.<br>Constraints: A value greater than or equal to 30.<br>Default: `40` |
| `DPDTimeoutAction` | string | no |  | The action to take after DPD timeout occurs. Specify `restart` to restart the IKE initiation. Specify `clear` to end the IKE session.<br>Valid Values: `clear` \| `none` \| `restart`<br>Default: `clear` |
| `Phase1EncryptionAlgorithms` | list<[Phase1EncryptionAlgorithmsRequestListValue](shapes-8.md#phase1encryptionalgorithmsrequestlistvalue)> | no |  | One or more encryption algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations.<br>Valid values: `AES128` \| `AES256` \| `AES128-GCM-16` \| `AES256-GCM-16` |
| `Phase2EncryptionAlgorithms` | list<[Phase2EncryptionAlgorithmsRequestListValue](shapes-8.md#phase2encryptionalgorithmsrequestlistvalue)> | no |  | One or more encryption algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations.<br>Valid values: `AES128` \| `AES256` \| `AES128-GCM-16` \| `AES256-GCM-16` |
| `Phase1IntegrityAlgorithms` | list<[Phase1IntegrityAlgorithmsRequestListValue](shapes-8.md#phase1integrityalgorithmsrequestlistvalue)> | no |  | One or more integrity algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations.<br>Valid values: `SHA1` \| `SHA2-256` \| `SHA2-384` \| `SHA2-512` |
| `Phase2IntegrityAlgorithms` | list<[Phase2IntegrityAlgorithmsRequestListValue](shapes-8.md#phase2integrityalgorithmsrequestlistvalue)> | no |  | One or more integrity algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations.<br>Valid values: `SHA1` \| `SHA2-256` \| `SHA2-384` \| `SHA2-512` |
| `Phase1DHGroupNumbers` | list<[Phase1DHGroupNumbersRequestListValue](shapes-8.md#phase1dhgroupnumbersrequestlistvalue)> | no |  | One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 1 IKE negotiations.<br>Valid values: `2` \| `14` \| `15` \| `16` \| `17` \| `18` \| `19` \| `20` \| `21` \| `22` \| `23` \| `24` \| `35` |
| `Phase2DHGroupNumbers` | list<[Phase2DHGroupNumbersRequestListValue](shapes-8.md#phase2dhgroupnumbersrequestlistvalue)> | no |  | One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 2 IKE negotiations.<br>Valid values: `2` \| `5` \| `14` \| `15` \| `16` \| `17` \| `18` \| `19` \| `20` \| `21` \| `22` \| `23` \| `24` \| `35` \| `36` \| `37` |
| `IKEVersions` | list<[IKEVersionsRequestListValue](shapes-4.md#ikeversionsrequestlistvalue)> | no |  | The IKE versions that are permitted for the VPN tunnel.<br>Valid values: `ikev1` \| `ikev2` |
| `StartupAction` | string | no |  | The action to take when the establishing the tunnel for the VPN connection. By default, your customer gateway device must initiate the IKE negotiation and bring up the tunnel. Specify `start` for Amazon Web Services to initiate the IKE negotiation.<br>Valid Values: `add` \| `start`<br>Default: `add` |
| `LogOptions` | [VpnTunnelLogOptionsSpecification](shapes-15.md#vpntunnellogoptionsspecification) | no |  | Options for logging VPN tunnel activity. |
| `EnableTunnelLifecycleControl` | boolean | no |  | Turn on or off tunnel endpoint lifecycle control feature. |
| `Phase1AdditionalKeyExchanges` | list<[VpnAdditionalKeyExchangeRequest](shapes-15.md#vpnadditionalkeyexchangerequest)> | no |  | One or more additional key exchange rounds that are permitted for the VPN tunnel for phase 1 IKE negotiations. Additional key exchanges occur after the initial Diffie-Hellman exchange. Each round must have a unique round number.<br>Additional key exchanges are supported only with IKEv2. You can't specify a `required` round if `IKEVersions` contains only `ikev1`. |
| `Phase2AdditionalKeyExchanges` | list<[VpnAdditionalKeyExchangeRequest](shapes-15.md#vpnadditionalkeyexchangerequest)> | no |  | One or more additional key exchange rounds that are permitted for the VPN tunnel for phase 2 IKE negotiations. Additional key exchanges occur after the initial Diffie-Hellman exchange. Each round must have a unique round number.<br>Additional key exchanges are supported only with IKEv2. You can't specify a `required` round if `IKEVersions` contains only `ikev1`. |

### MultiAvailabilityZoneStatusDetails

- Kind: structure
- The status information related to a Multi-Availability Zone volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationDataState` | [ReplicationDataState](shapes-15.md#replicationdatastate) | no |  | The state of data replication between the active and standby replicas of the volume.<br>Valid values:<br>- `in-sync`: The standby replica maintains the same data as the active replica.<br>- `catching-up`: Replication has resumed and is catching up on data that was written to the active replica while the volume was out-of-sync.<br>- `out-of-sync`: Replication has stopped and the volume was out-of-sync.<br>- `insufficient-data`: There is not enough data to determine the replication data state. |
| `FailoverReadiness` | [FailoverReadiness](shapes-15.md#failoverreadiness) | no |  | The readiness of the volume to fail over to its standby Availability Zone. Failover readiness reflects both the health of the standby Availability Zone infrastructure and the data replication state. This value is based on the most recent metric view and might not reflect the real-time state. If you need to fail over, call `FailoverVolumes`, which performs a real-time readiness check.<br>Valid values:<br>- `ready`: The volume can fail over to its standby Availability Zone.<br>- `not-ready`: The volume cannot fail over at this time.<br>- `insufficient-data`: There is not enough data to determine failover readiness. |
| `CatchupProgress` | integer | no | range 0..100 | When `replicationDataState` is `catching-up`, the data that was written to the active replica while the volume was out-of-sync is being replicated to the standby replica. This value is the percentage of that data that has been replicated, from 0 to 100. |
| `CatchupTotalBytes` | long | no |  | When `replicationDataState` is `catching-up`, the total number of bytes that were written to the active replica while the volume was out-of-sync and must be replicated to the standby replica. This value does not change during the catch-up. Use `catchupProgress` to monitor how much has been replicated. |

### MultiAvailabilityZoneVolumeConfiguration

- Kind: structure
- The Multi-Availability Zone configuration of a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [MultiAzConfigurationType](shapes-15.md#multiazconfigurationtype) | no |  | The type of Multi-Availability Zone configuration for the volume.<br>Valid values: `multi-az-1`. For this configuration, the volume is synchronously replicated to a standby replica in a second Availability Zone. |
| `StandbyAvailabilityZones` | list<[StandbyVolumeAvailabilityZone](shapes-15.md#standbyvolumeavailabilityzone)> | no |  | The standby Availability Zone of the Multi-Availability Zone volume. |

### MultiAvailabilityZoneVolumeConfigurationModifyRequest

- Kind: structure
- The Multi-Availability Zone configuration to apply when modifying a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [MultiAzConfigurationType](shapes-15.md#multiazconfigurationtype) | no |  | The type of Multi-Availability Zone configuration for the volume. To change the standby Availability Zone, you do not need to specify this parameter, only `StandbyAvailabilityZones`.<br>Valid values: `multi-az-1` |
| `ForceDetachStandby` | boolean | no |  | Specifies whether to force-detach the volume from any instance in the current standby Availability Zone as part of relocating the standby replica. Before EBS can relocate the standby replica, the volume must be detached from the current standby Availability Zone. Set this parameter to `true` to have EBS detach it for you instead of detaching it yourself first. If the volume is attached and you do not set this parameter, the request fails. Setting it to `true` is highly recommended when the standby Availability Zone is unavailable, because a normal detach might not complete. |
| `StandbyAvailabilityZones` | list<[StandbyVolumeAvailabilityZoneRequest](shapes-15.md#standbyvolumeavailabilityzonerequest)> | no |  | The Availability Zone to move the standby replica to. You must specify exactly one. |

### MultiAvailabilityZoneVolumeConfigurationRequest

- Kind: structure
- The Multi-Availability Zone configuration to apply to a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [MultiAzConfigurationType](shapes-15.md#multiazconfigurationtype) | no |  | The type of Multi-Availability Zone configuration for the volume.<br>Valid values: `multi-az-1`. For this configuration, the volume is synchronously replicated to a standby replica in a second Availability Zone. |
| `StandbyAvailabilityZones` | list<[StandbyVolumeAvailabilityZoneRequest](shapes-15.md#standbyvolumeavailabilityzonerequest)> | no |  | The standby Availability Zone for the Multi-Availability Zone volume. You must specify exactly one. |

### MultiAzConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `multi-az-1` |  |

### OwnerOrganizationPath

- Kind: structure
- The organization path of the account that owns an AMI, as it was when the AMI was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | The organization path, in the format of the `aws:PrincipalOrgPaths` condition key. The path starts with the organization ID and the root ID, followed by the organizational units (OUs) from the root down to the account's parent, for example `o-123/r-xxx/ou-def/ou-abc/`. |

### ReplicationDataState

- Kind: enum

| Value | Description |
|---|---|
| `in-sync` |  |
| `out-of-sync` |  |
| `catching-up` |  |
| `insufficient-data` |  |

### ReservedInstances

- Kind: structure
- Describes a Reserved Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency of the Reserved Instance. It's specified using ISO 4217 standard currency codes. At this time, the only supported currency is `USD`. |
| `InstanceTenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy of the instance. |
| `OfferingClass` | [OfferingClassType](shapes-8.md#offeringclasstype) | no |  | The offering class of the Reserved Instance. |
| `OfferingType` | [OfferingTypeValues](shapes-8.md#offeringtypevalues) | no |  | The Reserved Instance offering type. |
| `RecurringCharges` | list<[RecurringCharge](shapes-8.md#recurringcharge)> | no |  | The recurring charge tag assigned to the resource. |
| `Scope` | [scope](shapes-15.md#scope) | no |  | The scope of the Reserved Instance. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the resource. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `ReservedInstancesId` | string | no |  | The ID of the Reserved Instance. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type on which the Reserved Instance can be used. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which the Reserved Instance can be used. |
| `Start` | timestamp | no |  | The date and time the Reserved Instance started. |
| `End` | timestamp | no |  | The time when the Reserved Instance expires. |
| `Duration` | long | no |  | The duration of the Reserved Instance, in seconds. |
| `UsagePrice` | float | no |  | The usage price of the Reserved Instance, per hour. |
| `FixedPrice` | float | no |  | The purchase price of the Reserved Instance. |
| `InstanceCount` | integer | no |  | The number of reservations purchased. |
| `ProductDescription` | [RIProductDescription](shapes-8.md#riproductdescription) | no |  | The Reserved Instance product platform description. |
| `State` | [ReservedInstanceState](shapes-9.md#reservedinstancestate) | no |  | The state of the Reserved Instance purchase. |

### ReservedInstancesConfiguration

- Kind: structure
- Describes the configuration settings for the modified Reserved Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone for the modified Reserved Instances. |
| `InstanceCount` | integer | no |  | The number of modified Reserved Instances.<br>Note:<br>This is a required field for a request. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type for the modified Reserved Instances. |
| `Platform` | string | no |  | The network platform of the modified Reserved Instances. |
| `Scope` | [scope](shapes-15.md#scope) | no |  | Whether the Reserved Instance is applied to instances in a Region or instances in a specific Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |

### ReservedInstancesModification

- Kind: structure
- Describes a Reserved Instance modification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | A unique, case-sensitive key supplied by the client to ensure that the request is idempotent. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `CreateDate` | timestamp | no |  | The time when the modification request was created. |
| `EffectiveDate` | timestamp | no |  | The time for the modification to become effective. |
| `ModificationResults` | list<[ReservedInstancesModificationResult](shapes-15.md#reservedinstancesmodificationresult)> | no |  | Contains target configurations along with their corresponding new Reserved Instance IDs. |
| `ReservedInstancesIds` | list<[ReservedInstancesId](shapes-9.md#reservedinstancesid)> | no |  | The IDs of one or more Reserved Instances. |
| `ReservedInstancesModificationId` | string | no |  | A unique ID for the Reserved Instance modification. |
| `Status` | string | no |  | The status of the Reserved Instances modification request. |
| `StatusMessage` | string | no |  | The reason for the status. |
| `UpdateDate` | timestamp | no |  | The time when the modification request was last updated. |

### ReservedInstancesModificationResult

- Kind: structure
- Describes the modification request/s.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesId` | string | no |  | The ID for the Reserved Instances that were created as part of the modification request. This field is only available when the modification is fulfilled. |
| `TargetConfiguration` | [ReservedInstancesConfiguration](shapes-15.md#reservedinstancesconfiguration) | no |  | The target Reserved Instances configurations supplied as part of the modification request. |

### ReservedInstancesOffering

- Kind: structure
- Describes a Reserved Instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency of the Reserved Instance offering you are purchasing. It's specified using ISO 4217 standard currency codes. At this time, the only supported currency is `USD`. |
| `InstanceTenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy of the instance. |
| `Marketplace` | boolean | no |  | Indicates whether the offering is available through the Reserved Instance Marketplace (resale) or Amazon Web Services. If it's a Reserved Instance Marketplace offering, this is `true`. |
| `OfferingClass` | [OfferingClassType](shapes-8.md#offeringclasstype) | no |  | If `convertible` it can be exchanged for Reserved Instances of the same or higher monetary value, with different configurations. If `standard`, it is not possible to perform an exchange. |
| `OfferingType` | [OfferingTypeValues](shapes-8.md#offeringtypevalues) | no |  | The Reserved Instance offering type. |
| `PricingDetails` | list<[PricingDetail](shapes-8.md#pricingdetail)> | no |  | The pricing details of the Reserved Instance offering. |
| `RecurringCharges` | list<[RecurringCharge](shapes-8.md#recurringcharge)> | no |  | The recurring charge tag assigned to the resource. |
| `Scope` | [scope](shapes-15.md#scope) | no |  | Whether the Reserved Instance is applied to instances in a Region or an Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `ReservedInstancesOfferingId` | string | no |  | The ID of the Reserved Instance offering. This is the offering ID used in GetReservedInstancesExchangeQuote to confirm that an exchange can be made. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type on which the Reserved Instance can be used. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which the Reserved Instance can be used. |
| `Duration` | long | no |  | The duration of the Reserved Instance, in seconds. |
| `UsagePrice` | float | no |  | The usage price of the Reserved Instance, per hour. |
| `FixedPrice` | float | no |  | The purchase price of the Reserved Instance. |
| `ProductDescription` | [RIProductDescription](shapes-8.md#riproductdescription) | no |  | The Reserved Instance product platform description. |

### SecurityGroupAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `maxRules` |  |

### StandbyVolumeAvailabilityZone

- Kind: structure
- A standby Availability Zone of a Multi-Availability Zone volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The name of the standby Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the standby Availability Zone. |

### StandbyVolumeAvailabilityZoneRequest

- Kind: structure
- A standby Availability Zone for a Multi-Availability Zone volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The name of the standby Availability Zone. For example, `us-east-1a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `AvailabilityZoneId` | string | no |  | The ID of the standby Availability Zone. For example, `use1-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |

### TransitGateway

- Kind: structure
- Describes a transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `TransitGatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the transit gateway. |
| `State` | [TransitGatewayState](shapes-13.md#transitgatewaystate) | no |  | The state of the transit gateway. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway. |
| `Description` | string | no |  | The description of the transit gateway. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `Options` | [TransitGatewayOptions](shapes-15.md#transitgatewayoptions) | no |  | The transit gateway options. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the transit gateway. |

### TransitGatewayOptions

- Kind: structure
- Describes the options for a transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonSideAsn` | long | no |  | A private Autonomous System Number (ASN) for the Amazon side of a BGP session. The range is 64512 to 65534 for 16-bit ASNs and 4200000000 to 4294967294 for 32-bit ASNs. |
| `TransitGatewayCidrBlocks` | list<string> | no |  | The transit gateway CIDR blocks. |
| `AutoAcceptSharedAttachments` | [AutoAcceptSharedAttachmentsValue](shapes-1.md#autoacceptsharedattachmentsvalue) | no |  | Indicates whether attachment requests are automatically accepted. |
| `DefaultRouteTableAssociation` | [DefaultRouteTableAssociationValue](shapes-2.md#defaultroutetableassociationvalue) | no |  | Indicates whether resource attachments are automatically associated with the default association route table. Enabled by default. Either `defaultRouteTableAssociation` or `defaultRouteTablePropagation` must be set to `enable` for Amazon Web Services Transit Gateway to create the default transit gateway route table. |
| `AssociationDefaultRouteTableId` | string | no |  | The ID of the default association route table. |
| `DefaultRouteTablePropagation` | [DefaultRouteTablePropagationValue](shapes-2.md#defaultroutetablepropagationvalue) | no |  | Indicates whether resource attachments automatically propagate routes to the default propagation route table. Enabled by default. If `defaultRouteTablePropagation` is set to `enable`, Amazon Web Services Transit Gateway creates the default transit gateway route table. |
| `PropagationDefaultRouteTableId` | string | no |  | The ID of the default propagation route table. |
| `VpnEcmpSupport` | [VpnEcmpSupportValue](shapes-15.md#vpnecmpsupportvalue) | no |  | Indicates whether Equal Cost Multipath Protocol support is enabled. |
| `DnsSupport` | [DnsSupportValue](shapes-2.md#dnssupportvalue) | no |  | Indicates whether DNS support is enabled. |
| `SecurityGroupReferencingSupport` | [SecurityGroupReferencingSupportValue](shapes-10.md#securitygroupreferencingsupportvalue) | no |  | Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group management.<br>This option is disabled by default. |
| `MulticastSupport` | [MulticastSupportValue](shapes-7.md#multicastsupportvalue) | no |  | Indicates whether multicast is enabled on the transit gateway |
| `EncryptionSupport` | [EncryptionSupport](shapes-3.md#encryptionsupport) | no |  | Defines if the Transit Gateway supports VPC Encryption Control. |

### TransitGatewayRequestOptions

- Kind: structure
- Describes the options for a transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonSideAsn` | long | no |  | A private Autonomous System Number (ASN) for the Amazon side of a BGP session. The range is 64512 to 65534 for 16-bit ASNs and 4200000000 to 4294967294 for 32-bit ASNs. The default is `64512`. |
| `AutoAcceptSharedAttachments` | [AutoAcceptSharedAttachmentsValue](shapes-1.md#autoacceptsharedattachmentsvalue) | no |  | Enable or disable automatic acceptance of attachment requests. Disabled by default. |
| `DefaultRouteTableAssociation` | [DefaultRouteTableAssociationValue](shapes-2.md#defaultroutetableassociationvalue) | no |  | Enable or disable automatic association with the default association route table. Enabled by default. |
| `DefaultRouteTablePropagation` | [DefaultRouteTablePropagationValue](shapes-2.md#defaultroutetablepropagationvalue) | no |  | Enable or disable automatic propagation of routes to the default propagation route table. Enabled by default. |
| `VpnEcmpSupport` | [VpnEcmpSupportValue](shapes-15.md#vpnecmpsupportvalue) | no |  | Enable or disable Equal Cost Multipath Protocol support. Enabled by default. |
| `DnsSupport` | [DnsSupportValue](shapes-2.md#dnssupportvalue) | no |  | Enable or disable DNS support. Enabled by default. |
| `SecurityGroupReferencingSupport` | [SecurityGroupReferencingSupportValue](shapes-10.md#securitygroupreferencingsupportvalue) | no |  | Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group management.<br>This option is disabled by default.<br>For more information about security group referencing, see [Security group referencing](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html#vpc-attachment-security) in the Amazon Web Services Transit Gateways Guide. |
| `MulticastSupport` | [MulticastSupportValue](shapes-7.md#multicastsupportvalue) | no |  | Indicates whether multicast is enabled on the transit gateway |
| `TransitGatewayCidrBlocks` | list<string> | no |  | One or more IPv4 or IPv6 CIDR blocks for the transit gateway. Must be a size /24 CIDR block or larger for IPv4, or a size /64 CIDR block or larger for IPv6. |

### TrimOnAttach

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### TrimState

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### TunnelOption

- Kind: structure
- The VPN tunnel options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutsideIpAddress` | string | no |  | The external IP address of the VPN tunnel. |
| `TunnelInsideCidr` | string | no |  | The range of inside IPv4 addresses for the tunnel. |
| `TunnelInsideIpv6Cidr` | string | no |  | The range of inside IPv6 addresses for the tunnel. |
| `PreSharedKey` | string | no | sensitive | The pre-shared key (PSK) to establish initial authentication between the virtual private gateway and the customer gateway. |
| `Phase1LifetimeSeconds` | integer | no |  | The lifetime for phase 1 of the IKE negotiation, in seconds. |
| `Phase2LifetimeSeconds` | integer | no |  | The lifetime for phase 2 of the IKE negotiation, in seconds. |
| `RekeyMarginTimeSeconds` | integer | no |  | The margin time, in seconds, before the phase 2 lifetime expires, during which the Amazon Web Services side of the VPN connection performs an IKE rekey. |
| `RekeyFuzzPercentage` | integer | no |  | The percentage of the rekey window determined by `RekeyMarginTimeSeconds` during which the rekey time is randomly selected. |
| `ReplayWindowSize` | integer | no |  | The number of packets in an IKE replay window. |
| `DpdTimeoutSeconds` | integer | no |  | The number of seconds after which a DPD timeout occurs. |
| `DpdTimeoutAction` | string | no |  | The action to take after a DPD timeout occurs. |
| `Phase1EncryptionAlgorithms` | list<[Phase1EncryptionAlgorithmsListValue](shapes-8.md#phase1encryptionalgorithmslistvalue)> | no |  | The permitted encryption algorithms for the VPN tunnel for phase 1 IKE negotiations. |
| `Phase2EncryptionAlgorithms` | list<[Phase2EncryptionAlgorithmsListValue](shapes-8.md#phase2encryptionalgorithmslistvalue)> | no |  | The permitted encryption algorithms for the VPN tunnel for phase 2 IKE negotiations. |
| `Phase1IntegrityAlgorithms` | list<[Phase1IntegrityAlgorithmsListValue](shapes-8.md#phase1integrityalgorithmslistvalue)> | no |  | The permitted integrity algorithms for the VPN tunnel for phase 1 IKE negotiations. |
| `Phase2IntegrityAlgorithms` | list<[Phase2IntegrityAlgorithmsListValue](shapes-8.md#phase2integrityalgorithmslistvalue)> | no |  | The permitted integrity algorithms for the VPN tunnel for phase 2 IKE negotiations. |
| `Phase1DHGroupNumbers` | list<[Phase1DHGroupNumbersListValue](shapes-8.md#phase1dhgroupnumberslistvalue)> | no |  | The permitted Diffie-Hellman group numbers for the VPN tunnel for phase 1 IKE negotiations. |
| `Phase2DHGroupNumbers` | list<[Phase2DHGroupNumbersListValue](shapes-8.md#phase2dhgroupnumberslistvalue)> | no |  | The permitted Diffie-Hellman group numbers for the VPN tunnel for phase 2 IKE negotiations. |
| `IkeVersions` | list<[IKEVersionsListValue](shapes-4.md#ikeversionslistvalue)> | no |  | The IKE versions that are permitted for the VPN tunnel. |
| `StartupAction` | string | no |  | The action to take when the establishing the VPN tunnels for a VPN connection. |
| `LogOptions` | [VpnTunnelLogOptions](shapes-15.md#vpntunnellogoptions) | no |  | Options for logging VPN tunnel activity. |
| `EnableTunnelLifecycleControl` | boolean | no |  | Status of tunnel endpoint lifecycle control feature. |
| `Phase1AdditionalKeyExchanges` | list<[VpnAdditionalKeyExchange](shapes-15.md#vpnadditionalkeyexchange)> | no |  | The permitted additional key exchange rounds for the VPN tunnel for phase 1 IKE negotiations. |
| `Phase2AdditionalKeyExchanges` | list<[VpnAdditionalKeyExchange](shapes-15.md#vpnadditionalkeyexchange)> | no |  | The permitted additional key exchange rounds for the VPN tunnel for phase 2 IKE negotiations. |

### VolumeFailoverInfo

- Kind: structure
- Describes a single volume that was failed over, including its active and standby Availability Zones before and after the failover.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | no |  | The ID of the volume. |
| `SourceActiveAvailabilityZone` | string | no |  | The name of the Availability Zone that was active before the failover. |
| `SourceActiveAvailabilityZoneId` | string | no |  | The ID of the Availability Zone that was active before the failover. |
| `SourceStandbyAvailabilityZones` | list<[FailoverAvailabilityZone](shapes-15.md#failoveravailabilityzone)> | no |  | The Availability Zone that was standby before the failover. Each entry includes the Availability Zone name and ID. |
| `TargetActiveAvailabilityZone` | string | no |  | The name of the Availability Zone that will become active after the failover. |
| `TargetActiveAvailabilityZoneId` | string | no |  | The ID of the Availability Zone that will become active after the failover. |
| `TargetStandbyAvailabilityZones` | list<[FailoverAvailabilityZone](shapes-15.md#failoveravailabilityzone)> | no |  | The Availability Zone that will become standby after the failover. Each entry includes the Availability Zone name and ID. |

### VolumeModification

- Kind: structure
- Describes the modification status of an EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | no |  | The ID of the volume. |
| `ModificationState` | [VolumeModificationState](shapes-14.md#volumemodificationstate) | no |  | The current modification state. |
| `StatusMessage` | string | no |  | A status message about the modification progress or failure. |
| `TargetSize` | integer | no |  | The target size of the volume, in GiB. |
| `TargetIops` | integer | no |  | The target IOPS rate of the volume. |
| `TargetVolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The target EBS volume type of the volume. |
| `TargetThroughput` | integer | no |  | The target throughput of the volume, in MiB/s. |
| `TargetMultiAttachEnabled` | boolean | no |  | The target setting for Amazon EBS Multi-Attach. |
| `OriginalSize` | integer | no |  | The original size of the volume, in GiB. |
| `OriginalIops` | integer | no |  | The original IOPS rate of the volume. |
| `OriginalVolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The original EBS volume type of the volume. |
| `OriginalThroughput` | integer | no |  | The original throughput of the volume, in MiB/s. |
| `OriginalMultiAttachEnabled` | boolean | no |  | The original setting for Amazon EBS Multi-Attach. |
| `Progress` | long | no |  | The modification progress, from 0 to 100 percent complete. |
| `StartTime` | timestamp | no |  | The modification start time. |
| `EndTime` | timestamp | no |  | The modification completion or failure time. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the resource. |
| `OriginalMultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | The Multi-Availability Zone configuration of the volume before the modification. |
| `TargetMultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | The Multi-Availability Zone configuration that the volume is being modified to. |
| `TargetTrimOnAttach` | [TrimOnAttach](shapes-15.md#trimonattach) | no |  | The `TrimOnAttach` setting that the volume is being modified to. |
| `OriginalTrimOnAttach` | [TrimOnAttach](shapes-15.md#trimonattach) | no |  | The `TrimOnAttach` setting of the volume before the modification. |

### VolumePlacement

- Kind: structure
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | Reserved for future use. |
| `PartitionNumber` | integer | no |  | Reserved for future use. |

### VolumePlacementResponse

- Kind: structure
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | Reserved for future use. |
| `PartitionNumber` | integer | no |  | Reserved for future use. |

### VolumeRecycleBinInfo

- Kind: structure
- Information about a volume that is currently in the Recycle Bin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | no |  | The ID of the volume. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. |
| `State` | [VolumeState](shapes-14.md#volumestate) | no |  | The state of the volume. |
| `Size` | integer | no |  | The size of the volume, in GiB. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS) for the volume. |
| `Throughput` | integer | no |  | The throughput that the volume supports, in MiB/s. |
| `OutpostArn` | string | no |  | The ARN of the Outpost on which the volume is stored. For more information, see [Amazon EBS volumes on Outposts](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-outposts.html) in the Amazon EBS User Guide. |
| `AvailabilityZone` | string | no |  | The Availability Zone for the volume. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone for the volume. |
| `SourceVolumeId` | string | no |  | The ID of the source volume. |
| `SnapshotId` | string | no |  | The snapshot from which the volume was created, if applicable. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the volume. |
| `CreateTime` | timestamp | no |  | The time stamp when volume creation was initiated. |
| `RecycleBinEnterTime` | timestamp | no |  | The date and time when the volume entered the Recycle Bin. |
| `RecycleBinExitTime` | timestamp | no |  | The date and time when the volume is to be permanently deleted from the Recycle Bin. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | The Multi-Availability Zone configuration of the volume when it was sent to the Recycle Bin. Returned only for Multi-Availability Zone volumes. |

### Vpc

- Kind: structure
- Describes a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the VPC. |
| `InstanceTenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The allowed tenancy of instances launched into the VPC. |
| `Ipv6CidrBlockAssociationSet` | list<[VpcIpv6CidrBlockAssociation](shapes-15.md#vpcipv6cidrblockassociation)> | no |  | Information about the IPv6 CIDR blocks associated with the VPC. |
| `CidrBlockAssociationSet` | list<[VpcCidrBlockAssociation](shapes-15.md#vpccidrblockassociation)> | no |  | Information about the IPv4 CIDR blocks associated with the VPC. |
| `IsDefault` | boolean | no |  | Indicates whether the VPC is the default VPC. |
| `EncryptionControl` | [VpcEncryptionControl](shapes-15.md#vpcencryptioncontrol) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the VPC. |
| `BlockPublicAccessStates` | [BlockPublicAccessStates](shapes-1.md#blockpublicaccessstates) | no |  | The state of VPC Block Public Access (BPA). |
| `NetworkFirewallAssociations` | list<[NetworkFirewallAssociation](shapes-7.md#networkfirewallassociation)> | no |  | Information about the firewall associations for the VPC. Automated Internet Firewall, a feature of Amazon Virtual Private Cloud (Amazon VPC), inspects traffic between the VPC and its internet gateway or egress-only internet gateway. This list is empty if the VPC doesn't have a firewall. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `State` | [VpcState](shapes-15.md#vpcstate) | no |  | The current state of the VPC. |
| `CidrBlock` | string | no |  | The primary IPv4 CIDR block for the VPC. |
| `DhcpOptionsId` | string | no |  | The ID of the set of DHCP options you've associated with the VPC. |

### VpcAttachment

- Kind: structure
- Describes an attachment between a virtual private gateway and a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no |  | The ID of the VPC. |
| `State` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The current state of the attachment. |

### VpcAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `enableDnsSupport` |  |
| `enableDnsHostnames` |  |
| `enableNetworkAddressUsageMetrics` |  |

### VpcBlockPublicAccessExclusion

- Kind: structure
- A VPC BPA exclusion is a mode that can be applied to a single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExclusionId` | string | no |  | The ID of the exclusion. |
| `InternetGatewayExclusionMode` | [InternetGatewayExclusionMode](shapes-6.md#internetgatewayexclusionmode) | no |  | The exclusion mode for internet gateway traffic.<br>- `allow-bidirectional`: Allow all internet traffic to and from the excluded VPCs and subnets.<br>- `allow-egress`: Allow outbound internet traffic from the excluded VPCs and subnets. Block inbound internet traffic to the excluded VPCs and subnets. Only applies when VPC Block Public Access is set to Bidirectional. |
| `ResourceArn` | string | no | length 1..1283 | The ARN of the exclusion. |
| `State` | [VpcBlockPublicAccessExclusionState](shapes-15.md#vpcblockpublicaccessexclusionstate) | no |  | The state of the exclusion. |
| `Reason` | string | no |  | The reason for the current exclusion state. |
| `CreationTimestamp` | timestamp | no |  | When the exclusion was created. |
| `LastUpdateTimestamp` | timestamp | no |  | When the exclusion was last updated. |
| `DeletionTimestamp` | timestamp | no |  | When the exclusion was deleted. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | `tag` - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |

### VpcBlockPublicAccessExclusionState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `update-in-progress` |  |
| `update-complete` |  |
| `update-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `disable-in-progress` |  |
| `disable-complete` |  |

### VpcBlockPublicAccessExclusionsAllowed

- Kind: enum

| Value | Description |
|---|---|
| `allowed` |  |
| `not-allowed` |  |

### VpcBlockPublicAccessOptions

- Kind: structure
- VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. To learn more about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | no |  | An Amazon Web Services account ID. |
| `AwsRegion` | string | no |  | An Amazon Web Services Region. |
| `State` | [VpcBlockPublicAccessState](shapes-15.md#vpcblockpublicaccessstate) | no |  | The current state of VPC BPA. |
| `InternetGatewayBlockMode` | [InternetGatewayBlockMode](shapes-6.md#internetgatewayblockmode) | no |  | The current mode of VPC BPA.<br>- `off`: VPC BPA is not enabled and traffic is allowed to and from internet gateways and egress-only internet gateways in this Region.<br>- `block-bidirectional`: Block all traffic to and from internet gateways and egress-only internet gateways in this Region (except for excluded VPCs and subnets).<br>- `block-ingress`: Block all internet traffic to the VPCs in this Region (except for VPCs or subnets which are excluded). Only traffic to and from NAT gateways and egress-only internet gateways is allowed because these gateways only allow outbound connections to be established. |
| `Reason` | string | no |  | The reason for the current state. |
| `LastUpdateTimestamp` | timestamp | no |  | The last time the VPC BPA mode was updated. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) | no |  | The entity that manages the state of VPC BPA. Possible values include:<br>- `account` - The state is managed by the account.<br>- `declarative-policy` - The state is managed by a declarative policy and can't be modified by the account. |
| `ExclusionsAllowed` | [VpcBlockPublicAccessExclusionsAllowed](shapes-15.md#vpcblockpublicaccessexclusionsallowed) | no |  | Determines if exclusions are allowed. If you have [enabled VPC BPA at the Organization level](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html#security-vpc-bpa-exclusions-orgs), exclusions may be `not-allowed`. Otherwise, they are `allowed`. |

### VpcBlockPublicAccessState

- Kind: enum

| Value | Description |
|---|---|
| `default-state` |  |
| `update-in-progress` |  |
| `update-complete` |  |

### VpcCidrBlockAssociation

- Kind: structure
- Describes an IPv4 CIDR block associated with a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The association ID for the IPv4 CIDR block. |
| `CidrBlock` | string | no |  | The IPv4 CIDR block. |
| `CidrBlockState` | [VpcCidrBlockState](shapes-15.md#vpccidrblockstate) | no |  | Information about the state of the CIDR block. |

### VpcCidrBlockState

- Kind: structure
- Describes the state of a CIDR block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [VpcCidrBlockStateCode](shapes-15.md#vpccidrblockstatecode) | no |  | The state of the CIDR block. |
| `StatusMessage` | string | no |  | A message about the status of the CIDR block, if applicable. |

### VpcCidrBlockStateCode

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |
| `failing` |  |
| `failed` |  |

### VpcClassicLink

- Kind: structure
- Note:<br>Deprecated.<br>Describes whether a VPC is enabled for ClassicLink.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClassicLinkEnabled` | boolean | no |  | Indicates whether the VPC is enabled for ClassicLink. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the VPC. |
| `VpcId` | string | no |  | The ID of the VPC. |

### VpcEncryptionControl

- Kind: structure
- Describes the configuration and state of VPC encryption controls.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no |  | The ID of the VPC associated with the encryption control configuration. |
| `VpcEncryptionControlId` | string | no |  | The ID of the VPC Encryption Control configuration. |
| `Mode` | [VpcEncryptionControlMode](shapes-15.md#vpcencryptioncontrolmode) | no |  | The encryption mode for the VPC Encryption Control configuration. |
| `State` | [VpcEncryptionControlState](shapes-15.md#vpcencryptioncontrolstate) | no |  | The current state of the VPC Encryption Control configuration. |
| `StateMessage` | string | no |  | A message providing additional information about the encryption control state. |
| `ResourceExclusions` | [VpcEncryptionControlExclusions](shapes-15.md#vpcencryptioncontrolexclusions) | no |  | Information about resource exclusions for the VPC Encryption Control configuration. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the VPC Encryption Control configuration. |

### VpcEncryptionControlConfiguration

- Kind: structure
- Describes the configuration settings for VPC Encryption Control.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [VpcEncryptionControlMode](shapes-15.md#vpcencryptioncontrolmode) | yes |  | The encryption mode for the VPC Encryption Control configuration. |
| `InternetGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude internet gateway traffic from encryption enforcement. |
| `EgressOnlyInternetGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude egress-only internet gateway traffic from encryption enforcement. |
| `NatGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude NAT gateway traffic from encryption enforcement. |
| `VirtualPrivateGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude virtual private gateway traffic from encryption enforcement. |
| `VpcPeeringExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude VPC peering connection traffic from encryption enforcement. |
| `LambdaExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Lambda function traffic from encryption enforcement. |
| `VpcLatticeExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude VPC Lattice traffic from encryption enforcement. |
| `ElasticFileSystemExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Elastic File System traffic from encryption enforcement. |
| `GlobalAcceleratorExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Amazon Web Services Global Accelerator traffic from encryption enforcement. |
| `ApiGatewayV2Exclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Amazon API Gateway V2 traffic from encryption enforcement. |

### VpcEncryptionControlExclusion

- Kind: structure
- Describes an exclusion configuration for VPC Encryption Control.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [VpcEncryptionControlExclusionState](shapes-15.md#vpcencryptioncontrolexclusionstate) | no |  | The current state of the exclusion configuration. |
| `StateMessage` | string | no |  | A message providing additional information about the exclusion state. |

### VpcEncryptionControlExclusionState

- Kind: enum

| Value | Description |
|---|---|
| `enabling` |  |
| `enabled` |  |
| `disabling` |  |
| `disabled` |  |

### VpcEncryptionControlExclusionStateInput

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### VpcEncryptionControlExclusions

- Kind: structure
- Describes the exclusion configurations for various resource types in VPC Encryption Control.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InternetGateway` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for internet gateway traffic. |
| `EgressOnlyInternetGateway` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for egress-only internet gateway traffic. |
| `NatGateway` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for NAT gateway traffic. |
| `VirtualPrivateGateway` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for virtual private gateway traffic. |
| `VpcPeering` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for VPC peering connection traffic. |
| `Lambda` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for Lambda function traffic. |
| `VpcLattice` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for VPC Lattice traffic. |
| `ElasticFileSystem` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for Elastic File System traffic. |
| `GlobalAccelerator` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for Amazon Web Services Global Accelerator traffic. |
| `ApiGatewayV2` | [VpcEncryptionControlExclusion](shapes-15.md#vpcencryptioncontrolexclusion) | no |  | The exclusion configuration for Amazon API Gateway V2 traffic. |

### VpcEncryptionControlMode

- Kind: enum

| Value | Description |
|---|---|
| `monitor` |  |
| `enforce` |  |

### VpcEncryptionControlState

- Kind: enum

| Value | Description |
|---|---|
| `enforce-in-progress` |  |
| `monitor-in-progress` |  |
| `enforce-failed` |  |
| `monitor-failed` |  |
| `deleting` |  |
| `deleted` |  |
| `available` |  |
| `creating` |  |
| `delete-failed` |  |

### VpcEncryptionNonCompliantResource

- Kind: structure
- Describes a resource that is not compliant with VPC encryption requirements.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the non-compliant resource. |
| `Type` | string | no |  | The type of the non-compliant resource. |
| `Description` | string | no |  | A description of the non-compliant resource. |
| `IsExcludable` | boolean | no |  | Indicates whether the resource can be excluded from encryption enforcement. |

### VpcEndpoint

- Kind: structure
- Describes a VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no |  | The ID of the endpoint. |
| `VpcEndpointType` | [VpcEndpointType](shapes-15.md#vpcendpointtype) | no |  | The type of endpoint.<br>For more information about the types of VPC endpoints, see [VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/concepts.html#concepts-vpc-endpoints) in the Amazon Web Services PrivateLink User Guide. |
| `VpcId` | string | no |  | The ID of the VPC to which the endpoint is associated. |
| `ServiceName` | string | no |  | The name of the service to which the endpoint is associated. |
| `State` | [State](shapes-10.md#state) | no |  | The state of the endpoint. |
| `PolicyDocument` | string | no |  | The policy document associated with the endpoint, if applicable. |
| `RouteTableIds` | list<string> | no |  | (Gateway endpoint) The IDs of the route tables associated with the endpoint. |
| `SubnetIds` | list<string> | no |  | (Interface, Gateway Load Balancer endpoints, Resource, ServiceNetwork, and Tunnel endpoints only) The subnets for the endpoint. |
| `Groups` | list<[SecurityGroupIdentifier](shapes-10.md#securitygroupidentifier)> | no |  | (Interface, Resource, ServiceNetwork, and Tunnel endpoints only) Information about the security groups that are associated with the network interface. |
| `IpAddressType` | [IpAddressType](shapes-6.md#ipaddresstype) | no |  | The IP address type for the endpoint. |
| `DnsOptions` | [DnsOptions](shapes-2.md#dnsoptions) | no |  | The DNS options for the endpoint. |
| `PrivateDnsEnabled` | boolean | no |  | (Interface endpoint) Indicates whether the VPC is associated with a private hosted zone. |
| `RequesterManaged` | boolean | no |  | Indicates whether the endpoint is being managed by its service. |
| `NetworkInterfaceIds` | list<string> | no |  | (Interface, Gateway Load Balancer endpoints, Resource, ServiceNetwork, and Tunnel endpoints only) The network interfaces for the endpoint. |
| `DnsEntries` | list<[DnsEntry](shapes-2.md#dnsentry)> | no |  | (Interface endpoint) The DNS entries for the endpoint. |
| `CreationTimestamp` | timestamp | no |  | The date and time that the endpoint was created. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the endpoint. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the endpoint. |
| `LastError` | [LastError](shapes-6.md#lasterror) | no |  | The last error that occurred for endpoint. |
| `Ipv4Prefixes` | list<[SubnetIpPrefixes](shapes-10.md#subnetipprefixes)> | no |  | Array of IPv4 prefixes. |
| `Ipv6Prefixes` | list<[SubnetIpPrefixes](shapes-10.md#subnetipprefixes)> | no |  | Array of IPv6 prefixes. |
| `FailureReason` | string | no |  | Reason for the failure. |
| `ServiceNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the service network. |
| `ResourceConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the resource configuration. |
| `ServiceRegion` | string | no |  | The Region where the service is hosted. |
| `PayerResponsibilities` | list<[PayerResponsibilityEntry](shapes-8.md#payerresponsibilityentry)> | no |  | The payer responsibility settings for the endpoint. |

### VpcEndpointAssociation

- Kind: structure
- Describes the VPC resources, VPC endpoint services, Lattice services, or service networks associated with the VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the VPC endpoint association. |
| `VpcEndpointId` | string | no |  | The ID of the VPC endpoint. |
| `ServiceNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the service network. |
| `ServiceNetworkName` | string | no |  | The name of the service network. |
| `AssociatedResourceAccessibility` | string | no |  | The connectivity status of the resources associated to a VPC endpoint. The resource is accessible if the associated resource configuration is `AVAILABLE`, otherwise the resource is inaccessible. |
| `FailureReason` | string | no |  | A message related to why an VPC endpoint association failed. |
| `FailureCode` | string | no |  | An error code related to why an VPC endpoint association failed. |
| `DnsEntry` | [DnsEntry](shapes-2.md#dnsentry) | no |  | The DNS entry of the VPC endpoint association. |
| `PrivateDnsEntry` | [DnsEntry](shapes-2.md#dnsentry) | no |  | The private DNS entry of the VPC endpoint association. |
| `AssociatedResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the associated resource. |
| `ResourceConfigurationGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the resource configuration group. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags to apply to the VPC endpoint association. |

### VpcEndpointConnection

- Kind: structure
- Describes a VPC endpoint connection to a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceId` | string | no |  | The ID of the service to which the endpoint is connected. |
| `VpcEndpointId` | string | no |  | The ID of the VPC endpoint. |
| `VpcEndpointOwner` | string | no |  | The ID of the Amazon Web Services account that owns the VPC endpoint. |
| `VpcEndpointState` | [State](shapes-10.md#state) | no |  | The state of the VPC endpoint. |
| `CreationTimestamp` | timestamp | no |  | The date and time that the VPC endpoint was created. |
| `DnsEntries` | list<[DnsEntry](shapes-2.md#dnsentry)> | no |  | The DNS entries for the VPC endpoint. |
| `NetworkLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the network load balancers for the service. |
| `GatewayLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Gateway Load Balancers for the service. |
| `IpAddressType` | [IpAddressType](shapes-6.md#ipaddresstype) | no |  | The IP address type for the endpoint. |
| `VpcEndpointConnectionId` | string | no |  | The ID of the VPC endpoint connection. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |
| `VpcEndpointRegion` | string | no |  | The Region of the endpoint. |
| `PayerResponsibilities` | list<[PayerResponsibilityEntry](shapes-8.md#payerresponsibilityentry)> | no |  | The payer responsibility settings for the endpoint. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment, if the connection is for a transit gateway attachment. |
| `TransitGatewayAttachmentOwner` | string | no |  | The ID of the Amazon Web Services account that owns the transit gateway attachment, if the connection is for a transit gateway attachment. |

### VpcEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `Interface` |  |
| `Gateway` |  |
| `GatewayLoadBalancer` |  |
| `Resource` |  |
| `ServiceNetwork` |  |
| `Tunnel` |  |

### VpcIpv6CidrBlockAssociation

- Kind: structure
- Describes an IPv6 CIDR block associated with a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The association ID for the IPv6 CIDR block. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block. |
| `Ipv6CidrBlockState` | [VpcCidrBlockState](shapes-15.md#vpccidrblockstate) | no |  | Information about the state of the CIDR block. |
| `NetworkBorderGroup` | string | no |  | The name of the unique set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP addresses, for example, `us-east-1-wl1-bos-wlz-1`. |
| `Ipv6Pool` | string | no |  | The ID of the IPv6 address pool from which the IPv6 CIDR block is allocated. |
| `Ipv6AddressAttribute` | [Ipv6AddressAttribute](shapes-6.md#ipv6addressattribute) | no |  | Public IPv6 addresses are those advertised on the internet from Amazon Web Services. Private IP addresses are not and cannot be advertised on the internet from Amazon Web Services. |
| `IpSource` | [IpSource](shapes-6.md#ipsource) | no |  | The source that allocated the IP address space. `byoip` or `amazon` indicates public IP address space allocated by Amazon or space that you have allocated with Bring your own IP (BYOIP). `none` indicates private space. |

### VpcPeeringConnection

- Kind: structure
- Describes a VPC peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccepterVpcInfo` | [VpcPeeringConnectionVpcInfo](shapes-15.md#vpcpeeringconnectionvpcinfo) | no |  | Information about the accepter VPC. CIDR block information is only returned when describing an active VPC peering connection. |
| `ExpirationTime` | timestamp | no |  | The time that an unaccepted VPC peering connection will expire. |
| `RequesterVpcInfo` | [VpcPeeringConnectionVpcInfo](shapes-15.md#vpcpeeringconnectionvpcinfo) | no |  | Information about the requester VPC. CIDR block information is only returned when describing an active VPC peering connection. |
| `Status` | [VpcPeeringConnectionStateReason](shapes-15.md#vpcpeeringconnectionstatereason) | no |  | The status of the VPC peering connection. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the resource. |
| `VpcPeeringConnectionId` | string | no |  | The ID of the VPC peering connection. |
| `MultipathResilienceStatus` | [MultipathResilienceStatus](shapes-7.md#multipathresiliencestatus) | no |  | The multipath resilience status of the VPC peering connection. The possible values are:<br>- `enabled` – Both the requester and the accepter allow multipath resilience.<br>- `pending` – Either the requester or the accepter allows multipath resilience, but not both.<br>- `disabled` – Neither the requester nor the accepter allows multipath resilience. |

### VpcPeeringConnectionOptionsDescription

- Kind: structure
- Describes the VPC peering connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowDnsResolutionFromRemoteVpc` | boolean | no |  | Indicates whether a local VPC can resolve public DNS hostnames to private IP addresses when queried from instances in a peer VPC. |
| `AllowEgressFromLocalClassicLinkToRemoteVpc` | boolean | no |  | Deprecated. |
| `AllowEgressFromLocalVpcToRemoteClassicLink` | boolean | no |  | Deprecated. |
| `AllowMultipathResilience` | boolean | no |  | Indicates whether this side of the VPC peering connection allows multipath resilience. |
| `MultipathResilienceMode` | [MultipathResilienceMode](shapes-7.md#multipathresiliencemode) | no |  | The multipath resilience mode for this side of the VPC peering connection. This value is present only when this side allows multipath resilience. |

### VpcPeeringConnectionStateReason

- Kind: structure
- Describes the status of a VPC peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [VpcPeeringConnectionStateReasonCode](shapes-15.md#vpcpeeringconnectionstatereasoncode) | no |  | The status of the VPC peering connection. |
| `Message` | string | no |  | A message that provides more information about the status, if applicable. |

### VpcPeeringConnectionStateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `initiating-request` |  |
| `pending-acceptance` |  |
| `active` |  |
| `deleted` |  |
| `rejected` |  |
| `failed` |  |
| `expired` |  |
| `provisioning` |  |
| `deleting` |  |

### VpcPeeringConnectionVpcInfo

- Kind: structure
- Describes a VPC in a VPC peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no |  | The IPv4 CIDR block for the VPC. |
| `Ipv6CidrBlockSet` | list<[Ipv6CidrBlock](shapes-6.md#ipv6cidrblock)> | no |  | The IPv6 CIDR block for the VPC. |
| `CidrBlockSet` | list<[CidrBlock](shapes-2.md#cidrblock)> | no |  | Information about the IPv4 CIDR blocks for the VPC. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the VPC. |
| `PeeringOptions` | [VpcPeeringConnectionOptionsDescription](shapes-15.md#vpcpeeringconnectionoptionsdescription) | no |  | Information about the VPC peering connection options for the accepter or requester VPC. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `Region` | string | no |  | The Region in which the VPC is located. |

### VpcState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |

### VpcTenancy

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |

### VpnAdditionalKeyExchange

- Kind: structure
- Describes an additional key exchange round that is permitted for the VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalKeyExchangeRound` | integer | no |  | The additional key exchange round number. |
| `KeyExchangeMethods` | list<[AdditionalKeyExchangeMethodsListValue](shapes-1.md#additionalkeyexchangemethodslistvalue)> | no |  | The key exchange method numbers permitted for this round. |
| `Requirement` | [AdditionalKeyExchangeRequirement](shapes-1.md#additionalkeyexchangerequirement) | no |  | Indicates whether this round is mandatory. |

### VpnAdditionalKeyExchangeRequest

- Kind: structure
- Specifies an additional key exchange round for the VPN tunnel, as defined in RFC 9370.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalKeyExchangeRound` | integer | yes | range 1..7 | The additional key exchange round number.<br>Valid range: Minimum value of 1. Maximum value of 7. |
| `KeyExchangeMethods` | list<[AdditionalKeyExchangeMethodsRequestListValue](shapes-1.md#additionalkeyexchangemethodsrequestlistvalue)> | no |  | The key exchange method numbers that are permitted for this round. The method numbers are the IANA IKEv2 key exchange method transform IDs.<br>A `required` round must specify at least one method. An `optional` round can omit this parameter or specify an empty list. If omitted or empty for an optional round, the round is disabled.<br>IKEv2 requires that the initial Diffie-Hellman exchange and each required round use a different key exchange method. The permitted methods must allow a distinct method to be selected for each of them.<br>Valid values: `2` \| `5` \| `14` \| `15` \| `16` \| `17` \| `18` \| `19` \| `20` \| `21` \| `22` \| `23` \| `24` \| `35` \| `36` \| `37` |
| `Requirement` | [AdditionalKeyExchangeRequirement](shapes-1.md#additionalkeyexchangerequirement) | no |  | Indicates whether this round is mandatory. If `required`, the tunnel isn't established unless the customer gateway device negotiates this round. If `optional`, the round is negotiated only if the customer gateway device supports it.<br>Valid values: `required` \| `optional`<br>Default: `required` |

### VpnConcentrator

- Kind: structure
- Describes a VPN concentrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConcentratorId` | string | no |  | The ID of the VPN concentrator. |
| `State` | string | no |  | The current state of the VPN concentrator. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway associated with the VPN concentrator. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment for the VPN concentrator. |
| `Type` | string | no |  | The type of VPN concentrator. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the VPN concentrator. |

### VpnConcentratorType

- Kind: enum

| Value | Description |
|---|---|
| `ipsec.1` |  |

### VpnConnection

- Kind: structure
- Describes a VPN connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | string | no |  | The category of the VPN connection. A value of `VPN` indicates an Amazon Web Services VPN connection. A value of `VPN-Classic` indicates an Amazon Web Services Classic VPN connection. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway associated with the VPN connection. |
| `VpnConcentratorId` | string | no |  | The ID of the VPN concentrator associated with the VPN connection. |
| `CoreNetworkArn` | string | no |  | The ARN of the core network. |
| `CoreNetworkAttachmentArn` | string | no |  | The ARN of the core network attachment. |
| `GatewayAssociationState` | [GatewayAssociationState](shapes-3.md#gatewayassociationstate) | no |  | The current state of the gateway association. |
| `Options` | [VpnConnectionOptions](shapes-15.md#vpnconnectionoptions) | no |  | The VPN connection options. |
| `Routes` | list<[VpnStaticRoute](shapes-15.md#vpnstaticroute)> | no |  | The static routes associated with the VPN connection. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the VPN connection. |
| `VgwTelemetry` | list<[VgwTelemetry](shapes-13.md#vgwtelemetry)> | no |  | Information about the VPN tunnel. |
| `PreSharedKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the Secrets Manager secret storing the pre-shared key(s) for the VPN connection. |
| `VpnConnectionId` | string | no |  | The ID of the VPN connection. |
| `State` | [VpnState](shapes-15.md#vpnstate) | no |  | The current state of the VPN connection. |
| `CustomerGatewayConfiguration` | string | no | sensitive | The configuration information for the VPN connection's customer gateway (in the native XML format). This element is always present in the CreateVpnConnection response; however, it's present in the DescribeVpnConnections response only if the VPN connection is in the `pending` or `available` state. |
| `Type` | [GatewayType](shapes-3.md#gatewaytype) | no |  | The type of VPN connection. |
| `CustomerGatewayId` | string | no |  | The ID of the customer gateway at your end of the VPN connection. |
| `VpnGatewayId` | string | no |  | The ID of the virtual private gateway at the Amazon Web Services side of the VPN connection. |

### VpnConnectionDeviceType

- Kind: structure
- List of customer gateway devices that have a sample configuration file available for use. You can also see the list of device types with sample configuration files available under [Your customer gateway device](https://docs.aws.amazon.com/vpn/latest/s2svpn/your-cgw.html) in the Amazon Web Services Site-to-Site VPN User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionDeviceTypeId` | string | no |  | Customer gateway device identifier. |
| `Vendor` | string | no |  | Customer gateway device vendor. |
| `Platform` | string | no |  | Customer gateway device platform. |
| `Software` | string | no |  | Customer gateway device software version. |

### VpnConnectionOptions

- Kind: structure
- Describes VPN connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableAcceleration` | boolean | no |  | Indicates whether acceleration is enabled for the VPN connection. |
| `StaticRoutesOnly` | boolean | no |  | Indicates whether the VPN connection uses static routes only. Static routes must be used for devices that don't support BGP. |
| `LocalIpv4NetworkCidr` | string | no |  | The IPv4 CIDR on the customer gateway (on-premises) side of the VPN connection. |
| `RemoteIpv4NetworkCidr` | string | no |  | The IPv4 CIDR on the Amazon Web Services side of the VPN connection. |
| `LocalIpv6NetworkCidr` | string | no |  | The IPv6 CIDR on the customer gateway (on-premises) side of the VPN connection. |
| `RemoteIpv6NetworkCidr` | string | no |  | The IPv6 CIDR on the Amazon Web Services side of the VPN connection. |
| `OutsideIpAddressType` | string | no |  | The type of IPv4 address assigned to the outside interface of the customer gateway.<br>Valid values: `PrivateIpv4` \| `PublicIpv4` \| `Ipv6`<br>Default: `PublicIpv4` |
| `TransportTransitGatewayAttachmentId` | string | no |  | The transit gateway attachment ID in use for the VPN tunnel. |
| `TunnelInsideIpVersion` | [TunnelInsideIpVersion](shapes-13.md#tunnelinsideipversion) | no |  | Indicates whether the VPN tunnels process IPv4 or IPv6 traffic. |
| `TunnelOptions` | list<[TunnelOption](shapes-15.md#tunneloption)> | no |  | Indicates the VPN tunnel options. |
| `TunnelBandwidth` | [VpnTunnelBandwidth](shapes-15.md#vpntunnelbandwidth) | no |  | The configured bandwidth for the VPN tunnel. Represents the current throughput capacity setting for the tunnel connection. `standard` tunnel bandwidth supports up to 1.25 Gbps per tunnel while `large` supports up to 5 Gbps per tunnel. If no tunnel bandwidth was specified for the connection, `standard` is used as the default value. |

### VpnConnectionOptionsSpecification

- Kind: structure
- Describes VPN connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableAcceleration` | boolean | no |  | Indicate whether to enable acceleration for the VPN connection.<br>Default: `false` |
| `TunnelInsideIpVersion` | [TunnelInsideIpVersion](shapes-13.md#tunnelinsideipversion) | no |  | Indicate whether the VPN tunnels process IPv4 or IPv6 traffic.<br>Default: `ipv4` |
| `TunnelOptions` | list<[VpnTunnelOptionsSpecification](shapes-15.md#vpntunneloptionsspecification)> | no |  | The tunnel options for the VPN connection. |
| `LocalIpv4NetworkCidr` | string | no |  | The IPv4 CIDR on the customer gateway (on-premises) side of the VPN connection.<br>Default: `0.0.0.0/0` |
| `RemoteIpv4NetworkCidr` | string | no |  | The IPv4 CIDR on the Amazon Web Services side of the VPN connection.<br>Default: `0.0.0.0/0` |
| `LocalIpv6NetworkCidr` | string | no |  | The IPv6 CIDR on the customer gateway (on-premises) side of the VPN connection.<br>Default: `::/0` |
| `RemoteIpv6NetworkCidr` | string | no |  | The IPv6 CIDR on the Amazon Web Services side of the VPN connection.<br>Default: `::/0` |
| `OutsideIpAddressType` | string | no |  | The type of IP address assigned to the outside interface of the customer gateway device.<br>Valid values: `PrivateIpv4` \| `PublicIpv4` \| `Ipv6`<br>Default: `PublicIpv4` |
| `TransportTransitGatewayAttachmentId` | string | no |  | The transit gateway attachment ID to use for the VPN tunnel.<br>Required if `OutsideIpAddressType` is set to `PrivateIpv4`. |
| `TunnelBandwidth` | [VpnTunnelBandwidth](shapes-15.md#vpntunnelbandwidth) | no |  | The desired bandwidth specification for the VPN tunnel, used when creating or modifying VPN connection options to set the tunnel's throughput capacity. `standard` supports up to 1.25 Gbps per tunnel, while `large` supports up to 5 Gbps per tunnel. The default value is `standard`. Existing VPN connections without a bandwidth setting will automatically default to `standard`. |
| `StaticRoutesOnly` | boolean | no |  | Indicate whether the VPN connection uses static routes only. If you are creating a VPN connection for a device that does not support BGP, you must specify `true`. Use CreateVpnConnectionRoute to create a static route.<br>Default: `false` |

### VpnEcmpSupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### VpnGateway

- Kind: structure
- Describes a virtual private gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonSideAsn` | long | no |  | The private Autonomous System Number (ASN) for the Amazon side of a BGP session. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the virtual private gateway. |
| `VpnGatewayId` | string | no |  | The ID of the virtual private gateway. |
| `State` | [VpnState](shapes-15.md#vpnstate) | no |  | The current state of the virtual private gateway. |
| `Type` | [GatewayType](shapes-3.md#gatewaytype) | no |  | The type of VPN connection the virtual private gateway supports. |
| `AvailabilityZone` | string | no |  | The Availability Zone where the virtual private gateway was created, if applicable. This field may be empty or not returned. |
| `VpcAttachments` | list<[VpcAttachment](shapes-15.md#vpcattachment)> | no |  | Any VPCs attached to the virtual private gateway. |

### VpnProtocol

- Kind: enum

| Value | Description |
|---|---|
| `openvpn` |  |

### VpnState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### VpnStaticRoute

- Kind: structure
- Describes a static route for a VPN connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no |  | The CIDR block associated with the local subnet of the customer data center. |
| `Source` | [VpnStaticRouteSource](shapes-15.md#vpnstaticroutesource) | no |  | Indicates how the routes were provided. |
| `State` | [VpnState](shapes-15.md#vpnstate) | no |  | The current state of the static route. |

### VpnStaticRouteSource

- Kind: enum

| Value | Description |
|---|---|
| `Static` |  |

### VpnTunnelBandwidth

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `large` |  |

### VpnTunnelLogOptions

- Kind: structure
- Options for logging VPN tunnel activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogOptions` | [CloudWatchLogOptions](shapes-2.md#cloudwatchlogoptions) | no |  | Options for sending VPN tunnel logs to CloudWatch. |

### VpnTunnelLogOptionsSpecification

- Kind: structure
- Options for logging VPN tunnel activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogOptions` | [CloudWatchLogOptionsSpecification](shapes-2.md#cloudwatchlogoptionsspecification) | no |  | Options for sending VPN tunnel logs to CloudWatch. |

### VpnTunnelOptionsSpecification

- Kind: structure
- The tunnel options for a single VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TunnelInsideCidr` | string | no |  | The range of inside IPv4 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN connections that use the same virtual private gateway.<br>Constraints: A size /30 CIDR block from the `169.254.0.0/16` range. The following CIDR blocks are reserved and cannot be used:<br>- `169.254.0.0/30`<br>- `169.254.1.0/30`<br>- `169.254.2.0/30`<br>- `169.254.3.0/30`<br>- `169.254.4.0/30`<br>- `169.254.5.0/30`<br>- `169.254.169.252/30` |
| `TunnelInsideIpv6Cidr` | string | no |  | The range of inside IPv6 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN connections that use the same transit gateway.<br>Constraints: A size /126 CIDR block from the local `fd00::/8` range. |
| `PreSharedKey` | string | no | sensitive | The pre-shared key (PSK) to establish initial authentication between the virtual private gateway and customer gateway.<br>Constraints: Allowed characters are alphanumeric characters, periods (.), and underscores (\_). Must be between 8 and 64 characters in length and cannot start with zero (0). |
| `Phase1LifetimeSeconds` | integer | no |  | The lifetime for phase 1 of the IKE negotiation, in seconds.<br>Constraints: A value between 900 and 28,800.<br>Default: `28800` |
| `Phase2LifetimeSeconds` | integer | no |  | The lifetime for phase 2 of the IKE negotiation, in seconds.<br>Constraints: A value between 900 and 3,600. The value must be less than the value for `Phase1LifetimeSeconds`.<br>Default: `3600` |
| `RekeyMarginTimeSeconds` | integer | no |  | The margin time, in seconds, before the phase 2 lifetime expires, during which the Amazon Web Services side of the VPN connection performs an IKE rekey. The exact time of the rekey is randomly selected based on the value for `RekeyFuzzPercentage`.<br>Constraints: A value between 60 and half of `Phase2LifetimeSeconds`.<br>Default: `270` |
| `RekeyFuzzPercentage` | integer | no |  | The percentage of the rekey window (determined by `RekeyMarginTimeSeconds`) during which the rekey time is randomly selected.<br>Constraints: A value between 0 and 100.<br>Default: `100` |
| `ReplayWindowSize` | integer | no |  | The number of packets in an IKE replay window.<br>Constraints: A value between 64 and 2048.<br>Default: `1024` |
| `DPDTimeoutSeconds` | integer | no |  | The number of seconds after which a DPD timeout occurs.<br>Constraints: A value greater than or equal to 30.<br>Default: `40` |
| `DPDTimeoutAction` | string | no |  | The action to take after DPD timeout occurs. Specify `restart` to restart the IKE initiation. Specify `clear` to end the IKE session.<br>Valid Values: `clear` \| `none` \| `restart`<br>Default: `clear` |
| `Phase1EncryptionAlgorithms` | list<[Phase1EncryptionAlgorithmsRequestListValue](shapes-8.md#phase1encryptionalgorithmsrequestlistvalue)> | no |  | One or more encryption algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations.<br>Valid values: `AES128` \| `AES256` \| `AES128-GCM-16` \| `AES256-GCM-16` |
| `Phase2EncryptionAlgorithms` | list<[Phase2EncryptionAlgorithmsRequestListValue](shapes-8.md#phase2encryptionalgorithmsrequestlistvalue)> | no |  | One or more encryption algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations.<br>Valid values: `AES128` \| `AES256` \| `AES128-GCM-16` \| `AES256-GCM-16` |
| `Phase1IntegrityAlgorithms` | list<[Phase1IntegrityAlgorithmsRequestListValue](shapes-8.md#phase1integrityalgorithmsrequestlistvalue)> | no |  | One or more integrity algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations.<br>Valid values: `SHA1` \| `SHA2-256` \| `SHA2-384` \| `SHA2-512` |
| `Phase2IntegrityAlgorithms` | list<[Phase2IntegrityAlgorithmsRequestListValue](shapes-8.md#phase2integrityalgorithmsrequestlistvalue)> | no |  | One or more integrity algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations.<br>Valid values: `SHA1` \| `SHA2-256` \| `SHA2-384` \| `SHA2-512` |
| `Phase1DHGroupNumbers` | list<[Phase1DHGroupNumbersRequestListValue](shapes-8.md#phase1dhgroupnumbersrequestlistvalue)> | no |  | One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 1 IKE negotiations.<br>Valid values: `2` \| `14` \| `15` \| `16` \| `17` \| `18` \| `19` \| `20` \| `21` \| `22` \| `23` \| `24` \| `35` |
| `Phase2DHGroupNumbers` | list<[Phase2DHGroupNumbersRequestListValue](shapes-8.md#phase2dhgroupnumbersrequestlistvalue)> | no |  | One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 2 IKE negotiations.<br>Valid values: `2` \| `5` \| `14` \| `15` \| `16` \| `17` \| `18` \| `19` \| `20` \| `21` \| `22` \| `23` \| `24` \| `35` \| `36` \| `37` |
| `IKEVersions` | list<[IKEVersionsRequestListValue](shapes-4.md#ikeversionsrequestlistvalue)> | no |  | The IKE versions that are permitted for the VPN tunnel.<br>Valid values: `ikev1` \| `ikev2` |
| `StartupAction` | string | no |  | The action to take when the establishing the tunnel for the VPN connection. By default, your customer gateway device must initiate the IKE negotiation and bring up the tunnel. Specify `start` for Amazon Web Services to initiate the IKE negotiation.<br>Valid Values: `add` \| `start`<br>Default: `add` |
| `LogOptions` | [VpnTunnelLogOptionsSpecification](shapes-15.md#vpntunnellogoptionsspecification) | no |  | Options for logging VPN tunnel activity. |
| `EnableTunnelLifecycleControl` | boolean | no |  | Turn on or off tunnel endpoint lifecycle control feature. |
| `Phase1AdditionalKeyExchanges` | list<[VpnAdditionalKeyExchangeRequest](shapes-15.md#vpnadditionalkeyexchangerequest)> | no |  | One or more additional key exchange rounds that are permitted for the VPN tunnel for phase 1 IKE negotiations. Additional key exchanges occur after the initial Diffie-Hellman exchange. Each round must have a unique round number.<br>Additional key exchanges are supported only with IKEv2. You can't specify a `required` round if `IKEVersions` contains only `ikev1`. |
| `Phase2AdditionalKeyExchanges` | list<[VpnAdditionalKeyExchangeRequest](shapes-15.md#vpnadditionalkeyexchangerequest)> | no |  | One or more additional key exchange rounds that are permitted for the VPN tunnel for phase 2 IKE negotiations. Additional key exchanges occur after the initial Diffie-Hellman exchange. Each round must have a unique round number.<br>Additional key exchanges are supported only with IKEv2. You can't specify a `required` round if `IKEVersions` contains only `ikev1`. |

### VpnTunnelProvisioningStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `pending` |  |
| `failed` |  |

### WeekDay

- Kind: enum

| Value | Description |
|---|---|
| `sunday` |  |
| `monday` |  |
| `tuesday` |  |
| `wednesday` |  |
| `thursday` |  |
| `friday` |  |
| `saturday` |  |

### ZeroSizePreference

- Kind: enum

| Value | Description |
|---|---|
| `retain` |  |
| `default` |  |

### scope

- Kind: enum

| Value | Description |
|---|---|
| `Availability Zone` |  |
| `Region` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `CapacityReservation`: the model description of `EphemeralStorage` says "Deprecated.".
- Deprecated: members of the data type `ClientVpnEndpoint`: `AssociatedTargetNetworks` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated. To view the target networks associated with a Client VPN endpoint, call DescribeClientVpnTargetNetworks and inspect the clientVpnTargetNetworks response element.").
- Deprecated: the model description of the data type `VpcClassicLink` says "Deprecated.".
- Deprecated: members of the data type `VpcPeeringConnectionOptionsDescription`: the model description of `AllowEgressFromLocalClassicLinkToRemoteVpc` says "Deprecated."; the model description of `AllowEgressFromLocalVpcToRemoteClassicLink` says "Deprecated.".

## Related

- [README](README.md)
