---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/emr/service/2009-03-31/emr-2009-03-31.json
---

# Amazon EMR data types (emr) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `emr`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/emr/service/2009-03-31/emr-2009-03-31.json#L4453-L4463 (shape `ExecutionEngineType`, lines 4453-4463 of the model file, verbatim):

```json
    "com.amazonaws.emr#ExecutionEngineType": {
      "type": "enum",
      "members": {
        "EMR": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "EMR"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permissions to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message associated with the exception. |

### ActionOnFailure

- Kind: enum

| Value | Description |
|---|---|
| `TERMINATE_JOB_FLOW` |  |
| `TERMINATE_CLUSTER` |  |
| `CANCEL_AND_WAIT` |  |
| `CONTINUE` |  |

### AdjustmentType

- Kind: enum

| Value | Description |
|---|---|
| `CHANGE_IN_CAPACITY` |  |
| `PERCENT_CHANGE_IN_CAPACITY` |  |
| `EXACT_CAPACITY` |  |

### Application

- Kind: structure
- With Amazon EMR release version 4.0 and later, the only accepted parameter is the application name. To pass arguments to applications, you use configuration classifications specified using configuration JSON objects. For more information, see [Configuring Applications](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-configure-apps.html).<br>With earlier Amazon EMR releases, the application is any Amazon or third-party software that you can add to the cluster. This structure contains a list of strings that indicates the software to use with the cluster and accepts a user argument list. Amazon EMR accepts and forwards the argument list to the corresponding installation script as bootstrap action argument.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the application. |
| `Version` | string | no |  | The version of the application. |
| `Args` | list<string> | no |  | Arguments for Amazon EMR to pass to the application. |
| `AdditionalInfo` | map<string, string> | no |  | This option is for advanced users only. This is meta information about third-party applications that third-party vendors use for testing purposes. |

### AuthMode

- Kind: enum

| Value | Description |
|---|---|
| `SSO` |  |
| `IAM` |  |

### AutoScalingPolicyState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ATTACHING` |  |
| `ATTACHED` |  |
| `DETACHING` |  |
| `DETACHED` |  |
| `FAILED` |  |

### AutoScalingPolicyStateChangeReason

