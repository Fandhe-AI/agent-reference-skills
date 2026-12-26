---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 9/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L88021-L88031 (shape `SageMakerImageName`, lines 88021-88031 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#SageMakerImageName": {
      "type": "enum",
      "members": {
        "sagemaker_distribution": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "sagemaker_distribution"
          }
        }
      }
    },
```

## Options / Props

### AdditionalModelDataSource

- Kind: structure
- Data sources that are available to your model in addition to the one that you specify for `ModelDataSource` when you use the `CreateModel` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelName` | string | yes | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | A custom name for this `AdditionalModelDataSource` object. |
| `S3DataSource` | [S3ModelDataSource](shapes-9.md#s3modeldatasource) | yes |  |  |

### ClusterAutoPatchConfig

- Kind: structure
- The configuration for automatic patching of the instance group. When configured, the system automatically applies security patch AMI updates to the instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchingStrategy` | [ClusterPatchingStrategy](shapes-3.md#clusterpatchingstrategy) | yes |  | The strategy for applying patches to instances in the group.<br>- `WhenIdle`: Cordons all instances and patches each instance as it becomes idle (no running jobs). Each instance is uncordoned immediately after patching and becomes available for new jobs. If instances do not become idle, they remain on the previous AMI version. You can then use UpdateClusterSoftware with the desired ImageReleaseVersion to manually update the remaining instances.<br>- `WhenAllIdle`: Cordons all instances and waits for all to become idle before patching. All instances are uncordoned after patching completes. If not all instances become idle, no patching occurs and all instances remain on the previous AMI version.<br>- `DrainFirst`: Designed for workloads that never become idle, such as inference. Cordons instances, evicts the running pods, and then patches each instance in batches. Each instance is uncordoned after patching. Use `DrainPolicy` to control how long to wait for pods to drain and what happens if the drain times out. Requires `MaximumBatchSize` in `DeploymentConfig`. Available only for clusters that use Amazon EKS as the orchestrator. |
| `PatchSchedule` | [ClusterPatchSchedule](shapes-3.md#clusterpatchschedule) | no |  | The schedule for automatic patching, including the next patch date. |
| `DeploymentConfig` | [DeploymentConfiguration](shapes-9.md#deploymentconfiguration) | no |  | The deployment configuration for rolling patch updates, including rollback settings and batch sizes. Only applicable when using a rolling patching strategy. |
| `IdleWaitWindowInSeconds` | integer | no | range 3600..2160000 | The maximum time, in seconds, that automatic patching waits for instances to become idle after a scheduled patch starts. Automatic patching uncordons instances that don't become idle within this window, and they remain on the previous AMI version. Valid values are from 3600 (1 hour) to 2160000 (25 days). The default is 86400 (24 hours). This setting applies only to the `WhenIdle` and `WhenAllIdle` strategies. |
| `DrainPolicy` | [ClusterDrainPolicy](shapes-3.md#clusterdrainpolicy) | no |  | The policy that controls how pods are evicted from an instance before it is patched. Valid only when `PatchingStrategy` is `DrainFirst`. |

### ClusterAutoPatchConfigDetails

- Kind: structure
- The auto-patching configuration details for the instance group, including the patching strategy and schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchingStrategy` | [ClusterPatchingStrategy](shapes-3.md#clusterpatchingstrategy) | no |  | The strategy used for applying patches to instances in the group.<br>- `WhenIdle`: Cordons all instances and patches each instance as it becomes idle (no running jobs). Each instance is uncordoned immediately after patching and becomes available for new jobs. If instances do not become idle, they remain on the previous AMI version. You can then use UpdateClusterSoftware with the desired ImageReleaseVersion to manually update the remaining instances.<br>- `WhenAllIdle`: Cordons all instances and waits for all to become idle before patching. All instances are uncordoned after patching completes. If not all instances become idle, no patching occurs and all instances remain on the previous AMI version.<br>- `DrainFirst`: Designed for workloads that never become idle, such as inference. Cordons instances, evicts the running pods, and then patches each instance in batches. Each instance is uncordoned after patching. Use `DrainPolicy` to control how long to wait for pods to drain and what happens if the drain times out. Requires `MaximumBatchSize` in `DeploymentConfig`. Available only for clusters that use Amazon EKS as the orchestrator. |
| `CurrentPatchSchedule` | [ClusterPatchScheduleDetails](shapes-3.md#clusterpatchscheduledetails) | no |  | The currently active patch schedule that the system will execute. |
| `DesiredPatchSchedule` | [ClusterPatchScheduleDetails](shapes-3.md#clusterpatchscheduledetails) | no |  | The requested patch schedule. Differs from CurrentPatchSchedule when a reschedule request is pending. |
| `DeploymentConfig` | [DeploymentConfiguration](shapes-9.md#deploymentconfiguration) | no |  | The deployment configuration for rolling patch updates. |
| `IdleWaitWindowInSeconds` | integer | no | range 3600..2160000 | The maximum time, in seconds, that automatic patching waits for instances to become idle after a scheduled patch starts. Automatic patching uncordons instances that don't become idle within this window, and they remain on the previous AMI version. The default is 86400 (24 hours). |
| `DrainPolicy` | [ClusterDrainPolicy](shapes-3.md#clusterdrainpolicy) | no |  | The policy that controls how pods are evicted from an instance before it is patched. Applies only when `PatchingStrategy` is `DrainFirst`. |

### ClusterEventDetail

- Kind: structure
- Detailed information about a specific event in a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (UUID) of the event. |
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the HyperPod cluster associated with the event. |
| `ClusterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the HyperPod cluster associated with the event. |
| `InstanceGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group associated with the event, if applicable. |
| `InstanceId` | string | no |  | The EC2 instance ID associated with the event, if applicable. |
| `ResourceType` | [ClusterEventResourceType](shapes-2.md#clustereventresourcetype) | yes |  | The type of resource associated with the event. Valid values are `Cluster`, `InstanceGroup`, or `Instance`. |
| `EventTime` | timestamp | yes |  | The timestamp when the event occurred. |
| `EventDetails` | [EventDetails](shapes-9.md#eventdetails) | no |  | Additional details about the event, including event-specific metadata. |
| `Description` | string | no |  | A human-readable description of the event. |
| `EventLevel` | [ClusterEventLevel](shapes-2.md#clustereventlevel) | no |  | The severity level of the event. Valid values are `Info`, `Warn`, and `Error`. |
| `OperationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier (UUID) of the cluster operation that the event is associated with, such as a scaling operation. This field is not returned when the event is not associated with an operation. |

### ClusterSchedulerConfigSummary

- Kind: structure
- Summary of the cluster policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSchedulerConfigArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:cluster-scheduler-config/[a-z0-9]{12}$` | ARN of the cluster policy. |
| `ClusterSchedulerConfigId` | string | yes | length 0..12; pattern `^[a-z0-9]{12}$` | ID of the cluster policy. |
| `ClusterSchedulerConfigVersion` | integer | no |  | Version of the cluster policy. |
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the cluster policy. |
| `CreationTime` | timestamp | yes |  | Creation time of the cluster policy. |
| `LastModifiedTime` | timestamp | no |  | Last modified time of the cluster policy. |
| `Status` | [SchedulerResourceStatus](shapes-9.md#schedulerresourcestatus) | yes |  | Status of the cluster policy. |
| `ClusterArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | ARN of the cluster. |

### ComputeQuotaSummary

- Kind: structure
- Summary of the compute allocation definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeQuotaArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:compute-quota/[a-z0-9]{12}$` | ARN of the compute allocation definition. |
| `ComputeQuotaId` | string | yes | pattern `^[a-z0-9]{12}$` | ID of the compute allocation definition. |
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the compute allocation definition. |
| `ComputeQuotaVersion` | integer | no |  | Version of the compute allocation definition. |
| `Status` | [SchedulerResourceStatus](shapes-9.md#schedulerresourcestatus) | yes |  | Status of the compute allocation definition. |
| `ClusterArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | ARN of the cluster. |
| `ComputeQuotaConfig` | [ComputeQuotaConfig](shapes-8.md#computequotaconfig) | no |  | Configuration of the compute allocation definition. This includes the resource sharing option, and the setting to preempt low priority tasks. |
| `ComputeQuotaTarget` | [ComputeQuotaTarget](shapes-3.md#computequotatarget) | yes |  | The target entity to allocate compute resources to. |
| `ActivationState` | [ActivationState](shapes-1.md#activationstate) | no |  | The state of the compute allocation being described. Use to enable or disable compute allocation.<br>Default is `Enabled`. |
| `CreationTime` | timestamp | yes |  | Creation time of the compute allocation definition. |
| `LastModifiedTime` | timestamp | no |  | Last modified time of the compute allocation definition. |

### ContainerDefinition

- Kind: structure
- Describes the container, as part of model definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerHostname` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | This parameter is ignored for models that contain only a `PrimaryContainer`.<br>When a `ContainerDefinition` is part of an inference pipeline, the value of the parameter uniquely identifies the container for the purposes of logging and metrics. For information, see [Use Logs and Metrics to Monitor an Inference Pipeline](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-pipeline-logs-metrics.html). If you don't specify a value for this parameter for a `ContainerDefinition` that is part of an inference pipeline, a unique name is automatically assigned based on the position of the `ContainerDefinition` in the pipeline. If you specify a value for the `ContainerHostName` for any `ContainerDefinition` that is part of an inference pipeline, you must specify a value for the `ContainerHostName` parameter of every `ContainerDefinition` in that pipeline. |
| `Image` | string | no | length 0..255; pattern `^[\S]+$` | The path where inference code is stored. This can be either in Amazon EC2 Container Registry or in a Docker registry that is accessible from the same VPC that you configure for your endpoint. If you are using your own custom algorithm instead of an algorithm provided by SageMaker, the inference code must meet SageMaker requirements. SageMaker supports both `registry/repository[:tag]` and `registry/repository[@digest]` image path formats. For more information, see [Using Your Own Algorithms with Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms.html).<br>Note:<br>The model artifacts in an Amazon S3 bucket and the Docker image for inference container in Amazon EC2 Container Registry must be in the same region as the model or endpoint you are creating. |
| `ImageConfig` | [ImageConfig](shapes-8.md#imageconfig) | no |  | Specifies whether the model container is in Amazon ECR or a private Docker registry accessible from your Amazon Virtual Private Cloud (VPC). For information about storing containers in a private Docker registry, see [Use a Private Docker Registry for Real-Time Inference Containers](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-containers-inference-private.html).<br>Note:<br>The model artifacts in an Amazon S3 bucket and the Docker image for inference container in Amazon EC2 Container Registry must be in the same region as the model or endpoint you are creating. |
| `Mode` | [ContainerMode](shapes-3.md#containermode) | no |  | Whether the container hosts a single model or multiple models. |
| `ModelDataUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 path where the model artifacts, which result from model training, are stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix). The S3 path is required for SageMaker built-in algorithms, but not if you use your own algorithms. For more information on built-in algorithms, see [Common Parameters](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-algo-docker-registry-paths.html).<br>Note:<br>The model artifacts must be in an S3 bucket that is in the same region as the model or endpoint you are creating.<br>If you provide a value for this parameter, SageMaker uses Amazon Web Services Security Token Service to download model artifacts from the S3 path you provide. Amazon Web Services STS is activated in your Amazon Web Services account by default. If you previously deactivated Amazon Web Services STS for a region, you need to reactivate Amazon Web Services STS for that region. For more information, see [Activating and Deactivating Amazon Web Services STS in an Amazon Web Services Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the Amazon Web Services Identity and Access Management User Guide.<br>Important:<br>If you use a built-in algorithm to create a model, SageMaker requires that you provide a S3 path to the model artifacts in `ModelDataUrl`. |
| `ModelDataSource` | [ModelDataSource](shapes-9.md#modeldatasource) | no |  | Specifies the location of ML model data to deploy.<br>Note:<br>Currently you cannot use `ModelDataSource` in conjunction with SageMaker batch transform, SageMaker serverless endpoints, SageMaker multi-model endpoints, and SageMaker Marketplace. |
| `AdditionalModelDataSources` | list<[AdditionalModelDataSource](shapes-9.md#additionalmodeldatasource)> | no | length 0..5 | Data sources that are available to your model in addition to the one that you specify for `ModelDataSource` when you use the `CreateModel` action. |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the Docker container. Don't include any sensitive data in your environment variables.<br>The maximum length of each key and value in the `Environment` map is 1024 bytes. The maximum length of all keys and values in the map, combined, is 32 KB. If you pass multiple containers to a `CreateModel` request, then the maximum length of all of their maps, combined, is also 32 KB. |
| `ModelPackageName` | string | no | length 1..176; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)(\/[0-9]{1,9})?$` | The name or Amazon Resource Name (ARN) of the model package to use to create the model. |
| `InferenceSpecificationName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The inference specification name in the model package version. |
| `MultiModelConfig` | [MultiModelConfig](shapes-6.md#multimodelconfig) | no |  | Specifies additional configuration for multi-model endpoints. |
| `ContainerMetricsConfig` | [ContainerMetricsConfig](shapes-6.md#containermetricsconfig) | no |  | The configuration for container metrics scraping. Specifies the metrics endpoint path and publishing frequency. If not specified when `EnableDetailedObservability` is `True`, the default path `/metrics` on port `8080` is used. For first-party and Deep Learning Containers (DLC), the endpoint path is determined automatically and this configuration is optional. |

### CustomFileSystem

- Kind: union
- A file system, created by you, that you assign to a user profile or space for an Amazon SageMaker AI Domain. Permitted users can access this file system in Amazon SageMaker AI Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EFSFileSystem` | [EFSFileSystem](shapes-3.md#efsfilesystem) | no |  | A custom file system in Amazon EFS. |
| `FSxLustreFileSystem` | [FSxLustreFileSystem](shapes-4.md#fsxlustrefilesystem) | no |  | A custom file system in Amazon FSx for Lustre. |
| `S3FileSystem` | [S3FileSystem](shapes-9.md#s3filesystem) | no |  | A custom file system in Amazon S3. This is only supported in Amazon SageMaker Unified Studio. |

### CustomFileSystemConfig

- Kind: union
- The settings for assigning a custom file system to a user profile or space for an Amazon SageMaker AI Domain. Permitted users can access this file system in Amazon SageMaker AI Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EFSFileSystemConfig` | [EFSFileSystemConfig](shapes-3.md#efsfilesystemconfig) | no |  | The settings for a custom Amazon EFS file system. |
| `FSxLustreFileSystemConfig` | [FSxLustreFileSystemConfig](shapes-4.md#fsxlustrefilesystemconfig) | no |  | The settings for a custom Amazon FSx for Lustre file system. |
| `S3FileSystemConfig` | [S3FileSystemConfig](shapes-9.md#s3filesystemconfig) | no |  | Configuration settings for a custom Amazon S3 file system. |

### DataSource

- Kind: structure
- Describes the location of the channel data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataSource` | [S3DataSource](shapes-9.md#s3datasource) | no |  | The S3 location of the data source that is associated with a channel. |
| `FileSystemDataSource` | [FileSystemDataSource](shapes-4.md#filesystemdatasource) | no |  | The file system that is associated with a channel. |
| `DatasetSource` | [DatasetSource](shapes-3.md#datasetsource) | no |  | The dataset resource that's associated with a channel. |

### DebugRuleEvaluationStatus

- Kind: structure
- Information about the status of the rule evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleConfigurationName` | string | no | length 1..256; pattern `.*` | The name of the rule configuration. |
| `RuleEvaluationJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the rule evaluation job. |
| `RuleEvaluationStatus` | [RuleEvaluationStatus](shapes-9.md#ruleevaluationstatus) | no |  | Status of the rule evaluation. |
| `StatusDetails` | string | no | length 0..1024; pattern `.*` | Details from the rule evaluation. |
| `LastModifiedTime` | timestamp | no |  | Timestamp when the rule evaluation status was last modified. |

### DefaultSpaceSettings

- Kind: structure
- The default settings for shared spaces that users create in the domain.<br>SageMaker applies these settings only to shared spaces. It doesn't apply them to private spaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the execution role for the space. |
| `SecurityGroups` | list<string> | no | length 0..5 | The security group IDs for the Amazon VPC that the space uses for communication. |
| `JupyterServerAppSettings` | [JupyterServerAppSettings](shapes-9.md#jupyterserverappsettings) | no |  |  |
| `KernelGatewayAppSettings` | [KernelGatewayAppSettings](shapes-9.md#kernelgatewayappsettings) | no |  |  |
| `JupyterLabAppSettings` | [JupyterLabAppSettings](shapes-9.md#jupyterlabappsettings) | no |  |  |
| `SpaceStorageSettings` | [DefaultSpaceStorageSettings](shapes-3.md#defaultspacestoragesettings) | no |  |  |
| `CustomPosixUserConfig` | [CustomPosixUserConfig](shapes-3.md#customposixuserconfig) | no |  |  |
| `CustomFileSystemConfigs` | list<[CustomFileSystemConfig](shapes-9.md#customfilesystemconfig)> | no | length 0..10 | The settings for assigning a custom file system to a domain. Permitted users can access this file system in Amazon SageMaker AI Studio. |

### DeploymentConfiguration

- Kind: structure
- The configuration to use when updating the AMI versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollingUpdatePolicy` | [RollingDeploymentPolicy](shapes-9.md#rollingdeploymentpolicy) | no |  | The policy that SageMaker uses when updating the AMI versions of the cluster. |
| `WaitIntervalInSeconds` | integer | no | range 0..3600 | The duration in seconds that SageMaker waits before updating more instances in the cluster. |
| `AutoRollbackConfiguration` | list<[AlarmDetails](shapes-1.md#alarmdetails)> | no | length 1..10 | An array that contains the alarms that SageMaker monitors to know whether to roll back the AMI update. |

### Destination

- Kind: structure
- An endpoint or inference component that serves a routing target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]+:[0-9]{12}:(endpoint\|inference-component)/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the endpoint or inference component. The destination can be in any account, and in any Amazon Web Services Region in the same partition as the inference router. To use a destination in another account, its owner must allow your account to invoke it through your router, in an endpoint policy. |
| `RoutingStatus` | [RoutingStatus](shapes-9.md#routingstatus) | no |  | Whether the inference router can send requests to the destination, as checked when you called `DescribeInferenceRouter`. This value isn't the destination's own status. SageMaker AI ignores this field in `CreateInferenceRouter` and `UpdateInferenceRouter` requests.<br>Routable<br>The destination is serving and the router can send it requests. A routable destination can still be overloaded.<br>Unroutable<br>The destination can't serve requests. For example, it's being created or has failed, or it has no capacity and no way to get any. A destination in your account that doesn't exist is also `Unroutable`.<br>Unknown<br>SageMaker AI couldn't check the destination, for example because you aren't allowed to describe it or the check timed out. The destination might still be serving. |

### EventDetails

- Kind: structure
- Detailed information about a specific event, including event metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventMetadata` | [EventMetadata](shapes-9.md#eventmetadata) | no |  | Metadata specific to the event, which may include information about the cluster, instance group, or instance involved. |

### EventMetadata

- Kind: union
- Metadata associated with a cluster event, which may include details about various resource types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cluster` | [ClusterMetadata](shapes-3.md#clustermetadata) | no |  | Metadata specific to cluster-level events. |
| `InstanceGroup` | [InstanceGroupMetadata](shapes-5.md#instancegroupmetadata) | no |  | Metadata specific to instance group-level events. |
| `InstanceGroupScaling` | [InstanceGroupScalingMetadata](shapes-5.md#instancegroupscalingmetadata) | no |  | Metadata related to instance group scaling events. |
| `Instance` | [InstanceMetadata](shapes-5.md#instancemetadata) | no |  | Metadata specific to instance-level events. |
| `DatabaseConfiguration` | [DatabaseConfigurationMetadata](shapes-3.md#databaseconfigurationmetadata) | no |  | Metadata specific to events about the external Slurm accounting database of the cluster. |
| `SlurmHealth` | [SlurmHealthMetadata](shapes-9.md#slurmhealthmetadata) | no |  | Metadata specific to events about the health of the Slurm components on the controller node of the cluster. |

### HiddenSageMakerImage

- Kind: structure
- The SageMaker images that are hidden from the Studio user interface. You must specify the SageMaker image name and version aliases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SageMakerImageName` | [SageMakerImageName](shapes-9.md#sagemakerimagename) | no |  | The SageMaker image name that you are hiding from the Studio user interface. |
| `VersionAliases` | list<string> | no | length 0..20 | The version aliases you are hiding from the Studio user interface. |

### JupyterLabAppSettings

- Kind: structure
- The settings for the JupyterLab application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |
| `CustomImages` | list<[CustomImage](shapes-3.md#customimage)> | no | length 0..200 | A list of custom SageMaker images that are configured to run as a JupyterLab app. |
| `LifecycleConfigArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the lifecycle configurations attached to the user profile or domain. To remove a lifecycle config, you must set `LifecycleConfigArns` to an empty list. |
| `CodeRepositories` | list<[CodeRepository](shapes-3.md#coderepository)> | no | length 0..10 | A list of Git repositories that SageMaker automatically displays to users for cloning in the JupyterLab application. |
| `AppLifecycleManagement` | [AppLifecycleManagement](shapes-5.md#applifecyclemanagement) | no |  | Indicates whether idle shutdown is activated for JupyterLab applications. |
| `EmrSettings` | [EmrSettings](shapes-3.md#emrsettings) | no |  | The configuration parameters that specify the IAM roles assumed by the execution role of SageMaker (assumable roles) and the cluster instances or job execution environments (execution roles or runtime roles) to manage and access resources required for running Amazon EMR clusters or Amazon EMR Serverless applications. |
| `BuiltInLifecycleConfigArn` | string | no | length 0..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:studio-lifecycle-config/.*\|None)$` | The lifecycle configuration that runs before the default lifecycle configuration. It can override changes made in the default lifecycle configuration. |

### JupyterServerAppSettings

- Kind: structure
- The JupyterServer app settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  | The default instance type and the Amazon Resource Name (ARN) of the default SageMaker AI image used by the JupyterServer app. If you use the `LifecycleConfigArns` parameter, then this parameter is also required. |
| `LifecycleConfigArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the Lifecycle Configurations attached to the JupyterServerApp. If you use this parameter, the `DefaultResourceSpec` parameter is also required.<br>Note:<br>To remove a Lifecycle Config, you must set `LifecycleConfigArns` to an empty list. |
| `CodeRepositories` | list<[CodeRepository](shapes-3.md#coderepository)> | no | length 0..10 | A list of Git repositories that SageMaker AI automatically displays to users for cloning in the JupyterServer application. |

### KernelGatewayAppSettings

- Kind: structure
- The KernelGateway app settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  | The default instance type and the Amazon Resource Name (ARN) of the default SageMaker AI image used by the KernelGateway app.<br>Note:<br>The Amazon SageMaker AI Studio UI does not use the default instance type value set here. The default instance type set here is used when Apps are created using the CLI or CloudFormation and the instance type parameter value is not passed. |
| `CustomImages` | list<[CustomImage](shapes-3.md#customimage)> | no | length 0..200 | A list of custom SageMaker AI images that are configured to run as a KernelGateway app.<br>The maximum number of custom images are as follows.<br>- On a domain level: 200<br>- On a space level: 5<br>- On a user profile level: 5 |
| `LifecycleConfigArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the Lifecycle Configurations attached to the the user profile or domain.<br>Note:<br>To remove a Lifecycle Config, you must set `LifecycleConfigArns` to an empty list. |

### ModelDataSource

- Kind: structure
- Specifies the location of ML model data to deploy. If specified, you must specify one and only one of the available data sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataSource` | [S3ModelDataSource](shapes-9.md#s3modeldatasource) | no |  | Specifies the S3 location of ML model data to deploy. |

### ModelPackageContainerDefinition

- Kind: structure
- Describes the Docker container for the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerHostname` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The DNS host name for the Docker container. |
| `Image` | string | no | length 0..255; pattern `^[\S]+$` | The Amazon Elastic Container Registry (Amazon ECR) path where inference code is stored.<br>If you are using your own custom algorithm instead of an algorithm provided by SageMaker, the inference code must meet SageMaker requirements. SageMaker supports both `registry/repository[:tag]` and `registry/repository[@digest]` image path formats. For more information, see [Using Your Own Algorithms with Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms.html). |
| `ImageDigest` | string | no | length 0..72; pattern `^[Ss][Hh][Aa]256:[0-9a-fA-F]{64}$` | An MD5 hash of the training algorithm that identifies the Docker image used for training. |
| `ModelDataUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where the model artifacts, which result from model training, are stored. This path must point to a single `gzip` compressed tar archive (`.tar.gz` suffix).<br>Note:<br>The model artifacts must be in an S3 bucket that is in the same region as the model package. |
| `ModelDataSource` | [ModelDataSource](shapes-9.md#modeldatasource) | no |  | Specifies the location of ML model data to deploy during endpoint creation. |
| `ProductId` | string | no | length 0..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Web Services Marketplace product ID of the model package. |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the Docker container. Each key and value in the `Environment` string to string map can have length of up to 1024. We support up to 16 entries in the map. |
| `ModelInput` | [ModelInput](shapes-6.md#modelinput) | no |  | A structure with Model Input details. |
| `Framework` | string | no |  | The machine learning framework of the model package container image. |
| `FrameworkVersion` | string | no | length 3..10; pattern `^[0-9]\.[A-Za-z0-9.-]+$` | The framework version of the Model Package Container Image. |
| `NearestModelName` | string | no |  | The name of a pre-trained machine learning benchmarked by Amazon SageMaker Inference Recommender model that matches your model. You can find a list of benchmarked models by calling `ListModelMetadata`. |
| `AdditionalModelDataSources` | list<[AdditionalModelDataSource](shapes-9.md#additionalmodeldatasource)> | no | length 0..5 | Data sources that are available to your model in addition to the one that you specify for `ModelDataSource` when you use the `CreateModelPackage` action. |
| `AdditionalS3DataSource` | [AdditionalS3DataSource](shapes-3.md#additionals3datasource) | no |  | The additional data source that is used during inference in the Docker container for your model package. |
| `ModelDataETag` | string | no |  | The ETag associated with Model Data URL. |
| `IsCheckpoint` | boolean | no |  | Specifies whether the model data is a training checkpoint. |
| `BaseModel` | [BaseModel](shapes-2.md#basemodel) | no |  | Identifies the foundation model that was used as the starting point for model customization. |

### MonitoringScheduleSummary

- Kind: structure
- Summarizes the monitoring schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring schedule. |
| `MonitoringScheduleArn` | string | yes | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the monitoring schedule. |
| `CreationTime` | timestamp | yes |  | The creation time of the monitoring schedule. |
| `LastModifiedTime` | timestamp | yes |  | The last time the monitoring schedule was modified. |
| `MonitoringScheduleStatus` | [ScheduleStatus](shapes-9.md#schedulestatus) | yes |  | The status of the monitoring schedule. |
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint using the monitoring schedule. |
| `MonitoringJobDefinitionName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring job definition that the schedule is for. |
| `MonitoringType` | [MonitoringType](shapes-6.md#monitoringtype) | no |  | The type of the monitoring job definition that the schedule is for. |

### MonitoringSource

- Kind: union
- The source that a model monitor configuration monitors. Specify exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SageMakerEndpoint` | [SageMakerEndpointSource](shapes-9.md#sagemakerendpointsource) | no |  | A SageMaker AI endpoint to monitor. |
| `BedrockModel` | [BedrockModelSource](shapes-2.md#bedrockmodelsource) | no |  | An Amazon Bedrock model to monitor. |

### PartnerAppConfig

- Kind: structure
- Configuration settings for the SageMaker Partner AI App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdminUsers` | list<string> | no | length 0..5 | The list of users that are given admin access to the SageMaker Partner AI App. |
| `Arguments` | map<string, string> | no | length 0..5 | This is a map of required inputs for a SageMaker Partner AI App. Based on the application type, the map is populated with a key and value pair that is specific to the user and application. |
| `AssignedGroupPatterns` | list<string> | no | length 0..10 | A list of Amazon Web Services IAM Identity Center group patterns that can access the SageMaker Partner AI App. Group names support wildcard matching using `*`. An empty list indicates the app will not use Identity Center group features. All groups specified in `RoleGroupAssignments` must match patterns in this list. |
| `RoleGroupAssignments` | list<[RoleGroupAssignment](shapes-9.md#rolegroupassignment)> | no | length 0..10 | A map of in-app roles to Amazon Web Services IAM Identity Center group patterns. Groups assigned to specific roles receive those permissions, while groups in `AssignedGroupPatterns` but not in this map receive default in-app role depending on app type. Group patterns support wildcard matching using `*`. Currently supported by Fiddler version 1.3 and later with roles: `ORG_MEMBER` (default) and `ORG_ADMIN`. |
| `EventBridgeConfiguration` | [PartnerAppEventBridgeConfiguration](shapes-12.md#partnerappeventbridgeconfiguration) | no |  | The Amazon EventBridge event bus that the SageMaker Partner AI App publishes alert events to. Supported only for Comet apps. If you don't specify this parameter, the app publishes to the default event bus in your account. |

### ProductionVariant

- Kind: structure
- Identifies a model that you want to host and the resources chosen to deploy for hosting it. If you are deploying multiple models, tell SageMaker how to distribute traffic among the models by specifying variant weights. For more information on production variants, check [Production variants](https://docs.aws.amazon.com/sagemaker/latest/dg/model-ab-testing.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the production variant. |
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model that you want to host. This is the name that you specified when creating the model. |
| `InitialInstanceCount` | integer | no | range 1.. | Number of instances to launch initially. |
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | no |  | The ML compute instance type. |
| `InstancePools` | list<[InstancePool](shapes-8.md#instancepool)> | no | length 1..5 | A list of instance pools for the production variant. Each instance pool specifies an instance type and its priority for provisioning. Use instance pools to configure heterogeneous endpoints that deploy models across multiple instance types. |
| `VariantInstanceProvisionTimeoutInSeconds` | integer | no | range 300..3600 | The timeout value, in seconds, for provisioning instances for the production variant. When SageMaker encounters an insufficient capacity error while provisioning instances, it retries with the next instance pool (if configured) or waits until the timeout expires. This timeout applies only to capacity provisioning and does not include the time for model download or container startup.<br>Valid values: 300 to 3600. |
| `InitialVariantWeight` | float | no | range 0.. | Determines initial traffic distribution among all of the models that you specify in the endpoint configuration. The traffic to a production variant is determined by the ratio of the `VariantWeight` to the sum of all `VariantWeight` values across all ProductionVariants. If unspecified, it defaults to 1.0. |
| `AcceleratorType` | [ProductionVariantAcceleratorType](shapes-8.md#productionvariantacceleratortype) | no |  | This parameter is no longer supported. Elastic Inference (EI) is no longer available.<br>This parameter was used to specify the size of the EI instance to use for the production variant. |
| `CoreDumpConfig` | [ProductionVariantCoreDumpConfig](shapes-8.md#productionvariantcoredumpconfig) | no |  | Specifies configuration for a core dump from the model container when the process crashes. |
| `ServerlessConfig` | [ProductionVariantServerlessConfig](shapes-8.md#productionvariantserverlessconfig) | no |  | The serverless configuration for an endpoint. Specifies a serverless endpoint configuration instead of an instance-based endpoint configuration. |
| `VolumeSizeInGB` | integer | no | range 1..512 | The size, in GB, of the ML storage volume attached to individual inference instance associated with the production variant. Currently only Amazon EBS gp2 storage volumes are supported. |
| `ModelDataDownloadTimeoutInSeconds` | integer | no | range 60..3600 | The timeout value, in seconds, to download and extract the model that you want to host from Amazon S3 to the individual inference instance associated with this production variant. |
| `ContainerStartupHealthCheckTimeoutInSeconds` | integer | no | range 60..3600 | The timeout value, in seconds, for your inference container to pass health check by SageMaker Hosting. For more information about health check, see [How Your Container Should Respond to Health Check (Ping) Requests](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-inference-code.html#your-algorithms-inference-algo-ping-requests). |
| `EnableSSMAccess` | boolean | no |  | You can use this parameter to turn on native Amazon Web Services Systems Manager (SSM) access for a production variant behind an endpoint. By default, SSM access is disabled for all production variants behind an endpoint. You can turn on or turn off SSM access for a production variant behind an existing endpoint by creating a new endpoint configuration and calling `UpdateEndpoint`. |
| `ManagedInstanceScaling` | [ProductionVariantManagedInstanceScaling](shapes-8.md#productionvariantmanagedinstancescaling) | no |  | Settings that control the range in the number of instances that the endpoint provisions as it scales up or down to accommodate traffic. |
| `RoutingConfig` | [ProductionVariantRoutingConfig](shapes-9.md#productionvariantroutingconfig) | no |  | Settings that control how the endpoint routes incoming traffic to the instances that the endpoint hosts. |
| `InferenceAmiVersion` | [ProductionVariantInferenceAmiVersion](shapes-8.md#productionvariantinferenceamiversion) | no |  | Specifies an option from a collection of preconfigured Amazon Machine Image (AMI) images. Each image is configured by Amazon Web Services with a set of software and driver versions. Amazon Web Services optimizes these configurations for different machine learning workloads.<br>By selecting an AMI version, you can ensure that your inference environment is compatible with specific software requirements, such as CUDA driver versions, Linux kernel versions, or Amazon Web Services Neuron driver versions.<br>The AMI version names, and their configurations, are the following:<br>al2-ami-sagemaker-inference-gpu-2<br>- Accelerator: GPU<br>- NVIDIA driver version: 535<br>- CUDA version: 12.2<br>al2-ami-sagemaker-inference-gpu-2-1<br>- Accelerator: GPU<br>- NVIDIA driver version: 535<br>- CUDA version: 12.2<br>- NVIDIA Container Toolkit with disabled CUDA-compat mounting<br>al2-ami-sagemaker-inference-gpu-3-1<br>- Accelerator: GPU<br>- NVIDIA driver version: 550<br>- CUDA version: 12.4<br>- NVIDIA Container Toolkit with disabled CUDA-compat mounting<br>al2023-ami-sagemaker-inference-gpu-4-1<br>- Accelerator: GPU<br>- NVIDIA driver version: 580<br>- CUDA version: 13.0<br>- NVIDIA Container Toolkit with disabled CUDA-compat mounting<br>al2-ami-sagemaker-inference-neuron-2<br>- Accelerator: Inferentia2 and Trainium<br>- Neuron driver version: 2.19 |
| `CapacityReservationConfig` | [ProductionVariantCapacityReservationConfig](shapes-8.md#productionvariantcapacityreservationconfig) | no |  | Settings for the capacity reservation for the compute instances that SageMaker AI reserves for an endpoint. |
| `AcceleratorPartitionLayouts` | list<[AcceleratorPartitionLayout](shapes-1.md#acceleratorpartitionlayout)> | no | length 1..32 | The accelerator partition layout for the accelerators backing this production variant. A layout lists the partition profiles to carve on the accelerators it applies to; on NVIDIA GPUs these are Multi-Instance GPU (MIG) profiles such as `mig-3g.40gb`. Specify a single layout: SageMaker applies it uniformly to every accelerator on the variant's instance type, and you place one inference component on each partition. Omit this field to use whole, unpartitioned accelerators. |

### ProductionVariantRoutingConfig

- Kind: structure
- Settings that control how the endpoint routes incoming traffic to the instances that the endpoint hosts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutingStrategy` | [RoutingStrategy](shapes-9.md#routingstrategy) | yes |  | Sets how the endpoint routes incoming traffic:<br>- `LEAST_OUTSTANDING_REQUESTS`: The endpoint routes requests to the specific instances that have more capacity to process them.<br>- `RANDOM`: The endpoint routes each request to a randomly chosen instance.<br>- `PREFIX_AWARE`: The endpoint routes requests that share the same prompt prefix to the same instance and, when that instance hosts more than one copy of the invoked inference component, to the same copy. When the number of in-flight requests on the selected instance or copy reaches the `ConcurrencyThreshold` value, the endpoint routes the request to another copy on that instance or to another instance. The endpoint applies prefix-aware routing only when two or more instances can serve the request.<br>- `KV_AWARE`: The endpoint routes each request to an instance that already holds the start of the request's prompt in its key-value (KV) cache, and weighs the length of that match against how busy each instance is. On an endpoint with inference components, the endpoint chooses among the copies of the invoked inference component in the same way. When the endpoint can't find an instance or copy that holds the start of the prompt and isn't too busy, it chooses an instance as it does with `LEAST_OUTSTANDING_REQUESTS`. `KV_AWARE` works only with supported containers, such as the SageMaker AI vLLM Deep Learning Container. |
| `PrefixAwareRoutingConfig` | [PrefixAwareRoutingConfig](shapes-7.md#prefixawareroutingconfig) | no |  | The configuration for prefix-aware routing. Specify this parameter only when you set `RoutingStrategy` to `PREFIX_AWARE`. |

### ProfilerRuleEvaluationStatus

- Kind: structure
- Information about the status of the rule evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleConfigurationName` | string | no | length 1..256; pattern `.*` | The name of the rule configuration. |
| `RuleEvaluationJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the rule evaluation job. |
| `RuleEvaluationStatus` | [RuleEvaluationStatus](shapes-9.md#ruleevaluationstatus) | no |  | Status of the rule evaluation. |
| `StatusDetails` | string | no | length 0..1024; pattern `.*` | Details from the rule evaluation. |
| `LastModifiedTime` | timestamp | no |  | Timestamp when the rule evaluation status was last modified. |

### RSessionAppSettings

- Kind: structure
- A collection of settings that apply to an `RSessionGateway` app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |
| `CustomImages` | list<[CustomImage](shapes-3.md#customimage)> | no | length 0..200 | A list of custom SageMaker AI images that are configured to run as a RSession app. |

### RStudioServerProDomainSettings

- Kind: structure
- A collection of settings that configure the `RStudioServerPro` Domain-level app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainExecutionRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the execution role for the `RStudioServerPro` Domain-level app. |
| `RStudioConnectUrl` | string | no |  | A URL pointing to an RStudio Connect server. |
| `RStudioPackageManagerUrl` | string | no |  | A URL pointing to an RStudio Package Manager server. |
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |

### RStudioServerProDomainSettingsForUpdate

- Kind: structure
- A collection of settings that update the current configuration for the `RStudioServerPro` Domain-level app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainExecutionRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The execution role for the `RStudioServerPro` Domain-level app. |
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |
| `RStudioConnectUrl` | string | no |  | A URL pointing to an RStudio Connect server. |
| `RStudioPackageManagerUrl` | string | no |  | A URL pointing to an RStudio Package Manager server. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `TrainingJob` |  |
| `Experiment` |  |
| `ExperimentTrial` |  |
| `ExperimentTrialComponent` |  |
| `Endpoint` |  |
| `Model` |  |
| `ModelPackage` |  |
| `ModelPackageGroup` |  |
| `Pipeline` |  |
| `PipelineExecution` |  |
| `FeatureGroup` |  |
| `FeatureMetadata` |  |
| `Image` |  |
| `ImageVersion` |  |
| `Project` |  |
| `HyperParameterTuningJob` |  |
| `ModelCard` |  |
| `PipelineVersion` |  |
| `Job` |  |
| `HubContent` |  |

### RetentionPolicy

- Kind: structure
- The retention policy for data stored on an Amazon Elastic File System volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HomeEfsFileSystem` | [RetentionType](shapes-9.md#retentiontype) | no |  | The default is `Retain`, which specifies to keep the data stored on the Amazon EFS volume.<br>Specify `Delete` to delete the data stored on the Amazon EFS volume. |

### RetentionType

- Kind: enum

| Value | Description |
|---|---|
| `Retain` |  |
| `Delete` |  |

### RetryStrategy

- Kind: structure
- The retry strategy to use when a training job fails due to an `InternalServerError`. `RetryStrategy` is specified as part of the `CreateTrainingJob` and `CreateHyperParameterTuningJob` requests. You can add the `StoppingCondition` parameter to the request to limit the training time for the complete job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumRetryAttempts` | integer | yes | range 1..30 | The number of times to retry the job. When the job is retried, it's `SecondaryStatus` is changed to `STARTING`. |

### RoleGroupAssignment

- Kind: structure
- Defines the mapping between an in-app role and the Amazon Web Services IAM Identity Center group patterns that should be assigned to that role within the SageMaker Partner AI App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 0..256; pattern `^(?!\s*$).+$` | The name of the in-app role within the SageMaker Partner AI App. The specific roles available depend on the app type and version. |
| `GroupPatterns` | list<string> | yes | length 1..10 | A list of Amazon Web Services IAM Identity Center group patterns that should be assigned to the specified role. Group patterns support wildcard matching using `*`. |

### RollingDeploymentPolicy

- Kind: structure
- The configurations that SageMaker uses when updating the AMI versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumBatchSize` | [CapacitySizeConfig](shapes-6.md#capacitysizeconfig) | yes |  | The maximum amount of instances in the cluster that SageMaker can update at a time. |
| `RollbackMaximumBatchSize` | [CapacitySizeConfig](shapes-6.md#capacitysizeconfig) | no |  | The maximum amount of instances in the cluster that SageMaker can roll back at a time. |

### RollingUpdatePolicy

- Kind: structure
- Specifies a rolling deployment strategy for updating a SageMaker endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumBatchSize` | [CapacitySize](shapes-2.md#capacitysize) | yes |  | Batch size for each rolling step to provision capacity and turn on traffic on the new endpoint fleet, and terminate capacity on the old endpoint fleet. Value must be between 5% to 50% of the variant's total instance count. |
| `WaitIntervalInSeconds` | integer | yes | range 0..3600 | The length of the baking period, during which SageMaker monitors alarms for each batch on the new fleet. |
| `MaximumExecutionTimeoutInSeconds` | integer | no | range 600..28800 | The time limit for the total deployment. Exceeding this limit causes a timeout. |
| `RollbackMaximumBatchSize` | [CapacitySize](shapes-2.md#capacitysize) | no |  | Batch size for rollback to the old endpoint fleet. Each rolling step to provision capacity and turn on traffic on the old endpoint fleet, and terminate capacity on the new endpoint fleet. If this field is absent, the default value will be set to 100% of total capacity which means to bring up the whole capacity of the old fleet at once during rollback. |

### RootAccess

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### RoutingStatus

- Kind: enum
- Whether an inference router can send requests to a destination.

| Value | Description |
|---|---|
| `Routable` | The destination is serving, and the inference router can send it requests. |
| `Unroutable` | The destination can't serve requests now, or it doesn't exist in your account. |
| `Unknown` | SageMaker AI couldn't check the destination. The destination might be serving. |

### RoutingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `LEAST_OUTSTANDING_REQUESTS` |  |
| `RANDOM` |  |
| `PREFIX_AWARE` |  |
| `KV_AWARE` |  |

### RoutingTarget

- Kind: structure
- A model that an inference router serves, and the destinations that can serve it. When you invoke the router, you name the routing target, and the router sends the request to one of its destinations.<br>Every destination in a routing target must serve the same model, with the same request and response format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the routing target. Callers specify this name in the `RoutingTargetName` parameter when they invoke the inference router. The name must be unique within the router. |
| `Destinations` | list<[Destination](shapes-9.md#destination)> | yes | length 1..10 | The endpoints and inference components that serve the routing target. Each destination can appear only once in a routing target.<br>In an asynchronous routing target, every destination must be an asynchronous inference endpoint. In a real-time routing target, no destination can be one. SageMaker AI checks an endpoint in another account with your credentials, so both your IAM policy and the endpoint policy must allow `sagemaker:DescribeEndpoint`. If an endpoint can't be checked, for example because it isn't found or can't be read in time, it's accepted, and requests to it fail if it's the wrong mode. |
| `AsyncInferenceConfig` | [RoutingTargetAsyncInferenceConfig](shapes-9.md#routingtargetasyncinferenceconfig) | no |  | The asynchronous inference settings of the routing target. Specify this setting to make the routing target asynchronous. If you omit it, the routing target serves real-time requests.<br>Asynchronous routing targets aren't available in all Amazon Web Services Regions. For information about asynchronous routing targets and Region availability, see [Send asynchronous requests through an inference router](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router-async.html).<br>Because `UpdateInferenceRouter` replaces all routing targets, include this setting in every update of an asynchronous routing target.<br>For information about asynchronous routing targets, see [Send asynchronous requests through an inference router](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router-async.html). |
| `RoutingPreference` | [InferenceRouterRoutingPreference](shapes-5.md#inferencerouterroutingpreference) | no |  | How the inference router chooses among the routing target's destinations. The default is `LocalRegionFirst`.<br>LocalRegionFirst<br>The router uses destinations in its own Region first. When the request leaves the Region, the router spreads it across healthy destinations in other Regions.<br>InstancePoolOrder<br>The router prefers destinations by instance type first and by Region second. Every destination must be an endpoint that lists the same two or more instance types, each with a different priority, in the same priority order. This value is supported only for asynchronous routing targets.<br>With either value, the router uses destinations whose health or capacity is reduced after the others, but doesn't exclude them. |

### RoutingTargetAsyncInferenceClientConfig

- Kind: structure
- How the inference router submits asynchronous requests to the destinations of a routing target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxTimeInBacklogSeconds` | integer | no | range 60..21600 | The maximum time, in seconds, that a request can wait at a destination before the inference router moves it to another destination. The default is 900 seconds. |

### RoutingTargetAsyncInferenceConfig

- Kind: structure
- The asynchronous inference settings of a routing target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputConfig` | [RoutingTargetAsyncInferenceOutputConfig](shapes-9.md#routingtargetasyncinferenceoutputconfig) | yes |  | The Amazon S3 locations for the results of asynchronous requests, and the notification settings. |
| `ClientConfig` | [RoutingTargetAsyncInferenceClientConfig](shapes-9.md#routingtargetasyncinferenceclientconfig) | no |  | How the inference router submits requests to destinations. |

### RoutingTargetAsyncInferenceNotificationConfig

- Kind: structure
- The Amazon SNS topics that the inference router publishes to. The router publishes one notification for each request. The notification contains the location of the result, not the result itself. The destination endpoints also send their own notifications, if they're configured to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuccessTopic` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:sns:[a-z0-9-]*:[0-9]{12}:[a-zA-Z0-9_.-]+$` | The ARN of the Amazon SNS topic to publish to when a request completes. The topic must be a standard topic, and can be in any Amazon Web Services Region. |
| `ErrorTopic` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:sns:[a-z0-9-]*:[0-9]{12}:[a-zA-Z0-9_.-]+$` | The ARN of the Amazon SNS topic to publish to when a request fails, or when the router can't place it on any destination. The topic must be a standard topic, and can be in any Amazon Web Services Region. |

### RoutingTargetAsyncInferenceOutputConfig

- Kind: structure
- The output settings for the asynchronous requests of a routing target. Every destination writes to the same locations. `CreateInferenceRouter` and `UpdateInferenceRouter` don't check who owns the buckets. If another account owns the output bucket, requests fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | yes | length 1..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 location for the results of successful requests. The bucket must be in the inference router's Amazon Web Services Region and owned by the router's account. |
| `S3FailurePath` | string | yes | length 1..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 location for the failure details of failed requests. The bucket must be in the inference router's Amazon Web Services Region and owned by the router's account. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The KMS key that encrypts the results in Amazon S3. You can specify a key ID, key ARN, alias name, or alias ARN. If any destination is in a different account or Amazon Web Services Region from the inference router, specify a key ARN or an alias ARN. |
| `NotificationConfig` | [RoutingTargetAsyncInferenceNotificationConfig](shapes-9.md#routingtargetasyncinferencenotificationconfig) | no |  | The Amazon SNS topics that the inference router publishes to when a request completes or fails. |

### RuleEvaluationStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `NoIssuesFound` |  |
| `IssuesFound` |  |
| `Error` |  |
| `Stopping` |  |
| `Stopped` |  |

### S3DataDistribution

- Kind: enum

| Value | Description |
|---|---|
| `FullyReplicated` |  |
| `ShardedByS3Key` |  |

### S3DataSource

- Kind: structure
- Describes the S3 data source.<br>Your input bucket must be in the same Amazon Web Services region as your training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataType` | [S3DataType](shapes-9.md#s3datatype) | yes |  | If you choose `S3Prefix`, `S3Uri` identifies a key name prefix. SageMaker uses all objects that match the specified key name prefix for model training.<br>If you choose `ManifestFile`, `S3Uri` identifies an object that is a manifest file containing a list of object keys that you want SageMaker to use for model training.<br>If you choose `AugmentedManifestFile`, `S3Uri` identifies an object that is an augmented manifest file in JSON lines format. This file contains the data you want to use for model training. `AugmentedManifestFile` can only be used if the Channel's input mode is `Pipe`.<br>If you choose `Converse`, `S3Uri` identifies an Amazon S3 location that contains data formatted according to Converse format. This format structures conversational messages with specific roles and content types used for training and fine-tuning foundational models. |
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Depending on the value specified for the `S3DataType`, identifies either a key name prefix or a manifest. For example:<br>- A key name prefix might look like this: `s3://bucketname/exampleprefix/`<br>- A manifest might look like this: `s3://bucketname/example.manifest`<br>A manifest is an S3 object which is a JSON file consisting of an array of elements. The first element is a prefix which is followed by one or more suffixes. SageMaker appends the suffix elements to the prefix to get a full set of `S3Uri`. Note that the prefix must be a valid non-empty `S3Uri` that precludes users from specifying a manifest whose individual `S3Uri` is sourced from different S3 buckets.<br>The following code example shows a valid manifest format:<br>`[ {"prefix": "s3://customer_bucket/some/prefix/"},`<br>`"relative/path/to/custdata-1",`<br>`"relative/path/custdata-2",`<br>`...`<br>`"relative/path/custdata-N"`<br>`]`<br>This JSON is equivalent to the following `S3Uri` list:<br>`s3://customer_bucket/some/prefix/relative/path/to/custdata-1`<br>`s3://customer_bucket/some/prefix/relative/path/custdata-2`<br>`...`<br>`s3://customer_bucket/some/prefix/relative/path/custdata-N`<br>The complete set of `S3Uri` in this manifest is the input data for the channel for this data source. The object that each `S3Uri` points to must be readable by the IAM role that SageMaker uses to perform tasks on your behalf.<br>Your input bucket must be located in same Amazon Web Services region as your training job. |
| `S3DataDistributionType` | [S3DataDistribution](shapes-9.md#s3datadistribution) | no |  | If you want SageMaker to replicate the entire dataset on each ML compute instance that is launched for model training, specify `FullyReplicated`.<br>If you want SageMaker to replicate a subset of data on each ML compute instance that is launched for model training, specify `ShardedByS3Key`. If there are n ML compute instances launched for a training job, each instance gets approximately 1/n of the number of S3 objects. In this case, model training on each machine uses only the subset of training data.<br>Don't choose more ML compute instances for training than available S3 objects. If you do, some nodes won't get any data and you will pay for nodes that aren't getting any training data. This applies in both File and Pipe modes. Keep this in mind when developing algorithms.<br>In distributed training, where you use multiple ML compute EC2 instances, you might choose `ShardedByS3Key`. If the algorithm requires copying training data to the ML storage volume (when `TrainingInputMode` is set to `File`), this copies 1/n of the number of objects. |
| `AttributeNames` | list<string> | no | length 0..16 | A list of one or more attribute names to use that are found in a specified augmented manifest file. |
| `InstanceGroupNames` | list<string> | no | length 0..5 | A list of names of instance groups that get data from the S3 data source. |
| `ModelAccessConfig` | [ModelAccessConfig](shapes-6.md#modelaccessconfig) | no |  |  |
| `HubAccessConfig` | [HubAccessConfig](shapes-4.md#hubaccessconfig) | no |  | The configuration for a private hub model reference that points to a SageMaker JumpStart public hub model. |

### S3DataType

- Kind: enum

| Value | Description |
|---|---|
| `ManifestFile` |  |
| `S3Prefix` |  |
| `AugmentedManifestFile` |  |
| `Converse` |  |

### S3FileSystem

- Kind: structure
- A custom file system in Amazon S3. This is only supported in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length ..1024; pattern `^(s3)://([^/]+)/?(.*)$` | The Amazon S3 URI that specifies the location in S3 where files are stored, which is mounted within the Studio environment. For example: `s3://<bucket-name>/<prefix>/`. |

### S3FileSystemConfig

- Kind: structure
- Configuration for the custom Amazon S3 file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MountPath` | string | no | length 0..1024 | The file system path where the Amazon S3 storage location will be mounted within the Amazon SageMaker Studio environment. |
| `S3Uri` | string | yes | length ..1024; pattern `^(s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the S3 file system configuration. |

### S3ModelDataSource

- Kind: structure
- Specifies the S3 location of ML model data to deploy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Specifies the S3 path of ML model data to deploy. |
| `S3DataType` | [S3ModelDataType](shapes-9.md#s3modeldatatype) | yes |  | Specifies the type of ML model data to deploy.<br>If you choose `S3Prefix`, `S3Uri` identifies a key name prefix. SageMaker uses all objects that match the specified key name prefix as part of the ML model data to deploy. A valid key name prefix identified by `S3Uri` always ends with a forward slash (/).<br>If you choose `S3Object`, `S3Uri` identifies an object that is the ML model data to deploy. |
| `CompressionType` | [ModelCompressionType](shapes-6.md#modelcompressiontype) | yes |  | Specifies how the ML model data is prepared.<br>If you choose `Gzip` and choose `S3Object` as the value of `S3DataType`, `S3Uri` identifies an object that is a gzip-compressed TAR archive. SageMaker will attempt to decompress and untar the object during model deployment.<br>If you choose `None` and chooose `S3Object` as the value of `S3DataType`, `S3Uri` identifies an object that represents an uncompressed ML model to deploy.<br>If you choose None and choose `S3Prefix` as the value of `S3DataType`, `S3Uri` identifies a key name prefix, under which all objects represents the uncompressed ML model to deploy.<br>If you choose None, then SageMaker will follow rules below when creating model data files under /opt/ml/model directory for use by your inference code:<br>- If you choose `S3Object` as the value of `S3DataType`, then SageMaker will split the key of the S3 object referenced by `S3Uri` by slash (/), and use the last part as the filename of the file holding the content of the S3 object.<br>- If you choose `S3Prefix` as the value of `S3DataType`, then for each S3 object under the key name pefix referenced by `S3Uri`, SageMaker will trim its key by the prefix, and use the remainder as the path (relative to `/opt/ml/model`) of the file holding the content of the S3 object. SageMaker will split the remainder by slash (/), using intermediate parts as directory names and the last part as filename of the file holding the content of the S3 object.<br>- Do not use any of the following as file names or directory names:<br>- An empty or blank string<br>- A string which contains null bytes<br>- A string longer than 255 bytes<br>- A single dot (`.`)<br>- A double dot (`..`)<br>- Ambiguous file names will result in model deployment failure. For example, if your uncompressed ML model consists of two S3 objects `s3://mybucket/model/weights` and `s3://mybucket/model/weights/part1` and you specify `s3://mybucket/model/` as the value of `S3Uri` and `S3Prefix` as the value of `S3DataType`, then it will result in name clash between `/opt/ml/model/weights` (a regular file) and `/opt/ml/model/weights/` (a directory).<br>- Do not organize the model artifacts in [S3 console using folders](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-folders.html). When you create a folder in S3 console, S3 creates a 0-byte object with a key set to the folder name you provide. They key of the 0-byte object ends with a slash (/) which violates SageMaker restrictions on model artifact file names, leading to model deployment failure. |
| `ModelAccessConfig` | [ModelAccessConfig](shapes-6.md#modelaccessconfig) | no |  | Specifies the access configuration file for the ML model. You can explicitly accept the model end-user license agreement (EULA) within the `ModelAccessConfig`. You are responsible for reviewing and complying with any applicable license terms and making sure they are acceptable for your use case before downloading or using a model. |
| `HubAccessConfig` | [InferenceHubAccessConfig](shapes-5.md#inferencehubaccessconfig) | no |  | Configuration information for hub access. |
| `ManifestS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the manifest file. The manifest file is a CSV file that stores the artifact locations. |
| `ETag` | string | no |  | The ETag associated with S3 URI. |
| `ManifestEtag` | string | no |  | The ETag associated with Manifest S3 URI. |

### S3ModelDataType

- Kind: enum

| Value | Description |
|---|---|
| `S3Prefix` |  |
| `S3Object` |  |

### S3Presign

- Kind: structure
- This object defines the access restrictions to Amazon S3 resources that are included in custom worker task templates using the Liquid filter, `grant_read_access`.<br>To learn more about how custom templates are created, see [Create custom worker task templates](https://docs.aws.amazon.com/sagemaker/latest/dg/a2i-custom-templates.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamPolicyConstraints` | [IamPolicyConstraints](shapes-4.md#iampolicyconstraints) | no |  | Use this parameter to specify the allowed request source. Possible sources are either `SourceIp` or `VpcSourceIp`. |

### S3StorageConfig

- Kind: structure
- The Amazon Simple Storage (Amazon S3) location and security configuration for `OfflineStore`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 URI, or location in Amazon S3, of `OfflineStore`.<br>S3 URIs have a format similar to the following: `s3://example-bucket/prefix/`. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (KMS) key ARN of the key used to encrypt any objects written into the `OfflineStore` S3 location.<br>The IAM `roleARN` that is passed as a parameter to `CreateFeatureGroup` must have below permissions to the `KmsKeyId`:<br>- `"kms:GenerateDataKey"` |
| `ResolvedOutputS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 path where offline records are written. |

### SageMakerEndpointSource

- Kind: structure
- A SageMaker AI endpoint that a model monitor configuration monitors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. |
| `VariantName` | string | no | length 1..63 | The name of the production variant on the endpoint. |

### SageMakerImageName

- Kind: enum

| Value | Description |
|---|---|
| `sagemaker_distribution` |  |

### SageMakerResourceName

- Kind: enum

| Value | Description |
|---|---|
| `training-job` |  |
| `hyperpod-cluster` |  |
| `endpoint` |  |
| `studio-apps` |  |

### SagemakerServicecatalogStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ScalingPolicyMetric

- Kind: structure
- The metric for a scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationsPerInstance` | integer | no |  | The number of invocations sent to a model, normalized by `InstanceCount` in each ProductionVariant. `1/numberOfInstances` is sent as the value on each request, where `numberOfInstances` is the number of active instances for the ProductionVariant behind the endpoint at the time of the request. |
| `ModelLatency` | integer | no |  | The interval of time taken by a model to respond as viewed from SageMaker. This interval includes the local communication times taken to send the request and to fetch the response from the container of a model and the time taken to complete the inference in the container. |

### ScalingPolicyObjective

- Kind: structure
- An object where you specify the anticipated traffic pattern for an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinInvocationsPerMinute` | integer | no |  | The minimum number of expected requests to your endpoint per minute. |
| `MaxInvocationsPerMinute` | integer | no |  | The maximum number of expected requests to your endpoint per minute. |

### ScheduleConfig

- Kind: structure
- Configuration details about the monitoring schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleExpression` | string | yes | length 1..256 | A cron expression that describes details about the monitoring schedule.<br>The supported cron expressions are:<br>- If you want to set the job to start every hour, use the following:<br>`Hourly: cron(0 * ? * * *)`<br>- If you want to start the job daily:<br>`cron(0 [00-23] ? * * *)`<br>- If you want to run the job one time, immediately, use the following keyword:<br>`NOW`<br>For example, the following are valid cron expressions:<br>- Daily at noon UTC: `cron(0 12 ? * * *)`<br>- Daily at midnight UTC: `cron(0 0 ? * * *)`<br>To support running every 6, 12 hours, the following are also supported:<br>`cron(0 [00-23]/[01-24] ? * * *)`<br>For example, the following are valid cron expressions:<br>- Every 12 hours, starting at 5pm UTC: `cron(0 17/12 ? * * *)`<br>- Every two hours starting at midnight: `cron(0 0/2 ? * * *)`<br>Note:<br>- Even though the cron expression is set to start at 5PM UTC, note that there could be a delay of 0-20 minutes from the actual requested time to run the execution.<br>- We recommend that if you would like a daily schedule, you do not provide this parameter. Amazon SageMaker AI will pick a time for running every day.<br>You can also specify the keyword `NOW` to run the monitoring job immediately, one time, without recurring. |
| `DataAnalysisStartTime` | string | no |  | Sets the start time for a monitoring job window. Express this time as an offset to the times that you schedule your monitoring jobs to run. You schedule monitoring jobs with the `ScheduleExpression` parameter. Specify this offset in ISO 8601 duration format. For example, if you want to monitor the five hours of data in your dataset that precede the start of each monitoring job, you would specify: `"-PT5H"`.<br>The start time that you specify must not precede the end time that you specify by more than 24 hours. You specify the end time with the `DataAnalysisEndTime` parameter.<br>If you set `ScheduleExpression` to `NOW`, this parameter is required. |
| `DataAnalysisEndTime` | string | no |  | Sets the end time for a monitoring job window. Express this time as an offset to the times that you schedule your monitoring jobs to run. You schedule monitoring jobs with the `ScheduleExpression` parameter. Specify this offset in ISO 8601 duration format. For example, if you want to end the window one hour before the start of each monitoring job, you would specify: `"-PT1H"`.<br>The end time that you specify must not follow the start time that you specify by more than 24 hours. You specify the start time with the `DataAnalysisStartTime` parameter.<br>If you set `ScheduleExpression` to `NOW`, this parameter is required. |

### ScheduleStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Failed` |  |
| `Scheduled` |  |
| `Stopped` |  |

### ScheduledUpdateConfig

- Kind: structure
- The configuration object of the schedule that SageMaker follows when updating the AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleExpression` | string | yes | length 1..256 | A cron expression that specifies the schedule that SageMaker follows when updating the AMI. |
| `DeploymentConfig` | [DeploymentConfiguration](shapes-9.md#deploymentconfiguration) | no |  | The configuration to use when updating the AMI versions. |

### SchedulerConfig

- Kind: structure
- Cluster policy configuration. This policy is used for task prioritization and fair-share allocation. This helps prioritize critical workloads and distributes idle compute across entities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PriorityClasses` | list<[PriorityClass](shapes-7.md#priorityclass)> | no | length 0..10 | List of the priority classes, `PriorityClass`, of the cluster policy. When specified, these class configurations define how tasks are queued. |
| `FairShare` | [FairShare](shapes-4.md#fairshare) | no |  | When enabled, entities borrow idle compute based on their assigned `FairShareWeight`.<br>When disabled, entities borrow idle compute based on a first-come first-serve basis.<br>Default is `Enabled`. |
| `IdleResourceSharing` | [IdleResourceSharing](shapes-4.md#idleresourcesharing) | no |  | Configuration for sharing idle compute resources across entities in the cluster. When enabled, unallocated resources are automatically calculated and made available for entities to borrow. |

### SchedulerConfigComponent

- Kind: enum

| Value | Description |
|---|---|
| `PriorityClasses` |  |
| `FairShare` |  |
| `IdleResourceSharing` |  |

### SchedulerResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `CreateFailed` |  |
| `CreateRollbackFailed` |  |
| `Created` |  |
| `Updating` |  |
| `UpdateFailed` |  |
| `UpdateRollbackFailed` |  |
| `Updated` |  |
| `Deleting` |  |
| `DeleteFailed` |  |
| `DeleteRollbackFailed` |  |
| `Deleted` |  |

### SearchExpression

- Kind: structure
- A multi-expression that searches for the specified resource or resources in a search. All resource objects that satisfy the expression's condition are included in the search results. You must specify at least one subexpression, filter, or nested filter. A `SearchExpression` can contain up to twenty elements.<br>A `SearchExpression` contains the following components:<br>- A list of `Filter` objects. Each filter defines a simple Boolean expression comprised of a resource property name, Boolean operator, and value.<br>- A list of `NestedFilter` objects. Each nested filter defines a list of Boolean expressions using a list of resource properties. A nested filter is satisfied if a single object in the list satisfies all Boolean expressions.<br>- A list of `SearchExpression` objects. A search expression object can be nested in a list of search expression objects.<br>- A Boolean operator: `And` or `Or`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-7.md#filter)> | no | length 1..20 | A list of filter objects. |
| `NestedFilters` | list<[NestedFilters](shapes-7.md#nestedfilters)> | no | length 1..20 | A list of nested filter objects. |
| `SubExpressions` | list<[SearchExpression](shapes-9.md#searchexpression)> | no | length 1..20 | A list of search expression objects. |
| `Operator` | [BooleanOperator](shapes-2.md#booleanoperator) | no |  | A Boolean operator used to evaluate the search expression. If you want every conditional statement in all lists to be satisfied for the entire search expression to be true, specify `And`. If only a single conditional statement needs to be true for the entire search expression to be true, specify `Or`. The default value is `And`. |

### SearchSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### SecondaryStatus

- Kind: enum

| Value | Description |
|---|---|
| `Starting` |  |
| `LaunchingMLInstances` |  |
| `PreparingTrainingStack` |  |
| `Downloading` |  |
| `DownloadingTrainingImage` |  |
| `Training` |  |
| `Uploading` |  |
| `Stopping` |  |
| `Stopped` |  |
| `MaxRuntimeExceeded` |  |
| `Completed` |  |
| `Failed` |  |
| `Interrupted` |  |
| `MaxWaitTimeExceeded` |  |
| `Updating` |  |
| `Restarting` |  |
| `Pending` |  |

### SecondaryStatusTransition

- Kind: structure
- An array element of `SecondaryStatusTransitions` for [DescribeTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrainingJob.html). It provides additional details about a status that the training job has transitioned through. A training job can be in one of several states, for example, starting, downloading, training, or uploading. Within each state, there are a number of intermediate states. For example, within the starting state, SageMaker could be starting the training job or launching the ML instances. These transitional states are referred to as the job's secondary status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SecondaryStatus](shapes-9.md#secondarystatus) | yes |  | Contains a secondary status information from a training job.<br>Status might be one of the following secondary statuses:<br>InProgress<br>- `Starting` - Starting the training job.<br>- `Downloading` - An optional stage for algorithms that support `File` training input mode. It indicates that data is being downloaded to the ML storage volumes.<br>- `Training` - Training is in progress.<br>- `Uploading` - Training is complete and the model artifacts are being uploaded to the S3 location.<br>Completed<br>- `Completed` - The training job has completed.<br>Failed<br>- `Failed` - The training job has failed. The reason for the failure is returned in the `FailureReason` field of `DescribeTrainingJobResponse`.<br>Stopped<br>- `MaxRuntimeExceeded` - The job stopped because it exceeded the maximum allowed runtime.<br>- `Stopped` - The training job has stopped.<br>Stopping<br>- `Stopping` - Stopping the training job.<br>We no longer support the following secondary statuses:<br>- `LaunchingMLInstances`<br>- `PreparingTrainingStack`<br>- `DownloadingTrainingImage` |
| `StartTime` | timestamp | yes |  | A timestamp that shows when the training job transitioned to the current secondary status state. |
| `EndTime` | timestamp | no |  | A timestamp that shows when the training job transitioned out of this secondary status state into another secondary status state or when the training job has ended. |
| `StatusMessage` | string | no |  | A detailed description of the progress within a secondary status.<br>SageMaker provides secondary statuses and status messages that apply to each of them:<br>Starting<br>- Starting the training job.<br>- Launching requested ML instances.<br>- Insufficient capacity error from EC2 while launching instances, retrying!<br>- Launched instance was unhealthy, replacing it!<br>- Preparing the instances for training.<br>Training<br>- Training image download completed. Training in progress.<br>Important:<br>Status messages are subject to change. Therefore, we recommend not including them in code that programmatically initiates actions. For examples, don't use status messages in if statements.<br>To have an overview of your training job's progress, view `TrainingJobStatus` and `SecondaryStatus` in [DescribeTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrainingJob.html), and `StatusMessage` together. For example, at the start of a training job, you might see the following:<br>- `TrainingJobStatus` - InProgress<br>- `SecondaryStatus` - Training<br>- `StatusMessage` - Downloading the training image |

### SelectedStep

- Kind: structure
- A step selected to run in selective execution mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepName` | string | yes | length 0..256 | The name of the pipeline step. |

### SelectiveExecutionConfig

- Kind: structure
- The selective execution configuration applied to the pipeline run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourcePipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The ARN from a reference execution of the current pipeline. Used to copy input collaterals needed for the selected steps to run. The execution status of the pipeline can be either `Failed` or `Success`.<br>This field is required if the steps you specify for `SelectedSteps` depend on output collaterals from any non-specified pipeline steps. For more information, see [Selective Execution for Pipeline Steps](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines-selective-ex.html). |
| `SelectedSteps` | list<[SelectedStep](shapes-9.md#selectedstep)> | yes | length 1..50 | A list of pipeline steps to run. All step(s) in all path(s) between two selected steps should be included. |

### SelectiveExecutionResult

- Kind: structure
- The ARN from an execution of the current pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourcePipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The ARN from an execution of the current pipeline. |

### ServerlessJobConfig

- Kind: structure
- The configuration for the serverless training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseModelArn` | string | yes | length 1..2048; pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub-content\/)[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}\/Model\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(\/\d{1,4}.\d{1,4}.\d{1,4})?$` | The base model Amazon Resource Name (ARN) in [SageMaker Public Hub](https://docs.aws.amazon.com/sagemaker/latest/dg/jumpstart-foundation-models-use.html). SageMaker always selects the latest version of the provided model. |
| `AcceptEula` | boolean | no |  | Specifies agreement to the model end-user license agreement (EULA). The `AcceptEula` value must be explicitly defined as `True` in order to accept the EULA that this model requires. You are responsible for reviewing and complying with any applicable license terms and making sure they are acceptable for your use case before downloading or using a model. For more information, see [End-user license agreements](https://docs.aws.amazon.com/sagemaker/latest/dg/jumpstart-foundation-models-choose.html#jumpstart-foundation-models-choose-eula) section for more details on accepting the EULA. |
| `JobType` | [ServerlessJobType](shapes-9.md#serverlessjobtype) | yes |  | The serverless training job type. |
| `CustomizationTechnique` | [CustomizationTechnique](shapes-3.md#customizationtechnique) | no |  | The model customization technique. |
| `Peft` | [Peft](shapes-7.md#peft) | no |  | The parameter-efficient fine-tuning configuration. |
| `EvaluationType` | [EvaluationType](shapes-3.md#evaluationtype) | no |  | The evaluation job type. Required when serverless job type is `Evaluation`. |
| `EvaluatorArn` | string | no | pattern `.*` | The evaluator Amazon Resource Name (ARN) used as reward function or reward prompt. |
| `SequenceLength` | string | no | length 1..50; pattern `^\d+K$` | The maximum sequence length, in tokens, that the customization job supports. SageMaker uses this value to select a training configuration for the base model that you specify. The value must be an integer value from `1K` to `1024K` (for example, `32K`).<br>If you don't specify a value, SageMaker selects a training configuration based on the other values that you specify. The selection is not restricted to a particular sequence length. |

### ServerlessJobType

- Kind: enum

| Value | Description |
|---|---|
| `FineTuning` |  |
| `Evaluation` |  |

### ServiceCatalogProvisionedProductDetails

- Kind: structure
- Details of a provisioned service catalog product. For information about service catalog, see [What is Amazon Web Services Service Catalog](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisionedProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The ID of the provisioned product. |
| `ProvisionedProductStatusMessage` | string | no | pattern `.*` | The current status of the product.<br>- `AVAILABLE` - Stable state, ready to perform any operation. The most recent operation succeeded and completed.<br>- `UNDER_CHANGE` - Transitive state. Operations performed might not have valid results. Wait for an AVAILABLE status before performing operations.<br>- `TAINTED` - Stable state, ready to perform any operation. The stack has completed the requested operation but is not exactly what was requested. For example, a request to update to a new version failed and the stack rolled back to the current version.<br>- `ERROR` - An unexpected error occurred. The provisioned product exists but the stack is not running. For example, CloudFormation received a parameter value that was not valid and could not launch the stack.<br>- `PLAN_IN_PROGRESS` - Transitive state. The plan operations were performed to provision a new product, but resources have not yet been created. After reviewing the list of resources to be created, execute the plan. Wait for an AVAILABLE status before performing operations. |

### ServiceCatalogProvisioningDetails

- Kind: structure
- Details that you specify to provision a service catalog product. For information about service catalog, see [What is Amazon Web Services Service Catalog](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The ID of the product to provision. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The ID of the provisioning artifact. |
| `PathId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The path identifier of the product. This value is optional if the product has a default path, and required if the product has more than one path. |
| `ProvisioningParameters` | list<[ProvisioningParameter](shapes-8.md#provisioningparameter)> | no |  | A list of key value pairs that you specify when you provision a product. |

### ServiceCatalogProvisioningUpdateDetails

- Kind: structure
- Details that you specify to provision a service catalog product. For information about service catalog, see [What is Amazon Web Services Service Catalog](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The ID of the provisioning artifact. |
| `ProvisioningParameters` | list<[ProvisioningParameter](shapes-8.md#provisioningparameter)> | no |  | A list of key value pairs that you specify when you provision a product. |

### SessionChainingConfig

- Kind: structure
- Contains information about attribute-based access control (ABAC) for a training job. The session chaining configuration uses Amazon Security Token Service (STS) for your training job to request temporary, limited-privilege credentials to tenants. For more information, see [Attribute-based access control (ABAC) for multi-tenancy training](https://docs.aws.amazon.com/sagemaker/latest/dg/model-access-training-data.html#model-access-training-data-abac).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableSessionTagChaining` | boolean | no |  | Set to `True` to allow SageMaker to extract session tags from a training job creation role and reuse these tags when assuming the training job execution role. |

### ShadowModeConfig

- Kind: structure
- The configuration of `ShadowMode` inference experiment type, which specifies a production variant to take all the inference requests, and a shadow variant to which Amazon SageMaker replicates a percentage of the inference requests. For the shadow variant it also specifies the percentage of requests that Amazon SageMaker replicates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceModelVariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the production variant, which takes all the inference requests. |
| `ShadowModelVariants` | list<[ShadowModelVariantConfig](shapes-9.md#shadowmodelvariantconfig)> | yes | length 1..1 | List of shadow variant configurations. |

### ShadowModelVariantConfig

- Kind: structure
- The name and sampling percentage of a shadow variant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShadowModelVariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the shadow variant. |
| `SamplingPercentage` | integer | yes | range ..100 | The percentage of inference requests that Amazon SageMaker replicates from the production variant to the shadow variant. |

### SharingSettings

- Kind: structure
- Specifies options for sharing Amazon SageMaker AI Studio notebooks. These settings are specified as part of `DefaultUserSettings` when the `CreateDomain` API is called, and as part of `UserSettings` when the `CreateUserProfile` API is called. When `SharingSettings` is not specified, notebook sharing isn't allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookOutputOption` | [NotebookOutputOption](shapes-7.md#notebookoutputoption) | no |  | Whether to include the notebook cell output when sharing the notebook. The default is `Disabled`. |
| `S3OutputPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | When `NotebookOutputOption` is `Allowed`, the Amazon S3 bucket used to store the shared notebook snapshots. |
| `S3KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | When `NotebookOutputOption` is `Allowed`, the Amazon Web Services Key Management Service (KMS) encryption key ID used to encrypt the notebook cell output in the Amazon S3 bucket. |

### SharingType

- Kind: enum

| Value | Description |
|---|---|
| `Private` |  |
| `Shared` |  |

### ShuffleConfig

- Kind: structure
- A configuration for a shuffle option for input data in a channel. If you use `S3Prefix` for `S3DataType`, the results of the S3 key prefix matches are shuffled. If you use `ManifestFile`, the order of the S3 object references in the `ManifestFile` is shuffled. If you use `AugmentedManifestFile`, the order of the JSON lines in the `AugmentedManifestFile` is shuffled. The shuffling order is determined using the `Seed` value.<br>For Pipe input mode, when `ShuffleConfig` is specified shuffling is done at the start of every epoch. With large datasets, this ensures that the order of the training data is different for each epoch, and it helps reduce bias and possible overfitting. In a multi-node training job when `ShuffleConfig` is combined with `S3DataDistributionType` of `ShardedByS3Key`, the data is shuffled across nodes so that the content sent to a particular node on the first epoch might be sent to a different node on the second epoch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Seed` | long | yes |  | Determines the shuffling order in `ShuffleConfig` value. |

### SkipModelValidation

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `None` |  |

### SlurmHealthComponent

- Kind: enum

| Value | Description |
|---|---|
| `Slurmdbd` |  |

### SlurmHealthMetadata

- Kind: structure
- Metadata information about the health of a Slurm component on the controller node of a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Component` | [SlurmHealthComponent](shapes-9.md#slurmhealthcomponent) | yes |  | The Slurm component that the health information describes. The valid value is `Slurmdbd`, the Slurm accounting daemon. |
| `Status` | [SlurmHealthStatus](shapes-9.md#slurmhealthstatus) | yes |  | The health of the component. Valid values are `Healthy` and `Unhealthy`. |
| `Reason` | [SlurmHealthReason](shapes-9.md#slurmhealthreason) | no |  | The reason the component is unhealthy. Valid values:<br>- `DaemonDown`: The daemon is not running, so job accounting records are not being written.<br>- `DaemonDisabled`: The daemon is running and its accounting database is responding, but the daemon is not enabled to start automatically. Job accounting stops the next time the controller node restarts.<br>- `DbUnreachable`: The daemon is running, but its accounting database did not respond. Job accounting records might not be written.<br>This field is omitted when the component is healthy. |

### SlurmHealthReason

- Kind: enum

| Value | Description |
|---|---|
| `DaemonDown` |  |
| `DaemonDisabled` |  |
| `DbUnreachable` |  |

### SlurmHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `Healthy` |  |
| `Unhealthy` |  |

### SoftwareUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Succeeded` |  |
| `Failed` |  |
| `RollbackInProgress` |  |
| `RollbackComplete` |  |
| `PartiallySucceeded` |  |

### SortActionsBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### SortArtifactsBy

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### SortAssociationsBy

- Kind: enum

| Value | Description |
|---|---|
| `SourceArn` |  |
| `DestinationArn` |  |
| `SourceType` |  |
| `DestinationType` |  |
| `CreationTime` |  |

### SortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### SortClusterSchedulerConfigBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### SortContextsBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### SortExperimentsBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### SortInferenceExperimentsBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### SortLineageGroupsBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### SortMlflowAppBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### SortPipelineExecutionsBy

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `PipelineExecutionArn` |  |

### SortPipelinesBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### SortQuotaBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |
| `ClusterArn` |  |

### SortTrackingServerBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### SortTrialComponentsBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### SortTrialsBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### SourceAlgorithm

- Kind: structure
- Specifies an algorithm that was used to create the model package. The algorithm must be either an algorithm resource in your SageMaker account or an algorithm in Amazon Web Services Marketplace that you are subscribed to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelDataUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where the model artifacts, which result from model training, are stored. This path must point to a single `gzip` compressed tar archive (`.tar.gz` suffix).<br>Note:<br>The model artifacts must be in an S3 bucket that is in the same Amazon Web Services region as the algorithm. |
| `ModelDataSource` | [ModelDataSource](shapes-9.md#modeldatasource) | no |  | Specifies the location of ML model data to deploy during endpoint creation. |
| `ModelDataETag` | string | no |  | The ETag associated with Model Data URL. |
| `AlgorithmName` | string | yes | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | The name of an algorithm that was used to create the model package. The algorithm must be either an algorithm resource in your SageMaker account or an algorithm in Amazon Web Services Marketplace that you are subscribed to. |

### SourceAlgorithmSpecification

- Kind: structure
- A list of algorithms that were used to create a model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAlgorithms` | list<[SourceAlgorithm](shapes-9.md#sourcealgorithm)> | yes | length 1..1 | A list of the algorithms that were used to create a model package. |

### SourceIpConfig

- Kind: structure
- A list of IP address ranges ([CIDRs](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html)). Used to create an allow list of IP addresses for a private workforce. Workers will only be able to log in to their worker portal from an IP address within this range. By default, a workforce isn't restricted to specific IP addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidrs` | list<string> | yes |  | A list of one to ten [Classless Inter-Domain Routing](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html) (CIDR) values.<br>Maximum: Ten CIDR values<br>Note:<br>The following Length Constraints apply to individual CIDR values in the CIDR value list. |

### SpaceAppLifecycleManagement

- Kind: structure
- Settings that are used to configure and manage the lifecycle of Amazon SageMaker Studio applications in a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdleSettings` | [SpaceIdleSettings](shapes-9.md#spaceidlesettings) | no |  | Settings related to idle shutdown of Studio applications. |

### SpaceCodeEditorAppSettings

- Kind: structure
- The application settings for a Code Editor space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |
| `AppLifecycleManagement` | [SpaceAppLifecycleManagement](shapes-9.md#spaceapplifecyclemanagement) | no |  | Settings that are used to configure and manage the lifecycle of CodeEditor applications in a space. |

### SpaceDetails

- Kind: structure
- The space's details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | no | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the associated domain. |
| `SpaceName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |
| `Status` | [SpaceStatus](shapes-9.md#spacestatus) | no |  | The status. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `LastModifiedTime` | timestamp | no |  | The last modified time. |
| `SpaceSettingsSummary` | [SpaceSettingsSummary](shapes-9.md#spacesettingssummary) | no |  | Specifies summary information about the space settings. |
| `SpaceSharingSettingsSummary` | [SpaceSharingSettingsSummary](shapes-9.md#spacesharingsettingssummary) | no |  | Specifies summary information about the space sharing settings. |
| `OwnershipSettingsSummary` | [OwnershipSettingsSummary](shapes-7.md#ownershipsettingssummary) | no |  | Specifies summary information about the ownership settings. |
| `SpaceDisplayName` | string | no | length 0..64; pattern `^(?!\s*$).+$` | The name of the space that appears in the Studio UI. |

### SpaceIdleSettings

- Kind: structure
- Settings related to idle shutdown of Studio applications in a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdleTimeoutInMinutes` | integer | no | range 60..525600 | The time that SageMaker waits after the application becomes idle before shutting it down. |

### SpaceJupyterLabAppSettings

- Kind: structure
- The settings for the JupyterLab application within a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |
| `CodeRepositories` | list<[CodeRepository](shapes-3.md#coderepository)> | no | length 0..10 | A list of Git repositories that SageMaker automatically displays to users for cloning in the JupyterLab application. |
| `AppLifecycleManagement` | [SpaceAppLifecycleManagement](shapes-9.md#spaceapplifecyclemanagement) | no |  | Settings that are used to configure and manage the lifecycle of JupyterLab applications in a space. |

### SpaceSettings

- Kind: structure
- A collection of space settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JupyterServerAppSettings` | [JupyterServerAppSettings](shapes-9.md#jupyterserverappsettings) | no |  |  |
| `KernelGatewayAppSettings` | [KernelGatewayAppSettings](shapes-9.md#kernelgatewayappsettings) | no |  |  |
| `CodeEditorAppSettings` | [SpaceCodeEditorAppSettings](shapes-9.md#spacecodeeditorappsettings) | no |  | The Code Editor application settings. |
| `JupyterLabAppSettings` | [SpaceJupyterLabAppSettings](shapes-9.md#spacejupyterlabappsettings) | no |  | The settings for the JupyterLab application. |
| `AppType` | [AppType](shapes-1.md#apptype) | no |  | The type of app created within the space.<br>If using the [UpdateSpace](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateSpace.html) API, you can't change the app type of your space by specifying a different value for this field. |
| `SpaceStorageSettings` | [SpaceStorageSettings](shapes-9.md#spacestoragesettings) | no |  | The storage settings for a space. |
| `SpaceManagedResources` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | If you enable this option, SageMaker AI creates the following resources on your behalf when you create the space:<br>- The user profile that possesses the space.<br>- The app that the space contains. |
| `CustomFileSystems` | list<[CustomFileSystem](shapes-9.md#customfilesystem)> | no | length 0..5 | A file system, created by you, that you assign to a space for an Amazon SageMaker AI Domain. Permitted users can access this file system in Amazon SageMaker AI Studio. |
| `RemoteAccess` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | A setting that enables or disables remote access for a SageMaker space. When enabled, this allows you to connect to the remote space from your local IDE. |

### SpaceSettingsSummary

- Kind: structure
- Specifies summary information about the space settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppType` | [AppType](shapes-1.md#apptype) | no |  | The type of app created within the space. |
| `RemoteAccess` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | A setting that enables or disables remote access for a SageMaker space. When enabled, this allows you to connect to the remote space from your local IDE. |
| `SpaceStorageSettings` | [SpaceStorageSettings](shapes-9.md#spacestoragesettings) | no |  | The storage settings for a space. |

### SpaceSharingSettings

- Kind: structure
- A collection of space sharing settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharingType` | [SharingType](shapes-9.md#sharingtype) | yes |  | Specifies the sharing type of the space. |

### SpaceSharingSettingsSummary

- Kind: structure
- Specifies summary information about the space sharing settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharingType` | [SharingType](shapes-9.md#sharingtype) | no |  | Specifies the sharing type of the space. |

### SpaceSortKey

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `LastModifiedTime` |  |

### SpaceStatus

- Kind: enum

| Value | Description |
|---|---|
| `Deleting` |  |
| `Failed` |  |
| `InService` |  |
| `Pending` |  |
| `Updating` |  |
| `Update_Failed` |  |
| `Delete_Failed` |  |

### SpaceStorageSettings

- Kind: structure
- The storage settings for a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsStorageSettings` | [EbsStorageSettings](shapes-3.md#ebsstoragesettings) | no |  | A collection of EBS storage settings for a space. |

### SplitType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Line` |  |
| `RecordIO` |  |
| `TFRecord` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `ProductionVariant`: the model description of `AcceleratorType` says "This parameter is no longer supported. Elastic Inference (EI) is no longer available.".

## Related

- [README](README.md)
