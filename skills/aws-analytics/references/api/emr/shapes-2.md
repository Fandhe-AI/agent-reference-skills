---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/emr/service/2009-03-31/emr-2009-03-31.json
---

# Amazon EMR data types (emr) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `emr`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/emr/service/2009-03-31/emr-2009-03-31.json#L11669-L11679 (shape `StepStateChangeReasonCode`, lines 11669-11679 of the model file, verbatim):

```json
    "com.amazonaws.emr#StepStateChangeReasonCode": {
      "type": "enum",
      "members": {
        "NONE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "NONE"
          }
        }
      }
    },
```

## Options / Props

### AutoScalingPolicy

- Kind: structure
- An automatic scaling policy for a core instance group or task instance group in an Amazon EMR cluster. An automatic scaling policy defines how an instance group dynamically adds and terminates Amazon EC2 instances in response to the value of a CloudWatch metric. See PutAutoScalingPolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Constraints` | [ScalingConstraints](shapes-1.md#scalingconstraints) | yes |  | The upper and lower Amazon EC2 instance limits for an automatic scaling policy. Automatic scaling activity will not cause an instance group to grow above or below these limits. |
| `Rules` | list<[ScalingRule](shapes-2.md#scalingrule)> | yes |  | The scale-in and scale-out rules that comprise the automatic scaling policy. |

### AutoScalingPolicyDescription

- Kind: structure
- An automatic scaling policy for a core instance group or task instance group in an Amazon EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon EC2 instances in response to the value of a CloudWatch metric. See PutAutoScalingPolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [AutoScalingPolicyStatus](shapes-1.md#autoscalingpolicystatus) | no |  | The status of an automatic scaling policy. |
| `Constraints` | [ScalingConstraints](shapes-1.md#scalingconstraints) | no |  | The upper and lower Amazon EC2 instance limits for an automatic scaling policy. Automatic scaling activity will not cause an instance group to grow above or below these limits. |
| `Rules` | list<[ScalingRule](shapes-2.md#scalingrule)> | no |  | The scale-in and scale-out rules that comprise the automatic scaling policy. |

### CloudWatchAlarmDefinition

- Kind: structure
- The definition of a CloudWatch metric alarm, which determines when an automatic scaling activity is triggered. When the defined alarm conditions are satisfied, scaling activity begins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | Determines how the metric specified by `MetricName` is compared to the value specified by `Threshold`. |
| `EvaluationPeriods` | integer | no |  | The number of periods, in five-minute increments, during which the alarm condition must exist before the alarm triggers automatic scaling activity. The default value is `1`. |
| `MetricName` | string | yes |  | The name of the CloudWatch metric that is watched to determine an alarm condition. |
| `Namespace` | string | no |  | The namespace for the CloudWatch metric. The default is `AWS/ElasticMapReduce`. |
| `Period` | integer | yes |  | The period, in seconds, over which the statistic is applied. CloudWatch metrics for Amazon EMR are emitted every five minutes (300 seconds), so if you specify a CloudWatch metric, specify `300`. |
| `Statistic` | [Statistic](shapes-1.md#statistic) | no |  | The statistic to apply to the metric associated with the alarm. The default is `AVERAGE`. |
| `Threshold` | double | yes | range 0.0.. | The value against which the specified statistic is compared. |
| `Unit` | [Unit](shapes-2.md#unit) | no |  | The unit of measure associated with the CloudWatch metric being watched. The value specified for `Unit` must correspond to the units specified in the CloudWatch metric. |
| `Dimensions` | list<[MetricDimension](shapes-1.md#metricdimension)> | no |  | A CloudWatch metric dimension. |

### Cluster

- Kind: structure
- The detailed description of the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..256 | The unique identifier for the cluster. |
| `Name` | string | no |  | The name of the cluster. This parameter can't contain the characters \<, >, $, \|, or ` (backtick). |
| `Status` | [ClusterStatus](shapes-1.md#clusterstatus) | no |  | The current status details about the cluster. |
| `Ec2InstanceAttributes` | [Ec2InstanceAttributes](shapes-1.md#ec2instanceattributes) | no |  | Provides information about the Amazon EC2 instances in a cluster grouped by category. For example, key name, subnet ID, IAM instance profile, and so on. |
| `InstanceCollectionType` | [InstanceCollectionType](shapes-1.md#instancecollectiontype) | no |  | Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.<br>The instance group configuration of the cluster. A value of `INSTANCE_GROUP` indicates a uniform instance group configuration. A value of `INSTANCE_FLEET` indicates an instance fleets configuration. |
| `LogUri` | string | no |  | The path to the Amazon S3 location where logs for this cluster are stored. |
| `LogEncryptionKmsKeyId` | string | no |  | The KMS key used for encrypting log files. This attribute is only available with Amazon EMR 5.30.0 and later, excluding Amazon EMR 6.0.0. |
| `RequestedAmiVersion` | string | no |  | The AMI version requested for this cluster. |
| `RunningAmiVersion` | string | no |  | The AMI version running on this cluster. |
| `ReleaseLabel` | string | no |  | The Amazon EMR release label, which determines the version of open-source application packages installed on the cluster. Release labels are in the form `emr-x.x.x`, where x.x.x is an Amazon EMR release version such as `emr-5.14.0`. For more information about Amazon EMR release versions and included application versions and features, see [https://docs.aws.amazon.com/emr/latest/ReleaseGuide/](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/). The release label applies only to Amazon EMR releases version 4.0 and later. Earlier versions use `AmiVersion`. |
| `AutoTerminate` | boolean | no |  | Specifies whether the cluster should terminate after completing all steps. |
| `TerminationProtected` | boolean | no |  | Indicates whether Amazon EMR will lock the cluster to prevent the Amazon EC2 instances from being terminated by an API call or user intervention, or in the event of a cluster error. |
| `UnhealthyNodeReplacement` | boolean | no |  | Indicates whether Amazon EMR should gracefully replace Amazon EC2 core instances that have degraded within the cluster. |
| `VisibleToAllUsers` | boolean | no |  | Indicates whether the cluster is visible to IAM principals in the Amazon Web Services account associated with the cluster. When `true`, IAM principals in the Amazon Web Services account can perform Amazon EMR cluster actions on the cluster that their IAM policies allow. When `false`, only the IAM principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions, regardless of IAM permissions policies attached to other IAM principals.<br>The default value is `true` if a value is not provided when creating a cluster using the Amazon EMR API RunJobFlow command, the CLI [create-cluster](https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html) command, or the Amazon Web Services Management Console. |
| `Applications` | list<[Application](shapes-1.md#application)> | no |  | The applications installed on this cluster. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags associated with a cluster. |
| `ServiceRole` | string | no |  | The IAM role that Amazon EMR assumes in order to access Amazon Web Services resources on your behalf. |
| `NormalizedInstanceHours` | integer | no |  | An approximation of the cost of the cluster, represented in m1.small/hours. This value is incremented one time for every hour an m1.small instance runs. Larger instances are weighted more, so an Amazon EC2 instance that is roughly four times more expensive would result in the normalized instance hours being incremented by four. This result is only an approximation and does not reflect the actual billing rate. |
| `MasterPublicDnsName` | string | no |  | The DNS name of the master node. If the cluster is on a private subnet, this is the private DNS name. On a public subnet, this is the public DNS name. |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | Applies only to Amazon EMR releases 4.x and later. The list of configurations that are supplied to the Amazon EMR cluster. |
| `SecurityConfiguration` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the security configuration applied to the cluster. |
| `AutoScalingRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An IAM role for automatic scaling policies. The default role is `EMR_AutoScaling_DefaultRole`. The IAM role provides permissions that the automatic scaling feature requires to launch and terminate Amazon EC2 instances in an instance group. |
| `ScaleDownBehavior` | [ScaleDownBehavior](shapes-1.md#scaledownbehavior) | no |  | The way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an instance group is resized. `TERMINATE_AT_INSTANCE_HOUR` indicates that Amazon EMR terminates nodes at the instance-hour boundary, regardless of when the request to terminate the instance was submitted. This option is only available with Amazon EMR 5.1.0 and later and is the default for clusters created using that version. `TERMINATE_AT_TASK_COMPLETION` indicates that Amazon EMR adds nodes to a deny list and drains tasks from nodes before terminating the Amazon EC2 instances, regardless of the instance-hour boundary. With either behavior, Amazon EMR removes the least active nodes first and blocks instance termination if it could lead to HDFS corruption. `TERMINATE_AT_TASK_COMPLETION` is available only in Amazon EMR releases 4.1.0 and later, and is the default for versions of Amazon EMR earlier than 5.1.0. |
| `CustomAmiId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Available only in Amazon EMR releases 5.7.0 and later. The ID of a custom Amazon EBS-backed Linux AMI if the cluster uses a custom AMI. |
| `EbsRootVolumeSize` | integer | no |  | The size, in GiB, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2 instance. Available in Amazon EMR releases 4.x and later. |
| `RepoUpgradeOnBoot` | [RepoUpgradeOnBoot](shapes-1.md#repoupgradeonboot) | no |  | Applies only when `CustomAmiID` is used. Specifies the type of updates that the Amazon Linux AMI package repositories apply when an instance boots using the AMI. |
| `KerberosAttributes` | [KerberosAttributes](shapes-1.md#kerberosattributes) | no |  | Attributes for Kerberos configuration when Kerberos authentication is enabled using a security configuration. For more information see [Use Kerberos Authentication](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-kerberos.html) in the Amazon EMR Management Guide. |
| `ClusterArn` | string | no | length 20..2048 | The Amazon Resource Name of the cluster. |
| `OutpostArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the Outpost where the cluster is launched. |
| `StepConcurrencyLevel` | integer | no |  | Specifies the number of steps that can be executed concurrently. |
| `PlacementGroups` | list<[PlacementGroupConfig](shapes-1.md#placementgroupconfig)> | no |  | Placement group configured for an Amazon EMR cluster. |
| `OSReleaseLabel` | string | no |  | The Amazon Linux release specified in a cluster launch RunJobFlow request. If no Amazon Linux release was specified, the default Amazon Linux release is shown in the response. |
| `EbsRootVolumeIops` | integer | no |  | The IOPS, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2 instance. Available in Amazon EMR releases 6.15.0 and later. |
| `EbsRootVolumeThroughput` | integer | no |  | The throughput, in MiB/s, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2 instance. Available in Amazon EMR releases 6.15.0 and later. |
| `ExtendedSupport` | boolean | no |  | Reserved. |
| `MonitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | Contains Cloudwatch log configuration metadata and settings. |
| `SessionEnabled` | boolean | no |  | Indicates whether Spark Connect sessions are enabled on the cluster. |

### Credentials

- Kind: union
- The credentials that you can use to connect to cluster endpoints. Credentials consist of a username and a password.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsernamePassword` | [UsernamePassword](shapes-2.md#usernamepassword) | no | sensitive | The username and password that you use to connect to cluster endpoints. |

### EbsBlockDevice

- Kind: structure
- Configuration of requested EBS block device associated with the instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeSpecification` | [VolumeSpecification](shapes-2.md#volumespecification) | no |  | EBS volume specifications such as volume type, IOPS, size (GiB) and throughput (MiB/s) that are requested for the EBS volume attached to an Amazon EC2 instance in the cluster. |
| `Device` | string | no |  | The device name that is exposed to the instance, such as /dev/sdh. |

### EbsBlockDeviceConfig

- Kind: structure
- Configuration of requested EBS block device associated with the instance group with count of volumes that are associated to every instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeSpecification` | [VolumeSpecification](shapes-2.md#volumespecification) | yes |  | EBS volume specifications such as volume type, IOPS, size (GiB) and throughput (MiB/s) that are requested for the EBS volume attached to an Amazon EC2 instance in the cluster. |
| `VolumesPerInstance` | integer | no |  | Number of EBS volumes with a specific volume configuration that are associated with every instance in the instance group |

### EbsConfiguration

- Kind: structure
- The Amazon EBS configuration of a cluster instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsBlockDeviceConfigs` | list<[EbsBlockDeviceConfig](shapes-2.md#ebsblockdeviceconfig)> | no |  | An array of Amazon EBS volume specifications attached to a cluster instance. |
| `EbsOptimized` | boolean | no |  | Indicates whether an Amazon EBS volume is EBS-optimized. The default is false. You should explicitly set this value to true to enable the Amazon EBS-optimized setting for an EC2 instance. |

### InstanceFleet

- Kind: structure
- Describes an instance fleet, which is a group of Amazon EC2 instances that host a particular node type (master, core, or task) in an Amazon EMR cluster. Instance fleets can consist of a mix of instance types and On-Demand and Spot Instances, which are provisioned to meet a defined target capacity.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..256 | The unique identifier of the instance fleet. |
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A friendly name for the instance fleet. |
| `Status` | [InstanceFleetStatus](shapes-1.md#instancefleetstatus) | no |  | The current status of the instance fleet. |
| `InstanceFleetType` | [InstanceFleetType](shapes-1.md#instancefleettype) | no |  | The node type that the instance fleet hosts. Valid values are MASTER, CORE, or TASK. |
| `TargetOnDemandCapacity` | integer | no | range 0.. | The target capacity of On-Demand units for the instance fleet, which determines how many On-Demand Instances to provision. When the instance fleet launches, Amazon EMR tries to provision On-Demand Instances as specified by InstanceTypeConfig. Each instance configuration has a specified `WeightedCapacity`. When an On-Demand Instance is provisioned, the `WeightedCapacity` units count toward the target capacity. Amazon EMR provisions instances until the target capacity is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill capacity, and Amazon EMR can only provision an instance with a `WeightedCapacity` of 5 units, the instance is provisioned, and the target capacity is exceeded by 3 units. You can use InstanceFleet$ProvisionedOnDemandCapacity to determine the Spot capacity units that have been provisioned for the instance fleet.<br>Note:<br>If not specified or set to 0, only Spot Instances are provisioned for the instance fleet using `TargetSpotCapacity`. At least one of `TargetSpotCapacity` and `TargetOnDemandCapacity` should be greater than 0. For a master instance fleet, only one of `TargetSpotCapacity` and `TargetOnDemandCapacity` can be specified, and its value must be 1. |
| `TargetSpotCapacity` | integer | no | range 0.. | The target capacity of Spot units for the instance fleet, which determines how many Spot Instances to provision. When the instance fleet launches, Amazon EMR tries to provision Spot Instances as specified by InstanceTypeConfig. Each instance configuration has a specified `WeightedCapacity`. When a Spot instance is provisioned, the `WeightedCapacity` units count toward the target capacity. Amazon EMR provisions instances until the target capacity is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill capacity, and Amazon EMR can only provision an instance with a `WeightedCapacity` of 5 units, the instance is provisioned, and the target capacity is exceeded by 3 units. You can use InstanceFleet$ProvisionedSpotCapacity to determine the Spot capacity units that have been provisioned for the instance fleet.<br>Note:<br>If not specified or set to 0, only On-Demand Instances are provisioned for the instance fleet. At least one of `TargetSpotCapacity` and `TargetOnDemandCapacity` should be greater than 0. For a master instance fleet, only one of `TargetSpotCapacity` and `TargetOnDemandCapacity` can be specified, and its value must be 1. |
| `ProvisionedOnDemandCapacity` | integer | no | range 0.. | The number of On-Demand units that have been provisioned for the instance fleet to fulfill `TargetOnDemandCapacity`. This provisioned capacity might be less than or greater than `TargetOnDemandCapacity`. |
| `ProvisionedSpotCapacity` | integer | no | range 0.. | The number of Spot units that have been provisioned for this instance fleet to fulfill `TargetSpotCapacity`. This provisioned capacity might be less than or greater than `TargetSpotCapacity`. |
| `InstanceTypeSpecifications` | list<[InstanceTypeSpecification](shapes-2.md#instancetypespecification)> | no |  | An array of specifications for the instance types that comprise an instance fleet. |
| `LaunchSpecifications` | [InstanceFleetProvisioningSpecifications](shapes-1.md#instancefleetprovisioningspecifications) | no |  | Describes the launch specification for an instance fleet. |
| `ResizeSpecifications` | [InstanceFleetResizingSpecifications](shapes-1.md#instancefleetresizingspecifications) | no |  | The resize specification for the instance fleet. |
| `Context` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Reserved. |

### InstanceFleetConfig

- Kind: structure
- The configuration that defines an instance fleet.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The friendly name of the instance fleet. |
| `InstanceFleetType` | [InstanceFleetType](shapes-1.md#instancefleettype) | yes |  | The node type that the instance fleet hosts. Valid values are MASTER, CORE, and TASK. |
| `TargetOnDemandCapacity` | integer | no | range 0.. | The target capacity of On-Demand units for the instance fleet, which determines how many On-Demand Instances to provision. When the instance fleet launches, Amazon EMR tries to provision On-Demand Instances as specified by InstanceTypeConfig. Each instance configuration has a specified `WeightedCapacity`. When an On-Demand Instance is provisioned, the `WeightedCapacity` units count toward the target capacity. Amazon EMR provisions instances until the target capacity is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill capacity, and Amazon EMR can only provision an instance with a `WeightedCapacity` of 5 units, the instance is provisioned, and the target capacity is exceeded by 3 units.<br>Note:<br>If not specified or set to 0, only Spot Instances are provisioned for the instance fleet using `TargetSpotCapacity`. At least one of `TargetSpotCapacity` and `TargetOnDemandCapacity` should be greater than 0. For a master instance fleet, only one of `TargetSpotCapacity` and `TargetOnDemandCapacity` can be specified, and its value must be 1. |
| `TargetSpotCapacity` | integer | no | range 0.. | The target capacity of Spot units for the instance fleet, which determines how many Spot Instances to provision. When the instance fleet launches, Amazon EMR tries to provision Spot Instances as specified by InstanceTypeConfig. Each instance configuration has a specified `WeightedCapacity`. When a Spot Instance is provisioned, the `WeightedCapacity` units count toward the target capacity. Amazon EMR provisions instances until the target capacity is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill capacity, and Amazon EMR can only provision an instance with a `WeightedCapacity` of 5 units, the instance is provisioned, and the target capacity is exceeded by 3 units.<br>Note:<br>If not specified or set to 0, only On-Demand Instances are provisioned for the instance fleet. At least one of `TargetSpotCapacity` and `TargetOnDemandCapacity` should be greater than 0. For a master instance fleet, only one of `TargetSpotCapacity` and `TargetOnDemandCapacity` can be specified, and its value must be 1. |
| `InstanceTypeConfigs` | list<[InstanceTypeConfig](shapes-2.md#instancetypeconfig)> | no |  | The instance type configurations that define the Amazon EC2 instances in the instance fleet. |
| `LaunchSpecifications` | [InstanceFleetProvisioningSpecifications](shapes-1.md#instancefleetprovisioningspecifications) | no |  | The launch specification for the instance fleet. |
| `ResizeSpecifications` | [InstanceFleetResizingSpecifications](shapes-1.md#instancefleetresizingspecifications) | no |  | The resize specification for the instance fleet. |
| `Context` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Reserved. |

### InstanceFleetModifyConfig

- Kind: structure
- Configuration parameters for an instance fleet modification request.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceFleetId` | string | yes | length 0..256 | A unique identifier for the instance fleet. |
| `TargetOnDemandCapacity` | integer | no | range 0.. | The target capacity of On-Demand units for the instance fleet. For more information see InstanceFleetConfig$TargetOnDemandCapacity. |
| `TargetSpotCapacity` | integer | no | range 0.. | The target capacity of Spot units for the instance fleet. For more information, see InstanceFleetConfig$TargetSpotCapacity. |
| `ResizeSpecifications` | [InstanceFleetResizingSpecifications](shapes-1.md#instancefleetresizingspecifications) | no |  | The resize specification for the instance fleet. |
| `InstanceTypeConfigs` | list<[InstanceTypeConfig](shapes-2.md#instancetypeconfig)> | no |  | An array of InstanceTypeConfig objects that specify how Amazon EMR provisions Amazon EC2 instances when it fulfills On-Demand and Spot capacities. For more information, see [InstanceTypeConfig](https://docs.aws.amazon.com/emr/latest/APIReference/API_InstanceTypeConfig.html). |
| `Context` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Reserved. |

### InstanceGroup

- Kind: structure
- This entity represents an instance group, which is a group of instances that have common purpose. For example, CORE instance group is used for HDFS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..256 | The identifier of the instance group. |
| `Name` | string | no |  | The name of the instance group. |
| `Market` | [MarketType](shapes-1.md#markettype) | no |  | The marketplace to provision instances for this group. Valid values are ON_DEMAND or SPOT. |
| `InstanceGroupType` | [InstanceGroupType](shapes-1.md#instancegrouptype) | no |  | The type of the instance group. Valid values are MASTER, CORE or TASK. |
| `BidPrice` | string | no |  | The bid price for each Amazon EC2 Spot Instance type as defined by `InstanceType`. Expressed in USD. If neither `BidPrice` nor `BidPriceAsPercentageOfOnDemandPrice` is provided, `BidPriceAsPercentageOfOnDemandPrice` defaults to 100%. |
| `InstanceType` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 instance type for all instances in the instance group. |
| `RequestedInstanceCount` | integer | no |  | The target number of instances for the instance group. |
| `RunningInstanceCount` | integer | no |  | The number of instances currently running in this instance group. |
| `Status` | [InstanceGroupStatus](shapes-1.md#instancegroupstatus) | no |  | The current status of the instance group. |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | Note:<br>Amazon EMR releases 4.x or later.<br>The list of configurations supplied for an Amazon EMR cluster instance group. You can specify a separate configuration for each instance group (master, core, and task). |
| `ConfigurationsVersion` | long | no |  | The version number of the requested configuration specification for this instance group. |
| `LastSuccessfullyAppliedConfigurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | A list of configurations that were successfully applied for an instance group last time. |
| `LastSuccessfullyAppliedConfigurationsVersion` | long | no |  | The version number of a configuration specification that was successfully applied for an instance group last time. |
| `EbsBlockDevices` | list<[EbsBlockDevice](shapes-2.md#ebsblockdevice)> | no |  | The EBS block devices that are mapped to this instance group. |
| `EbsOptimized` | boolean | no |  | If the instance group is EBS-optimized. An Amazon EBS-optimized instance uses an optimized configuration stack and provides additional, dedicated capacity for Amazon EBS I/O. |
| `ShrinkPolicy` | [ShrinkPolicy](shapes-1.md#shrinkpolicy) | no |  | Policy for customizing shrink operations. |
| `AutoScalingPolicy` | [AutoScalingPolicyDescription](shapes-2.md#autoscalingpolicydescription) | no |  | An automatic scaling policy for a core instance group or task instance group in an Amazon EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon EC2 instances in response to the value of a CloudWatch metric. See PutAutoScalingPolicy. |
| `CustomAmiId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The custom AMI ID to use for the provisioned instance group. |

### InstanceGroupConfig

- Kind: structure
- Configuration defining a new instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Friendly name given to the instance group. |
| `Market` | [MarketType](shapes-1.md#markettype) | no |  | Market type of the Amazon EC2 instances used to create a cluster node. |
| `InstanceRole` | [InstanceRoleType](shapes-1.md#instanceroletype) | yes |  | The role of the instance group in the cluster. |
| `BidPrice` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The bid price for each Amazon EC2 Spot Instance type as defined by `InstanceType`. Expressed in USD. If neither `BidPrice` nor `BidPriceAsPercentageOfOnDemandPrice` is provided, `BidPriceAsPercentageOfOnDemandPrice` defaults to 100%. |
| `InstanceType` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 instance type for all instances in the instance group. |
| `InstanceCount` | integer | yes |  | Target number of instances for the instance group. |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | Note:<br>Amazon EMR releases 4.x or later.<br>The list of configurations supplied for an Amazon EMR cluster instance group. You can specify a separate configuration for each instance group (master, core, and task). |
| `EbsConfiguration` | [EbsConfiguration](shapes-2.md#ebsconfiguration) | no |  | EBS configurations that will be attached to each Amazon EC2 instance in the instance group. |
| `AutoScalingPolicy` | [AutoScalingPolicy](shapes-2.md#autoscalingpolicy) | no |  | An automatic scaling policy for a core instance group or task instance group in an Amazon EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon EC2 instances in response to the value of a CloudWatch metric. See PutAutoScalingPolicy. |
| `CustomAmiId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The custom AMI ID to use for the provisioned instance group. |

### InstanceTypeConfig

- Kind: structure
- An instance type configuration for each instance type in an instance fleet, which determines the Amazon EC2 instances Amazon EMR attempts to provision to fulfill On-Demand and Spot target capacities. When you use an allocation strategy, you can include a maximum of 30 instance type configurations for a fleet. For more information about how to use an allocation strategy, see [Configure Instance Fleets](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-instance-fleet.html). Without an allocation strategy, you may specify a maximum of five instance type configurations for a fleet.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An Amazon EC2 instance type, such as `m3.xlarge`. |
| `WeightedCapacity` | integer | no | range 0.. | The number of units that a provisioned instance of this type provides toward fulfilling the target capacities defined in InstanceFleetConfig. This value is 1 for a master instance fleet, and must be 1 or greater for core and task instance fleets. Defaults to 1 if not specified. |
| `BidPrice` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The bid price for each Amazon EC2 Spot Instance type as defined by `InstanceType`. Expressed in USD. If neither `BidPrice` nor `BidPriceAsPercentageOfOnDemandPrice` is provided, `BidPriceAsPercentageOfOnDemandPrice` defaults to 100%. |
| `BidPriceAsPercentageOfOnDemandPrice` | double | no | range 0.0.. | The bid price, as a percentage of On-Demand price, for each Amazon EC2 Spot Instance as defined by `InstanceType`. Expressed as a number (for example, 20 specifies 20%). If neither `BidPrice` nor `BidPriceAsPercentageOfOnDemandPrice` is provided, `BidPriceAsPercentageOfOnDemandPrice` defaults to 100%. |
| `EbsConfiguration` | [EbsConfiguration](shapes-2.md#ebsconfiguration) | no |  | The configuration of Amazon Elastic Block Store (Amazon EBS) attached to each instance as defined by `InstanceType`. |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | A configuration classification that applies when provisioning cluster instances, which can include configurations for applications and software that run on the cluster. |
| `CustomAmiId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The custom AMI ID to use for the instance type. |
| `Priority` | double | no | range 0.0.. | The priority at which Amazon EMR launches the Amazon EC2 instances with this instance type. Priority starts at 0, which is the highest priority. Amazon EMR considers the highest priority first. |

### InstanceTypeSpecification

- Kind: structure
- The configuration specification for each instance type in an instance fleet.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 instance type, for example `m3.xlarge`. |
| `WeightedCapacity` | integer | no | range 0.. | The number of units that a provisioned instance of this type provides toward fulfilling the target capacities defined in InstanceFleetConfig. Capacity values represent performance characteristics such as vCPUs, memory, or I/O. If not specified, the default value is 1. |
| `BidPrice` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The bid price for each Amazon EC2 Spot Instance type as defined by `InstanceType`. Expressed in USD. If neither `BidPrice` nor `BidPriceAsPercentageOfOnDemandPrice` is provided, `BidPriceAsPercentageOfOnDemandPrice` defaults to 100%. |
| `BidPriceAsPercentageOfOnDemandPrice` | double | no | range 0.0.. | The bid price, as a percentage of On-Demand price, for each Amazon EC2 Spot Instance as defined by `InstanceType`. Expressed as a number (for example, 20 specifies 20%). |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | A configuration classification that applies when provisioning cluster instances, which can include configurations for applications and software bundled with Amazon EMR. |
| `EbsBlockDevices` | list<[EbsBlockDevice](shapes-2.md#ebsblockdevice)> | no |  | The configuration of Amazon Elastic Block Store (Amazon EBS) attached to each instance as defined by `InstanceType`. |
| `EbsOptimized` | boolean | no |  | Evaluates to `TRUE` when the specified `InstanceType` is EBS-optimized. |
| `CustomAmiId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The custom AMI ID to use for the instance type. |
| `Priority` | double | no | range 0.0.. | The priority at which Amazon EMR launches the Amazon EC2 instances with this instance type. Priority starts at 0, which is the highest priority. Amazon EMR considers the highest priority first. |

### JobFlowDetail

- Kind: structure
- A description of a cluster (job flow).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobFlowId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The job flow identifier. |
| `Name` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the job flow. |
| `LogUri` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The location in Amazon S3 where log files for the job are stored. |
| `LogEncryptionKmsKeyId` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The KMS key used for encrypting log files. This attribute is only available with Amazon EMR 5.30.0 and later, excluding 6.0.0. |
| `AmiVersion` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Applies only to Amazon EMR AMI versions 3.x and 2.x. For Amazon EMR releases 4.0 and later, `ReleaseLabel` is used. To specify a custom AMI, use `CustomAmiID`. |
| `ExecutionStatusDetail` | [JobFlowExecutionStatusDetail](shapes-1.md#jobflowexecutionstatusdetail) | yes |  | Describes the execution status of the job flow. |
| `Instances` | [JobFlowInstancesDetail](shapes-1.md#jobflowinstancesdetail) | yes |  | Describes the Amazon EC2 instances of the job flow. |
| `Steps` | list<[StepDetail](shapes-2.md#stepdetail)> | no |  | A list of steps run by the job flow. |
| `BootstrapActions` | list<[BootstrapActionDetail](shapes-1.md#bootstrapactiondetail)> | no |  | A list of the bootstrap actions run by the job flow. |
| `SupportedProducts` | list<string> | no |  | A list of strings set by third-party software when the job flow is launched. If you are not using third-party software to manage the job flow, this value is empty. |
| `VisibleToAllUsers` | boolean | no |  | Indicates whether the cluster is visible to IAM principals in the Amazon Web Services account associated with the cluster. When `true`, IAM principals in the Amazon Web Services account can perform Amazon EMR cluster actions that their IAM policies allow. When `false`, only the IAM principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions, regardless of IAM permissions policies attached to other IAM principals.<br>The default value is `true` if a value is not provided when creating a cluster using the Amazon EMR API RunJobFlow command, the CLI [create-cluster](https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html) command, or the Amazon Web Services Management Console. |
| `JobFlowRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The IAM role that was specified when the job flow was launched. The Amazon EC2 instances of the job flow assume this role. |
| `ServiceRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The IAM role that is assumed by the Amazon EMR service to access Amazon Web Services resources on your behalf. |
| `AutoScalingRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An IAM role for automatic scaling policies. The default role is `EMR_AutoScaling_DefaultRole`. The IAM role provides a way for the automatic scaling feature to get the required permissions it needs to launch and terminate Amazon EC2 instances in an instance group. |
| `ScaleDownBehavior` | [ScaleDownBehavior](shapes-1.md#scaledownbehavior) | no |  | The way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an instance group is resized. `TERMINATE_AT_INSTANCE_HOUR` indicates that Amazon EMR terminates nodes at the instance-hour boundary, regardless of when the request to terminate the instance was submitted. This option is only available with Amazon EMR 5.1.0 and later and is the default for clusters created using that version. `TERMINATE_AT_TASK_COMPLETION` indicates that Amazon EMR adds nodes to a deny list and drains tasks from nodes before terminating the Amazon EC2 instances, regardless of the instance-hour boundary. With either behavior, Amazon EMR removes the least active nodes first and blocks instance termination if it could lead to HDFS corruption. `TERMINATE_AT_TASK_COMPLETION` available only in Amazon EMR releases 4.1.0 and later, and is the default for releases of Amazon EMR earlier than 5.1.0. |

### JobFlowInstancesConfig

- Kind: structure
- A description of the Amazon EC2 instance on which the cluster (job flow) runs. A valid JobFlowInstancesConfig must contain either InstanceGroups or InstanceFleets. They cannot be used together. You may also have MasterInstanceType, SlaveInstanceType, and InstanceCount (all three must be present), but we don't recommend this configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MasterInstanceType` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 instance type of the master node. |
| `SlaveInstanceType` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 instance type of the core and task nodes. |
| `InstanceCount` | integer | no |  | The number of Amazon EC2 instances in the cluster. |
| `InstanceGroups` | list<[InstanceGroupConfig](shapes-2.md#instancegroupconfig)> | no |  | Configuration for the instance groups in a cluster. |
| `InstanceFleets` | list<[InstanceFleetConfig](shapes-2.md#instancefleetconfig)> | no |  | Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.<br>Describes the Amazon EC2 instances and instance configurations for clusters that use the instance fleet configuration. |
| `Ec2KeyName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Amazon EC2 key pair that can be used to connect to the master node using SSH as the user called "hadoop." |
| `Placement` | [PlacementType](shapes-1.md#placementtype) | no |  | The Availability Zone in which the cluster runs. |
| `KeepJobFlowAliveWhenNoSteps` | boolean | no |  | Specifies whether the cluster should remain available after completing all steps. Defaults to `false`. For more information about configuring cluster termination, see [Control Cluster Termination](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-termination.html) in the EMR Management Guide. |
| `TerminationProtected` | boolean | no |  | Specifies whether to lock the cluster to prevent the Amazon EC2 instances from being terminated by API call, user intervention, or in the event of a job-flow error. |
| `UnhealthyNodeReplacement` | boolean | no |  | Indicates whether Amazon EMR should gracefully replace core nodes that have degraded within the cluster. |
| `HadoopVersion` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Applies only to Amazon EMR release versions earlier than 4.0. The Hadoop version for the cluster. Valid inputs are "0.18" (no longer maintained), "0.20" (no longer maintained), "0.20.205" (no longer maintained), "1.0.3", "2.2.0", or "2.4.0". If you do not set this value, the default of 0.18 is used, unless the `AmiVersion` parameter is set in the RunJobFlow call, in which case the default version of Hadoop for that AMI version is used. |
| `Ec2SubnetId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Applies to clusters that use the uniform instance group configuration. To launch the cluster in Amazon Virtual Private Cloud (Amazon VPC), set this parameter to the identifier of the Amazon VPC subnet where you want the cluster to launch. If you do not specify this value and your account supports EC2-Classic, the cluster launches in EC2-Classic. |
| `Ec2SubnetIds` | list<string> | no |  | Applies to clusters that use the instance fleet configuration. When multiple Amazon EC2 subnet IDs are specified, Amazon EMR evaluates them and launches instances in the optimal subnet.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions. |
| `EmrManagedMasterSecurityGroup` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the Amazon EC2 security group for the master node. If you specify `EmrManagedMasterSecurityGroup`, you must also specify `EmrManagedSlaveSecurityGroup`. |
| `EmrManagedSlaveSecurityGroup` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the Amazon EC2 security group for the core and task nodes. If you specify `EmrManagedSlaveSecurityGroup`, you must also specify `EmrManagedMasterSecurityGroup`. |
| `ServiceAccessSecurityGroup` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the Amazon EC2 security group for the Amazon EMR service to access clusters in VPC private subnets. |
| `AdditionalMasterSecurityGroups` | list<string> | no |  | A list of additional Amazon EC2 security group IDs for the master node. |
| `AdditionalSlaveSecurityGroups` | list<string> | no |  | A list of additional Amazon EC2 security group IDs for the core and task nodes. |

### NotebookExecution

- Kind: structure
- A notebook execution. An execution is a specific instance that an Amazon EMR Notebook is run using the `StartNotebookExecution` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookExecutionId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of a notebook execution. |
| `EditorId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the Amazon EMR Notebook that is used for the notebook execution. |
| `ExecutionEngine` | [ExecutionEngineConfig](shapes-1.md#executionengineconfig) | no |  | The execution engine, such as an Amazon EMR cluster, used to run the Amazon EMR notebook and perform the notebook execution. |
| `NotebookExecutionName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A name for the notebook execution. |
| `NotebookParams` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Input parameters in JSON format passed to the Amazon EMR Notebook at runtime for execution. |
| `Status` | [NotebookExecutionStatus](shapes-1.md#notebookexecutionstatus) | no |  | The status of the notebook execution.<br>- `START_PENDING` indicates that the cluster has received the execution request but execution has not begun.<br>- `STARTING` indicates that the execution is starting on the cluster.<br>- `RUNNING` indicates that the execution is being processed by the cluster.<br>- `FINISHING` indicates that execution processing is in the final stages.<br>- `FINISHED` indicates that the execution has completed without error.<br>- `FAILING` indicates that the execution is failing and will not finish successfully.<br>- `FAILED` indicates that the execution failed.<br>- `STOP_PENDING` indicates that the cluster has received a `StopNotebookExecution` request and the stop is pending.<br>- `STOPPING` indicates that the cluster is in the process of stopping the execution as a result of a `StopNotebookExecution` request.<br>- `STOPPED` indicates that the execution stopped because of a `StopNotebookExecution` request. |
| `StartTime` | timestamp | no |  | The timestamp when notebook execution started. |
| `EndTime` | timestamp | no |  | The timestamp when notebook execution ended. |
| `Arn` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the notebook execution. |
| `OutputNotebookURI` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The location of the notebook execution's output file in Amazon S3. |
| `LastStateChangeReason` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The reason for the latest status change of the notebook execution. |
| `NotebookInstanceSecurityGroupId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the Amazon EC2 security group associated with the Amazon EMR Notebook instance. For more information see [Specifying Amazon EC2 Security Groups for Amazon EMR Notebooks](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-managed-notebooks-security-groups.html) in the Amazon EMR Management Guide. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags associated with a notebook execution. Tags are user-defined key-value pairs that consist of a required key string with a maximum of 128 characters and an optional value string with a maximum of 256 characters. |
| `NotebookS3Location` | [NotebookS3LocationForOutput](shapes-1.md#notebooks3locationforoutput) | no |  | The Amazon S3 location that stores the notebook execution input. |
| `OutputNotebookS3Location` | [OutputNotebookS3LocationForOutput](shapes-1.md#outputnotebooks3locationforoutput) | no |  | The Amazon S3 location for the notebook execution output. |
| `OutputNotebookFormat` | [OutputNotebookFormat](shapes-1.md#outputnotebookformat) | no |  | The output format for the notebook execution. |
| `EnvironmentVariables` | map<string, string> | no |  | The environment variables associated with the notebook execution. |

### PersistentAppUI

- Kind: structure
- Holds persistent application user interface information. Applications installed on the Amazon EMR cluster publish user interfaces as web sites to monitor cluster activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PersistentAppUIId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier for the persistent application user interface object. |
| `PersistentAppUITypeList` | list<[PersistentAppUIType](shapes-1.md#persistentappuitype)> | no |  | The type list for the persistent application user interface object. Valid values include SHS, YTS, or TEZ. |
| `PersistentAppUIStatus` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The status for the persistent application user interface object. |
| `AuthorId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The author ID for the persistent application user interface object. |
| `CreationTime` | timestamp | no |  | The creation date and time for the persistent application user interface object. |
| `LastModifiedTime` | timestamp | no |  | The date and time the persistent application user interface object was last changed. |
| `LastStateChangeReason` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The reason the persistent application user interface object was last changed. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A collection of tags for the persistent application user interface object. |

### ScalingRule

- Kind: structure
- A scale-in or scale-out rule that defines scaling activity, including the CloudWatch metric alarm that triggers activity, how Amazon EC2 instances are added or removed, and the periodicity of adjustments. The automatic scaling policy for an instance group can comprise one or more automatic scaling rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name used to identify an automatic scaling rule. Rule names must be unique within a scaling policy. |
| `Description` | string | no |  | A friendly, more verbose description of the automatic scaling rule. |
| `Action` | [ScalingAction](shapes-1.md#scalingaction) | yes |  | The conditions that trigger an automatic scaling activity. |
| `Trigger` | [ScalingTrigger](shapes-2.md#scalingtrigger) | yes |  | The CloudWatch alarm definition that determines when automatic scaling activity is triggered. |

### ScalingTrigger

- Kind: structure
- The conditions that trigger an automatic scaling activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchAlarmDefinition` | [CloudWatchAlarmDefinition](shapes-2.md#cloudwatchalarmdefinition) | yes |  | The definition of a CloudWatch metric alarm. When the defined alarm conditions are met along with other trigger parameters, scaling activity begins. |

### Session

- Kind: structure
- Detailed information about a Spark Connect session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..256 | The ID of the session. |
| `ClusterId` | string | yes | length 0..256 | The ID of the cluster that the session belongs to. |
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the session, if one was provided at creation time. |
| `Arn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the session. |
| `State` | [SessionState](shapes-1.md#sessionstate) | yes |  | The current state of the session. Valid values are `SUBMITTED`, `STARTING`, `STARTED`, `IDLE`, `BUSY`, `TERMINATING`, `TERMINATED`, and `FAILED`. |
| `StateChangeReason` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A human-readable message describing the most recent state change. |
| `ReleaseLabel` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EMR release label of the cluster that the session is running on. |
| `ExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN for the session. Amazon EMR uses this role to access Amazon Web Services resources on your behalf during session execution. |
| `AccountId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Web Services account ID that owns the session. |
| `CreatedAt` | timestamp | no |  | The date and time that the session was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the session was last updated. |
| `StartedAt` | timestamp | no |  | The date and time that the session entered the `STARTED` state. |
| `EndedAt` | timestamp | no |  | The date and time that the session was terminated or failed. |
| `IdleSince` | timestamp | no |  | The date and time that the session last entered the `IDLE` state. |
| `EngineConfigurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | The configuration overrides for the session. Only runtime configuration overrides are supported. |
| `MonitoringConfiguration` | [SessionMonitoringConfiguration](shapes-1.md#sessionmonitoringconfiguration) | no |  | The monitoring configuration for the session. |
| `SessionIdleTimeoutInMinutes` | long | no |  | The idle timeout, in minutes. If the session is idle for this duration, Amazon EMR automatically terminates it. |
| `ServerUrl` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Spark Connect server URL for the session. Use this URL with the `Credentials` returned by `GetSessionEndpoint` to connect directly to the session over VPC peering. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags associated with the session. |

### Step

- Kind: structure
- This represents a step in a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The identifier of the cluster step. |
| `Name` | string | no |  | The name of the cluster step. |
| `Config` | [HadoopStepConfig](shapes-1.md#hadoopstepconfig) | no |  | The Hadoop job configuration of the cluster step. |
| `ActionOnFailure` | [ActionOnFailure](shapes-1.md#actiononfailure) | no |  | The action to take when the cluster step fails. Possible values are `TERMINATE_CLUSTER`, `CANCEL_AND_WAIT`, and `CONTINUE`. `TERMINATE_JOB_FLOW` is provided for backward compatibility. We recommend using `TERMINATE_CLUSTER` instead.<br>If a cluster's `StepConcurrencyLevel` is greater than `1`, do not use `AddJobFlowSteps` to submit a step with this parameter set to `CANCEL_AND_WAIT` or `TERMINATE_CLUSTER`. The step is not submitted and the action fails with a message that the `ActionOnFailure` setting is not valid.<br>If you change a cluster's `StepConcurrencyLevel` to be greater than 1 while a step is running, the `ActionOnFailure` parameter may not behave as you expect. In this case, for a step that fails with this parameter set to `CANCEL_AND_WAIT`, pending steps and the running step are not canceled; for a step that fails with this parameter set to `TERMINATE_CLUSTER`, the cluster does not terminate. |
| `Status` | [StepStatus](shapes-2.md#stepstatus) | no |  | The current execution status details of the cluster step. |
| `ExecutionRoleArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the runtime role for a step on the cluster. The runtime role can be a cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and role type using the following format: `arn:partition:service:region:account:resource`.<br>For example, `arn:aws:IAM::1234567890:role/ReadOnly` is a correctly formatted runtime role ARN. |
| `LogUri` | string | no |  | The Amazon S3 destination URI for log publishing. |
| `EncryptionKeyArn` | string | no |  | The KMS key ARN to encrypt the logs published to the given Amazon S3 destination. |
| `AdditionalInfo` | [StepAdditionalInfo](shapes-1.md#stepadditionalinfo) | no |  | Additional information about the step, including the YARN application IDs associated with the step and the resource manager that processed it. |

### StepConfig

- Kind: structure
- Specification for a cluster (job flow) step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the step. |
| `ActionOnFailure` | [ActionOnFailure](shapes-1.md#actiononfailure) | no |  | The action to take when the step fails. Use one of the following values:<br>- `TERMINATE_CLUSTER` - Shuts down the cluster.<br>- `CANCEL_AND_WAIT` - Cancels any pending steps and returns the cluster to the `WAITING` state.<br>- `CONTINUE` - Continues to the next step in the queue.<br>- `TERMINATE_JOB_FLOW` - Shuts down the cluster. `TERMINATE_JOB_FLOW` is provided for backward compatibility. We recommend using `TERMINATE_CLUSTER` instead.<br>If a cluster's `StepConcurrencyLevel` is greater than `1`, do not use `AddJobFlowSteps` to submit a step with this parameter set to `CANCEL_AND_WAIT` or `TERMINATE_CLUSTER`. The step is not submitted and the action fails with a message that the `ActionOnFailure` setting is not valid.<br>If you change a cluster's `StepConcurrencyLevel` to be greater than 1 while a step is running, the `ActionOnFailure` parameter may not behave as you expect. In this case, for a step that fails with this parameter set to `CANCEL_AND_WAIT`, pending steps and the running step are not canceled; for a step that fails with this parameter set to `TERMINATE_CLUSTER`, the cluster does not terminate. |
| `HadoopJarStep` | [HadoopJarStepConfig](shapes-1.md#hadoopjarstepconfig) | yes |  | The JAR file used for the step. |
| `StepMonitoringConfiguration` | [StepMonitoringConfiguration](shapes-2.md#stepmonitoringconfiguration) | no |  | Object that holds configuration properties for logging. |

### StepDetail

- Kind: structure
- Combines the execution state and configuration of a step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepConfig` | [StepConfig](shapes-2.md#stepconfig) | yes |  | The step configuration. |
| `ExecutionStatusDetail` | [StepExecutionStatusDetail](shapes-2.md#stepexecutionstatusdetail) | yes |  | The description of the step status. |

### StepExecutionStatusDetail

- Kind: structure
- The execution state of a step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [StepExecutionState](shapes-1.md#stepexecutionstate) | yes |  | The state of the step. |
| `CreationDateTime` | timestamp | yes |  | The creation date and time of the step. |
| `StartDateTime` | timestamp | no |  | The start date and time of the step. |
| `EndDateTime` | timestamp | no |  | The completion date and time of the step. |
| `LastStateChangeReason` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the step's current state. |

### StepMonitoringConfiguration

- Kind: structure
- Object that holds configuration properties for logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3MonitoringConfiguration` | [S3MonitoringConfiguration](shapes-1.md#s3monitoringconfiguration) | no |  | The Amazon S3 configuration for monitoring log publishing. You can configure your step to send log information to Amazon S3. When it's specified, it takes precedence over the cluster's logging configuration. If you don't specify this configuration entirely, or omit individual fields, EMR falls back to cluster-level logging behavior. |

### StepState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `CANCEL_PENDING` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `CANCELLED` |  |
| `FAILED` |  |
| `INTERRUPTED` |  |

### StepStateChangeReason

- Kind: structure
- The details of the step state change reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [StepStateChangeReasonCode](shapes-2.md#stepstatechangereasoncode) | no |  | The programmable code for the state change reason. Note: Currently, the service provides no code for the state change. |
| `Message` | string | no |  | The descriptive message for the state change reason. |

### StepStateChangeReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |

### StepStatus

- Kind: structure
- The execution status details of the cluster step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [StepState](shapes-2.md#stepstate) | no |  | The execution state of the cluster step. |
| `StateChangeReason` | [StepStateChangeReason](shapes-2.md#stepstatechangereason) | no |  | The reason for the step execution status change. |
| `FailureDetails` | [FailureDetails](shapes-1.md#failuredetails) | no |  | The details for the step failure including reason, message, and log file path where the root cause was identified. |
| `Timeline` | [StepTimeline](shapes-2.md#steptimeline) | no |  | The timeline of the cluster step status over time. |

### StepSummary

- Kind: structure
- The summary of the cluster step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The identifier of the cluster step. |
| `Name` | string | no |  | The name of the cluster step. |
| `Config` | [HadoopStepConfig](shapes-1.md#hadoopstepconfig) | no |  | The Hadoop job configuration of the cluster step. |
| `ActionOnFailure` | [ActionOnFailure](shapes-1.md#actiononfailure) | no |  | The action to take when the cluster step fails. Possible values are TERMINATE_CLUSTER, CANCEL_AND_WAIT, and CONTINUE. TERMINATE_JOB_FLOW is available for backward compatibility. |
| `Status` | [StepStatus](shapes-2.md#stepstatus) | no |  | The current execution status details of the cluster step. |
| `LogUri` | string | no |  | The Amazon S3 destination URI for log publishing. |
| `EncryptionKeyArn` | string | no |  | The KMS key ARN to encrypt the logs published to the given Amazon S3 destination. |
| `AdditionalInfo` | [StepAdditionalInfo](shapes-1.md#stepadditionalinfo) | no |  | Additional information about the step, including the YARN application IDs associated with the step and the resource manager that processed it. |

### StepTimeline

- Kind: structure
- The timeline of the cluster step lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDateTime` | timestamp | no |  | The date and time when the cluster step was created. |
| `StartDateTime` | timestamp | no |  | The date and time when the cluster step execution started. |
| `EndDateTime` | timestamp | no |  | The date and time when the cluster step execution completed or failed. |

### Studio

- Kind: structure
- Details for an Amazon EMR Studio including ID, creation time, name, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `StudioArn` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the Amazon EMR Studio. |
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Amazon EMR Studio. |
| `Description` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The detailed description of the Amazon EMR Studio. |
| `AuthMode` | [AuthMode](shapes-1.md#authmode) | no |  | Specifies whether the Amazon EMR Studio authenticates users with IAM or IAM Identity Center. |
| `VpcId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the VPC associated with the Amazon EMR Studio. |
| `SubnetIds` | list<string> | no |  | The list of IDs of the subnets associated with the Amazon EMR Studio. |
| `ServiceRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the IAM role assumed by the Amazon EMR Studio. |
| `UserRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the IAM role assumed by users logged in to the Amazon EMR Studio. A Studio only requires a `UserRole` when you use IAM authentication. |
| `WorkspaceSecurityGroupId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Workspace security group associated with the Amazon EMR Studio. The Workspace security group allows outbound network traffic to resources in the Engine security group and to the internet. |
| `EngineSecurityGroupId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Engine security group associated with the Amazon EMR Studio. The Engine security group allows inbound network traffic from resources in the Workspace security group. |
| `Url` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique access URL of the Amazon EMR Studio. |
| `CreationTime` | timestamp | no |  | The time the Amazon EMR Studio was created. |
| `DefaultS3Location` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location to back up Amazon EMR Studio Workspaces and notebook files. |
| `IdpAuthUrl` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Your identity provider's authentication endpoint. Amazon EMR Studio redirects federated users to this endpoint for authentication when logging in to a Studio with the Studio URL. |
| `IdpRelayStateParameterName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of your identity provider's `RelayState` parameter. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags associated with the Amazon EMR Studio. |
| `IdcInstanceArn` | string | no | length 20..2048 | The ARN of the IAM Identity Center instance the Studio application belongs to. |
| `TrustedIdentityPropagationEnabled` | boolean | no |  | Indicates whether the Studio has Trusted identity propagation enabled. The default value is `false`. |
| `IdcUserAssignment` | [IdcUserAssignment](shapes-1.md#idcuserassignment) | no |  | Indicates whether the Studio has `REQUIRED` or `OPTIONAL` IAM Identity Center user assignment. If the value is set to `REQUIRED`, users must be explicitly assigned to the Studio application to access the Studio. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The KMS key identifier (ARN) used to encrypt Amazon EMR Studio workspace and notebook files when backed up to Amazon S3. |

### StudioSummary

- Kind: structure
- Details for an Amazon EMR Studio, including ID, Name, VPC, and Description. To fetch additional details such as subnets, IAM roles, security groups, and tags for the Studio, use the DescribeStudio API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Amazon EMR Studio. |
| `VpcId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Virtual Private Cloud (Amazon VPC) associated with the Amazon EMR Studio. |
| `Description` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The detailed description of the Amazon EMR Studio. |
| `Url` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique access URL of the Amazon EMR Studio. |
| `AuthMode` | [AuthMode](shapes-1.md#authmode) | no |  | Specifies whether the Studio authenticates users using IAM or IAM Identity Center. |
| `CreationTime` | timestamp | no |  | The time when the Amazon EMR Studio was created. |

### SupportedInstanceType

- Kind: structure
- An instance type that the specified Amazon EMR release supports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The [Amazon EC2 instance type](http://aws.amazon.com/ec2/instance-types/), for example `m5.xlarge`, of the `SupportedInstanceType`. |
| `MemoryGB` | float | no |  | The amount of memory that is available to Amazon EMR from the `SupportedInstanceType`. The kernel and hypervisor software consume some memory, so this value might be lower than the overall memory for the instance type. |
| `StorageGB` | integer | no |  | `StorageGB` represents the storage capacity of the `SupportedInstanceType`. This value is `0` for Amazon EBS-only instance types. |
| `VCPU` | integer | no |  | The number of vCPUs available for the `SupportedInstanceType`. |
| `Is64BitsOnly` | boolean | no |  | Indicates whether the `SupportedInstanceType` only supports 64-bit architecture. |
| `InstanceFamilyId` | string | no |  | The Amazon EC2 family and generation for the `SupportedInstanceType`. |
| `EbsOptimizedAvailable` | boolean | no |  | Indicates whether the `SupportedInstanceType` supports Amazon EBS optimization. |
| `EbsOptimizedByDefault` | boolean | no |  | Indicates whether the `SupportedInstanceType` uses Amazon EBS optimization by default. |
| `NumberOfDisks` | integer | no |  | Number of disks for the `SupportedInstanceType`. This value is `0` for Amazon EBS-only instance types. |
| `EbsStorageOnly` | boolean | no |  | Indicates whether the `SupportedInstanceType` only supports Amazon EBS. |
| `Architecture` | string | no |  | The CPU architecture, for example `X86_64` or `AARCH64`. |

### SupportedProductConfig

- Kind: structure
- The list of supported product configurations that allow user-supplied arguments. Amazon EMR accepts these arguments and forwards them to the corresponding installation script as bootstrap action arguments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the product configuration. |
| `Args` | list<string> | no |  | The list of user-supplied arguments. |

### SystemTable

- Kind: structure
- A system table and its status for a platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableType` | [SystemTableType](shapes-2.md#systemtabletype) | yes |  | The type of the system table. |
| `Status` | [SystemTableStatus](shapes-2.md#systemtablestatus) | yes |  | The status of the system table for the platform. |
| `StatusReason` | string | no | length 1..1024 | Why the table is `FAILED`. Present only when `Status` is `FAILED`. |

### SystemTableStatus

- Kind: enum
- The status of a system table for a platform: `DISABLED` (the platform doesn't have the table enabled), `PROVISIONING` (the table is being set up), `ACTIVE` (the table is ready), or `FAILED` (the table couldn't be set up; see `StatusReason`).

| Value | Description |
|---|---|
| `DISABLED` |  |
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `FAILED` |  |

### SystemTableType

- Kind: enum
- The type of a system table: `JOB_RUNS` (job run history), `JOB_LIFECYCLE` (job run state changes), `SESSIONS` (session history), or `SESSION_LIFECYCLE` (session state changes).

| Value | Description |
|---|---|
| `JOB_RUNS` |  |
| `JOB_LIFECYCLE` |  |
| `SESSIONS` |  |
| `SESSION_LIFECYCLE` |  |

### SystemTablesConfiguration

- Kind: structure
- The system tables configuration to apply to one Amazon EMR platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platform` | [SystemTablesPlatform](shapes-2.md#systemtablesplatform) | yes |  | The platform that the configuration applies to. |
| `SystemTables` | [SystemTablesSelection](shapes-2.md#systemtablesselection) | yes |  | The system tables to enable for the platform. |
| `EncryptionConfiguration` | [SystemTablesEncryptionConfiguration](shapes-2.md#systemtablesencryptionconfiguration) | no |  | The encryption of the system tables. Valid only when `Mode` is `ALL`. System tables are shared across platforms, so a `KmsKeyArn` that you specify for any platform applies to every platform that the request enables, and all platforms that specify a key must use the same `KmsKeyArn`. |

### SystemTablesConfigurationSummary

- Kind: structure
- The current system tables configuration of one Amazon EMR platform, with the status of each system table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platform` | [SystemTablesPlatform](shapes-2.md#systemtablesplatform) | yes |  | The platform that the configuration applies to. |
| `SystemTables` | [SystemTablesSelection](shapes-2.md#systemtablesselection) | yes |  | The system tables that are enabled for the platform. `Mode` is `ALL` when the platform's tables are enabled and `NONE` otherwise. |
| `EncryptionConfiguration` | [SystemTablesEncryptionConfiguration](shapes-2.md#systemtablesencryptionconfiguration) | no |  | The encryption of the system tables. Present only when the tables are encrypted with a customer managed KMS key. |
| `Tables` | list<[SystemTable](shapes-2.md#systemtable)> | yes | length 0..10 | The status of each system table type for the platform, including table types that the platform doesn't enable. |

### SystemTablesEncryptionConfiguration

- Kind: structure
- The encryption configuration of the system tables. If you specify a `KmsKeyArn`, the tables are encrypted with that customer managed KMS key. Otherwise, service-managed encryption is used. You can't change the encryption of tables that already exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | no | length 1..2048 | The Amazon Resource Name (ARN) of the customer managed KMS key that encrypts the system tables. Specify the full key ARN; key aliases and key IDs are not accepted. |

### SystemTablesMode

- Kind: enum
- Which system tables are enabled for a platform: `ALL` (every table type) or `NONE` (no table types).

| Value | Description |
|---|---|
| `ALL` |  |
| `NONE` |  |

### SystemTablesPlatform

- Kind: enum
- An Amazon EMR platform that system tables can be enabled for: `EMR_EC2` (Amazon EMR on EC2), `EMR_SERVERLESS` (Amazon EMR Serverless), or `EMR_EKS` (Amazon EMR on EKS).

| Value | Description |
|---|---|
| `EMR_EC2` |  |
| `EMR_SERVERLESS` |  |
| `EMR_EKS` |  |

### SystemTablesSelection

- Kind: structure
- Specifies which system tables are enabled for a platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [SystemTablesMode](shapes-2.md#systemtablesmode) | yes |  | `ALL` enables every system table type and `NONE` disables every system table type. |

### Tag

- Kind: structure
- A key-value pair containing user-defined metadata that you can associate with an Amazon EMR resource. Tags make it easier to associate clusters in various ways, such as grouping clusters to track your Amazon EMR resource allocation costs. For more information, see [Tag Clusters](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-tags.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | A user-defined key, which is the minimum required information for a valid tag. For more information, see [Tag](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-tags.html). |
| `Value` | string | no |  | A user-defined value, which is optional in a tag. For more information, see [Tag Clusters](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-tags.html). |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because of request throttling. Retry the request after a delay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message associated with the exception. |

### Unit

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `SECONDS` |  |
| `MICRO_SECONDS` |  |
| `MILLI_SECONDS` |  |
| `BYTES` |  |
| `KILO_BYTES` |  |
| `MEGA_BYTES` |  |
| `GIGA_BYTES` |  |
| `TERA_BYTES` |  |
| `BITS` |  |
| `KILO_BITS` |  |
| `MEGA_BITS` |  |
| `GIGA_BITS` |  |
| `TERA_BITS` |  |
| `PERCENT` |  |
| `COUNT` |  |
| `BYTES_PER_SECOND` |  |
| `KILO_BYTES_PER_SECOND` |  |
| `MEGA_BYTES_PER_SECOND` |  |
| `GIGA_BYTES_PER_SECOND` |  |
| `TERA_BYTES_PER_SECOND` |  |
| `BITS_PER_SECOND` |  |
| `KILO_BITS_PER_SECOND` |  |
| `MEGA_BITS_PER_SECOND` |  |
| `GIGA_BITS_PER_SECOND` |  |
| `TERA_BITS_PER_SECOND` |  |
| `COUNT_PER_SECOND` |  |

### UsernamePassword

- Kind: structure
- The username and password that you use to connect to cluster endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The username associated with the temporary credentials that you use to connect to cluster endpoints. |
| `Password` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The password associated with the temporary credentials that you use to connect to cluster endpoints. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed because an input parameter is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message associated with the exception. |

### VolumeSpecification

- Kind: structure
- EBS volume specifications such as volume type, IOPS, size (GiB) and throughput (MiB/s) that are requested for the EBS volume attached to an Amazon EC2 instance in the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeType` | string | yes |  | The volume type. Volume types supported are gp3, gp2, io1, st1, sc1, and standard. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS) that the volume supports. |
| `SizeInGB` | integer | yes |  | The volume size, in gibibytes (GiB). This can be a number from 1 - 1024. If the volume type is EBS-optimized, the minimum value is 10. |
| `Throughput` | integer | no | range 0.. | The throughput, in mebibyte per second (MiB/s). This optional parameter can be a number from 125 - 1000 and is valid only for gp3 volumes. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/emr/service/2009-03-31/emr-2009-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Source inconsistency: the model documentation of `Cluster.VisibleToAllUsers` says "When false, only the IAM principal that created the cluster"; the Amazon EMR API Reference (RunJobFlow) (https://docs.aws.amazon.com/emr/latest/APIReference/API_RunJobFlow.html, retrieved 2026-12-19) states "The VisibleToAllUsers parameter is no longer supported. By default, the value is set to `true`. Setting it to `false` now has no effect."; the `Cluster` data type page has no such notice, and the `SetVisibleToAllUsers` page of the same API Reference says to restrict cluster access using an IAM policy. The table keeps the model text.
- Source inconsistency: the model documentation of `JobFlowDetail.VisibleToAllUsers` says "When false, only the IAM principal that created the cluster"; the Amazon EMR API Reference (RunJobFlow) (https://docs.aws.amazon.com/emr/latest/APIReference/API_RunJobFlow.html, retrieved 2026-12-19) states "The VisibleToAllUsers parameter is no longer supported. By default, the value is set to `true`. Setting it to `false` now has no effect."; the `JobFlowDetail` data type page has no such notice, and the `SetVisibleToAllUsers` page of the same API Reference says to restrict cluster access using an IAM policy. The table keeps the model text.

## Related

- [README](README.md)
