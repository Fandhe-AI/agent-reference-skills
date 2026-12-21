---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json
---

# Auto Scaling data types (auto-scaling) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `auto-scaling`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json#L394-L407 (shape `AdjustmentType`, lines 394-407 of the model file, verbatim):

```json
    "com.amazonaws.autoscaling#AdjustmentType": {
      "type": "structure",
      "members": {
        "AdjustmentType": {
          "target": "com.amazonaws.autoscaling#XmlStringMaxLen255",
          "traits": {
            "smithy.api#documentation": "<p>The policy adjustment type. The valid values are <code>ChangeInCapacity</code>,\n                <code>ExactCapacity</code>, and <code>PercentChangeInCapacity</code>.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Describes a policy adjustment type.</p>"
      }
    },
```

## Options / Props

### AcceleratorCountRequest

- Kind: structure
- Specifies the minimum and maximum for the `AcceleratorCount` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no | range 0.. | The minimum value. |
| `Max` | integer | no | range 0.. | The maximum value. |

### AcceleratorManufacturer

- Kind: enum

| Value | Description |
|---|---|
| `nvidia` |  |
| `amd` |  |
| `amazon-web-services` |  |
| `xilinx` |  |

### AcceleratorName

- Kind: enum

| Value | Description |
|---|---|
| `a100` |  |
| `v100` |  |
| `k80` |  |
| `t4` |  |
| `m60` |  |
| `radeon-pro-v520` |  |
| `vu9p` |  |

### AcceleratorTotalMemoryMiBRequest

- Kind: structure
- Specifies the minimum and maximum for the `AcceleratorTotalMemoryMiB` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no | range 0.. | The memory minimum in MiB. |
| `Max` | integer | no | range 0.. | The memory maximum in MiB. |

### AcceleratorType

- Kind: enum

| Value | Description |
|---|---|
| `gpu` |  |
| `fpga` |  |
| `inference` |  |

### AccountSetting

- Kind: structure
- Describes an account setting for Amazon EC2 Auto Scaling. Account settings control how certain features behave for your account. Some settings can be enforced after a specified date, meaning that after the enforcement date, you can no longer modify the setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the account setting. Each account setting has a unique name that identifies the specific feature it controls. |
| `Value` | string | no | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The current value of the account setting. |
| `EnforcementType` | string | no | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The type of enforcement for the account setting. Valid values include: `hard` (the setting has a hard enforcement date after which the setting will be enforced and cannot be modified), `flexible` (the setting has a flexible enforcement where you can always modify the setting value), and `none` (the setting has no enforcement and can always be modified). |
| `EnforcementDate` | timestamp | no |  | The date when the account setting will be enforced. After this date, for settings with hard enforcement type, you can no longer modify the setting value. This parameter is only returned for settings with hard or flexible enforcement types. |
| `DefaultValue` | string | no | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The default value of the account setting before the enforcement date. Valid values are enabled and disabled. This parameter is only returned for settings with hard or flexible enforcement types. |
| `EnforcedValue` | string | no | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The value that will be enforced after the enforcement date. Valid values are enabled and disabled. This parameter is only returned for settings with hard or flexible enforcement types. |

### ActiveInstanceRefreshNotFoundFault

- Kind: structure (error, client, HTTP 400)
- The request failed because an active instance refresh or rollback for the specified Auto Scaling group was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### Activity

- Kind: structure
- Describes scaling activity, which is a long-running process that represents a change to your Auto Scaling group, such as changing its size or replacing an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivityId` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the activity. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `Description` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A friendly, more verbose description of the activity. |
| `Cause` | string | yes | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The reason the activity began. |
| `StartTime` | timestamp | yes |  | The start time of the activity. |
| `EndTime` | timestamp | no |  | The end time of the activity. |
| `StatusCode` | [ScalingActivityStatusCode](shapes-1.md#scalingactivitystatuscode) | yes |  | The current status of the activity. |
| `StatusMessage` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A friendly, more verbose description of the activity status. |
| `Progress` | integer | no |  | A value between 0 and 100 that indicates the progress of the activity. |
| `Details` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The details about the activity. |
| `AutoScalingGroupState` | string | no | length 1..32 | The state of the Auto Scaling group, which is either `InService` or `Deleted`. |
| `AutoScalingGroupARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the Auto Scaling group. |

### AdjustmentType

- Kind: structure
- Describes a policy adjustment type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdjustmentType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The policy adjustment type. The valid values are `ChangeInCapacity`, `ExactCapacity`, and `PercentChangeInCapacity`. |

### Alarm

- Kind: structure
- Describes an alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the alarm. |
| `AlarmARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the alarm. |

### AlarmSpecification

- Kind: structure
- Specifies the CloudWatch alarm specification to use in an instance refresh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alarms` | list<string> | no |  | The names of one or more CloudWatch alarms to monitor for the instance refresh. You can specify up to 10 alarms. |

### AlreadyExistsFault

- Kind: structure (error, client, HTTP 400)
- You already have an Auto Scaling group or launch configuration with this name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### AutoScalingInstanceDetails

