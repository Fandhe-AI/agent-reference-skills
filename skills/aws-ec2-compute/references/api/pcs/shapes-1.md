---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json
---

# AWS Parallel Computing Service data types (pcs)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `pcs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json#L4558-L4568 (shape `SchedulerType`, lines 4558-4568 of the model file, verbatim):

```json
    "com.amazonaws.pcs#SchedulerType": {
      "type": "enum",
      "members": {
        "SLURM": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SLURM"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform the action.<br>Examples<br>- The launch template instance profile doesn't pass `iam:PassRole` verification.<br>- There is a mismatch between the account ID and cluster ID.<br>- The cluster ID doesn't exist.<br>- The EC2 instance isn't present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Accounting

- Kind: structure
- The accounting configuration includes configurable settings for Slurm accounting. It's a property of the ClusterSlurmConfiguration object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultPurgeTimeInDays` | integer | no | range -1..10000 | The default value for all purge settings for `slurmdbd.conf`. For more information, see the [slurmdbd.conf documentation at SchedMD](https://slurm.schedmd.com/slurmdbd.conf.html).<br>The default value for `defaultPurgeTimeInDays` is `-1`.<br>A value of `-1` means there is no purge time and records persist as long as the cluster exists.<br>Important:<br>`0` isn't a valid value. |
| `mode` | [AccountingMode](shapes-1.md#accountingmode) | yes |  | The default value for `mode` is `NONE`. A value of `STANDARD` means Slurm accounting is enabled. |

### AccountingMode

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `NONE` |  |

### AccountingRequest

- Kind: structure
- The accounting configuration includes configurable settings for Slurm accounting. It's a property of the ClusterSlurmConfiguration object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultPurgeTimeInDays` | integer | no | range -1..10000 | The default value for all purge settings for `slurmdbd.conf`. For more information, see the [slurmdbd.conf documentation at SchedMD](https://slurm.schedmd.com/slurmdbd.conf.html).<br>The default value for `defaultPurgeTimeInDays` is `-1`.<br>A value of `-1` means there is no purge time and records persist as long as the cluster exists.<br>Important:<br>`0` isn't a valid value. |
| `mode` | [AccountingMode](shapes-1.md#accountingmode) | yes |  | The default value for `mode` is `NONE`. A value of `STANDARD` means Slurm accounting is enabled. |

### CgroupCustomSetting

- Kind: structure
- Additional settings that directly map to Cgroup settings.<br>Important:<br>PCS supports a subset of Cgroup settings. For more information, see [Configuring custom Cgroup settings in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/cgroup-custom-settings.html) in the PCS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parameterName` | string | yes |  | PCS supports custom Cgroup settings for clusters. For more information, see [Configuring custom Cgroup settings in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/cgroup-custom-settings.html) in the PCS User Guide. |
| `parameterValue` | string | yes |  | The values for the configured Cgroup settings. |

### Cluster

- Kind: structure
- The cluster resource and configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name that identifies the cluster. |
| `id` | string | yes |  | The generated unique ID of the cluster. |
| `arn` | string | yes |  | The unique Amazon Resource Name (ARN) of the cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | yes |  | The provisioning status of the cluster.<br>Note:<br>The provisioning status doesn't indicate the overall health of the cluster.<br>Important:<br>The resource enters the `SUSPENDING` and `SUSPENDED` states when the scheduler is beyond end of life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if its status is `SUSPENDED`. For more information, see [Frequently asked questions about Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions_faq.html) in the PCS User Guide. |
| `createdAt` | timestamp | yes |  | The date and time the resource was created. |
| `modifiedAt` | timestamp | yes |  | The date and time the resource was modified. |
| `scheduler` | [Scheduler](shapes-1.md#scheduler) | yes |  |  |
| `size` | [Size](shapes-1.md#size) | yes |  | The size of the cluster.<br>- `SMALL`: 32 compute nodes and 256 jobs<br>- `MEDIUM`: 512 compute nodes and 8192 jobs<br>- `LARGE`: 2048 compute nodes and 16,384 jobs |
| `slurmConfiguration` | [ClusterSlurmConfiguration](shapes-1.md#clusterslurmconfiguration) | no |  | Additional options related to the Slurm scheduler. |
| `networking` | [Networking](shapes-1.md#networking) | yes |  |  |
| `endpoints` | list<[Endpoint](shapes-1.md#endpoint)> | no |  | The list of endpoints available for interaction with the scheduler. |
| `errorInfo` | list<[ErrorInfo](shapes-1.md#errorinfo)> | no |  | The list of errors that occurred during cluster provisioning. |

### ClusterSlurmConfiguration

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleDownIdleTimeInSeconds` | integer | no | range 1..10000000 | The time (in seconds) before an idle node is scaled down.<br>Default: `600` |
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |
| `slurmdbdCustomSettings` | list<[SlurmdbdCustomSetting](shapes-1.md#slurmdbdcustomsetting)> | no |  | Additional SlurmDBD-specific configuration that directly maps to SlurmDBD settings. |
| `cgroupCustomSettings` | list<[CgroupCustomSetting](shapes-1.md#cgroupcustomsetting)> | no |  | Additional Cgroup-specific configuration that directly maps to Cgroup settings. |
| `jobSubmitPlugins` | list<[JobSubmitPlugin](shapes-1.md#jobsubmitplugin)> | no | length 0..1 | The job submit plugins to run on the cluster controller. Use job submit plugins to execute custom scripts during job submission and job modification to validate or modify the job's configuration. Custom scripts can accept or reject jobs based on their configuration or modify the configuration before job execution. |
| `authKey` | [SlurmAuthKey](shapes-1.md#slurmauthkey) | no |  | The shared Slurm key for authentication, also known as the cluster secret. |
| `jwtAuth` | [JwtAuth](shapes-1.md#jwtauth) | no |  | The JWT authentication configuration for Slurm REST API access. |
| `accounting` | [Accounting](shapes-1.md#accounting) | no |  | The accounting configuration includes configurable settings for Slurm accounting. |
| `slurmRest` | [SlurmRest](shapes-1.md#slurmrest) | no |  | The Slurm REST API configuration for the cluster. |

### ClusterSlurmConfigurationRequest

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleDownIdleTimeInSeconds` | integer | no | range 1..10000000 | The time (in seconds) before an idle node is scaled down.<br>Default: `600` |
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |
| `slurmdbdCustomSettings` | list<[SlurmdbdCustomSetting](shapes-1.md#slurmdbdcustomsetting)> | no |  | Additional SlurmDBD-specific configuration that directly maps to SlurmDBD settings. |
| `cgroupCustomSettings` | list<[CgroupCustomSetting](shapes-1.md#cgroupcustomsetting)> | no |  | Additional Cgroup-specific configuration that directly maps to Cgroup settings. |
| `jobSubmitPlugins` | list<[JobSubmitPlugin](shapes-1.md#jobsubmitplugin)> | no | length 0..1 | The job submit plugins to run on the cluster controller. Use job submit plugins to execute custom scripts during job submission and job modification to validate or modify the job's configuration. Custom scripts can accept or reject jobs based on their configuration or modify the configuration before job execution. |
| `accounting` | [AccountingRequest](shapes-1.md#accountingrequest) | no |  | The accounting configuration includes configurable settings for Slurm accounting. |
| `slurmRest` | [SlurmRestRequest](shapes-1.md#slurmrestrequest) | no |  | The Slurm REST API configuration for the cluster. |

### ClusterStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `SUSPENDING` |  |
| `SUSPENDED` |  |
| `RESUMING` |  |

### ClusterSummary

- Kind: structure
- The object returned by the `ListClusters` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name that identifies the cluster. |
| `id` | string | yes |  | The generated unique ID of the cluster. |
| `arn` | string | yes |  | The unique Amazon Resource Name (ARN) of the cluster. |
| `createdAt` | timestamp | yes |  | The date and time the resource was created. |
| `modifiedAt` | timestamp | yes |  | The date and time the resource was modified. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | yes |  | The provisioning status of the cluster.<br>Note:<br>The provisioning status doesn't indicate the overall health of the cluster.<br>Important:<br>The resource enters the `SUSPENDING` and `SUSPENDED` states when the scheduler is beyond end of life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if its status is `SUSPENDED`. For more information, see [Frequently asked questions about Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions_faq.html) in the PCS User Guide. |

### ComputeNodeGroup

- Kind: structure
- A compute node group associated with a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amiId` | string | no | pattern `^ami-[a-z0-9]+$` | The ID of the Amazon Machine Image (AMI) that PCS uses to launch instances. If not present, PCS uses the AMI ID specified in the custom launch template. |
| `securityGroupIds` | list<string> | no |  | The IDs of the EC2 security groups configured directly on the compute node group. PCS uses these security groups instead of the security groups in the custom launch template. This value isn't present if security groups aren't configured directly on the compute node group. In that case, PCS uses the security groups in the custom launch template. |
| `sshKeyName` | string | no | length 1..255 | The name of the EC2 key pair configured directly on the compute node group. PCS uses this key pair instead of the key pair in the custom launch template. This value isn't present if a key pair isn't configured directly on the compute node group. In that case, PCS uses the key pair in the custom launch template, if one is specified. |
| `name` | string | yes | length 3..25; pattern `^(?!pcs_)^[A-Za-z][A-Za-z0-9-]+$` | The name that identifies the compute node group. |
| `id` | string | yes |  | The generated unique ID of the compute node group. |
| `arn` | string | yes |  | The unique Amazon Resource Name (ARN) of the compute node group. |
| `clusterId` | string | yes |  | The ID of the cluster of the compute node group. |
| `createdAt` | timestamp | yes |  | The date and time the resource was created. |
| `modifiedAt` | timestamp | yes |  | The date and time the resource was modified. |
| `status` | [ComputeNodeGroupStatus](shapes-1.md#computenodegroupstatus) | yes |  | The provisioning status of the compute node group.<br>Note:<br>The provisioning status doesn't indicate the overall health of the compute node group.<br>Important:<br>The resource enters the `SUSPENDING` and `SUSPENDED` states when the scheduler is beyond end of life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if its status is `SUSPENDED`. For more information, see [Frequently asked questions about Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions_faq.html) in the PCS User Guide. |
| `subnetIds` | list<string> | yes | length 1.. | The list of subnet IDs where instances are provisioned by the compute node group. The subnets must be in the same VPC as the cluster. |
| `purchaseOption` | [PurchaseOption](shapes-1.md#purchaseoption) | no |  | Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances, Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For more information, see [Amazon EC2 billing and purchasing options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html) in the Amazon Elastic Compute Cloud User Guide. For more information about PCS support for Capacity Blocks, see [Using Amazon EC2 Capacity Blocks for ML with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-blocks.html) in the PCS User Guide. For more information about PCS support for interruptible capacity reservations, see [Using I-ODCRs with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-iodcr.html) in the PCS User Guide. Choose On-Demand if you plan to use an On-Demand Capacity Reservation (ODCR). For more information, see [Using ODCRs with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-odcr.html). If you don't provide this option, it defaults to On-Demand. |
| `launchTemplateMode` | [LaunchTemplateMode](shapes-1.md#launchtemplatemode) | no | model default `"CUSTOM"` | Indicates whether the compute node group uses a custom launch template or a launch template that PCS manages. The default value is `CUSTOM`.<br>Valid values:<br>- `CUSTOM` – The compute node group uses the launch template in `customLaunchTemplate`.<br>- `MANAGED` – PCS creates and manages the launch template. |
| `customLaunchTemplate` | [CustomLaunchTemplate](shapes-1.md#customlaunchtemplate) | no |  | The custom Amazon EC2 launch template associated with the compute node group. This value is present when `launchTemplateMode` is `CUSTOM` and isn't present when `launchTemplateMode` is `MANAGED`. |
| `iamInstanceProfileArn` | string | yes | pattern `^arn:aws([a-zA-Z-]{0,10})?:iam::[0-9]{12}:instance-profile/([!-~]{1,510}/)?([\w+=,.@-]{1,128})$` | The Amazon Resource Name (ARN) of the IAM instance profile used to pass an IAM role when launching EC2 instances. The role contained in your instance profile must have the `pcs:RegisterComputeNodeGroupInstance` permission and the role name must start with `AWSPCS` or must have the path `/aws-pcs/`. For more information, see [IAM instance profiles for PCS](https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.html) in the PCS User Guide. |
| `scalingConfiguration` | [ScalingConfiguration](shapes-1.md#scalingconfiguration) | yes |  |  |
| `instanceConfigs` | list<[InstanceConfig](shapes-1.md#instanceconfig)> | yes |  | A list of EC2 instance configurations that PCS can provision in the compute node group. |
| `spotOptions` | [SpotOptions](shapes-1.md#spotoptions) | no |  |  |
| `slurmConfiguration` | [ComputeNodeGroupSlurmConfiguration](shapes-1.md#computenodegroupslurmconfiguration) | no |  |  |
| `nodeLifecycleActions` | [NodeLifecycleActions](shapes-1.md#nodelifecycleactions) | no |  | The lifecycle actions to run on compute nodes in the compute node group. Use lifecycle actions to run custom scripts at defined stages of a compute node's lifecycle, such as when a compute node finishes bootstrapping or becomes ready to accept jobs. |
| `instanceHealthChecks` | [InstanceHealthChecks](shapes-1.md#instancehealthchecks) | no |  | The instance health check settings of the compute node group. Instance health checks detect faults on instances in the compute node group and respond with the repair action that you choose. |
| `errorInfo` | list<[ErrorInfo](shapes-1.md#errorinfo)> | no |  | The list of errors that occurred during compute node group provisioning. |

### ComputeNodeGroupConfiguration

- Kind: structure
- The compute node group configuration for a queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `computeNodeGroupId` | string | no |  | The compute node group ID for the compute node group configuration. |

### ComputeNodeGroupSlurmConfiguration

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleDownIdleTimeInSeconds` | integer | no | range -1..10000000 | The time (in seconds) before an idle node is scaled down. If not specified, the cluster-level setting applies. This overrides the cluster-level `scaleDownIdleTimeInSeconds` setting. A value of `-1` removes the override and applies the cluster-level setting to this compute node group. Requires Slurm version 25.11 or later. |
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |
| `gresCustomSettings` | list<map<string, string>> | no |  | The additional Slurm `gres.conf` records for the compute node group. Each item is a map of `gres.conf` attribute names to values that describes one `gres.conf` record, such as a GPU topology, MIG, MPS, or custom GRES entry. PCS adds the `NodeName=` prefix and merges these records with the GPU record it derives from the instance type. |

### ComputeNodeGroupSlurmConfigurationRequest

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleDownIdleTimeInSeconds` | integer | no | range -1..10000000 | The time (in seconds) before an idle node is scaled down. If not specified, the cluster-level setting applies. This overrides the cluster-level `scaleDownIdleTimeInSeconds` setting. A value of `-1` removes the override and applies the cluster-level setting to this compute node group. Requires Slurm version 25.11 or later. |
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |
| `gresCustomSettings` | list<map<string, string>> | no |  | The additional Slurm `gres.conf` records for the compute node group. Each item is a map of `gres.conf` attribute names to values that describes one `gres.conf` record, such as a GPU topology, MIG, MPS, or custom GRES entry. PCS adds the `NodeName=` prefix and merges these records with the GPU record it derives from the instance type. |

### ComputeNodeGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETED` |  |
| `SUSPENDING` |  |
| `SUSPENDED` |  |
| `RESUMING` |  |

### ComputeNodeGroupSummary

- Kind: structure
- The object returned by the `ListComputeNodeGroups` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..25; pattern `^(?!pcs_)^[A-Za-z][A-Za-z0-9-]+$` | The name that identifies the compute node group. |
| `id` | string | yes |  | The generated unique ID of the compute node group. |
| `arn` | string | yes |  | The unique Amazon Resource Name (ARN) of the compute node group. |
| `clusterId` | string | yes |  | The ID of the cluster of the compute node group. |
| `createdAt` | timestamp | yes |  | The date and time the resource was created. |
| `modifiedAt` | timestamp | yes |  | The date and time the resource was modified. |
| `status` | [ComputeNodeGroupStatus](shapes-1.md#computenodegroupstatus) | yes |  | The provisioning status of the compute node group.<br>Note:<br>The provisioning status doesn't indicate the overall health of the compute node group.<br>Important:<br>The resource enters the `SUSPENDING` and `SUSPENDED` states when the scheduler is beyond end of life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if its status is `SUSPENDED`. For more information, see [Frequently asked questions about Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions_faq.html) in the PCS User Guide. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Your request has conflicting operations. This can occur if you're trying to perform more than 1 operation on the same resource at the same time.<br>Examples<br>- A cluster with the same name already exists.<br>- A cluster isn't in `ACTIVE` status.<br>- A cluster to delete is in an unstable state. For example, because it still has `ACTIVE` node groups or queues.<br>- A queue already exists in a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The unique identifier of the resource that caused the conflict exception. |
| `resourceType` | string | yes |  | The type or category of the resource that caused the conflict exception." |

### CustomLaunchTemplate

- Kind: structure
- An Amazon EC2 launch template PCS uses to launch compute nodes. The structure contains the launch template ID and version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID of the EC2 launch template to use to provision instances. Specify this value together with `version`.<br>Example: `lt-xxxx` |
| `version` | string | yes |  | The version of the EC2 launch template to use to provision instances. Specify this value together with `id`. |

### DeepHealthCheckOnStart

- Kind: structure
- The deep health check that runs each time an instance starts, including after a reboot, before the compute node accepts jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profile` | [DeepHealthCheckOnStartProfile](shapes-1.md#deephealthcheckonstartprofile) | no |  | The deep health check profile to run. Each profile other than `NONE` runs NVIDIA Data Center GPU Manager (DCGM) diagnostics. More thorough profiles run more tests and add more time to instance launch. A profile other than `NONE` requires instance types with NVIDIA GPUs. This value is required when you specify `onStart`. There is no default value. Valid values:<br>- `NONE` – Turns off the deep health check. You can't specify `repairAction` with this profile.<br>- `QUICK` – Runs basic GPU tests (DCGM diagnostics level 1). This profile adds the least time to instance launch.<br>- `MEDIUM` – Runs extended GPU tests (DCGM diagnostics level 2).<br>- `LONG` – Runs GPU stress and diagnostic tests (DCGM diagnostics level 3). This profile adds the most time to instance launch. |
| `repairAction` | [DeepHealthCheckOnStartRepairAction](shapes-1.md#deephealthcheckonstartrepairaction) | no |  | The action that PCS takes when an instance fails the deep health check. You can't specify this value when `profile` is `NONE`. If you don't specify this value and `profile` isn't `NONE`, PCS uses `AUTO`. `GetComputeNodeGroup` doesn't return a `repairAction` that you didn't specify. Valid values:<br>- `AUTO` – PCS chooses the repair action based on the fault.<br>- `REPLACE` – Replaces the instance before it accepts jobs.<br>- `ISOLATE` – Stops new jobs on the instance and keeps the instance running until you investigate.<br>- `NONE` – Records the fault in Slurm and leaves the instance available for jobs. |

### DeepHealthCheckOnStartProfile

- Kind: enum
- The deep health check profile to run each time an instance starts. Each profile other than `NONE` runs NVIDIA Data Center GPU Manager (DCGM) diagnostics. More thorough profiles run more tests and add more time to instance launch. Valid values:<br>- `NONE` – Turns off the deep health check. You can't specify `repairAction` with this profile.<br>- `QUICK` – Runs basic GPU tests (DCGM diagnostics level 1). This profile adds the least time to instance launch.<br>- `MEDIUM` – Runs extended GPU tests (DCGM diagnostics level 2).<br>- `LONG` – Runs GPU stress and diagnostic tests (DCGM diagnostics level 3). This profile adds the most time to instance launch.

| Value | Description |
|---|---|
| `NONE` |  |
| `QUICK` |  |
| `MEDIUM` |  |
| `LONG` |  |

### DeepHealthCheckOnStartRepairAction

- Kind: enum
- The action that PCS takes when an instance fails the deep health check. Valid values:<br>- `AUTO` – PCS chooses the repair action based on the fault.<br>- `REPLACE` – Replaces the instance before it accepts jobs.<br>- `ISOLATE` – Stops new jobs on the instance and keeps the instance running until you investigate.<br>- `NONE` – Records the fault in Slurm and leaves the instance available for jobs.

| Value | Description |
|---|---|
| `AUTO` |  |
| `REPLACE` |  |
| `ISOLATE` |  |
| `NONE` |  |

### DeepHealthChecks

- Kind: structure
- The deep health check settings of a compute node group. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs. Deep health checks with a profile other than `NONE` require instance types with NVIDIA GPUs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onStart` | [DeepHealthCheckOnStart](shapes-1.md#deephealthcheckonstart) | no |  | The deep health check to run each time an instance starts, including after a reboot, before the compute node accepts jobs. If the check fails after a reboot, PCS takes the same `repairAction` as at launch. For example, with `REPLACE`, PCS replaces the instance instead of returning it to service. If the compute node group has scripts in the `nodeBootstrapped` stage of `nodeLifecycleActions`, the deep health check runs after those scripts. If a script fails and its `onError` setting terminates the compute node, the deep health check doesn't run. This value is required when you specify `deepHealthChecks`. |

### Endpoint

- Kind: structure
- An endpoint available for interaction with the scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [EndpointType](shapes-1.md#endpointtype) | yes |  | Indicates the type of endpoint running at the specific IP address. |
| `privateIpAddress` | string | yes |  | For clusters that use IPv4, this is the endpoint's private IP address.<br>Example: `10.1.2.3`<br>For clusters configured to use IPv6, this is an empty string. |
| `publicIpAddress` | string | no |  | The endpoint's public IP address.<br>Example: `192.0.2.1` |
| `ipv6Address` | string | no |  | The endpoint's IPv6 address.<br>Example: `2001:db8::1` |
| `port` | string | yes |  | The endpoint's connection port number.<br>Example: `1234` |

### EndpointType

- Kind: enum

| Value | Description |
|---|---|
| `SLURMCTLD` |  |
| `SLURMDBD` |  |
| `SLURMRESTD` |  |

### ErrorInfo

- Kind: structure
- An error that occurred during resource creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The short-form error code. |
| `message` | string | no |  | The detailed error information. |

### ExecutionPolicy

- Kind: enum
- The policy that determines when a node lifecycle script runs. Valid values:<br>- `FIRST_BOOT_ONLY` – Runs the script only the first time the compute node boots.<br>- `EVERY_BOOT` – Runs the script every time the compute node boots, including reboots.

| Value | Description |
|---|---|
| `FIRST_BOOT_ONLY` |  |
| `EVERY_BOOT` |  |

### HealthMonitoring

- Kind: structure
- The health monitoring settings of a compute node group. Health monitoring continuously checks running instances for hardware and software faults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [HealthMonitoringMode](shapes-1.md#healthmonitoringmode) | no |  | The health monitoring mode. This value is required when you specify `healthMonitoring`. There is no default value. Valid values:<br>- `NONE` – Turns off health monitoring. You can't specify `repairAction` with this mode.<br>- `STANDARD` – Continuously checks running instances for hardware and software faults. |
| `repairAction` | [HealthMonitoringRepairAction](shapes-1.md#healthmonitoringrepairaction) | no |  | The action that PCS takes when health monitoring finds a fault on an instance. You can't specify this value when `mode` is `NONE`. If you don't specify this value and `mode` isn't `NONE`, PCS uses `AUTO`. `GetComputeNodeGroup` doesn't return a `repairAction` that you didn't specify. Valid values:<br>- `AUTO` – PCS chooses the repair action based on the fault.<br>- `REPLACE` – Replaces the instance after running jobs finish.<br>- `ISOLATE` – Stops new jobs on the instance and keeps the instance running until you investigate.<br>- `NONE` – Records the fault in Slurm and leaves the instance available for jobs. |

### HealthMonitoringMode

- Kind: enum
- The health monitoring mode. Valid values:<br>- `NONE` – Turns off health monitoring. You can't specify `repairAction` with this mode.<br>- `STANDARD` – Continuously checks running instances for hardware and software faults.

| Value | Description |
|---|---|
| `NONE` |  |
| `STANDARD` |  |

### HealthMonitoringRepairAction

- Kind: enum
- The action that PCS takes when health monitoring finds a fault on an instance. Valid values:<br>- `AUTO` – PCS chooses the repair action based on the fault.<br>- `REPLACE` – Replaces the instance after running jobs finish.<br>- `ISOLATE` – Stops new jobs on the instance and keeps the instance running until you investigate.<br>- `NONE` – Records the fault in Slurm and leaves the instance available for jobs.

| Value | Description |
|---|---|
| `AUTO` |  |
| `REPLACE` |  |
| `ISOLATE` |  |
| `NONE` |  |

### InstanceConfig

- Kind: structure
- An EC2 instance configuration PCS uses to launch compute nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceType` | string | no |  | The EC2 instance type that PCS can provision in the compute node group.<br>Example: `t2.xlarge` |

### InstanceHealthChecks

- Kind: structure
- The instance health check settings of a compute node group. Instance health checks detect faults on instances in the compute node group and respond with the repair action that you choose.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `healthMonitoring` | [HealthMonitoring](shapes-1.md#healthmonitoring) | no |  | The health monitoring settings. Health monitoring continuously checks running instances for hardware and software faults. |
| `deepHealthChecks` | [DeepHealthChecks](shapes-1.md#deephealthchecks) | no |  | The deep health check settings. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs. |

### InstanceHealthChecksRequest

- Kind: structure
- The instance health check settings to configure on a compute node group when you create it. Specify `healthMonitoring`, `deepHealthChecks`, or both. You can't specify an empty object (`{}`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `healthMonitoring` | [HealthMonitoring](shapes-1.md#healthmonitoring) | no |  | The health monitoring settings. Health monitoring continuously checks running instances for hardware and software faults. If you specify this object, it can't be empty. |
| `deepHealthChecks` | [DeepHealthChecks](shapes-1.md#deephealthchecks) | no |  | The deep health check settings. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs. If you specify this object, it can't be empty. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- PCS can't process your request right now. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### JobSubmitPlugin

- Kind: structure
- A job submit plugin configuration, including its name, runtime language, and script source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[A-Za-z0-9][A-Za-z0-9_-]*$` | A unique name for the plugin. The name can be up to 64 characters long. Valid characters are letters, numbers, spaces, underscores (`_`), and hyphens (`-`). The first character must be a letter or a number. |
| `type` | [JobSubmitPluginType](shapes-1.md#jobsubmitplugintype) | yes |  | The runtime language used to execute the custom script. Valid values:<br>- `STARLARK` – The script uses Starlark syntax. |
| `scriptSource` | [JobSubmitScriptSource](shapes-1.md#jobsubmitscriptsource) | yes |  | The source location and integrity information for the script. |

### JobSubmitPluginType

- Kind: enum
- The runtime language used to execute the custom script. Valid values:<br>- `STARLARK` – The script uses Starlark syntax.

| Value | Description |
|---|---|
| `STARLARK` |  |

### JobSubmitScriptSource

- Kind: structure
- The source location and integrity information for the script.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scriptLocation` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+$` | The location of the script. Specify an Amazon S3 URI in the format `s3://bucket-name/key`. |
| `s3VersionId` | string | no | length ..1024 | The Amazon S3 version ID of the script. Use this value to pin the script to a specific version in a versioned Amazon S3 bucket. |
| `checksum` | string | no | length 64..64; pattern `^[a-fA-F0-9]{64}$` | The SHA-256 checksum of the script content, as a 64-character hexadecimal string. This value is optional. When specified, PCS uses this value to verify the integrity of the downloaded script. |

### JwtAuth

- Kind: structure
- The JWT authentication configuration for Slurm REST API access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jwtKey` | [JwtKey](shapes-1.md#jwtkey) | no |  | The JWT key for Slurm REST API authentication. |

### JwtKey

- Kind: structure
- The JWT key stored in Amazon Web Services Secrets Manager for Slurm REST API authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the JWT key. |
| `secretVersion` | string | yes |  | The version of the Amazon Web Services Secrets Manager secret containing the JWT key. |

### LaunchTemplateMode

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `MANAGED` |  |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |

### Networking

- Kind: structure
- The networking configuration for the cluster's control plane.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | no | length 1.. | The ID of the subnet where PCS creates an Elastic Network Interface (ENI) to enable communication between managed controllers and PCS resources. The subnet must have an available IP address, cannot reside in Outposts, Wavelength, or an Amazon Web Services Local Zone.<br>Example: `subnet-abcd1234` |
| `securityGroupIds` | list<string> | no |  | The list of security group IDs associated with the Elastic Network Interface (ENI) created in subnets.<br>The following rules are required:<br>- Inbound rule 1<br>- Protocol: All<br>- Ports: All<br>- Source: Self<br>- Outbound rule 1<br>- Protocol: All<br>- Ports: All<br>- Destination: 0.0.0.0/0 (IPv4) or ::/0 (IPv6)<br>- Outbound rule 2<br>- Protocol: All<br>- Ports: All<br>- Destination: Self |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | The IP address version the cluster uses. The default is `IPV4`. |

### NetworkingRequest

- Kind: structure
- The networking configuration for the cluster's control plane.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | no | length 1.. | The list of subnet IDs where PCS creates an Elastic Network Interface (ENI) to enable communication between managed controllers and PCS resources. Subnet IDs have the form `subnet-0123456789abcdef0`.<br>Subnets can't be in Outposts, Wavelength or an Amazon Web Services Local Zone.<br>Note:<br>PCS currently supports only 1 subnet in this list. |
| `securityGroupIds` | list<string> | no |  | A list of security group IDs associated with the Elastic Network Interface (ENI) created in subnets. |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | The IP address version the cluster uses. The default is `IPV4`. |

### NodeLifecycleActions

- Kind: structure
- The lifecycle actions configured on a compute node group. Lifecycle actions define scripts that PCS runs on compute nodes at specific stages of their lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stages` | [NodeLifecycleStages](shapes-1.md#nodelifecyclestages) | yes |  | The lifecycle stages where you configure scripts to run. |
| `scriptCachingPolicy` | [ScriptCachingPolicy](shapes-1.md#scriptcachingpolicy) | no | model default `"CACHE_ONCE"` | The caching policy for node lifecycle scripts. The default value is `CACHE_ONCE`. Valid values:<br>- `CACHE_ONCE` – Downloads each script once and reuses it on subsequent boots.<br>- `REFRESH_ON_REBOOT` – Downloads each script on every boot. |

### NodeLifecycleActionsRequest

- Kind: structure
- The lifecycle actions to configure on a compute node group when you create it. Lifecycle actions define scripts that PCS runs on compute nodes at specific stages of their lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stages` | [NodeLifecycleStages](shapes-1.md#nodelifecyclestages) | yes |  | The lifecycle stages where you configure scripts to run. |
| `scriptCachingPolicy` | [ScriptCachingPolicy](shapes-1.md#scriptcachingpolicy) | no | model default `"CACHE_ONCE"` | The caching policy for node lifecycle scripts. The default value is `CACHE_ONCE`. Valid values:<br>- `CACHE_ONCE` – Downloads each script once and reuses it on subsequent boots.<br>- `REFRESH_ON_REBOOT` – Downloads each script on every boot. |

### NodeLifecycleScript

- Kind: structure
- A script to run during a compute node lifecycle stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[A-Za-z0-9][A-Za-z0-9 _-]*$` | A unique name for the script. The name can be up to 64 characters long. Valid characters are letters, numbers, spaces, underscores (`_`), and hyphens (`-`). The first character must be a letter or a number. |
| `scriptSource` | [ScriptSource](shapes-1.md#scriptsource) | yes |  | The source location and integrity information for the script. |
| `arguments` | list<string> | no | length ..20 | The command-line arguments to pass to the script. You can specify up to 20 arguments, and each argument can be up to 256 characters long. |
| `onError` | [OnError](shapes-1.md#onerror) | no | model default `"TERMINATE"` | The behavior when the script fails. The default value is `TERMINATE`. Valid values:<br>- `TERMINATE` – Terminates the compute node.<br>- `STOP_SEQUENCE` – Stops running subsequent scripts in the sequence but doesn't terminate the compute node.<br>- `CONTINUE` – Ignores the error and continues running the next script. |
| `executionPolicy` | [ExecutionPolicy](shapes-1.md#executionpolicy) | no | model default `"FIRST_BOOT_ONLY"` | The policy that determines when the script runs. The default value is `FIRST_BOOT_ONLY`. Valid values:<br>- `FIRST_BOOT_ONLY` – Runs the script only the first time the compute node boots.<br>- `EVERY_BOOT` – Runs the script every time the compute node boots, including reboots. |

### NodeLifecycleStages

- Kind: structure
- The stages of a compute node's lifecycle where you can configure scripts to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeBootstrapped` | list<[NodeLifecycleScript](shapes-1.md#nodelifecyclescript)> | no | length 1..20 | The scripts to run after PCS finishes setting up the compute node and before the Slurm daemon (`slurmd`) starts. Use this stage for tasks that must complete before the node accepts jobs, such as mounting shared storage, configuring networking, or installing software packages. |
| `nodeReady` | list<[NodeLifecycleScript](shapes-1.md#nodelifecyclescript)> | no | length 1..20 | The scripts to run after the Slurm daemon (`slurmd`) starts and the compute node registers with the Slurm controller. Use this stage for tasks that require Slurm to be running, such as running Slurm commands. |

### OnError

- Kind: enum
- The behavior when a node lifecycle script fails. Valid values:<br>- `TERMINATE` – Terminates the compute node.<br>- `STOP_SEQUENCE` – Stops running subsequent scripts in the sequence but doesn't terminate the compute node.<br>- `CONTINUE` – Ignores the error and continues running the next script.

| Value | Description |
|---|---|
| `TERMINATE` |  |
| `STOP_SEQUENCE` |  |
| `CONTINUE` |  |

### PurchaseOption

- Kind: enum

| Value | Description |
|---|---|
| `ONDEMAND` |  |
| `SPOT` |  |
| `CAPACITY_BLOCK` |  |
| `INTERRUPTIBLE_CAPACITY_RESERVATION` |  |

### Queue

- Kind: structure
- A queue resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..25; pattern `^(?!pcs_)^[A-Za-z][A-Za-z0-9-]+$` | The name that identifies the queue. |
| `id` | string | yes |  | The generated unique ID of the queue. |
| `arn` | string | yes |  | The unique Amazon Resource Name (ARN) of the queue. |
| `clusterId` | string | yes |  | The ID of the cluster of the queue. |
| `createdAt` | timestamp | yes |  | The date and time the resource was created. |
| `modifiedAt` | timestamp | yes |  | The date and time the resource was modified. |
| `status` | [QueueStatus](shapes-1.md#queuestatus) | yes |  | The provisioning status of the queue.<br>Note:<br>The provisioning status doesn't indicate the overall health of the queue.<br>Important:<br>The resource enters the `SUSPENDING` and `SUSPENDED` states when the scheduler is beyond end of life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if its status is `SUSPENDED`. For more information, see [Frequently asked questions about Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions_faq.html) in the PCS User Guide. |
| `computeNodeGroupConfigurations` | list<[ComputeNodeGroupConfiguration](shapes-1.md#computenodegroupconfiguration)> | yes |  | The list of compute node group configurations associated with the queue. Queues assign jobs to associated compute node groups. |
| `slurmConfiguration` | [QueueSlurmConfiguration](shapes-1.md#queueslurmconfiguration) | no |  | Additional options related to the Slurm scheduler. |
| `errorInfo` | list<[ErrorInfo](shapes-1.md#errorinfo)> | no |  | The list of errors that occurred during queue provisioning. |

### QueueSlurmConfiguration

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |

### QueueSlurmConfigurationRequest

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |

### QueueStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `SUSPENDING` |  |
| `SUSPENDED` |  |
| `RESUMING` |  |

### QueueSummary

- Kind: structure
- The object returned by the `ListQueues` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..25; pattern `^(?!pcs_)^[A-Za-z][A-Za-z0-9-]+$` | The name that identifies the queue. |
| `id` | string | yes |  | The generated unique ID of the queue. |
| `arn` | string | yes |  | The unique Amazon Resource Name (ARN) of the queue. |
| `clusterId` | string | yes |  | The ID of the cluster of the queue. |
| `createdAt` | timestamp | yes |  | The date and time the resource was created. |
| `modifiedAt` | timestamp | yes |  | The date and time the resource was modified. |
| `status` | [QueueStatus](shapes-1.md#queuestatus) | yes |  | The provisioning status of the queue.<br>Note:<br>The provisioning status doesn't indicate the overall health of the queue.<br>Important:<br>The resource enters the `SUSPENDING` and `SUSPENDED` states when the scheduler is beyond end of life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if its status is `SUSPENDED`. For more information, see [Frequently asked questions about Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions_faq.html) in the PCS User Guide. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource can't be found. The cluster, node group, or queue you're attempting to get, update, list, or delete doesn't exist.<br>Examples

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The unique identifier of the resource that was not found. |
| `resourceType` | string | yes |  | The type or category of the resource that was not found. |

### ScalingConfiguration

- Kind: structure
- Specifies the boundaries of the compute node group auto scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minInstanceCount` | integer | yes | range 0..; model default `0` | The lower bound of the number of instances allowed in the compute fleet. |
| `maxInstanceCount` | integer | yes | range 0..; model default `0` | The upper bound of the number of instances allowed in the compute fleet. |

### ScalingConfigurationRequest

- Kind: structure
- Specifies the boundaries of the compute node group auto scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minInstanceCount` | integer | yes | range 0..; model default `0` | The lower bound of the number of instances allowed in the compute fleet. |
| `maxInstanceCount` | integer | yes | range 0..; model default `0` | The upper bound of the number of instances allowed in the compute fleet. |

### Scheduler

- Kind: structure
- The cluster management and job scheduling software associated with the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SchedulerType](shapes-1.md#schedulertype) | yes |  | The software PCS uses to manage cluster scaling and job scheduling. |
| `version` | string | yes |  | The version of the specified scheduling software that PCS uses to manage cluster scaling and job scheduling. You can update this version using the `UpdateCluster` API action. For more information, see [Updating the scheduler version on a cluster](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_clusters_version_update.html) and [Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions.html) in the PCS User Guide.<br>Valid Values: `23.11 \| 24.05 \| 24.11 \| 25.05 \| 25.11 \| 26.05` |

### SchedulerRequest

- Kind: structure
- The cluster management and job scheduling software associated with the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SchedulerType](shapes-1.md#schedulertype) | yes |  | The software PCS uses to manage cluster scaling and job scheduling. |
| `version` | string | yes |  | The version of the specified scheduling software that PCS uses to manage cluster scaling and job scheduling. For more information, see [Slurm versions in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions.html) in the PCS User Guide.<br>Valid Values: `24.11 \| 25.05 \| 25.11 \| 26.05` |

### SchedulerType

- Kind: enum

| Value | Description |
|---|---|
| `SLURM` |  |

### ScriptCachingPolicy

- Kind: enum
- The caching policy for a node lifecycle script. Valid values:<br>- `CACHE_ONCE` – Downloads the script once and reuses it on subsequent boots.<br>- `REFRESH_ON_REBOOT` – Downloads the script on every boot.

| Value | Description |
|---|---|
| `CACHE_ONCE` |  |
| `REFRESH_ON_REBOOT` |  |

### ScriptSource

- Kind: structure
- The source location and integrity information for a node lifecycle script.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scriptLocation` | string | yes | length 1..1024; pattern `^(s3://[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]/.+\|https://([a-zA-Z0-9](?:[a-zA-Z0-9_-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}(?::[0-9]{1,5})?(?:[/?#][^\s]*)?)$` | The location of the script. Specify either an Amazon S3 URI in the format `s3://bucket-name/key` or an HTTPS URL. |
| `s3VersionId` | string | no | length ..1024 | The Amazon S3 version ID of the script. Use this value to pin the script to a specific version in a versioned Amazon S3 bucket. This value is only valid when `scriptLocation` is an Amazon S3 URI. |
| `checksum` | string | no | length 64..64; pattern `^[a-fA-F0-9]{64}$` | The SHA-256 checksum of the script content, as a 64-character hexadecimal string. This value is optional. When specified, PCS uses this value to verify the integrity of the downloaded script. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account. To learn how to increase your service quota, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the Service Quotas User Guide<br>Examples<br>- The max number of clusters or queues has been reached for the account.<br>- The max number of compute node groups has been reached for the associated cluster.<br>- The total of `maxInstances` across all compute node groups has been reached for associated cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | yes |  | The service code associated with the quota that was exceeded. |
| `resourceId` | string | no |  | The unique identifier of the resource that caused the quota to be exceeded. |
| `resourceType` | string | no |  | The type or category of the resource that caused the quota to be exceeded. |
| `quotaCode` | string | no |  | The quota code of the service quota that was exceeded. |

### Size

- Kind: enum

| Value | Description |
|---|---|
| `SMALL` |  |
| `MEDIUM` |  |
| `LARGE` |  |

### SlurmAuthKey

- Kind: structure
- The shared Slurm key for authentication, also known as the cluster secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | yes |  | The Amazon Resource Name (ARN) of the shared Slurm key. |
| `secretVersion` | string | yes |  | The version of the shared Slurm key. |

### SlurmCustomSetting

- Kind: structure
- Additional settings that directly map to Slurm settings.<br>Important:<br>PCS supports a subset of Slurm settings. For more information, see [Configuring custom Slurm settings in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-custom-settings.html) in the PCS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parameterName` | string | yes |  | PCS supports custom Slurm settings for clusters, compute node groups, and queues. For more information, see [Configuring custom Slurm settings in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurm-custom-settings.html) in the PCS User Guide. |
| `parameterValue` | string | yes |  | The values for the configured Slurm settings. |

### SlurmRest

- Kind: structure
- The Slurm REST API configuration includes settings for enabling and configuring the Slurm REST API. It's a property of the ClusterSlurmConfiguration object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [SlurmRestMode](shapes-1.md#slurmrestmode) | yes |  | The default value for `mode` is `NONE`. A value of `STANDARD` means the Slurm REST API is enabled. |

### SlurmRestMode

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `NONE` |  |

### SlurmRestRequest

- Kind: structure
- The Slurm REST API configuration includes settings for enabling and configuring the Slurm REST API. It's a property of the ClusterSlurmConfiguration object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [SlurmRestMode](shapes-1.md#slurmrestmode) | yes |  | The default value for `mode` is `NONE`. A value of `STANDARD` means the Slurm REST API is enabled. |

### SlurmdbdCustomSetting

- Kind: structure
- Additional settings that directly map to SlurmDBD settings.<br>Important:<br>PCS supports a subset of SlurmDBD settings. For more information, see [Configuring custom SlurmDBD settings in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurmdbd-custom-settings.html) in the PCS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parameterName` | string | yes |  | PCS supports custom SlurmDBD settings for clusters. For more information, see [Configuring custom SlurmDBD settings in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/slurmdbd-custom-settings.html) in the PCS User Guide. |
| `parameterValue` | string | yes |  | The values for the configured SlurmDBD settings. |

### SpotAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `lowest-price` |  |
| `capacity-optimized` |  |
| `price-capacity-optimized` |  |

### SpotOptions

- Kind: structure
- Additional configuration when you specify `SPOT` as the `purchaseOption` for the `CreateComputeNodeGroup` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allocationStrategy` | [SpotAllocationStrategy](shapes-1.md#spotallocationstrategy) | no |  | The Amazon EC2 allocation strategy PCS uses to provision EC2 instances. PCS supports lowest price, capacity optimized, and price capacity optimized. For more information, see [Use allocation strategies to determine how EC2 Fleet or Spot Fleet fulfills Spot and On-Demand capacity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet-allocation-strategy.html) in the Amazon Elastic Compute Cloud User Guide. If you don't provide this option, it defaults to price capacity optimized. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Your request exceeded a request rate quota. Check the resource's request rate quota and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### UpdateAccountingRequest

- Kind: structure
- The accounting configuration includes configurable settings for Slurm accounting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultPurgeTimeInDays` | integer | no | range -1..10000 | The default value for all purge settings for `slurmdbd.conf`. For more information, see the [slurmdbd.conf documentation at SchedMD](https://slurm.schedmd.com/slurmdbd.conf.html).<br>The default value for `defaultPurgeTimeInDays` is `-1`.<br>A value of `-1` means there is no purge time and records persist as long as the cluster exists.<br>Important:<br>`0` isn't a valid value. |
| `mode` | [AccountingMode](shapes-1.md#accountingmode) | no |  | The default value for `mode` is `NONE`. A value of `STANDARD` means Slurm accounting is enabled. |

### UpdateClusterSlurmConfigurationRequest

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleDownIdleTimeInSeconds` | integer | no | range 1..10000000 | The time (in seconds) before an idle node is scaled down.<br>Default: `600` |
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |
| `slurmdbdCustomSettings` | list<[SlurmdbdCustomSetting](shapes-1.md#slurmdbdcustomsetting)> | no |  | Additional SlurmDBD-specific configuration that directly maps to SlurmDBD settings. |
| `cgroupCustomSettings` | list<[CgroupCustomSetting](shapes-1.md#cgroupcustomsetting)> | no |  | Additional Cgroup-specific configuration that directly maps to Cgroup settings. |
| `jobSubmitPlugins` | list<[JobSubmitPlugin](shapes-1.md#jobsubmitplugin)> | no | length 0..1 | The job submit plugins to run on the cluster controller. Use job submit plugins to execute custom scripts during job submission and job modification to validate or modify the job's configuration. Custom scripts can accept or reject jobs based on their configuration or modify the configuration before job execution. |
| `accounting` | [UpdateAccountingRequest](shapes-1.md#updateaccountingrequest) | no |  | The accounting configuration includes configurable settings for Slurm accounting. |
| `slurmRest` | [UpdateSlurmRestRequest](shapes-1.md#updateslurmrestrequest) | no |  | The Slurm REST API configuration for the cluster. |

### UpdateComputeNodeGroupSlurmConfigurationRequest

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleDownIdleTimeInSeconds` | integer | no | range -1..10000000 | The time (in seconds) before an idle node is scaled down. If not specified, the cluster-level setting applies. This overrides the cluster-level `scaleDownIdleTimeInSeconds` setting. A value of `-1` removes the override and applies the cluster-level setting to this compute node group. Requires Slurm version 25.11 or later. |
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |
| `gresCustomSettings` | list<map<string, string>> | no |  | The additional Slurm `gres.conf` records for the compute node group. Each item is a map of `gres.conf` attribute names to values that describes one `gres.conf` record, such as a GPU topology, MIG, MPS, or custom GRES entry. PCS adds the `NodeName=` prefix and merges these records with the GPU record it derives from the instance type. |

### UpdateInstanceHealthChecksRequest

- Kind: structure
- The instance health check settings to configure on a compute node group when you update it. These settings replace all of the current instance health check settings of the compute node group. Specify `healthMonitoring`, `deepHealthChecks`, or both. You can't specify an empty object (`{}`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `healthMonitoring` | [HealthMonitoring](shapes-1.md#healthmonitoring) | no |  | The health monitoring settings. Health monitoring continuously checks running instances for hardware and software faults. If you specify this object, it can't be empty. If you omit this object, health monitoring is turned off. |
| `deepHealthChecks` | [DeepHealthChecks](shapes-1.md#deephealthchecks) | no |  | The deep health check settings. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs. If you specify this object, it can't be empty. If you omit this object, deep health checks are turned off. |

### UpdateNodeLifecycleActionsRequest

- Kind: structure
- The lifecycle actions to configure on a compute node group when you update it. Lifecycle actions define scripts that PCS runs on compute nodes at specific stages of their lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stages` | [NodeLifecycleStages](shapes-1.md#nodelifecyclestages) | yes |  | The lifecycle stages where you configure scripts to run. |
| `scriptCachingPolicy` | [ScriptCachingPolicy](shapes-1.md#scriptcachingpolicy) | no | model default `"CACHE_ONCE"` | The caching policy for node lifecycle scripts. The default value is `CACHE_ONCE`. Valid values:<br>- `CACHE_ONCE` – Downloads each script once and reuses it on subsequent boots.<br>- `REFRESH_ON_REBOOT` – Downloads each script on every boot. |

### UpdateQueueSlurmConfigurationRequest

- Kind: structure
- Additional options related to the Slurm scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slurmCustomSettings` | list<[SlurmCustomSetting](shapes-1.md#slurmcustomsetting)> | no |  | Additional Slurm-specific configuration that directly maps to Slurm settings. |

### UpdateSchedulerRequest

- Kind: structure
- The scheduler configuration for updating a cluster. Use this to specify the scheduler version to update to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes |  | The scheduler version to update the cluster to. You can only update to a newer version. For more information about supported versions and update paths, see [Updating the scheduler version on a cluster](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_clusters_version_update.html) in the PCS User Guide.<br>Valid Values: `24.05 \| 24.11 \| 25.05 \| 25.11 \| 26.05` |

### UpdateSlurmRestRequest

- Kind: structure
- The Slurm REST API configuration includes settings for enabling and configuring the Slurm REST API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | [SlurmRestMode](shapes-1.md#slurmrestmode) | no |  | The default value for `mode` is `NONE`. A value of `STANDARD` means the Slurm REST API is enabled. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request isn't valid.<br>Examples<br>- Your request contains malformed JSON or unsupported characters.<br>- The scheduler version isn't supported.<br>- There are networking related errors, such as network validation failure.<br>- AMI type is `CUSTOM` and the launch template doesn't define the AMI ID, or the AMI type is AL2 and the launch template defines the AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The specific reason or cause of the validation error. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of fields or properties that failed validation. |

### ValidationExceptionField

- Kind: structure
- Stores information about a field in a request that caused an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the exception. |
| `message` | string | yes |  | The message body of the exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
