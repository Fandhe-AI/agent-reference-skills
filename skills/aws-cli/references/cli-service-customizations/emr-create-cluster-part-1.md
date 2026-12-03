---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html
---

# create-cluster (part 1 of 3)

## Signature / Usage

### Description

Creates an Amazon EMR cluster with the specified configurations.

### Synopsis

```
 create-cluster
--release-label <value>   | --ami-version <value>
--instance-fleets <value> | --instance-groups <value> | --instance-type <value> --instance-count <value>
[--os-release-label <value>]
[--auto-terminate | --no-auto-terminate]
[--use-default-roles]
[--service-role <value>]
[--configurations <value>]
[--name <value>]
[--log-uri <value>]
[--log-encryption-kms-key-id <value>]
[--additional-info <value>]
[--ec2-attributes <value>]
[--termination-protected | --no-termination-protected]
[--unhealthy-node-replacement | --no-unhealthy-node-replacement]
[--scale-down-behavior <value>]
[--visible-to-all-users | --no-visible-to-all-users]
[--enable-debugging | --no-enable-debugging]
[--tags <value>]
[--applications <value>]
[--emrfs <value>]
[--bootstrap-actions <value>]
[--steps <value>]
[--restore-from-hbase-backup <value>]
[--security-configuration <value>]
[--custom-ami-id <value>]
[--ebs-root-volume-size <value>]
[--ebs-root-volume-iops <value>]
[--ebs-root-volume-throughput <value>]
[--repo-upgrade-on-boot <value>]
[--kerberos-attributes <value>]
[--managed-scaling-policy <value>]
[--placement-group-configs <value>]
[--auto-termination-policy <value>]
[--extended-support | --no-extended-support]
```

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--release-label` | string | no | Specifies the Amazon EMR release version, which determines the versions of application software that are installed on the cluster. For example, `--release-label emr-5.15.0` installs the application versions and features available in that version. For details about application versions and features available in each release, see the Amazon EMR Release Guide: |
| `--os-release-label` | string | no | Specifies a particular Amazon Linux release for all nodes in a cluster launch request. If a release is not specified, EMR uses the latest validated Amazon Linux release for cluster launch. |
| `--ami-version` | string | no | Applies only to Amazon EMR release versions earlier than 4.0. Use `--release-label` for 4.0 and later. Specifies the version of Amazon Linux Amazon Machine Image (AMI) to use when launching Amazon EC2 instances in the cluster. For example, `--ami-version 3.1.0` . |
| `--instance-groups` | list | no | Specifies the number and type of Amazon EC2 instances to create for each node type in a cluster, using uniform instance groups. You can specify either `--instance-groups` or `--instance-fleets` but not both. For more information, see the following topic in the EMR Management Guide: |
| `--instance-type` | string | no | Shortcut parameter as an alternative to `--instance-groups` . Specifies the type of Amazon EC2 instance to use in a cluster. If used without the `--instance-count` parameter, the cluster consists of a single master node running on the EC2 instance type specified. When used together with `--instance-count` , one instance is used for the master node, and the remainder are used for the core node type. |
| `--instance-count` | string | no | Shortcut parameter as an alternative to `--instance-groups` when used together with `--instance-type` . Specifies the number of Amazon EC2 instances to create for a cluster. One instance is used for the master node, and the remainder are used for the core node type. |
| `--auto-terminate` \| `--no-auto-terminate` | boolean | no | Specifies whether the cluster should terminate after completing all the steps. Auto termination is off by default. |
| `--instance-fleets` | list | no | Applies only to Amazon EMR release version 5.0 and later. Specifies the number and type of Amazon EC2 instances to create for each node type in a cluster, using instance fleets. You can specify either `--instance-fleets` or `--instance-groups` but not both. For more information and examples, see the following topic in the Amazon EMR Management Guide: |
| `--name` | string | no | The name of the cluster. If not provided, the default is “Development Cluster”. |
| `--log-uri` | string | no | Specifies the location in Amazon S3 to which log files are periodically written. If a value is not provided, logs files are not written to Amazon S3 from the master node and are lost if the master node terminates. |
| `--log-encryption-kms-key-id` | string | no | Specifies the KMS Id utilized for log encryption. If a value is not provided, log files will be encrypted by default encryption method AES-256. This attribute is only available with EMR version 5.30.0 and later, excluding EMR 6.0.0. |
| `--service-role` | string | no | Specifies an IAM service role, which Amazon EMR requires to call other AWS services on your behalf during cluster operation. This parameter is usually specified when a customized service role is used. To specify the default service role, as well as the default instance profile, use the `--use-default-roles` parameter. If the role and instance profile do not already exist, use the `aws emr create-default-roles` command to create them. |
| `--auto-scaling-role` | string | no | Specify `--auto-scaling-role EMR_AutoScaling_DefaultRole` if an automatic scaling policy is specified for an instance group using the `--instance-groups` parameter. This default IAM role allows the automatic scaling feature to launch and terminate Amazon EC2 instances during scaling operations. |
| `--use-default-roles` | boolean | no | Specifies that the cluster should use the default service role (EMR_DefaultRole) and instance profile (EMR_EC2_DefaultRole) for permissions to access other AWS services. |
| `--configurations` | string | no | Specifies a JSON file that contains configuration classifications, which you can use to customize applications that Amazon EMR installs when cluster instances launch. Applies only to Amazon EMR 4.0 and later. The file referenced can either be stored locally (for example, `--configurations file://configurations.json` ) or stored in Amazon S3 (for example, `--configurations https://s3.amazonaws.com/myBucket/configurations.json` ). Each classification usually corresponds to the xml configuration file for an application, such as `yarn-site` for YARN. For a list of available configuration classifications and example JSON, see the following topic in the Amazon EMR Release Guide: |
| `--ec2-attributes` | structure | no | Configures cluster and Amazon EC2 instance configurations. Accepts the following arguments: |
| `--termination-protected` \| `--no-termination-protected` | boolean | no | Specifies whether to lock the cluster to prevent the Amazon EC2 instances from being terminated by API call, user intervention, or an error. |
| `--unhealthy-node-replacement` \| `--no-unhealthy-node-replacement` | boolean | no | Unhealthy node replacement for an Amazon EMR cluster. |
| `--scale-down-behavior` | string | no | Specifies the way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an instance group is resized. |
| `--visible-to-all-users` \| `--no-visible-to-all-users` | boolean | no | Specifies whether the cluster is visible to all IAM users of the AWS account associated with the cluster. If a user has the proper policy permissions set, they can also manage the cluster. |
| `--enable-debugging` \| `--no-enable-debugging` | boolean | no | Specifies that the debugging tool is enabled for the cluster, which allows you to browse log files using the Amazon EMR console. Turning debugging on requires that you specify `--log-uri` because log files must be stored in Amazon S3 so that Amazon EMR can index them for viewing in the console. Effective January 23, 2023, Amazon EMR will discontinue the debugging tool for all versions. |
| `--tags` | list | no | A list of tags to associate with a cluster, which apply to each Amazon EC2 instance in the cluster. Tags are key-value pairs that consist of a required key string with a maximum of 128 characters, and an optional value string with a maximum of 256 characters. |
| `--bootstrap-actions` | list | no | Specifies a list of bootstrap actions to run on each EC2 instance when a cluster is created. Bootstrap actions run on each instance immediately after Amazon EMR provisions the EC2 instance and before Amazon EMR installs specified applications. |
| `--applications` | list | no | Specifies the applications to install on the cluster. Available applications and their respective versions vary by Amazon EMR release. For more information, see the Amazon EMR Release Guide: |
| `--emrfs` | structure | no | Specifies EMRFS configuration options, such as consistent view and Amazon S3 encryption parameters. |
| `--steps` | list | no | Specifies a list of steps to be executed by the cluster. Steps run only on the master node after applications are installed and are used to submit work to a cluster. A step can be specified using the shorthand syntax, by referencing a JSON file or by specifying an inline JSON structure. `Args` supplied with steps should be a comma-separated list of values (`Args=arg1,arg2,arg3` ) or a bracket-enclosed list of values and key-value pairs (`Args=[arg1,arg2=value,arg4` ). |
| `--additional-info` | string | no | Specifies additional information during cluster creation. To set development mode when starting your EMR cluster, set this parameter to `{"clusterType":"development"}` . |
| `--restore-from-hbase-backup` | structure | no | Applies only when using Amazon EMR release versions earlier than 4.0. Launches a new HBase cluster and populates it with data from a previous backup of an HBase cluster. HBase must be installed using the `--applications` option. |
| `--security-configuration` | string | no | Specifies the name of a security configuration to use for the cluster. A security configuration defines data encryption settings and other security options. For more information, see the following topic in the Amazon EMR Management Guide: |
| `--custom-ami-id` | string | no | Applies only to Amazon EMR release version 5.7.0 and later. Specifies the AMI ID of a custom AMI to use when Amazon EMR provisions EC2 instances. A custom AMI can be used to encrypt the Amazon EBS root volume. It can also be used instead of bootstrap actions to customize cluster node configurations. For more information, see the following topic in the Amazon EMR Management Guide: |
| `--ebs-root-volume-size` | string | no | This option is available only with Amazon EMR version 4.x and later. Specifies the size, in GiB, of the EBS root device volume of the Amazon Linux AMI that is used for each EC2 instance in the cluster. |
| `--ebs-root-volume-iops` | string | no | This option is available only with Amazon EMR version 6.15.0 and later. Specifies the IOPS, of the EBS root device volume of the Amazon Linux AMI that is used for each EC2 instance in the cluster. |
| `--ebs-root-volume-throughput` | string | no | This option is available only with Amazon EMR version 6.15.0 and later. Specifies the throughput, in MiB/s, of the EBS root device volume of the Amazon Linux AMI that is used for each EC2 instance in the cluster. |
| `--repo-upgrade-on-boot` | string | no | Applies only when a `--custom-ami-id` is specified. On first boot, by default, Amazon Linux AMIs connect to package repositories to install security updates before other services start. You can set this parameter using `--repo-upgrade-on-boot NONE` to disable these updates. CAUTION: This creates additional security risks. |