- Kind: structure
- Describes an EC2 instance associated with an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance. |
| `InstanceType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance type of the EC2 instance. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group for the instance. |
| `AvailabilityZone` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone for the instance. |
| `AvailabilityZoneId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone ID where the instance is located. |
| `LifecycleState` | string | yes | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The lifecycle state for the instance. The `Quarantined` state is not used. For more information, see [Amazon EC2 Auto Scaling instance lifecycle](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-lifecycle.html) in the Amazon EC2 Auto Scaling User Guide.<br>Valid values: `Pending` \| `Pending:Wait` \| `Pending:Proceed` \| `Quarantined` \| `InService` \| `Terminating` \| `Terminating:Wait` \| `Terminating:Proceed` \| `Terminating:Retained` \| `Terminated` \| `Detaching` \| `Detached` \| `EnteringStandby` \| `Standby` \| `ReplacingRootVolume` \| `ReplacingRootVolume:Wait` \| `ReplacingRootVolume:Proceed` \| `RootVolumeReplaced` \| `Warmed:Pending` \| `Warmed:Pending:Wait` \| `Warmed:Pending:Proceed` \| `Warmed:Pending:Retained` \| `Warmed:Terminating` \| `Warmed:Terminating:Wait` \| `Warmed:Terminating:Proceed` \| `Warmed:Terminating:Retained` \| `Warmed:Terminated` \| `Warmed:Stopped` \| `Warmed:Running` \| `Warmed:Hibernated` |
| `HealthStatus` | string | yes | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The last reported health status of this instance. `Healthy` means that the instance is healthy and should remain in service. `Unhealthy` means that the instance is unhealthy and Amazon EC2 Auto Scaling should terminate and replace it. |
| `LaunchConfigurationName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The launch configuration used to launch the instance. This value is not available if you attached the instance to the Auto Scaling group. |
| `LaunchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | The launch template for the instance. |
| `ImageId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon Machine Image (AMI) associated with the instance. This field shows the current AMI ID of the instance's root volume. It may differ from the original AMI used when the instance was first launched.<br>This field appears for:<br>- Instances with root volume replacements through Instance Refresh<br>- Instances launched with AMI overrides<br>This field won't appear for:<br>- Existing instances launched from Launch Templates without overrides<br>- Existing instances that didn’t have their root volume replaced through Instance Refresh |
| `ProtectedFromScaleIn` | boolean | yes |  | Indicates whether the instance is protected from termination by Amazon EC2 Auto Scaling when scaling in. |
| `WeightedCapacity` | string | no | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The number of capacity units contributed by the instance based on its instance type.<br>Valid Range: Minimum value of 1. Maximum value of 999. |

### AvailabilityZoneDistribution

- Kind: structure
- Describes an Availability Zone distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityDistributionStrategy` | [CapacityDistributionStrategy](shapes-1.md#capacitydistributionstrategy) | no |  | If launches fail in an Availability Zone, the following strategies are available. The default is `balanced-best-effort`.<br>- `balanced-only` - If launches fail in an Availability Zone, Auto Scaling will continue to attempt to launch in the unhealthy zone to preserve a balanced distribution.<br>- `balanced-best-effort` - If launches fail in an Availability Zone, Auto Scaling will attempt to launch in another healthy Availability Zone instead.<br>- `reservations-then-balanced` - Auto Scaling will first attempt to launch into your Capacity Reservations, and then balance any remaining capacity across healthy Availability Zones. |

### AvailabilityZoneImpairmentPolicy

- Kind: structure
- Describes an Availability Zone impairment policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ZonalShiftEnabled` | boolean | no |  | If `true`, enable zonal shift for your Auto Scaling group. |
| `ImpairedZoneHealthCheckBehavior` | [ImpairedZoneHealthCheckBehavior](shapes-1.md#impairedzonehealthcheckbehavior) | no |  | Specifies the health check behavior for the impaired Availability Zone in an active zonal shift. If you select `Replace unhealthy`, instances that appear unhealthy will be replaced in all Availability Zones. If you select `Ignore unhealthy`, instances will not be replaced in the Availability Zone with the active zonal shift. For more information, see [Auto Scaling group zonal shift](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-zonal-shift.html) in the Amazon EC2 Auto Scaling User Guide. |

### BareMetal

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `excluded` |  |
| `required` |  |

### BaselineEbsBandwidthMbpsRequest

- Kind: structure
- Specifies the minimum and maximum for the `BaselineEbsBandwidthMbps` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no | range 0.. | The minimum value in Mbps. |
| `Max` | integer | no | range 0.. | The maximum value in Mbps. |

### BaselinePerformanceFactorsRequest

- Kind: structure
- The baseline performance to consider, using an instance family as a baseline reference. The instance family establishes the lowest acceptable level of performance. Auto Scaling uses this baseline to guide instance type selection, but there is no guarantee that the selected instance types will always exceed the baseline for every application.<br>Currently, this parameter only supports CPU performance as a baseline performance factor. For example, specifying `c6i` uses the CPU performance of the `c6i` family as the baseline reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cpu` | [CpuPerformanceFactorRequest](shapes-1.md#cpuperformancefactorrequest) | no |  | The CPU performance to consider, using an instance family as the baseline reference. |

### BlockDeviceMapping

- Kind: structure
- Describes a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the instance store volume (virtual device) to attach to an instance at launch. The name must be in the form ephemeralX where X is a number starting from zero (0), for example, `ephemeral0`. |
| `DeviceName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The device name assigned to the volume (for example, `/dev/sdh` or `xvdh`). For more information, see [Device naming on Linux instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/device_naming.html) in the Amazon EC2 User Guide.<br>Note:<br>To define a block device mapping, set the device name and exactly one of the following properties: `Ebs`, `NoDevice`, or `VirtualName`. |
| `Ebs` | [Ebs](shapes-1.md#ebs) | no |  | Information to attach an EBS volume to an instance at launch. |
| `NoDevice` | boolean | no |  | Setting this value to `true` prevents a volume that is included in the block device mapping of the AMI from being mapped to the specified device name at launch.<br>If `NoDevice` is `true` for the root device, instances might fail the EC2 health check. In that case, Amazon EC2 Auto Scaling launches replacement instances. |

### BurstablePerformance

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `excluded` |  |
| `required` |  |

### CapacityDistributionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `balanced-only` |  |
| `balanced-best-effort` |  |
| `reservations-then-balanced` |  |

### CapacityForecast

- Kind: structure
- A `GetPredictiveScalingForecast` call returns the capacity forecast for a predictive scaling policy. This structure includes the data points for that capacity forecast, along with the timestamps of those data points.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamps` | list<timestamp> | yes |  | The timestamps for the data points, in UTC format. |
| `Values` | list<double> | yes |  | The values of the data points. |

### CapacityReservationPreference

- Kind: enum

| Value | Description |
|---|---|
| `capacity-reservations-only` |  |
| `capacity-reservations-first` |  |
| `none` |  |
| `default` |  |

### CapacityReservationSpecification

- Kind: structure
- Describes the Capacity Reservation preference and targeting options. If you specify `open` or `none` for `CapacityReservationPreference`, do not specify a `CapacityReservationTarget`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | [CapacityReservationPreference](shapes-1.md#capacityreservationpreference) | no |  | The capacity reservation preference. The following options are available:<br>- `capacity-reservations-only` - Auto Scaling will only launch instances into a Capacity Reservation or Capacity Reservation resource group. If capacity isn't available, instances will fail to launch.<br>- `capacity-reservations-first` - Auto Scaling will try to launch instances into a Capacity Reservation or Capacity Reservation resource group first. If capacity isn't available, instances will run in On-Demand capacity.<br>- `none` - Auto Scaling will not launch instances into a Capacity Reservation. Instances will run in On-Demand capacity.<br>- `default` - Auto Scaling uses the Capacity Reservation preference from your launch template or an open Capacity Reservation. |
| `CapacityReservationTarget` | [CapacityReservationTarget](shapes-1.md#capacityreservationtarget) | no |  | Describes a target Capacity Reservation or Capacity Reservation resource group. |

### CapacityReservationTarget

- Kind: structure
- The target for the Capacity Reservation. Specify Capacity Reservations IDs or Capacity Reservation resource group ARNs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationIds` | list<string> | no |  | The Capacity Reservation IDs to launch instances into. |
| `CapacityReservationResourceGroupArns` | list<string> | no |  | The resource group ARNs of the Capacity Reservation to launch instances into. |

### CpuManufacturer

- Kind: enum

| Value | Description |
|---|---|
| `intel` |  |
| `amd` |  |
| `amazon-web-services` |  |
| `apple` |  |

### CpuPerformanceFactorRequest

- Kind: structure
- The CPU performance to consider, using an instance family as the baseline reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `References` | list<[PerformanceFactorReferenceRequest](shapes-1.md#performancefactorreferencerequest)> | no |  | Specify an instance family to use as the baseline reference for CPU performance. All instance types that match your specified attributes will be compared against the CPU performance of the referenced instance family, regardless of CPU manufacturer or architecture differences.<br>Note:<br>Currently only one instance family can be specified in the list. |

### CustomizedMetricSpecification

- Kind: structure
- Represents a CloudWatch metric of your choosing for a target tracking scaling policy to use with Amazon EC2 Auto Scaling.<br>To create your customized metric specification:<br>- Add values for each required property from CloudWatch. You can use an existing metric, or a new metric that you create. To use your own metric, you must first publish the metric to CloudWatch. For more information, see [Publish custom metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html) in the Amazon CloudWatch User Guide.<br>- Choose a metric that changes proportionally with capacity. The value of the metric should increase or decrease in inverse proportion to the number of capacity units. That is, the value of the metric should decrease when capacity increases.<br>For more information about the CloudWatch terminology below, see [Amazon CloudWatch concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html).<br>Note:<br>Each individual service provides information about the metrics, namespace, and dimensions they use. For more information, see [Amazon Web Services services that publish CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/aws-services-cloudwatch-metrics.html) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no |  | The name of the metric. To get the exact metric name, namespace, and dimensions, inspect the [Metric](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_Metric.html) object that is returned by a call to [ListMetrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_ListMetrics.html). |
| `Namespace` | string | no |  | The namespace of the metric. |
| `Dimensions` | list<[MetricDimension](shapes-1.md#metricdimension)> | no |  | The dimensions of the metric.<br>Conditional: If you published your metric with dimensions, you must specify the same dimensions in your scaling policy. |
| `Statistic` | [MetricStatistic](shapes-1.md#metricstatistic) | no |  | The statistic of the metric. |
| `Unit` | string | no |  | The unit of the metric. For a complete list of the units that CloudWatch supports, see the [MetricDatum](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDatum.html) data type in the Amazon CloudWatch API Reference. |
| `Period` | integer | no | range 1.. | The period of the metric in seconds. The default value is 60. Accepted values are 10, 30, and 60. For high resolution metric, set the value to less than 60. For more information, see [Create a target tracking policy using high-resolution metrics for faster response](https://docs.aws.amazon.com/autoscaling/ec2/userguide/policy-creating-high-resolution-metrics.html). |
| `Metrics` | list<[TargetTrackingMetricDataQuery](shapes-1.md#targettrackingmetricdataquery)> | no |  | The metrics to include in the target tracking scaling policy, as a metric data query. This can include both raw metric and metric math expressions. |

### DeletionProtection

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `prevent-force-deletion` |  |
| `prevent-all-deletion` |  |

### DistributionSegment

- Kind: structure
- Use this structure to specify the capacity types that Amazon EC2 Auto Scaling prioritizes when it launches instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetCapacityTypes` | list<[TargetCapacityType](shapes-1.md#targetcapacitytype)> | no |  | The capacity types to prioritize, in order. Amazon EC2 Auto Scaling attempts to launch instances in the priority order of the capacity types, and within each capacity type, in the order of instance types listed in your launch template `Overrides`.<br>The following lists the valid values:<br>on-demand-capacity-reservation<br>On-Demand Capacity Reservations.<br>capacity-block<br>Capacity Blocks.<br>interruptible-capacity-reservation<br>Interruptible Capacity Reservations.<br>on-demand<br>On-Demand capacity. Include this value to allow the group to fall back to On-Demand capacity when the preceding capacity types are unavailable. |

### Ebs

- Kind: structure
- Describes information used to set up an Amazon EBS volume specified in a block device mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The snapshot ID of the volume to use.<br>You must specify either a `VolumeSize` or a `SnapshotId`. |
| `VolumeSize` | integer | no | range 1..16384 | The volume size, in GiBs. The following are the supported volumes sizes for each volume type:<br>- `gp2` and `gp3`: 1-16,384<br>- `io1`: 4-16,384<br>- `st1` and `sc1`: 125-16,384<br>- `standard`: 1-1,024<br>You must specify either a `SnapshotId` or a `VolumeSize`. If you specify both `SnapshotId` and `VolumeSize`, the volume size must be equal or greater than the size of the snapshot. |
| `VolumeType` | string | no | length 1..255 | The volume type. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide.<br>Valid values: `standard` \| `io1` \| `gp2` \| `st1` \| `sc1` \| `gp3` |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the volume is deleted on instance termination. For Amazon EC2 Auto Scaling, the default value is `true`. |
| `Iops` | integer | no | range 100..20000 | The number of input/output (I/O) operations per second (IOPS) to provision for the volume. For `gp3` and `io1` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting.<br>The following are the supported values for each volume type:<br>- `gp3`: 3,000-16,000 IOPS<br>- `io1`: 100-64,000 IOPS<br>For `io1` volumes, we guarantee 64,000 IOPS only for [Instances built on the Amazon Web Services Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html). Other instance families guarantee performance up to 32,000 IOPS.<br>`Iops` is supported when the volume type is `gp3` or `io1` and required only when the volume type is `io1`. (Not used with `standard`, `gp2`, `st1`, or `sc1` volumes.) |
| `Encrypted` | boolean | no |  | Specifies whether the volume should be encrypted. Encrypted EBS volumes can only be attached to instances that support Amazon EBS encryption. For more information, see [Requirements for Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption-requirements.html) in the Amazon EBS User Guide. If your AMI uses encrypted volumes, you can also only launch it on supported instance types.<br>Note:<br>If you are creating a volume from a snapshot, you cannot create an unencrypted volume from an encrypted snapshot. Also, you cannot specify a KMS key ID when using a launch configuration.<br>If you enable encryption by default, the EBS volumes that you create are always encrypted, either using the Amazon Web Services managed KMS key or a customer-managed KMS key, regardless of whether the snapshot was encrypted.<br>For more information, see [Use Amazon Web Services KMS keys to encrypt Amazon EBS volumes](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-data-protection.html#encryption) in the Amazon EC2 Auto Scaling User Guide. |
| `Throughput` | integer | no | range 125..1000 | The throughput (MiBps) to provision for a `gp3` volume. |

### EnabledMetric

- Kind: structure
- Describes an enabled Auto Scaling group metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One of the following metrics:<br>- `GroupMinSize`<br>- `GroupMaxSize`<br>- `GroupDesiredCapacity`<br>- `GroupInServiceInstances`<br>- `GroupPendingInstances`<br>- `GroupStandbyInstances`<br>- `GroupTerminatingInstances`<br>- `GroupTotalInstances`<br>- `GroupInServiceCapacity`<br>- `GroupPendingCapacity`<br>- `GroupStandbyCapacity`<br>- `GroupTerminatingCapacity`<br>- `GroupTotalCapacity`<br>- `WarmPoolDesiredCapacity`<br>- `WarmPoolWarmedCapacity`<br>- `WarmPoolPendingCapacity`<br>- `WarmPoolTerminatingCapacity`<br>- `WarmPoolTotalCapacity`<br>- `GroupAndWarmPoolDesiredCapacity`<br>- `GroupAndWarmPoolTotalCapacity`<br>For more information, see [Amazon CloudWatch metrics for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-metrics.html) in the Amazon EC2 Auto Scaling User Guide. |
| `Granularity` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The granularity of the metric. The only valid value is `1Minute`. |

### FailedScheduledUpdateGroupActionRequest

- Kind: structure
- Describes a scheduled action that could not be created, updated, or deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the scheduled action. |
| `ErrorCode` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The error code. |
| `ErrorMessage` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The error message accompanying the error code. |

### Filter

- Kind: structure
- Describes a filter that is used to return a more specific list of results from a describe operation.<br>If you specify multiple filters, the filters are automatically logically joined with an `AND`, and the request returns only the results that match all of the specified filters.<br>For more information, see [Tag Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-tagging.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the filter.<br>The valid values for `Name` depend on which API operation you're using with the filter.<br>[DescribeAutoScalingGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeAutoScalingGroups.html)<br>Valid values for `Name` include the following:<br>- `tag-key` - Accepts tag keys. The results only include information about the Auto Scaling groups associated with these tag keys.<br>- `tag-value` - Accepts tag values. The results only include information about the Auto Scaling groups associated with these tag values.<br>- `tag:<key>` - Accepts the key/value combination of the tag. Use the tag key in the filter name and the tag value as the filter value. The results only include information about the Auto Scaling groups associated with the specified key/value combination.<br>[DescribeTags](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeTags.html)<br>Valid values for `Name` include the following:<br>- `auto-scaling-group` - Accepts the names of Auto Scaling groups. The results only include information about the tags associated with these Auto Scaling groups.<br>- `key` - Accepts tag keys. The results only include information about the tags associated with these tag keys.<br>- `value` - Accepts tag values. The results only include information about the tags associated with these tag values.<br>- `propagate-at-launch` - Accepts a Boolean value, which specifies whether tags propagate to instances at launch. The results only include information about the tags associated with the specified Boolean value.<br>[DescribeScalingActivities](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeScalingActivities.html)<br>Valid values for `Name` include the following:<br>- `StartTimeLowerBound` - The earliest scaling activities to return based on the activity start time. Scaling activities with a start time earlier than this value are not included in the results. Only activities started within the last six weeks can be returned regardless of the value specified.<br>- `StartTimeUpperBound` - The latest scaling activities to return based on the activity start time. Scaling activities with a start time later than this value are not included in the results. Only activities started within the last six weeks can be returned regardless of the value specified.<br>- `Status` - The `StatusCode` value of the scaling activity. This filter can only be used in combination with the `AutoScalingGroupName` parameter. For valid `StatusCode` values, see [Activity](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_Activity.html) in the Amazon EC2 Auto Scaling API Reference.<br>`StartTimeLowerBound` and `StartTimeUpperBound` accept ISO 8601 formatted timestamps. Timestamps without a timezone offset are assumed to be UTC.<br>- `2000-01-18T08:15:00Z`<br>- `2000-01-18T16:15:00+08:00` |
| `Values` | list<string> | no |  | One or more filter values. Filter values are case-sensitive.<br>If you specify multiple values for a filter, the values are automatically logically joined with an `OR`, and the request returns all results that match any of the specified values.<br>DescribeAutoScalingGroups example: Specify "tag:environment" for the filter name and "production,development" for the filter values to find Auto Scaling groups with the tag "environment=production" or "environment=development".<br>DescribeScalingActivities example: Specify "Status" for the filter name and "Successful,Failed" for the filter values to find scaling activities with a status of either "Successful" or "Failed". |

### IdempotentCallInProgressFault

- Kind: structure (error, server, HTTP 500)
- The service is currently processing another request with the same client token. Retry the request with the same client token—the in-flight operation will complete and return its result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### IdempotentParameterMismatchError

- Kind: structure (error, client, HTTP 400)
- Indicates that the parameters in the current request do not match the parameters from a previous request with the same client token within the idempotency window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### ImpairedZoneHealthCheckBehavior

- Kind: enum

| Value | Description |
|---|---|
| `ReplaceUnhealthy` |  |
| `IgnoreUnhealthy` |  |

### Instance

- Kind: structure
- Describes an EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance. |
| `InstanceType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance type of the EC2 instance. |
| `AvailabilityZone` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone in which the instance is running. |
| `AvailabilityZoneId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone ID where the instance was launched. |
| `LifecycleState` | [LifecycleState](shapes-1.md#lifecyclestate) | yes |  | A description of the current lifecycle state. The `Quarantined` state is not used. For more information, see [Amazon EC2 Auto Scaling instance lifecycle](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-lifecycle.html) in the Amazon EC2 Auto Scaling User Guide. |
| `HealthStatus` | string | yes | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The last reported health status of the instance. `Healthy` means that the instance is healthy and should remain in service. `Unhealthy` means that the instance is unhealthy and that Amazon EC2 Auto Scaling should terminate and replace it. |
| `LaunchConfigurationName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The launch configuration associated with the instance. |
| `LaunchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | The launch template for the instance. |
| `ImageId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon Machine Image (AMI) used for the instance's current root volume. This value reflects the most recent AMI applied to the instance, including updates made through root volume replacement operations.<br>This field appears for:<br>- Instances with root volume replacements through Instance Refresh<br>- Instances launched with AMI overrides<br>This field won't appear for:<br>- Existing instances launched from Launch Templates without overrides<br>- Existing instances that didn’t have their root volume replaced through Instance Refresh |
| `ProtectedFromScaleIn` | boolean | yes |  | Indicates whether the instance is protected from termination by Amazon EC2 Auto Scaling when scaling in. |
| `WeightedCapacity` | string | no | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The number of capacity units contributed by the instance based on its instance type.<br>Valid Range: Minimum value of 1. Maximum value of 999. |

### InstanceCollection

- Kind: structure
- Contains details about a collection of instances launched in the Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance type of the launched instances. |
| `MarketType` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The market type for the instances (On-Demand or Spot). |
| `SubnetId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the subnet where the instances were launched. |
| `AvailabilityZone` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone where the instances were launched. |
| `AvailabilityZoneId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone ID where the instances in this collection were launched. |
| `InstanceIds` | list<string> | no |  | A list of instance IDs for the successfully launched instances. |

### InstanceGeneration

- Kind: enum

| Value | Description |
|---|---|
| `current` |  |
| `previous` |  |

### InstanceLifecyclePolicy

- Kind: structure
- The instance lifecycle policy for the Auto Scaling group. This policy controls instance behavior when an instance transitions through its lifecycle states. Configure retention triggers to specify when instances should move to a `Retained` state instead of automatic termination.<br>For more information, see [Control instance retention with instance lifecycle policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-lifecycle-policy.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionTriggers` | [RetentionTriggers](shapes-1.md#retentiontriggers) | no |  | Specifies the conditions that trigger instance retention behavior. These triggers determine when instances should move to a `Retained` state instead of automatic termination. This allows you to maintain control over instance management when lifecycles transition and operations fail. |

### InstanceMaintenancePolicy

- Kind: structure
- Describes an instance maintenance policy.<br>For more information, see [Set instance maintenance policy](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-maintenance-policy.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinHealthyPercentage` | integer | no | range -1..100 | Specifies the lower threshold as a percentage of the desired capacity of the Auto Scaling group. It represents the minimum percentage of the group to keep in service, healthy, and ready to use to support your workload when replacing instances. Value range is 0 to 100. To clear a previously set value, specify a value of `-1`. |
| `MaxHealthyPercentage` | integer | no | range -1..200 | Specifies the upper threshold as a percentage of the desired capacity of the Auto Scaling group. It represents the maximum percentage of the group that can be in service and healthy, or pending, to support your workload when replacing instances. Value range is 100 to 200. To clear a previously set value, specify a value of `-1`.<br>Both `MinHealthyPercentage` and `MaxHealthyPercentage` must be specified, and the difference between them cannot be greater than 100. A large range increases the number of instances that can be replaced at the same time. |

### InstanceMetadataEndpointState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### InstanceMetadataHttpTokensState

- Kind: enum

| Value | Description |
|---|---|
| `optional` |  |
| `required` |  |

### InstanceMetadataOptions

- Kind: structure
- The metadata options for the instances. For more information, see [Configure the instance metadata options](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-launch-config.html#launch-configurations-imds) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpTokens` | [InstanceMetadataHttpTokensState](shapes-1.md#instancemetadatahttptokensstate) | no |  | The state of token usage for your instance metadata requests. If the parameter is not specified in the request, the default state is `optional`.<br>If the state is `optional`, you can choose to retrieve instance metadata with or without a signed token header on your request. If you retrieve the IAM role credentials without a token, the version 1.0 role credentials are returned. If you retrieve the IAM role credentials using a valid signed token, the version 2.0 role credentials are returned.<br>If the state is `required`, you must send a signed token header with any instance metadata retrieval requests. In this state, retrieving the IAM role credentials always returns the version 2.0 credentials; the version 1.0 credentials are not available. |
| `HttpPutResponseHopLimit` | integer | no | range 1..64 | The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel.<br>Default: 1 |
| `HttpEndpoint` | [InstanceMetadataEndpointState](shapes-1.md#instancemetadataendpointstate) | no |  | This parameter enables or disables the HTTP metadata endpoint on your instances. If the parameter is not specified, the default state is `enabled`.<br>Note:<br>If you specify a value of `disabled`, you will not be able to access your instance metadata. |

### InstanceMonitoring

- Kind: structure
- Describes whether detailed monitoring is enabled for the Auto Scaling instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | If `true`, detailed monitoring is enabled. Otherwise, basic monitoring is enabled. |

### InstanceRefreshInProgressFault

- Kind: structure (error, client, HTTP 400)
- The request failed because an active instance refresh already exists for the specified Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### InstanceRefreshLivePoolProgress

- Kind: structure
- Reports progress on replacing instances that are in the Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentageComplete` | integer | no | range 0..100 | The percentage of instances in the Auto Scaling group that have been replaced. For each instance replacement, Amazon EC2 Auto Scaling tracks the instance's health status and warm-up time. When the instance's health status changes to healthy and the specified warm-up time passes, the instance is considered updated and is added to the percentage complete. |
| `InstancesToUpdate` | integer | no | range 0.. | The number of instances remaining to update. |

### InstanceRefreshProgressDetails

- Kind: structure
- Reports progress on replacing instances in an Auto Scaling group that has a warm pool. This includes separate details for instances in the warm pool and instances in the Auto Scaling group (the live pool).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LivePoolProgress` | [InstanceRefreshLivePoolProgress](shapes-1.md#instancerefreshlivepoolprogress) | no |  | Reports progress on replacing instances that are in the Auto Scaling group. |
| `WarmPoolProgress` | [InstanceRefreshWarmPoolProgress](shapes-1.md#instancerefreshwarmpoolprogress) | no |  | Reports progress on replacing instances that are in the warm pool. |

### InstanceRefreshStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Successful` |  |
| `Failed` |  |
| `Cancelling` |  |
| `Cancelled` |  |
| `RollbackInProgress` |  |
| `RollbackFailed` |  |
| `RollbackSuccessful` |  |
| `Baking` |  |

### InstanceRefreshWarmPoolProgress

- Kind: structure
- Reports progress on replacing instances that are in the warm pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentageComplete` | integer | no | range 0..100 | The percentage of instances in the warm pool that have been replaced. For each instance replacement, Amazon EC2 Auto Scaling tracks the instance's health status and warm-up time. When the instance's health status changes to healthy and the specified warm-up time passes, the instance is considered updated and is added to the percentage complete. |
| `InstancesToUpdate` | integer | no | range 0.. | The number of instances remaining to update. |

### InstanceReusePolicy

- Kind: structure
- Describes an instance reuse policy for a warm pool.<br>For more information, see [Warm pools for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReuseOnScaleIn` | boolean | no |  | Specifies whether instances in the Auto Scaling group can be returned to the warm pool on scale in. |

### InstancesDistribution

- Kind: structure
- Use this structure to specify how a mixed instances policy distributes capacity across On-Demand, Spot, and supported Capacity Reservation types, and to specify the allocation strategies that are used to fulfill the capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OnDemandAllocationStrategy` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The allocation strategy to apply to your On-Demand Instances when they are launched. Possible instance types are determined by the launch template overrides that you specify.<br>The following lists the valid values:<br>lowest-price<br>Uses price to determine which instance types are the highest priority, launching the lowest priced instance types within an Availability Zone first. This is the default value for Auto Scaling groups that specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html).<br>prioritized<br>You set the order of instance types for the launch template overrides from highest to lowest priority (from first to last in the list). Amazon EC2 Auto Scaling launches your highest priority instance types first. If all your On-Demand capacity cannot be fulfilled using your highest priority instance type, then Amazon EC2 Auto Scaling launches the remaining capacity using the second priority instance type, and so on. This is the default value for Auto Scaling groups that don't specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) and cannot be used for groups that do. |
| `OnDemandBaseCapacity` | integer | no |  | The minimum amount of the Auto Scaling group's capacity that must be fulfilled by On-Demand Instances. This base portion is launched first as your group scales.<br>This number has the same unit of measurement as the group's desired capacity. If you change the default unit of measurement (number of instances) by specifying weighted capacity values in your launch template overrides list, or by changing the default desired capacity type setting of the group, you must specify this number using the same unit of measurement.<br>Default: 0 |
| `OnDemandPercentageAboveBaseCapacity` | integer | no |  | Controls the percentages of On-Demand Instances and Spot Instances for your additional capacity beyond `OnDemandBaseCapacity`. Expressed as a number (for example, 20 specifies 20% On-Demand Instances, 80% Spot Instances). If set to 100, only On-Demand Instances are used.<br>Default: 100 |
| `SpotAllocationStrategy` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The allocation strategy to apply to your Spot Instances when they are launched. Possible instance types are determined by the launch template overrides that you specify.<br>The following lists the valid values:<br>capacity-optimized<br>Requests Spot Instances using pools that are optimally chosen based on the available Spot capacity. This strategy has the lowest risk of interruption. To give certain instance types a higher chance of launching first, use `capacity-optimized-prioritized`.<br>capacity-optimized-prioritized<br>You set the order of instance types for the launch template overrides from highest to lowest priority (from first to last in the list). Amazon EC2 Auto Scaling honors the instance type priorities on a best effort basis but optimizes for capacity first. Note that if the On-Demand allocation strategy is set to `prioritized`, the same priority is applied when fulfilling On-Demand capacity. This is not a valid value for Auto Scaling groups that specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html).<br>lowest-price<br>Requests Spot Instances using the lowest priced pools within an Availability Zone, across the number of Spot pools that you specify for the `SpotInstancePools` property. To ensure that your desired capacity is met, you might receive Spot Instances from several pools. This is the default value, but it might lead to high interruption rates because this strategy only considers instance price and not available capacity.<br>price-capacity-optimized (recommended)<br>The price and capacity optimized allocation strategy looks at both price and capacity to select the Spot Instance pools that are the least likely to be interrupted and have the lowest possible price. |
| `SpotInstancePools` | integer | no |  | The number of Spot Instance pools across which to allocate your Spot Instances. The Spot pools are determined from the different instance types in the overrides. Valid only when the `SpotAllocationStrategy` is `lowest-price`. Value must be in the range of 1–20.<br>Default: 2 |
| `SpotMaxPrice` | string | no | length 0..255 | The maximum price per unit hour that you are willing to pay for a Spot Instance. If your maximum price is lower than the Spot price for the instance types that you selected, your Spot Instances are not launched. We do not recommend specifying a maximum price because it can lead to increased interruptions. When Spot Instances launch, you pay the current Spot price. To remove a maximum price that you previously set, include the property but specify an empty string ("") for the value.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify one.<br>Valid Range: Minimum value of 0.001 |
| `DistributionSegments` | list<[DistributionSegment](shapes-1.md#distributionsegment)> | no |  | The Distribution Segments configuration. Each segment contains an ordered list of capacity types to prioritize.<br>For more information, see [Use Distribution Segments to target multiple capacity types](https://docs.aws.amazon.com/autoscaling/ec2/userguide/use-distribution-segments.html) in the Amazon EC2 Auto Scaling User Guide. |

### InvalidNextToken

- Kind: structure (error, client, HTTP 400)
- The `NextToken` value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### IrreversibleInstanceRefreshFault

- Kind: structure (error, client, HTTP 400)
- The request failed because a desired configuration was not found or an incompatible launch template (uses a Systems Manager parameter instead of an AMI ID) or launch template version (`$Latest` or `$Default`) is present on the Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### LaunchConfiguration

- Kind: structure
- Describes a launch configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchConfigurationName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the launch configuration. |
| `LaunchConfigurationARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the launch configuration. |
| `ImageId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon Machine Image (AMI) to use to launch your EC2 instances. For more information, see [Find a Linux AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/finding-an-ami.html) in the Amazon EC2 User Guide. |
| `KeyName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the key pair.<br>For more information, see [Amazon EC2 key pairs and Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) in the Amazon EC2 User Guide. |
| `SecurityGroups` | list<string> | no |  | A list that contains the security groups to assign to the instances in the Auto Scaling group. For more information, see [Control traffic to your Amazon Web Services resources using security groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) in the Amazon Virtual Private Cloud User Guide. |
| `ClassicLinkVPCId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Available for backward compatibility. |
| `ClassicLinkVPCSecurityGroups` | list<string> | no |  | Available for backward compatibility. |
| `UserData` | string | no | length 0..21847; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The user data to make available to the launched EC2 instances. For more information, see [Instance metadata and user data](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) in the Amazon EC2 User Guide. If you are using a command line tool, base64-encoding is performed for you, and you can load the text from a file. Otherwise, you must provide base64-encoded text. User data is limited to 16 KB. |
| `InstanceType` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance type for the instances. For information about available instance types, see [Available instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#AvailableInstanceTypes) in the Amazon EC2 User Guide. |
| `KernelId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the kernel associated with the AMI. |
| `RamdiskId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the RAM disk associated with the AMI. |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-1.md#blockdevicemapping)> | no |  | The block device mapping entries that define the block devices to attach to the instances at launch. By default, the block devices specified in the block device mapping for the AMI are used. For more information, see [Block device mappings](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the Amazon EC2 User Guide. |
| `InstanceMonitoring` | [InstanceMonitoring](shapes-1.md#instancemonitoring) | no |  | Controls whether instances in this group are launched with detailed (`true`) or basic (`false`) monitoring.<br>For more information, see [Configure monitoring for Auto Scaling instances](https://docs.aws.amazon.com/autoscaling/latest/userguide/enable-as-instance-metrics.html) in the Amazon EC2 Auto Scaling User Guide. |
| `SpotPrice` | string | no | length 1..255 | The maximum hourly price to be paid for any Spot Instance launched to fulfill the request. Spot Instances are launched when the price you specify exceeds the current Spot price. For more information, see [Requesting Spot Instances for fault-tolerant and flexible applications](https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-template-spot-instances.html) in the Amazon EC2 Auto Scaling User Guide. |
| `IamInstanceProfile` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name or the Amazon Resource Name (ARN) of the instance profile associated with the IAM role for the instance. The instance profile contains the IAM role. For more information, see [IAM role for applications that run on Amazon EC2 instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/us-iam-role.html) in the Amazon EC2 Auto Scaling User Guide. |
| `CreatedTime` | timestamp | yes |  | The creation date and time for the launch configuration. |
| `EbsOptimized` | boolean | no |  | Specifies whether the launch configuration is optimized for EBS I/O (`true`) or not (`false`). For more information, see [Amazon EBS-optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide. |
| `AssociatePublicIpAddress` | boolean | no |  | Specifies whether to assign a public IPv4 address to the group's instances. If the instance is launched into a default subnet, the default is to assign a public IPv4 address, unless you disabled the option to assign a public IPv4 address on the subnet. If the instance is launched into a nondefault subnet, the default is not to assign a public IPv4 address, unless you enabled the option to assign a public IPv4 address on the subnet. For more information, see [Provide network connectivity for your Auto Scaling instances using Amazon VPC](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-in-vpc.html) in the Amazon EC2 Auto Scaling User Guide. |
| `PlacementTenancy` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The tenancy of the instance, either `default` or `dedicated`. An instance with `dedicated` tenancy runs on isolated, single-tenant hardware and can only be launched into a VPC. |
| `MetadataOptions` | [InstanceMetadataOptions](shapes-1.md#instancemetadataoptions) | no |  | The metadata options for the instances. For more information, see [Configure the instance metadata options](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-launch-config.html#launch-configurations-imds) in the Amazon EC2 Auto Scaling User Guide. |

### LaunchInstancesError

- Kind: structure
- Contains details about errors encountered during instance launch attempts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance type that failed to launch. |
| `MarketType` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The market type (On-Demand or Spot) that encountered the launch error. |
| `SubnetId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The subnet ID where the instance launch was attempted. |
| `AvailabilityZone` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone where the instance launch was attempted. |
| `AvailabilityZoneId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Availability Zone ID where the launch error occurred. |
| `ErrorCode` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The error code representing the type of error encountered (e.g., InsufficientInstanceCapacity). |
| `ErrorMessage` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A descriptive message providing details about the error encountered during the launch attempt. |

### LaunchTemplateSpecification

- Kind: structure
- Describes the launch template and the version of the launch template that Amazon EC2 Auto Scaling uses to launch Amazon EC2 instances. For more information about launch templates, see [Launch templates](https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-templates.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the launch template. To get the template ID, use the Amazon EC2 [DescribeLaunchTemplates](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeLaunchTemplates.html) API operation. New launch templates can be created using the Amazon EC2 [CreateLaunchTemplate](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateLaunchTemplate.html) API.<br>Conditional: You must specify either a `LaunchTemplateId` or a `LaunchTemplateName`. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template. To get the template name, use the Amazon EC2 [DescribeLaunchTemplates](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeLaunchTemplates.html) API operation. New launch templates can be created using the Amazon EC2 [CreateLaunchTemplate](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateLaunchTemplate.html) API.<br>Conditional: You must specify either a `LaunchTemplateId` or a `LaunchTemplateName`. |
| `Version` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The version number, `$Latest`, or `$Default`. To get the version number, use the Amazon EC2 [DescribeLaunchTemplateVersions](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeLaunchTemplateVersions.html) API operation. New launch template versions can be created using the Amazon EC2 [CreateLaunchTemplateVersion](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateLaunchTemplateVersion.html) API. If the value is `$Latest`, Amazon EC2 Auto Scaling selects the latest version of the launch template when launching instances. If the value is `$Default`, Amazon EC2 Auto Scaling selects the default version of the launch template when launching instances. The default value is `$Default`. |

### LifecycleHook

- Kind: structure
- Describes a lifecycle hook. A lifecycle hook lets you create solutions that are aware of events in the Auto Scaling instance lifecycle, and then perform a custom action on instances when the corresponding lifecycle event occurs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleHookName` | string | no | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the lifecycle hook. |
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group for the lifecycle hook. |
| `LifecycleTransition` | string | no |  | The lifecycle transition.<br>Valid values: `autoscaling:EC2_INSTANCE_LAUNCHING` \| `autoscaling:EC2_INSTANCE_TERMINATING` |
| `NotificationTargetARN` | string | no | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the target that Amazon EC2 Auto Scaling sends notifications to when an instance is in a wait state for the lifecycle hook. |
| `RoleARN` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the IAM role that allows the Auto Scaling group to publish to the specified notification target (an Amazon SNS topic or an Amazon SQS queue). |
| `NotificationMetadata` | string | no | length 1..4000; pattern `^[\u0009\u000A\u000D\u0020-\u007e]+$` | Additional information that is included any time Amazon EC2 Auto Scaling sends a message to the notification target. |
| `HeartbeatTimeout` | integer | no |  | The maximum time, in seconds, that can elapse before the lifecycle hook times out. If the lifecycle hook times out, Amazon EC2 Auto Scaling performs the action that you specified in the `DefaultResult` property. |
| `GlobalTimeout` | integer | no |  | The maximum time, in seconds, that an instance can remain in a wait state. The maximum is 172800 seconds (48 hours) or 100 times `HeartbeatTimeout`, whichever is smaller. |
| `DefaultResult` | string | no |  | The action the Auto Scaling group takes when the lifecycle hook timeout elapses or if an unexpected failure occurs.<br>Valid values: `CONTINUE` \| `ABANDON` |

### LifecycleHookSpecification

- Kind: structure
- Describes information used to specify a lifecycle hook for an Auto Scaling group.<br>For more information, see [Amazon EC2 Auto Scaling lifecycle hooks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleHookName` | string | yes | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the lifecycle hook. |
| `LifecycleTransition` | string | yes |  | The lifecycle transition. For Auto Scaling groups, there are two major lifecycle transitions.<br>- To create a lifecycle hook for scale-out events, specify `autoscaling:EC2_INSTANCE_LAUNCHING`.<br>- To create a lifecycle hook for scale-in events, specify `autoscaling:EC2_INSTANCE_TERMINATING`. |
| `NotificationMetadata` | string | no | length 1..4000; pattern `^[\u0009\u000A\u000D\u0020-\u007e]+$` | Additional information that you want to include any time Amazon EC2 Auto Scaling sends a message to the notification target. |
| `HeartbeatTimeout` | integer | no |  | The maximum time, in seconds, that can elapse before the lifecycle hook times out. The range is from `30` to `7200` seconds. The default value is `3600` seconds (1 hour). |
| `DefaultResult` | string | no |  | The action the Auto Scaling group takes when the lifecycle hook timeout elapses or if an unexpected failure occurs. The default value is `ABANDON`.<br>Valid values: `CONTINUE` \| `ABANDON` |
| `NotificationTargetARN` | string | no | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the notification target that Amazon EC2 Auto Scaling sends notifications to when an instance is in a wait state for the lifecycle hook. You can specify an Amazon SNS topic or an Amazon SQS queue. |
| `RoleARN` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the IAM role that allows the Auto Scaling group to publish to the specified notification target. For information about creating this role, see [Prepare to add a lifecycle hook to your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/prepare-for-lifecycle-notifications.html) in the Amazon EC2 Auto Scaling User Guide.<br>Valid only if the notification target is an Amazon SNS topic or an Amazon SQS queue. |

### LifecycleState

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Pending:Wait` |  |
| `Pending:Proceed` |  |
| `Quarantined` |  |
| `InService` |  |
| `Terminating` |  |
| `Terminating:Wait` |  |
| `Terminating:Proceed` |  |
| `Terminating:Retained` |  |
| `Terminated` |  |
| `Detaching` |  |
| `Detached` |  |
| `EnteringStandby` |  |
| `Standby` |  |
| `ReplacingRootVolume` |  |
| `ReplacingRootVolume:Wait` |  |
| `ReplacingRootVolume:Proceed` |  |
| `RootVolumeReplaced` |  |
| `Warmed:Pending` |  |
| `Warmed:Pending:Wait` |  |
| `Warmed:Pending:Proceed` |  |
| `Warmed:Pending:Retained` |  |
| `Warmed:Terminating` |  |
| `Warmed:Terminating:Wait` |  |
| `Warmed:Terminating:Proceed` |  |
| `Warmed:Terminating:Retained` |  |
| `Warmed:Terminated` |  |
| `Warmed:Stopped` |  |
| `Warmed:Running` |  |
| `Warmed:Hibernated` |  |

### LimitExceededFault

- Kind: structure (error, client, HTTP 400)
- You have already reached a limit for your Amazon EC2 Auto Scaling resources (for example, Auto Scaling groups, launch configurations, or lifecycle hooks). For more information, see [DescribeAccountLimits](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeAccountLimits.html) in the Amazon EC2 Auto Scaling API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### LoadBalancerState

- Kind: structure
- Describes the state of a Classic Load Balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the load balancer. |
| `State` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One of the following load balancer states:<br>- `Adding` - The Auto Scaling instances are being registered with the load balancer.<br>- `Added` - All Auto Scaling instances are registered with the load balancer.<br>- `InService` - At least one Auto Scaling instance passed an `ELB` health check. Note that the load balancer enters this state immediately if you attach it in the [CreateAutoScalingGroup](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CreateAutoScalingGroup.html) API call.<br>- `Removing` - The Auto Scaling instances are being deregistered from the load balancer. If connection draining is enabled, Elastic Load Balancing waits for in-flight requests to complete before deregistering the instances.<br>- `Removed` - All Auto Scaling instances are deregistered from the load balancer. |

### LoadBalancerTargetGroupState

- Kind: structure
- Describes the state of a target group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerTargetGroupARN` | string | no | length 1..511; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the target group. |
| `State` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The state of the target group.<br>- `Adding` - The Auto Scaling instances are being registered with the target group.<br>- `Added` - All Auto Scaling instances are registered with the target group.<br>- `InService` - At least one Auto Scaling instance passed an `ELB` health check. Note that the target group enters this state immediately if you attach it in the [CreateAutoScalingGroup](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CreateAutoScalingGroup.html) API call.<br>- `Removing` - The Auto Scaling instances are being deregistered from the target group. If connection draining is enabled, Elastic Load Balancing waits for in-flight requests to complete before deregistering the instances.<br>- `Removed` - All Auto Scaling instances are deregistered from the target group. |

### LoadForecast

- Kind: structure
- A `GetPredictiveScalingForecast` call returns the load forecast for a predictive scaling policy. This structure includes the data points for that load forecast, along with the timestamps of those data points and the metric specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamps` | list<timestamp> | yes |  | The timestamps for the data points, in UTC format. |
| `Values` | list<double> | yes |  | The values of the data points. |
| `MetricSpecification` | [PredictiveScalingMetricSpecification](shapes-1.md#predictivescalingmetricspecification) | yes |  | The metric specification for the load forecast. |

### LocalStorage

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `excluded` |  |
| `required` |  |

### LocalStorageType

- Kind: enum

| Value | Description |
|---|---|
| `hdd` |  |
| `ssd` |  |

### MemoryGiBPerVCpuRequest

- Kind: structure
- Specifies the minimum and maximum for the `MemoryGiBPerVCpu` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no | range 0.. | The memory minimum in GiB. |
| `Max` | double | no | range 0.. | The memory maximum in GiB. |

### MemoryMiBRequest

- Kind: structure
- Specifies the minimum and maximum for the `MemoryMiB` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | yes | range 0.. | The memory minimum in MiB. |
| `Max` | integer | no | range 0.. | The memory maximum in MiB. |

### Metric

- Kind: structure
- Represents a specific metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | yes |  | The namespace of the metric. For more information, see the table in [Amazon Web Services services that publish CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/aws-services-cloudwatch-metrics.html) in the Amazon CloudWatch User Guide. |
| `MetricName` | string | yes |  | The name of the metric. |
| `Dimensions` | list<[MetricDimension](shapes-1.md#metricdimension)> | no |  | The dimensions for the metric. For the list of available dimensions, see the Amazon Web Services documentation available from the table in [Amazon Web Services services that publish CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/aws-services-cloudwatch-metrics.html) in the Amazon CloudWatch User Guide.<br>Conditional: If you published your metric with dimensions, you must specify the same dimensions in your scaling policy. |

### MetricCollectionType

- Kind: structure
- Describes a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One of the following metrics:<br>- `GroupMinSize`<br>- `GroupMaxSize`<br>- `GroupDesiredCapacity`<br>- `GroupInServiceInstances`<br>- `GroupPendingInstances`<br>- `GroupStandbyInstances`<br>- `GroupTerminatingInstances`<br>- `GroupTotalInstances`<br>- `GroupInServiceCapacity`<br>- `GroupPendingCapacity`<br>- `GroupStandbyCapacity`<br>- `GroupTerminatingCapacity`<br>- `GroupTotalCapacity`<br>- `WarmPoolDesiredCapacity`<br>- `WarmPoolWarmedCapacity`<br>- `WarmPoolPendingCapacity`<br>- `WarmPoolTerminatingCapacity`<br>- `WarmPoolTotalCapacity`<br>- `GroupAndWarmPoolDesiredCapacity`<br>- `GroupAndWarmPoolTotalCapacity` |

### MetricDataQuery

- Kind: structure
- The metric data to return. Also defines whether this call is returning data for one metric only, or whether it is performing a math expression on the values of returned metric statistics to create a new time series. A time series is a series of data points, each of which is associated with a timestamp.<br>For more information and examples, see [Advanced predictive scaling policy configurations using custom metrics](https://docs.aws.amazon.com/autoscaling/ec2/userguide/predictive-scaling-customized-metric-specification.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A short name that identifies the object's results in the response. This name must be unique among all `MetricDataQuery` objects specified for a single scaling policy. If you are performing math expressions on this set of data, this name represents that data and can serve as a variable in the mathematical expression. The valid characters are letters, numbers, and underscores. The first character must be a lowercase letter. |
| `Expression` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The math expression to perform on the returned data, if this object is performing a math expression. This expression can use the `Id` of the other metrics to refer to those metrics, and can also use the `Id` of other expressions to use the result of those expressions.<br>Conditional: Within each `MetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `MetricStat` | [MetricStat](shapes-1.md#metricstat) | no |  | Information about the metric data to return.<br>Conditional: Within each `MetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `Label` | string | no | length 0..2047; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A human-readable label for this metric or expression. This is especially useful if this is a math expression, so that you know what the value represents. |
| `ReturnData` | boolean | no |  | Indicates whether to return the timestamps and raw data values of this metric.<br>If you use any math expressions, specify `true` for this value for only the final math expression that the metric specification is based on. You must specify `false` for `ReturnData` for all the other metrics and expressions used in the metric specification.<br>If you are only retrieving metrics and not performing any math expressions, do not specify anything for `ReturnData`. This sets it to its default (`true`). |

### MetricDimension

- Kind: structure
- Describes the dimension of a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the dimension. |
| `Value` | string | yes |  | The value of the dimension. |

### MetricGranularityType

- Kind: structure
- Describes a granularity of a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Granularity` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The granularity. The only valid value is `1Minute`. |

### MetricStat

- Kind: structure
- This structure defines the CloudWatch metric to return, along with the statistic and unit.<br>For more information about the CloudWatch terminology below, see [Amazon CloudWatch concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [Metric](shapes-1.md#metric) | yes |  | The CloudWatch metric to return, including the metric name, namespace, and dimensions. To get the exact metric name, namespace, and dimensions, inspect the [Metric](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_Metric.html) object that is returned by a call to [ListMetrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_ListMetrics.html). |
| `Stat` | string | yes | length 1..100; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The statistic to return. It can include any CloudWatch statistic or extended statistic. For a list of valid values, see the table in [Statistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Statistic) in the Amazon CloudWatch User Guide.<br>The most commonly used metrics for predictive scaling are `Average` and `Sum`. |
| `Unit` | string | no |  | The unit to use for the returned data points. For a complete list of the units that CloudWatch supports, see the [MetricDatum](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDatum.html) data type in the Amazon CloudWatch API Reference. |

### MetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Average` |  |
| `Minimum` |  |
| `Maximum` |  |
| `SampleCount` |  |
| `Sum` |  |

### MetricType

- Kind: enum

| Value | Description |
|---|---|
| `ASGAverageCPUUtilization` |  |
| `ASGAverageCPUUtilizationHighResolution` |  |
| `ASGAverageNetworkIn` |  |
| `ASGAverageNetworkOut` |  |
| `ALBRequestCountPerTarget` |  |

### NetworkBandwidthGbpsRequest

- Kind: structure
- Specifies the minimum and maximum for the `NetworkBandwidthGbps` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.<br>Note:<br>Setting the minimum bandwidth does not guarantee that your instance will achieve the minimum bandwidth. Amazon EC2 will identify instance types that support the specified minimum bandwidth, but the actual bandwidth of your instance might go below the specified minimum at times. For more information, see [Available instance bandwidth](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-network-bandwidth.html#available-instance-bandwidth) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no | range 0.. | The minimum amount of network bandwidth, in gigabits per second (Gbps). |
| `Max` | double | no | range 0.. | The maximum amount of network bandwidth, in gigabits per second (Gbps). |

### NetworkInterfaceCountRequest

- Kind: structure
- Specifies the minimum and maximum for the `NetworkInterfaceCount` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no | range 0.. | The minimum number of network interfaces. |
| `Max` | integer | no | range 0.. | The maximum number of network interfaces. |

### NotificationConfiguration

- Kind: structure
- Describes a notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TopicARN` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the Amazon SNS topic. |
| `NotificationType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One of the following event notification types:<br>- `autoscaling:EC2_INSTANCE_LAUNCH`<br>- `autoscaling:EC2_INSTANCE_LAUNCH_ERROR`<br>- `autoscaling:EC2_INSTANCE_TERMINATE`<br>- `autoscaling:EC2_INSTANCE_TERMINATE_ERROR`<br>- `autoscaling:TEST_NOTIFICATION` |

### Operator

- Kind: structure
- Describes the entity that manages an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | string | yes | length 1..128 | The service principal that is authorized to manage the Auto Scaling group. When an operator is specified, only the designated operator service principal can make mutating changes to the Auto Scaling group. |

### PerformanceFactorReferenceRequest

- Kind: structure
- Specify an instance family to use as the baseline reference for CPU performance. All instance types that All instance types that match your specified attributes will be compared against the CPU performance of the referenced instance family, regardless of CPU manufacturer or architecture differences.<br>Note:<br>Currently only one instance family can be specified in the list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceFamily` | string | no |  | The instance family to use as a baseline reference.<br>Note:<br>Make sure that you specify the correct value for the instance family. The instance family is everything before the period (.) in the instance type name. For example, in the instance `c6i.large`, the instance family is `c6i`, not `c6`. For more information, see [Amazon EC2 instance type naming conventions](https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-type-names.html) in Amazon EC2 Instance Types.<br>The following instance types are not supported for performance protection.<br>- `c1`<br>- `g3\| g3s`<br>- `hpc7g`<br>- `m1\| m2`<br>- `mac1 \| mac2 \| mac2-m1ultra \| mac2-m2 \| mac2-m2pro`<br>- `p3dn \| p4d \| p5`<br>- `t1`<br>- `u-12tb1 \| u-18tb1 \| u-24tb1 \| u-3tb1 \| u-6tb1 \| u-9tb1 \| u7i-12tb \| u7in-16tb \| u7in-24tb \| u7in-32tb`<br>If you performance protection by specifying a supported instance family, the returned instance types will exclude the preceding unsupported instance families.<br>If you specify an unsupported instance family as a value for baseline performance, the API returns an empty response. |

### PredefinedLoadMetricType

- Kind: enum

| Value | Description |
|---|---|
| `ASGTotalCPUUtilization` |  |
| `ASGTotalNetworkIn` |  |
| `ASGTotalNetworkOut` |  |
| `ALBTargetGroupRequestCount` |  |

### PredefinedMetricPairType

- Kind: enum

| Value | Description |
|---|---|
| `ASGCPUUtilization` |  |
| `ASGNetworkIn` |  |
| `ASGNetworkOut` |  |
| `ALBRequestCount` |  |

### PredefinedMetricSpecification

- Kind: structure
- Represents a predefined metric for a target tracking scaling policy to use with Amazon EC2 Auto Scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | [MetricType](shapes-1.md#metrictype) | yes |  | The metric type. The following predefined metrics are available:<br>- `ASGAverageCPUUtilization` - Average CPU utilization of the Auto Scaling group.<br>- `ASGAverageCPUUtilizationHighResolution` - Average CPU utilization of the Auto Scaling group using a high-resolution metric.<br>- `ASGAverageNetworkIn` - Average number of bytes received on all network interfaces by the Auto Scaling group.<br>- `ASGAverageNetworkOut` - Average number of bytes sent out on all network interfaces by the Auto Scaling group.<br>- `ALBRequestCountPerTarget` - Average Application Load Balancer request count per target for your Auto Scaling group.<br>Important:<br>To help ensure that target tracking has metric data to use for the `ASGAverageCPUUtilizationHighResolution` metric type, configure the Auto Scaling group's launch template and existing instances to publish high-resolution CPU utilization metrics. |
| `ResourceLabel` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A label that uniquely identifies a specific Application Load Balancer target group from which to determine the average request count served by your Auto Scaling group. You can't specify a resource label unless the target group is attached to the Auto Scaling group.<br>You create the resource label by appending the final portion of the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/). The format of the resource label is:<br>`app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff`.<br>Where:<br>- app/\<load-balancer-name>/\<load-balancer-id> is the final portion of the load balancer ARN<br>- targetgroup/\<target-group-name>/\<target-group-id> is the final portion of the target group ARN.<br>To find the ARN for an Application Load Balancer, use the [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operation. To find the ARN for the target group, use the [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

### PredefinedScalingMetricType

- Kind: enum

| Value | Description |
|---|---|
| `ASGAverageCPUUtilization` |  |
| `ASGAverageNetworkIn` |  |
| `ASGAverageNetworkOut` |  |
| `ALBRequestCountPerTarget` |  |

### PredictiveScalingConfiguration

- Kind: structure
- Represents a predictive scaling policy configuration to use with Amazon EC2 Auto Scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricSpecifications` | list<[PredictiveScalingMetricSpecification](shapes-1.md#predictivescalingmetricspecification)> | yes |  | This structure includes the metrics and target utilization to use for predictive scaling.<br>This is an array, but we currently only support a single metric specification. That is, you can specify a target value and a single metric pair, or a target value and one scaling metric and one load metric. |
| `Mode` | [PredictiveScalingMode](shapes-1.md#predictivescalingmode) | no |  | The predictive scaling mode. Defaults to `ForecastOnly` if not specified. |
| `SchedulingBufferTime` | integer | no | range 0.. | The amount of time, in seconds, by which the instance launch time can be advanced. For example, the forecast says to add capacity at 10:00 AM, and you choose to pre-launch instances by 5 minutes. In that case, the instances will be launched at 9:55 AM. The intention is to give resources time to be provisioned. It can take a few minutes to launch an EC2 instance. The actual amount of time required depends on several factors, such as the size of the instance and whether there are startup scripts to complete.<br>The value must be less than the forecast interval duration of 3600 seconds (60 minutes). Defaults to 300 seconds if not specified. |
| `MaxCapacityBreachBehavior` | [PredictiveScalingMaxCapacityBreachBehavior](shapes-1.md#predictivescalingmaxcapacitybreachbehavior) | no |  | Defines the behavior that should be applied if the forecast capacity approaches or exceeds the maximum capacity of the Auto Scaling group. Defaults to `HonorMaxCapacity` if not specified.<br>The following are possible values:<br>- `HonorMaxCapacity` - Amazon EC2 Auto Scaling can't increase the maximum capacity of the group when the forecast capacity is close to or exceeds the maximum capacity.<br>- `IncreaseMaxCapacity` - Amazon EC2 Auto Scaling can increase the maximum capacity of the group when the forecast capacity is close to or exceeds the maximum capacity. The upper limit is determined by the forecasted capacity and the value for `MaxCapacityBuffer`.<br>Important:<br>Use caution when allowing the maximum capacity to be automatically increased. This can lead to more instances being launched than intended if the increased maximum capacity is not monitored and managed. The increased maximum capacity then becomes the new normal maximum capacity for the Auto Scaling group until you manually update it. The maximum capacity does not automatically decrease back to the original maximum. |
| `MaxCapacityBuffer` | integer | no | range 0..100 | The size of the capacity buffer to use when the forecast capacity is close to or exceeds the maximum capacity. The value is specified as a percentage relative to the forecast capacity. For example, if the buffer is 10, this means a 10 percent buffer, such that if the forecast capacity is 50, and the maximum capacity is 40, then the effective maximum capacity is 55.<br>If set to 0, Amazon EC2 Auto Scaling may scale capacity higher than the maximum capacity to equal but not exceed forecast capacity.<br>Required if the `MaxCapacityBreachBehavior` property is set to `IncreaseMaxCapacity`, and cannot be used otherwise. |

### PredictiveScalingCustomizedCapacityMetric

- Kind: structure
- Describes a customized capacity metric for a predictive scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | yes |  | One or more metric data queries to provide the data points for a capacity metric. Use multiple metric data queries only if you are performing a math expression on returned data. |

### PredictiveScalingCustomizedLoadMetric

- Kind: structure
- Describes a custom load metric for a predictive scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | yes |  | One or more metric data queries to provide the data points for a load metric. Use multiple metric data queries only if you are performing a math expression on returned data. |

### PredictiveScalingCustomizedScalingMetric

- Kind: structure
- Describes a custom scaling metric for a predictive scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | yes |  | One or more metric data queries to provide the data points for a scaling metric. Use multiple metric data queries only if you are performing a math expression on returned data. |

### PredictiveScalingMaxCapacityBreachBehavior

- Kind: enum

| Value | Description |
|---|---|
| `HonorMaxCapacity` |  |
| `IncreaseMaxCapacity` |  |

### PredictiveScalingMetricSpecification

- Kind: structure
- This structure specifies the metrics and target utilization settings for a predictive scaling policy.<br>You must specify either a metric pair, or a load metric and a scaling metric individually. Specifying a metric pair instead of individual metrics provides a simpler way to configure metrics for a scaling policy. You choose the metric pair, and the policy automatically knows the correct sum and average statistics to use for the load metric and the scaling metric.<br>Example<br>- You create a predictive scaling policy and specify `ALBRequestCount` as the value for the metric pair and `1000.0` as the target value. For this type of metric, you must provide the metric dimension for the corresponding target group, so you also provide a resource label for the Application Load Balancer target group that is attached to your Auto Scaling group.<br>- The number of requests the target group receives per minute provides the load metric, and the request count averaged between the members of the target group provides the scaling metric. In CloudWatch, this refers to the `RequestCount` and `RequestCountPerTarget` metrics, respectively.<br>- For optimal use of predictive scaling, you adhere to the best practice of using a dynamic scaling policy to automatically scale between the minimum capacity and maximum capacity in response to real-time changes in resource utilization.<br>- Amazon EC2 Auto Scaling consumes data points for the load metric over the last 14 days and creates an hourly load forecast for predictive scaling. (A minimum of 24 hours of data is required.)<br>- After creating the load forecast, Amazon EC2 Auto Scaling determines when to reduce or increase the capacity of your Auto Scaling group in each hour of the forecast period so that the average number of requests received by each instance is as close to 1000 requests per minute as possible at all times.<br>For information about using custom metrics with predictive scaling, see [Advanced predictive scaling policy configurations using custom metrics](https://docs.aws.amazon.com/autoscaling/ec2/userguide/predictive-scaling-customized-metric-specification.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetValue` | double | yes |  | Specifies the target utilization.<br>Note:<br>Some metrics are based on a count instead of a percentage, such as the request count for an Application Load Balancer or the number of messages in an SQS queue. If the scaling policy specifies one of these metrics, specify the target utilization as the optimal average request or message count per instance during any one-minute interval. |
| `PredefinedMetricPairSpecification` | [PredictiveScalingPredefinedMetricPair](shapes-1.md#predictivescalingpredefinedmetricpair) | no |  | The predefined metric pair specification from which Amazon EC2 Auto Scaling determines the appropriate scaling metric and load metric to use. |
| `PredefinedScalingMetricSpecification` | [PredictiveScalingPredefinedScalingMetric](shapes-1.md#predictivescalingpredefinedscalingmetric) | no |  | The predefined scaling metric specification. |
| `PredefinedLoadMetricSpecification` | [PredictiveScalingPredefinedLoadMetric](shapes-1.md#predictivescalingpredefinedloadmetric) | no |  | The predefined load metric specification. |
| `CustomizedScalingMetricSpecification` | [PredictiveScalingCustomizedScalingMetric](shapes-1.md#predictivescalingcustomizedscalingmetric) | no |  | The customized scaling metric specification. |
| `CustomizedLoadMetricSpecification` | [PredictiveScalingCustomizedLoadMetric](shapes-1.md#predictivescalingcustomizedloadmetric) | no |  | The customized load metric specification. |
| `CustomizedCapacityMetricSpecification` | [PredictiveScalingCustomizedCapacityMetric](shapes-1.md#predictivescalingcustomizedcapacitymetric) | no |  | The customized capacity metric specification. |

### PredictiveScalingMode

- Kind: enum

| Value | Description |
|---|---|
| `ForecastAndScale` |  |
| `ForecastOnly` |  |

### PredictiveScalingPredefinedLoadMetric

- Kind: structure
- Describes a load metric for a predictive scaling policy.<br>When returned in the output of `DescribePolicies`, it indicates that a predictive scaling policy uses individually specified load and scaling metrics instead of a metric pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | [PredefinedLoadMetricType](shapes-1.md#predefinedloadmetrictype) | yes |  | The metric type. |
| `ResourceLabel` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A label that uniquely identifies a specific Application Load Balancer target group from which to determine the request count served by your Auto Scaling group. You can't specify a resource label unless the target group is attached to the Auto Scaling group.<br>You create the resource label by appending the final portion of the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/). The format of the resource label is:<br>`app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff`.<br>Where:<br>- app/\<load-balancer-name>/\<load-balancer-id> is the final portion of the load balancer ARN<br>- targetgroup/\<target-group-name>/\<target-group-id> is the final portion of the target group ARN.<br>To find the ARN for an Application Load Balancer, use the [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operation. To find the ARN for the target group, use the [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

### PredictiveScalingPredefinedMetricPair

- Kind: structure
- Represents a metric pair for a predictive scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | [PredefinedMetricPairType](shapes-1.md#predefinedmetricpairtype) | yes |  | Indicates which metrics to use. There are two different types of metrics for each metric type: one is a load metric and one is a scaling metric. For example, if the metric type is `ASGCPUUtilization`, the Auto Scaling group's total CPU metric is used as the load metric, and the average CPU metric is used for the scaling metric. |
| `ResourceLabel` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A label that uniquely identifies a specific Application Load Balancer target group from which to determine the total and average request count served by your Auto Scaling group. You can't specify a resource label unless the target group is attached to the Auto Scaling group.<br>You create the resource label by appending the final portion of the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/). The format of the resource label is:<br>`app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff`.<br>Where:<br>- app/\<load-balancer-name>/\<load-balancer-id> is the final portion of the load balancer ARN<br>- targetgroup/\<target-group-name>/\<target-group-id> is the final portion of the target group ARN.<br>To find the ARN for an Application Load Balancer, use the [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operation. To find the ARN for the target group, use the [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

### PredictiveScalingPredefinedScalingMetric

- Kind: structure
- Describes a scaling metric for a predictive scaling policy.<br>When returned in the output of `DescribePolicies`, it indicates that a predictive scaling policy uses individually specified load and scaling metrics instead of a metric pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | [PredefinedScalingMetricType](shapes-1.md#predefinedscalingmetrictype) | yes |  | The metric type. |
| `ResourceLabel` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A label that uniquely identifies a specific Application Load Balancer target group from which to determine the average request count served by your Auto Scaling group. You can't specify a resource label unless the target group is attached to the Auto Scaling group.<br>You create the resource label by appending the final portion of the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/). The format of the resource label is:<br>`app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff`.<br>Where:<br>- app/\<load-balancer-name>/\<load-balancer-id> is the final portion of the load balancer ARN<br>- targetgroup/\<target-group-name>/\<target-group-id> is the final portion of the target group ARN.<br>To find the ARN for an Application Load Balancer, use the [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operation. To find the ARN for the target group, use the [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

### ProcessType

- Kind: structure
- Describes a process type.<br>For more information, see [Types of processes](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-suspend-resume-processes.html#process-types) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One of the following processes:<br>- `Launch`<br>- `Terminate`<br>- `AddToLoadBalancer`<br>- `AlarmNotification`<br>- `AZRebalance`<br>- `HealthCheck`<br>- `InstanceRefresh`<br>- `ReplaceUnhealthy`<br>- `ScheduledActions` |

### RefreshPreferences

- Kind: structure
- Describes the preferences for an instance refresh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinHealthyPercentage` | integer | no | range 0..100 | Specifies the minimum percentage of the group to keep in service, healthy, and ready to use to support your workload to allow the operation to continue. The value is expressed as a percentage of the desired capacity of the Auto Scaling group. Value range is 0 to 100.<br>If you do not specify this property, the default is 90 percent, or the percentage set in the instance maintenance policy for the Auto Scaling group, if defined. |
| `InstanceWarmup` | integer | no | range 0.. | A time period, in seconds, during which an instance refresh waits before moving on to replacing the next instance after a new instance enters the `InService` state.<br>This property is not required for normal usage. Instead, use the `DefaultInstanceWarmup` property of the Auto Scaling group. The `InstanceWarmup` and `DefaultInstanceWarmup` properties work the same way. Only specify this property if you must override the `DefaultInstanceWarmup` property.<br>If you do not specify this property, the instance warmup by default is the value of the `DefaultInstanceWarmup` property, if defined (which is recommended in all cases), or the `HealthCheckGracePeriod` property otherwise. |
| `CheckpointPercentages` | list<integer> | no |  | (Optional) Threshold values for each checkpoint in ascending order. Each number must be unique. To replace all instances in the Auto Scaling group, the last number in the array must be `100`.<br>For usage examples, see [Add checkpoints to an instance refresh](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-adding-checkpoints-instance-refresh.html) in the Amazon EC2 Auto Scaling User Guide. |
| `CheckpointDelay` | integer | no | range 0..172800 | (Optional) The amount of time, in seconds, to wait after a checkpoint before continuing. This property is optional, but if you specify a value for it, you must also specify a value for `CheckpointPercentages`. If you specify a value for `CheckpointPercentages` and not for `CheckpointDelay`, the `CheckpointDelay` defaults to `3600` (1 hour). |
| `SkipMatching` | boolean | no |  | (Optional) Indicates whether skip matching is enabled. If enabled (`true`), then Amazon EC2 Auto Scaling skips replacing instances that match the desired configuration. If no desired configuration is specified, then it skips replacing instances that have the same launch template and instance types that the Auto Scaling group was using before the start of the instance refresh. The default is `false`.<br>For more information, see [Use an instance refresh with skip matching](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-instance-refresh-skip-matching.html) in the Amazon EC2 Auto Scaling User Guide. |
| `AutoRollback` | boolean | no |  | (Optional) Indicates whether to roll back the Auto Scaling group to its previous configuration if the instance refresh fails or a CloudWatch alarm threshold is met. The default is `false`.<br>A rollback is not supported in the following situations:<br>- There is no desired configuration specified for the instance refresh.<br>- The Auto Scaling group has a launch template that uses an Amazon Web Services Systems Manager parameter instead of an AMI ID for the `ImageId` property.<br>- The Auto Scaling group uses the launch template's `$Latest` or `$Default` version.<br>For more information, see [Undo changes with a rollback](https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-refresh-rollback.html) in the Amazon EC2 Auto Scaling User Guide. |
| `ScaleInProtectedInstances` | [ScaleInProtectedInstances](shapes-1.md#scaleinprotectedinstances) | no |  | Choose the behavior that you want Amazon EC2 Auto Scaling to use if instances protected from scale in are found.<br>The following lists the valid values:<br>Refresh<br>Amazon EC2 Auto Scaling replaces instances that are protected from scale in.<br>Ignore<br>Amazon EC2 Auto Scaling ignores instances that are protected from scale in and continues to replace instances that are not protected.<br>Wait (default)<br>Amazon EC2 Auto Scaling waits one hour for you to remove scale-in protection. Otherwise, the instance refresh will fail. |
| `StandbyInstances` | [StandbyInstances](shapes-1.md#standbyinstances) | no |  | Choose the behavior that you want Amazon EC2 Auto Scaling to use if instances in `Standby` state are found.<br>The following lists the valid values:<br>Terminate<br>Amazon EC2 Auto Scaling terminates instances that are in `Standby`.<br>Ignore<br>Amazon EC2 Auto Scaling ignores instances that are in `Standby` and continues to replace instances that are in the `InService` state.<br>Wait (default)<br>Amazon EC2 Auto Scaling waits one hour for you to return the instances to service. Otherwise, the instance refresh will fail. |
| `AlarmSpecification` | [AlarmSpecification](shapes-1.md#alarmspecification) | no |  | (Optional) The CloudWatch alarm specification. CloudWatch alarms can be used to identify any issues and fail the operation if an alarm threshold is met. |
| `MaxHealthyPercentage` | integer | no | range 100..200 | Specifies the maximum percentage of the group that can be in service and healthy, or pending, to support your workload when replacing instances. The value is expressed as a percentage of the desired capacity of the Auto Scaling group. Value range is 100 to 200.<br>If you specify `MaxHealthyPercentage`, you must also specify `MinHealthyPercentage`, and the difference between them cannot be greater than 100. A larger range increases the number of instances that can be replaced at the same time.<br>If you do not specify this property, the default is 100 percent, or the percentage set in the instance maintenance policy for the Auto Scaling group, if defined.<br>Important:<br>Explicitly setting `MaxHealthyPercentage` to 100 is not equivalent to omitting it. When `MaxHealthyPercentage` is explicitly set and it is mathematically impossible to replace instances while honoring both `MinHealthyPercentage` and `MaxHealthyPercentage` bounds simultaneously, Auto Scaling launches a new instance before terminating an old one (temporarily exceeding the desired capacity). When `MaxHealthyPercentage` is omitted, Auto Scaling terminates an instance and launches its replacement simultaneously. This behavioral difference can affect workflows that depend on instance replacement ordering. |
| `BakeTime` | integer | no | range 0..172800 | The amount of time, in seconds, to wait at the end of an instance refresh before the instance refresh is considered complete. |

### RefreshStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Rolling` |  |
| `ReplaceRootVolume` |  |

### ResourceContentionFault

- Kind: structure (error, server, HTTP 500)
- You already have a pending update to an Amazon EC2 Auto Scaling resource (for example, an Auto Scaling group, instance, or load balancer).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### ResourceInUseFault

- Kind: structure (error, client, HTTP 400)
- The operation can't be performed because the resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### RetentionAction

- Kind: enum

| Value | Description |
|---|---|
| `retain` |  |
| `terminate` |  |

### RetentionTriggers

- Kind: structure
- Defines the specific triggers that cause instances to be retained in a Retained state rather than terminated. Each trigger corresponds to a different failure scenario during the instance lifecycle. This allows fine-grained control over when to preserve instances for manual intervention.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TerminateHookAbandon` | [RetentionAction](shapes-1.md#retentionaction) | no |  | Specifies the action when a termination lifecycle hook is abandoned due to failure, timeout, or explicit abandonment (calling CompleteLifecycleAction).<br>Set to `retain` to move instances to a retained state. Set to `terminate` for default termination behavior.<br>Retained instances don't count toward desired capacity and remain until you call `TerminateInstanceInAutoScalingGroup`. |

### RetryStrategy

- Kind: enum

| Value | Description |
|---|---|
| `retry-with-group-configuration` |  |
| `none` |  |

### RollbackDetails

- Kind: structure
- Details about an instance refresh rollback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollbackReason` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The reason for this instance refresh rollback (for example, whether a manual or automatic rollback was initiated). |
| `RollbackStartTime` | timestamp | no |  | The date and time at which the rollback began. |
| `PercentageCompleteOnRollback` | integer | no | range 0..100 | Indicates the value of `PercentageComplete` at the time the rollback started. |
| `InstancesToUpdateOnRollback` | integer | no | range 0.. | Indicates the value of `InstancesToUpdate` at the time the rollback started. |
| `ProgressDetailsOnRollback` | [InstanceRefreshProgressDetails](shapes-1.md#instancerefreshprogressdetails) | no |  | Reports progress on replacing instances in an Auto Scaling group that has a warm pool. This includes separate details for instances in the warm pool and instances in the Auto Scaling group (the live pool). |

### ScaleInProtectedInstances

- Kind: enum

| Value | Description |
|---|---|
| `Refresh` |  |
| `Ignore` |  |
| `Wait` |  |

### ScalingActivityInProgressFault

- Kind: structure (error, client, HTTP 400)
- The operation can't be performed because there are scaling activities in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### ScalingActivityStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `PendingSpotBidPlacement` |  |
| `WaitingForSpotInstanceRequestId` |  |
| `WaitingForSpotInstanceId` |  |
| `WaitingForInstanceId` |  |
| `PreInService` |  |
| `InProgress` |  |
| `WaitingForELBConnectionDraining` |  |
| `MidLifecycleAction` |  |
| `WaitingForInstanceWarmup` |  |
| `Successful` |  |
| `Failed` |  |
| `Cancelled` |  |
| `WaitingForConnectionDraining` |  |
| `WaitingForInPlaceUpdateToStart` |  |
| `WaitingForInPlaceUpdateToFinalize` |  |
| `InPlaceUpdateInProgress` |  |

### ScalingPolicy

- Kind: structure
- Describes a scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `PolicyName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the scaling policy. |
| `PolicyARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the policy. |
| `PolicyType` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One of the following policy types:<br>- `TargetTrackingScaling`<br>- `StepScaling`<br>- `SimpleScaling` (default)<br>- `PredictiveScaling`<br>For more information, see [Target tracking scaling policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html) and [Step and simple scaling policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html) in the Amazon EC2 Auto Scaling User Guide. |
| `AdjustmentType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Specifies how the scaling adjustment is interpreted (for example, an absolute number or a percentage). The valid values are `ChangeInCapacity`, `ExactCapacity`, and `PercentChangeInCapacity`. |
| `MinAdjustmentStep` | integer | no |  | Available for backward compatibility. Use `MinAdjustmentMagnitude` instead. |
| `MinAdjustmentMagnitude` | integer | no |  | The minimum value to scale by when the adjustment type is `PercentChangeInCapacity`. |
| `ScalingAdjustment` | integer | no |  | The amount by which to scale, based on the specified adjustment type. A positive value adds to the current capacity while a negative number removes from the current capacity. |
| `Cooldown` | integer | no |  | The duration of the policy's cooldown period, in seconds. |
| `StepAdjustments` | list<[StepAdjustment](shapes-1.md#stepadjustment)> | no |  | A set of adjustments that enable you to scale based on the size of the alarm breach. |
| `MetricAggregationType` | string | no | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The aggregation type for the CloudWatch metrics. The valid values are `Minimum`, `Maximum`, and `Average`. |
| `EstimatedInstanceWarmup` | integer | no |  | The estimated time, in seconds, until a newly launched instance can contribute to the CloudWatch metrics. |
| `Alarms` | list<[Alarm](shapes-1.md#alarm)> | no |  | The CloudWatch alarms related to the policy. |
| `TargetTrackingConfiguration` | [TargetTrackingConfiguration](shapes-1.md#targettrackingconfiguration) | no |  | A target tracking scaling policy. |
| `Enabled` | boolean | no |  | Indicates whether the policy is enabled (`true`) or disabled (`false`). |
| `PredictiveScalingConfiguration` | [PredictiveScalingConfiguration](shapes-1.md#predictivescalingconfiguration) | no |  | A predictive scaling policy. |

### ScheduledUpdateGroupAction

- Kind: structure
- Describes a scheduled scaling action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScheduledActionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the scheduled action. |
| `ScheduledActionARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the scheduled action. |
| `Time` | timestamp | no |  | This property is no longer used. |
| `StartTime` | timestamp | no |  | The date and time in UTC for this action to start. For example, `"2019-06-01T00:00:00Z"`. |
| `EndTime` | timestamp | no |  | The date and time in UTC for the recurring schedule to end. For example, `"2019-06-01T00:00:00Z"`. |
| `Recurrence` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The recurring schedule for the action, in Unix cron syntax format.<br>When `StartTime` and `EndTime` are specified with `Recurrence`, they form the boundaries of when the recurring action starts and stops. |
| `MinSize` | integer | no |  | The minimum size of the Auto Scaling group. |
| `MaxSize` | integer | no |  | The maximum size of the Auto Scaling group. |
| `DesiredCapacity` | integer | no |  | The desired capacity is the initial capacity of the Auto Scaling group after the scheduled action runs and the capacity it attempts to maintain. |
| `TimeZone` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The time zone for the cron expression. |

### ScheduledUpdateGroupActionRequest

- Kind: structure
- Describes information used for one or more scheduled scaling action updates in a [BatchPutScheduledUpdateGroupAction](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_BatchPutScheduledUpdateGroupAction.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the scaling action. |
| `StartTime` | timestamp | no |  | The date and time for the action to start, in YYYY-MM-DDThh:mm:ssZ format in UTC/GMT only and in quotes (for example, `"2019-06-01T00:00:00Z"`).<br>If you specify `Recurrence` and `StartTime`, Amazon EC2 Auto Scaling performs the action at this time, and then performs the action based on the specified recurrence.<br>If you try to schedule the action in the past, Amazon EC2 Auto Scaling returns an error message. |
| `EndTime` | timestamp | no |  | The date and time for the recurring schedule to end, in UTC. |
| `Recurrence` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The recurring schedule for the action, in Unix cron syntax format. This format consists of five fields separated by white spaces: [Minute] [Hour] [Day_of_Month] [Month_of_Year] [Day_of_Week]. The value must be in quotes (for example, `"30 0 1 1,6,12 *"`). For more information about this format, see [Crontab](http://crontab.org).<br>When `StartTime` and `EndTime` are specified with `Recurrence`, they form the boundaries of when the recurring action starts and stops.<br>Cron expressions use Universal Coordinated Time (UTC) by default. |
| `MinSize` | integer | no |  | The minimum size of the Auto Scaling group. |
| `MaxSize` | integer | no |  | The maximum size of the Auto Scaling group. |
| `DesiredCapacity` | integer | no |  | The desired capacity is the initial capacity of the Auto Scaling group after the scheduled action runs and the capacity it attempts to maintain. |
| `TimeZone` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Specifies the time zone for a cron expression. If a time zone is not provided, UTC is used by default.<br>Valid values are the canonical names of the IANA time zones, derived from the IANA Time Zone Database (such as `Etc/GMT+9` or `Pacific/Tahiti`). For more information, see [https://en.wikipedia.org/wiki/List_of_tz_database_time_zones](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). |

### ServiceLinkedRoleFailure

- Kind: structure (error, server, HTTP 500)
- The service-linked role is not yet ready for use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` |  |

### StandbyInstances

- Kind: enum

| Value | Description |
|---|---|
| `Terminate` |  |
| `Ignore` |  |
| `Wait` |  |

### StepAdjustment

- Kind: structure
- Describes information used to create a step adjustment for a step scaling policy.<br>For the following examples, suppose that you have an alarm with a breach threshold of 50:<br>- To trigger the adjustment when the metric is greater than or equal to 50 and less than 60, specify a lower bound of 0 and an upper bound of 10.<br>- To trigger the adjustment when the metric is greater than 40 and less than or equal to 50, specify a lower bound of -10 and an upper bound of 0.<br>There are a few rules for the step adjustments for your step policy:<br>- The ranges of your step adjustments can't overlap or have a gap.<br>- At most, one step adjustment can have a null lower bound. If one step adjustment has a negative lower bound, then there must be a step adjustment with a null lower bound.<br>- At most, one step adjustment can have a null upper bound. If one step adjustment has a positive upper bound, then there must be a step adjustment with a null upper bound.<br>- The upper and lower bound can't be null in the same step adjustment.<br>For more information, see [Step adjustments](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html#as-scaling-steps) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricIntervalLowerBound` | double | no |  | The lower bound for the difference between the alarm threshold and the CloudWatch metric. If the metric value is above the breach threshold, the lower bound is inclusive (the metric must be greater than or equal to the threshold plus the lower bound). Otherwise, it is exclusive (the metric must be greater than the threshold plus the lower bound). A null value indicates negative infinity. |
| `MetricIntervalUpperBound` | double | no |  | The upper bound for the difference between the alarm threshold and the CloudWatch metric. If the metric value is above the breach threshold, the upper bound is exclusive (the metric must be less than the threshold plus the upper bound). Otherwise, it is inclusive (the metric must be less than or equal to the threshold plus the upper bound). A null value indicates positive infinity.<br>The upper bound must be greater than the lower bound. |
| `ScalingAdjustment` | integer | yes |  | The amount by which to scale, based on the specified adjustment type. A positive value adds to the current capacity while a negative number removes from the current capacity. For exact capacity, you must specify a non-negative value. |

### SuspendedProcess

- Kind: structure
- Describes an auto scaling process that has been suspended.<br>For more information, see [Types of processes](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-suspend-resume-processes.html#process-types) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the suspended process. |
| `SuspensionReason` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The reason that the process was suspended. |

### Tag

- Kind: structure
- Describes a tag for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ResourceType` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The type of resource. The only supported value is `auto-scaling-group`. |
| `Key` | string | yes | length 1..128; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The tag key. |
| `Value` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The tag value. |
| `PropagateAtLaunch` | boolean | no |  | Determines whether the tag is added to new instances as they are launched in the group. |

### TagDescription

- Kind: structure
- Describes a tag for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the group. |
| `ResourceType` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The type of resource. The only supported value is `auto-scaling-group`. |
| `Key` | string | no | length 1..128; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The tag key. |
| `Value` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The tag value. |
| `PropagateAtLaunch` | boolean | no |  | Determines whether the tag is added to new instances as they are launched in the group. |

### TargetCapacityType

- Kind: enum

| Value | Description |
|---|---|
| `on-demand-capacity-reservation` |  |
| `capacity-block` |  |
| `interruptible-capacity-reservation` |  |
| `on-demand` |  |

### TargetTrackingConfiguration

- Kind: structure
- Represents a target tracking scaling policy configuration to use with Amazon EC2 Auto Scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricSpecification` | [PredefinedMetricSpecification](shapes-1.md#predefinedmetricspecification) | no |  | A predefined metric. You must specify either a predefined metric or a customized metric. |
| `CustomizedMetricSpecification` | [CustomizedMetricSpecification](shapes-1.md#customizedmetricspecification) | no |  | A customized metric. You must specify either a predefined metric or a customized metric. |
| `TargetValue` | double | yes |  | The target value for the metric.<br>Note:<br>Some metrics are based on a count instead of a percentage, such as the request count for an Application Load Balancer or the number of messages in an SQS queue. If the scaling policy specifies one of these metrics, specify the target utilization as the optimal average request or message count per instance during any one-minute interval. |
| `DisableScaleIn` | boolean | no |  | Indicates whether scaling in by the target tracking scaling policy is disabled. If scaling in is disabled, the target tracking scaling policy doesn't remove instances from the Auto Scaling group. Otherwise, the target tracking scaling policy can remove instances from the Auto Scaling group. The default is `false`. |

### TargetTrackingMetricDataQuery

- Kind: structure
- The metric data to return. Also defines whether this call is returning data for one metric only, or whether it is performing a math expression on the values of returned metric statistics to create a new time series. A time series is a series of data points, each of which is associated with a timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A short name that identifies the object's results in the response. This name must be unique among all `TargetTrackingMetricDataQuery` objects specified for a single scaling policy. If you are performing math expressions on this set of data, this name represents that data and can serve as a variable in the mathematical expression. The valid characters are letters, numbers, and underscores. The first character must be a lowercase letter. |
| `Expression` | string | no | length 1..2047; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The math expression to perform on the returned data, if this object is performing a math expression. This expression can use the `Id` of the other metrics to refer to those metrics, and can also use the `Id` of other expressions to use the result of those expressions.<br>Conditional: Within each `TargetTrackingMetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `MetricStat` | [TargetTrackingMetricStat](shapes-1.md#targettrackingmetricstat) | no |  | Information about the metric data to return.<br>Conditional: Within each `TargetTrackingMetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `Label` | string | no | length 0..2047; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A human-readable label for this metric or expression. This is especially useful if this is a math expression, so that you know what the value represents. |
| `Period` | integer | no | range 1.. | The period of the metric in seconds. The default value is 60. Accepted values are 10, 30, and 60. For high resolution metric, set the value to less than 60. For more information, see [Create a target tracking policy using high-resolution metrics for faster response](https://docs.aws.amazon.com/autoscaling/ec2/userguide/policy-creating-high-resolution-metrics.html). |
| `ReturnData` | boolean | no |  | Indicates whether to return the timestamps and raw data values of this metric.<br>If you use any math expressions, specify `true` for this value for only the final math expression that the metric specification is based on. You must specify `false` for `ReturnData` for all the other metrics and expressions used in the metric specification.<br>If you are only retrieving metrics and not performing any math expressions, do not specify anything for `ReturnData`. This sets it to its default (`true`). |

### TargetTrackingMetricStat

- Kind: structure
- This structure defines the CloudWatch metric to return, along with the statistic and unit.<br>For more information about the CloudWatch terminology below, see [Amazon CloudWatch concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [Metric](shapes-1.md#metric) | yes |  | The metric to use. |
| `Stat` | string | yes | length 1..100; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The statistic to return. It can include any CloudWatch statistic or extended statistic. For a list of valid values, see the table in [Statistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Statistic) in the Amazon CloudWatch User Guide.<br>The most commonly used metric for scaling is `Average`. |
| `Unit` | string | no |  | The unit to use for the returned data points. For a complete list of the units that CloudWatch supports, see the [MetricDatum](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDatum.html) data type in the Amazon CloudWatch API Reference. |
| `Period` | integer | no | range 1.. | The period of the metric in seconds. The default value is 60. Accepted values are 10, 30, and 60. For high resolution metric, set the value to less than 60. For more information, see [Create a target tracking policy using high-resolution metrics for faster response](https://docs.aws.amazon.com/autoscaling/ec2/userguide/policy-creating-high-resolution-metrics.html). |

### TotalLocalStorageGBRequest

- Kind: structure
- Specifies the minimum and maximum for the `TotalLocalStorageGB` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no | range 0.. | The storage minimum in GB. |
| `Max` | double | no | range 0.. | The storage maximum in GB. |

### TrafficSourceIdentifier

- Kind: structure
- Identifying information for a traffic source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..511; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Identifies the traffic source.<br>For Application Load Balancers, Gateway Load Balancers, Network Load Balancers, and VPC Lattice, this will be the Amazon Resource Name (ARN) for a target group in this account and Region. For Classic Load Balancers, this will be the name of the Classic Load Balancer in this account and Region.<br>For example:<br>- Application Load Balancer ARN: `arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/1234567890123456`<br>- Classic Load Balancer name: `my-classic-load-balancer`<br>- VPC Lattice ARN: `arn:aws:vpc-lattice:us-west-2:123456789012:targetgroup/tg-1234567890123456`<br>To get the ARN of a target group for a Application Load Balancer, Gateway Load Balancer, or Network Load Balancer, or the name of a Classic Load Balancer, use the Elastic Load Balancing [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) and [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operations.<br>To get the ARN of a target group for VPC Lattice, use the VPC Lattice [GetTargetGroup](https://docs.aws.amazon.com/vpc-lattice/latest/APIReference/API_GetTargetGroup.html) API operation. |
| `Type` | string | no | length 1..511; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Provides additional context for the value of `Identifier`.<br>The following lists the valid values:<br>- `elb` if `Identifier` is the name of a Classic Load Balancer.<br>- `elbv2` if `Identifier` is the ARN of an Application Load Balancer, Gateway Load Balancer, or Network Load Balancer target group.<br>- `vpc-lattice` if `Identifier` is the ARN of a VPC Lattice target group.<br>Required if the identifier is the name of a Classic Load Balancer. |

### TrafficSourceState

- Kind: structure
- Describes the state of a traffic source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficSource` | string | no | length 1..511; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$`; deprecated: TrafficSource has been replaced by Identifier | This is replaced by `Identifier`. |
| `State` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Describes the current state of a traffic source.<br>The state values are as follows:<br>- `Adding` - The Auto Scaling instances are being registered with the load balancer or target group.<br>- `Added` - All Auto Scaling instances are registered with the load balancer or target group.<br>- `InService` - For an Elastic Load Balancing load balancer or target group, at least one Auto Scaling instance passed an `ELB` health check. For VPC Lattice, at least one Auto Scaling instance passed an `VPC_LATTICE` health check.<br>- `Removing` - The Auto Scaling instances are being deregistered from the load balancer or target group. If connection draining (deregistration delay) is enabled, Elastic Load Balancing or VPC Lattice waits for in-flight requests to complete before deregistering the instances.<br>- `Removed` - All Auto Scaling instances are deregistered from the load balancer or target group. |
| `Identifier` | string | no | length 1..511; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the traffic source. |
| `Type` | string | no | length 1..511; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Provides additional context for the value of `Identifier`.<br>The following lists the valid values:<br>- `elb` if `Identifier` is the name of a Classic Load Balancer.<br>- `elbv2` if `Identifier` is the ARN of an Application Load Balancer, Gateway Load Balancer, or Network Load Balancer target group.<br>- `vpc-lattice` if `Identifier` is the ARN of a VPC Lattice target group.<br>Required if the identifier is the name of a Classic Load Balancer. |

### VCpuCountRequest

- Kind: structure
- Specifies the minimum and maximum for the `VCpuCount` object when you specify [InstanceRequirements](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_InstanceRequirements.html) for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | yes | range 0.. | The minimum number of vCPUs. |
| `Max` | integer | no | range 0.. | The maximum number of vCPUs. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `TrafficSourceState`: `TrafficSource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "TrafficSource has been replaced by Identifier").

## Related

- [README](README.md)
