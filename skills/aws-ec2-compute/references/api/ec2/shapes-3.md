---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 3/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L67840-L67850 (shape `ElasticGpuState`, lines 67840-67850 of the model file, verbatim):

```json
    "com.amazonaws.ec2#ElasticGpuState": {
      "type": "enum",
      "members": {
        "Attached": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ATTACHED"
          }
        }
      }
    },
```

## Options / Props

### CapacityManagerCondition

- Kind: structure
- Represents a filter condition for Capacity Manager queries. Contains dimension-based filtering criteria used to narrow down metric data and dimension results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionCondition` | [DimensionCondition](shapes-3.md#dimensioncondition) | no |  | The dimension-based condition that specifies how to filter the data based on dimension values. |

### CapacityReservationOptions

- Kind: structure
- Describes the strategy for using unused Capacity Reservations for fulfilling On-Demand capacity.<br>Note:<br>This strategy can only be used if the EC2 Fleet is of type `instant`.<br>For more information about Capacity Reservations, see [On-Demand Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html) in the Amazon EC2 User Guide. For examples of using Capacity Reservations in an EC2 Fleet, see [EC2 Fleet example configurations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-examples.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageStrategy` | [FleetCapacityReservationUsageStrategy](shapes-3.md#fleetcapacityreservationusagestrategy) | no |  | Indicates whether to use unused Capacity Reservations for fulfilling On-Demand capacity.<br>If you specify `use-capacity-reservations-first`, the fleet uses unused Capacity Reservations to fulfill On-Demand capacity up to the target On-Demand capacity. If multiple instance pools have unused Capacity Reservations, the On-Demand allocation strategy (`lowest-price` or `prioritized`) is applied. If the number of unused Capacity Reservations is less than the On-Demand target capacity, the remaining On-Demand target capacity is launched according to the On-Demand allocation strategy (`lowest-price` or `prioritized`).<br>If you do not specify a value, the fleet fulfils the On-Demand capacity according to the chosen On-Demand allocation strategy. |

### CapacityReservationOptionsRequest

- Kind: structure
- Describes the strategy for using unused Capacity Reservations for fulfilling On-Demand capacity.<br>Note:<br>This strategy can only be used if the EC2 Fleet is of type `instant`.<br>For more information about Capacity Reservations, see [On-Demand Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html) in the Amazon EC2 User Guide. For examples of using Capacity Reservations in an EC2 Fleet, see [EC2 Fleet example configurations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-examples.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageStrategy` | [FleetCapacityReservationUsageStrategy](shapes-3.md#fleetcapacityreservationusagestrategy) | no |  | Indicates whether to use unused Capacity Reservations for fulfilling On-Demand capacity.<br>If you specify `use-capacity-reservations-first`, the fleet uses unused Capacity Reservations to fulfill On-Demand capacity up to the target On-Demand capacity. If multiple instance pools have unused Capacity Reservations, the On-Demand allocation strategy (`lowest-price` or `prioritized`) is applied. If the number of unused Capacity Reservations is less than the On-Demand target capacity, the remaining On-Demand target capacity is launched according to the On-Demand allocation strategy (`lowest-price` or `prioritized`).<br>If you do not specify a value, the fleet fulfils the On-Demand capacity according to the chosen On-Demand allocation strategy. |

### ClientVpnAuthentication

- Kind: structure
- Describes the authentication methods used by a Client VPN endpoint. For more information, see [Authentication](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/client-authentication.html) in the Client VPN Administrator Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ClientVpnAuthenticationType](shapes-2.md#clientvpnauthenticationtype) | no |  | The authentication type used. |
| `ActiveDirectory` | [DirectoryServiceAuthentication](shapes-2.md#directoryserviceauthentication) | no |  | Information about the Active Directory, if applicable. |
| `MutualAuthentication` | [CertificateAuthentication](shapes-2.md#certificateauthentication) | no |  | Information about the authentication certificates, if applicable. |
| `FederatedAuthentication` | [FederatedAuthentication](shapes-3.md#federatedauthentication) | no |  | Information about the IAM SAML identity provider, if applicable. |

### ClientVpnAuthenticationRequest

- Kind: structure
- Describes the authentication method to be used by a Client VPN endpoint. For more information, see [Authentication](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/authentication-authrization.html#client-authentication) in the Client VPN Administrator Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ClientVpnAuthenticationType](shapes-2.md#clientvpnauthenticationtype) | no |  | The type of client authentication to be used. |
| `ActiveDirectory` | [DirectoryServiceAuthenticationRequest](shapes-2.md#directoryserviceauthenticationrequest) | no |  | Information about the Active Directory to be used, if applicable. You must provide this information if Type is `directory-service-authentication`. |
| `MutualAuthentication` | [CertificateAuthenticationRequest](shapes-2.md#certificateauthenticationrequest) | no |  | Information about the authentication certificates to be used, if applicable. You must provide this information if Type is `certificate-authentication`. |
| `FederatedAuthentication` | [FederatedAuthenticationRequest](shapes-3.md#federatedauthenticationrequest) | no |  | Information about the IAM SAML identity provider to be used, if applicable. You must provide this information if Type is `federated-authentication`. |

### DeleteFleetSuccessItem

- Kind: structure
- Describes an EC2 Fleet that was successfully deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentFleetState` | [FleetStateCode](shapes-3.md#fleetstatecode) | no |  | The current state of the EC2 Fleet. |
| `PreviousFleetState` | [FleetStateCode](shapes-3.md#fleetstatecode) | no |  | The previous state of the EC2 Fleet. |
| `FleetId` | string | no |  | The ID of the EC2 Fleet. |

### DescribeFastLaunchImagesSuccessItem

- Kind: structure
- Describe details about a Windows image with Windows fast launch enabled that meets the requested criteria. Criteria are defined by the `DescribeFastLaunchImages` action filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | no |  | The image ID that identifies the Windows fast launch enabled image. |
| `ResourceType` | [FastLaunchResourceType](shapes-3.md#fastlaunchresourcetype) | no |  | The resource type that Amazon EC2 uses for pre-provisioning the Windows AMI. Supported values include: `snapshot`. |
| `SnapshotConfiguration` | [FastLaunchSnapshotConfigurationResponse](shapes-3.md#fastlaunchsnapshotconfigurationresponse) | no |  | A group of parameters that are used for pre-provisioning the associated Windows AMI using snapshots. |
| `LaunchTemplate` | [FastLaunchLaunchTemplateSpecificationResponse](shapes-3.md#fastlaunchlaunchtemplatespecificationresponse) | no |  | The launch template that the Windows fast launch enabled AMI uses when it launches Windows instances from pre-provisioned snapshots. |
| `MaxParallelLaunches` | integer | no |  | The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots for Windows fast launch. |
| `OwnerId` | string | no |  | The owner ID for the Windows fast launch enabled AMI. |
| `State` | [FastLaunchStateCode](shapes-3.md#fastlaunchstatecode) | no |  | The current state of Windows fast launch for the specified Windows AMI. |
| `StateTransitionReason` | string | no |  | The reason that Windows fast launch for the AMI changed to the current state. |
| `StateTransitionTime` | timestamp | no |  | The time that Windows fast launch for the AMI changed to the current state. |

### DescribeFastSnapshotRestoreSuccessItem

- Kind: structure
- Describes fast snapshot restores for a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `State` | [FastSnapshotRestoreStateCode](shapes-3.md#fastsnapshotrestorestatecode) | no |  | The state of fast snapshot restores. |
| `StateTransitionReason` | string | no |  | The reason for the state transition. The possible values are as follows:<br>- `Client.UserInitiated` - The state successfully transitioned to `enabling` or `disabling`.<br>- `Client.UserInitiated - Lifecycle state transition` - The state successfully transitioned to `optimizing`, `enabled`, or `disabled`. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that enabled fast snapshot restores on the snapshot. |
| `OwnerAlias` | string | no |  | The Amazon Web Services owner alias that enabled fast snapshot restores on the snapshot. This is intended for future use. |
| `EnablingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `enabling` state. |
| `OptimizingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `optimizing` state. |
| `EnabledTime` | timestamp | no |  | The time at which fast snapshot restores entered the `enabled` state. |
| `DisablingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `disabling` state. |
| `DisabledTime` | timestamp | no |  | The time at which fast snapshot restores entered the `disabled` state. |

### DimensionCondition

- Kind: structure
- Specifies a condition for filtering capacity data based on dimension values. Used to create precise filters for metric queries and dimension lookups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimension` | [FilterByDimension](shapes-3.md#filterbydimension) | no | length 0..300 | The name of the dimension to filter by. |
| `Comparison` | [Comparison](shapes-2.md#comparison) | no |  | The comparison operator to use for the filter. |
| `Values` | list<string> | no | length 0..10 | The list of values to match against the specified dimension. For 'equals' comparison, only the first value is used. For 'in' comparison, any matching value will satisfy the condition. |

### DisableFastSnapshotRestoreSuccessItem

- Kind: structure
- Describes fast snapshot restores that were successfully disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `State` | [FastSnapshotRestoreStateCode](shapes-3.md#fastsnapshotrestorestatecode) | no |  | The state of fast snapshot restores for the snapshot. |
| `StateTransitionReason` | string | no |  | The reason for the state transition. The possible values are as follows:<br>- `Client.UserInitiated` - The state successfully transitioned to `enabling` or `disabling`.<br>- `Client.UserInitiated - Lifecycle state transition` - The state successfully transitioned to `optimizing`, `enabled`, or `disabled`. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that enabled fast snapshot restores on the snapshot. |
| `OwnerAlias` | string | no |  | The Amazon Web Services owner alias that enabled fast snapshot restores on the snapshot. This is intended for future use. |
| `EnablingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `enabling` state. |
| `OptimizingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `optimizing` state. |
| `EnabledTime` | timestamp | no |  | The time at which fast snapshot restores entered the `enabled` state. |
| `DisablingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `disabling` state. |
| `DisabledTime` | timestamp | no |  | The time at which fast snapshot restores entered the `disabled` state. |

### DynamicRoutingValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### EbsCardInfo

- Kind: structure
- Describes the performance characteristics of an EBS card on the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsCardIndex` | integer | no |  | The index of the EBS card. |
| `BaselineBandwidthInMbps` | integer | no |  | The baseline bandwidth performance for the EBS card, in Mbps. |
| `BaselineThroughputInMBps` | double | no |  | The baseline throughput performance for the EBS card, in MBps. |
| `BaselineIops` | integer | no |  | The baseline IOPS performance for the EBS card. |
| `MaximumBandwidthInMbps` | integer | no |  | The maximum bandwidth performance for the EBS card, in Mbps. |
| `MaximumThroughputInMBps` | double | no |  | The maximum throughput performance for the EBS card, in MBps. |
| `MaximumIops` | integer | no |  | The maximum IOPS performance for the EBS card. |

### EbsEncryptionSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |

### EbsInfo

- Kind: structure
- Describes the Amazon EBS features supported by the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsOptimizedSupport` | [EbsOptimizedSupport](shapes-3.md#ebsoptimizedsupport) | no |  | Indicates whether the instance type is Amazon EBS-optimized. For more information, see [Amazon EBS-optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSOptimized.html) in Amazon EC2 User Guide. |
| `EncryptionSupport` | [EbsEncryptionSupport](shapes-3.md#ebsencryptionsupport) | no |  | Indicates whether Amazon EBS encryption is supported. |
| `EbsOptimizedInfo` | [EbsOptimizedInfo](shapes-3.md#ebsoptimizedinfo) | no |  | Describes the optimized EBS performance for the instance type. |
| `NvmeSupport` | [EbsNvmeSupport](shapes-3.md#ebsnvmesupport) | no |  | Indicates whether non-volatile memory express (NVMe) is supported. |
| `MaximumEbsAttachments` | integer | no |  | Indicates the maximum number of Amazon EBS volumes that can be attached to the instance type. For more information, see [Amazon EBS volume limits for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/volume_limits.html) in the Amazon EC2 User Guide. |
| `AttachmentLimitType` | [AttachmentLimitType](shapes-1.md#attachmentlimittype) | no |  | Indicates whether the instance type features a shared or dedicated Amazon EBS volume attachment limit. For more information, see [Amazon EBS volume limits for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/volume_limits.html) in the Amazon EC2 User Guide. |
| `MaximumEbsCards` | integer | no |  | Indicates the number of EBS cards supported by the instance type. |
| `EbsCards` | list<[EbsCardInfo](shapes-3.md#ebscardinfo)> | no |  | Describes the EBS cards available for the instance type. |

### EbsInstanceBlockDeviceSpecification

- Kind: structure
- Describes information used to set up an EBS volume specified in a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | no |  | The ID of the EBS volume. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the volume is deleted on instance termination. |

### EbsNvmeSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |
| `required` |  |

### EbsOptimizedInfo

- Kind: structure
- Describes the optimized EBS performance for supported instance types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineBandwidthInMbps` | integer | no |  | The baseline bandwidth performance for an EBS-optimized instance type, in Mbps. |
| `BaselineThroughputInMBps` | double | no |  | The baseline throughput performance for an EBS-optimized instance type, in MB/s. |
| `BaselineIops` | integer | no |  | The baseline input/output storage operations per seconds for an EBS-optimized instance type. |
| `MaximumBandwidthInMbps` | integer | no |  | The maximum bandwidth performance for an EBS-optimized instance type, in Mbps. |
| `MaximumThroughputInMBps` | double | no |  | The maximum throughput performance for an EBS-optimized instance type, in MB/s. |
| `MaximumIops` | integer | no |  | The maximum input/output storage operations per second for an EBS-optimized instance type. |

### EbsOptimizedSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |
| `default` |  |

### Ec2InstanceConnectEndpointState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |
| `update-in-progress` |  |
| `update-complete` |  |
| `update-failed` |  |

### EfaInfo

- Kind: structure
- Describes the Elastic Fabric Adapters for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumEfaInterfaces` | integer | no |  | The maximum number of Elastic Fabric Adapters for the instance type. |

### EkPubKeyFormat

- Kind: enum

| Value | Description |
|---|---|
| `der` |  |
| `tpmt` |  |

### EkPubKeyType

- Kind: enum

| Value | Description |
|---|---|
| `rsa-2048` |  |
| `ecc-sec-p384` |  |

### ElasticGpuAssociation

- Kind: structure
- Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024.<br>Describes the association between an instance and an Elastic Graphics accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElasticGpuId` | string | no |  | The ID of the Elastic Graphics accelerator. |
| `ElasticGpuAssociationId` | string | no |  | The ID of the association. |
| `ElasticGpuAssociationState` | string | no |  | The state of the association between the instance and the Elastic Graphics accelerator. |
| `ElasticGpuAssociationTime` | string | no |  | The time the Elastic Graphics accelerator was associated with the instance. |

### ElasticGpuHealth

- Kind: structure
- Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024.<br>Describes the status of an Elastic Graphics accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ElasticGpuStatus](shapes-3.md#elasticgpustatus) | no |  | The health status. |

### ElasticGpuSpecification

- Kind: structure
- Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024.<br>A specification for an Elastic Graphics accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes |  | The type of Elastic Graphics accelerator. |

### ElasticGpuSpecificationResponse

- Kind: structure
- Deprecated.<br>Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | Deprecated.<br>Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024. |

### ElasticGpuState

- Kind: enum

| Value | Description |
|---|---|
| `ATTACHED` |  |

### ElasticGpuStatus

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `IMPAIRED` |  |

### ElasticInferenceAccelerator

- Kind: structure
- Note:<br>Amazon Elastic Inference is no longer available.<br>Describes an elastic inference accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes |  | The type of elastic inference accelerator. The possible values are `eia1.medium`, `eia1.large`, `eia1.xlarge`, `eia2.medium`, `eia2.large`, and `eia2.xlarge`. |
| `Count` | integer | no | range 1.. | The number of elastic inference accelerators to attach to the instance.<br>Default: 1 |

### ElasticInferenceAcceleratorAssociation

- Kind: structure
- Note:<br>Amazon Elastic Inference is no longer available.<br>Describes the association between an instance and an elastic inference accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElasticInferenceAcceleratorArn` | string | no |  | The Amazon Resource Name (ARN) of the elastic inference accelerator. |
| `ElasticInferenceAcceleratorAssociationId` | string | no |  | The ID of the association. |
| `ElasticInferenceAcceleratorAssociationState` | string | no |  | The state of the elastic inference accelerator. |
| `ElasticInferenceAcceleratorAssociationTime` | timestamp | no |  | The time at which the elastic inference accelerator is associated with an instance. |

### EnaSrdSpecification

- Kind: structure
- ENA Express uses Amazon Web Services Scalable Reliable Datagram (SRD) technology to increase the maximum bandwidth used per stream and minimize tail latency of network traffic between EC2 instances. With ENA Express, you can communicate between two EC2 instances in the same subnet within the same account, or in different accounts. Both sending and receiving instances must have ENA Express enabled.<br>To improve the reliability of network packet delivery, ENA Express reorders network packets on the receiving end by default. However, some UDP-based applications are designed to handle network packets that are out of order to reduce the overhead for packet delivery at the network layer. When ENA Express is enabled, you can specify whether UDP network traffic uses it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdEnabled` | boolean | no |  | Indicates whether ENA Express is enabled for the network interface. |
| `EnaSrdUdpSpecification` | [EnaSrdUdpSpecification](shapes-3.md#enasrdudpspecification) | no |  | Configures ENA Express for UDP network traffic. |

### EnaSrdSpecificationRequest

- Kind: structure
- Launch instances with ENA Express settings configured from your launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdEnabled` | boolean | no |  | Specifies whether ENA Express is enabled for the network interface when you launch an instance. |
| `EnaSrdUdpSpecification` | [EnaSrdUdpSpecificationRequest](shapes-3.md#enasrdudpspecificationrequest) | no |  | Contains ENA Express settings for UDP network traffic for the network interface attached to the instance. |

### EnaSrdUdpSpecification

- Kind: structure
- ENA Express is compatible with both TCP and UDP transport protocols. When it's enabled, TCP traffic automatically uses it. However, some UDP-based applications are designed to handle network packets that are out of order, without a need for retransmission, such as live video broadcasting or other near-real-time applications. For UDP traffic, you can specify whether to use ENA Express, based on your application environment needs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdUdpEnabled` | boolean | no |  | Indicates whether UDP traffic to and from the instance uses ENA Express. To specify this setting, you must first enable ENA Express. |

### EnaSrdUdpSpecificationRequest

- Kind: structure
- Configures ENA Express for UDP network traffic from your launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdUdpEnabled` | boolean | no |  | Indicates whether UDP traffic uses ENA Express for your instance. To ensure that UDP traffic can use ENA Express when you launch an instance, you must also set EnaSrdEnabled in the EnaSrdSpecificationRequest to `true`. |

### EnaSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |
| `required` |  |

### EnableFastSnapshotRestoreErrorItem

- Kind: structure
- Contains information about the errors that occurred when enabling fast snapshot restores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `FastSnapshotRestoreStateErrors` | list<[EnableFastSnapshotRestoreStateErrorItem](shapes-3.md#enablefastsnapshotrestorestateerroritem)> | no |  | The errors. |

### EnableFastSnapshotRestoreStateError

- Kind: structure
- Describes an error that occurred when enabling fast snapshot restores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code. |
| `Message` | string | no |  | The error message. |

### EnableFastSnapshotRestoreStateErrorItem

- Kind: structure
- Contains information about an error that occurred when enabling fast snapshot restores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `Error` | [EnableFastSnapshotRestoreStateError](shapes-3.md#enablefastsnapshotrestorestateerror) | no |  | The error. |

### EnableFastSnapshotRestoreSuccessItem

- Kind: structure
- Describes fast snapshot restores that were successfully enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `State` | [FastSnapshotRestoreStateCode](shapes-3.md#fastsnapshotrestorestatecode) | no |  | The state of fast snapshot restores. |
| `StateTransitionReason` | string | no |  | The reason for the state transition. The possible values are as follows:<br>- `Client.UserInitiated` - The state successfully transitioned to `enabling` or `disabling`.<br>- `Client.UserInitiated - Lifecycle state transition` - The state successfully transitioned to `optimizing`, `enabled`, or `disabled`. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that enabled fast snapshot restores on the snapshot. |
| `OwnerAlias` | string | no |  | The Amazon Web Services owner alias that enabled fast snapshot restores on the snapshot. This is intended for future use. |
| `EnablingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `enabling` state. |
| `OptimizingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `optimizing` state. |
| `EnabledTime` | timestamp | no |  | The time at which fast snapshot restores entered the `enabled` state. |
| `DisablingTime` | timestamp | no |  | The time at which fast snapshot restores entered the `disabling` state. |
| `DisabledTime` | timestamp | no |  | The time at which fast snapshot restores entered the `disabled` state. |

### EnclaveOptions

- Kind: structure
- Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | If this parameter is set to `true`, the instance is enabled for Amazon Web Services Nitro Enclaves; otherwise, it is not enabled for Amazon Web Services Nitro Enclaves. |

### EnclaveOptionsRequest

- Kind: structure
- Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves. For more information, see [What is Amazon Web Services Nitro Enclaves?](https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave.html) in the Amazon Web Services Nitro Enclaves User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | To enable the instance for Amazon Web Services Nitro Enclaves, set this parameter to `true`. |

### EncryptionStateValue

- Kind: enum

| Value | Description |
|---|---|
| `enabling` |  |
| `enabled` |  |
| `disabling` |  |
| `disabled` |  |

### EncryptionSupport

- Kind: structure
- Describes the encryption support status for a transit gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionState` | [EncryptionStateValue](shapes-3.md#encryptionstatevalue) | no |  | The current encryption state of the resource. |
| `StateMessage` | string | no |  | A message describing the encryption state. |

### EncryptionSupportOptionValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### EndDateType

- Kind: enum

| Value | Description |
|---|---|
| `unlimited` |  |
| `limited` |  |

### EndpointIpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |
| `dual-stack` |  |

### EphemeralNvmeSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |
| `required` |  |

### EventCode

- Kind: enum

| Value | Description |
|---|---|
| `instance-reboot` |  |
| `system-reboot` |  |
| `system-maintenance` |  |
| `instance-retirement` |  |
| `instance-stop` |  |

### EventInformation

- Kind: structure
- Describes an EC2 Fleet or Spot Fleet event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDescription` | string | no |  | The description of the event. |
| `EventSubType` | string | no |  | The event.<br>`error` events:<br>- `iamFleetRoleInvalid` - The EC2 Fleet or Spot Fleet does not have the required permissions either to launch or terminate an instance.<br>- `allLaunchSpecsTemporarilyBlacklisted` - None of the configurations are valid, and several attempts to launch instances have failed. For more information, see the description of the event.<br>- `spotInstanceCountLimitExceeded` - You've reached the limit on the number of Spot Instances that you can launch.<br>- `spotFleetRequestConfigurationInvalid` - The configuration is not valid. For more information, see the description of the event.<br>`fleetRequestChange` events:<br>- `active` - The EC2 Fleet or Spot Fleet request has been validated and Amazon EC2 is attempting to maintain the target number of running instances.<br>- `deleted` (EC2 Fleet) / `cancelled` (Spot Fleet) - The EC2 Fleet is deleted or the Spot Fleet request is canceled and has no running instances. The EC2 Fleet or Spot Fleet will be deleted two days after its instances are terminated.<br>- `deleted_running` (EC2 Fleet) / `cancelled_running` (Spot Fleet) - The EC2 Fleet is deleted or the Spot Fleet request is canceled and does not launch additional instances. Its existing instances continue to run until they are interrupted or terminated. The request remains in this state until all instances are interrupted or terminated.<br>- `deleted_terminating` (EC2 Fleet) / `cancelled_terminating` (Spot Fleet) - The EC2 Fleet is deleted or the Spot Fleet request is canceled and its instances are terminating. The request remains in this state until all instances are terminated.<br>- `expired` - The EC2 Fleet or Spot Fleet request has expired. If the request was created with `TerminateInstancesWithExpiration` set, a subsequent `terminated` event indicates that the instances are terminated.<br>- `modify_in_progress` - The EC2 Fleet or Spot Fleet request is being modified. The request remains in this state until the modification is fully processed.<br>- `modify_succeeded` - The EC2 Fleet or Spot Fleet request was modified.<br>- `submitted` - The EC2 Fleet or Spot Fleet request is being evaluated and Amazon EC2 is preparing to launch the target number of instances.<br>- `progress` - The EC2 Fleet or Spot Fleet request is in the process of being fulfilled.<br>`instanceChange` events:<br>- `launched` - A new instance was launched.<br>- `terminated` - An instance was terminated by the user.<br>- `termination_notified` - An instance termination notification was sent when a Spot Instance was terminated by Amazon EC2 during scale-down, when the target capacity of the fleet was modified down, for example, from a target capacity of 4 to a target capacity of 3.<br>`Information` events:<br>- `fleetProgressHalted` - The price in every launch specification is not valid because it is below the Spot price (all the launch specifications have produced `launchSpecUnusable` events). A launch specification might become valid if the Spot price changes.<br>- `launchSpecTemporarilyBlacklisted` - The configuration is not valid and several attempts to launch instances have failed. For more information, see the description of the event.<br>- `launchSpecUnusable` - The price specified in a launch specification is not valid because it is below the Spot price for the requested Spot pools.<br>Note: Even if a fleet with the `maintain` request type is in the process of being canceled, it may still publish a `launchSpecUnusable` event. This does not mean that the canceled fleet is attempting to launch a new instance.<br>- `registerWithLoadBalancersFailed` - An attempt to register instances with load balancers failed. For more information, see the description of the event. |
| `InstanceId` | string | no |  | The ID of the instance. This information is available only for `instanceChange` events. |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `instanceChange` |  |
| `fleetRequestChange` |  |
| `error` |  |
| `information` |  |

### ExcessCapacityTerminationPolicy

- Kind: enum

| Value | Description |
|---|---|
| `noTermination` |  |
| `default` |  |

### ExportEnvironment

- Kind: enum

| Value | Description |
|---|---|
| `citrix` |  |
| `vmware` |  |
| `microsoft` |  |

### ExportTaskS3Location

- Kind: structure
- Describes the destination for an export image task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no |  | The destination Amazon S3 bucket. |
| `S3Prefix` | string | no |  | The prefix (logical hierarchy) in the bucket. |

### ExportTaskS3LocationRequest

- Kind: structure
- Describes the destination for an export image task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | yes |  | The destination Amazon S3 bucket. |
| `S3Prefix` | string | no |  | The prefix (logical hierarchy) in the bucket. |

### ExportTaskState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `cancelling` |  |
| `cancelled` |  |
| `completed` |  |

### ExportToS3Task

- Kind: structure
- Describes the format and location for the export task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerFormat` | [ContainerFormat](shapes-2.md#containerformat) | no |  | The container format used to combine disk images with metadata (such as OVF). If absent, only the disk image is exported. |
| `DiskImageFormat` | [DiskImageFormat](shapes-2.md#diskimageformat) | no |  | The format for the exported image. |
| `S3Bucket` | string | no |  | The Amazon S3 bucket for the destination image. The destination bucket must exist and have an access control list (ACL) attached that specifies the Region-specific canonical account ID for the `Grantee`. For more information about the ACL to your S3 bucket, see [Prerequisites](https://docs.aws.amazon.com/vm-import/latest/userguide/vmexport.html#vmexport-prerequisites) in the VM Import/Export User Guide. |
| `S3Key` | string | no |  | The encryption key for your S3 bucket. |

### ExportToS3TaskSpecification

- Kind: structure
- Describes an export instance task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DiskImageFormat` | [DiskImageFormat](shapes-2.md#diskimageformat) | no |  | The format for the exported image. |
| `ContainerFormat` | [ContainerFormat](shapes-2.md#containerformat) | no |  | The container format used to combine disk images with metadata (such as OVF). If absent, only the disk image is exported. |
| `S3Bucket` | string | no |  | The Amazon S3 bucket for the destination image. The destination bucket must exist and have an access control list (ACL) attached that specifies the Region-specific canonical account ID for the `Grantee`. For more information about the ACL to your S3 bucket, see [Prerequisites](https://docs.aws.amazon.com/vm-import/latest/userguide/vmexport.html#vmexport-prerequisites) in the VM Import/Export User Guide. |
| `S3Prefix` | string | no |  | The image is written to a single object in the Amazon S3 bucket at the S3 key s3prefix + exportTaskId + '.' + diskImageFormat. |

### FailedCapacityReservationFleetCancellationResult

- Kind: structure
- Describes a Capacity Reservation Fleet that could not be cancelled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationFleetId` | string | no |  | The ID of the Capacity Reservation Fleet that could not be cancelled. |
| `CancelCapacityReservationFleetError` | [CancelCapacityReservationFleetError](shapes-1.md#cancelcapacityreservationfleeterror) | no |  | Information about the Capacity Reservation Fleet cancellation error. |

### FailedQueuedPurchaseDeletion

- Kind: structure
- Describes a Reserved Instance whose queued purchase was not deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [DeleteQueuedReservedInstancesError](shapes-2.md#deletequeuedreservedinstanceserror) | no |  | The error. |
| `ReservedInstancesId` | string | no |  | The ID of the Reserved Instance. |

### FastLaunchLaunchTemplateSpecificationRequest

- Kind: structure
- Request to create a launch template for a Windows fast launch enabled AMI.<br>Note:<br>Note - You can specify either the `LaunchTemplateName` or the `LaunchTemplateId`, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | Specify the ID of the launch template that the AMI should use for Windows fast launch. |
| `LaunchTemplateName` | string | no |  | Specify the name of the launch template that the AMI should use for Windows fast launch. |
| `Version` | string | yes |  | Specify the version of the launch template that the AMI should use for Windows fast launch. |

### FastLaunchLaunchTemplateSpecificationResponse

- Kind: structure
- Identifies the launch template that the AMI uses for Windows fast launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template that the AMI uses for Windows fast launch. |
| `LaunchTemplateName` | string | no |  | The name of the launch template that the AMI uses for Windows fast launch. |
| `Version` | string | no |  | The version of the launch template that the AMI uses for Windows fast launch. |

### FastLaunchResourceType

- Kind: enum

| Value | Description |
|---|---|
| `snapshot` |  |

### FastLaunchSnapshotConfigurationRequest

- Kind: structure
- Configuration settings for creating and managing pre-provisioned snapshots for a Windows fast launch enabled AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetResourceCount` | integer | no |  | The number of pre-provisioned snapshots to keep on hand for a Windows fast launch enabled AMI. |

### FastLaunchSnapshotConfigurationResponse

- Kind: structure
- Configuration settings for creating and managing pre-provisioned snapshots for a Windows fast launch enabled Windows AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetResourceCount` | integer | no |  | The number of pre-provisioned snapshots requested to keep on hand for a Windows fast launch enabled AMI. |

### FastLaunchStateCode

- Kind: enum

| Value | Description |
|---|---|
| `enabling` |  |
| `enabling-failed` |  |
| `enabled` |  |
| `enabled-failed` |  |
| `disabling` |  |
| `disabling-failed` |  |

### FastSnapshotRestoreStateCode

- Kind: enum

| Value | Description |
|---|---|
| `enabling` |  |
| `optimizing` |  |
| `enabled` |  |
| `disabling` |  |
| `disabled` |  |

### FederatedAuthentication

- Kind: structure
- Describes the IAM SAML identity providers used for federated authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SamlProviderArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM SAML identity provider. |
| `SelfServiceSamlProviderArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM SAML identity provider for the self-service portal. |

### FederatedAuthenticationRequest

- Kind: structure
- The IAM SAML identity provider used for federated authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLProviderArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM SAML identity provider. |
| `SelfServiceSAMLProviderArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM SAML identity provider for the self-service portal. |

### Filter

- Kind: structure
- A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as tags, attributes, or IDs.<br>If you specify multiple filters, the filters are joined with an `AND`, and the request returns only results that match all of the specified filters.<br>For more information, see [List and filter using the CLI and API](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Filtering.html#Filtering_Resources_CLI) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the filter. Filter names are case-sensitive. |
| `Values` | list<string> | no |  | The filter values. Filter values are case-sensitive. If you specify multiple values for a filter, the values are joined with an `OR`, and the request returns all results that match any of the specified values. |

### FilterByDimension

- Kind: enum

| Value | Description |
|---|---|
| `resource-region` |  |
| `availability-zone-id` |  |
| `account-id` |  |
| `account-name` |  |
| `instance-family` |  |
| `instance-type` |  |
| `instance-platform` |  |
| `reservation-arn` |  |
| `reservation-id` |  |
| `reservation-type` |  |
| `reservation-create-timestamp` |  |
| `reservation-start-timestamp` |  |
| `reservation-end-timestamp` |  |
| `reservation-end-date-type` |  |
| `tenancy` |  |
| `reservation-state` |  |
| `reservation-instance-match-criteria` |  |
| `reservation-unused-financial-owner` |  |

### FilterPortRange

- Kind: structure
- Describes a port range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no | range 0..65535 | The first port in the range. |
| `ToPort` | integer | no | range 0..65535 | The last port in the range. |

### FindingsFound

- Kind: enum

| Value | Description |
|---|---|
| `true` |  |
| `false` |  |
| `unknown` |  |

### FirewallMode

- Kind: enum

| Value | Description |
|---|---|
| `monitor` |  |
| `enforce` |  |

### FirewallOnboardingStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `disabling` |  |

### FleetActivityStatus

- Kind: enum

| Value | Description |
|---|---|
| `error` |  |
| `pending_fulfillment` |  |
| `pending_termination` |  |
| `fulfilled` |  |

### FleetCapacityReservationTargetRequest

- Kind: structure
- Describes the target Capacity Reservations or Capacity Reservation Resource Groups for an EC2 Fleet that launches into reserved capacity. You can specify Capacity Reservation IDs or a Capacity Reservation Resource Group ARN, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationIds` | list<string> | no |  | The IDs of the Capacity Reservations in which to launch the instances. |
| `CapacityReservationResourceGroupArns` | list<string> | no |  | The ARNs of the Capacity Reservation Resource Groups in which to launch the instances. |

### FleetCapacityReservationTenancy

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |

### FleetCapacityReservationUsageStrategy

- Kind: enum

| Value | Description |
|---|---|
| `use-capacity-reservations-first` |  |

### FleetEventType

- Kind: enum

| Value | Description |
|---|---|
| `instance-change` |  |
| `fleet-change` |  |
| `service-error` |  |

### FleetExcessCapacityTerminationPolicy

- Kind: enum

| Value | Description |
|---|---|
| `no-termination` |  |
| `termination` |  |

### FleetHttpTokensState

- Kind: enum

| Value | Description |
|---|---|
| `optional` |  |
| `required` |  |

### FleetIamInstanceProfileSpecificationRequest

- Kind: structure
- Describes an IAM instance profile. Supported only for fleets of type `instant`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the instance profile. |
| `Name` | string | no |  | The name of the instance profile. |

### FleetInstanceMatchCriteria

- Kind: enum

| Value | Description |
|---|---|
| `open` |  |

### FleetInstanceMetadataEndpointState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### FleetInstanceMetadataOptionsRequest

- Kind: structure
- Describes the metadata options for the instances. Supported only for fleets of type `instant`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpTokens` | [FleetHttpTokensState](shapes-3.md#fleethttptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` - IMDSv2 is optional, which means that you can use either IMDSv2 or IMDSv1.<br>- `required` - IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2. |
| `HttpPutResponseHopLimit` | integer | no |  | The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel.<br>Default: `1`<br>Possible values: Integers from 1 to 64 |
| `HttpEndpoint` | [FleetInstanceMetadataEndpointState](shapes-3.md#fleetinstancemetadataendpointstate) | no |  | Enables or disables the HTTP metadata endpoint on your instances.<br>- `enabled` - The HTTP metadata endpoint is enabled.<br>- `disabled` - The HTTP metadata endpoint is disabled. |

### FleetLaunchTemplateSpecification

- Kind: structure
- The Amazon EC2 launch template that can be used by a Spot Fleet to configure Amazon EC2 instances. You must specify either the ID or name of the launch template in the request, but not both.<br>For information about launch templates, see [Launch an instance from a launch template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>You must specify the `LaunchTemplateId` or the `LaunchTemplateName`, but not both. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template.<br>You must specify the `LaunchTemplateName` or the `LaunchTemplateId`, but not both. |
| `Version` | string | no |  | The launch template version number, `$Latest`, or `$Default`. You must specify a value, otherwise the request fails.<br>If the value is `$Latest`, Amazon EC2 uses the latest version of the launch template.<br>If the value is `$Default`, Amazon EC2 uses the default version of the launch template. |

### FleetLaunchTemplateSpecificationRequest

- Kind: structure
- The Amazon EC2 launch template that can be used by an EC2 Fleet to configure Amazon EC2 instances. You must specify either the ID or name of the launch template in the request, but not both.<br>For information about launch templates, see [Launch an instance from a launch template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>You must specify the `LaunchTemplateId` or the `LaunchTemplateName`, but not both. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template.<br>You must specify the `LaunchTemplateName` or the `LaunchTemplateId`, but not both. |
| `Version` | string | no |  | The launch template version number, `$Latest`, or `$Default`. You must specify a value, otherwise the request fails.<br>If the value is `$Latest`, Amazon EC2 uses the latest version of the launch template.<br>If the value is `$Default`, Amazon EC2 uses the default version of the launch template. |
| `LaunchTemplateSpecificationUserData` | string | no | sensitive | The base64-encoded user data for instances launched by the fleet. User data is limited to 16 KB, in raw form, before it is base64-encoded.<br>Supported only for fleets of type `instant`. |

### FleetOnDemandAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `lowest-price` |  |
| `prioritized` |  |

### FleetReplacementStrategy

- Kind: enum

| Value | Description |
|---|---|
| `launch` |  |
| `launch-before-terminate` |  |

### FleetReservationType

- Kind: enum

| Value | Description |
|---|---|
| `on-demand-capacity-reservation` |  |
| `capacity-block` |  |
| `interruptible-capacity-reservation` |  |

### FleetSpotCapacityRebalance

- Kind: structure
- The strategy to use when Amazon EC2 emits a signal that your Spot Instance is at an elevated risk of being interrupted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplacementStrategy` | [FleetReplacementStrategy](shapes-3.md#fleetreplacementstrategy) | no |  | The replacement strategy to use. Only available for fleets of type `maintain`.<br>`launch` - EC2 Fleet launches a new replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet. EC2 Fleet does not terminate the instances that receive a rebalance notification. You can terminate the old instances, or you can leave them running. You are charged for all instances while they are running.<br>`launch-before-terminate` - EC2 Fleet launches a new replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet, and then, after a delay that you specify (in `TerminationDelay`), terminates the instances that received a rebalance notification. |
| `TerminationDelay` | integer | no |  | The amount of time (in seconds) that Amazon EC2 waits before terminating the old Spot Instance after launching a new replacement Spot Instance.<br>Required when `ReplacementStrategy` is set to `launch-before-terminate`.<br>Not valid when `ReplacementStrategy` is set to `launch`.<br>Valid values: Minimum value of `120` seconds. Maximum value of `7200` seconds. |

### FleetSpotCapacityRebalanceRequest

- Kind: structure
- The Spot Instance replacement strategy to use when Amazon EC2 emits a rebalance notification signal that your Spot Instance is at an elevated risk of being interrupted. For more information, see [Capacity rebalancing](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-capacity-rebalance.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplacementStrategy` | [FleetReplacementStrategy](shapes-3.md#fleetreplacementstrategy) | no |  | The replacement strategy to use. Only available for fleets of type `maintain`.<br>`launch` - EC2 Fleet launches a replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet. EC2 Fleet does not terminate the instances that receive a rebalance notification. You can terminate the old instances, or you can leave them running. You are charged for all instances while they are running.<br>`launch-before-terminate` - EC2 Fleet launches a replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet, and then, after a delay that you specify (in `TerminationDelay`), terminates the instances that received a rebalance notification. |
| `TerminationDelay` | integer | no |  | The amount of time (in seconds) that Amazon EC2 waits before terminating the old Spot Instance after launching a new replacement Spot Instance.<br>Required when `ReplacementStrategy` is set to `launch-before-terminate`.<br>Not valid when `ReplacementStrategy` is set to `launch`.<br>Valid values: Minimum value of `120` seconds. Maximum value of `7200` seconds. |

### FleetSpotMaintenanceStrategies

- Kind: structure
- The strategies for managing your Spot Instances that are at an elevated risk of being interrupted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityRebalance` | [FleetSpotCapacityRebalance](shapes-3.md#fleetspotcapacityrebalance) | no |  | The strategy to use when Amazon EC2 emits a signal that your Spot Instance is at an elevated risk of being interrupted. |

### FleetSpotMaintenanceStrategiesRequest

- Kind: structure
- The strategies for managing your Spot Instances that are at an elevated risk of being interrupted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityRebalance` | [FleetSpotCapacityRebalanceRequest](shapes-3.md#fleetspotcapacityrebalancerequest) | no |  | The strategy to use when Amazon EC2 emits a signal that your Spot Instance is at an elevated risk of being interrupted. |

### FleetStateCode

- Kind: enum

| Value | Description |
|---|---|
| `submitted` |  |
| `active` |  |
| `deleted` |  |
| `failed` |  |
| `deleted_running` |  |
| `deleted_terminating` |  |
| `modifying` |  |

### FleetType

- Kind: enum

| Value | Description |
|---|---|
| `request` |  |
| `maintain` |  |
| `instant` |  |

### FlexCostAllocationAssociationMode

- Kind: enum
- The mode of a policy association. Valid values:<br>- `direct` - The policy is associated with specific resources by resource ID.<br>- `scope` - The policy is associated with a scope of resources.

| Value | Description |
|---|---|
| `direct` |  |
| `scope` |  |

### FlexCostAllocationCidrMapping

- Kind: structure
- Maps a CIDR range to a label for cost allocation reporting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrRange` | string | yes | length 1..43 | The CIDR range. This parameter is required. |
| `CidrLabel` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-]{0,63}$` | The label to assign to the CIDR range. The label can be up to 64 characters long. It can contain letters, numbers, hyphens (`-`), and underscores (`_`), and must start with a letter or a number. This parameter is required. |

### FlexCostAllocationCidrRangeSpecifications

- Kind: structure
- Specifies the CIDR ranges and labels to use for cost allocation when the reporting granularity is `cidr`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixesType` | string | yes | length 1..64 | The type of prefixes to use. This parameter is required. Valid values are `source-prefixes` and `destination-prefixes`. |
| `Prefixes` | list<[FlexCostAllocationCidrMapping](shapes-3.md#flexcostallocationcidrmapping)> | yes | length 1..100 | The CIDR range to label mappings. You can specify from 1 to 100 mappings. This parameter is required. |

### FlexCostAllocationCostDimension

- Kind: enum
- A cost dimension used for allocation. Valid values are `data-transfer` and `data-processing`. `data-processing` is valid only in a `NatFcaPolicyDocument`.

| Value | Description |
|---|---|
| `data-transfer` |  |
| `data-processing` |  |

### FlexCostAllocationNetworkResourceScope

- Kind: structure
- Specifies a scope of network resources for a scope-based policy association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [FlexCostAllocationNetworkResourceScopeType](shapes-3.md#flexcostallocationnetworkresourcescopetype) | yes |  | The type of scope. This parameter is required. Valid values are `account`, `vpc`, and `subnet`. |
| `ResourceIds` | list<string> | yes | length 1..20 | The IDs of the resources owned by you that define the scope. You can specify from 1 to 20 IDs. This parameter is required. |

### FlexCostAllocationNetworkResourceScopeType

- Kind: enum
- The type of scope used for a scope-based policy association. Valid values are `account`, `vpc`, and `subnet`.

| Value | Description |
|---|---|
| `account` |  |
| `vpc` |  |
| `subnet` |  |

### FlexCostAllocationNetworkResourceType

- Kind: enum
- The type of network resource that a flex cost allocation policy applies to. Valid values are `natgw` (NAT gateway), `pcx` (Amazon VPC peering connection), and `ec2` (EC2 instance).

| Value | Description |
|---|---|
| `natgw` |  |
| `pcx` |  |
| `ec2` |  |

### FlexCostAllocationOperationFailure

- Kind: structure
- Describes a policy, association, or network resource that a Networking Flexible Cost Allocation operation failed to process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The ID of the resource that could not be processed. |
| `FailureCode` | string | no |  | The code that identifies the type of failure. Possible values are:<br>- `ResourceNotFound` - (`DeleteNetworkingFlexCostAllocationPolicies`) The policy doesn't exist or isn't owned by your account.<br>- `InvalidResourceState` - (`DeleteNetworkingFlexCostAllocationPolicies`) The policy has active associations.<br>- `InvalidResource` - (`AssociateNetworkingFlexCostAllocationPolicy`) The resource ID is malformed, the resource type doesn't match the policy, or the scope is an account other than yours. (`DisassociateNetworkingFlexCostAllocationPolicy`) The association doesn't exist or was already removed.<br>- `ResourceAlreadyAssociated` - (`AssociateNetworkingFlexCostAllocationPolicy`) The resource already has an active association.<br>- `InternalError` - An internal error occurred. Retry the request. |
| `FailureReason` | string | no |  | The reason for the failure. |

### FlexCostAllocationReportingGranularity

- Kind: enum
- The resource granularity level at which networking costs are allocated. Valid values are `eni`, `ec2`, `subnet`, `vpc`, `account`, `peering-id`, and `cidr`.<br>Which values you can use depends on the policy document. `peering-id` is valid only in a `PcxFcaPolicyDocument`.

| Value | Description |
|---|---|
| `eni` |  |
| `ec2` |  |
| `subnet` |  |
| `vpc` |  |
| `account` |  |
| `peering-id` |  |
| `cidr` |  |

### FlexibleEnaQueuesSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `supported` |  |

### FlowLogsResourceType

- Kind: enum

| Value | Description |
|---|---|
| `VPC` |  |
| `Subnet` |  |
| `NetworkInterface` |  |
| `TransitGateway` |  |
| `TransitGatewayAttachment` |  |
| `RegionalNatGateway` |  |
| `CoreNetwork` |  |
| `CoreNetworkEdge` |  |
| `CoreNetworkAttachment` |  |

### FpgaDeviceInfo

- Kind: structure
- Describes the FPGA accelerator for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the FPGA accelerator. |
| `Manufacturer` | string | no |  | The manufacturer of the FPGA accelerator. |
| `Count` | integer | no |  | The count of FPGA accelerators for the instance type. |
| `MemoryInfo` | [FpgaDeviceMemoryInfo](shapes-3.md#fpgadevicememoryinfo) | no |  | Describes the memory for the FPGA accelerator for the instance type. |

### FpgaDeviceMemoryInfo

- Kind: structure
- Describes the memory for the FPGA accelerator for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMiB` | integer | no |  | The size of the memory available to the FPGA accelerator, in MiB. |

### FpgaImageAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `description` |  |
| `name` |  |
| `loadPermission` |  |
| `productCodes` |  |

### FpgaImageState

- Kind: structure
- Describes the state of the bitstream generation process for an Amazon FPGA image (AFI).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [FpgaImageStateCode](shapes-3.md#fpgaimagestatecode) | no |  | The state. The following are the possible values:<br>- `pending` - AFI bitstream generation is in progress.<br>- `available` - The AFI is available for use.<br>- `failed` - AFI bitstream generation failed.<br>- `unavailable` - The AFI is no longer available for use. |
| `Message` | string | no |  | If the state is `failed`, this is the error message. |

### FpgaImageStateCode

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `failed` |  |
| `available` |  |
| `unavailable` |  |

### FpgaInfo

- Kind: structure
- Describes the FPGAs for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Fpgas` | list<[FpgaDeviceInfo](shapes-3.md#fpgadeviceinfo)> | no |  | Describes the FPGAs for the instance type. |
| `TotalFpgaMemoryInMiB` | integer | no |  | The total memory of all FPGA accelerators for the instance type. |

### GatewayAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associated` |  |
| `not-associated` |  |
| `associating` |  |
| `disassociating` |  |

### GatewayType

- Kind: enum

| Value | Description |
|---|---|
| `ipsec.1` |  |

### GpuDeviceInfo

- Kind: structure
- Describes the GPU accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the GPU accelerator. |
| `Manufacturer` | string | no |  | The manufacturer of the GPU accelerator. |
| `Count` | integer | no |  | The number of GPUs for the instance type. |
| `LogicalGpuCount` | integer | no |  | Total number of GPU devices of this type. |
| `GpuPartitionSize` | double | no |  | The size of each GPU as a fraction of a full GPU, between 0 (excluded) and 1 (included). |
| `Workloads` | list<string> | no |  | A list of workload types this GPU supports. |
| `MemoryInfo` | [GpuDeviceMemoryInfo](shapes-3.md#gpudevicememoryinfo) | no |  | Describes the memory available to the GPU accelerator. |

### GpuDeviceMemoryInfo

- Kind: structure
- Describes the memory available to the GPU accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMiB` | integer | no |  | The size of the memory available to the GPU accelerator, in MiB. |

### GpuInfo

- Kind: structure
- Describes the GPU accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Gpus` | list<[GpuDeviceInfo](shapes-3.md#gpudeviceinfo)> | no |  | Describes the GPU accelerators for the instance type. |
| `TotalGpuMemoryInMiB` | integer | no |  | The total size of the memory for the GPU accelerators for the instance type, in MiB. |

### GroupBy

- Kind: enum

| Value | Description |
|---|---|
| `resource-region` |  |
| `availability-zone-id` |  |
| `account-id` |  |
| `account-name` |  |
| `instance-family` |  |
| `instance-type` |  |
| `instance-platform` |  |
| `reservation-arn` |  |
| `reservation-id` |  |
| `reservation-type` |  |
| `reservation-create-timestamp` |  |
| `reservation-start-timestamp` |  |
| `reservation-end-timestamp` |  |
| `reservation-end-date-type` |  |
| `tenancy` |  |
| `reservation-state` |  |
| `reservation-instance-match-criteria` |  |
| `reservation-unused-financial-owner` |  |

### GroupIdentifier

- Kind: structure
- Describes a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The ID of the security group. |
| `GroupName` | string | no |  | The name of the security group. |

### HaStatus

- Kind: enum

| Value | Description |
|---|---|
| `processing` |  |
| `active` |  |
| `standby` |  |
| `invalid` |  |

### HealthCheckPathDestinationRequestObject

- Kind: structure
- Describes a destination for a health check path in a request. Destinations can be in a different Availability Zone than the source (cross-AZ) or in a Local Zone (AZ to Local Zone), enabling remote health validation of your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | The ID of the subnet for the destination. |
| `SecurityGroupId` | string | no |  | The ID of the security group for the destination. |

### HealthCheckPathDestinationResponseObject

- Kind: structure
- Describes a destination for a health check path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | The ID of the subnet for the destination. |
| `SecurityGroupId` | string | no |  | The ID of the security group for the destination. |

### HealthCheckPathRequestObject

- Kind: structure
- Describes a health check path for an application status check request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [HealthCheckPathSourceRequestObject](shapes-3.md#healthcheckpathsourcerequestobject) | no |  | The source for the health check path. |
| `Destinations` | list<[HealthCheckPathDestinationRequestObject](shapes-3.md#healthcheckpathdestinationrequestobject)> | no |  | The destinations for the health check path. |

### HealthCheckPathResponseObject

- Kind: structure
- Describes a health check path for an application status check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [HealthCheckPathSourceResponseObject](shapes-3.md#healthcheckpathsourceresponseobject) | no |  | The source for the health check path. |
| `Destinations` | list<[HealthCheckPathDestinationResponseObject](shapes-3.md#healthcheckpathdestinationresponseobject)> | no |  | The destinations for the health check path. |

### HealthCheckPathSourceRequestObject

- Kind: structure
- Describes the source for a health check path in a request. The source defines the subnet and security group where a health check elastic network interface (ENI) is created to originate health check traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | The ID of the subnet for the source. |
| `SecurityGroupId` | string | no |  | The ID of the security group for the source. |

### HealthCheckPathSourceResponseObject

- Kind: structure
- Describes the source for a health check path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | The ID of the subnet for the source. |
| `SecurityGroupId` | string | no |  | The ID of the security group for the source. |

### HibernationOptions

- Kind: structure
- Indicates whether your instance is configured for hibernation. This parameter is valid only if the instance meets the [hibernation prerequisites](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html). For more information, see [Hibernate your Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configured` | boolean | no |  | If `true`, your instance is enabled for hibernation; otherwise, it is not enabled for hibernation. |

### HibernationOptionsRequest

- Kind: structure
- Indicates whether your instance is configured for hibernation. This parameter is valid only if the instance meets the [hibernation prerequisites](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html). For more information, see [Hibernate your Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configured` | boolean | no |  | Set to `true` to enable your instance for hibernation.<br>For Spot Instances, if you set `Configured` to `true`, either omit the `InstanceInterruptionBehavior` parameter (for [`SpotMarketOptions`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SpotMarketOptions.html)), or set it to `hibernate`. When `Configured` is true:<br>- If you omit `InstanceInterruptionBehavior`, it defaults to `hibernate`.<br>- If you set `InstanceInterruptionBehavior` to a value other than `hibernate`, you'll get an error.<br>Default: `false` |

### HistoryRecord

- Kind: structure
- Describes an event in the history of the Spot Fleet request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventInformation` | [EventInformation](shapes-3.md#eventinformation) | no |  | Information about the event. |
| `EventType` | [EventType](shapes-3.md#eventtype) | no |  | The event type.<br>- `error` - An error with the Spot Fleet request.<br>- `fleetRequestChange` - A change in the status or configuration of the Spot Fleet request.<br>- `instanceChange` - An instance was launched or terminated.<br>- `Information` - An informational event. |
| `Timestamp` | timestamp | no |  | The date and time of the event, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |

### HistoryRecordEntry

- Kind: structure
- Describes an event in the history of an EC2 Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventInformation` | [EventInformation](shapes-3.md#eventinformation) | no |  | Information about the event. |
| `EventType` | [FleetEventType](shapes-3.md#fleeteventtype) | no |  | The event type. |
| `Timestamp` | timestamp | no |  | The date and time of the event, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |

### HostCpuOptions

- Kind: structure
- Contains the CPU options for a Dedicated Host, including AMD Secure Encrypted Virtualization-Secure Nested Paging (AMD SEV-SNP) settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmdSevSnp` | [AmdSevSnp](shapes-1.md#amdsevsnp) | no |  | Specifies whether AMD Secure Encrypted Virtualization-Secure Nested Paging (AMD SEV-SNP) is enabled or disabled for the Dedicated Host. If you don't specify a value, AMD SEV-SNP is `disabled`. |

### HostCpuOptionsRequest

- Kind: structure
- Contains the CPU configuration options for a Dedicated Host allocation request. Options include AMD Secure Encrypted Virtualization-Secure Nested Paging (AMD SEV-SNP) settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmdSevSnp` | [AmdSevSnp](shapes-1.md#amdsevsnp) | no |  | Specifies whether AMD Secure Encrypted Virtualization-Secure Nested Paging (AMD SEV-SNP) is enabled or disabled for the Dedicated Host. If you don't specify a value, AMD SEV-SNP is `disabled`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `ElasticGpuSpecificationResponse` says "Deprecated.".
- Deprecated: members of the data type `ElasticGpuSpecificationResponse`: the model description of `Type` says "Deprecated.".

## Related

- [README](README.md)