### `--release-label`

> [https://docs.aws.amazon.com/emr/latest/ReleaseGuide](https://docs.aws.amazon.com/emr/latest/ReleaseGuide)

> Use `--release-label` only for Amazon EMR release version 4.0 and later. Use `--ami-version` for earlier versions. You cannot specify both a release label and AMI version.

### `--instance-groups`

> [https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-instance-group-configuration.html](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-instance-group-configuration.html)

> You can specify arguments individually using multiple `InstanceGroupType` argument blocks, one for the `MASTER` instance group, one for a `CORE` instance group, and optional, multiple `TASK` instance groups.

> If you specify inline JSON structures, enclose the entire `InstanceGroupType` argument block in single quotation marks.

> Each `InstanceGroupType` block takes the following inline arguments. Optional arguments are shown in [square brackets].

> - `[Name]` - An optional friendly name for the instance group.
> - `InstanceGroupType` - `MASTER` , `CORE` , or `TASK` .
> - `InstanceType` - The type of EC2 instance, for example `m4.large` , to use for all nodes in the instance group.
> - `InstanceCount` - The number of EC2 instances to provision in the instance group.
> - `[BidPrice]` - If specified, indicates that the instance group uses Spot Instances. This is the maximum price you are willing to pay for Spot Instances. Specify OnDemandPrice to set the amount equal to the On-Demand price, or specify an amount in USD.
> - `[EbsConfiguration]` - Specifies additional Amazon EBS storage volumes attached to EC2 instances using an inline JSON structure.
> - `[AutoScalingPolicy]` - Specifies an automatic scaling policy for the instance group using an inline JSON structure.

> (structure)

> > Name -> (string)

> > > Friendly name given to the instance group.

> > InstanceGroupType -> (string) [required]

> > > The type of the instance group in the cluster.

> > > Possible values:

> > > - `MASTER`
> > > - `CORE`
> > > - `TASK`

> > BidPrice -> (string)

> > > Bid price for each Amazon EC2 instance in the instance group when launching nodes as Spot Instances, expressed in USD.

> > InstanceType -> (string) [required]

> > > The Amazon EC2 instance type for all instances in the instance group.

> > InstanceCount -> (integer) [required]

> > > Target number of Amazon EC2 instances for the instance group

> > CustomAmiId -> (string)

> > > The AMI ID of a custom AMI to use when Amazon EMR provisions EC2 instances.

> > EbsConfiguration -> (structure)

> > > EBS configuration that will be associated with the instance group.

> > > EbsOptimized -> (boolean)

> > > > Boolean flag used to tag EBS-optimized instances.

> > > EbsBlockDeviceConfigs -> (list)

> > > > (structure)

> > > > > VolumeSpecification -> (structure)

> > > > > > The EBS volume specification that will be created and attached to every instance in this instance group.

> > > > > > VolumeType -> (string) [required]

> > > > > > > The EBS volume type that is attached to all the instances in the instance group. Valid types are: gp2, io1, and standard.

> > > > > > SizeInGB -> (integer) [required]

> > > > > > > The EBS volume size, in GB, that is attached to all the instances in the instance group.

> > > > > > Iops -> (integer)

> > > > > > > The IOPS of the EBS volume that is attached to all the instances in the instance group.

> > > > > > Throughput -> (integer)

> > > > > > > The throughput of the EBS volume that is attached to all the instances in the instance group.

> > > > > VolumesPerInstance -> (integer)

> > > > > > The number of EBS volumes that will be created and attached to each instance in the instance group.

> > AutoScalingPolicy -> (structure)

> > > Auto Scaling policy that will be associated with the instance group.

> > > Constraints -> (structure)

> > > > The Constraints that will be associated to an Auto Scaling policy.

> > > > MinCapacity -> (integer)

> > > > > The minimum value for the instances to scale in to in response to scaling activities.

> > > > MaxCapacity -> (integer)

> > > > > The maximum value for the instances to scale out to in response to scaling activities

> > > Rules -> (list)

> > > > The Rules associated to an Auto Scaling policy.

> > > > (structure)

> > > > > Name -> (string)

> > > > > > Name of the Auto Scaling rule.

> > > > > Description -> (string)

> > > > > > Description of the Auto Scaling rule.

> > > > > Action -> (structure)

> > > > > > The Action associated to an Auto Scaling rule.

> > > > > > Market -> (string)

> > > > > > > Market type of the Amazon EC2 instances used to create a cluster node by Auto Scaling action.

> > > > > > > Possible values:

> > > > > > > - `ON_DEMAND`
> > > > > > > - `SPOT`

> > > > > > SimpleScalingPolicyConfiguration -> (structure)

> > > > > > > The Simple scaling configuration that will be associatedto Auto Scaling action.

> > > > > > > AdjustmentType -> (string)

> > > > > > > > Specifies how the ScalingAdjustment parameter is interpreted.

> > > > > > > > Possible values:

> > > > > > > > - `CHANGE_IN_CAPACITY`
> > > > > > > > - `PERCENT_CHANGE_IN_CAPACITY`
> > > > > > > > - `EXACT_CAPACITY`

> > > > > > > ScalingAdjustment -> (integer)

> > > > > > > > The amount by which to scale, based on the specified adjustment type.

> > > > > > > CoolDown -> (integer)

> > > > > > > > The amount of time, in seconds, after a scaling activity completes and before the next scaling activity can start.

> > > > > Trigger -> (structure)

> > > > > > The Trigger associated to an Auto Scaling rule.

> > > > > > CloudWatchAlarmDefinition -> (structure)

> > > > > > > The Alarm to be registered with CloudWatch, to trigger scaling activities.

> > > > > > > ComparisonOperator -> (string)

> > > > > > > > The arithmetic operation to use when comparing the specified Statistic and Threshold.

> > > > > > > EvaluationPeriods -> (integer)

> > > > > > > > The number of periods over which data is compared to the specified threshold.

> > > > > > > MetricName -> (string)

> > > > > > > > The name for the alarm’s associated metric.

> > > > > > > Namespace -> (string)

> > > > > > > > The namespace for the alarm’s associated metric.

> > > > > > > Period -> (integer)

> > > > > > > > The period in seconds over which the specified statistic is applied.

> > > > > > > Statistic -> (string)

> > > > > > > > The statistic to apply to the alarm’s associated metric.

> > > > > > > Threshold -> (double)

> > > > > > > > The value against which the specified statistic is compared.

> > > > > > > Unit -> (string)

> > > > > > > > The statistic’s unit of measure.

> > > > > > > Dimensions -> (list)

> > > > > > > > The dimensions for the alarm’s associated metric.

> > > > > > > > (structure)

> > > > > > > > > Key -> (string)

> > > > > > > > > > Dimension Key.

> > > > > > > > > Value -> (string)

> > > > > > > > > > Dimension Value.

> > Configurations -> (list)

> > > Instance group application configurations.

> > > (structure)

> > > > Classification -> (string)

> > > > > Application configuration classification name

> > > > Properties -> (map)

> > > > > Application configuration properties

> > > > > key -> (string)

> > > > > > Configuration key

> > > > > value -> (string)

> > > > > > Configuration value

> > > > Configurations -> (list)

> > > > > Instance group application configurations.

> > > > > (structure)

> > > > > > Classification -> (string)

> > > > > > > Application configuration classification name

> > > > > > Properties -> (map)

> > > > > > > Application configuration properties

> > > > > > > key -> (string)

> > > > > > > > Configuration key

> > > > > > > value -> (string)

> > > > > > > > Configuration value

JSON Syntax:

```json
[
  {
    "Name": "string",
    "InstanceGroupType": "MASTER"|"CORE"|"TASK",
    "BidPrice": "string",
    "InstanceType": "string",
    "InstanceCount": integer,
    "CustomAmiId": "string",
    "EbsConfiguration": {
      "EbsOptimized": true|false,
      "EbsBlockDeviceConfigs": [
        {
          "VolumeSpecification": {
            "VolumeType": "string",
            "SizeInGB": integer,
            "Iops": integer,
            "Throughput": integer
          },
          "VolumesPerInstance": integer
        }
        ...
      ]
    },
    "AutoScalingPolicy": {
      "Constraints": {
        "MinCapacity": integer,
        "MaxCapacity": integer
      },
      "Rules": [
        {
          "Name": "string",
          "Description": "string",
          "Action": {
            "Market": "ON_DEMAND"|"SPOT",
            "SimpleScalingPolicyConfiguration": {
              "AdjustmentType": "CHANGE_IN_CAPACITY"|"PERCENT_CHANGE_IN_CAPACITY"|"EXACT_CAPACITY",
              "ScalingAdjustment": integer,
              "CoolDown": integer
            }
          },
          "Trigger": {
            "CloudWatchAlarmDefinition": {
              "ComparisonOperator": "string",
              "EvaluationPeriods": integer,
              "MetricName": "string",
              "Namespace": "string",
              "Period": integer,
              "Statistic": "string",
              "Threshold": double,
              "Unit": "string",
              "Dimensions": [
                {
                  "Key": "string",
                  "Value": "string"
                }
                ...
              ]
            }
          }
        }
        ...
      ]
    },
    "Configurations": [
      {
        "Classification": "string",
        "Properties": {"string": "string"
          ...},
        "Configurations": [
          {
            "Classification": "string",
            "Properties": {"string": "string"
              ...}
          }
          ...
        ]
      }
      ...
    ]
  }
  ...
]
```

### `--instance-fleets`

> [https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-instance-fleet.html](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-instance-fleet.html)

> You can specify arguments individually using multiple `InstanceFleetType` argument blocks, one for the `MASTER` instance fleet, one for a `CORE` instance fleet, and an optional `TASK` instance fleet.

> The following arguments can be specified for each instance fleet. Optional arguments are shown in [square brackets].

> - `[Name]` - An optional friendly name for the instance fleet.
> - `InstanceFleetType` - `MASTER` , `CORE` , or `TASK` .
> - `TargetOnDemandCapacity` - The target capacity of On-Demand units for the instance fleet, which determines how many On-Demand Instances to provision. The `WeightedCapacity` specified for an instance type within `InstanceTypeConfigs` counts toward this total when an instance type with the On-Demand purchasing option launches.
> - `TargetSpotCapacity` - The target capacity of Spot units for the instance fleet, which determines how many Spot Instances to provision. The `WeightedCapacity` specified for an instance type within `InstanceTypeConfigs` counts toward this total when an instance type with the Spot purchasing option launches.
> - `[LaunchSpecifications]` - When `TargetSpotCapacity` is specified, specifies the block duration and timeout action for Spot Instances.
> - `InstanceTypeConfigs` - Specify up to five EC2 instance types to use in the instance fleet, including details such as Spot price and Amazon EBS configuration. When you use an On-Demand or Spot Instance allocation strategy, you can specify up to 30 instance types per instance fleet.

> (structure)

> > Name -> (string)

> > > Friendly name given to the instance fleet.

> > InstanceFleetType -> (string) [required]

> > > The type of the instance fleet in the cluster.

> > > Possible values:

> > > - `MASTER`
> > > - `CORE`
> > > - `TASK`

> > TargetOnDemandCapacity -> (integer)

> > > Target on-demand capacity for the instance fleet.

> > TargetSpotCapacity -> (integer)

> > > Target spot capacity for the instance fleet.

> > InstanceTypeConfigs -> (list)

> > > (structure)

> > > > InstanceType -> (string) [required]

> > > > > The Amazon EC2 instance type for the instance fleet.

> > > > WeightedCapacity -> (integer)

> > > > > The weight assigned to an instance type, which will impact the overall fulfillment of the capacity.

> > > > BidPrice -> (string)

> > > > > Bid price for each Amazon EC2 instance in the instance fleet when launching nodes as Spot Instances, expressed in USD.

> > > > BidPriceAsPercentageOfOnDemandPrice -> (double)

> > > > > Bid price as percentage of on-demand price.

> > > > CustomAmiId -> (string)

> > > > > The AMI ID of a custom AMI to use when Amazon EMR provisions EC2 instances.

> > > > Priority -> (double)

> > > > > The priority at which Amazon EMR launches the EC2 instances with this instance type. Priority starts at 0, which is the highest priority. Amazon EMR considers the highest priority first.

> > > > EbsConfiguration -> (structure)

> > > > > EBS configuration that is associated with the instance group.

> > > > > EbsOptimized -> (boolean)

> > > > > > Boolean flag used to tag EBS-optimized instances.

> > > > > EbsBlockDeviceConfigs -> (list)

> > > > > > (structure)

> > > > > > > VolumeSpecification -> (structure)

> > > > > > > > The EBS volume specification that is created and attached to each instance in the instance group.

> > > > > > > > VolumeType -> (string) [required]

> > > > > > > > > The EBS volume type that is attached to all the instances in the instance group. Valid types are: gp2, io1, and standard.

> > > > > > > > SizeInGB -> (integer) [required]

> > > > > > > > > The EBS volume size, in GB, that is attached to all the instances in the instance group.

> > > > > > > > Iops -> (integer)

> > > > > > > > > The IOPS of the EBS volume that is attached to all the instances in the instance group.

> > > > > > > > Throughput -> (integer)

> > > > > > > > > The throughput of the EBS volume that is attached to all the instances in the instance group.

> > > > > > > VolumesPerInstance -> (integer)

> > > > > > > > The number of EBS volumes that will be created and attached to each instance in the instance group.

> > > > Configurations -> (list)

> > > > > Instance group application configurations.

> > > > > (structure)

> > > > > > Classification -> (string)

> > > > > > > Application configuration classification name

> > > > > > Properties -> (map)

> > > > > > > Application configuration properties

> > > > > > > key -> (string)

> > > > > > > > Configuration key

> > > > > > > value -> (string)

> > > > > > > > Configuration value

> > > > > > Configurations -> (list)

> > > > > > > Instance group application configurations.

> > > > > > > (structure)

> > > > > > > > Classification -> (string)

> > > > > > > > > Application configuration classification name

> > > > > > > > Properties -> (map)

> > > > > > > > > Application configuration properties

> > > > > > > > > key -> (string)

> > > > > > > > > > Configuration key

> > > > > > > > > value -> (string)

> > > > > > > > > > Configuration value

> > LaunchSpecifications -> (structure)

> > > OnDemandSpecification -> (structure)

> > > > AllocationStrategy -> (string)

> > > > > The strategy to use to launch On-Demand instance fleets.

> > > > > Possible values:

> > > > > - `lowest-price`
> > > > > - `prioritized`

> > > > CapacityReservationOptions -> (structure)

> > > > > UsageStrategy -> (string)

> > > > > > The strategy of whether to use available capacity reservations to fulfill On-Demand capacity.

> > > > > > Possible values:

> > > > > > - `use-capacity-reservations-first`

> > > > > CapacityReservationPreference -> (string)

> > > > > > The preference of the capacity reservation of the instance.

> > > > > > Possible values:

> > > > > > - `open`
> > > > > > - `none`

> > > > > CapacityReservationResourceGroupArn -> (string)

> > > > > > The ARN of the capacity reservation resource group in which to run the instance.

> > > SpotSpecification -> (structure)

> > > > TimeoutDurationMinutes -> (integer)

> > > > > The time, in minutes, after which the action specified in TimeoutAction field will be performed if requested resources are unavailable.

> > > > TimeoutAction -> (string)

> > > > > The action that is performed after TimeoutDurationMinutes.

> > > > > Possible values:

> > > > > - `TERMINATE_CLUSTER`
> > > > > - `SWITCH_TO_ONDEMAND`

> > > > BlockDurationMinutes -> (integer)

> > > > > Block duration in minutes.

> > > > AllocationStrategy -> (string)

> > > > > The strategy to use to launch Spot instance fleets.

> > > > > Possible values:

> > > > > - `capacity-optimized`
> > > > > - `price-capacity-optimized`
> > > > > - `lowest-price`
> > > > > - `diversified`
> > > > > - `capacity-optimized-prioritized`

> > ResizeSpecifications -> (structure)

> > > SpotResizeSpecification -> (structure)

> > > > TimeoutDurationMinutes -> (integer)

> > > > > The time, in minutes, after which the resize will be stopped if requested resources are unavailable.

> > > > AllocationStrategy -> (string)

> > > > > The strategy to use to launch Spot instance fleets.

> > > > > Possible values:

> > > > > - `capacity-optimized`
> > > > > - `price-capacity-optimized`
> > > > > - `lowest-price`
> > > > > - `diversified`
> > > > > - `capacity-optimized-prioritized`

> > > OnDemandResizeSpecification -> (structure)

> > > > TimeoutDurationMinutes -> (integer)

> > > > > The time, in minutes, after which the resize will be stopped if requested resources are unavailable.

> > > > AllocationStrategy -> (string)

> > > > > The strategy to use to launch On-Demand instance fleets.

> > > > > Possible values:

> > > > > - `lowest-price`
> > > > > - `prioritized`

> > > > CapacityReservationOptions -> (structure)

> > > > > UsageStrategy -> (string)

> > > > > > The strategy of whether to use available capacity reservations to fulfill On-Demand capacity.

> > > > > > Possible values:

> > > > > > - `use-capacity-reservations-first`

> > > > > CapacityReservationPreference -> (string)

> > > > > > The preference of the capacity reservation of the instance.

> > > > > > Possible values:

> > > > > > - `open`
> > > > > > - `none`

> > > > > CapacityReservationResourceGroupArn -> (string)

> > > > > > The ARN of the capacity reservation resource group in which to run the instance.

> > Context -> (string)

> > > Reserved.

JSON Syntax:

```json
[
  {
    "Name": "string",
    "InstanceFleetType": "MASTER"|"CORE"|"TASK",
    "TargetOnDemandCapacity": integer,
    "TargetSpotCapacity": integer,
    "InstanceTypeConfigs": [
      {
        "InstanceType": "string",
        "WeightedCapacity": integer,
        "BidPrice": "string",
        "BidPriceAsPercentageOfOnDemandPrice": double,
        "CustomAmiId": "string",
        "Priority": double,
        "EbsConfiguration": {
          "EbsOptimized": true|false,
          "EbsBlockDeviceConfigs": [
            {
              "VolumeSpecification": {
                "VolumeType": "string",
                "SizeInGB": integer,
                "Iops": integer,
                "Throughput": integer
              },
              "VolumesPerInstance": integer
            }
            ...
          ]
        },
        "Configurations": [
          {
            "Classification": "string",
            "Properties": {"string": "string"
              ...},
            "Configurations": [
              {
                "Classification": "string",
                "Properties": {"string": "string"
                  ...}
              }
              ...
            ]
          }
          ...
        ]
      }
      ...
    ],
    "LaunchSpecifications": {
      "OnDemandSpecification": {
        "AllocationStrategy": "lowest-price"|"prioritized",
        "CapacityReservationOptions": {
          "UsageStrategy": "use-capacity-reservations-first",
          "CapacityReservationPreference": "open"|"none",
          "CapacityReservationResourceGroupArn": "string"
        }
      },
      "SpotSpecification": {
        "TimeoutDurationMinutes": integer,
        "TimeoutAction": "TERMINATE_CLUSTER"|"SWITCH_TO_ONDEMAND",
        "BlockDurationMinutes": integer,
        "AllocationStrategy": "capacity-optimized"|"price-capacity-optimized"|"lowest-price"|"diversified"|"capacity-optimized-prioritized"
      }
    },
    "ResizeSpecifications": {
      "SpotResizeSpecification": {
        "TimeoutDurationMinutes": integer,
        "AllocationStrategy": "capacity-optimized"|"price-capacity-optimized"|"lowest-price"|"diversified"|"capacity-optimized-prioritized"
      },
      "OnDemandResizeSpecification": {
        "TimeoutDurationMinutes": integer,
        "AllocationStrategy": "lowest-price"|"prioritized",
        "CapacityReservationOptions": {
          "UsageStrategy": "use-capacity-reservations-first",
          "CapacityReservationPreference": "open"|"none",
          "CapacityReservationResourceGroupArn": "string"
        }
      }
    },
    "Context": "string"
  }
  ...
]
```

### `--use-default-roles`

> Make sure that the role and instance profile exist first. To create them, use the `create-default-roles` command.

### `--configurations`

> [https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-configure-apps.html](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-configure-apps.html)

### `--ec2-attributes`

> - `KeyName` - Specifies the name of the AWS EC2 key pair that will be used for SSH connections to the master node and other instances on the cluster.
> - `AvailabilityZone` - Applies to clusters that use the uniform instance group configuration. Specifies the availability zone in which to launch the cluster. For example, `us-west-1b` . `AvailabilityZone` is used for uniform instance groups, while `AvailabilityZones` (plural) is used for instance fleets.
> - `AvailabilityZones` - Applies to clusters that use the instance fleet configuration. When multiple Availability Zones are specified, Amazon EMR evaluates them and launches instances in the optimal Availability Zone. `AvailabilityZone` is used for uniform instance groups, while `AvailabilityZones` (plural) is used for instance fleets.
> - `SubnetId` - Applies to clusters that use the uniform instance group configuration. Specify the VPC subnet in which to create the cluster. `SubnetId` is used for uniform instance groups, while `SubnetIds` (plural) is used for instance fleets.
> - `SubnetIds` - Applies to clusters that use the instance fleet configuration. When multiple EC2 subnet IDs are specified, Amazon EMR evaluates them and launches instances in the optimal subnet. `SubnetId` is used for uniform instance groups, while `SubnetIds` (plural) is used for instance fleets.
> - `InstanceProfile` - An IAM role that allows EC2 instances to access other AWS services, such as Amazon S3, that are required for operations.
> - `EmrManagedMasterSecurityGroup` - The security group ID of the Amazon EC2 security group for the master node.
> - `EmrManagedSlaveSecurityGroup` - The security group ID of the Amazon EC2 security group for the slave nodes.
> - `ServiceAccessSecurityGroup` - The security group ID of the Amazon EC2 security group for Amazon EMR access to clusters in VPC private subnets.
> - `AdditionalMasterSecurityGroups` - A list of additional Amazon EC2 security group IDs for the master node.
> - `AdditionalSlaveSecurityGroups` - A list of additional Amazon EC2 security group IDs for the slave nodes.

> KeyName -> (string)

> > The name of the Amazon EC2 key pair that can be used to ssh to the master node as the user ‘hadoop’.

> SubnetId -> (string)

> > To launch the cluster in Amazon Virtual Private Cloud (Amazon VPC), set this parameter to the identifier of the Amazon VPC subnet where you want the cluster to launch. If you do not specify this value, the cluster is launched in the normal Amazon Web Services cloud, outside of an Amazon VPC.

> SubnetIds -> (list)

> > List of SubnetIds.

> > (string)

> AvailabilityZone -> (string)

> > The Availability Zone the cluster will run in.

> AvailabilityZones -> (list)

> > List of AvailabilityZones.

> > (string)

> InstanceProfile -> (string)

> > An IAM role for the cluster. The EC2 instances of the cluster assume this role. The default role is EMR_EC2_DefaultRole. In order to use the default role, you must have already created it using the `create-default-roles` command.

> EmrManagedMasterSecurityGroup -> (string)

> > The identifier of the Amazon EC2 security group for the master node.

> EmrManagedSlaveSecurityGroup -> (string)

> > The identifier of the Amazon EC2 security group for the slave nodes.

> ServiceAccessSecurityGroup -> (string)

> > The identifier of the Amazon EC2 security group for Amazon EMR to access clusters in VPC private subnets.

> AdditionalMasterSecurityGroups -> (list)

> > A list of additional Amazon EC2 security group IDs for the master node

> > (string)

> AdditionalSlaveSecurityGroups -> (list)

> > A list of additional Amazon EC2 security group IDs for the slave nodes.

> > (string)

Shorthand Syntax:

```
KeyName=string,SubnetId=string,SubnetIds=string,string,AvailabilityZone=string,AvailabilityZones=string,string,InstanceProfile=string,EmrManagedMasterSecurityGroup=string,EmrManagedSlaveSecurityGroup=string,ServiceAccessSecurityGroup=string,AdditionalMasterSecurityGroups=string,string,AdditionalSlaveSecurityGroups=string,string
```

JSON Syntax:

```json
{
  "KeyName": "string",
  "SubnetId": "string",
  "SubnetIds": ["string", ...],
  "AvailabilityZone": "string",
  "AvailabilityZones": ["string", ...],
  "InstanceProfile": "string",
  "EmrManagedMasterSecurityGroup": "string",
  "EmrManagedSlaveSecurityGroup": "string",
  "ServiceAccessSecurityGroup": "string",
  "AdditionalMasterSecurityGroups": ["string", ...],
  "AdditionalSlaveSecurityGroups": ["string", ...]
}
```

### `--scale-down-behavior`

> Accepted values:

> - `TERMINATE_AT_TASK_COMPLETION` - Specifies that Amazon EMR blacklists and drains tasks from nodes before terminating the instance.
> - `TERMINATE_AT_INSTANCE_HOUR` - Specifies that Amazon EMR terminate EC2 instances at the instance-hour boundary, regardless of when the request to terminate was submitted.

### `--visible-to-all-users` | `--no-visible-to-all-users`

> Visibility is on by default. The `--no-visible-to-all-users` option is no longer supported. To restrict cluster visibility, use an IAM policy.

### `--tags`

> You can specify tags in `key=value` format or you can add a tag without a value using only the key name, for example `key` . Use a space to separate multiple tags.

> (string)

Syntax:

```
"string" "string" ...
```

### `--bootstrap-actions`

> You can specify a bootstrap action as an inline JSON structure enclosed in single quotation marks, or you can use a shorthand syntax, specifying multiple bootstrap actions, each separated by a space. When using the shorthand syntax, each bootstrap action takes the following parameters, separated by commas with no trailing space. Optional parameters are shown in [square brackets].

> - `Path` - The path and file name of the script to run, which must be accessible to each instance in the cluster. For example, `Path=s3://mybucket/myscript.sh` .
> - `[Name]` - A friendly name to help you identify the bootstrap action. For example, `Name=BootstrapAction1`
> - `[Args]` - A comma-separated list of arguments to pass to the bootstrap action script. Arguments can be either a list of values (`Args=arg1,arg2,arg3` ) or a list of key-value pairs, as well as optional values, enclosed in square brackets (`Args=[arg1,arg2=arg2value,arg3])` .

> (structure)

> > Name -> (string)

> > Path -> (string) [required]

> > > Location of the script to run during a bootstrap action. Can be either a location in Amazon S3 or on a local file system.

> > Args -> (list)

> > > A list of command line arguments to pass to the bootstrap action script

> > > (string)

Shorthand Syntax:

```
Name=string,Path=string,Args=string,string ...
```

JSON Syntax:

```json
[
  {
    "Name": "string",
    "Path": "string",
    "Args": ["string", ...]
  }
  ...
]
```

### `--applications`

> [https://docs.aws.amazon.com/emr/latest/ReleaseGuide/](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/)

> When using versions of Amazon EMR earlier than 4.0, some applications take optional arguments for configuration. Arguments should either be a comma-separated list of values (`Args=arg1,arg2,arg3` ) or a bracket-enclosed list of values and key-value pairs (`Args=[arg1,arg2=arg3,arg4]` ).

> (structure)

> > Name -> (string) [required]

> > > Application name.

> > > Possible values:

> > > - `MapR`
> > > - `HUE`
> > > - `HIVE`
> > > - `PIG`
> > > - `HBASE`
> > > - `IMPALA`
> > > - `GANGLIA`
> > > - `HADOOP`
> > > - `SPARK`

> > Args -> (list)

> > > A list of arguments to pass to the application.

> > > (string)

Shorthand Syntax:

```
Name=string,Args=string,string ...
```

JSON Syntax:

```json
[
  {
    "Name": "MapR"|"HUE"|"HIVE"|"PIG"|"HBASE"|"IMPALA"|"GANGLIA"|"HADOOP"|"SPARK",
    "Args": ["string", ...]
  }
  ...
]
```

### `--emrfs`

> When you use Amazon EMR release version 4.8.0 or later, we recommend that you use the `--configurations` option together with the `emrfs-site` configuration classification to configure EMRFS, and use security configurations to configure encryption for EMRFS data in Amazon S3 instead. For more information, see the following topic in the Amazon EMR Management Guide:

> [https://docs.aws.amazon.com/emr/latest/ManagementGuide/emrfs-configure-consistent-view.html](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emrfs-configure-consistent-view.html)

> Consistent -> (boolean)

> > Enable EMRFS consistent view.

> SSE -> (boolean)

> > Enable Amazon S3 server-side encryption on files written to S3 by EMRFS.

> RetryCount -> (integer)

> > The maximum number of times to retry upon S3 inconsistency.

> RetryPeriod -> (integer)

> > The amount of time (in seconds) until the first retry. Subsequent retries use an exponential back-off.

> Args -> (list)

> > A list of arguments to pass for additional EMRFS configuration.

> > (string)

> Encryption -> (string)

> > EMRFS encryption type.

> > Possible values:

> > - `SERVERSIDE`
> > - `CLIENTSIDE`

> ProviderType -> (string)

> > EMRFS client-side encryption provider type.

> > Possible values:

> > - `KMS`
> > - `CUSTOM`

> KMSKeyId -> (string)

> > AWS KMS’s customer master key identifier

> CustomProviderLocation -> (string)

> > Custom encryption provider JAR location.

> CustomProviderClass -> (string)

> > Custom encryption provider full class name.

Shorthand Syntax:

```
Consistent=boolean,SSE=boolean,RetryCount=integer,RetryPeriod=integer,Args=string,string,Encryption=string,ProviderType=string,KMSKeyId=string,CustomProviderLocation=string,CustomProviderClass=string
```

JSON Syntax:

```json
{
  "Consistent": true|false,
  "SSE": true|false,
  "RetryCount": integer,
  "RetryPeriod": integer,
  "Args": ["string", ...],
  "Encryption": "SERVERSIDE"|"CLIENTSIDE",
  "ProviderType": "KMS"|"CUSTOM",
  "KMSKeyId": "string",
  "CustomProviderLocation": "string",
  "CustomProviderClass": "string"
}
```

### `--steps`

> (structure)

> > Type -> (string)

> > > The type of a step to be added to the cluster.

> > > Possible values:

> > > - `CUSTOM_JAR`
> > > - `STREAMING`
> > > - `HIVE`
> > > - `PIG`
> > > - `IMPALA`

> > Name -> (string)

> > > The name of the step.

> > ActionOnFailure -> (string)

> > > The action to take if the cluster step fails.

> > > Possible values:

> > > - `TERMINATE_CLUSTER`
> > > - `CANCEL_AND_WAIT`
> > > - `CONTINUE`

> > Jar -> (string)

> > > A path to a JAR file run during the step.

> > Args -> (list)

> > > A list of command line arguments to pass to the step.

> > > (string)

> > MainClass -> (string)

> > > The name of the main class in the specified Java file. If not specified, the JAR file should specify a Main-Class in its manifest file.

> > Properties -> (string)

> > > A list of Java properties that are set when the step runs. You can use these properties to pass key value pairs to your main function.

> > LogUri -> (string)

> > > The Amazon S3 destination URI for log publishing. If not specified, the cluster logging location is used.

> > EncryptionKeyArn -> (string)

> > > The KMS key ARN to encrypt the logs published to the given Amazon S3 destination. If not specified, the cluster KMS key is used.

Shorthand Syntax:

```
Type=string,Name=string,ActionOnFailure=string,Jar=string,Args=string,string,MainClass=string,Properties=string,LogUri=string,EncryptionKeyArn=string ...
```

JSON Syntax:

```json
[
  {
    "Type": "CUSTOM_JAR"|"STREAMING"|"HIVE"|"PIG"|"IMPALA",
    "Name": "string",
    "ActionOnFailure": "TERMINATE_CLUSTER"|"CANCEL_AND_WAIT"|"CONTINUE",
    "Jar": "string",
    "Args": ["string", ...],
    "MainClass": "string",
    "Properties": "string",
    "LogUri": "string",
    "EncryptionKeyArn": "string"
  }
  ...
]
```

### `--restore-from-hbase-backup`

> Dir -> (string)

> > The Amazon S3 location of the Hbase backup. Example: `s3://mybucket/mybackup` , where `mybucket` is the specified Amazon S3 bucket and mybackup is the specified backup location. The path argument must begin with s3://, which refers to an Amazon S3 bucket.

> BackupVersion -> (string)

> > The backup version to restore from. If not specified, the latest backup in the specified location is used.

Shorthand Syntax:

```
Dir=string,BackupVersion=string
```

JSON Syntax:

```json
{
  "Dir": "string",
  "BackupVersion": "string"
}
```

### `--security-configuration`

> [https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-encryption-enable-security-configuration.html](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-encryption-enable-security-configuration.html)

> Use `list-security-configurations` to get a list of available security configurations in the active account.

### `--custom-ami-id`

> [https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-custom-ami.html](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-custom-ami.html)

## Notes

- Part 1 of 3 of https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- This command page is split into three parts at option and example boundaries; the content keeps the source order.
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are in the Options / Props table (one row per option, first paragraph of the description); the remaining paragraphs, lists and code of an option are kept verbatim under a `###` heading named after the option.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-2](./emr-create-cluster-part-2.md)
- [emr-create-cluster-part-3](./emr-create-cluster-part-3.md)
