---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 4/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L43235-L43245 (shape `EventSortBy`, lines 43235-43245 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#EventSortBy": {
      "type": "enum",
      "members": {
        "EVENT_TIME": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "EventTime"
          }
        }
      }
    },
```

## Options / Props

### AmazonQSettings

- Kind: structure
- A collection of settings that configure the Amazon Q experience within the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Whether Amazon Q has been enabled within the domain. |
| `QProfileArn` | string | no | pattern `^arn:[-.a-z0-9]{1,63}:codewhisperer:([-.a-z0-9]{0,63}:){2}([a-zA-Z0-9-_:/]){1,1023}$` | The ARN of the Amazon Q profile used within the domain. |

### ClusterRestrictedInstanceGroupsConfig

- Kind: structure
- The configuration for the restricted instance groups (RIG) in the SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedEnvironmentConfig` | [ClusterSharedEnvironmentConfig](shapes-4.md#clustersharedenvironmentconfig) | yes |  | The shared environment configuration for the restricted instance groups (RIG). |

### ClusterRestrictedInstanceGroupsConfigOutput

- Kind: structure
- The output configuration for the restricted instance groups (RIG) in the SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedEnvironmentConfig` | [ClusterSharedEnvironmentConfigDetails](shapes-4.md#clustersharedenvironmentconfigdetails) | yes |  | The shared environment configuration details for the restricted instance groups (RIG). |

### ClusterSharedEnvironmentConfig

- Kind: structure
- The shared environment configuration for the restricted instance groups (RIG).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FSxLustreDeletionPolicy` | [ClusterFSxLustreDeletionPolicy](shapes-2.md#clusterfsxlustredeletionpolicy) | yes |  | The deletion policy for the Amazon FSx for Lustre file system in the shared environment. |
| `FSxLustreConfig` | [FSxLustreConfig](shapes-4.md#fsxlustreconfig) | yes |  | Configuration settings for an Amazon FSx for Lustre file system in the shared environment. |

### ClusterSharedEnvironmentConfigDetails

- Kind: structure
- The shared environment configuration details for the restricted instance groups (RIG).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentFSxLustreConfig` | [FSxLustreConfig](shapes-4.md#fsxlustreconfig) | no |  | The current Amazon FSx for Lustre file system configuration in the shared environment. |
| `DesiredFSxLustreConfig` | [FSxLustreConfig](shapes-4.md#fsxlustreconfig) | no |  | The desired Amazon FSx for Lustre file system configuration in the shared environment. |
| `CurrentFSxLustreDeletionPolicy` | [ClusterFSxLustreDeletionPolicy](shapes-2.md#clusterfsxlustredeletionpolicy) | no |  | The current deletion policy for the Amazon FSx for Lustre file system in the shared environment. |
| `DesiredFSxLustreDeletionPolicy` | [ClusterFSxLustreDeletionPolicy](shapes-2.md#clusterfsxlustredeletionpolicy) | no |  | The desired deletion policy for the Amazon FSx for Lustre file system in the shared environment. |

### CodeEditorAppImageConfig

- Kind: structure
- The configuration for the file system and kernels in a SageMaker image running as a Code Editor app. The `FileSystemConfig` object is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemConfig` | [FileSystemConfig](shapes-4.md#filesystemconfig) | no |  |  |
| `ContainerConfig` | [ContainerConfig](shapes-3.md#containerconfig) | no |  |  |

### CodeRepositorySummary

- Kind: structure
- Specifies summary information about a Git repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeRepositoryName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Git repository. |
| `CodeRepositoryArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:code-repository/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the Git repository. |
| `CreationTime` | timestamp | yes |  | The date and time that the Git repository was created. |
| `LastModifiedTime` | timestamp | yes |  | The date and time that the Git repository was last modified. |
| `GitConfig` | [GitConfig](shapes-4.md#gitconfig) | no |  | Configuration details for the Git repository, including the URL where it is located and the ARN of the Amazon Web Services Secrets Manager secret that contains the credentials used to access the repository. |

### ContinuousParameterRange

- Kind: structure
- A list of continuous hyperparameters to tune.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `.*` | The name of the continuous hyperparameter to tune. |
| `MinValue` | string | yes | length 0..256; pattern `.*` | The minimum value for the hyperparameter. The tuning job uses floating-point values between this value and `MaxValue`for tuning. |
| `MaxValue` | string | yes | length 0..256; pattern `.*` | The maximum value for the hyperparameter. The tuning job uses floating-point values between `MinValue` value and this value for tuning. |
| `ScalingType` | [HyperParameterScalingType](shapes-4.md#hyperparameterscalingtype) | no |  | The scale that hyperparameter tuning uses to search the hyperparameter range. For information about choosing a hyperparameter scale, see [Hyperparameter Scaling](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-ranges.html#scaling-type). One of the following values:<br>Auto<br>SageMaker hyperparameter tuning chooses the best scale for the hyperparameter.<br>Linear<br>Hyperparameter tuning searches the values in the hyperparameter range by using a linear scale.<br>Logarithmic<br>Hyperparameter tuning searches the values in the hyperparameter range by using a logarithmic scale.<br>Logarithmic scaling works only for ranges that have only values greater than 0.<br>ReverseLogarithmic<br>Hyperparameter tuning searches the values in the hyperparameter range by using a reverse logarithmic scale.<br>Reverse logarithmic scaling works only for ranges that are entirely within the range 0\<=x\<1.0. |

### DeploymentStage

- Kind: structure
- Contains information about a stage in an edge deployment plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the stage. |
| `DeviceSelectionConfig` | [DeviceSelectionConfig](shapes-3.md#deviceselectionconfig) | yes |  | Configuration of the devices in the stage. |
| `DeploymentConfig` | [EdgeDeploymentConfig](shapes-4.md#edgedeploymentconfig) | no |  | Configuration of the deployment details. |

### DirectDeploySettings

- Kind: structure
- The model deployment settings for the SageMaker Canvas application.<br>Note:<br>In order to enable model deployment for Canvas, the SageMaker Domain's or user profile's Amazon Web Services IAM execution role must have the `AmazonSageMakerCanvasDirectDeployAccess` policy attached. You can also turn on model deployment permissions through the SageMaker Domain's or user profile's settings in the SageMaker console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Describes whether model deployment permissions are enabled or disabled in the Canvas application. |

### DockerSettings

- Kind: structure
- A collection of settings that configure the domain's Docker interaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableDockerAccess` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Indicates whether the domain can access Docker. |
| `VpcOnlyTrustedAccounts` | list<string> | no | length 0..20 | The list of Amazon Web Services accounts that are trusted when the domain is created in VPC-only mode. |
| `RootlessDocker` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Indicates whether to use rootless Docker. |

### EdgeDeploymentConfig

- Kind: structure
- Contains information about the configuration of a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureHandlingPolicy` | [FailureHandlingPolicy](shapes-4.md#failurehandlingpolicy) | yes |  | Toggle that determines whether to rollback to previous configuration if the current deployment fails. By default this is turned on. You may turn this off if you want to investigate the errors yourself. |

### EmrServerlessSettings

- Kind: structure
- The settings for running Amazon EMR Serverless jobs in SageMaker Canvas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services IAM role that is assumed for running Amazon EMR Serverless jobs in SageMaker Canvas. This role should have the necessary permissions to read and write data attached and a trust relationship with EMR Serverless. |
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Describes whether Amazon EMR Serverless job capabilities are enabled or disabled in the SageMaker Canvas application. |

### EnvironmentConfig

- Kind: structure
- The configuration for the restricted instance groups (RIG) environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FSxLustreConfig` | [FSxLustreConfig](shapes-4.md#fsxlustreconfig) | no |  | Configuration settings for an Amazon FSx for Lustre file system to be used with the cluster. |

### EnvironmentConfigDetails

- Kind: structure
- The configuration details for the restricted instance groups (RIG) environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FSxLustreConfig` | [FSxLustreConfig](shapes-4.md#fsxlustreconfig) | no |  | Configuration settings for an Amazon FSx for Lustre file system to be used with the cluster. |
| `S3OutputPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where output data from the restricted instance group (RIG) environment will be stored. |

### EventSortBy

- Kind: enum

| Value | Description |
|---|---|
| `EventTime` |  |

### ExecutionRoleIdentityConfig

- Kind: enum

| Value | Description |
|---|---|
| `USER_PROFILE_NAME` |  |
| `DISABLED` |  |

### ExecutionRoleSessionNameMode

- Kind: enum

| Value | Description |
|---|---|
| `STATIC` |  |
| `USER_IDENTITY` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Completed` |  |
| `CompletedWithViolations` |  |
| `InProgress` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### ExperimentConfig

- Kind: structure
- Associates a SageMaker job as a trial component with an experiment and trial. Specified when you call the following APIs:<br>- [CreateProcessingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateProcessingJob.html)<br>- [CreateTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingJob.html)<br>- [CreateTransformJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTransformJob.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of an existing experiment to associate with the trial component. |
| `TrialName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of an existing trial to associate the trial component with. If not specified, a new trial is created. |
| `TrialComponentDisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The display name for the trial component. If this key isn't specified, the display name is the trial component name. |
| `RunName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment run to associate with the trial component. |

### ExperimentSource

- Kind: structure
- The source of the experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:` | The Amazon Resource Name (ARN) of the source. |
| `SourceType` | string | no | length 0..128 | The source type. |

### ExperimentSummary

- Kind: structure
- A summary of the properties of an experiment. To get the complete set of properties, call the [DescribeExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeExperiment.html) API and provide the `ExperimentName`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment/` | The Amazon Resource Name (ARN) of the experiment. |
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment as displayed. If `DisplayName` isn't specified, `ExperimentName` is displayed. |
| `ExperimentSource` | [ExperimentSource](shapes-4.md#experimentsource) | no |  |  |
| `CreationTime` | timestamp | no |  | When the experiment was created. |
| `LastModifiedTime` | timestamp | no |  | When the experiment was last modified. |

### ExplainerConfig

- Kind: structure
- A parameter to activate explainers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClarifyExplainerConfig` | [ClarifyExplainerConfig](shapes-2.md#clarifyexplainerconfig) | no |  | A member of `ExplainerConfig` that contains configuration parameters for the SageMaker Clarify explainer. |

### ExtensionDetails

- Kind: structure
- Details of an extension installed on a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster on which the extension is installed. |
| `ExtensionArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension. |
| `ExtensionName` | string | yes | length 1..128; pattern `^[a-z]([a-z0-9]\|-[a-z0-9])*$` | The name of the extension. |
| `ExtensionVersion` | string | yes | length 1..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the extension. While SageMaker HyperPod creates or updates the extension, some nodes might still run a different version. To see how many nodes run this version, see `NodeSummary`. |
| `Status` | [ExtensionStatus](shapes-4.md#extensionstatus) | yes |  | The status of the extension can be one of the following values:<br>Creating<br>SageMaker HyperPod is installing the extension on the cluster's nodes.<br>Active<br>The extension runs its current version and configuration on all of the cluster's nodes.<br>Updating<br>SageMaker HyperPod is applying a configuration change or version update to the cluster's nodes.<br>Degraded<br>The extension runs its current version and configuration on some of the cluster's nodes but not all of them. Or, at least one node recently reported that the extension is unhealthy.<br>CreateFailed<br>SageMaker HyperPod couldn't install the extension on any of the cluster's nodes.<br>UpdateFailed<br>SageMaker HyperPod couldn't apply the update on any of the cluster's nodes.<br>Deleting<br>SageMaker HyperPod is removing the extension from the cluster's nodes.<br>DeleteFailed<br>SageMaker HyperPod couldn't remove the extension from any of the cluster's nodes. |
| `ConfigurationValues` | string | no | length 1..10240 | The configuration of the extension, as a JSON object serialized as a string. The configuration includes the default value of every setting that you didn't specify. |
| `CreationTime` | timestamp | no |  | The time when the extension was created. |
| `LastModifiedTime` | timestamp | no |  | The time when the extension was last updated. |

### ExtensionHealth

- Kind: structure
- Contains information about the problems that affect an extension on the nodes of a SageMaker HyperPod cluster, including how many nodes each problem affects. `DescribeClusterExtension` returns `ExtensionHealth` only when at least one node has a problem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issues` | list<[ExtensionHealthIssue](shapes-4.md#extensionhealthissue)> | yes | length 0..20 | The problems that affect the extension, grouped by cause, from the problem that affects the most nodes to the one that affects the fewest. SageMaker HyperPod counts each node in at most one issue. The list contains at most 20 issues. If more than 20 different problems exist, the list shows the 19 that affect the most nodes, and the 20th issue has the code `Other` and counts the nodes that the remaining problems affect. |

### ExtensionHealthIssue

- Kind: structure
- Information about a problem that affects an extension on one or more nodes of a SageMaker HyperPod cluster, including the number of nodes that it affects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ExtensionHealthIssueCode](shapes-4.md#extensionhealthissuecode) | yes |  | A code that describes the type of issue. |
| `Message` | string | yes | length 1..1024 | A description of the problem, for example the setting or component to check. Every node with the same problem has the same message. |
| `NodeCount` | integer | yes | range 0.. | The number of nodes that have this problem. |

### ExtensionHealthIssueCode

- Kind: enum

| Value | Description |
|---|---|
| `InvalidConfiguration` |  |
| `ConfigurationConflict` |  |
| `AccessDenied` |  |
| `ResourceNotFound` |  |
| `DependencyUnreachable` |  |
| `ExtensionUnhealthy` |  |
| `InternalFailure` |  |
| `Other` |  |

### ExtensionNodeSummary

- Kind: structure
- A summary of an extension's installation across the nodes of a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalCount` | integer | yes | range 0.. | The number of nodes in your cluster that the extension targets. SageMaker HyperPod targets every running node in your cluster, including nodes that you add after you create the extension. |
| `ActiveCount` | integer | yes | range 0.. | The number of nodes that are running the extension's current version and configuration. Nodes that report the extension as unhealthy aren't counted. While SageMaker HyperPod creates or updates the extension, `ActiveCount` is lower than `TotalCount`. To see why nodes aren't counted, see `Health` in `DescribeClusterExtension`. |

### ExtensionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Active` |  |
| `CreateFailed` |  |
| `Updating` |  |
| `Deleting` |  |
| `DeleteFailed` |  |
| `Degraded` |  |
| `UpdateFailed` |  |

### ExtensionSummary

- Kind: structure
- A summary of an extension installed on a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExtensionArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension. |
| `ExtensionName` | string | yes | length 1..128; pattern `^[a-z]([a-z0-9]\|-[a-z0-9])*$` | The name of the extension. |
| `ExtensionVersion` | string | yes | length 1..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the extension. |
| `Status` | [ExtensionStatus](shapes-4.md#extensionstatus) | yes |  | The status of the extension. For the meaning of each status, see `ExtensionDetails`. |
| `CreationTime` | timestamp | no |  | The time when the extension was created. |

### ExtensionVersionSummary

- Kind: structure
- A version of an extension that you can install on a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExtensionVersion` | string | yes | length 1..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the extension, in `MAJOR.MINOR.PATCH` format, for example `1.0.0`. |

### FSxLustreConfig

- Kind: structure
- Configuration settings for an Amazon FSx for Lustre file system to be used with the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInGiB` | integer | yes | range 1200..100800 | The storage capacity of the Amazon FSx for Lustre file system, specified in gibibytes (GiB). |
| `PerUnitStorageThroughput` | integer | yes | range 125..1000 | The throughput capacity of the Amazon FSx for Lustre file system, measured in MB/s per TiB of storage. |

### FSxLustreFileSystem

- Kind: structure
- A custom file system in Amazon FSx for Lustre.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | Amazon FSx for Lustre file system ID. |

### FSxLustreFileSystemConfig

- Kind: structure
- The settings for assigning a custom Amazon FSx for Lustre file system to a user profile or space for an Amazon SageMaker Domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The globally unique, 17-digit, ID of the file system, assigned by Amazon FSx for Lustre. |
| `FileSystemPath` | string | no | length 1..256; pattern `^\/\S*$` | The path to the file system directory that is accessible in Amazon SageMaker Studio. Permitted users can access only this directory and below. |

### FailStepMetadata

- Kind: structure
- The container for the metadata for Fail step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorMessage` | string | no | length 0..3072 | A message that you define and then is processed and rendered by the Fail step when the error occurs. |

### FailureHandlingPolicy

- Kind: enum

| Value | Description |
|---|---|
| `ROLLBACK_ON_FAILURE` |  |
| `DO_NOTHING` |  |

### FairShare

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### FeatureGroupSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `FeatureGroupStatus` |  |
| `OfflineStoreStatus` |  |
| `CreationTime` |  |

### FeatureGroupSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### FeatureGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Created` |  |
| `CreateFailed` |  |
| `Deleting` |  |
| `DeleteFailed` |  |

### FeatureMetadata

- Kind: structure
- The metadata for a feature. It can either be metadata that you specify, or metadata that is updated automatically.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/` | The Amazon Resource Number (ARN) of the feature group. |
| `FeatureGroupName` | string | no | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | The name of the feature group containing the feature. |
| `FeatureName` | string | no | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of feature. |
| `FeatureType` | [FeatureType](shapes-4.md#featuretype) | no |  | The data type of the feature. |
| `CreationTime` | timestamp | no |  | A timestamp indicating when the feature was created. |
| `LastModifiedTime` | timestamp | no |  | A timestamp indicating when the feature was last modified. |
| `Description` | string | no | length 0..255; pattern `.*` | An optional description that you specify to better describe the feature. |
| `Parameters` | list<[FeatureParameter](shapes-4.md#featureparameter)> | no | length 0..25 | Optional key-value pairs that you specify to better describe the feature. |

### FeatureParameter

- Kind: structure
- A key-value pair that you specify to describe the feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..255; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-]*)$` | A key that must contain a value to describe the feature. |
| `Value` | string | no | length 1..255; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-]*)$` | The value that belongs to a key. |

### FeatureStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### FeatureType

- Kind: enum

| Value | Description |
|---|---|
| `Integral` |  |
| `Fractional` |  |
| `String` |  |

### FileSource

- Kind: structure
- Contains details regarding the file source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | no | length 0..256; pattern `.*` | The type of content stored in the file source. |
| `ContentDigest` | string | no | length 0..72; pattern `^[Ss][Hh][Aa]256:[0-9a-fA-F]{64}$` | The digest of the file source. |
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI for the file source. |

### FileSystemAccessMode

- Kind: enum

| Value | Description |
|---|---|
| `rw` |  |
| `ro` |  |

### FileSystemConfig

- Kind: structure
- The Amazon Elastic File System storage configuration for a SageMaker AI image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MountPath` | string | no | length 0..1024; pattern `^\/` | The path within the image to mount the user's EFS home directory. The directory should be empty. If not specified, defaults to /home/sagemaker-user. |
| `DefaultUid` | integer | no | range 0..65535 | The default POSIX user ID (UID). If not specified, defaults to `1000`. |
| `DefaultGid` | integer | no | range 0..65535 | The default POSIX group ID (GID). If not specified, defaults to `100`. |

### FileSystemDataSource

- Kind: structure
- Specifies a file system data source for a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The file system id. |
| `FileSystemAccessMode` | [FileSystemAccessMode](shapes-4.md#filesystemaccessmode) | yes |  | The access mode of the mount of the directory associated with the channel. A directory can be mounted either in `ro` (read-only) or `rw` (read-write) mode. |
| `FileSystemType` | [FileSystemType](shapes-4.md#filesystemtype) | yes |  | The file system type. |
| `DirectoryPath` | string | yes | length 0..4096; pattern `.*` | The full path to the directory to associate with the channel. |

### FileSystemType

- Kind: enum

| Value | Description |
|---|---|
| `EFS` |  |
| `FSxLustre` |  |

### FillingType

- Kind: enum

| Value | Description |
|---|---|
| `frontfill` |  |
| `middlefill` |  |
| `backfill` |  |
| `futurefill` |  |
| `frontfill_value` |  |
| `middlefill_value` |  |
| `backfill_value` |  |
| `futurefill_value` |  |

### FinalAutoMLJobObjectiveMetric

- Kind: structure
- The best candidate result from an AutoML training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AutoMLJobObjectiveType](shapes-1.md#automljobobjectivetype) | no |  | The type of metric with the best result. |
| `MetricName` | [AutoMLMetricEnum](shapes-1.md#automlmetricenum) | yes |  | The name of the metric with the best result. For a description of the possible objective metrics, see [AutoMLJobObjective$MetricName](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLJobObjective.html). |
| `Value` | float | yes |  | The value of the metric with the best result. |
| `StandardMetricName` | [AutoMLMetricEnum](shapes-1.md#automlmetricenum) | no |  | The name of the standard metric. For a description of the standard metrics, see [Autopilot candidate metrics](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-metrics-validation.html#autopilot-metrics). |

### FinalHyperParameterTuningJobObjectiveMetric

- Kind: structure
- Shows the latest objective metric emitted by a training job that was launched by a hyperparameter tuning job. You define the objective metric in the `HyperParameterTuningJobObjective` parameter of [HyperParameterTuningJobConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [HyperParameterTuningJobObjectiveType](shapes-4.md#hyperparametertuningjobobjectivetype) | no |  | Select if you want to minimize or maximize the objective metric during hyperparameter tuning. |
| `MetricName` | string | yes | length 1..255; pattern `^.+$` | The name of the objective metric. For SageMaker built-in algorithms, metrics are defined per algorithm. See the [metrics for XGBoost](https://docs.aws.amazon.com/sagemaker/latest/dg/xgboost-tuning.html) as an example. You can also use a custom algorithm for training and define your own metrics. For more information, see [Define metrics and environment variables](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-metrics-variables.html). |
| `Value` | float | yes |  | The value of the objective metric. |

### FlatInvocations

- Kind: enum

| Value | Description |
|---|---|
| `Continue` |  |
| `Stop` |  |

### FlowDefinitionOutputConfig

- Kind: structure
- Contains information about where human output will be stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where the object containing human output will be made available.<br>To learn more about the format of Amazon A2I output data, see [Amazon A2I Output Data](https://docs.aws.amazon.com/sagemaker/latest/dg/a2i-output-data.html). |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Key Management Service (KMS) key ID for server-side encryption. |

### FlowDefinitionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Initializing` |  |
| `Active` |  |
| `Failed` |  |
| `Deleting` |  |

### FlowDefinitionSummary

- Kind: structure
- Contains summary information about the flow definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlowDefinitionName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | The name of the flow definition. |
| `FlowDefinitionArn` | string | yes | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:flow-definition/` | The Amazon Resource Name (ARN) of the flow definition. |
| `FlowDefinitionStatus` | [FlowDefinitionStatus](shapes-4.md#flowdefinitionstatus) | yes |  | The status of the flow definition. Valid values: |
| `CreationTime` | timestamp | yes |  | The timestamp when SageMaker created the flow definition. |
| `FailureReason` | string | no | length 0..1024 | The reason why the flow definition creation failed. A failure reason is returned only when the flow definition status is `Failed`. |

### ForEachSelectorResult

- Kind: structure
- The result of the selector that identifies an iteration of a ForEach step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepName` | string | no | length 0..256 | The name of the step associated with the iteration. |
| `Index` | integer | no |  | The index of the iteration within the ForEach step. |

### ForEachStatus

- Kind: enum
- The status of a ForEach step execution. Valid values are:<br>- `Succeeded` indicates that the ForEach step execution completed successfully.<br>- `Failed` indicates that the ForEach step execution failed.<br>- `Stopped` indicates that the ForEach step execution was stopped.

| Value | Description |
|---|---|
| `Succeeded` |  |
| `Failed` |  |
| `Stopped` |  |

### ForEachStepMetadata

- Kind: structure
- The status, the iteration-step counts, and the selector information for a ForEach step execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ForEachStatus](shapes-4.md#foreachstatus) | no |  | The status of the ForEach step execution. |
| `InputItemCount` | integer | no |  | The number of input items that the ForEach step iterates over. |
| `TotalStepCount` | integer | no |  | The total number of steps generated across all iterations of the ForEach step. |
| `SucceededStepCount` | integer | no |  | The number of iteration steps that completed successfully. |
| `FailedStepCount` | integer | no |  | The number of iteration steps that failed. |
| `StoppedStepCount` | integer | no |  | The number of iteration steps that were stopped. |
| `Selector` | [ForEachSelectorResult](shapes-4.md#foreachselectorresult) | no |  | Identifies the body step and iteration selected within the ForEach step. |

### Framework

- Kind: enum

| Value | Description |
|---|---|
| `TENSORFLOW` |  |
| `KERAS` |  |
| `MXNET` |  |
| `ONNX` |  |
| `PYTORCH` |  |
| `XGBOOST` |  |
| `TFLITE` |  |
| `DARKNET` |  |
| `SKLEARN` |  |

### GenerativeAiSettings

- Kind: structure
- The generative AI settings for the SageMaker Canvas application.<br>Configure these settings for Canvas users starting chats with generative AI foundation models. For more information, see [Use generative AI with foundation models](https://docs.aws.amazon.com/sagemaker/latest/dg/canvas-fm-chat.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonBedrockRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of an Amazon Web Services IAM role that allows fine-tuning of large language models (LLMs) in Amazon Bedrock. The IAM role should have Amazon S3 read and write permissions, as well as a trust relationship that establishes `bedrock.amazonaws.com` as a service principal. |

### GitConfig

- Kind: structure
- Specifies configuration details for a Git repository in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 11..1024; pattern `^https://([^/]+)/?.{3,1016}$` | The URL where the Git repository is located. |
| `Branch` | string | no | length 1..1024; pattern `^[^ ~^:?*\[]+$` | The default branch for the Git repository. |
| `SecretArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:secretsmanager:[a-z0-9\-]*:[0-9]{12}:secret:` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials used to access the git repository. The secret must have a staging label of `AWSCURRENT` and must be in the following format:<br>`{"username": UserName, "password": Password}` |

### GitConfigForUpdate

- Kind: structure
- Specifies configuration details for a Git repository when the repository is updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:secretsmanager:[a-z0-9\-]*:[0-9]{12}:secret:` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials used to access the git repository. The secret must have a staging label of `AWSCURRENT` and must be in the following format:<br>`{"username": UserName, "password": Password}` |

### GlobalInferenceGatewayFilter

- Kind: structure
- A filter for `ListGlobalInferenceGateways`. The filter matches the global inference gateways whose attribute named by `Name` equals `Value`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [GlobalInferenceGatewayFilterName](shapes-4.md#globalinferencegatewayfiltername) | yes |  | The attribute to filter global inference gateways on. The only supported value is `Status`. |
| `Value` | string | yes | length 1..256 | The value to match. For the `Status` filter, specify a global inference gateway status. |

### GlobalInferenceGatewayFilterName

- Kind: enum
- The attribute to filter on when you call `ListGlobalInferenceGateways`.

| Value | Description |
|---|---|
| `Status` | Filter by the status of the global inference gateway. |

### GlobalInferenceGatewayMember

- Kind: structure
- An in-cluster inference gateway, identified by the SageMaker HyperPod cluster that runs it (`ClusterArn`), its Kubernetes namespace (`Namespace`), and the name of the `InferenceGatewayConfig` resource that defines it (`Name`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..253; pattern `^[a-z0-9]([-a-z0-9.]*[a-z0-9])?$` | The name of the `InferenceGatewayConfig` resource that defines the in-cluster inference gateway. |
| `Namespace` | string | yes | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | The Kubernetes namespace of the in-cluster inference gateway. |
| `ClusterArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that runs the in-cluster inference gateway. The cluster must be in the same account and partition as the global inference gateway. It can be in a different Region, but not in an opt-in Region. |

### GlobalInferenceGatewayMemberFilter

- Kind: structure
- A filter for `ListInferenceGateways`. The filter matches the in-cluster inference gateways whose attribute named by `Name` equals `Value`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [GlobalInferenceGatewayMemberFilterName](shapes-4.md#globalinferencegatewaymemberfiltername) | yes |  | The attribute to filter in-cluster inference gateways on. Supported values are `Status` and `ClusterArn`. |
| `Value` | string | yes | length 1..256 | The value to match. For the `Status` filter, specify a status of an in-cluster inference gateway. For the `ClusterArn` filter, specify the Amazon Resource Name (ARN) of a SageMaker HyperPod cluster. |

### GlobalInferenceGatewayMemberFilterName

- Kind: enum
- The attribute to filter on when you call `ListInferenceGateways`.

| Value | Description |
|---|---|
| `Status` | Filter by the status of the in-cluster inference gateway. |
| `ClusterArn` | Filter by the Amazon Resource Name (ARN) of the SageMaker HyperPod cluster. |

### GlobalInferenceGatewayMemberStatus

- Kind: enum
- The status of an in-cluster inference gateway in a global inference gateway. This status describes the membership in the global inference gateway, not the health of the in-cluster inference gateway.

| Value | Description |
|---|---|
| `ADDING` | The in-cluster inference gateway is being added and doesn't receive requests yet. |
| `ACTIVE` | The in-cluster inference gateway is added and receives requests. |
| `REMOVING` | The in-cluster inference gateway is being removed. |
| `FAILED` | Adding or removing the in-cluster inference gateway failed. For details, see `FailureReason`. After you fix the cause, remove the in-cluster inference gateway and add it again. |

### GlobalInferenceGatewayMemberSummary

- Kind: structure
- Summary information about an in-cluster inference gateway in a global inference gateway, including its status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..253; pattern `^[a-z0-9]([-a-z0-9.]*[a-z0-9])?$` | The name of the `InferenceGatewayConfig` resource that defines the in-cluster inference gateway. |
| `Namespace` | string | yes | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | The Kubernetes namespace of the in-cluster inference gateway. |
| `ClusterArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that runs the in-cluster inference gateway. |
| `Status` | [GlobalInferenceGatewayMemberStatus](shapes-4.md#globalinferencegatewaymemberstatus) | no |  | The status of the in-cluster inference gateway in the global inference gateway. This status describes the membership in the global inference gateway, not the health of the in-cluster inference gateway. |
| `FailureReason` | string | no | length 1..1024 | The reason that adding or removing the in-cluster inference gateway failed. This value is set only when the status is `FAILED`. |

### GlobalInferenceGatewayRouting

- Kind: structure
- The routing configuration of a global inference gateway. To add or remove in-cluster inference gateways, use `AddInferenceGateway` and `RemoveInferenceGateway`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Weights` | [GlobalInferenceGatewayRoutingWeights](shapes-4.md#globalinferencegatewayroutingweights) | yes |  | The weights that the global inference gateway applies to each routing signal when it scores the in-cluster inference gateways for a request. |

### GlobalInferenceGatewayRoutingWeights

- Kind: structure
- The relative weights of the four routing signals, each from 0 to 1. Specify all four weights or none. If you specify them, they must sum to 1.0, within 0.001. If you specify none, the global inference gateway uses default weights.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KVHeadroom` | float | no | range 0..1 | The weight of the free key-value (KV) cache capacity on the cluster. |
| `QueueDepth` | float | no | range 0..1 | The weight of the number of requests that are waiting on the cluster. |
| `RegionProximity` | float | no | range 0..1 | The weight of how close the cluster is to the caller. |
| `ErrorRate` | float | no | range 0..1 | The weight of the recent error rate of the cluster. |

### GlobalInferenceGatewayStatus

- Kind: enum
- The status of a global inference gateway.

| Value | Description |
|---|---|
| `CREATING` | The global inference gateway is being created. Don't send inference requests to it yet. |
| `ACTIVE` | The global inference gateway is serving requests, and no operation is in progress. |
| `UPDATING` | An update, add, or remove operation is in progress. The global inference gateway continues to serve requests. |
| `DELETING` | The global inference gateway is being deleted. |
| `FAILED` | The global inference gateway failed. For details, see `FailureReason`. |

### GlobalInferenceGatewaySummary

- Kind: structure
- Summary information about a global inference gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:global-inference-gateway/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the global inference gateway. |
| `Id` | string | yes | length 12..12; pattern `^[a-z0-9]{12}$` | The ID of the global inference gateway. |
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the global inference gateway. |
| `Status` | [GlobalInferenceGatewayStatus](shapes-4.md#globalinferencegatewaystatus) | yes |  | The status of the global inference gateway. |
| `CreationTime` | timestamp | no |  | The time when the global inference gateway was created. |

### HolidayConfigAttributes

- Kind: structure
- Stores the holiday featurization attributes applicable to each item of time-series datasets during the training of a forecasting model. This allows the model to identify patterns associated with specific holidays.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountryCode` | string | no | length 2..2; pattern `^[A-Z]{2}$` | The country code for the holiday calendar.<br>For the list of public holiday calendars supported by AutoML job V2, see [Country Codes](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-timeseries-forecasting-holiday-calendars.html#holiday-country-codes). Use the country code corresponding to the country of your choice. |

### HomeEfsFileSystemCreation

- Kind: enum
- Indicates whether a home EFS file system is created for the domain.

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### HubAccessConfig

- Kind: structure
- The configuration for a private hub model reference that points to a public SageMaker JumpStart model.<br>For more information about private hubs, see [Private curated hubs for foundation model access control in JumpStart](https://docs.aws.amazon.com/sagemaker/latest/dg/jumpstart-curated-hubs.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubContentArn` | string | yes | length 0..255; pattern `.*` | The ARN of your private model hub content. This should be a `ModelReference` resource type that points to a SageMaker JumpStart public hub model. |

### HubContentDependency

- Kind: structure
- Any dependencies related to hub content, such as scripts, model artifacts, datasets, or notebooks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DependencyOriginPath` | string | no | length 0..1023; pattern `.*` | The hub content dependency origin path. |
| `DependencyCopyPath` | string | no | length 0..1023; pattern `.*` | The hub content dependency copy path. |

### HubContentInfo

- Kind: structure
- Information about hub content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content. |
| `HubContentArn` | string | yes | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub content. |
| `SageMakerPublicHubContentArn` | string | no | length 0..255; pattern `^arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:aws:hub-content\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}\/Model\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The ARN of the public hub content. |
| `HubContentVersion` | string | yes | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the hub content. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of hub content. |
| `DocumentSchemaVersion` | string | yes | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the hub content document schema. |
| `HubContentDisplayName` | string | no | length 0..255; pattern `.*` | The display name of the hub content. |
| `HubContentDescription` | string | no | length 0..1023; pattern `.*` | A description of the hub content. |
| `SupportStatus` | [HubContentSupportStatus](shapes-4.md#hubcontentsupportstatus) | no |  | The support status of the hub content. |
| `HubContentSearchKeywords` | list<string> | no | length 0..50 | The searchable keywords for the hub content. |
| `HubContentStatus` | [HubContentStatus](shapes-4.md#hubcontentstatus) | yes |  | The status of the hub content. |
| `CreationTime` | timestamp | yes |  | The date and time that the hub content was created. |
| `OriginalCreationTime` | timestamp | no |  | The date and time when the hub content was originally created, before any updates or revisions. |

### HubContentSortBy

- Kind: enum

| Value | Description |
|---|---|
| `HubContentName` |  |
| `CreationTime` |  |
| `HubContentStatus` |  |

### HubContentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Available` |  |
| `Importing` |  |
| `Deleting` |  |
| `ImportFailed` |  |
| `DeleteFailed` |  |
| `PendingImport` |  |
| `PendingDelete` |  |

### HubContentStepMetadata

- Kind: structure
- The hub and the hub content that a HubContent step imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the hub that the step imported the content into. |
| `HubContentArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the hub content that was imported by this step execution. |

### HubContentSupportStatus

- Kind: enum

| Value | Description |
|---|---|
| `Supported` |  |
| `Deprecated` |  |
| `Restricted` |  |

### HubContentType

- Kind: enum

| Value | Description |
|---|---|
| `Model` |  |
| `Notebook` |  |
| `ModelReference` |  |
| `DataSet` |  |
| `JsonDoc` |  |

### HubInfo

- Kind: structure
- Information about a hub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub. |
| `HubArn` | string | yes | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub. |
| `HubDisplayName` | string | no | length 0..255; pattern `.*` | The display name of the hub. |
| `HubDescription` | string | no | length 0..1023; pattern `.*` | A description of the hub. |
| `HubSearchKeywords` | list<string> | no | length 0..50 | The searchable keywords for the hub. |
| `HubStatus` | [HubStatus](shapes-4.md#hubstatus) | yes |  | The status of the hub. |
| `CreationTime` | timestamp | yes |  | The date and time that the hub was created. |
| `LastModifiedTime` | timestamp | yes |  | The date and time that the hub was last modified. |

### HubS3StorageConfig

- Kind: structure
- The Amazon S3 storage configuration of a hub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 bucket prefix for hosting hub content. |

### HubSortBy

- Kind: enum

| Value | Description |
|---|---|
| `HubName` |  |
| `CreationTime` |  |
| `HubStatus` |  |
| `AccountIdOwner` |  |

### HubStatus

- Kind: enum

| Value | Description |
|---|---|
| `InService` |  |
| `Creating` |  |
| `Updating` |  |
| `Deleting` |  |
| `CreateFailed` |  |
| `UpdateFailed` |  |
| `DeleteFailed` |  |

### HumanLoopActivationConditionsConfig

- Kind: structure
- Defines under what conditions SageMaker creates a human loop. Used within [CreateFlowDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateFlowDefinition.html). See [HumanLoopActivationConditionsConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HumanLoopActivationConditionsConfig.html) for the required format of activation conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopActivationConditions` | string | yes | length 0..10240 | JSON expressing use-case specific conditions declaratively. If any condition is matched, atomic tasks are created against the configured work team. The set of conditions is different for Rekognition and Textract. For more information about how to structure the JSON, see [JSON Schema for Human Loop Activation Conditions in Amazon Augmented AI](https://docs.aws.amazon.com/sagemaker/latest/dg/a2i-human-fallback-conditions-json-schema.html) in the Amazon SageMaker Developer Guide. |

### HumanLoopActivationConfig

- Kind: structure
- Provides information about how and under what conditions SageMaker creates a human loop. If `HumanLoopActivationConfig` is not given, then all requests go to humans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopActivationConditionsConfig` | [HumanLoopActivationConditionsConfig](shapes-4.md#humanloopactivationconditionsconfig) | yes |  | Container structure for defining under what conditions SageMaker creates a human loop. |

### HumanLoopRequestSource

- Kind: structure
- Container for configuring the source of human task requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsManagedHumanLoopRequestSource` | [AwsManagedHumanLoopRequestSource](shapes-2.md#awsmanagedhumanlooprequestsource) | yes |  | Specifies whether Amazon Rekognition or Amazon Textract are used as the integration source. The default field settings and JSON parsing rules are different based on the integration source. Valid values: |

### HumanTaskUiStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Deleting` |  |

### HumanTaskUiSummary

- Kind: structure
- Container for human task user interface information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanTaskUiName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human task user interface. |
| `HumanTaskUiArn` | string | yes | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:human-task-ui/` | The Amazon Resource Name (ARN) of the human task user interface. |
| `CreationTime` | timestamp | yes |  | A timestamp when SageMaker created the human task user interface. |

### HyperParameterScalingType

- Kind: enum

| Value | Description |
|---|---|
| `Auto` |  |
| `Linear` |  |
| `Logarithmic` |  |
| `ReverseLogarithmic` |  |

### HyperParameterTuningAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Prioritized` |  |

### HyperParameterTuningJobCompletionDetails

- Kind: structure
- A structure that contains runtime information about both current and completed hyperparameter tuning jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfTrainingJobsObjectiveNotImproving` | integer | no |  | The number of training jobs launched by a tuning job that are not improving (1% or less) as measured by model performance evaluated against an objective function. |
| `ConvergenceDetectedTime` | timestamp | no |  | The time in timestamp format that AMT detected model convergence, as defined by a lack of significant improvement over time based on criteria developed over a wide range of diverse benchmarking tests. |

### HyperParameterTuningJobConsumedResources

- Kind: structure
- The total resources consumed by your hyperparameter tuning job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuntimeInSeconds` | integer | no |  | The wall clock runtime in seconds used by your hyperparameter tuning job. |

### HyperParameterTuningJobObjective

- Kind: structure
- Defines the objective metric for a hyperparameter tuning job. Hyperparameter tuning uses the value of this metric to evaluate the training jobs it launches, and returns the training job that results in either the highest or lowest value for this metric, depending on the value you specify for the `Type` parameter. If you want to define a custom objective metric, see [Define metrics and environment variables](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-metrics-variables.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [HyperParameterTuningJobObjectiveType](shapes-4.md#hyperparametertuningjobobjectivetype) | yes |  | Whether to minimize or maximize the objective metric. |
| `MetricName` | string | yes | length 1..255; pattern `^.+$` | The name of the metric to use for the objective metric. |

### HyperParameterTuningJobObjectiveType

- Kind: enum

| Value | Description |
|---|---|
| `Maximize` |  |
| `Minimize` |  |

### HyperParameterTuningJobSortByOptions

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `Status` |  |
| `CreationTime` |  |

### HyperParameterTuningJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Completed` |  |
| `InProgress` |  |
| `Failed` |  |
| `Stopped` |  |
| `Stopping` |  |
| `Deleting` |  |
| `DeleteFailed` |  |

### HyperParameterTuningJobStrategyConfig

- Kind: structure
- The configuration for a training job launched by a hyperparameter tuning job. Choose `Bayesian` for Bayesian optimization, and `Random` for random search optimization. For more advanced use cases, use `Hyperband`, which evaluates objective metrics for training jobs after every epoch. For more information about strategies, see [How Hyperparameter Tuning Works](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-how-it-works.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperbandStrategyConfig` | [HyperbandStrategyConfig](shapes-4.md#hyperbandstrategyconfig) | no |  | The configuration for the object that specifies the `Hyperband` strategy. This parameter is only supported for the `Hyperband` selection for `Strategy` within the `HyperParameterTuningJobConfig` API. |

### HyperParameterTuningJobStrategyType

- Kind: enum
- The strategy hyperparameter tuning uses to find the best combination of hyperparameters for your model.

| Value | Description |
|---|---|
| `Bayesian` |  |
| `Random` |  |
| `Hyperband` |  |
| `Grid` |  |

### HyperParameterTuningJobWarmStartType

- Kind: enum

| Value | Description |
|---|---|
| `IdenticalDataAndAlgorithm` |  |
| `TransferLearning` |  |

### HyperbandStrategyConfig

- Kind: structure
- The configuration for `Hyperband`, a multi-fidelity based hyperparameter tuning strategy. `Hyperband` uses the final and intermediate results of a training job to dynamically allocate resources to utilized hyperparameter configurations while automatically stopping under-performing configurations. This parameter should be provided only if `Hyperband` is selected as the `StrategyConfig` under the `HyperParameterTuningJobConfig` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinResource` | integer | no | range 1.. | The minimum number of resources (such as epochs) that can be used by a training job launched by a hyperparameter tuning job. If the value for `MinResource` has not been reached, the training job is not stopped by `Hyperband`. |
| `MaxResource` | integer | no | range 1.. | The maximum number of resources (such as epochs) that can be used by a training job launched by a hyperparameter tuning job. Once a job reaches the `MaxResource` value, it is stopped. If a value for `MaxResource` is not provided, and `Hyperband` is selected as the hyperparameter tuning strategy, `HyperbandTraining` attempts to infer `MaxResource` from the following keys (if present) in [StaticsHyperParameters](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html#sagemaker-Type-HyperParameterTrainingJobDefinition-StaticHyperParameters):<br>- `epochs`<br>- `numepochs`<br>- `n-epochs`<br>- `n_epochs`<br>- `num_epochs`<br>If `HyperbandStrategyConfig` is unable to infer a value for `MaxResource`, it generates a validation error. The maximum value is 20,000 epochs. All metrics that correspond to an objective metric are used to derive [early stopping decisions](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-early-stopping.html). For [distributed](https://docs.aws.amazon.com/sagemaker/latest/dg/distributed-training.html) training jobs, ensure that duplicate metrics are not printed in the logs across the individual nodes in a training job. If multiple nodes are publishing duplicate or incorrect metrics, training jobs may make an incorrect stopping decision and stop the job prematurely. |

### IPAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |

### IamIdentity

- Kind: structure
- The IAM Identity details associated with the user. These details are associated with model package groups, model packages and project entities only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the IAM identity. |
| `PrincipalId` | string | no |  | The ID of the principal that assumes the IAM identity. |
| `SourceIdentity` | string | no |  | The person or application which assumes the IAM identity. |

### IamPolicyConstraints

- Kind: structure
- Use this parameter to specify a supported global condition key that is added to the IAM policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIp` | [EnabledOrDisabled](shapes-3.md#enabledordisabled) | no |  | When `SourceIp` is `Enabled` the worker's IP address when a task is rendered in the worker portal is added to the IAM policy as a `Condition` used to generate the Amazon S3 presigned URL. This IP address is checked by Amazon S3 and must match in order for the Amazon S3 resource to be rendered in the worker portal. |
| `VpcSourceIp` | [EnabledOrDisabled](shapes-3.md#enabledordisabled) | no |  | When `VpcSourceIp` is `Enabled` the worker's IP address when a task is rendered in private worker portal inside the VPC is added to the IAM policy as a `Condition` used to generate the Amazon S3 presigned URL. To render the task successfully Amazon S3 checks that the presigned URL is being accessed over an Amazon S3 VPC Endpoint, and that the worker's IP address matches the IP address in the IAM policy. To learn more about configuring private worker portal, see [Use Amazon VPC mode from a private worker portal](https://docs.aws.amazon.com/sagemaker/latest/dg/samurai-vpc-worker-portal.html). |

### IdcConfigInput

- Kind: structure
- Specifies the Amazon Web Services IAM Identity Center configuration to use for a SageMaker Partner AI App that uses `IDC` authorization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sso:::instance/(sso)?ins-[a-zA-Z0-9.-]{16}$` | The ARN of the Amazon Web Services IAM Identity Center instance that the SageMaker Partner AI App uses to authenticate users. |

### IdcConfigOutput

- Kind: structure
- Contains the Amazon Web Services IAM Identity Center configuration of a SageMaker Partner AI App that uses `IDC` authorization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sso:::instance/(sso)?ins-[a-zA-Z0-9.-]{16}$` | The ARN of the Amazon Web Services IAM Identity Center instance that the SageMaker Partner AI App uses to authenticate users. |
| `ApplicationArn` | string | no | length 1..128; pattern `^arn:aws[a-z\-]*:sso::[0-9]{12}:application/(sso)?ins-[a-zA-Z0-9.-]{16}/apl-[a-zA-Z0-9.-]{16}$` | The ARN of the Amazon Web Services IAM Identity Center application that SageMaker creates for the SageMaker Partner AI App. |

### IdentityProviderOAuthSetting

- Kind: structure
- The Amazon SageMaker Canvas application setting where you configure OAuth for connecting to an external data source, such as Snowflake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceName` | [DataSourceName](shapes-3.md#datasourcename) | no |  | The name of the data source that you're connecting to. Canvas currently supports OAuth for Snowflake and Salesforce Data Cloud. |
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Describes whether OAuth for a data source is enabled or disabled in the Canvas application. |
| `SecretArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:secretsmanager:[a-z0-9\-]*:[0-9]{12}:secret:` | The ARN of an Amazon Web Services Secrets Manager secret that stores the credentials from your identity provider, such as the client ID and secret, authorization URL, and token URL. |

### IdleResourceSharing

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### Image

- Kind: structure
- A SageMaker AI image. A SageMaker AI image represents a set of container images that are derived from a common base container image. Each of these container images is represented by a SageMaker AI `ImageVersion`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | When the image was created. |
| `Description` | string | no | length 1..512; pattern `.*` | The description of the image. |
| `DisplayName` | string | no | length 1..128; pattern `^\S(.*\S)?$` | The name of the image as displayed. |
| `FailureReason` | string | no | length 0..1024 | When a create, update, or delete operation fails, the reason for the failure. |
| `ImageArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image/[a-zA-Z0-9]([-.]?[a-zA-Z0-9])*$` | The ARN of the image. |
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image. |
| `ImageStatus` | [ImageStatus](shapes-4.md#imagestatus) | yes |  | The status of the image. |
| `LastModifiedTime` | timestamp | yes |  | When the image was last modified. |

### ImageClassificationJobConfig

- Kind: structure
- The collection of settings used by an AutoML job V2 for the image classification problem type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  | How long a job is allowed to run, or how many candidates a job is allowed to generate. |

### ImageSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CREATION_TIME` |  |
| `LAST_MODIFIED_TIME` |  |
| `IMAGE_NAME` |  |

### ImageSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### ImageStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### ImageVersion

- Kind: structure
- A version of a SageMaker AI `Image`. A version represents an existing container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | When the version was created. |
| `FailureReason` | string | no | length 0..1024 | When a create or delete operation fails, the reason for the failure. |
| `ImageArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image/[a-zA-Z0-9]([-.]?[a-zA-Z0-9])*$` | The ARN of the image the version is based on. |
| `ImageVersionArn` | string | yes | length 0..256; pattern `^(arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image-version/[a-z0-9]([-.]?[a-z0-9])*/[0-9]+\|None)$` | The ARN of the version. |
| `ImageVersionStatus` | [ImageVersionStatus](shapes-4.md#imageversionstatus) | yes |  | The status of the version. |
| `LastModifiedTime` | timestamp | yes |  | When the version was last modified. |
| `Version` | integer | yes | range 0.. | The version number. |

### ImageVersionSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CREATION_TIME` |  |
| `LAST_MODIFIED_TIME` |  |
| `VERSION` |  |

### ImageVersionSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### ImageVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `CREATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### IncludedData

- Kind: enum

| Value | Description |
|---|---|
| `AllData` |  |
| `MetadataOnly` |  |

### InferenceComponentAvailabilityZoneBalance

- Kind: structure
- Configuration for balancing inference component copies across Availability Zones.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnforcementMode` | [AvailabilityZoneBalanceEnforcementMode](shapes-2.md#availabilityzonebalanceenforcementmode) | yes |  | Determines how strictly the Availability Zone balance constraint is enforced.<br>PERMISSIVE<br>The endpoint attempts to balance copies across Availability Zones but proceeds with scheduling even if balance can't be achieved due to available capacity or instance distribution across Availability Zones. |
| `MaxImbalance` | integer | no | range 0..100 | The maximum allowed difference in the number of inference component copies between any two Availability Zones. This parameter applies only when the endpoint has instances across two or more Availability Zones. A copy placement is allowed if it reduces imbalance or the resulting imbalance is within this value.<br>Default value: `0`. |

### InferenceComponentCapacitySize

- Kind: structure
- Specifies the type and size of the endpoint capacity to activate for a rolling deployment or a rollback strategy. You can specify your batches as either of the following:<br>- A count of inference component copies<br>- The overall percentage or your fleet<br>For a rollback strategy, if you don't specify the fields in this object, or if you set the `Value` parameter to 100%, then SageMaker AI uses a blue/green rollback strategy and rolls all traffic back to the blue fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InferenceComponentCapacitySizeType](shapes-4.md#inferencecomponentcapacitysizetype) | yes |  | Specifies the endpoint capacity type.<br>COPY_COUNT<br>The endpoint activates based on the number of inference component copies.<br>CAPACITY_PERCENT<br>The endpoint activates based on the specified percentage of capacity. |
| `Value` | integer | yes | range 1.. | Defines the capacity size, either as a number of inference component copies or a capacity percentage. |

### InferenceComponentCapacitySizeType

- Kind: enum

| Value | Description |
|---|---|
| `COPY_COUNT` |  |
| `CAPACITY_PERCENT` |  |

### InferenceComponentComputeResourceRequirements

- Kind: structure
- Defines the compute resources to allocate to run a model, plus any adapter models, that you assign to an inference component. These resources include CPU cores, accelerators, and memory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfCpuCoresRequired` | float | no | range 0.25.. | The number of CPU cores to allocate to run a model that you assign to an inference component. |
| `NumberOfAcceleratorDevicesRequired` | float | no | range 1.. | The number of accelerators to allocate to run a model that you assign to an inference component. Accelerators include GPUs and Amazon Web Services Inferentia. |
| `MinMemoryRequiredInMb` | integer | yes | range 128.. | The minimum MB of memory to allocate to run a model that you assign to an inference component. |
| `MaxMemoryRequiredInMb` | integer | no | range 128.. | The maximum MB of memory to allocate to run a model that you assign to an inference component. |
| `AcceleratorPartitionType` | string | no | length ..32; pattern `^mig-[0-9]+g\.[0-9]+gb([+-][a-z0-9.]+)*$` | The accelerator partition profile this inference component occupies; on NVIDIA GPUs this is a Multi-Instance GPU (MIG) profile such as `mig-3g.40gb`. It must be one of the partition profiles declared in the target endpoint's accelerator partition layout, and when set, `NumberOfAcceleratorDevicesRequired` must be `1`. This field is required when the endpoint's production variant has an accelerator partition layout. For endpoints without a layout, omit this field to place the inference component on a whole accelerator. |

### InferenceComponentDataCacheConfig

- Kind: structure
- Settings that affect how the inference component caches data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableCaching` | boolean | yes |  | Sets whether the endpoint that hosts the inference component caches the model artifacts and container image.<br>With caching enabled, the endpoint caches this data in each instance that it provisions for the inference component. That way, the inference component deploys faster during the auto scaling process. If caching isn't enabled, the inference component takes longer to deploy because of the time it spends downloading the data. |

### InferenceComponentDataCacheConfigSummary

- Kind: structure
- Settings that affect how the inference component caches data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableCaching` | boolean | yes |  | Indicates whether the inference component caches model artifacts as part of the auto scaling process. |

### InferenceComponentDeploymentConfig

- Kind: structure
- The deployment configuration for an endpoint that hosts inference components. The configuration includes the desired deployment strategy and rollback settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollingUpdatePolicy` | [InferenceComponentRollingUpdatePolicy](shapes-4.md#inferencecomponentrollingupdatepolicy) | yes |  | Specifies a rolling deployment strategy for updating a SageMaker AI endpoint. |
| `AutoRollbackConfiguration` | [AutoRollbackConfig](shapes-2.md#autorollbackconfig) | no |  |  |

### InferenceComponentMetadata

- Kind: structure
- The metadata of the inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the inference component. |

### InferenceComponentPlacementStrategy

- Kind: enum

| Value | Description |
|---|---|
| `SPREAD` |  |
| `BINPACK` |  |

### InferenceComponentRollingUpdatePolicy

- Kind: structure
- Specifies a rolling deployment strategy for updating a SageMaker AI inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumBatchSize` | [InferenceComponentCapacitySize](shapes-4.md#inferencecomponentcapacitysize) | yes |  | The batch size for each rolling step in the deployment process. For each step, SageMaker AI provisions capacity on the new endpoint fleet, routes traffic to that fleet, and terminates capacity on the old endpoint fleet. The value must be between 5% to 50% of the copy count of the inference component. |
| `WaitIntervalInSeconds` | integer | yes | range 0..3600 | The length of the baking period, during which SageMaker AI monitors alarms for each batch on the new fleet. |
| `MaximumExecutionTimeoutInSeconds` | integer | no | range 600..28800 | The time limit for the total deployment. Exceeding this limit causes a timeout. |
| `RollbackMaximumBatchSize` | [InferenceComponentCapacitySize](shapes-4.md#inferencecomponentcapacitysize) | no |  | The batch size for a rollback to the old endpoint fleet. If this field is absent, the value is set to the default, which is 100% of the total capacity. When the default is used, SageMaker AI provisions the entire capacity of the old fleet at once during rollback. |

### InferenceComponentRuntimeConfig

- Kind: structure
- Runtime settings for a model that is deployed with an inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CopyCount` | integer | yes | range 0.. | The number of runtime copies of the model container to deploy with the inference component. Each copy can serve inference requests. |

### InferenceComponentSchedulingConfig

- Kind: structure
- The scheduling configuration that determines how inference component copies are placed across available instances when copies are added or removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlacementStrategy` | [InferenceComponentPlacementStrategy](shapes-4.md#inferencecomponentplacementstrategy) | yes |  | The strategy for placing inference component copies across available instances. If you also set `AvailabilityZoneBalance`, this strategy applies to placement within each Availability Zone.<br>SPREAD<br>Distributes copies evenly across available instances for better resilience.<br>BINPACK<br>Packs copies onto fewer instances to optimize resource utilization. |
| `AvailabilityZoneBalance` | [InferenceComponentAvailabilityZoneBalance](shapes-4.md#inferencecomponentavailabilityzonebalance) | no |  | Configuration for balancing inference component copies across Availability Zones. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
