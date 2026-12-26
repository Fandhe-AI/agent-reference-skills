---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 4/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L83815-L83825 (shape `ImageBlockPublicAccessEnabledState`, lines 83815-83825 of the model file, verbatim):

```json
    "com.amazonaws.ec2#ImageBlockPublicAccessEnabledState": {
      "type": "enum",
      "members": {
        "block_new_sharing": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "block-new-sharing"
          }
        }
      }
    },
```

## Options / Props

### ActiveInstance

- Kind: structure
- Describes a running instance in a Spot Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `InstanceType` | string | no |  | The instance type. |
| `SpotInstanceRequestId` | string | no |  | The ID of the Spot Instance request. |
| `InstanceHealth` | [InstanceHealthStatus](shapes-4.md#instancehealthstatus) | no |  | The health status of the instance. If the status of either the instance status check or the system status check is `impaired`, the health status of the instance is `unhealthy`. Otherwise, the health status is `healthy`. |

### AvailableCapacity

- Kind: structure
- The capacity information for instances that can be launched onto the Dedicated Host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailableInstanceCapacity` | list<[InstanceCapacity](shapes-4.md#instancecapacity)> | no |  | The number of instances that can be launched onto the Dedicated Host depending on the host's available capacity. For Dedicated Hosts that support multiple instance types, this parameter represents the number of instances for each instance size that is supported on the host. |
| `AvailableVCpus` | integer | no |  | The number of vCPUs available for launching instances onto the Dedicated Host. |

### HostInstance

- Kind: structure
- Describes an instance running on a Dedicated Host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of instance that is running on the Dedicated Host. |
| `InstanceType` | string | no |  | The instance type (for example, `m3.medium`) of the running instance. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the instance. |

### HostMaintenance

- Kind: enum

| Value | Description |
|---|---|
| `on` |  |
| `off` |  |

### HostProperties

- Kind: structure
- Describes the properties of a Dedicated Host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cores` | integer | no |  | The number of cores on the Dedicated Host. |
| `InstanceType` | string | no |  | The instance type supported by the Dedicated Host. For example, `m5.large`. If the host supports multiple instance types, no instanceType is returned. |
| `InstanceFamily` | string | no |  | The instance family supported by the Dedicated Host. For example, `m5`. |
| `Sockets` | integer | no |  | The number of sockets on the Dedicated Host. |
| `TotalVCpus` | integer | no |  | The total number of vCPUs on the Dedicated Host. |

### HostRecovery

- Kind: enum

| Value | Description |
|---|---|
| `on` |  |
| `off` |  |

### HostTenancy

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `dedicated` |  |
| `host` |  |

### HostnameType

- Kind: enum

| Value | Description |
|---|---|
| `ip-name` |  |
| `resource-name` |  |

### HttpTokensEnforcedState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### HttpTokensState

- Kind: enum

| Value | Description |
|---|---|
| `optional` |  |
| `required` |  |

### HypervisorType

- Kind: enum

| Value | Description |
|---|---|
| `ovm` |  |
| `xen` |  |

### IKEVersionsListValue

- Kind: structure
- The internet key exchange (IKE) version permitted for the VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The IKE version. |

### IKEVersionsRequestListValue

- Kind: structure
- The IKE version that is permitted for the VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The IKE version. |

### IamInstanceProfile

- Kind: structure
- Describes an IAM instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the instance profile. |
| `Id` | string | no |  | The ID of the instance profile. |

### IamInstanceProfileAssociation

- Kind: structure
- Describes an association between an IAM instance profile and an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The ID of the association. |
| `InstanceId` | string | no |  | The ID of the instance. |
| `IamInstanceProfile` | [IamInstanceProfile](shapes-4.md#iaminstanceprofile) | no |  | The IAM instance profile. |
| `State` | [IamInstanceProfileAssociationState](shapes-4.md#iaminstanceprofileassociationstate) | no |  | The state of the association. |
| `Timestamp` | timestamp | no |  | The time the IAM instance profile was associated with the instance. |

### IamInstanceProfileAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |

### IamInstanceProfileSpecification

- Kind: structure
- Describes an IAM instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the instance profile. |
| `Name` | string | no |  | The name of the instance profile. |

### IcmpTypeCode

- Kind: structure
- Describes the ICMP type and code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | integer | no |  | The ICMP code. A value of -1 means all codes for the specified ICMP type. |
| `Type` | integer | no |  | The ICMP type. A value of -1 means all types. |

### IdFormat

- Kind: structure
- Describes the ID format for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Deadline` | timestamp | no |  | The date in UTC at which you are permanently switched over to using longer IDs. If a deadline is not yet available for this resource type, this field is not returned. |
| `Resource` | string | no |  | The type of resource. |
| `UseLongIds` | boolean | no |  | Indicates whether longer IDs (17-character IDs) are enabled for the resource. |

### Igmpv2SupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### IgwFirewall

- Kind: structure
- Describes the Automated Internet Firewall that inspects traffic for an internet gateway or egress-only internet gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | no |  | The ARN of the firewall that inspects traffic for this route. |
| `Status` | [FirewallOnboardingStatus](shapes-3.md#firewallonboardingstatus) | no |  | The status of the firewall that inspects traffic for this route. Uses the same values as `NetworkFirewallAssociation$firewallOnboardingStatus`: `active`, `disabling`, or `pending`. |

### ImageAncestryEntry

- Kind: structure
- Information about a single AMI in the ancestry chain and its source (parent) AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | no |  | The date and time when this AMI was created. |
| `ImageId` | string | no |  | The ID of this AMI. |
| `ImageOwnerAlias` | string | no |  | The owner alias (`amazon` \| `aws-backup-vault` \| `aws-marketplace` ) of this AMI, if one is assigned. Otherwise, the value is `null`. |
| `SourceImageId` | string | no |  | The ID of the parent AMI. |
| `SourceImageRegion` | string | no |  | The Amazon Web Services Region of the parent AMI. |

### ImageAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `description` |  |
| `kernel` |  |
| `ramdisk` |  |
| `launchPermission` |  |
| `productCodes` |  |
| `blockDeviceMapping` |  |
| `sriovNetSupport` |  |
| `bootMode` |  |
| `tpmSupport` |  |
| `uefiData` |  |
| `lastLaunchedTime` |  |
| `imdsSupport` |  |
| `deregistrationProtection` |  |

### ImageBlockPublicAccessEnabledState

- Kind: enum

| Value | Description |
|---|---|
| `block-new-sharing` |  |

### ImageMetadata

- Kind: structure
- Information about the AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | no |  | The ID of the AMI. |
| `Name` | string | no |  | The name of the AMI. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the AMI. |
| `State` | [ImageState](shapes-4.md#imagestate) | no |  | The current state of the AMI. If the state is `available`, the AMI is successfully registered and can be used to launch an instance. |
| `ImageOwnerAlias` | string | no |  | The alias of the AMI owner.<br>Valid values: `amazon` \| `aws-backup-vault` \| `aws-marketplace` |
| `CreationDate` | string | no |  | The date and time the AMI was created. |
| `DeprecationTime` | string | no |  | The deprecation date and time of the AMI, in UTC, in the following format: YYYY-MM-DDTHH:MM:SSZ. |
| `ImageAllowed` | boolean | no |  | If `true`, the AMI satisfies the criteria for Allowed AMIs and can be discovered and used in the account. If `false`, the AMI can't be discovered or used in the account.<br>For more information, see [Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html) in Amazon EC2 User Guide. |
| `IsPublic` | boolean | no |  | Indicates whether the AMI has public launch permissions. A value of `true` means this AMI has public launch permissions, while `false` means it has only implicit (AMI owner) or explicit (shared with your account) launch permissions. |
| `ImageWatermarks` | list<[ImageWatermark](shapes-4.md#imagewatermark)> | no |  | The watermarks attached to the AMI. |

### ImageRecycleBinInfo

- Kind: structure
- Information about an AMI that is currently in the Recycle Bin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | no |  | The ID of the AMI. |
| `Name` | string | no |  | The name of the AMI. |
| `Description` | string | no |  | The description of the AMI. |
| `RecycleBinEnterTime` | timestamp | no |  | The date and time when the AMI entered the Recycle Bin. |
| `RecycleBinExitTime` | timestamp | no |  | The date and time when the AMI is to be permanently deleted from the Recycle Bin. |

### ImageReference

- Kind: structure
- A resource that is referencing an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | no |  | The ID of the referenced image. |
| `ResourceType` | [ImageReferenceResourceType](shapes-4.md#imagereferenceresourcetype) | no |  | The type of resource referencing the image. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource referencing the image. |

### ImageReferenceOptionName

- Kind: enum

| Value | Description |
|---|---|
| `state-name` |  |
| `version-depth` |  |

### ImageReferenceResourceType

- Kind: enum

| Value | Description |
|---|---|
| `ec2:Instance` |  |
| `ec2:LaunchTemplate` |  |
| `ssm:Parameter` |  |
| `imagebuilder:ImageRecipe` |  |
| `imagebuilder:ContainerRecipe` |  |

### ImageState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `invalid` |  |
| `deregistered` |  |
| `transient` |  |
| `failed` |  |
| `error` |  |
| `disabled` |  |

### ImageTypeValues

- Kind: enum

| Value | Description |
|---|---|
| `machine` |  |
| `kernel` |  |
| `ramdisk` |  |

### ImageUsageReportEntry

- Kind: structure
- A single entry in an image usage report, detailing how an image is being used by a specific Amazon Web Services account and resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The type of resource (`ec2:Instance` \| `ec2:LaunchTemplate` \| `imagebuilder:ImageRecipe` \| `imagebuilder:ContainerRecipe`). |
| `ReportId` | string | no |  | The ID of the report. |
| `UsageCount` | long | no |  | The number of times resources of this type reference this image in the account. |
| `AccountId` | string | no |  | The ID of the account that uses the image. |
| `ImageId` | string | no |  | The ID of the image. |
| `ReportCreationTime` | timestamp | no |  | The date and time the report creation was initiated. |

### ImageUsageResourceType

- Kind: structure
- A resource type to include in the report. Associated options can also be specified if the resource type is a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The resource type.<br>Valid values: `ec2:Instance` \| `ec2:LaunchTemplate` \| `imagebuilder:ImageRecipe` \| `imagebuilder:ContainerRecipe` |
| `ResourceTypeOptions` | list<[ImageUsageResourceTypeOption](shapes-4.md#imageusageresourcetypeoption)> | no |  | The options that affect the scope of the report. Valid only when `ResourceType` is `ec2:LaunchTemplate`. |

### ImageUsageResourceTypeOption

- Kind: structure
- The options that affect the scope of the report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionName` | string | no |  | The name of the option. |
| `OptionValues` | list<string> | no |  | The number of launch template versions to check. |

### ImageUsageResourceTypeOptionRequest

- Kind: structure
- The options that affect the scope of the report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionName` | string | no |  | The name of the option.<br>Valid value: `version-depth` - The number of launch template versions to check. |
| `OptionValues` | list<string> | no |  | A value for the specified option.<br>Valid values: Integers between `1` and `10000`<br>Default: `20` |

### ImageUsageResourceTypeRequest

- Kind: structure
- A resource type to include in the report. Associated options can also be specified if the resource type is a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The resource type.<br>Valid values: `ec2:Instance` \| `ec2:LaunchTemplate` \| `imagebuilder:ImageRecipe` \| `imagebuilder:ContainerRecipe` |
| `ResourceTypeOptions` | list<[ImageUsageResourceTypeOptionRequest](shapes-4.md#imageusageresourcetypeoptionrequest)> | no |  | The options that affect the scope of the report. Valid only when `ResourceType` is `ec2:LaunchTemplate`. |

### ImageWatermark

- Kind: structure
- Describes a watermark attached to an AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WatermarkKey` | string | no |  | The watermark identifier, in `accountId:watermarkName` format (for example, `123456789012:approvedAmi`). The `accountId` portion is the Amazon Web Services account ID of the watermark creator. The `watermarkName` portion is customer-provided. |
| `SourceImageRegion` | string | no |  | The Region where the watermark was originally attached. |
| `SourceImageId` | string | no |  | The ID of the AMI to which the watermark was originally attached. |
| `SourceImageCreationTime` | timestamp | no |  | The creation date of the source AMI, in the following format: YYYY-MM-DDTHH:MM:SS.ssssss+HH:MM. |
| `WatermarkCreationTime` | timestamp | no |  | The date and time the watermark was attached to the AMI, in the following format: YYYY-MM-DDTHH:MM:SS.ssssss+HH:MM. |

### ImageWatermarkFilterRequest

- Kind: structure
- The watermark filter criteria for an allowed image. Each entry can specify one or more fields. All specified fields must match the same watermark on the image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WatermarkKey` | string | no |  | The `accountId:name` of the watermark. Supports wildcards (`*`, `?`). |
| `SourceImageRegion` | string | no |  | The Region where the watermark was originally created. Supports wildcards (`*`, `?`). |
| `MaximumDaysSinceSourceImageCreated` | integer | no |  | The maximum number of days that have elapsed since the source image was created.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaximumDaysSinceWatermarkCreated` | integer | no |  | The maximum number of days that have elapsed since the watermark was attached to the image.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |

### ImageWatermarkFilterResponse

- Kind: structure
- The watermark filter criteria for an allowed image. Each entry can specify one or more fields. All specified fields must match the same watermark on the image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WatermarkKey` | string | no |  | The `accountId:name` of the watermark. Supports wildcards (`*`, `?`). |
| `SourceImageRegion` | string | no |  | The Region where the watermark was originally created. Supports wildcards (`*`, `?`). |
| `MaximumDaysSinceSourceImageCreated` | integer | no |  | The maximum number of days that have elapsed since the source image was created.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaximumDaysSinceWatermarkCreated` | integer | no |  | The maximum number of days that have elapsed since the watermark was attached to the image.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |

### ImdsSupportValues

- Kind: enum

| Value | Description |
|---|---|
| `v2.0` |  |

### ImportImageLicenseConfigurationRequest

- Kind: structure
- The request information of license configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | no |  | The ARN of a license configuration. |

### ImportImageLicenseConfigurationResponse

- Kind: structure
- The response information for license configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | no |  | The ARN of a license configuration. |

### ImportInstanceVolumeDetailItem

- Kind: structure
- Describes an import volume task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone where the resulting instance will reside. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the resulting instance will reside. |
| `BytesConverted` | long | no |  | The number of bytes converted so far. |
| `Description` | string | no |  | A description of the task. |
| `Image` | [DiskImageDescription](shapes-2.md#diskimagedescription) | no |  | The image. |
| `Status` | string | no |  | The status of the import of this particular disk image. |
| `StatusMessage` | string | no |  | The status information or errors related to the disk image. |
| `Volume` | [DiskImageVolumeDescription](shapes-2.md#diskimagevolumedescription) | no |  | The volume. |

### ImportVolumeTaskDetails

- Kind: structure
- Describes an import volume task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone where the resulting volume will reside. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the resulting volume will reside. |
| `BytesConverted` | long | no |  | The number of bytes converted so far. |
| `Description` | string | no |  | The description you provided when starting the import volume task. |
| `Image` | [DiskImageDescription](shapes-2.md#diskimagedescription) | no |  | The image. |
| `Volume` | [DiskImageVolumeDescription](shapes-2.md#diskimagevolumedescription) | no |  | The volume. |

### InferenceAcceleratorInfo

- Kind: structure
- Note:<br>Amazon Elastic Inference is no longer available.<br>Describes the Inference accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Accelerators` | list<[InferenceDeviceInfo](shapes-4.md#inferencedeviceinfo)> | no |  | Describes the Inference accelerators for the instance type. |
| `TotalInferenceMemoryInMiB` | integer | no |  | The total size of the memory for the inference accelerators for the instance type, in MiB. |

### InferenceDeviceInfo

- Kind: structure
- Note:<br>Amazon Elastic Inference is no longer available.<br>Describes the Inference accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of Inference accelerators for the instance type. |
| `Name` | string | no |  | The name of the Inference accelerator. |
| `Manufacturer` | string | no |  | The manufacturer of the Inference accelerator. |
| `MemoryInfo` | [InferenceDeviceMemoryInfo](shapes-4.md#inferencedevicememoryinfo) | no |  | Describes the memory available to the inference accelerator. |

### InferenceDeviceMemoryInfo

- Kind: structure
- Note:<br>Amazon Elastic Inference is no longer available.<br>Describes the memory available to the inference accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMiB` | integer | no |  | The size of the memory available to the inference accelerator, in MiB. |

### IngestionStatus

- Kind: enum

| Value | Description |
|---|---|
| `initial-ingestion-in-progress` |  |
| `ingestion-complete` |  |
| `ingestion-failed` |  |

### InitializationStatusDetails

- Kind: structure
- Information about the volume initialization. For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitializationType` | [InitializationType](shapes-4.md#initializationtype) | no |  | The method used for volume initialization. Possible values include:<br>- `default` - Volume initialized using the default volume initialization rate or fast snapshot restore.<br>- `provisioned-rate` - Volume initialized using an Amazon EBS Provisioned Rate for Volume Initialization.<br>- `volume-copy` - Volume copy initialized at the rate for volume copies. |
| `Progress` | long | no |  | The current volume initialization progress as a percentage (0-100). Returns `100` when volume initialization has completed. |
| `EstimatedTimeToCompleteInSeconds` | long | no |  | The estimated remaining time, in seconds, for volume initialization to complete. Returns `0` when volume initialization has completed.<br>Only available for volumes created with Amazon EBS Provisioned Rate for Volume Initialization. |

### InitializationType

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `provisioned-rate` |  |
| `volume-copy` |  |

### InstanceAttachmentEnaSrdSpecification

- Kind: structure
- ENA Express uses Amazon Web Services Scalable Reliable Datagram (SRD) technology to increase the maximum bandwidth used per stream and minimize tail latency of network traffic between EC2 instances. With ENA Express, you can communicate between two EC2 instances in the same subnet within the same account, or in different accounts. Both sending and receiving instances must have ENA Express enabled.<br>To improve the reliability of network packet delivery, ENA Express reorders network packets on the receiving end by default. However, some UDP-based applications are designed to handle network packets that are out of order to reduce the overhead for packet delivery at the network layer. When ENA Express is enabled, you can specify whether UDP network traffic uses it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdEnabled` | boolean | no |  | Indicates whether ENA Express is enabled for the network interface. |
| `EnaSrdUdpSpecification` | [InstanceAttachmentEnaSrdUdpSpecification](shapes-4.md#instanceattachmentenasrdudpspecification) | no |  | Configures ENA Express for UDP network traffic. |

### InstanceAttachmentEnaSrdUdpSpecification

- Kind: structure
- ENA Express is compatible with both TCP and UDP transport protocols. When it's enabled, TCP traffic automatically uses it. However, some UDP-based applications are designed to handle network packets that are out of order, without a need for retransmission, such as live video broadcasting or other near-real-time applications. For UDP traffic, you can specify whether to use ENA Express, based on your application environment needs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdUdpEnabled` | boolean | no |  | Indicates whether UDP traffic to and from the instance uses ENA Express. To specify this setting, you must first enable ENA Express. |

### InstanceAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `instanceType` |  |
| `kernel` |  |
| `ramdisk` |  |
| `userData` |  |
| `disableApiTermination` |  |
| `instanceInitiatedShutdownBehavior` |  |
| `rootDeviceName` |  |
| `blockDeviceMapping` |  |
| `productCodes` |  |
| `sourceDestCheck` |  |
| `groupSet` |  |
| `ebsOptimized` |  |
| `sriovNetSupport` |  |
| `enaSupport` |  |
| `enclaveOptions` |  |
| `disableApiStop` |  |

### InstanceAutoRecoveryState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `default` |  |

### InstanceBandwidthWeighting

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `vpc-1` |  |
| `ebs-1` |  |

### InstanceBlockDeviceMappingSpecification

- Kind: structure
- Describes a block device mapping entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no |  | The device name. For available device names, see [Device names for volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/device_naming.html). |
| `Ebs` | [EbsInstanceBlockDeviceSpecification](shapes-3.md#ebsinstanceblockdevicespecification) | no |  | Parameters used to automatically set up EBS volumes when the instance is launched. |
| `VirtualName` | string | no |  | The virtual device name. |
| `NoDevice` | string | no |  | Suppresses the specified device included in the block device mapping. |

### InstanceBootModeValues

- Kind: enum

| Value | Description |
|---|---|
| `legacy-bios` |  |
| `uefi` |  |

### InstanceCapacity

- Kind: structure
- Information about the number of instances that can be launched onto the Dedicated Host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailableCapacity` | integer | no |  | The number of instances that can be launched onto the Dedicated Host based on the host's available capacity. |
| `InstanceType` | string | no |  | The instance type supported by the Dedicated Host. |
| `TotalCapacity` | integer | no |  | The total number of instances that can be launched onto the Dedicated Host if there are no instances running on it. |

### InstanceConnectEndpointDnsNames

- Kind: structure
- The DNS names of the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsName` | string | no |  | The DNS name of the EC2 Instance Connect Endpoint. |
| `FipsDnsName` | string | no |  | The Federal Information Processing Standards (FIPS) compliant DNS name of the EC2 Instance Connect Endpoint. |

### InstanceConnectEndpointPublicDnsNames

- Kind: structure
- The public DNS names of the endpoint, including IPv4-only and dualstack DNS names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4` | [InstanceConnectEndpointDnsNames](shapes-4.md#instanceconnectendpointdnsnames) | no |  | The IPv4-only DNS name of the EC2 Instance Connect Endpoint. |
| `Dualstack` | [InstanceConnectEndpointDnsNames](shapes-4.md#instanceconnectendpointdnsnames) | no |  | The dualstack DNS name of the EC2 Instance Connect Endpoint. A dualstack DNS name supports connections from both IPv4 and IPv6 clients. |

### InstanceCreditSpecification

- Kind: structure
- Describes the credit option for CPU usage of a burstable performance instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `CpuCredits` | string | no |  | The credit option for CPU usage of the instance.<br>Valid values: `standard` \| `unlimited` |

### InstanceCreditSpecificationRequest

- Kind: structure
- Describes the credit option for CPU usage of a burstable performance instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance. |
| `CpuCredits` | string | no |  | The credit option for CPU usage of the instance.<br>Valid values: `standard` \| `unlimited`<br>T3 instances with `host` tenancy do not support the `unlimited` CPU credit option. |

### InstanceEventWindowState

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `deleting` |  |
| `active` |  |
| `deleted` |  |

### InstanceEventWindowStateChange

- Kind: structure
- The state of the event window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceEventWindowId` | string | no |  | The ID of the event window. |
| `State` | [InstanceEventWindowState](shapes-4.md#instanceeventwindowstate) | no |  | The current state of the event window. |

### InstanceExportDetails

- Kind: structure
- Describes an instance to export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the resource being exported. |
| `TargetEnvironment` | [ExportEnvironment](shapes-3.md#exportenvironment) | no |  | The target virtualization environment. |

### InstanceFlexCostAllocationPolicyDocument

- Kind: structure
- Describes the cost allocation policy document for EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportingGranularity` | list<[FlexCostAllocationReportingGranularity](shapes-3.md#flexcostallocationreportinggranularity)> | yes | length 1..1 | The resource granularity level at which networking costs are allocated. This parameter is required. Specify exactly one value. Valid values are `eni`, `ec2`, `subnet`, `vpc`, `account`, and `cidr`. |
| `Dimensions` | list<[FlexCostAllocationCostDimension](shapes-3.md#flexcostallocationcostdimension)> | yes | length 1..2 | The cost dimensions to report. This parameter is required. The only valid value is `data-transfer`. |
| `CidrRangeSpecifications` | [FlexCostAllocationCidrRangeSpecifications](shapes-3.md#flexcostallocationcidrrangespecifications) | no |  | The CIDR range mappings to use for cost allocation. Specify this value when `ReportingGranularity` is `cidr`, and omit it otherwise. |

### InstanceGeneration

- Kind: enum

| Value | Description |
|---|---|
| `current` |  |
| `previous` |  |

### InstanceHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `healthy` |  |
| `unhealthy` |  |

### InstanceInterruptionBehavior

- Kind: enum

| Value | Description |
|---|---|
| `hibernate` |  |
| `stop` |  |
| `terminate` |  |

### InstanceIpv4Prefix

- Kind: structure
- Information about an IPv4 prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefix` | string | no |  | One or more IPv4 prefixes assigned to the network interface. |

### InstanceIpv6Address

- Kind: structure
- Describes an IPv6 address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |
| `IsPrimaryIpv6` | boolean | no |  | Determines if an IPv6 address associated with a network interface is the primary IPv6 address. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. For more information, see [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |

### InstanceIpv6AddressRequest

- Kind: structure
- Describes an IPv6 address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |

### InstanceIpv6Prefix

- Kind: structure
- Information about an IPv6 prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Prefix` | string | no |  | One or more IPv6 prefixes assigned to the network interface. |

### InstanceLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `spot` |  |
| `on-demand` |  |
| `interruptible-capacity-reservation` |  |
| `capacity-block` |  |

### InstanceLifecycleType

- Kind: enum

| Value | Description |
|---|---|
| `spot` |  |
| `scheduled` |  |
| `capacity-block` |  |
| `interruptible-capacity-reservation` |  |

### InstanceMaintenanceOptions

- Kind: structure
- The maintenance options for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoRecovery` | [InstanceAutoRecoveryState](shapes-4.md#instanceautorecoverystate) | no |  | Provides information on the current automatic recovery behavior of your instance. |
| `RebootMigration` | [InstanceRebootMigrationState](shapes-4.md#instancerebootmigrationstate) | no |  | Specifies whether to attempt reboot migration during a user-initiated reboot of an instance that has a scheduled `system-reboot` event:<br>- `default` - Amazon EC2 attempts to migrate the instance to new hardware (reboot migration). If successful, the `system-reboot` event is cleared. If unsuccessful, an in-place reboot occurs and the event remains scheduled.<br>- `disabled` - Amazon EC2 keeps the instance on the same hardware (in-place reboot). The `system-reboot` event remains scheduled.<br>This setting only applies to supported instances that have a scheduled reboot event. For more information, see [Enable or disable reboot migration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/schedevents_actions_reboot.html#reboot-migration) in the Amazon EC2 User Guide. |

### InstanceMaintenanceOptionsRequest

- Kind: structure
- The maintenance options for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoRecovery` | [InstanceAutoRecoveryState](shapes-4.md#instanceautorecoverystate) | no |  | Disables the automatic recovery behavior of your instance or sets it to default. For more information, see [Simplified automatic recovery](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html#instance-configuration-recovery). |

### InstanceMatchCriteria

- Kind: enum

| Value | Description |
|---|---|
| `open` |  |
| `targeted` |  |

### InstanceMetadataEndpointState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### InstanceMetadataOptionsRequest

- Kind: structure
- The metadata options for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpTokens` | [HttpTokensState](shapes-4.md#httptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` - IMDSv2 is optional, which means that you can use either IMDSv2 or IMDSv1.<br>- `required` - IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2.<br>Default:<br>- If the value of `ImdsSupport` for the Amazon Machine Image (AMI) for your instance is `v2.0` and the account level default is set to `no-preference`, the default is `required`.<br>- If the value of `ImdsSupport` for the Amazon Machine Image (AMI) for your instance is `v2.0`, but the account level default is set to `V1 or V2`, the default is `optional`.<br>The default value can also be affected by other combinations of parameters. For more information, see [Order of precedence for instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html#instance-metadata-options-order-of-precedence) in the Amazon EC2 User Guide. |
| `HttpPutResponseHopLimit` | integer | no |  | The maximum number of hops that the metadata token can travel.<br>Possible values: Integers from 1 to 64 |
| `HttpEndpoint` | [InstanceMetadataEndpointState](shapes-4.md#instancemetadataendpointstate) | no |  | Enables or disables the HTTP metadata endpoint on your instances.<br>If you specify a value of `disabled`, you cannot access your instance metadata.<br>Default: `enabled` |
| `HttpProtocolIpv6` | [InstanceMetadataProtocolState](shapes-4.md#instancemetadataprotocolstate) | no |  | Enables or disables the IPv6 endpoint for the instance metadata service.<br>Default: `disabled` |
| `InstanceMetadataTags` | [InstanceMetadataTagsState](shapes-4.md#instancemetadatatagsstate) | no |  | Set to `enabled` to allow access to instance tags from the instance metadata. Set to `disabled` to turn off access to instance tags from the instance metadata. For more information, see [View tags for your EC2 instances using instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-tags-in-IMDS.html).<br>Default: `disabled` |

### InstanceMetadataOptionsResponse

- Kind: structure
- The metadata options for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [InstanceMetadataOptionsState](shapes-4.md#instancemetadataoptionsstate) | no |  | The state of the metadata option changes.<br>`pending` - The metadata options are being updated and the instance is not ready to process metadata traffic with the new selection.<br>`applied` - The metadata options have been successfully applied on the instance. |
| `HttpTokens` | [HttpTokensState](shapes-4.md#httptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` - IMDSv2 is optional, which means that you can use either IMDSv2 or IMDSv1.<br>- `required` - IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2. |
| `HttpPutResponseHopLimit` | integer | no |  | The maximum number of hops that the metadata token can travel.<br>Possible values: Integers from `1` to `64` |
| `HttpEndpoint` | [InstanceMetadataEndpointState](shapes-4.md#instancemetadataendpointstate) | no |  | Indicates whether the HTTP metadata endpoint on your instances is enabled or disabled.<br>If the value is `disabled`, you cannot access your instance metadata. |
| `HttpProtocolIpv6` | [InstanceMetadataProtocolState](shapes-4.md#instancemetadataprotocolstate) | no |  | Indicates whether the IPv6 endpoint for the instance metadata service is enabled or disabled.<br>Default: `disabled` |
| `InstanceMetadataTags` | [InstanceMetadataTagsState](shapes-4.md#instancemetadatatagsstate) | no |  | Indicates whether access to instance tags from the instance metadata is enabled or disabled. For more information, see [View tags for your EC2 instances using instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-tags-in-IMDS.html). |

### InstanceMetadataOptionsState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `applied` |  |

### InstanceMetadataProtocolState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### InstanceMetadataTagsState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### InstanceNetworkInterfaceAssociation

- Kind: structure
- Describes association information for an Elastic IP address (IPv4).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CarrierIp` | string | no |  | The carrier IP address associated with the network interface. |
| `CustomerOwnedIp` | string | no |  | The customer-owned IP address associated with the network interface. |
| `IpOwnerId` | string | no |  | The ID of the owner of the Elastic IP address. |
| `PublicDnsName` | string | no |  | The public DNS name. |
| `PublicIp` | string | no |  | The public IP address or Elastic IP address bound to the network interface. |

### InstanceNetworkInterfaceAttachment

- Kind: structure
- Describes a network interface attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachTime` | timestamp | no |  | The time stamp when the attachment initiated. |
| `AttachmentId` | string | no |  | The ID of the network interface attachment. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the network interface is deleted when the instance is terminated. |
| `DeviceIndex` | integer | no |  | The index of the device on the instance for the network interface attachment. |
| `Status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The attachment state. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `EnaSrdSpecification` | [InstanceAttachmentEnaSrdSpecification](shapes-4.md#instanceattachmentenasrdspecification) | no |  | Contains the ENA Express settings for the network interface that's attached to the instance. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues created with the instance. |

### InstanceNetworkPerformanceOptions

- Kind: structure
- With network performance options, you can adjust your bandwidth preferences to meet the needs of the workload that runs on your instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BandwidthWeighting` | [InstanceBandwidthWeighting](shapes-4.md#instancebandwidthweighting) | no |  | When you configure network bandwidth weighting, you can boost your baseline bandwidth for either networking or EBS by up to 25%. The total available baseline bandwidth for your instance remains the same. The default option uses the standard bandwidth configuration for your instance type. |

### InstanceNetworkPerformanceOptionsRequest

- Kind: structure
- Configure network performance options for your instance that are geared towards performance improvements based on the workload that it runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BandwidthWeighting` | [InstanceBandwidthWeighting](shapes-4.md#instancebandwidthweighting) | no |  | Specify the bandwidth weighting option to boost the associated type of baseline bandwidth, as follows:<br>default<br>This option uses the standard bandwidth configuration for your instance type.<br>vpc-1<br>This option boosts your networking baseline bandwidth and reduces your EBS baseline bandwidth.<br>ebs-1<br>This option boosts your EBS baseline bandwidth and reduces your networking baseline bandwidth. |

### InstancePrivateIpAddress

- Kind: structure
- Describes a private IPv4 address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Association` | [InstanceNetworkInterfaceAssociation](shapes-4.md#instancenetworkinterfaceassociation) | no |  | The association information for an Elastic IP address for the network interface. |
| `Primary` | boolean | no |  | Indicates whether this IPv4 address is the primary private IP address of the network interface. |
| `PrivateDnsName` | string | no |  | The private IPv4 DNS name. |
| `PrivateIpAddress` | string | no |  | The private IPv4 address of the network interface. |

### InstanceRebootMigrationState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `default` |  |

### InstanceSecondaryInterfaceAttachment

- Kind: structure
- Describes the attachment of a secondary interface to an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachTime` | timestamp | no |  | The timestamp when the attachment was created. |
| `AttachmentId` | string | no |  | The ID of the attachment. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the secondary interface is deleted when the instance is terminated.<br>The only supported value for this field is `true`. |
| `DeviceIndex` | integer | no |  | The device index of the secondary interface. |
| `Status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The attachment state. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues for the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |

### InstanceSecondaryInterfaceIpv6Address

- Kind: structure
- Describes an IPv6 address assigned to a secondary interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |

### InstanceSecondaryInterfaceIpv6AddressRequest

- Kind: structure
- Describes an IPv6 address to assign to a secondary interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |

### InstanceSecondaryInterfacePrivateIpAddress

- Kind: structure
- Describes a private IPv4 address for a secondary interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateIpAddress` | string | no |  | The private IPv4 address. |

### InstanceSecondaryInterfacePrivateIpAddressRequest

- Kind: structure
- Describes a private IPv4 address for a secondary interface request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateIpAddress` | string | yes |  | The private IPv4 address. |

### InstanceSpecification

- Kind: structure
- The instance details to specify which volumes should be snapshotted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The instance to specify which volumes should be snapshotted. |
| `ExcludeBootVolume` | boolean | no |  | Excludes the root volume from being snapshotted. |
| `ExcludeDataVolumeIds` | list<string> | no |  | The IDs of the data (non-root) volumes to exclude from the multi-volume snapshot set. If you specify the ID of the root volume, the request fails. To exclude the root volume, use ExcludeBootVolume.<br>You can specify up to 40 volume IDs per request. |

### InstanceState

- Kind: structure
- Describes the current state of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | integer | no |  | The state of the instance as a 16-bit unsigned integer.<br>The high byte is all of the bits between 2^8 and (2^16)-1, which equals decimal values between 256 and 65,535. These numerical values are used for internal purposes and should be ignored.<br>The low byte is all of the bits between 2^0 and (2^8)-1, which equals decimal values between 0 and 255.<br>The valid values for instance-state-code will all be in the range of the low byte and they are:<br>- `0` : `pending`<br>- `16` : `running`<br>- `32` : `shutting-down`<br>- `48` : `terminated`<br>- `64` : `stopping`<br>- `80` : `stopped`<br>You can ignore the high byte value by zeroing out all of the bits above 2^8 or 256 in decimal. |
| `Name` | [InstanceStateName](shapes-4.md#instancestatename) | no |  | The current state of the instance. |

### InstanceStateChange

- Kind: structure
- Describes an instance state change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `CurrentState` | [InstanceState](shapes-4.md#instancestate) | no |  | The current state of the instance. |
| `PreviousState` | [InstanceState](shapes-4.md#instancestate) | no |  | The previous state of the instance. |

### InstanceStateName

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `running` |  |
| `shutting-down` |  |
| `terminated` |  |
| `stopping` |  |
| `stopped` |  |

### InstanceStatusEvent

- Kind: structure
- Describes a scheduled event for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceEventId` | string | no |  | The ID of the event. |
| `Code` | [EventCode](shapes-3.md#eventcode) | no |  | The event code. |
| `Description` | string | no |  | A description of the event.<br>After a scheduled event is completed, it can still be described for up to a week. If the event has been completed, this description starts with the following text: [Completed]. |
| `NotAfter` | timestamp | no |  | The latest scheduled end time for the event. |
| `NotBefore` | timestamp | no |  | The earliest scheduled start time for the event. |
| `NotBeforeDeadline` | timestamp | no |  | The deadline for starting the event. |

### InstanceStorageEncryptionSupport

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `required` |  |

### InstanceStorageInfo

- Kind: structure
- Describes the instance store features that are supported by the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalSizeInGB` | long | no |  | The total size of the disks, in GB. |
| `Disks` | list<[DiskInfo](shapes-2.md#diskinfo)> | no |  | Describes the disks that are available for the instance type. |
| `NvmeSupport` | [EphemeralNvmeSupport](shapes-3.md#ephemeralnvmesupport) | no |  | Indicates whether non-volatile memory express (NVMe) is supported. |
| `EncryptionSupport` | [InstanceStorageEncryptionSupport](shapes-4.md#instancestorageencryptionsupport) | no |  | Indicates whether data is encrypted at rest. |

### InstanceTagNotificationAttribute

- Kind: structure
- Describes the registered tag keys for the current Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceTagKeys` | list<string> | no |  | The registered tag keys. |
| `IncludeAllTagsOfInstance` | boolean | no |  | Indicates wheter all tag keys in the current Region are registered to appear in scheduled event notifications. `true` indicates that all tag keys in the current Region are registered. |

### InstanceTopology

- Kind: structure
- Information about the instance topology.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The instance ID. |
| `InstanceType` | string | no |  | The instance type. |
| `GroupName` | string | no |  | The name of the placement group that the instance is in. |
| `NetworkNodes` | list<string> | no |  | The network nodes. The nodes are hashed based on your account. Instances from different accounts running under the same server will return a different hashed list of strings.<br>The value is `null` or empty if:<br>- The instance type is not supported.<br>- The instance is in a state other than `running`. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone or Local Zone that the instance is in. |
| `ZoneId` | string | no |  | The ID of the Availability Zone or Local Zone that the instance is in. |
| `CapacityBlockId` | string | no |  | The ID of the Capacity Block. This parameter is only supported for UltraServer instances and identifies instances within the UltraServer domain. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
