---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 14/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L154891-L154901 (shape `VirtualEdgeNetworkGatewayRouteInternetScope`, lines 154891-154901 of the model file, verbatim):

```json
    "com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteInternetScope": {
      "type": "enum",
      "members": {
        "city": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "city"
          }
        }
      }
    },
```

## Options / Props

### BlockDeviceMapping

- Kind: structure
- Describes a block device mapping, which defines the EBS volumes and instance store volumes to attach to an instance at launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ebs` | [EbsBlockDevice](shapes-14.md#ebsblockdevice) | no |  | Parameters used to automatically set up EBS volumes when the instance is launched. |
| `NoDevice` | string | no |  | To omit the device from the block device mapping, specify an empty string. When this property is specified, the device is removed from the block device mapping regardless of the assigned value. |
| `DeviceName` | string | no |  | The device name. For available device names, see [Device names for volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/device_naming.html). |
| `VirtualName` | string | no |  | The virtual device name (`ephemeral`N). Instance store volumes are numbered starting from 0. An instance type with 2 available instance store volumes can specify mappings for `ephemeral0` and `ephemeral1`. The number of available instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume.<br>NVMe instance store volumes are automatically enumerated and assigned a device name. Including them in your block device mapping has no effect.<br>Constraints: For M3 instances, you must specify instance store volumes in the block device mapping for the instance. When you launch an M3 instance, we ignore any instance store volumes specified in the block device mapping for the AMI. |

### BlockDeviceMappingResponse

- Kind: structure
- Describes a block device mapping, which defines the EBS volumes and instance store volumes to attach to an instance at launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no |  | The device name (for example, `/dev/sdh` or `xvdh`). |
| `VirtualName` | string | no |  | The virtual device name. |
| `Ebs` | [EbsBlockDeviceResponse](shapes-14.md#ebsblockdeviceresponse) | no |  | Parameters used to automatically set up EBS volumes when the instance is launched. |
| `NoDevice` | string | no |  | Suppresses the specified device included in the block device mapping. |

### CreateFleetError

- Kind: structure
- Describes the instances that could not be launched by the fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateAndOverrides` | [LaunchTemplateAndOverridesResponse](shapes-14.md#launchtemplateandoverridesresponse) | no |  | The launch templates and overrides that were used for launching the instances. The values that you specify in the Overrides replace the values in the launch template. |
| `Lifecycle` | [InstanceLifecycle](shapes-4.md#instancelifecycle) | no |  | Indicates if the instance that could not be launched was a Spot, On-Demand, Capacity Block for ML, or interruptible Capacity Reservation instance. If you are using `ReservedCapacityOptions` with `on-demand-capacity-reservation` in the `ReservationTypes` list, the value can also be `on-demand-capacity-reservation`. |
| `ErrorCode` | string | no |  | The error code that indicates why the instance could not be launched. For more information about error codes, see [Error codes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html). |
| `ErrorMessage` | string | no |  | The error message that describes why the instance could not be launched. For more information about error messages, see [Error codes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html). |

### CreateFleetInstance

- Kind: structure
- Describes the instances that were launched by the fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateAndOverrides` | [LaunchTemplateAndOverridesResponse](shapes-14.md#launchtemplateandoverridesresponse) | no |  | The launch templates and overrides that were used for launching the instances. The values that you specify in the Overrides replace the values in the launch template. |
| `Lifecycle` | [InstanceLifecycle](shapes-4.md#instancelifecycle) | no |  | Indicates if the instance that was launched is a Spot, On-Demand, Capacity Block for ML, or interruptible Capacity Reservation instance. |
| `InstanceIds` | list<string> | no |  | The IDs of the instances. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `Platform` | [PlatformValues](shapes-8.md#platformvalues) | no |  | The value is `windows` for Windows instances in an EC2 Fleet. Otherwise, the value is blank. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which the instance was launched. For example, `use2-az1`.<br>Supported only for fleets of type `instant`. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone in which the instance was launched. For example, `us-east-2a`.<br>Supported only for fleets of type `instant`. |
| `SubnetId` | string | no |  | The ID of the subnet in which the instance was launched.<br>Supported only for fleets of type `instant`. |

### DescribeFleetError

- Kind: structure
- Describes the instances that could not be launched by the fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateAndOverrides` | [LaunchTemplateAndOverridesResponse](shapes-14.md#launchtemplateandoverridesresponse) | no |  | The launch templates and overrides that were used for launching the instances. The values that you specify in the Overrides replace the values in the launch template. |
| `Lifecycle` | [InstanceLifecycle](shapes-4.md#instancelifecycle) | no |  | Indicates if the instance that could not be launched was a Spot, On-Demand, Capacity Block for ML, or interruptible Capacity Reservation instance. If you are using `ReservedCapacityOptions` with `on-demand-capacity-reservation` in the `ReservationTypes` list, the value can also be `on-demand-capacity-reservation`. |
| `ErrorCode` | string | no |  | The error code that indicates why the instance could not be launched. For more information about error codes, see [Error codes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html). |
| `ErrorMessage` | string | no |  | The error message that describes why the instance could not be launched. For more information about error messages, see [Error codes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html). |

### DescribeFleetsInstances

- Kind: structure
- Describes the instances that were launched by the fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateAndOverrides` | [LaunchTemplateAndOverridesResponse](shapes-14.md#launchtemplateandoverridesresponse) | no |  | The launch templates and overrides that were used for launching the instances. The values that you specify in the Overrides replace the values in the launch template. |
| `Lifecycle` | [InstanceLifecycle](shapes-4.md#instancelifecycle) | no |  | Indicates if the instance that was launched is a Spot, On-Demand, Capacity Block for ML, or interruptible Capacity Reservation instance. |
| `InstanceIds` | list<string> | no |  | The IDs of the instances. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `Platform` | [PlatformValues](shapes-8.md#platformvalues) | no |  | The value is `windows` for Windows instances in an EC2 Fleet. Otherwise, the value is blank. |

### DiskImage

- Kind: structure
- Describes a disk image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the disk image. |
| `Image` | [DiskImageDetail](shapes-2.md#diskimagedetail) | no |  | Information about the disk image. |
| `Volume` | [VolumeDetail](shapes-14.md#volumedetail) | no |  | Information about the volume. |

### EbsBlockDevice

- Kind: structure
- Describes a block device for an EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Indicates whether the EBS volume is deleted on instance termination. For more information, see [Preserving Amazon EBS volumes on instance termination](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/terminating-instances.html#preserving-volumes-on-termination) in the Amazon EC2 User Guide. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS). For `gp3`, `gp3a`, `io1`, `io2`, and `io2a` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting.<br>The following are the supported values for each volume type:<br>- `gp3`: 3,000 - 80,000 IOPS<br>- `gp3a`: 1,000 - 80,000 IOPS<br>- `io1`: 100 - 64,000 IOPS<br>- `io2`: 100 - 256,000 IOPS<br>- `io2a`: 100 - 256,000 IOPS<br>For `io2` and `io2a` volumes, you can achieve up to 256,000 IOPS on [instances built on the Nitro System](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#ec2-nitro-instances). On other instances, you can achieve performance up to 32,000 IOPS.<br>This parameter is required for `io1`, `io2`, and `io2a` volumes. The default for `gp3` and `gp3a` volumes is 3,000 IOPS. |
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. If you specify a snapshot, the default is the snapshot size. You can specify a volume size that is equal to or larger than the snapshot size.<br>The following are the supported sizes for each volume type:<br>- `gp2`: 1 - 16,384 GiB<br>- `gp3`: 1 - 65,536 GiB<br>- `gp3a`: 1 - 65,536 GiB<br>- `io1`: 4 - 16,384 GiB<br>- `io2`: 4 - 65,536 GiB<br>- `io2a`: 4 - 65,536 GiB<br>- `st1` and `sc1`: 125 - 16,384 GiB<br>- `standard`: 1 - 1024 GiB |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide. |
| `KmsKeyId` | string | no |  | Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS encryption.<br>This parameter is only supported on `BlockDeviceMapping` objects called by [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html), [RequestSpotFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotFleet.html), and [RequestSpotInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotInstances.html). |
| `Throughput` | integer | no |  | The throughput that the volume supports, in MiB/s.<br>This parameter is valid only for `gp3` and `gp3a` volumes.<br>Valid Range: Minimum value of 125. Maximum value of 2,000. |
| `OutpostArn` | string | no |  | The ARN of the Outpost on which the snapshot is stored.<br>This parameter is not supported when using [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html). |
| `AvailabilityZone` | string | no |  | The Availability Zone where the EBS volume will be created (for example, `us-east-1a`).<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both. If neither is specified, Amazon EC2 automatically selects an Availability Zone within the Region.<br>This parameter is not supported when using [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet.html), [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html), [DescribeImages](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeImages.html), [RequestSpotFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotFleet.html), [RequestSpotInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotInstances.html), and [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | The Multi-Availability Zone configuration for the volume. To create a Multi-Availability Zone volume, specify the configuration type and the standby Availability Zone. |
| `Encrypted` | boolean | no |  | Indicates whether the encryption state of an EBS volume is changed while being restored from a backing snapshot. The effect of setting the encryption state to `true` depends on the volume origin (new or from a snapshot), starting encryption state, ownership, and whether encryption by default is enabled. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html#encryption-parameters) in the Amazon EBS User Guide.<br>In no case can you remove encryption from an encrypted volume.<br>Encrypted volumes can only be attached to instances that support Amazon EBS encryption. For more information, see [Supported instance types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption-requirements.html#ebs-encryption_supported_instances).<br>This parameter is not returned by DescribeImageAttribute.<br>For CreateImage and RegisterImage, whether you can include this parameter, and the allowed values differ depending on the type of block device mapping you are creating.<br>- If you are creating a block device mapping for a new (empty) volume, you can include this parameter, and specify either `true` for an encrypted volume, or `false` for an unencrypted volume. If you omit this parameter, it defaults to `false` (unencrypted).<br>- If you are creating a block device mapping from an existing encrypted or unencrypted snapshot, you must omit this parameter. If you include this parameter, the request will fail, regardless of the value that you specify.<br>- If you are creating a block device mapping from an existing unencrypted volume, you can include this parameter, but you must specify `false`. If you specify `true`, the request will fail. In this case, we recommend that you omit the parameter.<br>- If you are creating a block device mapping from an existing encrypted volume, you can include this parameter, and specify either `true` or `false`. However, if you specify `false`, the parameter is ignored and the block device mapping is always encrypted. In this case, we recommend that you omit the parameter. |
| `VolumeInitializationRate` | integer | no |  | Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at which to download the snapshot blocks from Amazon S3 to the volume. This is also known as volume initialization. Specifying a volume initialization rate ensures that the volume is initialized at a predictable and consistent rate after creation. For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) in the Amazon EC2 User Guide.<br>This parameter is supported only for volumes created from snapshots. Omit this parameter if:<br>- You want to create the volume using fast snapshot restore. You must specify a snapshot that is enabled for fast snapshot restore. In this case, the volume is fully initialized at creation.<br>Note:<br>If you specify a snapshot that is enabled for fast snapshot restore and a volume initialization rate, the volume will be initialized at the specified rate instead of fast snapshot restore.<br>- You want to create a volume that is initialized at the default rate.<br>This parameter is not supported when using [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html) and [DescribeImages](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeImages.html).<br>Valid range: 100 - 300 MiB/s |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the EBS volume will be created (for example, `use1-az1`).<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both. If neither is specified, Amazon EC2 automatically selects an Availability Zone within the Region.<br>This parameter is not supported when using [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet.html), [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html), [DescribeImages](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeImages.html), [RequestSpotFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotFleet.html), [RequestSpotInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotInstances.html), and [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |
| `EbsCardIndex` | integer | no |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `VolumePlacement` | [VolumePlacement](shapes-15.md#volumeplacement) | no |  | Reserved for future use. |

### EbsBlockDeviceResponse

- Kind: structure
- Describes a block device for an EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Encrypted` | boolean | no |  | Indicates whether the volume is encrypted. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the volume is deleted on instance termination. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS). For `gp3`, `gp3a`, `io1`, `io2`, and `io2a` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting. |
| `Throughput` | integer | no |  | The throughput that the volume supports, in MiB/s. |
| `KmsKeyId` | string | no |  | Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS encryption. |
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiBs. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | The Multi-Availability Zone configuration of the volume. Returned only for Multi-Availability Zone volumes. |

### FleetBlockDeviceMappingRequest

- Kind: structure
- Describes a block device mapping, which defines the EBS volumes and instance store volumes to attach to an instance at launch.<br>To override a block device mapping specified in the launch template:<br>- Specify the exact same `DeviceName` here as specified in the launch template.<br>- Only specify the parameters you want to change.<br>- Any parameters you don't specify here will keep their original launch template values.<br>To add a new block device mapping:<br>- Specify a `DeviceName` that doesn't exist in the launch template.<br>- Specify all desired parameters here.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no |  | The device name (for example, `/dev/sdh` or `xvdh`). |
| `VirtualName` | string | no |  | The virtual device name (`ephemeralN`). Instance store volumes are numbered starting from 0. An instance type with 2 available instance store volumes can specify mappings for `ephemeral0` and `ephemeral1`. The number of available instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume.<br>NVMe instance store volumes are automatically enumerated and assigned a device name. Including them in your block device mapping has no effect.<br>Constraints: For M3 instances, you must specify instance store volumes in the block device mapping for the instance. When you launch an M3 instance, we ignore any instance store volumes specified in the block device mapping for the AMI. |
| `Ebs` | [FleetEbsBlockDeviceRequest](shapes-14.md#fleetebsblockdevicerequest) | no |  | Parameters used to automatically set up EBS volumes when the instance is launched. |
| `NoDevice` | string | no |  | To omit the device from the block device mapping, specify an empty string. When this property is specified, the device is removed from the block device mapping regardless of the assigned value. |

### FleetData

- Kind: structure
- Describes an EC2 Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivityStatus` | [FleetActivityStatus](shapes-3.md#fleetactivitystatus) | no |  | The progress of the EC2 Fleet.<br>For fleets of type `instant`, the status is `fulfilled` after all requests are placed, regardless of whether target capacity is met (this is the only possible status for `instant` fleets).<br>For fleets of type `request` or `maintain`, the status is `pending_fulfillment` after all requests are placed, `fulfilled` when the fleet size meets or exceeds target capacity, `pending_termination` while instances are terminating when fleet size is decreased, and `error` if there's an error. |
| `CreateTime` | timestamp | no |  | The creation date and time of the EC2 Fleet. |
| `FleetId` | string | no |  | The ID of the EC2 Fleet. |
| `FleetState` | [FleetStateCode](shapes-3.md#fleetstatecode) | no |  | The state of the EC2 Fleet. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html).<br>Constraints: Maximum 64 ASCII characters |
| `ExcessCapacityTerminationPolicy` | [FleetExcessCapacityTerminationPolicy](shapes-3.md#fleetexcesscapacityterminationpolicy) | no |  | Indicates whether running instances should be terminated if the target capacity of the EC2 Fleet is decreased below the current size of the EC2 Fleet.<br>Supported only for fleets of type `maintain`. |
| `FulfilledCapacity` | double | no |  | The number of units fulfilled by this request compared to the set target capacity. |
| `FulfilledOnDemandCapacity` | double | no |  | The number of units fulfilled by this request compared to the set target On-Demand capacity. |
| `LaunchTemplateConfigs` | list<[FleetLaunchTemplateConfig](shapes-14.md#fleetlaunchtemplateconfig)> | no |  | The launch template and overrides. |
| `TargetCapacitySpecification` | [TargetCapacitySpecification](shapes-12.md#targetcapacityspecification) | no |  | The number of units to request. You can choose to set the target capacity in terms of instances or a performance characteristic that is important to your application workload, such as vCPUs, memory, or I/O. If the request type is `maintain`, you can specify a target capacity of 0 and add capacity later. |
| `TerminateInstancesWithExpiration` | boolean | no |  | Indicates whether running instances should be terminated when the EC2 Fleet expires. |
| `Type` | [FleetType](shapes-3.md#fleettype) | no |  | The type of request. Indicates whether the EC2 Fleet only `requests` the target capacity, or also attempts to `maintain` it. If you request a certain target capacity, EC2 Fleet only places the required requests; it does not attempt to replenish instances if capacity is diminished, and it does not submit requests in alternative capacity pools if capacity is unavailable. To maintain a certain target capacity, EC2 Fleet places the required requests to meet this target capacity. It also automatically replenishes any interrupted Spot Instances. Default: `maintain`. |
| `ValidFrom` | timestamp | no |  | The start date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). The default is to start fulfilling the request immediately. |
| `ValidUntil` | timestamp | no |  | The end date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). At this point, no new instance requests are placed or able to fulfill the request. The default end date is 7 days from the current date. |
| `ReplaceUnhealthyInstances` | boolean | no |  | Indicates whether EC2 Fleet should replace unhealthy Spot Instances. Supported only for fleets of type `maintain`. For more information, see [EC2 Fleet health checks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-ec2-fleet.html#ec2-fleet-health-checks) in the Amazon EC2 User Guide. |
| `SpotOptions` | [SpotOptions](shapes-10.md#spotoptions) | no |  | The configuration of Spot Instances in an EC2 Fleet. |
| `OnDemandOptions` | [OnDemandOptions](shapes-8.md#ondemandoptions) | no |  | The allocation strategy of On-Demand Instances in an EC2 Fleet. |
| `ReservedCapacityOptions` | [ReservedCapacityOptions](shapes-9.md#reservedcapacityoptions) | no |  | Defines EC2 Fleet preferences for utilizing reserved capacity when DefaultTargetCapacityType is set to `reserved-capacity`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for an EC2 Fleet resource. |
| `Errors` | list<[DescribeFleetError](shapes-14.md#describefleeterror)> | no |  | Information about the instances that could not be launched by the fleet. Valid only when Type is set to `instant`. |
| `Instances` | list<[DescribeFleetsInstances](shapes-14.md#describefleetsinstances)> | no |  | Information about the instances that were launched by the fleet. Valid only when Type is set to `instant`. |
| `Context` | string | no |  | Reserved. |

### FleetEbsBlockDeviceRequest

- Kind: structure
- Describes a block device for an EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Encrypted` | boolean | no |  | Indicates whether the encryption state of an EBS volume is changed while being restored from a backing snapshot. The effect of setting the encryption state to `true` depends on the volume origin (new or from a snapshot), starting encryption state, ownership, and whether encryption by default is enabled. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.<br>In no case can you remove encryption from an encrypted volume.<br>Encrypted volumes can only be attached to instances that support Amazon EBS encryption. For more information, see [Supported instance types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption-requirements.html#ebs-encryption_supported_instances).<br>This parameter is not returned by [DescribeImageAttribute](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeImageAttribute).<br>For [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage) and [RegisterImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RegisterImage), whether you can include this parameter, and the allowed values differ depending on the type of block device mapping you are creating.<br>- If you are creating a block device mapping for a new (empty) volume, you can include this parameter, and specify either `true` for an encrypted volume, or `false` for an unencrypted volume. If you omit this parameter, it defaults to `false` (unencrypted).<br>- If you are creating a block device mapping from an existing encrypted or unencrypted snapshot, you must omit this parameter. If you include this parameter, the request will fail, regardless of the value that you specify.<br>- If you are creating a block device mapping from an existing unencrypted volume, you can include this parameter, but you must specify `false`. If you specify `true`, the request will fail. In this case, we recommend that you omit the parameter.<br>- If you are creating a block device mapping from an existing encrypted volume, you can include this parameter, and specify either `true` or `false`. However, if you specify `false`, the parameter is ignored and the block device mapping is always encrypted. In this case, we recommend that you omit the parameter. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the EBS volume is deleted on instance termination. For more information, see [Preserve data when an instance is terminated](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/preserving-volumes-on-termination.html) in the Amazon EC2 User Guide. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS). For `gp3`, `gp3a`, `io1`, `io2`, and `io2a` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting.<br>The following are the supported values for each volume type:<br>- `gp3`: 3,000 - 80,000 IOPS<br>- `gp3a`: 1,000 - 80,000 IOPS<br>- `io1`: 100 - 64,000 IOPS<br>- `io2`: 100 - 256,000 IOPS<br>- `io2a`: 100 - 256,000 IOPS<br>For `io2` and `io2a` volumes, you can achieve up to 256,000 IOPS on [instances built on the Nitro System](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#ec2-nitro-instances). On other instances, you can achieve performance up to 32,000 IOPS.<br>This parameter is required for `io1`, `io2`, and `io2a` volumes. The default for `gp3` and `gp3a` volumes is 3,000 IOPS. |
| `Throughput` | integer | no |  | The throughput that the volume supports, in MiB/s.<br>This parameter is valid only for `gp3` and `gp3a` volumes.<br>Valid Range: Minimum value of 125. Maximum value of 2,000. |
| `KmsKeyId` | string | no |  | Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS encryption.<br>This parameter is only supported on `BlockDeviceMapping` objects called by [CreateFleet](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateFleet.html), [RequestSpotInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotInstances.html), and [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html). |
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. If you specify a snapshot, the default is the snapshot size. You can specify a volume size that is equal to or larger than the snapshot size.<br>The following are the supported sizes for each volume type:<br>- `gp2`: 1 - 16,384 GiB<br>- `gp3`: 1 - 65,536 GiB<br>- `gp3a`: 1 - 65,536 GiB<br>- `io1`: 4 - 16,384 GiB<br>- `io2`: 4 - 65,536 GiB<br>- `io2a`: 4 - 65,536 GiB<br>- `st1` and `sc1`: 125 - 16,384 GiB<br>- `standard`: 1 - 1024 GiB |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfigurationRequest](shapes-15.md#multiavailabilityzonevolumeconfigurationrequest) | no |  | The Multi-Availability Zone configuration for the volume. To create a Multi-Availability Zone volume, specify the configuration type and the standby Availability Zone. |

### FleetLaunchTemplateConfig

- Kind: structure
- Describes a launch template and overrides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateSpecification` | [FleetLaunchTemplateSpecification](shapes-3.md#fleetlaunchtemplatespecification) | no |  | The launch template. |
| `Overrides` | list<[FleetLaunchTemplateOverrides](shapes-14.md#fleetlaunchtemplateoverrides)> | no |  | Any parameters that you specify override the same parameters in the launch template. |

### FleetLaunchTemplateConfigRequest

- Kind: structure
- Describes a launch template and overrides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateSpecification` | [FleetLaunchTemplateSpecificationRequest](shapes-3.md#fleetlaunchtemplatespecificationrequest) | no |  | The launch template to use. You must specify either the launch template ID or launch template name in the request. |
| `Overrides` | list<[FleetLaunchTemplateOverridesRequest](shapes-14.md#fleetlaunchtemplateoverridesrequest)> | no |  | Any parameters that you specify override the same parameters in the launch template.<br>For fleets of type `request` and `maintain`, a maximum of 300 items is allowed across all launch templates. |

### FleetLaunchTemplateOverrides

- Kind: structure
- Describes overrides for a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type.<br>`mac1.metal` is not supported as a launch template override.<br>Note:<br>If you specify `InstanceType`, you can't specify `InstanceRequirements`. |
| `MaxPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter.<br>If you specify a maximum price, it must be more than USD $0.001. Specifying a value below USD $0.001 will result in an `InvalidParameterValue` error message. |
| `SubnetId` | string | no |  | The ID of the subnet in which to launch the instances. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which to launch the instances. For example, `us-east-2a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `WeightedCapacity` | double | no |  | The number of units provided by the specified instance type. These are the same units that you chose to set the target capacity in terms of instances, or a performance characteristic such as vCPUs, memory, or I/O.<br>If the target capacity divided by this value is not a whole number, Amazon EC2 rounds the number of instances to the next whole number. If this value is not specified, the default is 1.<br>Note:<br>When specifying weights, the price used in the `lowest-price` and `price-capacity-optimized` allocation strategies is per unit hour (where the instance price is divided by the specified weight). However, if all the specified weights are above the requested `TargetCapacity`, resulting in only 1 instance being launched, the price used is per instance hour. |
| `Priority` | double | no |  | The priority for the launch template override. The highest priority is launched first.<br>If the On-Demand `AllocationStrategy` is set to `prioritized`, EC2 Fleet uses priority to determine which launch template override to use first in fulfilling On-Demand capacity.<br>If the Spot `AllocationStrategy` is set to `capacity-optimized-prioritized`, EC2 Fleet uses priority on a best-effort basis to determine which launch template override to use in fulfilling Spot capacity, but optimizes for capacity first.<br>Valid values are whole numbers starting at `0`. The lower the number, the higher the priority. If no number is set, the override has the lowest priority. You can set the same priority for different launch template overrides. |
| `Placement` | [PlacementResponse](shapes-8.md#placementresponse) | no |  | The location where the instance launched, if applicable. |
| `InstanceRequirements` | [InstanceRequirements](shapes-13.md#instancerequirements) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with those attributes.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`. |
| `ImageId` | string | no |  | The ID of the AMI in the format `ami-17characters00000`.<br>Alternatively, you can specify a Systems Manager parameter, using one of the following formats. The Systems Manager parameter will resolve to an AMI ID on launch.<br>To reference a public parameter:<br>- `resolve:ssm:public-parameter`<br>To reference a parameter stored in the same account:<br>- `resolve:ssm:parameter-name`<br>- `resolve:ssm:parameter-name:version-number`<br>- `resolve:ssm:parameter-name:label`<br>To reference a parameter shared from another Amazon Web Services account:<br>- `resolve:ssm:parameter-ARN`<br>- `resolve:ssm:parameter-ARN:version-number`<br>- `resolve:ssm:parameter-ARN:label`<br>For more information, see [Use a Systems Manager parameter instead of an AMI ID](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#use-an-ssm-parameter-instead-of-an-ami-id) in the Amazon EC2 User Guide.<br>Note:<br>This parameter is only available for fleets of type `instant`. For fleets of type `maintain` and `request`, you must specify the AMI ID in the launch template. |
| `BlockDeviceMappings` | list<[BlockDeviceMappingResponse](shapes-14.md#blockdevicemappingresponse)> | no |  | The block device mappings, which define the EBS volumes and instance store volumes to attach to the instance at launch.<br>Supported only for fleets of type `instant`.<br>For more information, see [Block device mappings for volumes on Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the Amazon EC2 User Guide. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which to launch the instances. For example, `use2-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |

### FleetLaunchTemplateOverridesRequest

- Kind: structure
- Describes overrides for a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type.<br>`mac1.metal` is not supported as a launch template override.<br>Note:<br>If you specify `InstanceType`, you can't specify `InstanceRequirements`. |
| `MaxPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter.<br>If you specify a maximum price, it must be more than USD $0.001. Specifying a value below USD $0.001 will result in an `InvalidParameterValue` error message. |
| `SubnetId` | string | no |  | The IDs of the subnets in which to launch the instances. Separate multiple subnet IDs using commas (for example, `subnet-1234abcdeexample1, subnet-0987cdef6example2`). A request of type `instant` can have only one subnet ID. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which to launch the instances. For example, `us-east-2a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `WeightedCapacity` | double | no |  | The number of units provided by the specified instance type. These are the same units that you chose to set the target capacity in terms of instances, or a performance characteristic such as vCPUs, memory, or I/O.<br>If the target capacity divided by this value is not a whole number, Amazon EC2 rounds the number of instances to the next whole number. If this value is not specified, the default is 1.<br>Note:<br>When specifying weights, the price used in the `lowest-price` and `price-capacity-optimized` allocation strategies is per unit hour (where the instance price is divided by the specified weight). However, if all the specified weights are above the requested `TargetCapacity`, resulting in only 1 instance being launched, the price used is per instance hour. |
| `Priority` | double | no |  | The priority for the launch template override. The highest priority is launched first.<br>If the On-Demand `AllocationStrategy` is set to `prioritized`, EC2 Fleet uses priority to determine which launch template override to use first in fulfilling On-Demand capacity.<br>If the Spot `AllocationStrategy` is set to `capacity-optimized-prioritized`, EC2 Fleet uses priority on a best-effort basis to determine which launch template override to use in fulfilling Spot capacity, but optimizes for capacity first.<br>Valid values are whole numbers starting at `0`. The lower the number, the higher the priority. If no number is set, the launch template override has the lowest priority. You can set the same priority for different launch template overrides. |
| `Placement` | [Placement](shapes-12.md#placement) | no |  | The location where the instance launched, if applicable. |
| `KeyName` | string | no |  | The name of the key pair to use for the instances.<br>Supported only for fleets of type `instant`.<br>For more information, see [Amazon EC2 key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) in the Amazon EC2 User Guide. |
| `BlockDeviceMappings` | list<[FleetBlockDeviceMappingRequest](shapes-14.md#fleetblockdevicemappingrequest)> | no |  | The block device mappings, which define the EBS volumes and instance store volumes to attach to the instance at launch.<br>Supported only for fleets of type `instant`.<br>For more information, see [Block device mappings for volumes on Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the Amazon EC2 User Guide. |
| `IamInstanceProfile` | [FleetIamInstanceProfileSpecificationRequest](shapes-3.md#fleetiaminstanceprofilespecificationrequest) | no |  | The IAM instance profile to associate with the instances.<br>Supported only for fleets of type `instant`.<br>For more information, see [IAM roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) in the Amazon EC2 User Guide. |
| `MetadataOptions` | [FleetInstanceMetadataOptionsRequest](shapes-3.md#fleetinstancemetadataoptionsrequest) | no |  | The metadata options for the instances.<br>Supported only for fleets of type `instant`.<br>For more information, see [Configure the instance metadata service](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html) in the Amazon EC2 User Guide. |
| `InstanceRequirements` | [InstanceRequirementsRequest](shapes-13.md#instancerequirementsrequest) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with those attributes.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`. |
| `ImageId` | string | no |  | The ID of the AMI in the format `ami-17characters00000`.<br>Alternatively, you can specify a Systems Manager parameter, using one of the following formats. The Systems Manager parameter will resolve to an AMI ID on launch.<br>To reference a public parameter:<br>- `resolve:ssm:public-parameter`<br>To reference a parameter stored in the same account:<br>- `resolve:ssm:parameter-name`<br>- `resolve:ssm:parameter-name:version-number`<br>- `resolve:ssm:parameter-name:label`<br>To reference a parameter shared from another Amazon Web Services account:<br>- `resolve:ssm:parameter-ARN`<br>- `resolve:ssm:parameter-ARN:version-number`<br>- `resolve:ssm:parameter-ARN:label`<br>For more information, see [Use a Systems Manager parameter instead of an AMI ID](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#use-an-ssm-parameter-instead-of-an-ami-id) in the Amazon EC2 User Guide.<br>Note:<br>This parameter is only available for fleets of type `instant`. For fleets of type `maintain` and `request`, you must specify the AMI ID in the launch template. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which to launch the instances. For example, `use2-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |

### Image

- Kind: structure
- Describes an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformDetails` | string | no |  | The platform details associated with the billing code of the AMI. For more information, see [Understand AMI billing information](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-billing-info.html) in the Amazon EC2 User Guide. |
| `UsageOperation` | string | no |  | The operation of the Amazon EC2 instance and the billing code that is associated with the AMI. `usageOperation` corresponds to the [lineitem/Operation](https://docs.aws.amazon.com/cur/latest/userguide/Lineitem-columns.html#Lineitem-details-O-Operation) column on your Amazon Web Services Cost and Usage Report and in the [Amazon Web Services Price List API](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/price-changes.html). You can view these fields on the Instances or AMIs pages in the Amazon EC2 console, or in the responses that are returned by the [DescribeImages](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeImages.html) command in the Amazon EC2 API, or the [describe-images](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-images.html) command in the CLI. |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> | no |  | Any block device mapping entries. |
| `Description` | string | no |  | The description of the AMI that was provided during image creation. |
| `EnaSupport` | boolean | no |  | Specifies whether enhanced networking with ENA is enabled. |
| `Hypervisor` | [HypervisorType](shapes-4.md#hypervisortype) | no |  | The hypervisor type of the image. Only `xen` is supported. `ovm` is not supported. |
| `ImageOwnerAlias` | string | no |  | The owner alias (`amazon` \| `aws-backup-vault` \| `aws-marketplace`). |
| `Name` | string | no |  | The name of the AMI that was provided during image creation. |
| `RootDeviceName` | string | no |  | The device name of the root device volume (for example, `/dev/sda1`). |
| `RootDeviceType` | [DeviceType](shapes-2.md#devicetype) | no |  | The type of root device used by the AMI. The AMI can use an Amazon EBS volume or an instance store volume. |
| `SriovNetSupport` | string | no |  | Specifies whether enhanced networking with the Intel 82599 Virtual Function interface is enabled. |
| `StateReason` | [StateReason](shapes-10.md#statereason) | no |  | The reason for the state change. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the image. |
| `VirtualizationType` | [VirtualizationType](shapes-14.md#virtualizationtype) | no |  | The type of virtualization of the AMI. |
| `BootMode` | [BootModeValues](shapes-1.md#bootmodevalues) | no |  | The boot mode of the image. For more information, see [Instance launch behavior with Amazon EC2 boot modes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-boot.html) in the Amazon EC2 User Guide. |
| `TpmSupport` | [TpmSupportValues](shapes-12.md#tpmsupportvalues) | no |  | If the image is configured for NitroTPM support, the value is `v2.0`. For more information, see [NitroTPM](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitrotpm.html) in the Amazon EC2 User Guide. |
| `DeprecationTime` | string | no |  | The date and time to deprecate the AMI, in UTC, in the following format: YYYY-MM-DDTHH:MM:SSZ. If you specified a value for seconds, Amazon EC2 rounds the seconds to the nearest minute. |
| `ImdsSupport` | [ImdsSupportValues](shapes-4.md#imdssupportvalues) | no |  | If `v2.0`, it indicates that IMDSv2 is specified in the AMI. Instances launched from this AMI will have `HttpTokens` automatically set to `required` so that, by default, the instance requires that IMDSv2 is used when requesting instance metadata. In addition, `HttpPutResponseHopLimit` is set to `2`. For more information, see [Configure the AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html#configure-IMDS-new-instances-ami-configuration) in the Amazon EC2 User Guide. |
| `SourceInstanceId` | string | no |  | The ID of the instance that the AMI was created from if the AMI was created using [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html). This field only appears if the AMI was created using CreateImage. |
| `DeregistrationProtection` | string | no |  | Indicates whether deregistration protection is enabled for the AMI. |
| `LastLaunchedTime` | string | no |  | The date and time, in [ISO 8601 date-time format](http://www.iso.org/iso/iso8601), when the AMI was last used to launch an EC2 instance. When the AMI is used to launch an instance, there is a 24-hour delay before that usage is reported.<br>Note:<br>`lastLaunchedTime` data is available starting April 2017. |
| `ImageAllowed` | boolean | no |  | If `true`, the AMI satisfies the criteria for Allowed AMIs and can be discovered and used in the account. If `false` and Allowed AMIs is set to `enabled`, the AMI can't be discovered or used in the account. If `false` and Allowed AMIs is set to `audit-mode`, the AMI can be discovered and used in the account.<br>For more information, see [Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html) in Amazon EC2 User Guide. |
| `SourceImageId` | string | no |  | The ID of the source AMI from which the AMI was created. |
| `SourceImageRegion` | string | no |  | The Region of the source AMI. |
| `FreeTierEligible` | boolean | no |  | Indicates whether the image is eligible for Amazon Web Services Free Tier.<br>- If `true`, the AMI is eligible for Free Tier and can be used to launch instances under the Free Tier limits.<br>- If `false`, the AMI is not eligible for Free Tier. |
| `PublicSsmParameterName` | string | no |  | The name of the public Systems Manager parameter that resolves to this AMI, under the `aws/service/` namespace. |
| `ImageWatermarks` | list<[ImageWatermark](shapes-4.md#imagewatermark)> | no |  | The watermarks attached to the AMI. |
| `ScanResults` | [ScanResults](shapes-10.md#scanresults) | no |  | The Amazon Inspector scan results for the AMI. This information is present only for AMIs that Amazon Inspector has scanned.<br>When you share an AMI with other accounts, organizations, or organizational units (OUs), or make it public, its scan results are available to the accounts that can use the AMI. |
| `InstanceTypeSpecification` | [InstanceTypeSpecification](shapes-6.md#instancetypespecification) | no |  | The instance type specification for the AMI, which defines which instance types are compatible with this image. |
| `OwnerOrganizationPaths` | list<[OwnerOrganizationPath](shapes-15.md#ownerorganizationpath)> | no |  | The organization path of the account that owns the AMI, as it was when the AMI was created, in the format of the `aws:PrincipalOrgPaths` condition key. When present, the list contains one path. Amazon EC2 records the path when the owning account creates the AMI, if the account's organization has image organization path stamping enabled in that Amazon Web Services Region. The path doesn't change if the account later moves to another organizational unit or organization, and Amazon EC2 doesn't add it to AMIs that already exist.<br>For more information, see [Organization path on AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-organization-path.html) in the Amazon EC2 User Guide. |
| `ImageId` | string | no |  | The ID of the AMI. |
| `ImageLocation` | string | no |  | The location of the AMI. |
| `State` | [ImageState](shapes-4.md#imagestate) | no |  | The current state of the AMI. If the state is `available`, the image is successfully registered and can be used to launch an instance. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the image. |
| `CreationDate` | string | no |  | The date and time the image was created. |
| `Public` | boolean | no |  | Indicates whether the image has public launch permissions. The value is `true` if this image has public launch permissions or `false` if it has only implicit and explicit launch permissions. |
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> | no |  | Any product codes associated with the AMI. |
| `Architecture` | [ArchitectureValues](shapes-1.md#architecturevalues) | no |  | The architecture of the image. |
| `ImageType` | [ImageTypeValues](shapes-4.md#imagetypevalues) | no |  | The type of image. |
| `KernelId` | string | no |  | The kernel associated with the image, if any. Only applicable for machine images. |
| `RamdiskId` | string | no |  | The RAM disk associated with the image, if any. Only applicable for machine images. |
| `Platform` | [PlatformValues](shapes-8.md#platformvalues) | no |  | This value is set to `windows` for Windows AMIs; otherwise, it is blank. |

### Instance

- Kind: structure
- Describes an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Architecture` | [ArchitectureValues](shapes-1.md#architecturevalues) | no |  | The architecture of the image. |
| `BlockDeviceMappings` | list<[InstanceBlockDeviceMapping](shapes-15.md#instanceblockdevicemapping)> | no |  | Any block device mapping entries for the instance. |
| `ClientToken` | string | no |  | The idempotency token you provided when you launched the instance, if applicable. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instance is optimized for Amazon EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS Optimized instance. |
| `EnaSupport` | boolean | no |  | Specifies whether enhanced networking with ENA is enabled. |
| `Hypervisor` | [HypervisorType](shapes-4.md#hypervisortype) | no |  | The hypervisor type of the instance. The value `xen` is used for both Xen and Nitro hypervisors. |
| `IamInstanceProfile` | [IamInstanceProfile](shapes-4.md#iaminstanceprofile) | no |  | The IAM instance profile associated with the instance, if applicable. |
| `InstanceLifecycle` | [InstanceLifecycleType](shapes-4.md#instancelifecycletype) | no |  | Indicates whether this is a Spot Instance or a Scheduled Instance. |
| `ElasticGpuAssociations` | list<[ElasticGpuAssociation](shapes-3.md#elasticgpuassociation)> | no |  | Deprecated.<br>Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024. |
| `ElasticInferenceAcceleratorAssociations` | list<[ElasticInferenceAcceleratorAssociation](shapes-3.md#elasticinferenceacceleratorassociation)> | no |  | Deprecated<br>Note:<br>Amazon Elastic Inference is no longer available. |
| `NetworkInterfaces` | list<[InstanceNetworkInterface](shapes-8.md#instancenetworkinterface)> | no |  | The network interfaces for the instance. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `RootDeviceName` | string | no |  | The device name of the root device volume (for example, `/dev/sda1`). |
| `RootDeviceType` | [DeviceType](shapes-2.md#devicetype) | no |  | The root device type used by the AMI. The AMI can use an EBS volume or an instance store volume. |
| `SecurityGroups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> | no |  | The security groups for the instance. |
| `SourceDestCheck` | boolean | no |  | Indicates whether source/destination checking is enabled. |
| `SpotInstanceRequestId` | string | no |  | If the request is a Spot Instance request, the ID of the request. |
| `SriovNetSupport` | string | no |  | Specifies whether enhanced networking with the Intel 82599 Virtual Function interface is enabled. |
| `StateReason` | [StateReason](shapes-10.md#statereason) | no |  | The reason for the most recent state transition. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the instance. |
| `VirtualizationType` | [VirtualizationType](shapes-14.md#virtualizationtype) | no |  | The virtualization type of the instance. |
| `CpuOptions` | [CpuOptions](shapes-7.md#cpuoptions) | no |  | The CPU options for the instance. |
| `CapacityBlockId` | string | no |  | The ID of the Capacity Block.<br>Note:<br>For P5 instances, a Capacity Block ID refers to a group of instances. For Trn2u instances, a capacity block ID refers to an EC2 UltraServer. |
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation. |
| `CapacityReservationSpecification` | [CapacityReservationSpecificationResponse](shapes-2.md#capacityreservationspecificationresponse) | no |  | Information about the Capacity Reservation targeting option. |
| `HibernationOptions` | [HibernationOptions](shapes-3.md#hibernationoptions) | no |  | Indicates whether the instance is enabled for hibernation. |
| `Licenses` | list<[LicenseConfiguration](shapes-7.md#licenseconfiguration)> | no |  | The license configurations for the instance. |
| `MetadataOptions` | [InstanceMetadataOptionsResponse](shapes-4.md#instancemetadataoptionsresponse) | no |  | The metadata options for the instance. |
| `EnclaveOptions` | [EnclaveOptions](shapes-3.md#enclaveoptions) | no |  | Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves. |
| `BootMode` | [BootModeValues](shapes-1.md#bootmodevalues) | no |  | The boot mode that was specified by the AMI. If the value is `uefi-preferred`, the AMI supports both UEFI and Legacy BIOS. The `currentInstanceBootMode` parameter is the boot mode that is used to boot the instance at launch or start.<br>Note:<br>The operating system contained in the AMI must be configured to support the specified boot mode.<br>For more information, see [Boot modes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-boot.html) in the Amazon EC2 User Guide. |
| `PlatformDetails` | string | no |  | The platform details value for the instance. For more information, see [AMI billing information fields](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/billing-info-fields.html) in the Amazon EC2 User Guide. |
| `UsageOperation` | string | no |  | The usage operation value for the instance. For more information, see [AMI billing information fields](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/billing-info-fields.html) in the Amazon EC2 User Guide. |
| `UsageOperationUpdateTime` | timestamp | no |  | The time that the usage operation was last updated. |
| `PrivateDnsNameOptions` | [PrivateDnsNameOptionsResponse](shapes-8.md#privatednsnameoptionsresponse) | no |  | The options for the instance hostname. |
| `Ipv6Address` | string | no |  | The IPv6 address assigned to the instance. |
| `TpmSupport` | string | no |  | If the instance is configured for NitroTPM support, the value is `v2.0`. For more information, see [NitroTPM](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitrotpm.html) in the Amazon EC2 User Guide. |
| `MaintenanceOptions` | [InstanceMaintenanceOptions](shapes-4.md#instancemaintenanceoptions) | no |  | Provides information on the recovery and maintenance options of your instance. |
| `CurrentInstanceBootMode` | [InstanceBootModeValues](shapes-4.md#instancebootmodevalues) | no |  | The boot mode that is used to boot the instance at launch or start. For more information, see [Boot modes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-boot.html) in the Amazon EC2 User Guide. |
| `NetworkPerformanceOptions` | [InstanceNetworkPerformanceOptions](shapes-4.md#instancenetworkperformanceoptions) | no |  | Contains settings for the network performance options for your instance. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the instance. |
| `SecondaryInterfaces` | list<[InstanceSecondaryInterface](shapes-9.md#instancesecondaryinterface)> | no |  | The secondary interfaces for the instance. |
| `InstanceId` | string | no |  | The ID of the instance. |
| `ImageId` | string | no |  | The ID of the AMI used to launch the instance. |
| `State` | [InstanceState](shapes-4.md#instancestate) | no |  | The current state of the instance. |
| `PrivateDnsName` | string | no |  | [IPv4 only] The private DNS hostname name assigned to the instance. This DNS hostname can only be used inside the Amazon EC2 network. This name is not available until the instance enters the `running` state.<br>The Amazon-provided DNS server resolves Amazon-provided private DNS hostnames if you've enabled DNS resolution and DNS hostnames in your VPC. If you are not using the Amazon-provided DNS server in your VPC, your custom domain name servers must resolve the hostname as appropriate. |
| `PublicDnsName` | string | no |  | The public DNS name assigned to the instance. This name is not available until the instance enters the `running` state. This name is only available if you've enabled DNS hostnames for your VPC. The format of this name depends on the [public hostname type](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hostname-types.html#public-hostnames). |
| `StateTransitionReason` | string | no |  | The reason for the most recent state transition. This might be an empty string. |
| `KeyName` | string | no |  | The name of the key pair, if this instance was launched with an associated key pair. |
| `AmiLaunchIndex` | integer | no |  | The AMI launch index, which can be used to find this instance in the launch group. |
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> | no |  | The product codes attached to this instance, if applicable. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `LaunchTime` | timestamp | no |  | The time that the instance was last launched. To determine the time that instance was first launched, see the attachment time for the primary network interface. |
| `Placement` | [Placement](shapes-12.md#placement) | no |  | The location where the instance launched, if applicable. |
| `KernelId` | string | no |  | The kernel associated with this instance, if applicable. |
| `RamdiskId` | string | no |  | The RAM disk associated with this instance, if applicable. |
| `Platform` | [PlatformValues](shapes-8.md#platformvalues) | no |  | The platform. This value is `windows` for Windows instances; otherwise, it is empty. |
| `Monitoring` | [Monitoring](shapes-7.md#monitoring) | no |  | The monitoring for the instance. |
| `SubnetId` | string | no |  | The ID of the subnet in which the instance is running. |
| `VpcId` | string | no |  | The ID of the VPC in which the instance is running. |
| `PrivateIpAddress` | string | no |  | The private IPv4 address assigned to the instance. |
| `PublicIpAddress` | string | no |  | The public IPv4 address, or the Carrier IP address assigned to the instance, if applicable.<br>A Carrier IP address only applies to an instance launched in a subnet associated with a Wavelength Zone. |

### InstanceRequirementsWithMetadataRequest

- Kind: structure
- The architecture type, virtualization type, and other attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with those attributes.<br>If you specify `InstanceRequirementsWithMetadataRequest`, you can't specify `InstanceTypes`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchitectureTypes` | list<[ArchitectureType](shapes-1.md#architecturetype)> | no | length 0..3 | The architecture type. |
| `VirtualizationTypes` | list<[VirtualizationType](shapes-14.md#virtualizationtype)> | no | length 0..2 | The virtualization type. |
| `InstanceRequirements` | [InstanceRequirementsRequest](shapes-13.md#instancerequirementsrequest) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with those attributes. |

### InstanceTypeInfo

- Kind: structure
- Describes the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide. |
| `CurrentGeneration` | boolean | no |  | Indicates whether the instance type is current generation. |
| `FreeTierEligible` | boolean | no |  | Indicates whether the instance type is eligible for the free tier. |
| `SupportedUsageClasses` | list<[UsageClassType](shapes-13.md#usageclasstype)> | no |  | Indicates whether the instance type is offered for spot, On-Demand, or Capacity Blocks. |
| `SupportedRootDeviceTypes` | list<[RootDeviceType](shapes-9.md#rootdevicetype)> | no |  | The supported root device types. |
| `SupportedVirtualizationTypes` | list<[VirtualizationType](shapes-14.md#virtualizationtype)> | no |  | The supported virtualization types. |
| `BareMetal` | boolean | no |  | Indicates whether the instance is a bare metal instance type. |
| `Hypervisor` | [InstanceTypeHypervisor](shapes-6.md#instancetypehypervisor) | no |  | The hypervisor for the instance type. |
| `ProcessorInfo` | [ProcessorInfo](shapes-10.md#processorinfo) | no |  | Describes the processor. |
| `VCpuInfo` | [VCpuInfo](shapes-13.md#vcpuinfo) | no |  | Describes the vCPU configurations for the instance type. |
| `MemoryInfo` | [MemoryInfo](shapes-7.md#memoryinfo) | no |  | Describes the memory for the instance type. |
| `InstanceStorageSupported` | boolean | no |  | Indicates whether instance storage is supported. |
| `InstanceStorageInfo` | [InstanceStorageInfo](shapes-4.md#instancestorageinfo) | no |  | Describes the instance storage for the instance type. |
| `EbsInfo` | [EbsInfo](shapes-3.md#ebsinfo) | no |  | Describes the Amazon EBS settings for the instance type. |
| `NetworkInfo` | [NetworkInfo](shapes-7.md#networkinfo) | no |  | Describes the network settings for the instance type. |
| `GpuInfo` | [GpuInfo](shapes-3.md#gpuinfo) | no |  | Describes the GPU accelerator settings for the instance type. |
| `FpgaInfo` | [FpgaInfo](shapes-3.md#fpgainfo) | no |  | Describes the FPGA accelerator settings for the instance type. |
| `PlacementGroupInfo` | [PlacementGroupInfo](shapes-8.md#placementgroupinfo) | no |  | Describes the placement group settings for the instance type. |
| `InferenceAcceleratorInfo` | [InferenceAcceleratorInfo](shapes-4.md#inferenceacceleratorinfo) | no |  | Describes the Inference accelerator settings for the instance type. |
| `HibernationSupported` | boolean | no |  | Indicates whether On-Demand hibernation is supported. |
| `BurstablePerformanceSupported` | boolean | no |  | Indicates whether the instance type is a burstable performance T instance type. For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html). |
| `DedicatedHostsSupported` | boolean | no |  | Indicates whether Dedicated Hosts are supported on the instance type. |
| `AutoRecoverySupported` | boolean | no |  | Indicates whether Amazon CloudWatch action based recovery is supported. |
| `SupportedBootModes` | list<[BootModeType](shapes-1.md#bootmodetype)> | no |  | The supported boot modes. For more information, see [Boot modes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-boot.html) in the Amazon EC2 User Guide. |
| `NitroEnclavesSupport` | [NitroEnclavesSupport](shapes-8.md#nitroenclavessupport) | no |  | Indicates whether Nitro Enclaves is supported. |
| `NitroTpmSupport` | [NitroTpmSupport](shapes-8.md#nitrotpmsupport) | no |  | Indicates whether NitroTPM is supported. |
| `NitroTpmInfo` | [NitroTpmInfo](shapes-8.md#nitrotpminfo) | no |  | Describes the supported NitroTPM versions for the instance type. |
| `MediaAcceleratorInfo` | [MediaAcceleratorInfo](shapes-7.md#mediaacceleratorinfo) | no |  | Describes the media accelerator settings for the instance type. |
| `NeuronInfo` | [NeuronInfo](shapes-8.md#neuroninfo) | no |  | Describes the Neuron accelerator settings for the instance type. |
| `PhcSupport` | [PhcSupport](shapes-8.md#phcsupport) | no |  | Indicates whether a local Precision Time Protocol (PTP) hardware clock (PHC) is supported. |
| `RebootMigrationSupport` | [RebootMigrationSupport](shapes-8.md#rebootmigrationsupport) | no |  | Indicates whether reboot migration during a user-initiated reboot is supported for instances that have a scheduled `system-reboot` event. For more information, see [Enable or disable reboot migration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/schedevents_actions_reboot.html#reboot-migration) in the Amazon EC2 User Guide. |
| `SupportedInRegion` | boolean | no |  | Indicates whether the instance type is supported in the current Region. |

### LaunchSpecification

- Kind: structure
- Describes the launch specification for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserData` | string | no | sensitive | The base64-encoded user data that instances use when starting up. User data is limited to 16 KB. |
| `AddressingType` | string | no |  | Deprecated. |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> | no |  | The block device mapping entries. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instance is optimized for EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS Optimized instance.<br>Default: `false` |
| `IamInstanceProfile` | [IamInstanceProfileSpecification](shapes-4.md#iaminstanceprofilespecification) | no |  | The IAM instance profile. |
| `ImageId` | string | no |  | The ID of the AMI. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. Only one instance type can be specified. |
| `KernelId` | string | no |  | The ID of the kernel. |
| `KeyName` | string | no |  | The name of the key pair. |
| `NetworkInterfaces` | list<[InstanceNetworkInterfaceSpecification](shapes-8.md#instancenetworkinterfacespecification)> | no |  | The network interfaces. If you specify a network interface, you must specify subnet IDs and security group IDs using the network interface. |
| `Placement` | [SpotPlacement](shapes-12.md#spotplacement) | no |  | The placement information for the instance. |
| `RamdiskId` | string | no |  | The ID of the RAM disk. |
| `SubnetId` | string | no |  | The ID of the subnet in which to launch the instance. |
| `SecurityGroups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> | no |  | The IDs of the security groups. |
| `Monitoring` | [RunInstancesMonitoringEnabled](shapes-9.md#runinstancesmonitoringenabled) | no |  |  |

### LaunchTemplateAndOverridesResponse

- Kind: structure
- Describes a launch template and overrides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateSpecification` | [FleetLaunchTemplateSpecification](shapes-3.md#fleetlaunchtemplatespecification) | no |  | The launch template. |
| `Overrides` | [FleetLaunchTemplateOverrides](shapes-14.md#fleetlaunchtemplateoverrides) | no |  | Any parameters that you specify override the same parameters in the launch template. |

### LaunchTemplateBlockDeviceMapping

- Kind: structure
- Describes a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no |  | The device name. |
| `VirtualName` | string | no |  | The virtual device name (ephemeralN). |
| `Ebs` | [LaunchTemplateEbsBlockDevice](shapes-14.md#launchtemplateebsblockdevice) | no |  | Information about the block device for an EBS volume. |
| `NoDevice` | string | no |  | To omit the device from the block device mapping, specify an empty string. |

### LaunchTemplateBlockDeviceMappingRequest

- Kind: structure
- Describes a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no |  | The device name (for example, /dev/sdh or xvdh). |
| `VirtualName` | string | no |  | The virtual device name (ephemeralN). Instance store volumes are numbered starting from 0. An instance type with 2 available instance store volumes can specify mappings for ephemeral0 and ephemeral1. The number of available instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume. |
| `Ebs` | [LaunchTemplateEbsBlockDeviceRequest](shapes-14.md#launchtemplateebsblockdevicerequest) | no |  | Parameters used to automatically set up EBS volumes when the instance is launched. |
| `NoDevice` | string | no |  | To omit the device from the block device mapping, specify an empty string. |

### LaunchTemplateEbsBlockDevice

- Kind: structure
- Describes a block device for an EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Encrypted` | boolean | no |  | Indicates whether the EBS volume is encrypted. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the EBS volume is deleted on instance termination. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS) that the volume supports. |
| `KmsKeyId` | string | no |  | Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS encryption. |
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiB. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. |
| `Throughput` | integer | no |  | The throughput that the volume supports, in MiB/s. |
| `VolumeInitializationRate` | integer | no |  | The Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate) specified for the volume, in MiB/s. If no volume initialization rate was specified, the value is `null`. |
| `EbsCardIndex` | integer | no |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | The Multi-Availability Zone configuration of the volume. Returned only for Multi-Availability Zone volumes. |

### LaunchTemplateEbsBlockDeviceRequest

- Kind: structure
- The parameters for a block device for an EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Encrypted` | boolean | no |  | Indicates whether the EBS volume is encrypted. Encrypted volumes can only be attached to instances that support Amazon EBS encryption. If you are creating a volume from a snapshot, you can't specify an encryption value. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the EBS volume is deleted on instance termination. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS). For `gp3`, `gp3a`, `io1`, `io2`, and `io2a` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting.<br>The following are the supported values for each volume type:<br>- `gp3`: 3,000 - 80,000 IOPS<br>- `gp3a`: 1,000 - 80,000 IOPS<br>- `io1`: 100 - 64,000 IOPS<br>- `io2`: 100 - 256,000 IOPS<br>- `io2a`: 100 - 256,000 IOPS<br>For `io2` and `io2a` volumes, you can achieve up to 256,000 IOPS on [instances built on the Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html). On other instances, you can achieve performance up to 32,000 IOPS.<br>This parameter is supported for `io1`, `io2`, `io2a`, `gp3`, and `gp3a` volumes only. |
| `KmsKeyId` | string | no |  | Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS encryption. |
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. The following are the supported volumes sizes for each volume type:<br>- `gp2`: 1 - 16,384 GiB<br>- `gp3`: 1 - 65,536 GiB<br>- `gp3a`: 1 - 65,536 GiB<br>- `io1`: 4 - 16,384 GiB<br>- `io2`: 4 - 65,536 GiB<br>- `io2a`: 4 - 65,536 GiB<br>- `st1` and `sc1`: 125 - 16,384 GiB<br>- `standard`: 1 - 1024 GiB |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide. |
| `Throughput` | integer | no |  | The throughput to provision for a `gp3` or `gp3a` volume, with a maximum of 2,000 MiB/s.<br>Valid Range: Minimum value of 125. Maximum value of 2,000. |
| `VolumeInitializationRate` | integer | no |  | Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at which to download the snapshot blocks from Amazon S3 to the volume. This is also known as volume initialization. Specifying a volume initialization rate ensures that the volume is initialized at a predictable and consistent rate after creation.<br>This parameter is supported only for volumes created from snapshots. Omit this parameter if:<br>- You want to create the volume using fast snapshot restore. You must specify a snapshot that is enabled for fast snapshot restore. In this case, the volume is fully initialized at creation.<br>Note:<br>If you specify a snapshot that is enabled for fast snapshot restore and a volume initialization rate, the volume will be initialized at the specified rate instead of fast snapshot restore.<br>- You want to create a volume that is initialized at the default rate.<br>For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) in the Amazon EC2 User Guide.<br>Valid range: 100 - 300 MiB/s |
| `EbsCardIndex` | integer | no |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfigurationRequest](shapes-15.md#multiavailabilityzonevolumeconfigurationrequest) | no |  | The Multi-Availability Zone configuration for the volume. To create a Multi-Availability Zone volume, specify the configuration type and the standby Availability Zone. |

### LaunchTemplateVersion

- Kind: structure
- Describes a launch template version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template. |
| `VersionNumber` | long | no |  | The version number. |
| `VersionDescription` | string | no | length 0..255 | The description for the version. |
| `CreateTime` | timestamp | no |  | The time the version was created. |
| `CreatedBy` | string | no |  | The principal that created the version. |
| `DefaultVersion` | boolean | no |  | Indicates whether the version is the default version. |
| `LaunchTemplateData` | [ResponseLaunchTemplateData](shapes-14.md#responselaunchtemplatedata) | no |  | Information about the launch template. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The entity that manages the launch template. |

### RequestLaunchTemplateData

- Kind: structure
- The information to include in the launch template.<br>Note:<br>You must specify at least one parameter for the launch template data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KernelId` | string | no |  | The ID of the kernel.<br>Important:<br>We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [User provided kernels](https://docs.aws.amazon.com/linux/al2/ug/UserProvidedKernels.html) in the Amazon Linux 2 User Guide. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instance is optimized for Amazon EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal Amazon EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS-optimized instance. |
| `IamInstanceProfile` | [LaunchTemplateIamInstanceProfileSpecificationRequest](shapes-7.md#launchtemplateiaminstanceprofilespecificationrequest) | no |  | The name or Amazon Resource Name (ARN) of an IAM instance profile. |
| `BlockDeviceMappings` | list<[LaunchTemplateBlockDeviceMappingRequest](shapes-14.md#launchtemplateblockdevicemappingrequest)> | no |  | The block device mapping. |
| `NetworkInterfaces` | list<[LaunchTemplateInstanceNetworkInterfaceSpecificationRequest](shapes-8.md#launchtemplateinstancenetworkinterfacespecificationrequest)> | no |  | The network interfaces for the instance. |
| `ImageId` | string | no |  | The ID of the AMI in the format `ami-0ac394d6a3example`.<br>Alternatively, you can specify a Systems Manager parameter, using one of the following formats. The Systems Manager parameter will resolve to an AMI ID on launch.<br>To reference a public parameter:<br>- `resolve:ssm:public-parameter`<br>To reference a parameter stored in the same account:<br>- `resolve:ssm:parameter-name`<br>- `resolve:ssm:parameter-name:version-number`<br>- `resolve:ssm:parameter-name:label`<br>To reference a parameter shared from another Amazon Web Services account:<br>- `resolve:ssm:parameter-ARN`<br>- `resolve:ssm:parameter-ARN:version-number`<br>- `resolve:ssm:parameter-ARN:label`<br>For more information, see [Use a Systems Manager parameter instead of an AMI ID](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#use-an-ssm-parameter-instead-of-an-ami-id) in the Amazon EC2 User Guide.<br>Note:<br>If the launch template will be used for an EC2 Fleet or Spot Fleet, note the following:<br>- Only EC2 Fleets of type `instant` support specifying a Systems Manager parameter.<br>- For EC2 Fleets of type `maintain` or `request`, or for Spot Fleets, you must specify the AMI ID. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. For more information, see [Amazon EC2 instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide.<br>If you specify `InstanceType`, you can't specify `InstanceRequirements`. |
| `KeyName` | string | no |  | The name of the key pair. You can create a key pair using [CreateKeyPair](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateKeyPair.html) or [ImportKeyPair](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportKeyPair.html).<br>Important:<br>If you do not specify a key pair, you can't connect to the instance unless you choose an AMI that is configured to allow users another way to log in. |
| `Monitoring` | [LaunchTemplatesMonitoringRequest](shapes-7.md#launchtemplatesmonitoringrequest) | no |  | The monitoring for the instance. |
| `Placement` | [LaunchTemplatePlacementRequest](shapes-12.md#launchtemplateplacementrequest) | no |  | The placement for the instance. |
| `RamDiskId` | string | no |  | The ID of the RAM disk.<br>Important:<br>We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [User provided kernels](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UserProvidedkernels.html) in the Amazon EC2 User Guide. |
| `DisableApiTermination` | boolean | no |  | Indicates whether termination protection is enabled for the instance. The default is `false`, which means that you can terminate the instance using the Amazon EC2 console, command line tools, or API. You can enable termination protection when you launch an instance, while the instance is running, or while the instance is stopped. |
| `InstanceInitiatedShutdownBehavior` | [ShutdownBehavior](shapes-10.md#shutdownbehavior) | no |  | Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown).<br>Default: `stop` |
| `UserData` | string | no | sensitive | The user data to make available to the instance. You must provide base64-encoded text. User data is limited to 16 KB. For more information, see [Run commands when you launch an EC2 instance with user data input](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html) in the Amazon EC2 User Guide.<br>If you are creating the launch template for use with Batch, the user data must be provided in the [MIME multi-part archive format](https://cloudinit.readthedocs.io/en/latest/topics/format.html#mime-multi-part-archive). For more information, see [Amazon EC2 user data in launch templates](https://docs.aws.amazon.com/batch/latest/userguide/launch-templates.html#lt-user-data) in the Batch User Guide. |
| `TagSpecifications` | list<[LaunchTemplateTagSpecificationRequest](shapes-11.md#launchtemplatetagspecificationrequest)> | no |  | The tags to apply to the resources that are created during instance launch. These tags are not applied to the launch template. |
| `ElasticGpuSpecifications` | list<[ElasticGpuSpecification](shapes-3.md#elasticgpuspecification)> | no | deprecated: Specifying Elastic Graphics accelerators is no longer supported on the RunInstances API. | Deprecated.<br>Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024. |
| `ElasticInferenceAccelerators` | list<[LaunchTemplateElasticInferenceAccelerator](shapes-6.md#launchtemplateelasticinferenceaccelerator)> | no | deprecated: Specifying Elastic Inference accelerators is no longer supported on the RunInstances API. | Note:<br>Amazon Elastic Inference is no longer available.<br>An elastic inference accelerator to associate with the instance. Elastic inference accelerators are a resource you can attach to your Amazon EC2 instances to accelerate your Deep Learning (DL) inference workloads.<br>You cannot specify accelerators from different generations in the same request. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups.<br>If you specify a network interface, you must specify any security groups as part of the network interface instead of using this parameter. |
| `SecurityGroups` | list<string> | no |  | The names of the security groups. For a nondefault VPC, you must use security group IDs instead.<br>If you specify a network interface, you must specify any security groups as part of the network interface instead of using this parameter. |
| `InstanceMarketOptions` | [LaunchTemplateInstanceMarketOptionsRequest](shapes-10.md#launchtemplateinstancemarketoptionsrequest) | no |  | The market (purchasing) option for the instances. |
| `CreditSpecification` | [CreditSpecificationRequest](shapes-2.md#creditspecificationrequest) | no |  | The credit option for CPU usage of the instance. Valid only for T instances. |
| `CpuOptions` | [LaunchTemplateCpuOptionsRequest](shapes-7.md#launchtemplatecpuoptionsrequest) | no |  | The CPU options for the instance. For more information, see [CPU options for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html) in the Amazon EC2 User Guide. |
| `CapacityReservationSpecification` | [LaunchTemplateCapacityReservationSpecificationRequest](shapes-6.md#launchtemplatecapacityreservationspecificationrequest) | no |  | The Capacity Reservation targeting option. If you do not specify this parameter, the instance's Capacity Reservation preference defaults to `open`, which enables it to run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). |
| `LicenseSpecifications` | list<[LaunchTemplateLicenseConfigurationRequest](shapes-7.md#launchtemplatelicenseconfigurationrequest)> | no |  | The license configurations. |
| `HibernationOptions` | [LaunchTemplateHibernationOptionsRequest](shapes-7.md#launchtemplatehibernationoptionsrequest) | no |  | Indicates whether an instance is enabled for hibernation. This parameter is valid only if the instance meets the [hibernation prerequisites](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html). For more information, see [Hibernate your Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the Amazon EC2 User Guide. |
| `MetadataOptions` | [LaunchTemplateInstanceMetadataOptionsRequest](shapes-7.md#launchtemplateinstancemetadataoptionsrequest) | no |  | The metadata options for the instance. For more information, see [Configure the Instance Metadata Service options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html) in the Amazon EC2 User Guide. |
| `EnclaveOptions` | [LaunchTemplateEnclaveOptionsRequest](shapes-6.md#launchtemplateenclaveoptionsrequest) | no |  | Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves. For more information, see [What is Nitro Enclaves?](https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave.html) in the Amazon Web Services Nitro Enclaves User Guide.<br>You can't enable Amazon Web Services Nitro Enclaves and hibernation on the same instance. |
| `InstanceRequirements` | [InstanceRequirementsRequest](shapes-13.md#instancerequirementsrequest) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with these attributes.<br>You must specify `VCpuCount` and `MemoryMiB`. All other attributes are optional. Any unspecified optional attribute is set to its default.<br>When you specify multiple attributes, you get instance types that satisfy all of the specified attributes. If you specify multiple values for an attribute, you get instance types that satisfy any of the specified values.<br>To limit the list of instance types from which Amazon EC2 can identify matching instance types, you can use one of the following parameters, but not both in the same request:<br>- `AllowedInstanceTypes` - The instance types to include in the list. All other instance types are ignored, even if they match your specified attributes.<br>- `ExcludedInstanceTypes` - The instance types to exclude from the list, even if they match your specified attributes.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`.<br>Attribute-based instance type selection is only supported when using Auto Scaling groups, EC2 Fleet, and Spot Fleet to launch instances. If you plan to use the launch template in the [launch instance wizard](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-instance-wizard.html), or with the [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html) API or [AWS::EC2::Instance](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-ec2-instance.html) Amazon Web Services CloudFormation resource, you can't specify `InstanceRequirements`.<br>For more information, see [Specify attributes for instance type selection for EC2 Fleet or Spot Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html) and [Spot placement score](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-placement-score.html) in the Amazon EC2 User Guide. |
| `PrivateDnsNameOptions` | [LaunchTemplatePrivateDnsNameOptionsRequest](shapes-7.md#launchtemplateprivatednsnameoptionsrequest) | no |  | The options for the instance hostname. The default values are inherited from the subnet. |
| `MaintenanceOptions` | [LaunchTemplateInstanceMaintenanceOptionsRequest](shapes-7.md#launchtemplateinstancemaintenanceoptionsrequest) | no |  | The maintenance options for the instance. |
| `DisableApiStop` | boolean | no |  | Indicates whether to enable the instance for stop protection. For more information, see [Enable stop protection for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-stop-protection.html) in the Amazon EC2 User Guide. |
| `Operator` | [OperatorRequest](shapes-8.md#operatorrequest) | no |  | The entity that manages the launch template. |
| `NetworkPerformanceOptions` | [LaunchTemplateNetworkPerformanceOptionsRequest](shapes-7.md#launchtemplatenetworkperformanceoptionsrequest) | no |  | Contains launch template settings to boost network performance for the type of workload that runs on your instance. |
| `SecondaryInterfaces` | list<[LaunchTemplateInstanceSecondaryInterfaceSpecificationRequest](shapes-9.md#launchtemplateinstancesecondaryinterfacespecificationrequest)> | no |  | The secondary interfaces to associate with instances launched from the template. |

### RequestSpotLaunchSpecification

- Kind: structure
- Describes the launch specification for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups. |
| `SecurityGroups` | list<string> | no |  | Not supported. |
| `AddressingType` | string | no |  | Deprecated. |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> | no |  | The block device mapping entries. You can't specify both a snapshot ID and an encryption value. This is because only blank volumes can be encrypted on creation. If a snapshot is the basis for a volume, it is not blank and its encryption status is used for the volume encryption status. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instance is optimized for EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS Optimized instance.<br>Default: `false` |
| `IamInstanceProfile` | [IamInstanceProfileSpecification](shapes-4.md#iaminstanceprofilespecification) | no |  | The IAM instance profile. |
| `ImageId` | string | no |  | The ID of the AMI. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. Only one instance type can be specified. |
| `KernelId` | string | no |  | The ID of the kernel. |
| `KeyName` | string | no |  | The name of the key pair. |
| `Monitoring` | [RunInstancesMonitoringEnabled](shapes-9.md#runinstancesmonitoringenabled) | no |  | Indicates whether basic or detailed monitoring is enabled for the instance.<br>Default: Disabled |
| `NetworkInterfaces` | list<[InstanceNetworkInterfaceSpecification](shapes-8.md#instancenetworkinterfacespecification)> | no |  | The network interfaces. If you specify a network interface, you must specify subnet IDs and security group IDs using the network interface. |
| `Placement` | [SpotPlacement](shapes-12.md#spotplacement) | no |  | The placement information for the instance. |
| `RamdiskId` | string | no |  | The ID of the RAM disk. |
| `SubnetId` | string | no |  | The ID of the subnet in which to launch the instance. |
| `UserData` | string | no | sensitive | The base64-encoded user data that instances use when starting up. User data is limited to 16 KB. |

### Reservation

- Kind: structure
- Describes a launch request for one or more instances, and includes owner, requester, and security group information that applies to all instances in the launch request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationId` | string | no |  | The ID of the reservation. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the reservation. |
| `RequesterId` | string | no |  | The ID of the requester that launched the instances on your behalf (for example, Amazon Web Services Management Console or Auto Scaling). |
| `Groups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> | no |  | Not supported. |
| `Instances` | list<[Instance](shapes-14.md#instance)> | no |  | The instances. |

### ResponseLaunchTemplateData

- Kind: structure
- The information for a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KernelId` | string | no |  | The ID of the kernel, if applicable. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instance is optimized for Amazon EBS I/O. |
| `IamInstanceProfile` | [LaunchTemplateIamInstanceProfileSpecification](shapes-7.md#launchtemplateiaminstanceprofilespecification) | no |  | The IAM instance profile. |
| `BlockDeviceMappings` | list<[LaunchTemplateBlockDeviceMapping](shapes-14.md#launchtemplateblockdevicemapping)> | no |  | The block device mappings. |
| `NetworkInterfaces` | list<[LaunchTemplateInstanceNetworkInterfaceSpecification](shapes-8.md#launchtemplateinstancenetworkinterfacespecification)> | no |  | The network interfaces. |
| `ImageId` | string | no |  | The ID of the AMI or a Systems Manager parameter. The Systems Manager parameter will resolve to the ID of the AMI at instance launch.<br>The value depends on what you specified in the request. The possible values are:<br>- If an AMI ID was specified in the request, then this is the AMI ID.<br>- If a Systems Manager parameter was specified in the request, and `ResolveAlias` was configured as `true`, then this is the AMI ID that the parameter is mapped to in the Parameter Store.<br>- If a Systems Manager parameter was specified in the request, and `ResolveAlias` was configured as `false`, then this is the parameter value.<br>For more information, see [Use a Systems Manager parameter instead of an AMI ID](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#use-an-ssm-parameter-instead-of-an-ami-id) in the Amazon EC2 User Guide. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `KeyName` | string | no |  | The name of the key pair. |
| `Monitoring` | [LaunchTemplatesMonitoring](shapes-7.md#launchtemplatesmonitoring) | no |  | The monitoring for the instance. |
| `Placement` | [LaunchTemplatePlacement](shapes-12.md#launchtemplateplacement) | no |  | The placement of the instance. |
| `RamDiskId` | string | no |  | The ID of the RAM disk, if applicable. |
| `DisableApiTermination` | boolean | no |  | If set to `true`, indicates that the instance cannot be terminated using the Amazon EC2 console, command line tool, or API. |
| `InstanceInitiatedShutdownBehavior` | [ShutdownBehavior](shapes-10.md#shutdownbehavior) | no |  | Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown). |
| `UserData` | string | no | sensitive | The user data for the instance. |
| `TagSpecifications` | list<[LaunchTemplateTagSpecification](shapes-11.md#launchtemplatetagspecification)> | no |  | The tags that are applied to the resources that are created during instance launch. |
| `ElasticGpuSpecifications` | list<[ElasticGpuSpecificationResponse](shapes-3.md#elasticgpuspecificationresponse)> | no |  | Deprecated.<br>Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024. |
| `ElasticInferenceAccelerators` | list<[LaunchTemplateElasticInferenceAcceleratorResponse](shapes-6.md#launchtemplateelasticinferenceacceleratorresponse)> | no |  | Note:<br>Amazon Elastic Inference is no longer available.<br>An elastic inference accelerator to associate with the instance. Elastic inference accelerators are a resource you can attach to your Amazon EC2 instances to accelerate your Deep Learning (DL) inference workloads.<br>You cannot specify accelerators from different generations in the same request. |
| `SecurityGroupIds` | list<string> | no |  | The security group IDs. |
| `SecurityGroups` | list<string> | no |  | The security group names. |
| `InstanceMarketOptions` | [LaunchTemplateInstanceMarketOptions](shapes-10.md#launchtemplateinstancemarketoptions) | no |  | The market (purchasing) option for the instances. |
| `CreditSpecification` | [CreditSpecification](shapes-2.md#creditspecification) | no |  | The credit option for CPU usage of the instance. |
| `CpuOptions` | [LaunchTemplateCpuOptions](shapes-7.md#launchtemplatecpuoptions) | no |  | The CPU options for the instance. For more information, see [CPU options for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html) in the Amazon EC2 User Guide. |
| `CapacityReservationSpecification` | [LaunchTemplateCapacityReservationSpecificationResponse](shapes-6.md#launchtemplatecapacityreservationspecificationresponse) | no |  | Information about the Capacity Reservation targeting option. |
| `LicenseSpecifications` | list<[LaunchTemplateLicenseConfiguration](shapes-7.md#launchtemplatelicenseconfiguration)> | no |  | The license configurations. |
| `HibernationOptions` | [LaunchTemplateHibernationOptions](shapes-7.md#launchtemplatehibernationoptions) | no |  | Indicates whether an instance is configured for hibernation. For more information, see [Hibernate your Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the Amazon EC2 User Guide. |
| `MetadataOptions` | [LaunchTemplateInstanceMetadataOptions](shapes-7.md#launchtemplateinstancemetadataoptions) | no |  | The metadata options for the instance. For more information, see [Configure the Instance Metadata Service options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html) in the Amazon EC2 User Guide. |
| `EnclaveOptions` | [LaunchTemplateEnclaveOptions](shapes-6.md#launchtemplateenclaveoptions) | no |  | Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves. |
| `InstanceRequirements` | [InstanceRequirements](shapes-13.md#instancerequirements) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with these attributes.<br>If you specify `InstanceRequirements`, you can't specify `InstanceTypes`. |
| `PrivateDnsNameOptions` | [LaunchTemplatePrivateDnsNameOptions](shapes-7.md#launchtemplateprivatednsnameoptions) | no |  | The options for the instance hostname. |
| `MaintenanceOptions` | [LaunchTemplateInstanceMaintenanceOptions](shapes-7.md#launchtemplateinstancemaintenanceoptions) | no |  | The maintenance options for your instance. |
| `DisableApiStop` | boolean | no |  | Indicates whether the instance is enabled for stop protection. For more information, see [Enable stop protection for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-stop-protection.html) in the Amazon EC2 User Guide. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The entity that manages the launch template. |
| `NetworkPerformanceOptions` | [LaunchTemplateNetworkPerformanceOptions](shapes-7.md#launchtemplatenetworkperformanceoptions) | no |  | Contains the launch template settings for network performance options for your instance. |
| `SecondaryInterfaces` | list<[LaunchTemplateInstanceSecondaryInterfaceSpecification](shapes-9.md#launchtemplateinstancesecondaryinterfacespecification)> | no |  | The secondary interfaces associated with the launch template. |

### SpotFleetLaunchSpecification

- Kind: structure
- Describes the launch specification for one or more Spot Instances. If you include On-Demand capacity in your fleet request or want to specify an EFA network device, you can't use `SpotFleetLaunchSpecification`; you must use [LaunchTemplateConfig](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_LaunchTemplateConfig.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressingType` | string | no |  | Deprecated. |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> | no |  | One or more block devices that are mapped to the Spot Instances. You can't specify both a snapshot ID and an encryption value. This is because only blank volumes can be encrypted on creation. If a snapshot is the basis for a volume, it is not blank and its encryption status is used for the volume encryption status. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instances are optimized for EBS I/O. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS Optimized instance.<br>Default: `false` |
| `IamInstanceProfile` | [IamInstanceProfileSpecification](shapes-4.md#iaminstanceprofilespecification) | no |  | The IAM instance profile. |
| `ImageId` | string | no |  | The ID of the AMI. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `KernelId` | string | no |  | The ID of the kernel. |
| `KeyName` | string | no |  | The name of the key pair. |
| `Monitoring` | [SpotFleetMonitoring](shapes-10.md#spotfleetmonitoring) | no |  | Enable or disable monitoring for the instances. |
| `NetworkInterfaces` | list<[InstanceNetworkInterfaceSpecification](shapes-8.md#instancenetworkinterfacespecification)> | no |  | The network interfaces.<br>Note:<br>`SpotFleetLaunchSpecification` does not support Elastic Fabric Adapter (EFA). You must use [LaunchTemplateConfig](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_LaunchTemplateConfig.html) instead. |
| `Placement` | [SpotPlacement](shapes-12.md#spotplacement) | no |  | The placement information. |
| `RamdiskId` | string | no |  | The ID of the RAM disk. Some kernels require additional drivers at launch. Check the kernel requirements for information about whether you need to specify a RAM disk. To find kernel requirements, refer to the Amazon Web Services Resource Center and search for the kernel ID. |
| `SpotPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter. |
| `SubnetId` | string | no |  | The IDs of the subnets in which to launch the instances. To specify multiple subnets, separate them using commas; for example, "subnet-1234abcdeexample1, subnet-0987cdef6example2".<br>If you specify a network interface, you must specify any subnets as part of the network interface instead of using this parameter. |
| `UserData` | string | no | sensitive | The base64-encoded user data that instances use when starting up. User data is limited to 16 KB. |
| `WeightedCapacity` | double | no |  | The number of units provided by the specified instance type. These are the same units that you chose to set the target capacity in terms of instances, or a performance characteristic such as vCPUs, memory, or I/O.<br>If the target capacity divided by this value is not a whole number, Amazon EC2 rounds the number of instances to the next whole number. If this value is not specified, the default is 1.<br>Note:<br>When specifying weights, the price used in the `lowestPrice` and `priceCapacityOptimized` allocation strategies is per unit hour (where the instance price is divided by the specified weight). However, if all the specified weights are above the requested `TargetCapacity`, resulting in only 1 instance being launched, the price used is per instance hour. |
| `TagSpecifications` | list<[SpotFleetTagSpecification](shapes-11.md#spotfleettagspecification)> | no |  | The tags to apply during creation. |
| `InstanceRequirements` | [InstanceRequirements](shapes-13.md#instancerequirements) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with those attributes.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`. |
| `SecurityGroups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> | no |  | The security groups.<br>If you specify a network interface, you must specify any security groups as part of the network interface instead of using this parameter. |

### SpotFleetRequestConfig

- Kind: structure
- Describes a Spot Fleet request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivityStatus` | [ActivityStatus](shapes-1.md#activitystatus) | no |  | The progress of the Spot Fleet request. If there is an error, the status is `error`. After all requests are placed, the status is `pending_fulfillment`. If the size of the fleet is equal to or greater than its target capacity, the status is `fulfilled`. If the size of the fleet is decreased, the status is `pending_termination` while Spot Instances are terminating. |
| `CreateTime` | timestamp | no |  | The creation date and time of the request. |
| `SpotFleetRequestConfig` | [SpotFleetRequestConfigData](shapes-14.md#spotfleetrequestconfigdata) | no |  | The configuration of the Spot Fleet request. |
| `SpotFleetRequestId` | string | no |  | The ID of the Spot Fleet request. |
| `SpotFleetRequestState` | [BatchState](shapes-1.md#batchstate) | no |  | The state of the Spot Fleet request. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for a Spot Fleet resource. |

### SpotFleetRequestConfigData

- Kind: structure
- Describes the configuration of a Spot Fleet request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [AllocationStrategy](shapes-1.md#allocationstrategy) | no |  | The strategy that determines how to allocate the target Spot Instance capacity across the Spot Instance pools specified by the Spot Fleet launch configuration. For more information, see [Allocation strategies for Spot Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet-allocation-strategy.html) in the Amazon EC2 User Guide.<br>priceCapacityOptimized (recommended)<br>Spot Fleet identifies the pools with the highest capacity availability for the number of instances that are launching. This means that we will request Spot Instances from the pools that we believe have the lowest chance of interruption in the near term. Spot Fleet then requests Spot Instances from the lowest priced of these pools.<br>capacityOptimized<br>Spot Fleet identifies the pools with the highest capacity availability for the number of instances that are launching. This means that we will request Spot Instances from the pools that we believe have the lowest chance of interruption in the near term. To give certain instance types a higher chance of launching first, use `capacityOptimizedPrioritized`. Set a priority for each instance type by using the `Priority` parameter for `LaunchTemplateOverrides`. You can assign the same priority to different `LaunchTemplateOverrides`. EC2 implements the priorities on a best-effort basis, but optimizes for capacity first. `capacityOptimizedPrioritized` is supported only if your Spot Fleet uses a launch template. Note that if the `OnDemandAllocationStrategy` is set to `prioritized`, the same priority is applied when fulfilling On-Demand capacity.<br>diversified<br>Spot Fleet requests instances from all of the Spot Instance pools that you specify.<br>lowestPrice (not recommended)<br>Important:<br>We don't recommend the `lowestPrice` allocation strategy because it has the highest risk of interruption for your Spot Instances.<br>Spot Fleet requests instances from the lowest priced Spot Instance pool that has available capacity. If the lowest priced pool doesn't have available capacity, the Spot Instances come from the next lowest priced pool that has available capacity. If a pool runs out of capacity before fulfilling your desired capacity, Spot Fleet will continue to fulfill your request by drawing from the next lowest priced pool. To ensure that your desired capacity is met, you might receive Spot Instances from several pools. Because this strategy only considers instance price and not capacity availability, it might lead to high interruption rates.<br>Default: `lowestPrice` |
| `OnDemandAllocationStrategy` | [OnDemandAllocationStrategy](shapes-8.md#ondemandallocationstrategy) | no |  | The order of the launch template overrides to use in fulfilling On-Demand capacity. If you specify `lowestPrice`, Spot Fleet uses price to determine the order, launching the lowest price first. If you specify `prioritized`, Spot Fleet uses the priority that you assign to each Spot Fleet launch template override, launching the highest priority first. If you do not specify a value, Spot Fleet defaults to `lowestPrice`. |
| `SpotMaintenanceStrategies` | [SpotMaintenanceStrategies](shapes-10.md#spotmaintenancestrategies) | no |  | The strategies for managing your Spot Instances that are at an elevated risk of being interrupted. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of your listings. This helps to avoid duplicate listings. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `ExcessCapacityTerminationPolicy` | [ExcessCapacityTerminationPolicy](shapes-3.md#excesscapacityterminationpolicy) | no |  | Indicates whether running instances should be terminated if you decrease the target capacity of the Spot Fleet request below the current size of the Spot Fleet.<br>Supported only for fleets of type `maintain`. |
| `FulfilledCapacity` | double | no |  | The number of units fulfilled by this request compared to the set target capacity. You cannot set this value. |
| `OnDemandFulfilledCapacity` | double | no |  | The number of On-Demand units fulfilled by this request compared to the set target On-Demand capacity. |
| `IamFleetRole` | string | yes |  | The Amazon Resource Name (ARN) of an Identity and Access Management (IAM) role that grants the Spot Fleet the permission to request, launch, terminate, and tag instances on your behalf. For more information, see [Spot Fleet prerequisites](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet-requests.html#spot-fleet-prerequisites) in the Amazon EC2 User Guide. Spot Fleet can terminate Spot Instances on your behalf when you cancel its Spot Fleet request using [CancelSpotFleetRequests](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CancelSpotFleetRequests) or when the Spot Fleet request expires, if you set `TerminateInstancesWithExpiration`. |
| `LaunchSpecifications` | list<[SpotFleetLaunchSpecification](shapes-14.md#spotfleetlaunchspecification)> | no |  | The launch specifications for the Spot Fleet request. If you specify `LaunchSpecifications`, you can't specify `LaunchTemplateConfigs`. If you include On-Demand capacity in your request, you must use `LaunchTemplateConfigs`.<br>Note:<br>If an AMI specified in a launch specification is deregistered or disabled, no new instances can be launched from the AMI. For fleets of type `maintain`, the target capacity will not be maintained. |
| `LaunchTemplateConfigs` | list<[LaunchTemplateConfig](shapes-13.md#launchtemplateconfig)> | no |  | The launch template and overrides. If you specify `LaunchTemplateConfigs`, you can't specify `LaunchSpecifications`. If you include On-Demand capacity in your request, you must use `LaunchTemplateConfigs`. |
| `SpotPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter. |
| `TargetCapacity` | integer | yes |  | The number of units to request for the Spot Fleet. You can choose to set the target capacity in terms of instances or a performance characteristic that is important to your application workload, such as vCPUs, memory, or I/O. If the request type is `maintain`, you can specify a target capacity of 0 and add capacity later. |
| `OnDemandTargetCapacity` | integer | no |  | The number of On-Demand units to request. You can choose to set the target capacity in terms of instances or a performance characteristic that is important to your application workload, such as vCPUs, memory, or I/O. If the request type is `maintain`, you can specify a target capacity of 0 and add capacity later. |
| `OnDemandMaxTotalPrice` | string | no |  | The maximum amount per hour for On-Demand Instances that you're willing to pay. You can use the `onDemandMaxTotalPrice` parameter, the `spotMaxTotalPrice` parameter, or both parameters to ensure that your fleet cost does not exceed your budget. If you set a maximum price per hour for the On-Demand Instances and Spot Instances in your request, Spot Fleet will launch instances until it reaches the maximum amount you're willing to pay. When the maximum amount you're willing to pay is reached, the fleet stops launching instances even if it hasn’t met the target capacity.<br>Note:<br>If your fleet includes T instances that are configured as `unlimited`, and if their average CPU usage exceeds the baseline utilization, you will incur a charge for surplus credits. The `onDemandMaxTotalPrice` does not account for surplus credits, and, if you use surplus credits, your final cost might be higher than what you specified for `onDemandMaxTotalPrice`. For more information, see [Surplus credits can incur charges](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode-concepts.html#unlimited-mode-surplus-credits) in the Amazon EC2 User Guide. |
| `SpotMaxTotalPrice` | string | no |  | The maximum amount per hour for Spot Instances that you're willing to pay. You can use the `spotMaxTotalPrice` parameter, the `onDemandMaxTotalPrice` parameter, or both parameters to ensure that your fleet cost does not exceed your budget. If you set a maximum price per hour for the On-Demand Instances and Spot Instances in your request, Spot Fleet will launch instances until it reaches the maximum amount you're willing to pay. When the maximum amount you're willing to pay is reached, the fleet stops launching instances even if it hasn’t met the target capacity.<br>Note:<br>If your fleet includes T instances that are configured as `unlimited`, and if their average CPU usage exceeds the baseline utilization, you will incur a charge for surplus credits. The `spotMaxTotalPrice` does not account for surplus credits, and, if you use surplus credits, your final cost might be higher than what you specified for `spotMaxTotalPrice`. For more information, see [Surplus credits can incur charges](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode-concepts.html#unlimited-mode-surplus-credits) in the Amazon EC2 User Guide. |
| `TerminateInstancesWithExpiration` | boolean | no |  | Indicates whether running Spot Instances are terminated when the Spot Fleet request expires. |
| `Type` | [FleetType](shapes-3.md#fleettype) | no |  | The type of request. Indicates whether the Spot Fleet only requests the target capacity or also attempts to maintain it. When this value is `request`, the Spot Fleet only places the required requests. It does not attempt to replenish Spot Instances if capacity is diminished, nor does it submit requests in alternative Spot pools if capacity is not available. When this value is `maintain`, the Spot Fleet maintains the target capacity. The Spot Fleet places the required requests to meet capacity and automatically replenishes any interrupted instances. Default: `maintain`. `instant` is listed but is not used by Spot Fleet. |
| `ValidFrom` | timestamp | no |  | The start date and time of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). By default, Amazon EC2 starts fulfilling the request immediately. |
| `ValidUntil` | timestamp | no |  | The end date and time of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). After the end date and time, no new Spot Instance requests are placed or able to fulfill the request. If no value is specified, the Spot Fleet request remains until you cancel it. |
| `ReplaceUnhealthyInstances` | boolean | no |  | Indicates whether Spot Fleet should replace unhealthy instances. |
| `InstanceInterruptionBehavior` | [InstanceInterruptionBehavior](shapes-4.md#instanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted. The default is `terminate`. |
| `LoadBalancersConfig` | [LoadBalancersConfig](shapes-12.md#loadbalancersconfig) | no |  | One or more Classic Load Balancers and target groups to attach to the Spot Fleet request. Spot Fleet registers the running Spot Instances with the specified Classic Load Balancers and target groups.<br>With Network Load Balancers, Spot Fleet cannot register instances that have the following instance types: C1, CC1, CC2, CG1, CG2, CR1, CS1, G1, G2, HI1, HS1, M1, M2, M3, and T1. |
| `InstancePoolsToUseCount` | integer | no |  | The number of Spot pools across which to allocate your target Spot capacity. Valid only when Spot AllocationStrategy is set to `lowest-price`. Spot Fleet selects the cheapest Spot pools and evenly allocates your target Spot capacity across the number of Spot pools that you specify.<br>Note that Spot Fleet attempts to draw Spot Instances from the number of pools that you specify on a best effort basis. If a pool runs out of Spot capacity before fulfilling your target capacity, Spot Fleet will continue to fulfill your request by drawing from the next cheapest pool. To ensure that your target capacity is met, you might receive Spot Instances from more than the number of pools that you specified. Similarly, if most of the pools have no Spot capacity, you might receive your full target capacity from fewer than the number of pools that you specified. |
| `Context` | string | no |  | Reserved. |
| `TargetCapacityUnitType` | [TargetCapacityUnitType](shapes-12.md#targetcapacityunittype) | no |  | The unit for the target capacity. You can specify this parameter only when using attribute-based instance type selection.<br>Default: `units` (the number of instances) |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key-value pair for tagging the Spot Fleet request on creation. The value for `ResourceType` must be `spot-fleet-request`, otherwise the Spot Fleet request fails. To tag instances at launch, specify the tags in the [launch template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html#create-launch-template) (valid only if you use `LaunchTemplateConfigs`) or in the `[SpotFleetTagSpecification](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SpotFleetTagSpecification.html)` (valid only if you use `LaunchSpecifications`). For information about tagging after launch, see [Tag your resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#tag-resources). |

### SpotInstanceRequest

- Kind: structure
- Describes a Spot Instance request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActualBlockHourlyPrice` | string | no |  | Deprecated. |
| `AvailabilityZoneGroup` | string | no |  | The Availability Zone group. If you specify the same Availability Zone group for all Spot Instance requests, all Spot Instances are launched in the same Availability Zone. |
| `BlockDurationMinutes` | integer | no |  | Deprecated. |
| `CreateTime` | timestamp | no |  | The date and time when the Spot Instance request was created, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |
| `Fault` | [SpotInstanceStateFault](shapes-10.md#spotinstancestatefault) | no |  | The fault codes for the Spot Instance request, if any. |
| `InstanceId` | string | no |  | The instance ID, if an instance has been launched to fulfill the Spot Instance request. |
| `LaunchGroup` | string | no |  | The instance launch group. Launch groups are Spot Instances that launch together and terminate together. |
| `LaunchSpecification` | [LaunchSpecification](shapes-14.md#launchspecification) | no |  | Additional information for launching instances. |
| `LaunchedAvailabilityZone` | string | no |  | The Availability Zone in which the request is launched.<br>Either `launchedAvailabilityZone` or `launchedAvailabilityZoneId` can be specified, but not both |
| `LaunchedAvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which the request is launched.<br>Either `launchedAvailabilityZone` or `launchedAvailabilityZoneId` can be specified, but not both |
| `ProductDescription` | [RIProductDescription](shapes-8.md#riproductdescription) | no |  | The product description associated with the Spot Instance. |
| `SpotInstanceRequestId` | string | no |  | The ID of the Spot Instance request. |
| `SpotPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter. |
| `State` | [SpotInstanceState](shapes-10.md#spotinstancestate) | no |  | The state of the Spot Instance request. Spot request status information helps track your Spot Instance requests. For more information, see [Spot request status](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-request-status.html) in the Amazon EC2 User Guide. |
| `Status` | [SpotInstanceStatus](shapes-10.md#spotinstancestatus) | no |  | The status code and status message describing the Spot Instance request. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the resource. |
| `Type` | [SpotInstanceType](shapes-10.md#spotinstancetype) | no |  | The Spot Instance request type. |
| `ValidFrom` | timestamp | no |  | The start date of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). The request becomes active at this date and time. |
| `ValidUntil` | timestamp | no |  | The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ).<br>- For a persistent request, the request remains active until the `validUntil` date and time is reached. Otherwise, the request remains active until you cancel it.<br>- For a one-time request, the request remains active until all instances launch, the request is canceled, or the `validUntil` date and time is reached. By default, the request is valid for 7 days from the date the request was created. |
| `InstanceInterruptionBehavior` | [InstanceInterruptionBehavior](shapes-4.md#instanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted. |

### VirtualEdgeNetworkGateway

- Kind: structure
- Describes a virtual edge network gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayId` | string | no |  | The ID of the virtual edge network gateway. |
| `VirtualEdgeNetworkGatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the virtual edge network gateway. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the virtual edge network gateway. |
| `SecondaryNetworkId` | string | no |  | The ID of the secondary network that contains the virtual edge network gateway. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the virtual edge network gateway. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the virtual edge network gateway. |
| `State` | [VirtualEdgeNetworkGatewayState](shapes-14.md#virtualedgenetworkgatewaystate) | no |  | The state of the virtual edge network gateway. |
| `StateReason` | string | no |  | The reason for the current state of the virtual edge network gateway. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the virtual edge network gateway. |

### VirtualEdgeNetworkGatewayAllowedAdvertisement

- Kind: structure
- Describes an allowed advertisement for a virtual edge network gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayId` | string | no |  | The ID of the virtual edge network gateway. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool that manages the CIDR block. |
| `Ipv4CidrBlock` | string | no |  | The IPv4 CIDR block that the virtual edge network gateway is allowed to advertise. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block that the virtual edge network gateway is allowed to advertise. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the allowed advertisement. |
| `State` | [VirtualEdgeNetworkGatewayAllowedAdvertisementState](shapes-13.md#virtualedgenetworkgatewayallowedadvertisementstate) | no |  | The state of the allowed advertisement. |
| `StateReason` | string | no |  | The reason for the current state of the allowed advertisement. |
| `Types` | list<[VirtualEdgeNetworkGatewayAllowedAdvertisementType](shapes-14.md#virtualedgenetworkgatewayallowedadvertisementtype)> | no |  | The locations where the CIDR block can be advertised. |

### VirtualEdgeNetworkGatewayAllowedAdvertisementType

- Kind: enum

| Value | Description |
|---|---|
| `internet` |  |
| `aws-global-network` |  |

### VirtualEdgeNetworkGatewayRoute

- Kind: structure
- Describes a static route in a virtual edge network gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableId` | string | no |  | The ID of the virtual edge network gateway route table. |
| `Ipv4DestinationCidrBlock` | string | no |  | The IPv4 CIDR block used for the destination match. |
| `Ipv6DestinationCidrBlock` | string | no |  | The IPv6 CIDR block used for the destination match. |
| `TargetType` | [VirtualEdgeNetworkGatewayRouteTargetType](shapes-14.md#virtualedgenetworkgatewayroutetargettype) | no |  | The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:<br>- `blackhole` – Drops matching traffic.<br>- `internet` – Forwards matching traffic to the internet.<br>- `subnet` – Forwards matching traffic to a secondary subnet. |
| `Targets` | list<[VirtualEdgeNetworkGatewayRouteTarget](shapes-14.md#virtualedgenetworkgatewayroutetarget)> | no |  | The targets that the route forwards traffic to. A target is one of the following:<br>- A blackhole, which drops the traffic.<br>- An IP address.<br>- A secondary subnet.<br>- The internet. |
| `ReachabilityScopes` | list<[VirtualEdgeNetworkGatewayRouteReachabilityScope](shapes-14.md#virtualedgenetworkgatewayroutereachabilityscope)> | no |  | The reachability scopes of the route, which determine where the route is advertised. |
| `RoutePreference` | integer | no |  | The route preference. The gateway uses the most specific route that matches a destination. When routes for the same destination conflict, the route with the lowest route preference takes precedence. The default is 1 for static routes and 100 for routes learned from route server peers. |
| `Mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes, for the route. The MTU is 1500 for routes with the target type `internet`, and 8500 for other routes. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the route. |

### VirtualEdgeNetworkGatewayRouteAnnouncementTarget

- Kind: enum

| Value | Description |
|---|---|
| `local` |  |
| `aws-global-network` |  |
| `internet` |  |

### VirtualEdgeNetworkGatewayRouteBorderScope

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `continental` |  |
| `global` |  |

### VirtualEdgeNetworkGatewayRouteFibEntry

- Kind: structure
- Describes a route in the forwarding information base (FIB) of a virtual edge network gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4DestinationCidrBlock` | string | no |  | The IPv4 CIDR block used for the destination match. |
| `Ipv6DestinationCidrBlock` | string | no |  | The IPv6 CIDR block used for the destination match. |
| `TargetType` | [VirtualEdgeNetworkGatewayRouteTargetType](shapes-14.md#virtualedgenetworkgatewayroutetargettype) | no |  | The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:<br>- `blackhole` – Drops matching traffic.<br>- `internet` – Forwards matching traffic to the internet.<br>- `subnet` – Forwards matching traffic to a secondary subnet. |
| `Targets` | list<[VirtualEdgeNetworkGatewayRouteTarget](shapes-14.md#virtualedgenetworkgatewayroutetarget)> | no |  | The targets that the route forwards traffic to. A target is one of the following:<br>- A blackhole, which drops the traffic.<br>- An IP address.<br>- A secondary subnet.<br>- The internet. |
| `Mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes, for the route. |

### VirtualEdgeNetworkGatewayRouteFilteredReason

- Kind: enum

| Value | Description |
|---|---|
| `route-propagation-disabled` |  |
| `prefix-not-allowed` |  |
| `bogon-or-martian` |  |
| `prefix-length-exceeded` |  |
| `prefix-limit-exceeded` |  |
| `transit-violation` |  |
| `dampened` |  |
| `another-route-preferred` |  |
| `private-prefix-requires-community` |  |
| `invalid-prepend-value` |  |
| `invalid-scope-community-value` |  |
| `internal-error` |  |

### VirtualEdgeNetworkGatewayRouteInternetScope

- Kind: enum

| Value | Description |
|---|---|
| `city` |  |

### VirtualEdgeNetworkGatewayRouteOrigin

- Kind: enum

| Value | Description |
|---|---|
| `create-virtual-edge-network-gateway-route` |  |
| `route-server-peer-endpoint-1` |  |
| `route-server-peer-endpoint-2` |  |

### VirtualEdgeNetworkGatewayRouteReachabilityScope

- Kind: enum

| Value | Description |
|---|---|
| `internet` |  |
| `aws-global-network` |  |

### VirtualEdgeNetworkGatewayRouteRequest

- Kind: structure
- Describes a static route to create in a virtual edge network gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4DestinationCidrBlock` | string | no |  | The IPv4 CIDR block used for the destination match. You must specify either `Ipv4DestinationCidrBlock` or `Ipv6DestinationCidrBlock`, but not both, and it must match the address family of the route table. |
| `Ipv6DestinationCidrBlock` | string | no |  | The IPv6 CIDR block used for the destination match. You must specify either `Ipv4DestinationCidrBlock` or `Ipv6DestinationCidrBlock`, but not both, and it must match the address family of the route table. |
| `TargetType` | [VirtualEdgeNetworkGatewayRouteTargetType](shapes-14.md#virtualedgenetworkgatewayroutetargettype) | no |  | The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:<br>- `blackhole` – Drops matching traffic.<br>- `internet` – Forwards matching traffic to the internet.<br>- `subnet` – Forwards matching traffic to a secondary subnet. |
| `Targets` | list<[VirtualEdgeNetworkGatewayRouteTargetRequest](shapes-14.md#virtualedgenetworkgatewayroutetargetrequest)> | no |  | The targets of the route. For the target type `subnet`, you must specify at least one target. For the target types `blackhole` and `internet`, you can't specify targets. |
| `ReachabilityScopes` | list<[VirtualEdgeNetworkGatewayRouteReachabilityScope](shapes-14.md#virtualedgenetworkgatewayroutereachabilityscope)> | no |  | The reachability scopes of the route, which determine where the route is advertised. You can specify reachability scopes only for routes with the target type `subnet`. If you don't specify a reachability scope, the route isn't advertised. |
| `RoutePreference` | integer | no |  | The route preference. The gateway uses the most specific route that matches a destination. When routes for the same destination conflict, the route with the lowest route preference takes precedence. Valid values are from 0 to 255. The default is 1. |

### VirtualEdgeNetworkGatewayRouteRibEntry

- Kind: structure
- Describes a route in the routing information base (RIB) of a virtual edge network gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4DestinationCidrBlock` | string | no |  | The IPv4 CIDR block used for the destination match. |
| `Ipv6DestinationCidrBlock` | string | no |  | The IPv6 CIDR block used for the destination match. |
| `TargetType` | [VirtualEdgeNetworkGatewayRouteTargetType](shapes-14.md#virtualedgenetworkgatewayroutetargettype) | no |  | The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:<br>- `blackhole` – Drops matching traffic.<br>- `internet` – Forwards matching traffic to the internet.<br>- `subnet` – Forwards matching traffic to a secondary subnet. |
| `Targets` | list<[VirtualEdgeNetworkGatewayRouteTarget](shapes-14.md#virtualedgenetworkgatewayroutetarget)> | no |  | The targets that the route forwards traffic to. A target is one of the following:<br>- A blackhole, which drops the traffic.<br>- An IP address.<br>- A secondary subnet.<br>- The internet. |
| `AnnouncementTarget` | [VirtualEdgeNetworkGatewayRouteAnnouncementTarget](shapes-14.md#virtualedgenetworkgatewayrouteannouncementtarget) | no |  | The highest target to which the route is announced. `local` announces the route within the virtual edge network only. `aws-global-network` also announces it to the Amazon Web Services global network. `internet` also announces it to the internet. |
| `BorderScope` | [VirtualEdgeNetworkGatewayRouteBorderScope](shapes-14.md#virtualedgenetworkgatewayrouteborderscope) | no |  | The scope of the route announcement on the Amazon Web Services network. `region` announces it within the edge location's Amazon Web Services Region. `continental` announces it within the edge location's continent. `global` announces it worldwide. |
| `InternetScope` | [VirtualEdgeNetworkGatewayRouteInternetScope](shapes-14.md#virtualedgenetworkgatewayrouteinternetscope) | no |  | The scope of the route announcement on the internet. `city` announces it to the internet from the edge location's metro only. |
| `PrependCount` | integer | no |  | The number of times the AS path is prepended for the route, from 1 to 3. The value is 0 for blackhole routes. |
| `RoutePreference` | integer | no |  | The route preference of the route. |
| `Origin` | [VirtualEdgeNetworkGatewayRouteOrigin](shapes-14.md#virtualedgenetworkgatewayrouteorigin) | no |  | The origin of the route. Valid values:<br>- `create-virtual-edge-network-gateway-route` – A static route.<br>- `route-server-peer-endpoint-1` – A route learned from a route server peer on route server endpoint 1.<br>- `route-server-peer-endpoint-2` – A route learned from a route server peer on route server endpoint 2. |
| `Status` | [VirtualEdgeNetworkGatewayRouteStatus](shapes-14.md#virtualedgenetworkgatewayroutestatus) | no |  | The status of a route learned from a route server peer. Valid values:<br>- `active` – Both route server endpoints report the same route.<br>- `mismatch` – Only one route server endpoint reports the route, or the endpoints report different versions of it.<br>Static routes don't have a status. |
| `AsPathLength` | integer | no |  | The length of the BGP AS path of the route. |
| `Med` | integer | no |  | The BGP multi-exit discriminator (MED) of the route. |
| `LocalPref` | integer | no |  | The BGP local preference of the route. |
| `Mtu` | integer | no |  | The maximum transmission unit (MTU), in bytes, for the route. |
| `Filtered` | boolean | no |  | Indicates whether the route is filtered out of the forwarding information base (FIB). |
| `FilteredReason` | [VirtualEdgeNetworkGatewayRouteFilteredReason](shapes-14.md#virtualedgenetworkgatewayroutefilteredreason) | no |  | The reason that the route is filtered out of the FIB.<br>- `another-route-preferred` – BGP best-path selection prefers another route for the same prefix (higher local preference, shorter AS path, or lower MED).<br>- `bogon-or-martian` – The route is for a bogon or martian prefix (an address range that shouldn't appear on the public internet) and is announced beyond the virtual edge network. Bogon prefixes include 0.0.0.0/0, 10.0.0.0/8, 100.64.0.0/10, 127.0.0.0/8, 169.254.0.0/16, 172.16.0.0/12, 192.0.2.0/24, 192.168.0.0/16, 198.51.100.0/24, 203.0.113.0/24, 240.0.0.0/4, ::/0, 2001:db8::/32, and fc00::/7.<br>- `dampened` – The route is suppressed because it was repeatedly announced and withdrawn.<br>- `internal-error` – The route is filtered because of an internal error.<br>- `invalid-prepend-value` – The AS path prepend value is invalid. The prepend value must be between 1 and 3.<br>- `invalid-scope-community-value` – The route carries a community with ASN 16509 and an unsupported function or value, or a public prefix doesn't carry an announcement community. The supported announcement communities are `16509:1:1000000`, `16509:1:2100000`, `16509:1:2200000`, `16509:1:2300000`, `16509:1:3110000`, `16509:1:3210000`, and `16509:1:3310000`.<br>- `prefix-length-exceeded` – The route is more specific than the maximum prefix length of the route filter or the maximum prefix length for its announcement target. The maximum prefix length for IPv4 is /32 for `local`, /28 for `aws-global-network`, and /24 for `internet`. For IPv6, the maximum prefix length is /128 for `local`, /64 for `aws-global-network`, and /48 for `internet`.<br>- `prefix-limit-exceeded` – The secondary network has reached the maximum number of routes learned from route server peers for the announcement target.<br>- `prefix-not-allowed` – The route is for a public prefix that isn't covered by an allowed advertisement of the virtual edge network gateway.<br>- `private-prefix-requires-community` – The route is for a private prefix and isn't limited to the virtual edge network. Private prefixes are 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, and 100.64.0.0/10 for IPv4, and unique local address prefixes in fd00::/8 outside fd00::/16 for IPv6. A private prefix must carry the `NO_EXPORT` community, the blackhole community `65535:666`, or the community `16509:1:1000000`.<br>- `route-propagation-disabled` – Route propagation is disabled for the route table association.<br>- `transit-violation` – A prefix learned from Direct Connect is re-advertised beyond the virtual edge network. |

### VirtualEdgeNetworkGatewayRouteStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `mismatch` |  |

### VirtualEdgeNetworkGatewayRouteTable

- Kind: structure
- Describes a virtual edge network gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableId` | string | no |  | The ID of the route table. |
| `VirtualEdgeNetworkGatewayRouteTableArn` | string | no |  | The Amazon Resource Name (ARN) of the route table. |
| `VirtualEdgeNetworkGatewayId` | string | no |  | The ID of the virtual edge network gateway that contains the route table. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the route table. |
| `AddressType` | [VirtualEdgeNetworkGatewayRouteTableAddressType](shapes-14.md#virtualedgenetworkgatewayroutetableaddresstype) | no |  | The address family of the route table. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the route table. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the route table. |
| `State` | [VirtualEdgeNetworkGatewayRouteTableState](shapes-14.md#virtualedgenetworkgatewayroutetablestate) | no |  | The state of the route table. |
| `StateReason` | string | no |  | The reason for the current state of the route table. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the route table. |

### VirtualEdgeNetworkGatewayRouteTableAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### VirtualEdgeNetworkGatewayRouteTableAssociation

- Kind: structure
- Describes an association between a virtual edge network gateway route table and a secondary subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableAssociationId` | string | no |  | The ID of the association. |
| `VirtualEdgeNetworkGatewayRouteTableAssociationArn` | string | no |  | The Amazon Resource Name (ARN) of the association. |
| `VirtualEdgeNetworkGatewayRouteTableId` | string | no |  | The ID of the virtual edge network gateway route table. |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the association. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the association. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the association. |
| `BgpOptions` | [VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions](shapes-14.md#virtualedgenetworkgatewayroutetableassociationbgpoptions) | no |  | The BGP options for routes advertised by route server peers in the secondary subnet. |
| `State` | [VirtualEdgeNetworkGatewayRouteTableAssociationState](shapes-14.md#virtualedgenetworkgatewayroutetableassociationstate) | no |  | The state of the association. |
| `StateReason` | string | no |  | The reason for the current state of the association. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the association. |

### VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions

- Kind: structure
- Describes the BGP options for routes advertised by route server peers in the associated secondary subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutePropagationEnabled` | boolean | no |  | Indicates whether routes that route server peers advertise are propagated to the forwarding information base (FIB). |
| `RouteFilter` | [VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilter](shapes-14.md#virtualedgenetworkgatewayroutetableassociationroutefilter) | no |  | The route filter for routes that route server peers advertise. |

### VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest

- Kind: structure
- Describes the BGP options for routes advertised by route server peers in the associated secondary subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutePropagationEnabled` | boolean | no |  | Indicates whether to propagate routes that route server peers advertise to the forwarding information base (FIB). If `false`, route server peers can establish BGP sessions and their routes are added to the routing information base (RIB), but the routes are filtered out of the FIB. The default is `true`. |
| `RouteFilter` | [VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest](shapes-14.md#virtualedgenetworkgatewayroutetableassociationroutefilterrequest) | no |  | The route filter for routes that route server peers advertise. |

### VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilter

- Kind: structure
- Describes a route filter for a virtual edge network gateway route table association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPrefixLength` | integer | no |  | The maximum prefix length of routes that route server peers can advertise. Routes that are more specific are filtered out of the forwarding information base (FIB). |

### VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest

- Kind: structure
- Describes a route filter for a virtual edge network gateway route table association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPrefixLength` | integer | no |  | The maximum prefix length of routes that route server peers can advertise. Routes that are more specific are filtered out of the forwarding information base (FIB). For IPv4 route tables, the value must be between 12 and 28. For IPv6 route tables, the value must be between 44 and 64. If you don't specify a value, no maximum prefix length applies. |

### VirtualEdgeNetworkGatewayRouteTableAssociationState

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
| `delete-failed` |  |

### VirtualEdgeNetworkGatewayRouteTableState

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
| `delete-failed` |  |

### VirtualEdgeNetworkGatewayRouteTarget

- Kind: structure
- Describes a target of a virtual edge network gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `SecondaryInterfaceId` | string | no |  | The ID of the secondary interface. |
| `Ipv4Address` | string | no |  | The IPv4 address of the target. |
| `Ipv6Address` | string | no |  | The IPv6 address of the target. |
| `Weight` | integer | no |  | The weight of the target. |

### VirtualEdgeNetworkGatewayRouteTargetRequest

- Kind: structure
- Describes a target of a virtual edge network gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `SecondaryInterfaceId` | string | no |  | The ID of the secondary interface. |
| `Ipv4Address` | string | no |  | The IPv4 address of the target. |
| `Ipv6Address` | string | no |  | The IPv6 address of the target. |
| `Weight` | integer | no |  | The weight of the target. A weight of 1 sends traffic to the target. A weight of 0 stops sending traffic to the target. The default is 1. |

### VirtualEdgeNetworkGatewayRouteTargetType

- Kind: enum

| Value | Description |
|---|---|
| `blackhole` |  |
| `internet` |  |
| `subnet` |  |

### VirtualEdgeNetworkGatewayState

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
| `delete-failed` |  |

### VirtualEdgeNetworkRouteServerPeer

- Kind: structure
- Describes a virtual edge network route server peer. Routes that your instances advertise over its BGP sessions are added to the routing information base (RIB) of the associated gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkRouteServerPeerId` | string | no |  | The ID of the route server peer. |
| `VirtualEdgeNetworkRouteServerPeerArn` | string | no |  | The Amazon Resource Name (ARN) of the route server peer. |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the route server peer. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the route server peer. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the route server peer. |
| `AmazonSideAsn` | long | no |  | The autonomous system number (ASN) for the Amazon side of the BGP session. |
| `Ipv4PeerAddressRange` | string | no |  | The IPv4 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. |
| `Ipv6PeerAddressRange` | string | no |  | The IPv6 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. |
| `BgpOptions` | [VirtualEdgeNetworkRouteServerPeerBgpOptions](shapes-14.md#virtualedgenetworkrouteserverpeerbgpoptions) | no |  | The BGP options for the route server peer. |
| `State` | [VirtualEdgeNetworkRouteServerPeerState](shapes-14.md#virtualedgenetworkrouteserverpeerstate) | no |  | The state of the route server peer. |
| `StateReason` | string | no |  | The reason for the current state of the route server peer. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the route server peer. |
| `RouteServerEndpoint` | [VirtualEdgeNetworkRouteServerPeerEndpoint](shapes-14.md#virtualedgenetworkrouteserverpeerendpoint) | no |  | The route server endpoint that the route server peer connects to. |

### VirtualEdgeNetworkRouteServerPeerBfdConfiguration

- Kind: structure
- Describes the Bidirectional Forwarding Detection (BFD) configuration for a virtual edge network route server peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Duration` | integer | no |  | The minimum interval, in milliseconds, between BFD control packets. |
| `Multiplier` | integer | no |  | The number of consecutive BFD control packets that can be missed before the peer is considered unavailable. |

### VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest

- Kind: structure
- Describes the Bidirectional Forwarding Detection (BFD) configuration for a virtual edge network route server peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Duration` | integer | no |  | The minimum interval, in milliseconds, between BFD control packets. Valid values are from 100 to 30000. The default is 100. |
| `Multiplier` | integer | no |  | The number of consecutive BFD control packets that can be missed before the peer is considered unavailable. Valid values are from 3 to 10. The default is 3. |

### VirtualEdgeNetworkRouteServerPeerBgpOptions

- Kind: structure
- Describes the BGP options for a virtual edge network route server peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerAsn` | long | no |  | The autonomous system number (ASN) of the peer. |
| `PeerLivenessDetection` | [VirtualEdgeNetworkRouteServerPeerLivenessDetection](shapes-14.md#virtualedgenetworkrouteserverpeerlivenessdetection) | no |  | The method used to detect whether the peer is available. |
| `BfdConfiguration` | [VirtualEdgeNetworkRouteServerPeerBfdConfiguration](shapes-14.md#virtualedgenetworkrouteserverpeerbfdconfiguration) | no |  | The BFD configuration for the peer. |

### VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest

- Kind: structure
- Describes the BGP options for a virtual edge network route server peer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerAsn` | long | yes |  | The autonomous system number (ASN) of the peer. The ASN must be a private ASN in the range 64512-65534 or 4200000000-4294967294. |
| `PeerLivenessDetection` | [VirtualEdgeNetworkRouteServerPeerLivenessDetection](shapes-14.md#virtualedgenetworkrouteserverpeerlivenessdetection) | no |  | The method used to detect whether the peer is available. The default is `bgp-keepalive`. |
| `BfdConfiguration` | [VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest](shapes-14.md#virtualedgenetworkrouteserverpeerbfdconfigurationrequest) | no |  | The BFD configuration for the peer. You can specify this only when `PeerLivenessDetection` is `bfd`. |

### VirtualEdgeNetworkRouteServerPeerEndpoint

- Kind: enum

| Value | Description |
|---|---|
| `endpoint-1` |  |
| `endpoint-2` |  |

### VirtualEdgeNetworkRouteServerPeerLivenessDetection

- Kind: enum

| Value | Description |
|---|---|
| `bgp-keepalive` |  |
| `bfd` |  |

### VirtualEdgeNetworkRouteServerPeerState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### VirtualizationType

- Kind: enum

| Value | Description |
|---|---|
| `hvm` |  |
| `paravirtual` |  |

### Volume

- Kind: structure
- Describes a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone for the volume. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `SourceVolumeId` | string | no |  | The ID of the source volume from which the volume copy was created. Only for volume copies. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS). For `gp3`, `gp3a`, `io1`, `io2`, and `io2a` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the volume. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. |
| `FastRestored` | boolean | no |  | Note:<br>This parameter is not returned by CreateVolume.<br>Indicates whether the volume was created using fast snapshot restore. |
| `MultiAttachEnabled` | boolean | no |  | Indicates whether Amazon EBS Multi-Attach is enabled. |
| `Throughput` | integer | no |  | The throughput that the volume supports, in MiB/s. |
| `SseType` | [SSEType](shapes-9.md#ssetype) | no |  | Note:<br>This parameter is not returned by CreateVolume.<br>Reserved for future use. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the volume. |
| `VolumeInitializationRate` | integer | no |  | The Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate) specified for the volume during creation, in MiB/s. If no volume initialization rate was specified, the value is `null`. |
| `VolumePlacement` | [VolumePlacementResponse](shapes-15.md#volumeplacementresponse) | no |  | Reserved for future use. |
| `VolumeArn` | string | no |  | The Amazon Resource Name (ARN) of the volume. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the volume. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) | no |  | The Multi-Availability Zone configuration of the volume. Returned only for Multi-Availability Zone volumes. |
| `TrimOnAttach` | [TrimOnAttach](shapes-15.md#trimonattach) | no |  | Specifies whether the volume reports TRIM support to the operating system when the volume is attached to an EC2 instance. Amazon EBS applies this intent only when the volume attaches to an EC2 instance, and TRIM support on the volume stays the same for the life of the attachment. To check whether an attached volume is reporting TRIM support, use `TrimState` in the attachments of the volume. Volumes created from a snapshot don't inherit the source volume's setting. For more information, see [Amazon EBS TRIM](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-trim.html) in the Amazon EBS User Guide.<br>Valid values:<br>- `enabled`: The volume reports TRIM support to the operating system.<br>- `disabled`: The volume does not report TRIM support to the operating system. |
| `VolumeId` | string | no |  | The ID of the volume. |
| `Size` | integer | no |  | The size of the volume, in GiBs. |
| `SnapshotId` | string | no |  | The snapshot from which the volume was created, if applicable. |
| `AvailabilityZone` | string | no |  | The Availability Zone for the volume. |
| `State` | [VolumeState](shapes-14.md#volumestate) | no |  | The volume state. |
| `CreateTime` | timestamp | no |  | The time stamp when volume creation was initiated. |
| `Attachments` | list<[VolumeAttachment](shapes-14.md#volumeattachment)> | no |  | Note:<br>This parameter is not returned by CreateVolume.<br>Information about the volume attachments. |
| `Encrypted` | boolean | no |  | Indicates whether the volume is encrypted. |
| `KmsKeyId` | string | no |  | The Amazon Resource Name (ARN) of the KMS key that was used to protect the volume encryption key for the volume. |

### VolumeAttachment

- Kind: structure
- Describes volume attachment details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Indicates whether the EBS volume is deleted on instance termination. |
| `AssociatedResource` | string | no |  | The ARN of the Amazon Web Services-managed resource to which the volume is attached. |
| `InstanceOwningService` | string | no |  | The service principal of the Amazon Web Services service that owns the underlying resource to which the volume is attached.<br>This parameter is returned only for volumes that are attached to Amazon Web Services-managed resources. |
| `EbsCardIndex` | integer | no |  | The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone of the attachment. For a Multi-Availability Zone volume, compare this value with the volume's `AvailabilityZone` (the active Availability Zone) and the standby Availability Zone in its `MultiAvailabilityZoneConfiguration` to determine whether the instance is in the active or the standby Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the attachment. For a Multi-Availability Zone volume, compare this value with the volume's `AvailabilityZoneId` (the active Availability Zone) and the standby Availability Zone ID in its `MultiAvailabilityZoneConfiguration` to determine whether the instance is in the active or the standby Availability Zone. |
| `TrimState` | [TrimState](shapes-15.md#trimstate) | no |  | A read-only value that indicates whether the volume is reporting TRIM support to the operating system for this attachment. Amazon EBS sets this value from the volume's `TrimOnAttach` setting when the volume attaches, and the value doesn't change for the life of the attachment. You can't set `TrimState` directly. To change it, modify `TrimOnAttach`, then detach and reattach the volume. For volumes with Multi-Attach enabled, each attachment has its own `TrimState`. This value isn't returned for unattached volumes.<br>Valid values:<br>- `enabled`: The volume reports TRIM support to the operating system.<br>- `disabled`: The volume does not report TRIM support to the operating system. |
| `VolumeId` | string | no |  | The ID of the volume. |
| `InstanceId` | string | no |  | The ID of the instance.<br>If the volume is attached to an Amazon Web Services-managed resource, this parameter returns `null`. |
| `Device` | string | no |  | The device name.<br>If the volume is attached to an Amazon Web Services-managed resource, this parameter returns `null`. |
| `State` | [VolumeAttachmentState](shapes-14.md#volumeattachmentstate) | no |  | The attachment state of the volume. |
| `AttachTime` | timestamp | no |  | The time stamp when the attachment initiated. |

### VolumeAttachmentState

- Kind: enum

| Value | Description |
|---|---|
| `attaching` |  |
| `attached` |  |
| `detaching` |  |
| `detached` |  |
| `busy` |  |

### VolumeAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `autoEnableIO` |  |
| `productCodes` |  |

### VolumeDetail

- Kind: structure
- Describes an EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Size` | long | yes |  | The size of the volume, in GiB. |

### VolumeModificationState

- Kind: enum

| Value | Description |
|---|---|
| `modifying` |  |
| `optimizing` |  |
| `completed` |  |
| `failed` |  |

### VolumeState

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `available` |  |
| `in-use` |  |
| `deleting` |  |
| `deleted` |  |
| `error` |  |

### VolumeStatusAction

- Kind: structure
- Describes a volume status operation code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The code identifying the operation, for example, `enable-volume-io`. |
| `Description` | string | no |  | A description of the operation. |
| `EventId` | string | no |  | The ID of the event associated with this operation. |
| `EventType` | string | no |  | The event type associated with this operation. |

### VolumeStatusAttachmentStatus

- Kind: structure
- Information about the instances to which the volume is attached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IoPerformance` | string | no |  | The maximum IOPS supported by the attached instance. |
| `InstanceId` | string | no |  | The ID of the attached instance. |

### VolumeStatusDetails

- Kind: structure
- Describes a volume status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [VolumeStatusName](shapes-14.md#volumestatusname) | no |  | The name of the volume status.<br>- `io-enabled` - Indicates the volume I/O status. For more information, see [Amazon EBS volume status checks](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-checks.html).<br>- `io-performance` - Indicates the volume performance status. For more information, see [Amazon EBS volume status checks](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-checks.html).<br>- `initialization-state` - Indicates the status of the volume initialization process. For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html). |
| `Status` | string | no |  | The intended status of the volume status. |

### VolumeStatusEvent

- Kind: structure
- Describes a volume status event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the event. |
| `EventId` | string | no |  | The ID of this event. |
| `EventType` | string | no |  | The type of this event. |
| `NotAfter` | timestamp | no |  | The latest end time of the event. |
| `NotBefore` | timestamp | no |  | The earliest start time of the event. |
| `InstanceId` | string | no |  | The ID of the instance associated with the event. |

### VolumeStatusInfo

- Kind: structure
- Describes the status of a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Details` | list<[VolumeStatusDetails](shapes-14.md#volumestatusdetails)> | no |  | The details of the volume status. |
| `Status` | [VolumeStatusInfoStatus](shapes-14.md#volumestatusinfostatus) | no |  | The status of the volume. |

### VolumeStatusInfoStatus

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `impaired` |  |
| `insufficient-data` |  |
| `warning` |  |

### VolumeStatusItem

- Kind: structure
- Describes the volume status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<[VolumeStatusAction](shapes-14.md#volumestatusaction)> | no |  | The details of the operation. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the volume. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `Events` | list<[VolumeStatusEvent](shapes-14.md#volumestatusevent)> | no |  | A list of events associated with the volume. |
| `VolumeId` | string | no |  | The volume ID. |
| `VolumeStatus` | [VolumeStatusInfo](shapes-14.md#volumestatusinfo) | no |  | The volume status. |
| `AttachmentStatuses` | list<[VolumeStatusAttachmentStatus](shapes-14.md#volumestatusattachmentstatus)> | no |  | Information about the instances to which the volume is attached. |
| `InitializationStatusDetails` | [InitializationStatusDetails](shapes-4.md#initializationstatusdetails) | no |  | Information about the volume initialization. It can take up to 5 minutes for the volume initialization information to be updated.<br>Only available for volumes created from snapshots. Not available for empty volumes created without a snapshot.<br>For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html). |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the resource. |
| `MultiAvailabilityZoneStatusDetails` | [MultiAvailabilityZoneStatusDetails](shapes-15.md#multiavailabilityzonestatusdetails) | no |  | The status information related to the Multi-Availability Zone volume. Returned only for Multi-Availability Zone volumes. |

### VolumeStatusName

- Kind: enum

| Value | Description |
|---|---|
| `io-enabled` |  |
| `io-performance` |  |
| `initialization-state` |  |

### VolumeType

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `io1` |  |
| `io2` |  |
| `gp2` |  |
| `sc1` |  |
| `st1` |  |
| `gp3` |  |
| `gp3a` |  |
| `io2a` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `Instance`: the model description of `ElasticGpuAssociations` says "Deprecated.".
- Mentions deprecation: members of the data type `Instance`: the model description of `ElasticInferenceAcceleratorAssociations` says "Deprecated" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: members of the data type `LaunchSpecification`: the model description of `AddressingType` says "Deprecated.".
- Deprecated: members of the data type `RequestLaunchTemplateData`: `ElasticGpuSpecifications` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Specifying Elastic Graphics accelerators is no longer supported on the RunInstances API.", since "2024-01-08"); `ElasticInferenceAccelerators` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Specifying Elastic Inference accelerators is no longer supported on the RunInstances API.", since "2024-01-08").
- Deprecated: members of the data type `RequestSpotLaunchSpecification`: the model description of `AddressingType` says "Deprecated.".
- Deprecated: members of the data type `ResponseLaunchTemplateData`: the model description of `ElasticGpuSpecifications` says "Deprecated.".
- Deprecated: members of the data type `SpotFleetLaunchSpecification`: the model description of `AddressingType` says "Deprecated.".
- Deprecated: members of the data type `SpotInstanceRequest`: the model description of `ActualBlockHourlyPrice` says "Deprecated."; the model description of `BlockDurationMinutes` says "Deprecated.".

## Related

- [README](README.md)