- Kind: structure
- The reason for an AutoScalingPolicyStatus change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [AutoScalingPolicyStateChangeReasonCode](shapes-1.md#autoscalingpolicystatechangereasoncode) | no |  | The code indicating the reason for the change in status.`USER_REQUEST` indicates that the scaling policy status was changed by a user. `PROVISION_FAILURE` indicates that the status change was because the policy failed to provision. `CLEANUP_FAILURE` indicates an error. |
| `Message` | string | no |  | A friendly, more verbose message that accompanies an automatic scaling policy state change. |

### AutoScalingPolicyStateChangeReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `USER_REQUEST` |  |
| `PROVISION_FAILURE` |  |
| `CLEANUP_FAILURE` |  |

### AutoScalingPolicyStatus

- Kind: structure
- The status of an automatic scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [AutoScalingPolicyState](shapes-1.md#autoscalingpolicystate) | no |  | Indicates the status of the automatic scaling policy. |
| `StateChangeReason` | [AutoScalingPolicyStateChangeReason](shapes-1.md#autoscalingpolicystatechangereason) | no |  | The reason for a change in status. |

### AutoTerminationPolicy

- Kind: structure
- An auto-termination policy for an Amazon EMR cluster. An auto-termination policy defines the amount of idle time in seconds after which a cluster automatically terminates. For alternative cluster termination options, see [Control cluster termination](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-termination.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdleTimeout` | long | no |  | Specifies the amount of idle time in seconds after which the cluster automatically terminates. You can specify a minimum of 60 seconds and a maximum of 604800 seconds (seven days). |

### BlockPublicAccessConfiguration

- Kind: structure
- A configuration for Amazon EMR block public access. When `BlockPublicSecurityGroupRules` is set to `true`, Amazon EMR prevents cluster creation if one of the cluster's security groups has a rule that allows inbound traffic from 0.0.0.0/0 or ::/0 on a port, unless the port is specified as an exception using `PermittedPublicSecurityGroupRuleRanges`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockPublicSecurityGroupRules` | boolean | yes |  | Indicates whether Amazon EMR block public access is enabled (`true`) or disabled (`false`). By default, the value is `false` for accounts that have created Amazon EMR clusters before July 2019. For accounts created after this, the default is `true`. |
| `PermittedPublicSecurityGroupRuleRanges` | list<[PortRange](shapes-1.md#portrange)> | no |  | Specifies ports and port ranges that are permitted to have security group rules that allow inbound traffic from all public sources. For example, if Port 23 (Telnet) is specified for `PermittedPublicSecurityGroupRuleRanges`, Amazon EMR allows cluster creation if a security group associated with the cluster has a rule that allows inbound traffic on Port 23 from IPv4 0.0.0.0/0 or IPv6 port ::/0 as the source.<br>By default, Port 22, which is used for SSH access to the cluster Amazon EC2 instances, is in the list of `PermittedPublicSecurityGroupRuleRanges`. |
| `Classification` | string | no |  | The classification within a configuration. |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | A list of additional configurations to apply within a configuration object. |
| `Properties` | map<string, string> | no |  | A set of properties specified within a configuration classification. |

### BlockPublicAccessConfigurationMetadata

- Kind: structure
- Properties that describe the Amazon Web Services principal that created the `BlockPublicAccessConfiguration` using the `PutBlockPublicAccessConfiguration` action as well as the date and time that the configuration was created. Each time a configuration for block public access is updated, Amazon EMR updates this metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDateTime` | timestamp | yes |  | The date and time that the configuration was created. |
| `CreatedByArn` | string | yes | length 20..2048 | The Amazon Resource Name that created or last modified the configuration. |

### BootstrapActionConfig

- Kind: structure
- Configuration of a bootstrap action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the bootstrap action. |
| `ScriptBootstrapAction` | [ScriptBootstrapActionConfig](shapes-1.md#scriptbootstrapactionconfig) | yes |  | The script run by the bootstrap action. |

### BootstrapActionDetail

- Kind: structure
- Reports the configuration of a bootstrap action in a cluster (job flow).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BootstrapActionConfig` | [BootstrapActionConfig](shapes-1.md#bootstrapactionconfig) | no |  | A description of the bootstrap action. |

### CancelStepsInfo

- Kind: structure
- Specification of the status of a CancelSteps request. Available only in Amazon EMR version 4.8.0 and later, excluding version 5.0.0.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepId` | string | no |  | The encrypted StepId of a step. |
| `Status` | [CancelStepsRequestStatus](shapes-1.md#cancelstepsrequeststatus) | no |  | The status of a CancelSteps Request. The value may be SUBMITTED or FAILED. |
| `Reason` | string | no |  | The reason for the failure if the CancelSteps request fails. |

### CancelStepsRequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `FAILED` |  |

### CloudWatchLogConfiguration

- Kind: structure
- Holds CloudWatch log configuration settings and metadata that specify settings like log files to monitor and where to send them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specifies if CloudWatch logging is enabled. |
| `LogGroupName` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the CloudWatch log group where logs are published. |
| `LogStreamNamePrefix` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The prefix of the log stream name. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the encryption key used to encrypt the logs. |
| `LogTypes` | map<string, list<string>> | no |  | A map of log types to file names for publishing logs to the standard output or standard error streams for CloudWatch. Valid log types include STEP_LOGS, SPARK_DRIVER, and SPARK_EXECUTOR. Valid file names for each type include STDOUT and STDERR. |

### ClusterState

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `BOOTSTRAPPING` |  |
| `RUNNING` |  |
| `WAITING` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `TERMINATED_WITH_ERRORS` |  |

### ClusterStateChangeReason

- Kind: structure
- The reason that the cluster changed to its current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ClusterStateChangeReasonCode](shapes-1.md#clusterstatechangereasoncode) | no |  | The programmatic code for the state change reason. |
| `Message` | string | no |  | The descriptive message for the state change reason. |

### ClusterStateChangeReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `VALIDATION_ERROR` |  |
| `INSTANCE_FAILURE` |  |
| `INSTANCE_FLEET_TIMEOUT` |  |
| `BOOTSTRAP_FAILURE` |  |
| `USER_REQUEST` |  |
| `STEP_FAILURE` |  |
| `ALL_STEPS_COMPLETED` |  |

### ClusterStatus

- Kind: structure
- The detailed status of the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [ClusterState](shapes-1.md#clusterstate) | no |  | The current state of the cluster. |
| `StateChangeReason` | [ClusterStateChangeReason](shapes-1.md#clusterstatechangereason) | no |  | The reason for the cluster status change. |
| `Timeline` | [ClusterTimeline](shapes-1.md#clustertimeline) | no |  | A timeline that represents the status of a cluster over the lifetime of the cluster. |
| `ErrorDetails` | list<[ErrorDetail](shapes-1.md#errordetail)> | no |  | A list of tuples that provides information about the errors that caused a cluster to terminate. This structure can contain up to 10 different `ErrorDetail` tuples. |

### ClusterSummary

- Kind: structure
- The summary description of the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..256 | The unique identifier for the cluster. |
| `Name` | string | no |  | The name of the cluster. |
| `Status` | [ClusterStatus](shapes-1.md#clusterstatus) | no |  | The details about the current status of the cluster. |
| `NormalizedInstanceHours` | integer | no |  | An approximation of the cost of the cluster, represented in m1.small/hours. This value is incremented one time for every hour an m1.small instance runs. Larger instances are weighted more, so an Amazon EC2 instance that is roughly four times more expensive would result in the normalized instance hours being incremented by four. This result is only an approximation and does not reflect the actual billing rate. |
| `ClusterArn` | string | no | length 20..2048 | The Amazon Resource Name of the cluster. |
| `OutpostArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the Outpost where the cluster is launched. |

### ClusterTimeline

- Kind: structure
- Represents the timeline of the cluster's lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDateTime` | timestamp | no |  | The creation date and time of the cluster. |
| `ReadyDateTime` | timestamp | no |  | The date and time when the cluster was ready to run steps. |
| `EndDateTime` | timestamp | no |  | The date and time when the cluster was terminated. |

### Command

- Kind: structure
- An entity describing an executable that runs on a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the command. |
| `ScriptPath` | string | no |  | The Amazon S3 location of the command script. |
| `Args` | list<string> | no |  | Arguments for Amazon EMR to pass to the command for execution. |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `GREATER_THAN_OR_EQUAL` |  |
| `GREATER_THAN` |  |
| `LESS_THAN` |  |
| `LESS_THAN_OR_EQUAL` |  |

### ComputeLimits

- Kind: structure
- The Amazon EC2 unit limits for a managed scaling policy. The managed scaling activity of a cluster can not be above or below these limits. The limit only applies to the core and task nodes. The master node cannot be scaled after initial configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnitType` | [ComputeLimitsUnitType](shapes-1.md#computelimitsunittype) | yes |  | The unit type used for specifying a managed scaling policy. |
| `MinimumCapacityUnits` | integer | yes |  | The lower boundary of Amazon EC2 units. It is measured through vCPU cores or instances for instance groups and measured through units for instance fleets. Managed scaling activities are not allowed beyond this boundary. The limit only applies to the core and task nodes. The master node cannot be scaled after initial configuration. |
| `MaximumCapacityUnits` | integer | yes |  | The upper boundary of Amazon EC2 units. It is measured through vCPU cores or instances for instance groups and measured through units for instance fleets. Managed scaling activities are not allowed beyond this boundary. The limit only applies to the core and task nodes. The master node cannot be scaled after initial configuration. |
| `MaximumOnDemandCapacityUnits` | integer | no |  | The upper boundary of On-Demand Amazon EC2 units. It is measured through vCPU cores or instances for instance groups and measured through units for instance fleets. The On-Demand units are not allowed to scale beyond this boundary. The parameter is used to split capacity allocation between On-Demand and Spot Instances. |
| `MaximumCoreCapacityUnits` | integer | no |  | The upper boundary of Amazon EC2 units for core node type in a cluster. It is measured through vCPU cores or instances for instance groups and measured through units for instance fleets. The core units are not allowed to scale beyond this boundary. The parameter is used to split capacity allocation between core and task nodes. |

### ComputeLimitsUnitType

- Kind: enum

| Value | Description |
|---|---|
| `InstanceFleetUnits` |  |
| `Instances` |  |
| `VCPU` |  |

### Configuration

- Kind: structure
- Note:<br>Amazon EMR releases 4.x or later.<br>An optional configuration specification to be used when provisioning cluster instances, which can include configurations for applications and software bundled with Amazon EMR. A configuration consists of a classification, properties, and optional nested configurations. A classification refers to an application-specific configuration file. Properties are the settings you want to change in that file. For more information, see [Configuring Applications](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-configure-apps.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Classification` | string | no |  | The classification within a configuration. |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | A list of additional configurations to apply within a configuration object. |
| `Properties` | map<string, string> | no |  | A set of properties specified within a configuration classification. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message associated with the exception. |

### EMRContainersConfig

- Kind: structure
- The EMR container configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobRunId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Job run ID for the container configuration. |

### EbsVolume

- Kind: structure
- EBS block device that's attached to an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Device` | string | no |  | The device name that is exposed to the instance, such as /dev/sdh. |
| `VolumeId` | string | no |  | The volume identifier of the EBS volume. |

### Ec2InstanceAttributes

- Kind: structure
- Provides information about the Amazon EC2 instances in a cluster grouped by category. For example, key name, subnet ID, IAM instance profile, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2KeyName` | string | no |  | The name of the Amazon EC2 key pair to use when connecting with SSH into the master node as a user named "hadoop". |
| `Ec2SubnetId` | string | no |  | Set this parameter to the identifier of the Amazon VPC subnet where you want the cluster to launch. If you do not specify this value, and your account supports EC2-Classic, the cluster launches in EC2-Classic. |
| `RequestedEc2SubnetIds` | list<string> | no |  | Applies to clusters configured with the instance fleets option. Specifies the unique identifier of one or more Amazon EC2 subnets in which to launch Amazon EC2 cluster instances. Subnets must exist within the same VPC. Amazon EMR chooses the Amazon EC2 subnet with the best fit from among the list of `RequestedEc2SubnetIds`, and then launches all cluster instances within that Subnet. If this value is not specified, and the account and Region support EC2-Classic networks, the cluster launches instances in the EC2-Classic network and uses `RequestedEc2AvailabilityZones` instead of this setting. If EC2-Classic is not supported, and no Subnet is specified, Amazon EMR chooses the subnet for you. `RequestedEc2SubnetIDs` and `RequestedEc2AvailabilityZones` cannot be specified together. |
| `Ec2AvailabilityZone` | string | no |  | The Availability Zone in which the cluster will run. |
| `RequestedEc2AvailabilityZones` | list<string> | no |  | Applies to clusters configured with the instance fleets option. Specifies one or more Availability Zones in which to launch Amazon EC2 cluster instances when the EC2-Classic network configuration is supported. Amazon EMR chooses the Availability Zone with the best fit from among the list of `RequestedEc2AvailabilityZones`, and then launches all cluster instances within that Availability Zone. If you do not specify this value, Amazon EMR chooses the Availability Zone for you. `RequestedEc2SubnetIDs` and `RequestedEc2AvailabilityZones` cannot be specified together. |
| `IamInstanceProfile` | string | no |  | The IAM role that was specified when the cluster was launched. The Amazon EC2 instances of the cluster assume this role. |
| `EmrManagedMasterSecurityGroup` | string | no |  | The identifier of the Amazon EC2 security group for the master node. |
| `EmrManagedSlaveSecurityGroup` | string | no |  | The identifier of the Amazon EC2 security group for the core and task nodes. |
| `ServiceAccessSecurityGroup` | string | no |  | The identifier of the Amazon EC2 security group for the Amazon EMR service to access clusters in VPC private subnets. |
| `AdditionalMasterSecurityGroups` | list<string> | no |  | A list of additional Amazon EC2 security group IDs for the master node. |
| `AdditionalSlaveSecurityGroups` | list<string> | no |  | A list of additional Amazon EC2 security group IDs for the core and task nodes. |

### ErrorDetail

- Kind: structure
- A tuple that provides information about an error that caused a cluster to terminate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The name or code associated with the error. |
| `ErrorData` | list<map<string, string>> | no |  | A list of key value pairs that provides contextual information about why an error occured. |
| `ErrorMessage` | string | no |  | A message that describes the error. |

### ExecutionEngineConfig

- Kind: structure
- Specifies the execution engine (cluster) to run the notebook and perform the notebook execution, for example, an Amazon EMR cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the execution engine. For an Amazon EMR cluster, this is the cluster ID. |
| `Type` | [ExecutionEngineType](shapes-1.md#executionenginetype) | no |  | The type of execution engine. A value of `EMR` specifies an Amazon EMR cluster. |
| `MasterInstanceSecurityGroupId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An optional unique ID of an Amazon EC2 security group to associate with the master instance of the Amazon EMR cluster for this notebook execution. For more information see [Specifying Amazon EC2 Security Groups for Amazon EMR Notebooks](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-managed-notebooks-security-groups.html) in the EMR Management Guide. |
| `ExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN required for the notebook execution. |

### ExecutionEngineType

- Kind: enum

| Value | Description |
|---|---|
| `EMR` |  |

### FailureDetails

- Kind: structure
- The details of the step failure. The service attempts to detect the root cause for many common failures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reason` | string | no |  | The reason for the step failure. In the case where the service cannot successfully determine the root cause of the failure, it returns "Unknown Error" as a reason. |
| `Message` | string | no |  | The descriptive message including the error the Amazon EMR service has identified as the cause of step failure. This is text from an error log that describes the root cause of the failure. |
| `LogFile` | string | no |  | The path to the log file where the step failure root cause was originally recorded. |

### HadoopJarStepConfig

- Kind: structure
- A job flow step consisting of a JAR file whose main function will be executed. The main function submits a job for Hadoop to execute and waits for the job to finish or fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Properties` | list<[KeyValue](shapes-1.md#keyvalue)> | no |  | A list of Java properties that are set when the step runs. You can use these properties to pass key-value pairs to your main function. |
| `Jar` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A path to a JAR file run during the step. |
| `MainClass` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the main class in the specified Java file. If not specified, the JAR file should specify a Main-Class in its manifest file. |
| `Args` | list<string> | no |  | A list of command line arguments passed to the JAR file's main function when executed. |

### HadoopStepConfig

- Kind: structure
- A cluster step consisting of a JAR file whose main function will be executed. The main function submits a job for Hadoop to execute and waits for the job to finish or fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Jar` | string | no |  | The path to the JAR file that runs during the step. |
| `Properties` | map<string, string> | no |  | The list of Java properties that are set when the step runs. You can use these properties to pass key-value pairs to your main function. |
| `MainClass` | string | no |  | The name of the main class in the specified Java file. If not specified, the JAR file should specify a main class in its manifest file. |
| `Args` | list<string> | no |  | The list of command line arguments to pass to the JAR file's main function for execution. |

### IdcUserAssignment

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED` |  |
| `OPTIONAL` |  |

### IdentityType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |

### Instance

- Kind: structure
- Represents an Amazon EC2 instance provisioned as part of cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The unique identifier for the instance in Amazon EMR. |
| `Ec2InstanceId` | string | no |  | The unique identifier of the instance in Amazon EC2. |
| `PublicDnsName` | string | no |  | The public DNS name of the instance. |
| `PublicIpAddress` | string | no |  | The public IP address of the instance. |
| `PrivateDnsName` | string | no |  | The private DNS name of the instance. |
| `PrivateIpAddress` | string | no |  | The private IP address of the instance. |
| `Status` | [InstanceStatus](shapes-1.md#instancestatus) | no |  | The current status of the instance. |
| `InstanceGroupId` | string | no |  | The identifier of the instance group to which this instance belongs. |
| `InstanceFleetId` | string | no | length 0..256 | The unique identifier of the instance fleet to which an Amazon EC2 instance belongs. |
| `Market` | [MarketType](shapes-1.md#markettype) | no |  | The instance purchasing option. Valid values are `ON_DEMAND` or `SPOT`. |
| `InstanceType` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 instance type, for example `m3.xlarge`. |
| `EbsVolumes` | list<[EbsVolume](shapes-1.md#ebsvolume)> | no |  | The list of Amazon EBS volumes that are attached to this instance. |

### InstanceCollectionType

- Kind: enum

| Value | Description |
|---|---|
| `INSTANCE_FLEET` |  |
| `INSTANCE_GROUP` |  |

### InstanceFleetProvisioningSpecifications

- Kind: structure
- The launch specification for On-Demand and Spot Instances in the fleet.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions. On-Demand and Spot instance allocation strategies are available in Amazon EMR releases 5.12.1 and later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SpotSpecification` | [SpotProvisioningSpecification](shapes-1.md#spotprovisioningspecification) | no |  | The launch specification for Spot instances in the fleet, which determines the allocation strategy, defined duration, and provisioning timeout behavior. |
| `OnDemandSpecification` | [OnDemandProvisioningSpecification](shapes-1.md#ondemandprovisioningspecification) | no |  | The launch specification for On-Demand Instances in the instance fleet, which determines the allocation strategy and capacity reservation options.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions. On-Demand Instances allocation strategy is available in Amazon EMR releases 5.12.1 and later. |

### InstanceFleetResizingSpecifications

- Kind: structure
- The resize specification for On-Demand and Spot Instances in the fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SpotResizeSpecification` | [SpotResizingSpecification](shapes-1.md#spotresizingspecification) | no |  | The resize specification for Spot Instances in the instance fleet, which contains the allocation strategy and the resize timeout period. |
| `OnDemandResizeSpecification` | [OnDemandResizingSpecification](shapes-1.md#ondemandresizingspecification) | no |  | The resize specification for On-Demand Instances in the instance fleet, which contains the allocation strategy, capacity reservation options, and the resize timeout period. |

### InstanceFleetState

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `BOOTSTRAPPING` |  |
| `RUNNING` |  |
| `RESIZING` |  |
| `RECONFIGURING` |  |
| `SUSPENDED` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |

### InstanceFleetStateChangeReason

- Kind: structure
- Provides status change reason details for the instance fleet.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [InstanceFleetStateChangeReasonCode](shapes-1.md#instancefleetstatechangereasoncode) | no |  | A code corresponding to the reason the state change occurred. |
| `Message` | string | no |  | An explanatory message. |

### InstanceFleetStateChangeReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `VALIDATION_ERROR` |  |
| `INSTANCE_FAILURE` |  |
| `CLUSTER_TERMINATED` |  |

### InstanceFleetStatus

- Kind: structure
- The status of the instance fleet.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [InstanceFleetState](shapes-1.md#instancefleetstate) | no |  | A code representing the instance fleet status.<br>- `PROVISIONING`—The instance fleet is provisioning Amazon EC2 resources and is not yet ready to run jobs.<br>- `BOOTSTRAPPING`—Amazon EC2 instances and other resources have been provisioned and the bootstrap actions specified for the instances are underway.<br>- `RUNNING`—Amazon EC2 instances and other resources are running. They are either executing jobs or waiting to execute jobs.<br>- `RESIZING`—A resize operation is underway. Amazon EC2 instances are either being added or removed.<br>- `SUSPENDED`—A resize operation could not complete. Existing Amazon EC2 instances are running, but instances can't be added or removed.<br>- `TERMINATING`—The instance fleet is terminating Amazon EC2 instances.<br>- `TERMINATED`—The instance fleet is no longer active, and all Amazon EC2 instances have been terminated. |
| `StateChangeReason` | [InstanceFleetStateChangeReason](shapes-1.md#instancefleetstatechangereason) | no |  | Provides status change reason details for the instance fleet. |
| `Timeline` | [InstanceFleetTimeline](shapes-1.md#instancefleettimeline) | no |  | Provides historical timestamps for the instance fleet, including the time of creation, the time it became ready to run jobs, and the time of termination. |

### InstanceFleetTimeline

- Kind: structure
- Provides historical timestamps for the instance fleet, including the time of creation, the time it became ready to run jobs, and the time of termination.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDateTime` | timestamp | no |  | The time and date the instance fleet was created. |
| `ReadyDateTime` | timestamp | no |  | The time and date the instance fleet was ready to run jobs. |
| `EndDateTime` | timestamp | no |  | The time and date the instance fleet terminated. |

### InstanceFleetType

- Kind: enum

| Value | Description |
|---|---|
| `MASTER` |  |
| `CORE` |  |
| `TASK` |  |

### InstanceGroupDetail

- Kind: structure
- Detailed information about an instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Unique identifier for the instance group. |
| `Name` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Friendly name for the instance group. |
| `Market` | [MarketType](shapes-1.md#markettype) | yes |  | Market type of the Amazon EC2 instances used to create a cluster node. |
| `InstanceRole` | [InstanceRoleType](shapes-1.md#instanceroletype) | yes |  | Instance group role in the cluster |
| `BidPrice` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The bid price for each Amazon EC2 Spot Instance type as defined by `InstanceType`. Expressed in USD. If neither `BidPrice` nor `BidPriceAsPercentageOfOnDemandPrice` is provided, `BidPriceAsPercentageOfOnDemandPrice` defaults to 100%. |
| `InstanceType` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Amazon EC2 instance type. |
| `InstanceRequestCount` | integer | yes |  | Target number of instances to run in the instance group. |
| `InstanceRunningCount` | integer | yes |  | Actual count of running instances. |
| `State` | [InstanceGroupState](shapes-1.md#instancegroupstate) | yes |  | State of instance group. The following values are no longer supported: STARTING, TERMINATED, and FAILED. |
| `LastStateChangeReason` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Details regarding the state of the instance group. |
| `CreationDateTime` | timestamp | yes |  | The date/time the instance group was created. |
| `StartDateTime` | timestamp | no |  | The date/time the instance group was started. |
| `ReadyDateTime` | timestamp | no |  | The date/time the instance group was available to the cluster. |
| `EndDateTime` | timestamp | no |  | The date/time the instance group was terminated. |
| `CustomAmiId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The custom AMI ID to use for the provisioned instance group. |

### InstanceGroupModifyConfig

- Kind: structure
- Modify the size or configurations of an instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Unique ID of the instance group to modify. |
| `InstanceCount` | integer | no |  | Target size for the instance group. |
| `EC2InstanceIdsToTerminate` | list<string> | no |  | The Amazon EC2 InstanceIds to terminate. After you terminate the instances, the instance group will not return to its original requested size. |
| `ShrinkPolicy` | [ShrinkPolicy](shapes-1.md#shrinkpolicy) | no |  | Policy for customizing shrink operations. |
| `ReconfigurationType` | [ReconfigurationType](shapes-1.md#reconfigurationtype) | no |  | Type of reconfiguration requested. Valid values are MERGE and OVERWRITE. |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | A list of new or modified configurations to apply for an instance group. |

### InstanceGroupState

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `BOOTSTRAPPING` |  |
| `RUNNING` |  |
| `RECONFIGURING` |  |
| `RESIZING` |  |
| `SUSPENDED` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `ARRESTED` |  |
| `SHUTTING_DOWN` |  |
| `ENDED` |  |

### InstanceGroupStateChangeReason

- Kind: structure
- The status change reason details for the instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [InstanceGroupStateChangeReasonCode](shapes-1.md#instancegroupstatechangereasoncode) | no |  | The programmable code for the state change reason. |
| `Message` | string | no |  | The status change reason description. |

### InstanceGroupStateChangeReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `VALIDATION_ERROR` |  |
| `INSTANCE_FAILURE` |  |
| `CLUSTER_TERMINATED` |  |

### InstanceGroupStatus

- Kind: structure
- The details of the instance group status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [InstanceGroupState](shapes-1.md#instancegroupstate) | no |  | The current state of the instance group. |
| `StateChangeReason` | [InstanceGroupStateChangeReason](shapes-1.md#instancegroupstatechangereason) | no |  | The status change reason details for the instance group. |
| `Timeline` | [InstanceGroupTimeline](shapes-1.md#instancegrouptimeline) | no |  | The timeline of the instance group status over time. |

### InstanceGroupTimeline

- Kind: structure
- The timeline of the instance group lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDateTime` | timestamp | no |  | The creation date and time of the instance group. |
| `ReadyDateTime` | timestamp | no |  | The date and time when the instance group became ready to perform tasks. |
| `EndDateTime` | timestamp | no |  | The date and time when the instance group terminated. |

### InstanceGroupType

- Kind: enum

| Value | Description |
|---|---|
| `MASTER` |  |
| `CORE` |  |
| `TASK` |  |

### InstanceResizePolicy

- Kind: structure
- Custom policy for requesting termination protection or termination of specific instances when shrinking an instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstancesToTerminate` | list<string> | no |  | Specific list of instances to be terminated when shrinking an instance group. |
| `InstancesToProtect` | list<string> | no |  | Specific list of instances to be protected when shrinking an instance group. |
| `InstanceTerminationTimeout` | integer | no |  | Decommissioning timeout override for the specific list of instances to be terminated. |

### InstanceRoleType

- Kind: enum

| Value | Description |
|---|---|
| `MASTER` |  |
| `CORE` |  |
| `TASK` |  |

### InstanceState

- Kind: enum

| Value | Description |
|---|---|
| `AWAITING_FULFILLMENT` |  |
| `PROVISIONING` |  |
| `BOOTSTRAPPING` |  |
| `RUNNING` |  |
| `TERMINATED` |  |

### InstanceStateChangeReason

- Kind: structure
- The details of the status change reason for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [InstanceStateChangeReasonCode](shapes-1.md#instancestatechangereasoncode) | no |  | The programmable code for the state change reason. |
| `Message` | string | no |  | The status change reason description. |

### InstanceStateChangeReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `VALIDATION_ERROR` |  |
| `INSTANCE_FAILURE` |  |
| `BOOTSTRAP_FAILURE` |  |
| `CLUSTER_TERMINATED` |  |

### InstanceStatus

- Kind: structure
- The instance status details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [InstanceState](shapes-1.md#instancestate) | no |  | The current state of the instance. |
| `StateChangeReason` | [InstanceStateChangeReason](shapes-1.md#instancestatechangereason) | no |  | The details of the status change reason for the instance. |
| `Timeline` | [InstanceTimeline](shapes-1.md#instancetimeline) | no |  | The timeline of the instance status over time. |

### InstanceTimeline

- Kind: structure
- The timeline of the instance lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDateTime` | timestamp | no |  | The creation date and time of the instance. |
| `ReadyDateTime` | timestamp | no |  | The date and time when the instance was ready to perform tasks. |
| `EndDateTime` | timestamp | no |  | The date and time when the instance was terminated. |

### InternalServerError

- Kind: structure (error, server, HTTP 500)
- Indicates that an error occurred while processing the request and that the request was not completed.

(no members)

### InternalServerException

- Kind: structure (error, server)
- This exception occurs when there is an internal failure in the Amazon EMR service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message associated with the exception. |

### InvalidRequestException

- Kind: structure (error, client)
- This exception occurs when there is something wrong with user input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..256 | The error code associated with the exception. |
| `Message` | string | no |  | The message associated with the exception. |

### JobFlowExecutionState

- Kind: enum
- The type of instance.

| Value | Description |
|---|---|
| `STARTING` |  |
| `BOOTSTRAPPING` |  |
| `RUNNING` |  |
| `WAITING` |  |
| `SHUTTING_DOWN` |  |
| `TERMINATED` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### JobFlowExecutionStatusDetail

- Kind: structure
- Describes the status of the cluster (job flow).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [JobFlowExecutionState](shapes-1.md#jobflowexecutionstate) | yes |  | The state of the job flow. |
| `CreationDateTime` | timestamp | yes |  | The creation date and time of the job flow. |
| `StartDateTime` | timestamp | no |  | The start date and time of the job flow. |
| `ReadyDateTime` | timestamp | no |  | The date and time when the job flow was ready to start running bootstrap actions. |
| `EndDateTime` | timestamp | no |  | The completion date and time of the job flow. |
| `LastStateChangeReason` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Description of the job flow last changed state. |

### JobFlowInstancesDetail

- Kind: structure
- Specify the type of Amazon EC2 instances that the cluster (job flow) runs on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MasterInstanceType` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 master node instance type. |
| `MasterPublicDnsName` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The DNS name of the master node. If the cluster is on a private subnet, this is the private DNS name. On a public subnet, this is the public DNS name. |
| `MasterInstanceId` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 instance identifier of the master node. |
| `SlaveInstanceType` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 core and task node instance type. |
| `InstanceCount` | integer | yes |  | The number of Amazon EC2 instances in the cluster. If the value is 1, the same instance serves as both the master and core and task node. If the value is greater than 1, one instance is the master node and all others are core and task nodes. |
| `InstanceGroups` | list<[InstanceGroupDetail](shapes-1.md#instancegroupdetail)> | no |  | Details about the instance groups in a cluster. |
| `NormalizedInstanceHours` | integer | no |  | An approximation of the cost of the cluster, represented in m1.small/hours. This value is increased one time for every hour that an m1.small instance runs. Larger instances are weighted more heavily, so an Amazon EC2 instance that is roughly four times more expensive would result in the normalized instance hours being increased incrementally four times. This result is only an approximation and does not reflect the actual billing rate. |
| `Ec2KeyName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of an Amazon EC2 key pair that can be used to connect to the master node using SSH. |
| `Ec2SubnetId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | For clusters launched within Amazon Virtual Private Cloud, this is the identifier of the subnet where the cluster was launched. |
| `Placement` | [PlacementType](shapes-1.md#placementtype) | no |  | The Amazon EC2 Availability Zone for the cluster. |
| `KeepJobFlowAliveWhenNoSteps` | boolean | no |  | Specifies whether the cluster should remain available after completing all steps. |
| `TerminationProtected` | boolean | no |  | Specifies whether the Amazon EC2 instances in the cluster are protected from termination by API calls, user intervention, or in the event of a job-flow error. |
| `UnhealthyNodeReplacement` | boolean | no |  | Indicates whether Amazon EMR should gracefully replace core nodes that have degraded within the cluster. |
| `HadoopVersion` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Hadoop version for the cluster. |

### KerberosAttributes

- Kind: structure
- Attributes for Kerberos configuration when Kerberos authentication is enabled using a security configuration. For more information see [Use Kerberos Authentication](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-kerberos.html) in the Amazon EMR Management Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Realm` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Kerberos realm to which all nodes in a cluster belong. For example, `EC2.INTERNAL`. |
| `KdcAdminPassword` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The password used within the cluster for the kadmin service on the cluster-dedicated KDC, which maintains Kerberos principals, password policies, and keytabs for the cluster. |
| `CrossRealmTrustPrincipalPassword` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Required only when establishing a cross-realm trust with a KDC in a different realm. The cross-realm principal password, which must be identical across realms. |
| `ADDomainJoinUser` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Required only when establishing a cross-realm trust with an Active Directory domain. A user with sufficient privileges to join resources to the domain. |
| `ADDomainJoinPassword` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Active Directory password for `ADDomainJoinUser`. |

### KeyValue

- Kind: structure
- A key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of a key-value pair. |
| `Value` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The value part of the identified key. |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `system-logs` |  |
| `application-logs` |  |
| `persistent-ui-logs` |  |

### LogUploadPolicyValue

- Kind: enum

| Value | Description |
|---|---|
| `emr-managed` |  |
| `on-customer-s3only` |  |
| `disabled` |  |

### ManagedScalingPolicy

- Kind: structure
- Managed scaling policy for an Amazon EMR cluster. The policy specifies the limits for resources that can be added or terminated from a cluster. The policy only applies to the core and task nodes. The master node cannot be scaled after initial configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeLimits` | [ComputeLimits](shapes-1.md#computelimits) | no |  | The Amazon EC2 unit limits for a managed scaling policy. The managed scaling activity of a cluster is not allowed to go above or below these limits. The limit only applies to the core and task nodes. The master node cannot be scaled after initial configuration. |
| `UtilizationPerformanceIndex` | integer | no | range 1..100 | An integer value that represents an advanced scaling strategy. Setting a higher value optimizes for performance. Setting a lower value optimizes for resource conservation. Setting the value to 50 balances performance and resource conservation. Possible values are 1, 25, 50, 75, and 100. |
| `ScalingStrategy` | [ScalingStrategy](shapes-1.md#scalingstrategy) | no |  | Determines whether a custom scaling utilization performance index can be set. Possible values include ADVANCED or DEFAULT. |

### MarketType

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `SPOT` |  |

### MetricDimension

- Kind: structure
- A CloudWatch dimension, which is specified using a `Key` (known as a `Name` in CloudWatch), `Value` pair. By default, Amazon EMR uses one dimension whose `Key` is `JobFlowID` and `Value` is a variable representing the cluster ID, which is `${emr.clusterId}`. This enables the rule to bootstrap when the cluster ID becomes available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The dimension name. |
| `Value` | string | no |  | The dimension value. |

### MonitoringConfiguration

- Kind: structure
- Contains CloudWatch log configuration and S3 logging configuration metadata and settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogConfiguration` | [CloudWatchLogConfiguration](shapes-1.md#cloudwatchlogconfiguration) | no |  | CloudWatch log configuration settings and metadata that specify settings like log files to monitor and where to send them. |
| `S3LoggingConfiguration` | [S3LoggingConfiguration](shapes-1.md#s3loggingconfiguration) | no |  | S3 logging configuration that controls how different types of logs (system logs, application logs, and persistent UI logs) are uploaded to S3. Each log type can be configured with a specific upload policy. |

### NotebookExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `START_PENDING` |  |
| `STARTING` |  |
| `RUNNING` |  |
| `FINISHING` |  |
| `FINISHED` |  |
| `FAILING` |  |
| `FAILED` |  |
| `STOP_PENDING` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### NotebookExecutionSummary

- Kind: structure
- Details for a notebook execution. The details include information such as the unique ID and status of the notebook execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookExecutionId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the notebook execution. |
| `EditorId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the editor associated with the notebook execution. |
| `NotebookExecutionName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the notebook execution. |
| `Status` | [NotebookExecutionStatus](shapes-1.md#notebookexecutionstatus) | no |  | The status of the notebook execution.<br>- `START_PENDING` indicates that the cluster has received the execution request but execution has not begun.<br>- `STARTING` indicates that the execution is starting on the cluster.<br>- `RUNNING` indicates that the execution is being processed by the cluster.<br>- `FINISHING` indicates that execution processing is in the final stages.<br>- `FINISHED` indicates that the execution has completed without error.<br>- `FAILING` indicates that the execution is failing and will not finish successfully.<br>- `FAILED` indicates that the execution failed.<br>- `STOP_PENDING` indicates that the cluster has received a `StopNotebookExecution` request and the stop is pending.<br>- `STOPPING` indicates that the cluster is in the process of stopping the execution as a result of a `StopNotebookExecution` request.<br>- `STOPPED` indicates that the execution stopped because of a `StopNotebookExecution` request. |
| `StartTime` | timestamp | no |  | The timestamp when notebook execution started. |
| `EndTime` | timestamp | no |  | The timestamp when notebook execution started. |
| `NotebookS3Location` | [NotebookS3LocationForOutput](shapes-1.md#notebooks3locationforoutput) | no |  | The Amazon S3 location that stores the notebook execution input. |
| `ExecutionEngineId` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique ID of the execution engine for the notebook execution. |

### NotebookS3LocationForOutput

- Kind: structure
- The Amazon S3 location that stores the notebook execution input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 bucket that stores the notebook execution input. |
| `Key` | string | no | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | The key to the Amazon S3 location that stores the notebook execution input. |

### NotebookS3LocationFromInput

- Kind: structure
- The Amazon S3 location that stores the notebook execution input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 bucket that stores the notebook execution input. |
| `Key` | string | no | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | The key to the Amazon S3 location that stores the notebook execution input. |

### OSRelease

- Kind: structure
- The Amazon Linux release specified for a cluster in the RunJobFlow request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | string | no |  | The Amazon Linux release specified for a cluster in the RunJobFlow request. The format is as shown in [Amazon Linux 2 Release Notes](https://docs.aws.amazon.com/AL2/latest/relnotes/relnotes-20220218.html). For example, 2.0.20220218.1. |

### OnClusterAppUIType

- Kind: enum

| Value | Description |
|---|---|
| `SparkHistoryServer` |  |
| `YarnTimelineService` |  |
| `TezUI` |  |
| `ApplicationMaster` |  |
| `JobHistoryServer` |  |
| `ResourceManager` |  |

### OnDemandCapacityReservationOptions

- Kind: structure
- Describes the strategy for using unused Capacity Reservations for fulfilling On-Demand capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageStrategy` | [OnDemandCapacityReservationUsageStrategy](shapes-1.md#ondemandcapacityreservationusagestrategy) | no |  | Indicates whether to use unused Capacity Reservations for fulfilling On-Demand capacity.<br>If you specify `use-capacity-reservations-first`, the fleet uses unused Capacity Reservations to fulfill On-Demand capacity up to the target On-Demand capacity. If multiple instance pools have unused Capacity Reservations, the On-Demand allocation strategy (`lowest-price`) is applied. If the number of unused Capacity Reservations is less than the On-Demand target capacity, the remaining On-Demand target capacity is launched according to the On-Demand allocation strategy (`lowest-price`).<br>If you do not specify a value, the fleet fulfills the On-Demand capacity according to the chosen On-Demand allocation strategy. |
| `CapacityReservationPreference` | [OnDemandCapacityReservationPreference](shapes-1.md#ondemandcapacityreservationpreference) | no |  | Indicates the instance's Capacity Reservation preferences. Possible preferences include:<br>- `open` - The instance can run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone).<br>- `none` - The instance avoids running in a Capacity Reservation even if one is available. The instance runs as an On-Demand Instance. |
| `CapacityReservationResourceGroupArn` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the Capacity Reservation resource group in which to run the instance. |

### OnDemandCapacityReservationPreference

- Kind: enum

| Value | Description |
|---|---|
| `open` |  |
| `none` |  |

### OnDemandCapacityReservationUsageStrategy

- Kind: enum

| Value | Description |
|---|---|
| `use-capacity-reservations-first` |  |

### OnDemandProvisioningAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `lowest-price` |  |
| `prioritized` |  |

### OnDemandProvisioningSpecification

- Kind: structure
- The launch specification for On-Demand Instances in the instance fleet, which determines the allocation strategy.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions. On-Demand Instances allocation strategy is available in Amazon EMR releases 5.12.1 and later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [OnDemandProvisioningAllocationStrategy](shapes-1.md#ondemandprovisioningallocationstrategy) | yes |  | Specifies the strategy to use in launching On-Demand instance fleets. Available options are `lowest-price` and `prioritized`. `lowest-price` specifies to launch the instances with the lowest price first, and `prioritized` specifies that Amazon EMR should launch the instances with the highest priority first. The default is `lowest-price`. |
| `CapacityReservationOptions` | [OnDemandCapacityReservationOptions](shapes-1.md#ondemandcapacityreservationoptions) | no |  | The launch specification for On-Demand instances in the instance fleet, which determines the allocation strategy. |

### OnDemandResizingSpecification

- Kind: structure
- The resize specification for On-Demand Instances in the instance fleet, which contains the resize timeout period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeoutDurationMinutes` | integer | no | range 0.. | On-Demand resize timeout in minutes. If On-Demand Instances are not provisioned within this time, the resize workflow stops. The minimum value is 5 minutes, and the maximum value is 10,080 minutes (7 days). The timeout applies to all resize workflows on the Instance Fleet. The resize could be triggered by Amazon EMR Managed Scaling or by the customer (via Amazon EMR Console, Amazon EMR CLI modify-instance-fleet or Amazon EMR SDK ModifyInstanceFleet API) or by Amazon EMR due to Amazon EC2 Spot Reclamation. |
| `AllocationStrategy` | [OnDemandProvisioningAllocationStrategy](shapes-1.md#ondemandprovisioningallocationstrategy) | no |  | Specifies the allocation strategy to use to launch On-Demand instances during a resize. The default is `lowest-price`. |
| `CapacityReservationOptions` | [OnDemandCapacityReservationOptions](shapes-1.md#ondemandcapacityreservationoptions) | no |  |  |

### OutputNotebookFormat

- Kind: enum

| Value | Description |
|---|---|
| `HTML` |  |

### OutputNotebookS3LocationForOutput

- Kind: structure
- The Amazon S3 location that stores the notebook execution output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 bucket that stores the notebook execution output. |
| `Key` | string | no | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | The key to the Amazon S3 location that stores the notebook execution output. |

### OutputNotebookS3LocationFromInput

- Kind: structure
- The Amazon S3 location that stores the notebook execution output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 bucket that stores the notebook execution output. |
| `Key` | string | no | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | The key to the Amazon S3 location that stores the notebook execution output. |

### PersistentAppUIType

- Kind: enum

| Value | Description |
|---|---|
| `SHS` |  |
| `TEZ` |  |
| `YTS` |  |

### PlacementGroupConfig

- Kind: structure
- Placement group configuration for an Amazon EMR cluster. The configuration specifies the placement strategy that can be applied to instance roles during cluster creation.<br>To use this configuration, consider attaching managed policy AmazonElasticMapReducePlacementGroupPolicy to the Amazon EMR role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceRole` | [InstanceRoleType](shapes-1.md#instanceroletype) | yes |  | Role of the instance in the cluster.<br>Starting with Amazon EMR release 5.23.0, the only supported instance role is `MASTER`. |
| `PlacementStrategy` | [PlacementGroupStrategy](shapes-1.md#placementgroupstrategy) | no |  | Amazon EC2 Placement Group strategy associated with instance role.<br>Starting with Amazon EMR release 5.23.0, the only supported placement strategy is `SPREAD` for the `MASTER` instance role. |

### PlacementGroupStrategy

- Kind: enum

| Value | Description |
|---|---|
| `SPREAD` |  |
| `PARTITION` |  |
| `CLUSTER` |  |
| `NONE` |  |

### PlacementType

- Kind: structure
- The Amazon EC2 Availability Zone configuration of the cluster (job flow).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EC2 Availability Zone for the cluster. `AvailabilityZone` is used for uniform instance groups, while `AvailabilityZones` (plural) is used for instance fleets. |
| `AvailabilityZones` | list<string> | no |  | When multiple Availability Zones are specified, Amazon EMR evaluates them and launches instances in the optimal Availability Zone. `AvailabilityZones` is used for instance fleets, while `AvailabilityZone` (singular) is used for uniform instance groups.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions. |

### PortRange

- Kind: structure
- A list of port ranges that are permitted to allow inbound traffic from all public IP addresses. To specify a single port, use the same value for `MinRange` and `MaxRange`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinRange` | integer | yes | range -1..65535 | The smallest port number in a specified range of port numbers. |
| `MaxRange` | integer | no | range -1..65535 | The smallest port number in a specified range of port numbers. |

### ProfilerType

- Kind: enum

| Value | Description |
|---|---|
| `SHS` |  |
| `TEZUI` |  |
| `YTS` |  |

### ReconfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `OVERWRITE` |  |
| `MERGE` |  |

### ReleaseLabelFilter

- Kind: structure
- The release label filters by application or version prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no |  | Optional release label version prefix filter. For example, `emr-5`. |
| `Application` | string | no |  | Optional release label application filter. For example, `spark@2.1.0`. |

### RepoUpgradeOnBoot

- Kind: enum

| Value | Description |
|---|---|
| `SECURITY` |  |
| `NONE` |  |

### S3LoggingConfiguration

- Kind: structure
- Configuration for S3 logging behavior in EMR clusters. Defines how different types of logs are uploaded to S3 based on the specified upload policies for each log type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogTypeUploadPolicy` | map<[LogType](shapes-1.md#logtype), [LogUploadPolicyValue](shapes-1.md#loguploadpolicyvalue)> | no |  | A map that specifies the upload policy for each log type. The key is the log type, and the value is the upload policy.<br>Valid log types:<br>- `system-logs`: EMR Daemon logs.<br>- `application-logs`: Framework logs from Hadoop, Spark, Hive and other applications running on the cluster.<br>- `persistent-ui-logs`: Logs required for persistent application UIs such as Spark History Server and Tez UI.<br>Valid upload policies:<br>- `emr-managed`: Standard behavior. Logs are uploaded to S3 bucket as configured in your LogUri, with certain logs retained by the service for operational support and troubleshooting purposes.<br>- `on-customer-s3only`: Logs are uploaded only to the customer-specified S3 bucket. This requires you to specify a LogUri when creating the cluster. Persistent-ui-logs cannot have on-customer-s3only policy. Allowed policies for persistent-ui-logs are emr-managed and disabled.<br>- `disabled`: No S3 upload for this log type. |

### S3MonitoringConfiguration

- Kind: structure
- The Amazon S3 configuration for monitoring log publishing. You can configure your step to send log information to Amazon S3. When it's specified, it takes precedence over the cluster's logging configuration. If you don't specify this configuration entirely, or omit individual fields, EMR falls back to cluster-level logging behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogUri` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 destination URI for log publishing. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The KMS key ARN to encrypt the logs published to the given Amazon S3 destination. |

### ScaleDownBehavior

- Kind: enum

| Value | Description |
|---|---|
| `TERMINATE_AT_INSTANCE_HOUR` |  |
| `TERMINATE_AT_TASK_COMPLETION` |  |

### ScalingAction

- Kind: structure
- The type of adjustment the automatic scaling activity makes when triggered, and the periodicity of the adjustment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Market` | [MarketType](shapes-1.md#markettype) | no |  | Not available for instance groups. Instance groups use the market type specified for the group. |
| `SimpleScalingPolicyConfiguration` | [SimpleScalingPolicyConfiguration](shapes-1.md#simplescalingpolicyconfiguration) | yes |  | The type of adjustment the automatic scaling activity makes when triggered, and the periodicity of the adjustment. |

### ScalingConstraints

- Kind: structure
- The upper and lower Amazon EC2 instance limits for an automatic scaling policy. Automatic scaling activities triggered by automatic scaling rules will not cause an instance group to grow above or below these limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | integer | yes |  | The lower boundary of Amazon EC2 instances in an instance group below which scaling activities are not allowed to shrink. Scale-in activities will not terminate instances below this boundary. |
| `MaxCapacity` | integer | yes |  | The upper boundary of Amazon EC2 instances in an instance group beyond which scaling activities are not allowed to grow. Scale-out activities will not add instances beyond this boundary. |

### ScalingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `ADVANCED` |  |

### ScriptBootstrapActionConfig

- Kind: structure
- Configuration of the script to run during a bootstrap action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Location in Amazon S3 of the script to run during a bootstrap action. |
| `Args` | list<string> | no |  | A list of command line arguments to pass to the bootstrap action script. |

### SecurityConfigurationSummary

- Kind: structure
- The creation date and time, and name, of a security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the security configuration. |
| `CreationDateTime` | timestamp | no |  | The date and time the security configuration was created. |

### SessionCloudWatchLoggingConfiguration

- Kind: structure
- The CloudWatch Logs configuration for a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether CloudWatch Logs is enabled for the session. |
| `LogGroup` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the log group where session logs are published. |
| `LogStreamNamePrefix` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The prefix applied to the log stream name where session logs are published. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the logs published to CloudWatch Logs. |
| `LogTypes` | map<string, list<string>> | no |  | A map of log component names (for example, `SPARK_DRIVER`, `SPARK_EXECUTOR`) to the list of log types to publish for that component (for example, `stdout`, `stderr`). |

### SessionManagedLoggingConfiguration

- Kind: structure
- The Amazon EMR-managed logging configuration for a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether Amazon EMR-managed logging is enabled for the session. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the managed logs. |

### SessionMappingDetail

- Kind: structure
- Details for an Amazon EMR Studio session mapping including creation time, user or group ID, Studio ID, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `IdentityId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The globally unique identifier (GUID) of the user or group. |
| `IdentityName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the user or group. For more information, see [UserName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserName) and [DisplayName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-DisplayName) in the IAM Identity Center Identity Store API Reference. |
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | no |  | Specifies whether the identity mapped to the Amazon EMR Studio is a user or a group. |
| `SessionPolicyArn` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the session policy associated with the user or group. |
| `CreationTime` | timestamp | no |  | The time the session mapping was created. |
| `LastModifiedTime` | timestamp | no |  | The time the session mapping was last modified. |

### SessionMappingSummary

- Kind: structure
- Details for an Amazon EMR Studio session mapping. The details do not include the time the session mapping was last modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `IdentityId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The globally unique identifier (GUID) of the user or group from the IAM Identity Center Identity Store. |
| `IdentityName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the user or group. For more information, see [UserName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserName) and [DisplayName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-DisplayName) in the IAM Identity Center Identity Store API Reference. |
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | no |  | Specifies whether the identity mapped to the Amazon EMR Studio is a user or a group. |
| `SessionPolicyArn` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the session policy associated with the user or group. |
| `CreationTime` | timestamp | no |  | The time the session mapping was created. |

### SessionMonitoringConfiguration

- Kind: structure
- The monitoring configuration for a session. Controls where session logs are published.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLoggingConfiguration` | [SessionCloudWatchLoggingConfiguration](shapes-1.md#sessioncloudwatchloggingconfiguration) | no |  | The CloudWatch Logs configuration for the session. |
| `ManagedLoggingConfiguration` | [SessionManagedLoggingConfiguration](shapes-1.md#sessionmanagedloggingconfiguration) | no |  | The Amazon EMR-managed logging configuration for the session. |
| `S3LoggingConfiguration` | [SessionS3LoggingConfiguration](shapes-1.md#sessions3loggingconfiguration) | no |  | The Amazon S3 logging configuration for the session. |

### SessionS3LoggingConfiguration

- Kind: structure
- The Amazon S3 logging configuration for a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether Amazon S3 logging is enabled for the session. |
| `LogUri` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 destination URI where session logs are published. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt logs published to Amazon S3. |
| `LogTypes` | map<string, list<string>> | no |  | A map of log component names (for example, `SPARK_DRIVER`, `SPARK_EXECUTOR`) to the list of log types to publish for that component (for example, `stdout`, `stderr`). |

### SessionState

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `STARTING` |  |
| `STARTED` |  |
| `IDLE` |  |
| `BUSY` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `FAILED` |  |

### ShrinkPolicy

- Kind: structure
- Policy for customizing shrink operations. Allows configuration of decommissioning timeout and targeted instance shrinking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecommissionTimeout` | integer | no |  | The desired timeout for decommissioning an instance. Overrides the default YARN decommissioning timeout. |
| `InstanceResizePolicy` | [InstanceResizePolicy](shapes-1.md#instanceresizepolicy) | no |  | Custom policy for requesting termination protection or termination of specific instances when shrinking an instance group. |

### SimpleScalingPolicyConfiguration

- Kind: structure
- An automatic scaling configuration, which describes how the policy adds or removes instances, the cooldown period, and the number of Amazon EC2 instances that will be added each time the CloudWatch metric alarm condition is satisfied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdjustmentType` | [AdjustmentType](shapes-1.md#adjustmenttype) | no |  | The way in which Amazon EC2 instances are added (if `ScalingAdjustment` is a positive number) or terminated (if `ScalingAdjustment` is a negative number) each time the scaling activity is triggered. `CHANGE_IN_CAPACITY` is the default. `CHANGE_IN_CAPACITY` indicates that the Amazon EC2 instance count increments or decrements by `ScalingAdjustment`, which should be expressed as an integer. `PERCENT_CHANGE_IN_CAPACITY` indicates the instance count increments or decrements by the percentage specified by `ScalingAdjustment`, which should be expressed as an integer. For example, 20 indicates an increase in 20% increments of cluster capacity. `EXACT_CAPACITY` indicates the scaling activity results in an instance group with the number of Amazon EC2 instances specified by `ScalingAdjustment`, which should be expressed as a positive integer. |
| `ScalingAdjustment` | integer | yes |  | The amount by which to scale in or scale out, based on the specified `AdjustmentType`. A positive value adds to the instance group's Amazon EC2 instance count while a negative number removes instances. If `AdjustmentType` is set to `EXACT_CAPACITY`, the number should only be a positive integer. If `AdjustmentType` is set to `PERCENT_CHANGE_IN_CAPACITY`, the value should express the percentage as an integer. For example, -20 indicates a decrease in 20% increments of cluster capacity. |
| `CoolDown` | integer | no |  | The amount of time, in seconds, after a scaling activity completes before any further trigger-related scaling activities can start. The default value is 0. |

### SimplifiedApplication

- Kind: structure
- The returned release label application names or versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The returned release label application name. For example, `hadoop`. |
| `Version` | string | no |  | The returned release label application version. For example, `3.2.1`. |

### SpotProvisioningAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `capacity-optimized` |  |
| `price-capacity-optimized` |  |
| `lowest-price` |  |
| `diversified` |  |
| `capacity-optimized-prioritized` |  |

### SpotProvisioningSpecification

- Kind: structure
- The launch specification for Spot Instances in the instance fleet, which determines the defined duration, provisioning timeout behavior, and allocation strategy.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions. Spot Instance allocation strategy is available in Amazon EMR releases 5.12.1 and later.<br>Note:<br>Spot Instances with a defined duration (also known as Spot blocks) are no longer available to new customers from July 1, 2021. For customers who have previously used the feature, we will continue to support Spot Instances with a defined duration until December 31, 2022.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeoutDurationMinutes` | integer | yes | range 0.. | The Spot provisioning timeout period in minutes. If Spot Instances are not provisioned within this time period, the `TimeOutAction` is taken. Minimum value is 5 and maximum value is 1440. The timeout applies only during initial provisioning, when the cluster is first created. |
| `TimeoutAction` | [SpotProvisioningTimeoutAction](shapes-1.md#spotprovisioningtimeoutaction) | yes |  | The action to take when `TargetSpotCapacity` has not been fulfilled when the `TimeoutDurationMinutes` has expired; that is, when all Spot Instances could not be provisioned within the Spot provisioning timeout. Valid values are `TERMINATE_CLUSTER` and `SWITCH_TO_ON_DEMAND`. SWITCH_TO_ON_DEMAND specifies that if no Spot Instances are available, On-Demand Instances should be provisioned to fulfill any remaining Spot capacity. |
| `BlockDurationMinutes` | integer | no | range 0.. | The defined duration for Spot Instances (also known as Spot blocks) in minutes. When specified, the Spot Instance does not terminate before the defined duration expires, and defined duration pricing for Spot Instances applies. Valid values are 60, 120, 180, 240, 300, or 360. The duration period starts as soon as a Spot Instance receives its instance ID. At the end of the duration, Amazon EC2 marks the Spot Instance for termination and provides a Spot Instance termination notice, which gives the instance a two-minute warning before it terminates.<br>Note:<br>Spot Instances with a defined duration (also known as Spot blocks) are no longer available to new customers from July 1, 2021. For customers who have previously used the feature, we will continue to support Spot Instances with a defined duration until December 31, 2022. |
| `AllocationStrategy` | [SpotProvisioningAllocationStrategy](shapes-1.md#spotprovisioningallocationstrategy) | no |  | Specifies one of the following strategies to launch Spot Instance fleets: `capacity-optimized`, `price-capacity-optimized`, `lowest-price`, or `diversified`, and `capacity-optimized-prioritized`. For more information on the provisioning strategies, see [Allocation strategies for Spot Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html) in the Amazon EC2 User Guide for Linux Instances.<br>Note:<br>When you launch a Spot Instance fleet with the old console, it automatically launches with the `capacity-optimized` strategy. You can't change the allocation strategy from the old console. |

### SpotProvisioningTimeoutAction

- Kind: enum

| Value | Description |
|---|---|
| `SWITCH_TO_ON_DEMAND` |  |
| `TERMINATE_CLUSTER` |  |

### SpotResizingSpecification

- Kind: structure
- The resize specification for Spot Instances in the instance fleet, which contains the resize timeout period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeoutDurationMinutes` | integer | no | range 0.. | Spot resize timeout in minutes. If Spot Instances are not provisioned within this time, the resize workflow will stop provisioning of Spot instances. Minimum value is 5 minutes and maximum value is 10,080 minutes (7 days). The timeout applies to all resize workflows on the Instance Fleet. The resize could be triggered by Amazon EMR Managed Scaling or by the customer (via Amazon EMR Console, Amazon EMR CLI modify-instance-fleet or Amazon EMR SDK ModifyInstanceFleet API) or by Amazon EMR due to Amazon EC2 Spot Reclamation. |
| `AllocationStrategy` | [SpotProvisioningAllocationStrategy](shapes-1.md#spotprovisioningallocationstrategy) | no |  | Specifies the allocation strategy to use to launch Spot instances during a resize. If you run Amazon EMR releases 6.9.0 or higher, the default is `price-capacity-optimized`. If you run Amazon EMR releases 6.8.0 or lower, the default is `capacity-optimized`. |

### Statistic

- Kind: enum

| Value | Description |
|---|---|
| `SAMPLE_COUNT` |  |
| `AVERAGE` |  |
| `SUM` |  |
| `MINIMUM` |  |
| `MAXIMUM` |  |

### StepAdditionalInfo

- Kind: structure
- Additional information about a step's execution, available after the step has started running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceManagerApplicationIds` | list<string> | no |  | The YARN application IDs associated with the step. |
| `ResourceManager` | string | no |  | The address of the YARN resource manager that processed the step. |

### StepCancellationOption

- Kind: enum

| Value | Description |
|---|---|
| `SEND_INTERRUPT` |  |
| `TERMINATE_PROCESS` |  |

### StepExecutionState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `CONTINUE` |  |
| `COMPLETED` |  |
| `CANCELLED` |  |
| `FAILED` |  |
| `INTERRUPTED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/emr/service/2009-03-31/emr-2009-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Source inconsistency: the model documentation of `BlockPublicAccessConfiguration.Classification` says "The classification within a configuration."; the Amazon EMR API Reference (BlockPublicAccessConfiguration) (https://docs.aws.amazon.com/emr/latest/APIReference/API_BlockPublicAccessConfiguration.html, retrieved 2026-12-19) states "When `BlockPublicSecurityGroupRules` is set to `true`, Amazon EMR prevents cluster creation if one of the cluster's security groups has a rule that allows inbound traffic from 0.0.0.0/0 or ::/0 on a port, unless the port is specified as an exception using `PermittedPublicSecurityGroupRuleRanges`."; the Contents section of that page and the request syntax of `PutBlockPublicAccessConfiguration` (https://docs.aws.amazon.com/emr/latest/APIReference/API_PutBlockPublicAccessConfiguration.html, retrieved 2026-12-19) list only `BlockPublicSecurityGroupRules` and `PermittedPublicSecurityGroupRuleRanges` for this structure, while the model also defines `Classification`, `Configurations` and `Properties` on it, with the same text as the members of the model's `Configuration` structure. The table keeps the model text.

## Related

- [README](README.md)
