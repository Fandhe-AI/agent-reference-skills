---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json
---

# Auto Scaling data types (auto-scaling) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `auto-scaling`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json#L12588-L12598 (shape `WarmPoolStatus`, lines 12588-12598 of the model file, verbatim):

```json
    "com.amazonaws.autoscaling#WarmPoolStatus": {
      "type": "enum",
      "members": {
        "PendingDelete": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PendingDelete"
          }
        }
      }
    },
```

## Options / Props

### AutoScalingGroup

- Kind: structure
- Describes an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `AutoScalingGroupARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the Auto Scaling group. |
| `LaunchConfigurationName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the associated launch configuration for the Auto Scaling group. |
| `LaunchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | The launch template for the Auto Scaling group. |
| `MixedInstancesPolicy` | [MixedInstancesPolicy](shapes-2.md#mixedinstancespolicy) | no |  | The mixed instances policy for the group. |
| `MinSize` | integer | yes |  | The minimum size of the Auto Scaling group. |
| `MaxSize` | integer | yes |  | The maximum size of the Auto Scaling group. |
| `DesiredCapacity` | integer | yes |  | The desired size of the Auto Scaling group. |
| `PredictedCapacity` | integer | no |  | The predicted capacity of the group when it has a predictive scaling policy. |
| `DefaultCooldown` | integer | yes |  | The duration of the default cooldown period, in seconds, for the Auto Scaling group. |
| `AvailabilityZones` | list<string> | yes |  | One or more Availability Zones for the Auto Scaling group. |
| `AvailabilityZoneIds` | list<string> | no |  | The Availability Zone IDs where the Auto Scaling group can launch instances. |
| `LoadBalancerNames` | list<string> | no |  | One or more load balancers associated with the group. |
| `TargetGroupARNs` | list<string> | no |  | The Amazon Resource Names (ARN) of the target groups for your load balancer. |
| `HealthCheckType` | string | yes | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One or more comma-separated health check types for the Auto Scaling group. |
| `HealthCheckGracePeriod` | integer | no |  | The duration of the health check grace period, in seconds, for the Auto Scaling group. |
| `Instances` | list<[Instance](shapes-1.md#instance)> | no |  | The EC2 instances associated with the Auto Scaling group. |
| `CreatedTime` | timestamp | yes |  | The date and time the Auto Scaling group was created. |
| `SuspendedProcesses` | list<[SuspendedProcess](shapes-1.md#suspendedprocess)> | no |  | The suspended processes associated with the Auto Scaling group. |
| `PlacementGroup` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the placement group into which to launch EC2 instances for the Auto Scaling group. |
| `VPCZoneIdentifier` | string | no | length 1..5000; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One or more comma-separated subnet IDs for the Auto Scaling group. |
| `EnabledMetrics` | list<[EnabledMetric](shapes-1.md#enabledmetric)> | no |  | The metrics enabled for the Auto Scaling group. |
| `Status` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The current state of the Auto Scaling group when the [DeleteAutoScalingGroup](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DeleteAutoScalingGroup.html) operation is in progress. |
| `Tags` | list<[TagDescription](shapes-1.md#tagdescription)> | no |  | The tags for the Auto Scaling group. |
| `TerminationPolicies` | list<string> | no |  | The termination policies for the Auto Scaling group. |
| `NewInstancesProtectedFromScaleIn` | boolean | no |  | Indicates whether newly launched EC2 instances are protected from termination when scaling in for the Auto Scaling group.<br>For more information about preventing instances from terminating on scale in, see [Use instance scale-in protection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-protection.html) in the Amazon EC2 Auto Scaling User Guide. |
| `ServiceLinkedRoleARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the service-linked role that the Auto Scaling group uses to call other Amazon Web Services on your behalf. |
| `MaxInstanceLifetime` | integer | no |  | The maximum amount of time, in seconds, that an EC2 instance can be in service for the Auto Scaling group. |
| `CapacityRebalance` | boolean | no |  | Indicates whether Capacity Rebalancing is enabled. |
| `WarmPoolConfiguration` | [WarmPoolConfiguration](shapes-2.md#warmpoolconfiguration) | no |  | The warm pool for the group. |
| `WarmPoolSize` | integer | no |  | The current size of the warm pool. |
| `Context` | string | no |  | Reserved. |
| `DesiredCapacityType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unit of measurement for the value specified for desired capacity. Amazon EC2 Auto Scaling supports `DesiredCapacityType` for attribute-based instance type selection only. |
| `DefaultInstanceWarmup` | integer | no |  | The duration of the default EC2 instance warmup time, in seconds, for the Auto Scaling group. |
| `TrafficSources` | list<[TrafficSourceIdentifier](shapes-1.md#trafficsourceidentifier)> | no |  | The traffic sources associated with this Auto Scaling group. |
| `InstanceMaintenancePolicy` | [InstanceMaintenancePolicy](shapes-1.md#instancemaintenancepolicy) | no |  | An instance maintenance policy. |
| `DeletionProtection` | [DeletionProtection](shapes-1.md#deletionprotection) | no |  | The deletion protection setting for the Auto Scaling group. |
| `AvailabilityZoneDistribution` | [AvailabilityZoneDistribution](shapes-1.md#availabilityzonedistribution) | no |  | The EC2 instance capacity distribution across Availability Zones for the Auto Scaling group. |
| `AvailabilityZoneImpairmentPolicy` | [AvailabilityZoneImpairmentPolicy](shapes-1.md#availabilityzoneimpairmentpolicy) | no |  | The Availability Zone impairment policy for the Auto Scaling group. |
| `CapacityReservationSpecification` | [CapacityReservationSpecification](shapes-1.md#capacityreservationspecification) | no |  | The capacity reservation specification for the Auto Scaling group. |
| `InstanceLifecyclePolicy` | [InstanceLifecyclePolicy](shapes-1.md#instancelifecyclepolicy) | no |  | The instance lifecycle policy for the Auto Scaling group. |
| `Operator` | [Operator](shapes-1.md#operator) | no |  | The entity that manages the Auto Scaling group, if applicable. When set, only the designated operator can make changes to the group configuration. |

### DesiredConfiguration

- Kind: structure
- Describes the desired configuration for an instance refresh.<br>If you specify a desired configuration, you must specify either a `LaunchTemplate` or a `MixedInstancesPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | Describes the launch template and the version of the launch template that Amazon EC2 Auto Scaling uses to launch Amazon EC2 instances. For more information about launch templates, see [Launch templates](https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-templates.html) in the Amazon EC2 Auto Scaling User Guide. |
| `MixedInstancesPolicy` | [MixedInstancesPolicy](shapes-2.md#mixedinstancespolicy) | no |  | Use this structure to launch multiple instance types and configure how capacity is distributed across On-Demand, Spot, and supported Capacity Reservation types within a single Auto Scaling group.<br>A mixed instances policy contains information that Amazon EC2 Auto Scaling can use to launch instances, prioritize capacity types, and help optimize your costs. For more information, see [Auto Scaling groups with multiple instance types and purchase options](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html) in the Amazon EC2 Auto Scaling User Guide. |

### InstanceRefresh

- Kind: structure
- Describes an instance refresh for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceRefreshId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance refresh ID. |
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `Status` | [InstanceRefreshStatus](shapes-1.md#instancerefreshstatus) | no |  | The current status for the instance refresh operation:<br>- `Pending` - The request was created, but the instance refresh has not started.<br>- `InProgress` - An instance refresh is in progress.<br>- `Successful` - An instance refresh completed successfully.<br>- `Failed` - An instance refresh failed to complete. You can troubleshoot using the status reason and the scaling activities.<br>- `Cancelling` - An ongoing instance refresh is being cancelled.<br>- `Cancelled` - The instance refresh is cancelled.<br>- `RollbackInProgress` - An instance refresh is being rolled back.<br>- `RollbackFailed` - The rollback failed to complete. You can troubleshoot using the status reason and the scaling activities.<br>- `RollbackSuccessful` - The rollback completed successfully.<br>- `Baking` - Waiting the specified bake time after an instance refresh has finished updating instances. |
| `StatusReason` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The explanation for the specific status assigned to this operation. |
| `StartTime` | timestamp | no |  | The date and time at which the instance refresh began. |
| `EndTime` | timestamp | no |  | The date and time at which the instance refresh ended. |
| `PercentageComplete` | integer | no | range 0..100 | The percentage of the instance refresh that is complete. For each instance replacement, Amazon EC2 Auto Scaling tracks the instance's health status and warm-up time. When the instance's health status changes to healthy and the specified warm-up time passes, the instance is considered updated and is added to the percentage complete.<br>Note:<br>`PercentageComplete` does not include instances that are replaced during a rollback. This value gradually goes back down to zero during a rollback. |
| `InstancesToUpdate` | integer | no | range 0.. | The number of instances remaining to update before the instance refresh is complete.<br>Note:<br>If you roll back the instance refresh, `InstancesToUpdate` shows you the number of instances that were not yet updated by the instance refresh. Therefore, these instances don't need to be replaced as part of the rollback. |
| `ProgressDetails` | [InstanceRefreshProgressDetails](shapes-1.md#instancerefreshprogressdetails) | no |  | Additional progress details for an Auto Scaling group that has a warm pool. |
| `Preferences` | [RefreshPreferences](shapes-1.md#refreshpreferences) | no |  | The preferences for an instance refresh. |
| `DesiredConfiguration` | [DesiredConfiguration](shapes-2.md#desiredconfiguration) | no |  | Describes the desired configuration for the instance refresh. |
| `RollbackDetails` | [RollbackDetails](shapes-1.md#rollbackdetails) | no |  | The rollback details. |
| `Strategy` | [RefreshStrategy](shapes-1.md#refreshstrategy) | no |  | The strategy to use for the instance refresh. This determines how instances in the Auto Scaling group are updated. Default is Rolling.<br>- `Rolling` – Terminates instances and launches replacements in batches<br>- `ReplaceRootVolume` – Updates instances by replacing only the root volume without terminating the instance |

### InstanceRequirements

- Kind: structure
- The attributes for the instance types for a mixed instances policy. Amazon EC2 Auto Scaling uses your specified requirements to identify instance types. Then, it uses your On-Demand and Spot allocation strategies to launch instances from these instance types.<br>When you specify multiple attributes, you get instance types that satisfy all of the specified attributes. If you specify multiple values for an attribute, you get instance types that satisfy any of the specified values.<br>To limit the list of instance types from which Amazon EC2 Auto Scaling can identify matching instance types, you can use one of the following parameters, but not both in the same request:<br>- `AllowedInstanceTypes` - The instance types to include in the list. All other instance types are ignored, even if they match your specified attributes.<br>- `ExcludedInstanceTypes` - The instance types to exclude from the list, even if they match your specified attributes.<br>Note:<br>You must specify `VCpuCount` and `MemoryMiB`. All other attributes are optional. Any unspecified optional attribute is set to its default.<br>For more information, see [Create a mixed instances group using attribute-based instance type selection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-mixed-instances-group-attribute-based-instance-type-selection.html) in the Amazon EC2 Auto Scaling User Guide. For help determining which instance types match your attributes before you apply them to your Auto Scaling group, see [Preview instance types with specified attributes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-attribute-based-instance-type-selection.html#ec2fleet-get-instance-types-from-instance-requirements) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VCpuCount` | [VCpuCountRequest](shapes-1.md#vcpucountrequest) | yes |  | The minimum and maximum number of vCPUs for an instance type. |
| `MemoryMiB` | [MemoryMiBRequest](shapes-1.md#memorymibrequest) | yes |  | The minimum and maximum instance memory size for an instance type, in MiB. |
| `CpuManufacturers` | list<[CpuManufacturer](shapes-1.md#cpumanufacturer)> | no |  | Lists which specific CPU manufacturers to include.<br>- For instance types with Intel CPUs, specify `intel`.<br>- For instance types with AMD CPUs, specify `amd`.<br>- For instance types with Amazon Web Services CPUs, specify `amazon-web-services`.<br>- For instance types with Apple CPUs, specify `apple`.<br>Note:<br>Don't confuse the CPU hardware manufacturer with the CPU hardware architecture. Instances will be launched with a compatible CPU architecture based on the Amazon Machine Image (AMI) that you specify in your launch template.<br>Default: Any manufacturer |
| `MemoryGiBPerVCpu` | [MemoryGiBPerVCpuRequest](shapes-1.md#memorygibpervcpurequest) | no |  | The minimum and maximum amount of memory per vCPU for an instance type, in GiB.<br>Default: No minimum or maximum limits |
| `ExcludedInstanceTypes` | list<string> | no | length 0..400 | The instance types to exclude. You can use strings with one or more wild cards, represented by an asterisk (`*`), to exclude an instance family, type, size, or generation. The following are examples: `m5.8xlarge`, `c5*.*`, `m5a.*`, `r*`, `*3*`.<br>For example, if you specify `c5*`, you are excluding the entire C5 instance family, which includes all C5a and C5n instance types. If you specify `m5a.*`, Amazon EC2 Auto Scaling will exclude all the M5a instance types, but not the M5n instance types.<br>Note:<br>If you specify `ExcludedInstanceTypes`, you can't specify `AllowedInstanceTypes`.<br>Default: No excluded instance types |
| `InstanceGenerations` | list<[InstanceGeneration](shapes-1.md#instancegeneration)> | no |  | Indicates whether current or previous generation instance types are included.<br>- For current generation instance types, specify `current`. The current generation includes EC2 instance types currently recommended for use. This typically includes the latest two to three generations in each instance family. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide.<br>- For previous generation instance types, specify `previous`.<br>Default: Any current or previous generation |
| `SpotMaxPricePercentageOverLowestPrice` | integer | no | range 0.. | [Price protection] The price protection threshold for Spot Instances, as a percentage higher than an identified Spot price. The identified Spot price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified price is from either the lowest priced current generation instance types or, failing that, the lowest priced previous generation instance types that match your attributes. When Amazon EC2 Auto Scaling selects instance types with your attributes, we will exclude instance types whose price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 Auto Scaling interprets as a percentage.<br>If you set `DesiredCapacityType` to `vcpu` or `memory-mib`, the price protection threshold is based on the per-vCPU or per-memory price instead of the per instance price.<br>Note:<br>Only one of `SpotMaxPricePercentageOverLowestPrice` or `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` can be specified. If you don't specify either, Amazon EC2 Auto Scaling will automatically apply optimal price protection to consistently select from a wide range of instance types. To indicate no price protection threshold for Spot Instances, meaning you want to consider all instance types that match your attributes, include one of these parameters and specify a high value, such as `999999`. |
| `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` | integer | no | range 0.. | [Price protection] The price protection threshold for Spot Instances, as a percentage of an identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified price is from either the lowest priced current generation instance types or, failing that, the lowest priced previous generation instance types that match your attributes. When Amazon EC2 Auto Scaling selects instance types with your attributes, we will exclude instance types whose price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 Auto Scaling interprets as a percentage.<br>If you set `DesiredCapacityType` to `vcpu` or `memory-mib`, the price protection threshold is based on the per-vCPU or per-memory price instead of the per instance price.<br>Note:<br>Only one of `SpotMaxPricePercentageOverLowestPrice` or `MaxSpotPriceAsPercentageOfOptimalOnDemandPrice` can be specified. If you don't specify either, Amazon EC2 Auto Scaling will automatically apply optimal price protection to consistently select from a wide range of instance types. To indicate no price protection threshold for Spot Instances, meaning you want to consider all instance types that match your attributes, include one of these parameters and specify a high value, such as `999999`. |
| `OnDemandMaxPricePercentageOverLowestPrice` | integer | no | range 0.. | [Price protection] The price protection threshold for On-Demand Instances, as a percentage higher than an identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified price is from either the lowest priced current generation instance types or, failing that, the lowest priced previous generation instance types that match your attributes. When Amazon EC2 Auto Scaling selects instance types with your attributes, we will exclude instance types whose price exceeds your specified threshold.<br>The parameter accepts an integer, which Amazon EC2 Auto Scaling interprets as a percentage.<br>To turn off price protection, specify a high value, such as `999999`.<br>If you set `DesiredCapacityType` to `vcpu` or `memory-mib`, the price protection threshold is applied based on the per-vCPU or per-memory price instead of the per instance price.<br>Default: `20` |
| `BareMetal` | [BareMetal](shapes-1.md#baremetal) | no |  | Indicates whether bare metal instance types are included, excluded, or required.<br>Default: `excluded` |
| `BurstablePerformance` | [BurstablePerformance](shapes-1.md#burstableperformance) | no |  | Indicates whether burstable performance instance types are included, excluded, or required. For more information, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the Amazon EC2 User Guide.<br>Default: `excluded` |
| `RequireHibernateSupport` | boolean | no |  | Indicates whether instance types must provide On-Demand Instance hibernation support.<br>Default: `false` |
| `NetworkInterfaceCount` | [NetworkInterfaceCountRequest](shapes-1.md#networkinterfacecountrequest) | no |  | The minimum and maximum number of network interfaces for an instance type.<br>Default: No minimum or maximum limits |
| `LocalStorage` | [LocalStorage](shapes-1.md#localstorage) | no |  | Indicates whether instance types with instance store volumes are included, excluded, or required. For more information, see [Amazon EC2 instance store](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html) in the Amazon EC2 User Guide.<br>Default: `included` |
| `LocalStorageTypes` | list<[LocalStorageType](shapes-1.md#localstoragetype)> | no |  | Indicates the type of local storage that is required.<br>- For instance types with hard disk drive (HDD) storage, specify `hdd`.<br>- For instance types with solid state drive (SSD) storage, specify `ssd`.<br>Default: Any local storage type |
| `TotalLocalStorageGB` | [TotalLocalStorageGBRequest](shapes-1.md#totallocalstoragegbrequest) | no |  | The minimum and maximum total local storage size for an instance type, in GB.<br>Default: No minimum or maximum limits |
| `BaselineEbsBandwidthMbps` | [BaselineEbsBandwidthMbpsRequest](shapes-1.md#baselineebsbandwidthmbpsrequest) | no |  | The minimum and maximum baseline bandwidth performance for an instance type, in Mbps. For more information, see [Amazon EBS–optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide.<br>Default: No minimum or maximum limits |
| `AcceleratorTypes` | list<[AcceleratorType](shapes-1.md#acceleratortype)> | no |  | Lists the accelerator types that must be on an instance type.<br>- For instance types with GPU accelerators, specify `gpu`.<br>- For instance types with FPGA accelerators, specify `fpga`.<br>- For instance types with inference accelerators, specify `inference`.<br>Default: Any accelerator type |
| `AcceleratorCount` | [AcceleratorCountRequest](shapes-1.md#acceleratorcountrequest) | no |  | The minimum and maximum number of accelerators (GPUs, FPGAs, or Amazon Web Services Inferentia chips) for an instance type.<br>To exclude accelerator-enabled instance types, set `Max` to `0`.<br>Default: No minimum or maximum limits |
| `AcceleratorManufacturers` | list<[AcceleratorManufacturer](shapes-1.md#acceleratormanufacturer)> | no |  | Indicates whether instance types must have accelerators by specific manufacturers.<br>- For instance types with NVIDIA devices, specify `nvidia`.<br>- For instance types with AMD devices, specify `amd`.<br>- For instance types with Amazon Web Services devices, specify `amazon-web-services`.<br>- For instance types with Xilinx devices, specify `xilinx`.<br>Default: Any manufacturer |
| `AcceleratorNames` | list<[AcceleratorName](shapes-1.md#acceleratorname)> | no |  | Lists the accelerators that must be on an instance type.<br>- For instance types with NVIDIA A100 GPUs, specify `a100`.<br>- For instance types with NVIDIA V100 GPUs, specify `v100`.<br>- For instance types with NVIDIA K80 GPUs, specify `k80`.<br>- For instance types with NVIDIA T4 GPUs, specify `t4`.<br>- For instance types with NVIDIA M60 GPUs, specify `m60`.<br>- For instance types with AMD Radeon Pro V520 GPUs, specify `radeon-pro-v520`.<br>- For instance types with Xilinx VU9P FPGAs, specify `vu9p`.<br>Default: Any accelerator |
| `AcceleratorTotalMemoryMiB` | [AcceleratorTotalMemoryMiBRequest](shapes-1.md#acceleratortotalmemorymibrequest) | no |  | The minimum and maximum total memory size for the accelerators on an instance type, in MiB.<br>Default: No minimum or maximum limits |
| `NetworkBandwidthGbps` | [NetworkBandwidthGbpsRequest](shapes-1.md#networkbandwidthgbpsrequest) | no |  | The minimum and maximum amount of network bandwidth, in gigabits per second (Gbps).<br>Default: No minimum or maximum limits |
| `AllowedInstanceTypes` | list<string> | no | length 0..400 | The instance types to apply your specified attributes against. All other instance types are ignored, even if they match your specified attributes.<br>You can use strings with one or more wild cards, represented by an asterisk (`*`), to allow an instance type, size, or generation. The following are examples: `m5.8xlarge`, `c5*.*`, `m5a.*`, `r*`, `*3*`.<br>For example, if you specify `c5*`, Amazon EC2 Auto Scaling will allow the entire C5 instance family, which includes all C5a and C5n instance types. If you specify `m5a.*`, Amazon EC2 Auto Scaling will allow all the M5a instance types, but not the M5n instance types.<br>Note:<br>If you specify `AllowedInstanceTypes`, you can't specify `ExcludedInstanceTypes`.<br>Default: All instance types |
| `BaselinePerformanceFactors` | [BaselinePerformanceFactorsRequest](shapes-1.md#baselineperformancefactorsrequest) | no |  | The baseline performance factors for the instance requirements. |

### LaunchTemplate

- Kind: structure
- Use this structure to specify the launch templates and instance types (overrides) for a mixed instances policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateSpecification` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | The launch template. |
| `Overrides` | list<[LaunchTemplateOverrides](shapes-2.md#launchtemplateoverrides)> | no |  | Any properties that you specify override the same properties in the launch template. |

### LaunchTemplateOverrides

- Kind: structure
- Use this structure to let Amazon EC2 Auto Scaling do the following when the Auto Scaling group has a mixed instances policy:<br>- Override the instance type that is specified in the launch template.<br>- Use multiple instance types.<br>Specify the instance types that you want, or define your instance requirements instead and let Amazon EC2 Auto Scaling provision the available instance types that meet your requirements. This can provide Amazon EC2 Auto Scaling with a larger selection of instance types to choose from when fulfilling Spot and On-Demand capacities. You can view which instance types are matched before you apply the instance requirements to your Auto Scaling group.<br>After you define your instance requirements, you don't have to keep updating these settings to get new EC2 instance types automatically. Amazon EC2 Auto Scaling uses the instance requirements of the Auto Scaling group to determine whether a new EC2 instance type can be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance type, such as `m3.xlarge`. You must specify an instance type that is supported in your requested Region and Availability Zones. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide.<br>You can specify up to 40 instance types per Auto Scaling group. |
| `WeightedCapacity` | string | no | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | If you provide a list of instance types to use, you can specify the number of capacity units provided by each instance type in terms of virtual CPUs, memory, storage, throughput, or other relative performance characteristic. When a Spot or On-Demand Instance is launched, the capacity units count toward the desired capacity. Amazon EC2 Auto Scaling launches instances until the desired capacity is totally fulfilled, even if this results in an overage. For example, if there are two units remaining to fulfill capacity, and Amazon EC2 Auto Scaling can only launch an instance with a `WeightedCapacity` of five units, the instance is launched, and the desired capacity is exceeded by three units. For more information, see [Configure an Auto Scaling group to use instance weights](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups-instance-weighting.html) in the Amazon EC2 Auto Scaling User Guide. Value must be in the range of 1–999.<br>If you specify a value for `WeightedCapacity` for one instance type, you must specify a value for `WeightedCapacity` for all of them.<br>Important:<br>Every Auto Scaling group has three size parameters (`DesiredCapacity`, `MaxSize`, and `MinSize`). Usually, you set these sizes based on a specific number of instances. However, if you configure a mixed instances policy that defines weights for the instance types, you must specify these sizes with the same units that you use for weighting instances. |
| `LaunchTemplateSpecification` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | Provides a launch template for the specified instance type or set of instance requirements. For example, some instance types might require a launch template with a different AMI. If not provided, Amazon EC2 Auto Scaling uses the launch template that's specified in the `LaunchTemplate` definition. For more information, see [Specifying a different launch template for an instance type](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups-launch-template-overrides.html) in the Amazon EC2 Auto Scaling User Guide.<br>You can specify up to 20 launch templates per Auto Scaling group. The launch templates specified in the overrides and in the `LaunchTemplate` definition count towards this limit. |
| `InstanceRequirements` | [InstanceRequirements](shapes-2.md#instancerequirements) | no |  | The instance requirements. Amazon EC2 Auto Scaling uses your specified requirements to identify instance types. Then, it uses your On-Demand and Spot allocation strategies to launch instances from these instance types.<br>You can specify up to four separate sets of instance requirements per Auto Scaling group. This is useful for provisioning instances from different Amazon Machine Images (AMIs) in the same Auto Scaling group. To do this, create the AMIs and create a new launch template for each AMI. Then, create a compatible set of instance requirements for each launch template.<br>Note:<br>If you specify `InstanceRequirements`, you can't specify `InstanceType`. |
| `ImageId` | string | no | length 5..21; pattern `^ami-[a-z0-9]{1,17}$` | The ID of the Amazon Machine Image (AMI) to use for instances launched with this override. When using Instance Refresh with `ReplaceRootVolume` strategy, this specifies the AMI for root volume replacement operations.<br>For `ReplaceRootVolume` operations:<br>- All overrides in the `MixedInstancesPolicy` must specify an ImageId<br>- The AMI must contain only a single root volume<br>- Root volume replacement doesn't support multi-volume AMIs |

### MixedInstancesPolicy

- Kind: structure
- Use this structure to launch multiple instance types and configure how capacity is distributed across On-Demand, Spot, and supported Capacity Reservation types within a single Auto Scaling group.<br>A mixed instances policy contains information that Amazon EC2 Auto Scaling can use to launch instances, prioritize capacity types, and help optimize your costs. For more information, see [Auto Scaling groups with multiple instance types and purchase options](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html) in the Amazon EC2 Auto Scaling User Guide. To learn how to prioritize multiple capacity types, see [Use Distribution Segments to target multiple capacity types](https://docs.aws.amazon.com/autoscaling/ec2/userguide/use-distribution-segments.html) in the Amazon EC2 Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplate` | [LaunchTemplate](shapes-2.md#launchtemplate) | no |  | One or more launch templates and the instance types (overrides) that are used to launch EC2 instances to fulfill the configured capacities. |
| `InstancesDistribution` | [InstancesDistribution](shapes-1.md#instancesdistribution) | no |  | The instances distribution. |

### WarmPoolConfiguration

- Kind: structure
- Describes a warm pool configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxGroupPreparedCapacity` | integer | no | range -1.. | The maximum number of instances that are allowed to be in the warm pool or in any state except `Terminated` for the Auto Scaling group. |
| `MinSize` | integer | no | range 0.. | The minimum number of instances to maintain in the warm pool. |
| `PoolState` | [WarmPoolState](shapes-2.md#warmpoolstate) | no |  | The instance state to transition to after the lifecycle actions are complete. |
| `Status` | [WarmPoolStatus](shapes-2.md#warmpoolstatus) | no |  | The status of a warm pool that is marked for deletion. |
| `InstanceReusePolicy` | [InstanceReusePolicy](shapes-1.md#instancereusepolicy) | no |  | The instance reuse policy. |

### WarmPoolState

- Kind: enum

| Value | Description |
|---|---|
| `Stopped` |  |
| `Running` |  |
| `Hibernated` |  |

### WarmPoolStatus

- Kind: enum

| Value | Description |
|---|---|
| `PendingDelete` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
