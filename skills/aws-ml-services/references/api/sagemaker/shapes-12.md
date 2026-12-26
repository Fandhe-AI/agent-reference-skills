---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 12/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L260-L273 (shape `AIBenchmarkNetworkConfig`, lines 260-273 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#AIBenchmarkNetworkConfig": {
      "type": "structure",
      "members": {
        "VpcConfig": {
          "target": "com.amazonaws.sagemaker#VpcConfig",
          "traits": {
            "smithy.api#documentation": "<p>The VPC configuration, including security group IDs and subnet IDs.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The network configuration for an AI benchmark job.</p>"
      }
    },
```

## Options / Props

### AIBenchmarkNetworkConfig

- Kind: structure
- The network configuration for an AI benchmark job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | The VPC configuration, including security group IDs and subnet IDs. |

### AIRecommendationAcceleratorLimit

- Kind: structure
- A limit on the accelerator devices (GPUs) a recommended deployment may use on one instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Selector` | [AIRecommendationNodeSelector](shapes-12.md#airecommendationnodeselector) | yes |  | Which instances the limit applies to. |
| `MaxAcceleratorDevices` | integer | yes | range 1..8000 | The most accelerator devices (GPUs) a recommended deployment on the selected instance type may use in total, across all its instances and model copies. The service chooses how many devices each copy uses within it. At most 8000, the most devices any recommended deployment can use (1000 instances of an 8-device instance type). |

### AIRecommendationClusterConfig

- Kind: structure
- The SageMaker HyperPod cluster that an AI recommendation job benchmarks candidate deployments on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the HyperPod cluster. The cluster must be in the same Amazon Web Services Region as the job. |
| `Namespace` | string | yes | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | The Kubernetes namespace that candidate deployments are created in. If the cluster uses HyperPod task governance, specify the team's namespace. System namespaces, such as `default` and any namespace that starts with `kube-`, aren't allowed. |
| `QueueName` | string | no | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$` | The name of the Kueue local queue that candidate deployments are admitted through under HyperPod task governance. If you omit it and the namespace is a team's namespace, SageMaker AI uses that team's local queue. If you omit it and the namespace isn't a team's namespace, the job runs without task governance. |
| `PriorityClassName` | string | no | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$` | The name of the Kueue workload priority class that candidate deployments are admitted at under HyperPod task governance. If the job runs without task governance, SageMaker AI refuses a job that specifies it. The class must exist on the cluster and have a value of 0 or less. Otherwise, SageMaker AI refuses the job. If you omit it, candidates are admitted at priority 0. Kueue can preempt other workloads to admit a candidate, as the team's queue allows. |
| `ComputeAllowance` | [AIRecommendationComputeAllowance](shapes-12.md#airecommendationcomputeallowance) | yes |  | The cluster capacity that the job can use for its benchmarks while it runs. It limits the job within the team's HyperPod compute quota without changing the quota. |

### AIRecommendationComputeAllowance

- Kind: structure
- The cluster capacity that an AI recommendation job can use while it runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeLimits` | list<[AIRecommendationNodeLimit](shapes-12.md#airecommendationnodelimit)> | yes | length 1..1 | The instance type of the nodes that the job adds to the cluster for its benchmarks, and the maximum number of them it can use at one time. Specify one entry. The limit is a maximum, not a reservation. |

### AIRecommendationCurrency

- Kind: enum
- Currency of a cost figure.

| Value | Description |
|---|---|
| `USD` |  |

### AIRecommendationEstimatedCost

- Kind: structure
- What a recommended deployment costs, and where its price comes from. Prices are the Amazon Web Services Price List's public on-demand prices when the job ran; `PriceSource` is the Price List query that returns the price. Only a Price List price is reported: when the Price List doesn't return the instance's price, the recommendation has no `EstimatedCost`. An estimate, not a bill.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HourlyPrice` | double | yes | range 0.. | The price of the whole deployment per hour: the instance price times `InstanceCount`. |
| `CostPerMillionTokens` | double | yes | range 0.. | The cost of one million output tokens at the deployment's measured output token rate, at the load the recommendation was judged at. |
| `Currency` | [AIRecommendationCurrency](shapes-12.md#airecommendationcurrency) | yes |  | `HourlyPrice` and `CostPerMillionTokens` are in this currency. |
| `PriceSource` | [AIRecommendationPriceSource](shapes-12.md#airecommendationpricesource) | yes |  | The Amazon Web Services Price List query that returns the price used. |

### AIRecommendationNodeLimit

- Kind: structure
- A limit on the number of cluster nodes of one instance type that a job can use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Selector` | [AIRecommendationNodeSelector](shapes-12.md#airecommendationnodeselector) | yes |  | The cluster nodes that the limit applies to. |
| `MaxNodes` | integer | yes | range 1.. | The maximum number of nodes that the job can use at one time. |

### AIRecommendationNodeSelector

- Kind: structure
- Selects instances by instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [AIRecommendationInstanceType](shapes-1.md#airecommendationinstancetype) | yes |  | The instance type the selection applies to. |

### AIRecommendationPriceFilter

- Kind: structure
- One Price List filter: products whose attribute `Field` equals `Value` (the `GetProducts` filter type `TERM_MATCH`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | yes | length 1..1024 | The product attribute, for example `regionCode` or `instanceName`. |
| `Value` | string | yes | length 1..1024 | The attribute's value, for example `us-west-2` or `ml.g6e.12xlarge`. |

### AIRecommendationPriceSource

- Kind: structure
- Where a price comes from: an Amazon Web Services Price List query, as the `ServiceCode` and `Filters` of a Price List `GetProducts` request. Run that request and it returns one product, whose on-demand price is the instance price used. For a SageMaker AI real-time hosting instance the query is `ServiceCode` `AmazonSageMaker` with the filters `regionCode` (the job's Region), `productFamily` (`ML Instance`), component (`Hosting`) and `instanceName` (for example `ml.g6e.12xlarge`). A price from another service or component arrives as other filter values in the same shape.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..1024 | The Price List service code, for example `AmazonSageMaker`. |
| `Filters` | list<[AIRecommendationPriceFilter](shapes-12.md#airecommendationpricefilter)> | yes | length 1..10 | The query's filters. Every filter must match for a product to be returned. |

### AIRecommendationResourceLimits

- Kind: structure
- Limits on the resources a recommended deployment may use. Each is a ceiling, not a reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorLimits` | list<[AIRecommendationAcceleratorLimit](shapes-12.md#airecommendationacceleratorlimit)> | no | length 1..3 | The most accelerator devices a recommended deployment may use, per instance type. Each instance type may appear at most once and, when `InstanceTypes` is set, must be one of them. On a cluster job it must be the instance type `ClusterConfig.ComputeAllowance.NodeLimits` selects. An instance type with no entry has no limit. Absent means no limit. |

### AIRecommendationRoutingConfig

- Kind: structure
- Request routing for a deployment, as in `ProductionVariantRoutingConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutingStrategy` | [AIRecommendationRoutingStrategy](shapes-12.md#airecommendationroutingstrategy) | yes |  | The routing strategy. The service recommends `LEAST_OUTSTANDING_REQUESTS`. |

### AIRecommendationRoutingStrategy

- Kind: enum
- How an endpoint routes requests across its model copies; values from SageMaker AI's `RoutingStrategy`.

| Value | Description |
|---|---|
| `LEAST_OUTSTANDING_REQUESTS` | Requests go to the copies that have the capacity to process them, by the requests each has outstanding. |
| `RANDOM` | Each request goes to a copy chosen at random. SageMaker AI's default. |

### AIRecommendationStat

- Kind: enum
- A statistic over a level's requests. In a numeric performance target, `ttft-ms` and `request-latency-ms` take `p50` or `p90` (`p50` when omitted; `p99` is not supported yet), and the other metrics take no statistic.

| Value | Description |
|---|---|
| `average` |  |
| `p50` |  |
| `p90` |  |
| `p95` |  |
| `p99` |  |
| `max` |  |
| `min` |  |

### AIRecommendationTargetEvaluation

- Kind: structure
- One target's result at a recommendation. Latency targets are judged on one model copy; `requests-per-second`, `cost-per-million-tokens` and the `concurrency` entry on the whole deployment. A deployment of several copies meets a latency target judged on one copy when it routes requests as `DeploymentConfiguration.RoutingConfig` says.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [AIRecommendationTargetEvaluationMetric](shapes-12.md#airecommendationtargetevaluationmetric) | yes |  | The metric this result is for: a numeric target's, or `concurrency`. |
| `Stat` | [AIRecommendationStat](shapes-12.md#airecommendationstat) | no |  | Absent for metrics that take no statistic. |
| `Target` | float | yes | range 0..1000000000 | The threshold, as requested; for the `concurrency` entry, the concurrency the workload requires. |
| `Value` | double | yes |  | The measured value, rounded; for the `concurrency` entry, the concurrency the deployment carries. With a stated concurrency, rates and cost are those at that load, or at the deployment's full capacity when it carries less. `Result` is judged on the unrounded value. |
| `Result` | [AIRecommendationTargetResult](shapes-12.md#airecommendationtargetresult) | yes |  | `MET` when the measured value is within `Target`: at or below it for a ceiling, and at or above it for a floor. Otherwise, `NOT_MET`. The result is judged on the unrounded value, so a `Value` that equals `Target` after rounding can be `NOT_MET`. For the `concurrency` entry, `Target` is the larger of the AIWorkloadConfig's `concurrency` and its `concurrency_min` floor, of those that apply, `Value` is the concurrency the deployment carries (`InstanceCount` times `CopyCountPerInstance` times the `ClientSideConcurrency` of each copy), and the result is `MET` when `Value` is at least `Target`. A recommendation meets the targets only when every result is `MET`. |

### AIRecommendationTargetEvaluationMetric

- Kind: enum
- The metric a `TargetEvaluation` reports: a numeric target's metric, or `concurrency`, which the service adds.

| Value | Description |
|---|---|
| `ttft-ms` |  |
| `throughput` |  |
| `cost` |  |
| `request-latency-ms` |  |
| `requests-per-second` |  |
| `cost-per-million-tokens` |  |
| `concurrency` | The workload's required concurrency, reported when the `AIWorkloadConfig` states a `concurrency`, or a `concurrency_min` above 1 without a `search_recipe`. `Target` is the larger of the two that count; `Value` is the concurrency the item's deployment carries (`InstanceCount` times `CopyCountPerInstance` times its per-copy `ClientSideConcurrency`). The `Result` is `MET` when `Value` is at least `Target`. Takes no statistic. Not a request metric: the service sets it from the `AIWorkloadConfig`. |

### AIRecommendationTargetResult

- Kind: enum
- Whether a target is met. An enum rather than a boolean so a later outcome can be added compatibly.

| Value | Description |
|---|---|
| `MET` |  |
| `NOT_MET` |  |

### AIWorkloadConfigs

- Kind: structure
- The benchmark tool configuration for an AI workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadSpec` | [WorkloadSpec](shapes-12.md#workloadspec) | yes |  | The workload specification that defines benchmark parameters. |

### AutoMLDataSource

- Kind: structure
- The data source for the Autopilot job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataSource` | [AutoMLS3DataSource](shapes-1.md#automls3datasource) | yes |  | The Amazon S3 location of the input data. |

### AutoMLJobConfig

- Kind: structure
- A collection of settings used for an AutoML job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  | How long an AutoML job is allowed to run, or how many candidates a job is allowed to generate. |
| `SecurityConfig` | [AutoMLSecurityConfig](shapes-12.md#automlsecurityconfig) | no |  | The security configuration for traffic encryption or Amazon VPC settings. |
| `CandidateGenerationConfig` | [AutoMLCandidateGenerationConfig](shapes-1.md#automlcandidategenerationconfig) | no |  | The configuration for generating a candidate for an AutoML job (optional). |
| `DataSplitConfig` | [AutoMLDataSplitConfig](shapes-1.md#automldatasplitconfig) | no |  | The configuration for splitting the input training dataset.<br>Type: AutoMLDataSplitConfig |
| `Mode` | [AutoMLMode](shapes-1.md#automlmode) | no |  | The method that Autopilot uses to train the data. You can either specify the mode manually or let Autopilot choose for you based on the dataset size by selecting `AUTO`. In `AUTO` mode, Autopilot chooses `ENSEMBLING` for datasets smaller than 100 MB, and `HYPERPARAMETER_TUNING` for larger ones.<br>The `ENSEMBLING` mode uses a multi-stack ensemble model to predict classification and regression tasks directly from your dataset. This machine learning mode combines several base models to produce an optimal predictive model. It then uses a stacking ensemble method to combine predictions from contributing members. A multi-stack ensemble model can provide better performance over a single model by combining the predictive capabilities of multiple models. See [Autopilot algorithm support](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-algorithm-support) for a list of algorithms supported by `ENSEMBLING` mode.<br>The `HYPERPARAMETER_TUNING` (HPO) mode uses the best hyperparameters to train the best version of a model. HPO automatically selects an algorithm for the type of problem you want to solve. Then HPO finds the best hyperparameters according to your objective metric. See [Autopilot algorithm support](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-algorithm-support) for a list of algorithms supported by `HYPERPARAMETER_TUNING` mode. |

### AutoMLSecurityConfig

- Kind: structure
- Security options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The key used to encrypt stored data. |
| `EnableInterContainerTrafficEncryption` | boolean | no |  | Whether to use traffic encryption between the container layers. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | The VPC configuration. |

### CanvasAppSettings

- Kind: structure
- The SageMaker Canvas application settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeSeriesForecastingSettings` | [TimeSeriesForecastingSettings](shapes-10.md#timeseriesforecastingsettings) | no |  | Time series forecast settings for the SageMaker Canvas application. |
| `ModelRegisterSettings` | [ModelRegisterSettings](shapes-6.md#modelregistersettings) | no |  | The model registry settings for the SageMaker Canvas application. |
| `WorkspaceSettings` | [WorkspaceSettings](shapes-12.md#workspacesettings) | no |  | The workspace settings for the SageMaker Canvas application. |
| `IdentityProviderOAuthSettings` | list<[IdentityProviderOAuthSetting](shapes-4.md#identityprovideroauthsetting)> | no | length 0..20 | The settings for connecting to an external data source with OAuth. |
| `DirectDeploySettings` | [DirectDeploySettings](shapes-4.md#directdeploysettings) | no |  | The model deployment settings for the SageMaker Canvas application. |
| `KendraSettings` | [KendraSettings](shapes-5.md#kendrasettings) | no |  | The settings for document querying. |
| `GenerativeAiSettings` | [GenerativeAiSettings](shapes-4.md#generativeaisettings) | no |  | The generative AI settings for the SageMaker Canvas application. |
| `EmrServerlessSettings` | [EmrServerlessSettings](shapes-4.md#emrserverlesssettings) | no |  | The settings for running Amazon EMR Serverless data processing jobs in SageMaker Canvas. |

### ClusterInstanceGroupDetails

- Kind: structure
- Details of an instance group in a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentCount` | integer | no | range 0.. | The number of instances that are currently in the instance group of a SageMaker HyperPod cluster. |
| `TargetCount` | integer | no | range 0..6758 | The number of instances you specified to add to the instance group of a SageMaker HyperPod cluster. |
| `MinCount` | integer | no | range 0..6758 | The minimum number of instances that must be available in the instance group of a SageMaker HyperPod cluster before it transitions to `InService` status. |
| `InstanceGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group of a SageMaker HyperPod cluster. |
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | no |  | The instance type of the instance group of a SageMaker HyperPod cluster. |
| `InstanceRequirements` | [ClusterInstanceRequirementDetails](shapes-2.md#clusterinstancerequirementdetails) | no |  | The instance requirements for the instance group, including the current and desired instance types. This field is present for flexible instance groups that support multiple instance types. |
| `InstanceTypeDetails` | list<[ClusterInstanceTypeDetail](shapes-3.md#clusterinstancetypedetail)> | no | length ..20 | Details about the instance types in the instance group, including the count and configuration of each instance type. This field is present for flexible instance groups that support multiple instance types. |
| `LifeCycleConfig` | [ClusterLifeCycleConfig](shapes-3.md#clusterlifecycleconfig) | no |  | Details of LifeCycle configuration for the instance group. |
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The execution role for the instance group to assume. |
| `ThreadsPerCore` | integer | no | range 1..2 | The number you specified to `TreadsPerCore` in `CreateCluster` for enabling or disabling multithreading. For instance types that support multithreading, you can specify 1 for disabling multithreading and 2 for enabling multithreading. For more information, see the reference table of [CPU cores and threads per CPU core per instance type](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cpu-options-supported-instances-values.html) in the Amazon Elastic Compute Cloud User Guide. |
| `InstanceStorageConfigs` | list<[ClusterInstanceStorageConfig](shapes-2.md#clusterinstancestorageconfig)> | no | length 0..4 | The additional storage configurations for the instances in the SageMaker HyperPod cluster instance group. |
| `OnStartDeepHealthChecks` | list<[DeepHealthCheckType](shapes-3.md#deephealthchecktype)> | no | length 1..3 | A flag indicating whether deep health checks should be performed when the cluster instance group is created or updated. |
| `Status` | [InstanceGroupStatus](shapes-5.md#instancegroupstatus) | no |  | The current status of the cluster instance group.<br>- `InService`: The instance group is active and healthy.<br>- `Creating`: The instance group is being provisioned.<br>- `Updating`: The instance group is being updated.<br>- `Failed`: The instance group has failed to provision or is no longer healthy.<br>- `Degraded`: The instance group is degraded, meaning that some instances have failed to provision or are no longer healthy.<br>- `Deleting`: The instance group is being deleted. |
| `TrainingPlanArn` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan associated with this cluster instance group.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |
| `TrainingPlanStatus` | string | no | length 1..63 | The current status of the training plan associated with this cluster instance group. |
| `OverrideVpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | The customized Amazon VPC configuration at the instance group level that overrides the default Amazon VPC configuration of the SageMaker HyperPod cluster. |
| `ScheduledUpdateConfig` | [ScheduledUpdateConfig](shapes-9.md#scheduledupdateconfig) | no |  | The configuration object of the schedule that SageMaker follows when updating the AMI. |
| `AutoPatchConfig` | [ClusterAutoPatchConfigDetails](shapes-9.md#clusterautopatchconfigdetails) | no |  | The auto-patching configuration for the instance group, including the current patching strategy and next scheduled patch date. |
| `CurrentImageId` | string | no | length 7..21; pattern `^(ami-[0-9a-fA-F]{8,17}\|default)$` | The ID of the Amazon Machine Image (AMI) currently in use by the instance group. |
| `DesiredImageId` | string | no | length 7..21; pattern `^(ami-[0-9a-fA-F]{8,17}\|default)$` | The ID of the Amazon Machine Image (AMI) desired for the instance group. |
| `CurrentImageReleaseVersion` | string | no | length ..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the HyperPod-managed AMI currently running on the instance group. |
| `DesiredImageReleaseVersion` | string | no | length ..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The desired version of the HyperPod-managed AMI for the instance group. This may differ from the current version when an update is pending. |
| `ImageVersionStatus` | [ClusterImageVersionStatus](shapes-2.md#clusterimageversionstatus) | no |  | The status of the image version for the instance group. Indicates whether the instance group is running the latest image version or if an update is available. |
| `ActiveOperations` | map<[ActiveClusterOperationName](shapes-1.md#activeclusteroperationname), integer> | no |  | A map indicating active operations currently in progress for the instance group of a SageMaker HyperPod cluster. When there is a scaling operation in progress, this map contains a key `Scaling` with value 1. |
| `KubernetesConfig` | [ClusterKubernetesConfigDetails](shapes-3.md#clusterkubernetesconfigdetails) | no |  | The Kubernetes configuration for the instance group that contains labels and taints to be applied for the nodes in this instance group. |
| `CapacityRequirements` | [ClusterCapacityRequirements](shapes-3.md#clustercapacityrequirements) | no |  | The instance capacity requirements for the instance group. |
| `TargetStateCount` | integer | no | range 0..6758 | Represents the number of running nodes using the desired Image ID.<br>- During software update operations: This count shows the number of nodes running on the desired Image ID. If a rollback occurs, the current image ID and desired image ID (both included in the describe cluster response) swap values. The TargetStateCount then shows the number of nodes running on the newly designated desired image ID (which was previously the current image ID).<br>- During simultaneous scaling and software update operations: This count shows the number of instances running on the desired image ID, including any new instances created as part of the scaling request. New nodes are always created using the desired image ID, so TargetStateCount reflects the total count of nodes running on the desired image ID, even during rollback scenarios. |
| `SoftwareUpdateStatus` | [SoftwareUpdateStatus](shapes-9.md#softwareupdatestatus) | no |  | Status of the last software udpate request.<br>Status transitions follow these possible sequences:<br>- Pending -> InProgress -> Succeeded<br>- Pending -> InProgress -> RollbackInProgress -> RollbackComplete<br>- Pending -> InProgress -> RollbackInProgress -> Failed |
| `ActiveSoftwareUpdateConfig` | [DeploymentConfiguration](shapes-9.md#deploymentconfiguration) | no |  |  |
| `SlurmConfig` | [ClusterSlurmConfigDetails](shapes-3.md#clusterslurmconfigdetails) | no |  | The Slurm configuration for the instance group. |
| `NetworkInterface` | [ClusterNetworkInterfaceDetails](shapes-3.md#clusternetworkinterfacedetails) | no |  | The network interface configuration for the instance group. |

### ClusterInstanceGroupSpecification

- Kind: structure
- The specifications of an instance group that you need to define.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | yes | range 0..6758 | Specifies the number of instances to add to the instance group of a SageMaker HyperPod cluster. |
| `MinInstanceCount` | integer | no | range 0..6758 | Defines the minimum number of instances required for an instance group to become `InService`. If this threshold isn't met within 3 hours, the instance group rolls back to its previous state - zero instances for new instance groups, or previous settings for existing instance groups. `MinInstanceCount` only affects the initial transition to `InService` and does not guarantee maintaining this minimum afterward. |
| `InstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Specifies the name of the instance group. |
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | no |  | Specifies the instance type of the instance group. |
| `InstanceRequirements` | [ClusterInstanceRequirements](shapes-2.md#clusterinstancerequirements) | no |  | The instance requirements for the instance group, including the instance types to use. Use this to create a flexible instance group that supports multiple instance types. The `InstanceType` and `InstanceRequirements` properties are mutually exclusive. |
| `LifeCycleConfig` | [ClusterLifeCycleConfig](shapes-3.md#clusterlifecycleconfig) | no |  | Specifies the LifeCycle configuration for the instance group. |
| `ExecutionRole` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | Specifies an IAM execution role to be assumed by the instance group. |
| `ThreadsPerCore` | integer | no | range 1..2 | Specifies the value for Threads per core. For instance types that support multithreading, you can specify `1` for disabling multithreading and `2` for enabling multithreading. For instance types that doesn't support multithreading, specify `1`. For more information, see the reference table of [CPU cores and threads per CPU core per instance type](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cpu-options-supported-instances-values.html) in the Amazon Elastic Compute Cloud User Guide. |
| `InstanceStorageConfigs` | list<[ClusterInstanceStorageConfig](shapes-2.md#clusterinstancestorageconfig)> | no | length 0..4 | Specifies the additional storage configurations for the instances in the SageMaker HyperPod cluster instance group. |
| `OnStartDeepHealthChecks` | list<[DeepHealthCheckType](shapes-3.md#deephealthchecktype)> | no | length 1..3 | A flag indicating whether deep health checks should be performed when the cluster instance group is created or updated. |
| `TrainingPlanArn` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan to use for this cluster instance group.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |
| `OverrideVpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | To configure multi-AZ deployments, customize the Amazon VPC configuration at the instance group level. You can specify different subnets and security groups across different AZs in the instance group specification to override a SageMaker HyperPod cluster's default Amazon VPC configuration. For more information about deploying a cluster in multiple AZs, see [Setting up SageMaker HyperPod clusters across multiple AZs](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-prerequisites.html#sagemaker-hyperpod-prerequisites-multiple-availability-zones).<br>Note:<br>When your Amazon VPC and subnets support IPv6, network communications differ based on the cluster orchestration platform:<br>- Slurm-orchestrated clusters automatically configure nodes with dual IPv6 and IPv4 addresses, allowing immediate IPv6 network communications.<br>- In Amazon EKS-orchestrated clusters, nodes receive dual-stack addressing, but pods can only use IPv6 when the Amazon EKS cluster is explicitly IPv6-enabled. For information about deploying an IPv6 Amazon EKS cluster, see [Amazon EKS IPv6 Cluster Deployment](https://docs.aws.amazon.com/eks/latest/userguide/deploy-ipv6-cluster.html#\_deploy_an_ipv6_cluster_with_eksctl).<br>Additional resources for IPv6 configuration:<br>- For information about adding IPv6 support to your VPC, see to [IPv6 Support for VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-migrate-ipv6.html).<br>- For information about creating a new IPv6-compatible VPC, see [Amazon VPC Creation Guide](https://docs.aws.amazon.com/vpc/latest/userguide/create-vpc.html).<br>- To configure SageMaker HyperPod with a custom Amazon VPC, see [Custom Amazon VPC Setup for SageMaker HyperPod](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-prerequisites.html#sagemaker-hyperpod-prerequisites-optional-vpc). |
| `ScheduledUpdateConfig` | [ScheduledUpdateConfig](shapes-9.md#scheduledupdateconfig) | no |  | The configuration object of the schedule that SageMaker uses to update the AMI. |
| `ImageId` | string | no | length 7..21; pattern `^(ami-[0-9a-fA-F]{8,17}\|default)$` | When configuring your HyperPod cluster, you can specify an image ID using one of the following options:<br>- `HyperPodPublicAmiId`: Use a HyperPod public AMI<br>- `CustomAmiId`: Use your custom AMI<br>- `default`: Use the default latest system image. For clusters with continuous scaling node provisioning mode, new instance groups inherit the AMI from the earliest existing instance group<br>If you choose to use a custom AMI (`CustomAmiId`), ensure it meets the following requirements:<br>- Encryption: The custom AMI must be unencrypted.<br>- Ownership: The custom AMI must be owned by the same Amazon Web Services account that is creating the HyperPod cluster.<br>- Volume support: Only the primary AMI snapshot volume is supported; additional AMI volumes are not supported.<br>When updating the instance group's AMI through the `UpdateClusterSoftware` operation, if an instance group uses a custom AMI, you must provide an `ImageId` or use the default as input. Note that if you don't specify an instance group in your `UpdateClusterSoftware` request, then all of the instance groups are patched with the specified image. |
| `AutoPatchConfig` | [ClusterAutoPatchConfig](shapes-9.md#clusterautopatchconfig) | no |  | The configuration for automatic OS security patching. If present, the system automatically applies PATCH AMI updates to this instance group. |
| `ImageReleaseVersion` | string | no | length ..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the HyperPod-managed AMI to use for the instance group. Uses semantic versioning in the format `MAJOR.MINOR.PATCH` (for example, `1.2.3`). If omitted, the latest available version is used. |
| `KubernetesConfig` | [ClusterKubernetesConfig](shapes-3.md#clusterkubernetesconfig) | no |  | Specifies the Kubernetes configuration for the instance group. You describe what you want the labels and taints to look like, and the cluster works to reconcile the actual state with the declared state for nodes in this instance group. |
| `SlurmConfig` | [ClusterSlurmConfig](shapes-3.md#clusterslurmconfig) | no |  | Specifies the Slurm configuration for the instance group. |
| `CapacityRequirements` | [ClusterCapacityRequirements](shapes-3.md#clustercapacityrequirements) | no |  | Specifies the capacity requirements for the instance group. |
| `NetworkInterface` | [ClusterNetworkInterface](shapes-3.md#clusternetworkinterface) | no |  | The network interface configuration for the instance group. |

### ClusterNodeDetails

- Kind: structure
- Details of an instance (also called a node interchangeably) in a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The instance group name in which the instance is. |
| `InstanceId` | string | no |  | The ID of the instance. |
| `NodeLogicalId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | A unique identifier for the node that persists throughout its lifecycle, from provisioning request to termination. This identifier can be used to track the node even before it has an assigned `InstanceId`. |
| `InstanceStatus` | [ClusterInstanceStatusDetails](shapes-2.md#clusterinstancestatusdetails) | no |  | The status of the instance. |
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | no |  | The type of the instance. |
| `LaunchTime` | timestamp | no |  | The time when the instance is launched. |
| `LastSoftwareUpdateTime` | timestamp | no |  | The time when the cluster was last updated. |
| `LifeCycleConfig` | [ClusterLifeCycleConfig](shapes-3.md#clusterlifecycleconfig) | no |  | The LifeCycle configuration applied to the instance. |
| `OverrideVpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | The customized Amazon VPC configuration at the instance group level that overrides the default Amazon VPC configuration of the SageMaker HyperPod cluster. |
| `ThreadsPerCore` | integer | no | range 1..2 | The number of threads per CPU core you specified under `CreateCluster`. |
| `InstanceStorageConfigs` | list<[ClusterInstanceStorageConfig](shapes-2.md#clusterinstancestorageconfig)> | no | length 0..4 | The configurations of additional storage specified to the instance group where the instance (node) is launched. |
| `PrivatePrimaryIp` | string | no | pattern `^((25[0-5]\|(2[0-4]\|1\d\|[1-9]\|)\d)\.?\b){4}$` | The private primary IP address of the SageMaker HyperPod cluster node. |
| `PrivatePrimaryIpv6` | string | no |  | The private primary IPv6 address of the SageMaker HyperPod cluster node when configured with an Amazon VPC that supports IPv6 and includes subnets with IPv6 addressing enabled in either the cluster Amazon VPC configuration or the instance group Amazon VPC configuration. |
| `PrivateDnsHostname` | string | no | pattern `^ip-((25[0-5]\|(2[0-4]\|1\d\|[1-9]\|)\d)-?\b){4}\..*$` | The private DNS hostname of the SageMaker HyperPod cluster node. |
| `Placement` | [ClusterInstancePlacement](shapes-2.md#clusterinstanceplacement) | no |  | The placement details of the SageMaker HyperPod cluster node. |
| `CurrentImageId` | string | no | length 7..21; pattern `^(ami-[0-9a-fA-F]{8,17}\|default)$` | The ID of the Amazon Machine Image (AMI) currently in use by the node. |
| `DesiredImageId` | string | no | length 7..21; pattern `^(ami-[0-9a-fA-F]{8,17}\|default)$` | The ID of the Amazon Machine Image (AMI) desired for the node. |
| `CurrentImageReleaseVersion` | string | no | length ..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the HyperPod-managed AMI currently running on the node. |
| `DesiredImageReleaseVersion` | string | no | length ..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The desired version of the HyperPod-managed AMI for the node. This may differ from the current version when an update is pending. |
| `ImageVersionStatus` | [ClusterImageVersionStatus](shapes-2.md#clusterimageversionstatus) | no |  | The status of the image version for the cluster node. |
| `UltraServerInfo` | [UltraServerInfo](shapes-11.md#ultraserverinfo) | no |  | Contains information about the UltraServer. |
| `KubernetesConfig` | [ClusterKubernetesConfigNodeDetails](shapes-3.md#clusterkubernetesconfignodedetails) | no |  | The Kubernetes configuration applied to this node, showing both the current and desired state of labels and taints. The cluster works to reconcile the actual state with the declared state. |
| `CapacityType` | [ClusterCapacityType](shapes-2.md#clustercapacitytype) | no |  | The capacity type of the node. Valid values are `OnDemand` and `Spot`. When set to `OnDemand`, the node is launched as an On-Demand instance. When set to `Spot`, the node is launched as a Spot instance. |
| `NetworkInterface` | [ClusterNetworkInterfaceDetails](shapes-3.md#clusternetworkinterfacedetails) | no |  | The network interface configuration for the cluster node. |

### ClusterRestrictedInstanceGroupDetails

- Kind: structure
- The instance group details of the restricted instance group (RIG).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentCount` | integer | no | range 0.. | The number of instances that are currently in the restricted instance group of a SageMaker HyperPod cluster. |
| `TargetCount` | integer | no | range 0..6758 | The number of instances you specified to add to the restricted instance group of a SageMaker HyperPod cluster. |
| `InstanceGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the restricted instance group of a SageMaker HyperPod cluster. |
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | no |  | The instance type of the restricted instance group of a SageMaker HyperPod cluster. |
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The execution role for the restricted instance group to assume. |
| `ThreadsPerCore` | integer | no | range 1..2 | The number you specified to `TreadsPerCore` in `CreateCluster` for enabling or disabling multithreading. For instance types that support multithreading, you can specify 1 for disabling multithreading and 2 for enabling multithreading. For more information, see the reference table of [CPU cores and threads per CPU core per instance type](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cpu-options-supported-instances-values.html) in the Amazon Elastic Compute Cloud User Guide. |
| `InstanceStorageConfigs` | list<[ClusterInstanceStorageConfig](shapes-2.md#clusterinstancestorageconfig)> | no | length 0..4 | The additional storage configurations for the instances in the SageMaker HyperPod cluster restricted instance group. |
| `OnStartDeepHealthChecks` | list<[DeepHealthCheckType](shapes-3.md#deephealthchecktype)> | no | length 1..3 | A flag indicating whether deep health checks should be performed when the cluster's restricted instance group is created or updated. |
| `Status` | [InstanceGroupStatus](shapes-5.md#instancegroupstatus) | no |  | The current status of the cluster's restricted instance group.<br>- `InService`: The restricted instance group is active and healthy.<br>- `Creating`: The restricted instance group is being provisioned.<br>- `Updating`: The restricted instance group is being updated.<br>- `Failed`: The restricted instance group has failed to provision or is no longer healthy.<br>- `Degraded`: The restricted instance group is degraded, meaning that some instances have failed to provision or are no longer healthy.<br>- `Deleting`: The restricted instance group is being deleted. |
| `TrainingPlanArn` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN) of the training plan to filter clusters by. For more information about reserving GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |
| `TrainingPlanStatus` | string | no | length 1..63 | The current status of the training plan associated with this cluster restricted instance group. |
| `OverrideVpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  |  |
| `ScheduledUpdateConfig` | [ScheduledUpdateConfig](shapes-9.md#scheduledupdateconfig) | no |  |  |
| `EnvironmentConfig` | [EnvironmentConfigDetails](shapes-4.md#environmentconfigdetails) | no |  | The configuration for the restricted instance groups (RIG) environment. |

### ClusterRestrictedInstanceGroupSpecification

- Kind: structure
- The specifications of a restricted instance group that you need to define.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | yes | range 0..6758 | Specifies the number of instances to add to the restricted instance group of a SageMaker HyperPod cluster. |
| `InstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Specifies the name of the restricted instance group. |
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | yes |  | Specifies the instance type of the restricted instance group. |
| `ExecutionRole` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | Specifies an IAM execution role to be assumed by the restricted instance group. |
| `ThreadsPerCore` | integer | no | range 1..2 | The number you specified to `TreadsPerCore` in `CreateCluster` for enabling or disabling multithreading. For instance types that support multithreading, you can specify 1 for disabling multithreading and 2 for enabling multithreading. For more information, see the reference table of [CPU cores and threads per CPU core per instance type](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cpu-options-supported-instances-values.html) in the Amazon Elastic Compute Cloud User Guide. |
| `InstanceStorageConfigs` | list<[ClusterInstanceStorageConfig](shapes-2.md#clusterinstancestorageconfig)> | no | length 0..4 | Specifies the additional storage configurations for the instances in the SageMaker HyperPod cluster restricted instance group. |
| `OnStartDeepHealthChecks` | list<[DeepHealthCheckType](shapes-3.md#deephealthchecktype)> | no | length 1..3 | A flag indicating whether deep health checks should be performed when the cluster restricted instance group is created or updated. |
| `TrainingPlanArn` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN) of the training plan to filter clusters by. For more information about reserving GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |
| `OverrideVpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  |  |
| `ScheduledUpdateConfig` | [ScheduledUpdateConfig](shapes-9.md#scheduledupdateconfig) | no |  |  |
| `EnvironmentConfig` | [EnvironmentConfig](shapes-4.md#environmentconfig) | no |  | The configuration for the restricted instance groups (RIG) environment. |

### DcgmMetricLevel

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `BASIC` |  |
| `ADVANCED` |  |

### DcgmMetrics

- Kind: structure
- The configuration for NVIDIA GPU metrics, which SageMaker collects with NVIDIA Data Center GPU Manager (DCGM).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricLevel` | [DcgmMetricLevel](shapes-12.md#dcgmmetriclevel) | yes |  | The level of NVIDIA GPU metrics to collect. Valid values:<br>- `DISABLED`: Don't collect NVIDIA GPU metrics.<br>- `BASIC`: Collect the basic set of NVIDIA GPU metrics.<br>- `ADVANCED`: Collect the basic set and additional NVIDIA GPU metrics. |

### DetailedObservabilityConfig

- Kind: structure
- The configuration for detailed metrics that SageMaker collects from the instances of a training job and publishes to Amazon CloudWatch in your account. Use these metrics to find slow or failing GPUs, communication bottlenecks, and network problems in distributed training. Each metric group is optional, and SageMaker collects only the metric groups that you specify. Higher metric levels publish more metrics.<br>These are OpenTelemetry metrics, not classic CloudWatch metrics. They have no namespace or dimensions, and you query them with PromQL.<br>To publish the metrics, the training job's execution role must have the `cloudwatch:PutMetricData` permission, the same permission that the training job's standard metrics use. If CloudWatch rejects the metrics, for example because the role lacks this permission, SageMaker drops the metrics, and the training job continues.<br>For the Regions where detailed metrics are available, see [Supported Amazon Web Services Regions](https://docs.aws.amazon.com/sagemaker/latest/dg/training-detailed-observability.html#training-detailed-observability-regions). Detailed metrics aren't supported for serverless training jobs, Amazon Nova training jobs, or training jobs that use a built-in algorithm or an Amazon Web Services Marketplace algorithm. They also aren't supported for training jobs that another job or platform creates, such as hyperparameter tuning jobs.<br>If a training job uses more than one instance type, at least one of them must meet a metric group's instance type requirement. Only the instances that meet it collect that metric group.<br>For more information, see [Amazon SageMaker AI detailed observability for training jobs](https://docs.aws.amazon.com/sagemaker/latest/dg/training-detailed-observability.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DcgmMetrics` | [DcgmMetrics](shapes-12.md#dcgmmetrics) | no |  | The configuration for NVIDIA GPU metrics, which SageMaker collects with NVIDIA Data Center GPU Manager (DCGM). The training job must use an instance type with NVIDIA GPUs. |
| `HostMetrics` | [HostMetrics](shapes-12.md#hostmetrics) | no |  | The configuration for host metrics, such as CPU, memory, and disk I/O. Available on any instance type. |
| `NcclMetrics` | [NcclMetrics](shapes-12.md#ncclmetrics) | no |  | The configuration for NVIDIA Collective Communications Library (NCCL) metrics. The training job must use an instance type with NVIDIA GPUs. |
| `NetworkMetrics` | [NetworkMetrics](shapes-12.md#networkmetrics) | no |  | The configuration for Elastic Fabric Adapter (EFA) network metrics. The training job must use an instance type that supports EFA. |

### Endpoint

- Kind: structure
- A hosted endpoint for real-time inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. |
| `EndpointArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The endpoint configuration associated with the endpoint. |
| `ProductionVariants` | list<[ProductionVariantSummary](shapes-11.md#productionvariantsummary)> | no | length 1.. | A list of the production variants hosted on the endpoint. Each production variant is a model. |
| `DataCaptureConfig` | [DataCaptureConfigSummary](shapes-3.md#datacaptureconfigsummary) | no |  |  |
| `EndpointStatus` | [EndpointStatus](shapes-3.md#endpointstatus) | yes |  | The status of the endpoint. |
| `FailureReason` | string | no | length 0..1024 | If the endpoint failed, the reason it failed. |
| `CreationTime` | timestamp | yes |  | The time that the endpoint was created. |
| `LastModifiedTime` | timestamp | yes |  | The last time the endpoint was modified. |
| `MonitoringSchedules` | list<[MonitoringSchedule](shapes-12.md#monitoringschedule)> | no |  | A list of monitoring schedules for the endpoint. For information about model monitoring, see [Amazon SageMaker Model Monitor](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of the tags associated with the endpoint. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |
| `ShadowProductionVariants` | list<[ProductionVariantSummary](shapes-11.md#productionvariantsummary)> | no | length 1.. | A list of the shadow variants hosted on the endpoint. Each shadow variant is a model in shadow mode with production traffic replicated from the production variant. |

### HostMetricLevel

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `BASIC` |  |
| `ADVANCED` |  |

### HostMetrics

- Kind: structure
- The configuration for host metrics, such as CPU, memory, and disk I/O.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricLevel` | [HostMetricLevel](shapes-12.md#hostmetriclevel) | yes |  | The level of host metrics to collect. Valid values:<br>- `DISABLED`: Don't collect host metrics.<br>- `BASIC`: Collect CPU, memory, and disk I/O metrics.<br>- `ADVANCED`: Collect the basic set and additional host metrics. |

### HyperParameterTrainingJobDefinition

- Kind: structure
- Defines the training jobs launched by a hyperparameter tuning job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefinitionName` | string | no | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The job definition name. |
| `TuningObjective` | [HyperParameterTuningJobObjective](shapes-4.md#hyperparametertuningjobobjective) | no |  |  |
| `HyperParameterRanges` | [ParameterRanges](shapes-7.md#parameterranges) | no |  |  |
| `StaticHyperParameters` | map<string, string> | no | length 0..100 | Specifies the values of hyperparameters that do not change for the tuning job. |
| `AlgorithmSpecification` | [HyperParameterAlgorithmSpecification](shapes-10.md#hyperparameteralgorithmspecification) | yes |  | The [HyperParameterAlgorithmSpecification](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterAlgorithmSpecification.html) object that specifies the resource algorithm to use for the training jobs that the tuning job launches. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role associated with the training jobs that the tuning job launches. |
| `InputDataConfig` | list<[Channel](shapes-10.md#channel)> | no | length 1..20 | An array of [Channel](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Channel.html) objects that specify the input for the training jobs that the tuning job launches. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | The [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that you want the training jobs that this hyperparameter tuning job launches to connect to. Control access to and from your training container by configuring the VPC. For more information, see [Protect Training Jobs by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/train-vpc.html). |
| `OutputDataConfig` | [OutputDataConfig](shapes-7.md#outputdataconfig) | yes |  | Specifies the path to the Amazon S3 bucket where you store model artifacts from the training jobs that the tuning job launches. |
| `ResourceConfig` | [ResourceConfig](shapes-10.md#resourceconfig) | no |  | The resources, including the compute instances and storage volumes, to use for the training jobs that the tuning job launches.<br>Storage volumes store model artifacts and incremental states. Training algorithms might also use storage volumes for scratch space. If you want SageMaker to use the storage volume to store the training data, choose `File` as the `TrainingInputMode` in the algorithm specification. For distributed training algorithms, specify an instance count greater than 1.<br>Note:<br>If you want to use hyperparameter optimization with instance type flexibility, use `HyperParameterTuningResourceConfig` instead. |
| `HyperParameterTuningResourceConfig` | [HyperParameterTuningResourceConfig](shapes-10.md#hyperparametertuningresourceconfig) | no |  | The configuration for the hyperparameter tuning resources, including the compute instances and storage volumes, used for training jobs launched by the tuning job. By default, storage volumes hold model artifacts and incremental states. Choose `File` for `TrainingInputMode` in the `AlgorithmSpecification` parameter to additionally store training data in the storage volume (optional). |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) | yes |  | Specifies a limit to how long a model hyperparameter training job can run. It also specifies how long a managed spot training job has to complete. When the job reaches the time limit, SageMaker ends the training job. Use this API to cap model training costs. |
| `EnableNetworkIsolation` | boolean | no |  | Isolates the training container. No inbound or outbound network calls can be made, except for calls between peers within a training cluster for distributed training. If network isolation is used for training jobs that are configured to use a VPC, SageMaker downloads and uploads customer data and model artifacts through the specified VPC, but the training container does not have network access. |
| `EnableInterContainerTrafficEncryption` | boolean | no |  | To encrypt all communications between ML compute instances in distributed training, choose `True`. Encryption provides greater security for distributed training, but training might take longer. How long it takes depends on the amount of communication between compute instances, especially if you use a deep learning algorithm in distributed training. |
| `EnableManagedSpotTraining` | boolean | no |  | A Boolean indicating whether managed spot training is enabled (`True`) or not (`False`). |
| `CheckpointConfig` | [CheckpointConfig](shapes-2.md#checkpointconfig) | no |  |  |
| `RetryStrategy` | [RetryStrategy](shapes-9.md#retrystrategy) | no |  | The number of times to retry the job when the job fails due to an `InternalServerError`. |
| `Environment` | map<string, string> | no | length 0..48 | An environment variable that you can pass into the SageMaker [CreateTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingJob.html) API. You can use an existing [environment variable from the training container](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingJob.html#sagemaker-CreateTrainingJob-request-Environment) or use your own. See [Define metrics and variables](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-metrics-variables.html) for more information.<br>Note:<br>The maximum number of items specified for `Map Entries` refers to the maximum number of environment variables for each `TrainingJobDefinition` and also the maximum for the hyperparameter tuning job itself. That is, the sum of the number of environment variables for all the training job definitions can't exceed the maximum number specified. |

### HyperParameterTuningJobSearchEntity

- Kind: structure
- An entity returned by the [SearchRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_SearchRecord.html) API containing the properties of a hyperparameter tuning job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | no | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of a hyperparameter tuning job. |
| `HyperParameterTuningJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:hyper-parameter-tuning-job/` | The Amazon Resource Name (ARN) of a hyperparameter tuning job. |
| `HyperParameterTuningJobConfig` | [HyperParameterTuningJobConfig](shapes-11.md#hyperparametertuningjobconfig) | no |  |  |
| `TrainingJobDefinition` | [HyperParameterTrainingJobDefinition](shapes-12.md#hyperparametertrainingjobdefinition) | no |  |  |
| `TrainingJobDefinitions` | list<[HyperParameterTrainingJobDefinition](shapes-12.md#hyperparametertrainingjobdefinition)> | no | length 1..10 | The job definitions included in a hyperparameter tuning job. |
| `HyperParameterTuningJobStatus` | [HyperParameterTuningJobStatus](shapes-4.md#hyperparametertuningjobstatus) | no |  | The status of a hyperparameter tuning job. |
| `CreationTime` | timestamp | no |  | The time that a hyperparameter tuning job was created. |
| `HyperParameterTuningEndTime` | timestamp | no |  | The time that a hyperparameter tuning job ended. |
| `LastModifiedTime` | timestamp | no |  | The time that a hyperparameter tuning job was last modified. |
| `TrainingJobStatusCounters` | [TrainingJobStatusCounters](shapes-10.md#trainingjobstatuscounters) | no |  |  |
| `ObjectiveStatusCounters` | [ObjectiveStatusCounters](shapes-7.md#objectivestatuscounters) | no |  |  |
| `BestTrainingJob` | [HyperParameterTrainingJobSummary](shapes-10.md#hyperparametertrainingjobsummary) | no |  |  |
| `OverallBestTrainingJob` | [HyperParameterTrainingJobSummary](shapes-10.md#hyperparametertrainingjobsummary) | no |  |  |
| `WarmStartConfig` | [HyperParameterTuningJobWarmStartConfig](shapes-7.md#hyperparametertuningjobwarmstartconfig) | no |  |  |
| `FailureReason` | string | no | length 0..1024 | The error that was created when a hyperparameter tuning job failed. |
| `TuningJobCompletionDetails` | [HyperParameterTuningJobCompletionDetails](shapes-4.md#hyperparametertuningjobcompletiondetails) | no |  | Information about either a current or completed hyperparameter tuning job. |
| `ConsumedResources` | [HyperParameterTuningJobConsumedResources](shapes-4.md#hyperparametertuningjobconsumedresources) | no |  | The total amount of resources consumed by a hyperparameter tuning job. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The tags associated with a hyperparameter tuning job. For more information see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

### LabelingJobAlgorithmsConfig

- Kind: structure
- Provides configuration information for auto-labeling of your data objects. A `LabelingJobAlgorithmsConfig` object must be supplied in order to use auto-labeling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelingJobAlgorithmSpecificationArn` | string | yes | length 0..2048; pattern `^arn:` | Specifies the Amazon Resource Name (ARN) of the algorithm used for auto-labeling. You must select one of the following ARNs:<br>- Image classification<br>`arn:aws:sagemaker:region:027400017018:labeling-job-algorithm-specification/image-classification`<br>- Text classification<br>`arn:aws:sagemaker:region:027400017018:labeling-job-algorithm-specification/text-classification`<br>- Object detection<br>`arn:aws:sagemaker:region:027400017018:labeling-job-algorithm-specification/object-detection`<br>- Semantic Segmentation<br>`arn:aws:sagemaker:region:027400017018:labeling-job-algorithm-specification/semantic-segmentation` |
| `InitialActiveLearningModelArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model/` | At the end of an auto-label job Ground Truth sends the Amazon Resource Name (ARN) of the final model used for auto-labeling. You can use this model as the starting point for subsequent similar jobs by providing the ARN of the model here. |
| `LabelingJobResourceConfig` | [LabelingJobResourceConfig](shapes-12.md#labelingjobresourceconfig) | no |  | Provides configuration information for a labeling job. |

### LabelingJobResourceConfig

- Kind: structure
- Configure encryption on the storage volume attached to the ML compute instance used to run automated data labeling model training and inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data on the storage volume attached to the ML compute instance(s) that run the training and inference jobs used for automated data labeling.<br>You can only specify a `VolumeKmsKeyId` when you create a labeling job with automated data labeling enabled using the API operation `CreateLabelingJob`. You cannot specify an Amazon Web Services KMS key to encrypt the storage volume used for automated data labeling model training and inference when you create a labeling job using the console. To learn more, see [Output Data and Storage Volume Encryption](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-security.html).<br>The `VolumeKmsKeyId` can be any of the following formats:<br>- KMS Key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key<br>`"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  |  |

### Model

- Kind: structure
- The properties of a model as returned by the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model. |
| `PrimaryContainer` | [ContainerDefinition](shapes-9.md#containerdefinition) | no |  |  |
| `Containers` | list<[ContainerDefinition](shapes-9.md#containerdefinition)> | no | length 0..15 | The containers in the inference pipeline. |
| `InferenceExecutionConfig` | [InferenceExecutionConfig](shapes-5.md#inferenceexecutionconfig) | no |  |  |
| `ExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the model. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  |  |
| `CreationTime` | timestamp | no |  | A timestamp that indicates when the model was created. |
| `ModelArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model/` | The Amazon Resource Name (ARN) of the model. |
| `EnableNetworkIsolation` | boolean | no |  | Isolates the model container. No inbound or outbound network calls can be made to or from the model container. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of key-value pairs associated with the model. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |
| `DeploymentRecommendation` | [DeploymentRecommendation](shapes-8.md#deploymentrecommendation) | no |  | A set of recommended deployment configurations for the model. |

### ModelDashboardModel

- Kind: structure
- A model displayed in the Amazon SageMaker Model Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Model` | [Model](shapes-12.md#model) | no |  | A model displayed in the Model Dashboard. |
| `Endpoints` | list<[ModelDashboardEndpoint](shapes-6.md#modeldashboardendpoint)> | no |  | The endpoints that host a model. |
| `LastBatchTransformJob` | [TransformJob](shapes-11.md#transformjob) | no |  |  |
| `MonitoringSchedules` | list<[ModelDashboardMonitoringSchedule](shapes-12.md#modeldashboardmonitoringschedule)> | no |  | The monitoring schedules for a model. |
| `ModelCard` | [ModelDashboardModelCard](shapes-11.md#modeldashboardmodelcard) | no |  | The model card for a model. |

### ModelDashboardMonitoringSchedule

- Kind: structure
- A monitoring schedule for a model displayed in the Amazon SageMaker Model Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleArn` | string | no | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of a monitoring schedule. |
| `MonitoringScheduleName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring schedule. |
| `MonitoringScheduleStatus` | [ScheduleStatus](shapes-9.md#schedulestatus) | no |  | The status of the monitoring schedule. |
| `MonitoringType` | [MonitoringType](shapes-6.md#monitoringtype) | no |  | The monitor type of a model monitor. |
| `FailureReason` | string | no | length 0..1024 | If a monitoring job failed, provides the reason. |
| `CreationTime` | timestamp | no |  | A timestamp that indicates when the monitoring schedule was created. |
| `LastModifiedTime` | timestamp | no |  | A timestamp that indicates when the monitoring schedule was last updated. |
| `MonitoringScheduleConfig` | [MonitoringScheduleConfig](shapes-12.md#monitoringscheduleconfig) | no |  |  |
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The endpoint which is monitored. |
| `MonitoringAlertSummaries` | list<[MonitoringAlertSummary](shapes-6.md#monitoringalertsummary)> | no | length 1..100 | A JSON array where each element is a summary for a monitoring alert. |
| `LastMonitoringExecutionSummary` | [MonitoringExecutionSummary](shapes-6.md#monitoringexecutionsummary) | no |  |  |
| `BatchTransformInput` | [BatchTransformInput](shapes-7.md#batchtransforminput) | no |  |  |

### MonitoringJobDefinition

- Kind: structure
- Defines the monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineConfig` | [MonitoringBaselineConfig](shapes-6.md#monitoringbaselineconfig) | no |  | Baseline configuration used to validate that the data conforms to the specified constraints and statistics |
| `MonitoringInputs` | list<[MonitoringInput](shapes-7.md#monitoringinput)> | yes | length 1..1 | The array of inputs for the monitoring job. Currently we support monitoring an Amazon SageMaker AI Endpoint. |
| `MonitoringOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) | yes |  | The array of outputs from the monitoring job to be uploaded to Amazon S3. |
| `MonitoringResources` | [MonitoringResources](shapes-7.md#monitoringresources) | yes |  | Identifies the resources, ML compute instances, and ML storage volumes to deploy for a monitoring job. In distributed processing, you specify more than one instance. |
| `MonitoringAppSpecification` | [MonitoringAppSpecification](shapes-6.md#monitoringappspecification) | yes |  | Configures the monitoring job to run a specified Docker container image. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) | no |  | Specifies a time limit for how long the monitoring job is allowed to run. |
| `Environment` | map<string, string> | no | length 0..50 | Sets the environment variables in the Docker container. |
| `NetworkConfig` | [NetworkConfig](shapes-12.md#networkconfig) | no |  | Specifies networking options for an monitoring job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf. |

### MonitoringNetworkConfig

- Kind: structure
- The networking configuration for the monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableInterContainerTrafficEncryption` | boolean | no |  | Whether to encrypt all communications between the instances used for the monitoring jobs. Choose `True` to encrypt communications. Encryption provides greater security for distributed jobs, but the processing might take longer. |
| `EnableNetworkIsolation` | boolean | no |  | Whether to allow inbound and outbound network calls to and from the containers used for the monitoring job. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  |  |

### MonitoringSchedule

- Kind: structure
- A schedule for a model monitoring job. For information about model monitor, see [Amazon SageMaker Model Monitor](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleArn` | string | no | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the monitoring schedule. |
| `MonitoringScheduleName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring schedule. |
| `MonitoringScheduleStatus` | [ScheduleStatus](shapes-9.md#schedulestatus) | no |  | The status of the monitoring schedule. This can be one of the following values.<br>- `PENDING` - The schedule is pending being created.<br>- `FAILED` - The schedule failed.<br>- `SCHEDULED` - The schedule was successfully created.<br>- `STOPPED` - The schedule was stopped. |
| `MonitoringType` | [MonitoringType](shapes-6.md#monitoringtype) | no |  | The type of the monitoring job definition to schedule. |
| `FailureReason` | string | no | length 0..1024 | If the monitoring schedule failed, the reason it failed. |
| `CreationTime` | timestamp | no |  | The time that the monitoring schedule was created. |
| `LastModifiedTime` | timestamp | no |  | The last time the monitoring schedule was changed. |
| `MonitoringScheduleConfig` | [MonitoringScheduleConfig](shapes-12.md#monitoringscheduleconfig) | no |  |  |
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The endpoint that hosts the model being monitored. |
| `LastMonitoringExecutionSummary` | [MonitoringExecutionSummary](shapes-6.md#monitoringexecutionsummary) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of the tags associated with the monitoring schedlue. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |

### MonitoringScheduleConfig

- Kind: structure
- Configures the monitoring schedule and defines the monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleConfig` | [ScheduleConfig](shapes-9.md#scheduleconfig) | no |  | Configures the monitoring schedule. |
| `MonitoringJobDefinition` | [MonitoringJobDefinition](shapes-12.md#monitoringjobdefinition) | no |  | Defines the monitoring job. |
| `MonitoringJobDefinitionName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring job definition to schedule. |
| `MonitoringType` | [MonitoringType](shapes-6.md#monitoringtype) | no |  | The type of the monitoring job definition to schedule. |

### NcclMetricLevel

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |

### NcclMetrics

- Kind: structure
- The configuration for NVIDIA Collective Communications Library (NCCL) metrics, such as the duration and bus bandwidth of NCCL operations.<br>For NCCL metrics, the training container must have NCCL 2.28 or later and glibc 2.34 or later. The training code must not set `NCCL_PROFILER_PLUGIN`. SageMaker can't check these requirements before the training job starts. If the container doesn't meet them, the training job runs without NCCL metrics.<br>SageMaker rejects the configuration if the job's `Environment` sets any of the following variables, because only one NCCL profiler plugin can be active per process:<br>- `NCCL_PROFILER_PLUGIN`<br>- `NCCL_INSPECTOR_ENABLE`<br>- `NCCL_INSPECTOR_PROM_DUMP`<br>- `NCCL_INSPECTOR_DUMP_THREAD_INTERVAL_MICROSECONDS`<br>- `NCCL_INSPECTOR_DUMP_DIR`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricLevel` | [NcclMetricLevel](shapes-12.md#ncclmetriclevel) | yes |  | Whether to collect NCCL metrics. Valid values:<br>- `DISABLED`: Don't collect NCCL metrics.<br>- `ENABLED`: Collect NCCL metrics. |

### NetworkConfig

- Kind: structure
- Networking options for a job, such as network traffic encryption between containers, whether to allow inbound and outbound network calls to and from containers, and the VPC subnets and security groups to use for VPC-enabled jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableInterContainerTrafficEncryption` | boolean | no |  | Whether to encrypt all communications between distributed processing jobs. Choose `True` to encrypt communications. Encryption provides greater security for distributed processing jobs, but the processing might take longer. |
| `EnableNetworkIsolation` | boolean | no |  | Whether to allow inbound and outbound network calls to and from the containers used for the processing job. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  |  |

### NetworkMetricLevel

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |

### NetworkMetrics

- Kind: structure
- The configuration for Elastic Fabric Adapter (EFA) network metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricLevel` | [NetworkMetricLevel](shapes-12.md#networkmetriclevel) | yes |  | Whether to collect EFA network metrics. Valid values:<br>- `DISABLED`: Don't collect EFA network metrics.<br>- `ENABLED`: Collect EFA network metrics. |

### PartnerAppEventBridgeConfiguration

- Kind: structure
- Specifies the Amazon EventBridge event bus that a SageMaker Partner AI App publishes alert events to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusName` | string | yes | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | The name of an event bus in the same Amazon Web Services account and Region as the SageMaker Partner AI App. Specify the name, not the ARN. SageMaker doesn't check that the event bus exists, so create the event bus and allow the app's execution role to call `events:PutEvents` on it before you specify it. |

### ProcessingJob

- Kind: structure
- An Amazon SageMaker processing job that is used to analyze data and evaluate models. For more information, see [Process Data and Evaluate Models](https://docs.aws.amazon.com/sagemaker/latest/dg/processing-job.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessingInputs` | list<[ProcessingInput](shapes-8.md#processinginput)> | no | length 0..10 | List of input configurations for the processing job. |
| `ProcessingOutputConfig` | [ProcessingOutputConfig](shapes-8.md#processingoutputconfig) | no |  |  |
| `ProcessingJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the processing job. |
| `ProcessingResources` | [ProcessingResources](shapes-7.md#processingresources) | no |  |  |
| `StoppingCondition` | [ProcessingStoppingCondition](shapes-8.md#processingstoppingcondition) | no |  |  |
| `AppSpecification` | [AppSpecification](shapes-1.md#appspecification) | no |  |  |
| `Environment` | map<string, string> | no | length 0..100 | Sets the environment variables in the Docker container. |
| `NetworkConfig` | [NetworkConfig](shapes-12.md#networkconfig) | no |  |  |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the role used to create the processing job. |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) | no |  |  |
| `ProcessingJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The ARN of the processing job. |
| `ProcessingJobStatus` | [ProcessingJobStatus](shapes-7.md#processingjobstatus) | no |  | The status of the processing job. |
| `ExitMessage` | string | no | length 0..1024; pattern `^[\S\s]*$` | A string, up to one KB in size, that contains metadata from the processing container when the processing job exits. |
| `FailureReason` | string | no | length 0..1024 | A string, up to one KB in size, that contains the reason a processing job failed, if it failed. |
| `ProcessingEndTime` | timestamp | no |  | The time that the processing job ended. |
| `ProcessingStartTime` | timestamp | no |  | The time that the processing job started. |
| `LastModifiedTime` | timestamp | no |  | The time the processing job was last modified. |
| `CreationTime` | timestamp | no |  | The time the processing job was created. |
| `MonitoringScheduleArn` | string | no | length 0..256; pattern `.*` | The ARN of a monitoring schedule for an endpoint associated with this processing job. |
| `AutoMLJobArn` | string | no | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The Amazon Resource Name (ARN) of the AutoML job associated with this processing job. |
| `TrainingJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The ARN of the training job associated with this processing job. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-whatURL) in the Amazon Web Services Billing and Cost Management User Guide. |

### ResourceAssociation

- Kind: structure
- The association of a training plan with a target resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetResource` | [SageMakerResourceName](shapes-9.md#sagemakerresourcename) | yes |  | The target resource that the training plan is associated with. |
| `Status` | [ResourceAssociationStatus](shapes-12.md#resourceassociationstatus) | yes |  | The status of the association:<br>- `Pending`: SageMaker is associating the plan with the target resource. This can take several minutes.<br>- `Active`: The target resource can use the plan's capacity.<br>- `Failed`: The association didn't complete. You can try again.<br>- `Deleting`: SageMaker is removing the target resource from the plan. |

### ResourceAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Failed` |  |
| `Deleting` |  |

### SearchRecord

- Kind: structure
- A single resource returned as part of the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJob` | [TrainingJob](shapes-12.md#trainingjob) | no |  | The properties of a training job. |
| `Experiment` | [Experiment](shapes-11.md#experiment) | no |  | The properties of an experiment. |
| `Trial` | [Trial](shapes-11.md#trial) | no |  | The properties of a trial. |
| `TrialComponent` | [TrialComponent](shapes-12.md#trialcomponent) | no |  | The properties of a trial component. |
| `Endpoint` | [Endpoint](shapes-12.md#endpoint) | no |  |  |
| `ModelPackage` | [ModelPackage](shapes-11.md#modelpackage) | no |  |  |
| `ModelPackageGroup` | [ModelPackageGroup](shapes-11.md#modelpackagegroup) | no |  |  |
| `Pipeline` | [Pipeline](shapes-11.md#pipeline) | no |  |  |
| `PipelineExecution` | [PipelineExecution](shapes-11.md#pipelineexecution) | no |  |  |
| `PipelineVersion` | [PipelineVersion](shapes-11.md#pipelineversion) | no |  | The version of the pipeline. |
| `FeatureGroup` | [FeatureGroup](shapes-11.md#featuregroup) | no |  |  |
| `FeatureMetadata` | [FeatureMetadata](shapes-4.md#featuremetadata) | no |  | The feature metadata used to search through the features. |
| `Project` | [Project](shapes-11.md#project) | no |  | The properties of a project. |
| `HyperParameterTuningJob` | [HyperParameterTuningJobSearchEntity](shapes-12.md#hyperparametertuningjobsearchentity) | no |  | The properties of a hyperparameter tuning job. |
| `ModelCard` | [ModelCard](shapes-11.md#modelcard) | no |  | An Amazon SageMaker Model Card that documents details about a machine learning model. |
| `Model` | [ModelDashboardModel](shapes-12.md#modeldashboardmodel) | no |  |  |
| `Job` | [Job](shapes-10.md#job) | no |  | The properties of a job. |
| `HubContent` | [HubContent](shapes-11.md#hubcontent) | no |  | The properties of a hub content resource. |

### SpaceFeature

- Kind: enum

| Value | Description |
|---|---|
| `RemoteAccess` |  |
| `QuickStartTemplates` |  |
| `SharedSpaceCreation` |  |

### TrainingJob

- Kind: structure
- Contains information about a training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training job. |
| `TrainingJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training job. |
| `TuningJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:hyper-parameter-tuning-job/` | The Amazon Resource Name (ARN) of the associated hyperparameter tuning job if the training job was launched by a hyperparameter tuning job. |
| `LabelingJobArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:labeling-job/` | The Amazon Resource Name (ARN) of the labeling job. |
| `AutoMLJobArn` | string | no | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The Amazon Resource Name (ARN) of the job. |
| `ModelArtifacts` | [ModelArtifacts](shapes-6.md#modelartifacts) | no |  | Information about the Amazon S3 location that is configured for storing model artifacts. |
| `TrainingJobStatus` | [TrainingJobStatus](shapes-10.md#trainingjobstatus) | no |  | The status of the training job.<br>Training job statuses are:<br>- `InProgress` - The training is in progress.<br>- `Completed` - The training job has completed.<br>- `Failed` - The training job has failed. To see the reason for the failure, see the `FailureReason` field in the response to a `DescribeTrainingJobResponse` call.<br>- `Stopping` - The training job is stopping.<br>- `Stopped` - The training job has stopped.<br>For more detailed information, see `SecondaryStatus`. |
| `SecondaryStatus` | [SecondaryStatus](shapes-9.md#secondarystatus) | no |  | Provides detailed information about the state of the training job. For detailed information about the secondary status of the training job, see `StatusMessage` under [SecondaryStatusTransition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_SecondaryStatusTransition.html).<br>SageMaker provides primary statuses and secondary statuses that apply to each of them:<br>InProgress<br>- `Starting` - Starting the training job.<br>- `Downloading` - An optional stage for algorithms that support `File` training input mode. It indicates that data is being downloaded to the ML storage volumes.<br>- `Training` - Training is in progress.<br>- `Uploading` - Training is complete and the model artifacts are being uploaded to the S3 location.<br>Completed<br>- `Completed` - The training job has completed.<br>Failed<br>- `Failed` - The training job has failed. The reason for the failure is returned in the `FailureReason` field of `DescribeTrainingJobResponse`.<br>Stopped<br>- `MaxRuntimeExceeded` - The job stopped because it exceeded the maximum allowed runtime.<br>- `Stopped` - The training job has stopped.<br>Stopping<br>- `Stopping` - Stopping the training job.<br>Important:<br>Valid values for `SecondaryStatus` are subject to change.<br>We no longer support the following secondary statuses:<br>- `LaunchingMLInstances`<br>- `PreparingTrainingStack`<br>- `DownloadingTrainingImage` |
| `FailureReason` | string | no | length 0..1024 | If the training job failed, the reason it failed. |
| `HyperParameters` | map<string, string> | no | length 0..100 | Algorithm-specific parameters. |
| `AlgorithmSpecification` | [AlgorithmSpecification](shapes-10.md#algorithmspecification) | no |  | Information about the algorithm used for training, and algorithm metadata. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Web Services Identity and Access Management (IAM) role configured for the training job. |
| `InputDataConfig` | list<[Channel](shapes-10.md#channel)> | no | length 1..20 | An array of `Channel` objects that describes each data input channel.<br>Your input must be in the same Amazon Web Services region as your training job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-7.md#outputdataconfig) | no |  | The S3 path where model artifacts that you configured when creating the job are stored. SageMaker creates subfolders for model artifacts. |
| `ResourceConfig` | [ResourceConfig](shapes-10.md#resourceconfig) | no |  | Resources, including ML compute instances and ML storage volumes, that are configured for model training. |
| `WarmPoolStatus` | [WarmPoolStatus](shapes-12.md#warmpoolstatus) | no |  | The status of the warm pool associated with the training job. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | A [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that this training job has access to. For more information, see [Protect Training Jobs by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/train-vpc.html). |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) | no |  | Specifies a limit to how long a model training job can run. It also specifies how long a managed Spot training job has to complete. When the job reaches the time limit, SageMaker ends the training job. Use this API to cap model training costs.<br>To stop a job, SageMaker sends the algorithm the `SIGTERM` signal, which delays job termination for 120 seconds. Algorithms can use this 120-second window to save the model artifacts, so the results of training are not lost. |
| `CreationTime` | timestamp | no |  | A timestamp that indicates when the training job was created. |
| `TrainingStartTime` | timestamp | no |  | Indicates the time when the training job starts on training instances. You are billed for the time interval between this time and the value of `TrainingEndTime`. The start time in CloudWatch Logs might be later than this time. The difference is due to the time it takes to download the training data and to the size of the training container. |
| `TrainingEndTime` | timestamp | no |  | Indicates the time when the training job ends on training instances. You are billed for the time interval between the value of `TrainingStartTime` and this time. For successful jobs and stopped jobs, this is the time after model artifacts are uploaded. For failed jobs, this is the time when SageMaker detects a job failure. |
| `LastModifiedTime` | timestamp | no |  | A timestamp that indicates when the status of the training job was last modified. |
| `SecondaryStatusTransitions` | list<[SecondaryStatusTransition](shapes-9.md#secondarystatustransition)> | no |  | A history of all of the secondary statuses that the training job has transitioned through. |
| `FinalMetricDataList` | list<[MetricData](shapes-5.md#metricdata)> | no | length 0..40 | A list of final metric values that are set when the training job completes. Used only if the training job was configured to use metrics. |
| `EnableNetworkIsolation` | boolean | no |  | If the `TrainingJob` was created with network isolation, the value is set to `true`. If network isolation is enabled, nodes can't communicate beyond the VPC they run in. |
| `EnableInterContainerTrafficEncryption` | boolean | no |  | To encrypt all communications between ML compute instances in distributed training, choose `True`. Encryption provides greater security for distributed training, but training might take longer. How long it takes depends on the amount of communication between compute instances, especially if you use a deep learning algorithm in distributed training. |
| `EnableManagedSpotTraining` | boolean | no |  | When true, enables managed spot training using Amazon EC2 Spot instances to run training jobs instead of on-demand instances. For more information, see [Managed Spot Training](https://docs.aws.amazon.com/sagemaker/latest/dg/model-managed-spot-training.html). |
| `CheckpointConfig` | [CheckpointConfig](shapes-2.md#checkpointconfig) | no |  |  |
| `TrainingTimeInSeconds` | integer | no | range 1.. | The training time in seconds. |
| `BillableTimeInSeconds` | integer | no | range 1.. | The billable time in seconds. |
| `DebugHookConfig` | [DebugHookConfig](shapes-3.md#debughookconfig) | no |  |  |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) | no |  |  |
| `DebugRuleConfigurations` | list<[DebugRuleConfiguration](shapes-7.md#debugruleconfiguration)> | no | length 0..20 | Information about the debug rule configuration. |
| `TensorBoardOutputConfig` | [TensorBoardOutputConfig](shapes-10.md#tensorboardoutputconfig) | no |  |  |
| `DebugRuleEvaluationStatuses` | list<[DebugRuleEvaluationStatus](shapes-9.md#debugruleevaluationstatus)> | no | length 0..20 | Information about the evaluation status of the rules for the training job. |
| `OutputModelPackageArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The output model package Amazon Resource Name (ARN) that contains model weights or checkpoint. |
| `ModelPackageConfig` | [ModelPackageConfig](shapes-6.md#modelpackageconfig) | no |  | The model package configuration. |
| `ProfilerConfig` | [ProfilerConfig](shapes-8.md#profilerconfig) | no |  |  |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the Docker container. |
| `RetryStrategy` | [RetryStrategy](shapes-9.md#retrystrategy) | no |  | The number of times to retry the job when the job fails due to an `InternalServerError`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

### TrainingJobSummary

- Kind: structure
- Provides summary information about a training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training job that you want a summary for. |
| `TrainingJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training job. |
| `CreationTime` | timestamp | yes |  | A timestamp that shows when the training job was created. |
| `TrainingEndTime` | timestamp | no |  | A timestamp that shows when the training job ended. This field is set only if the training job has one of the terminal statuses (`Completed`, `Failed`, or `Stopped`). |
| `LastModifiedTime` | timestamp | no |  | Timestamp when the training job was last modified. |
| `TrainingJobStatus` | [TrainingJobStatus](shapes-10.md#trainingjobstatus) | yes |  | The status of the training job. |
| `SecondaryStatus` | [SecondaryStatus](shapes-9.md#secondarystatus) | no |  | The secondary status of the training job. |
| `WarmPoolStatus` | [WarmPoolStatus](shapes-12.md#warmpoolstatus) | no |  | The status of the warm pool associated with the training job. |
| `TrainingPlanArn` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan associated with this training job.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |

### TrainingSessionDetail

- Kind: structure
- Contains detailed information about a training session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingSessionArn` | string | yes | length 0..256; pattern `^arn:(aws[a-z\-]*):sagemaker:[a-z0-9\-]+:[0-9]{12}:training-session/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training session. |
| `TrainingSessionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training session. |
| `TrainingSessionStatus` | [TrainingSessionStatus](shapes-11.md#trainingsessionstatus) | yes |  | The current status of the training session. |
| `ModelPackageGroupArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package group where checkpoints are published. |
| `CreationTime` | timestamp | yes |  | The date and time that the training session was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the training session was last modified. |
| `EndTime` | timestamp | no |  | The date and time that the training session ended. |
| `ErrorDetails` | string | no | length 0..1024 | If the training session failed or is blocked, detailed error information. |
| `LastReceivedSequenceNumber` | integer | no |  | The sequence number of the last training operation received by the session. |
| `BillableTokenUsage` | [BillableTokenUsage](shapes-2.md#billabletokenusage) | no |  | The billable token usage for the training session. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | The Virtual Private Cloud (VPC) configuration for the training session. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role associated with the training session. |
| `LoraConfig` | [LoraConfig](shapes-5.md#loraconfig) | no |  | The Low-Rank Adaptation (LoRA) configuration for the training session. |
| `ModelConfig` | [TrainingSessionModelConfig](shapes-10.md#trainingsessionmodelconfig) | no |  | The configuration for the base model. |
| `OutputConfig` | [TrainingSessionOutputConfig](shapes-11.md#trainingsessionoutputconfig) | no |  | The output configuration for the training session. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The tags associated with the training session. |

### TrialComponent

- Kind: structure
- The properties of a trial component as returned by the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial component. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component as displayed. If `DisplayName` isn't specified, `TrialComponentName` is displayed. |
| `TrialComponentArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |
| `Source` | [TrialComponentSource](shapes-11.md#trialcomponentsource) | no |  | The Amazon Resource Name (ARN) and job type of the source of the component. |
| `Status` | [TrialComponentStatus](shapes-11.md#trialcomponentstatus) | no |  |  |
| `StartTime` | timestamp | no |  | When the component started. |
| `EndTime` | timestamp | no |  | When the component ended. |
| `CreationTime` | timestamp | no |  | When the component was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Who created the trial component. |
| `LastModifiedTime` | timestamp | no |  | When the component was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `Parameters` | map<string, [TrialComponentParameterValue](shapes-11.md#trialcomponentparametervalue)> | no | length 0..300 | The hyperparameters of the component. |
| `InputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | no | length 0..60 | The input artifacts of the component. |
| `OutputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | no | length 0..60 | The output artifacts of the component. |
| `Metrics` | list<[TrialComponentMetricSummary](shapes-11.md#trialcomponentmetricsummary)> | no |  | The metrics for the component. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  |  |
| `SourceDetail` | [TrialComponentSourceDetail](shapes-12.md#trialcomponentsourcedetail) | no |  | Details of the source of the component. |
| `LineageGroupArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group resource. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The list of tags that are associated with the component. You can use [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search on the tags. |
| `Parents` | list<[Parent](shapes-7.md#parent)> | no |  | An array of the parents of the component. A parent is a trial the component is associated with and the experiment the trial is part of. A component might not have any parents. |
| `RunName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment run. |

### TrialComponentSourceDetail

- Kind: structure
- Detailed information about the source of a trial component. Either `ProcessingJob` or `TrainingJob` is returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:` | The Amazon Resource Name (ARN) of the source. |
| `TrainingJob` | [TrainingJob](shapes-12.md#trainingjob) | no |  | Information about a training job that's the source of a trial component. |
| `ProcessingJob` | [ProcessingJob](shapes-12.md#processingjob) | no |  | Information about a processing job that's the source of a trial component. |
| `TransformJob` | [TransformJob](shapes-11.md#transformjob) | no |  | Information about a transform job that's the source of a trial component. |

### UserSettings

- Kind: structure
- A collection of settings that apply to users in a domain. These settings are specified when the `CreateUserProfile` API is called, and as `DefaultUserSettings` when the `CreateDomain` API is called.<br>`SecurityGroups` is aggregated when specified in both calls. For all other settings in `UserSettings`, the values specified in `CreateUserProfile` take precedence over those specified in `CreateDomain`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The execution role for the user.<br>SageMaker applies this setting only to private spaces that the user creates in the domain. SageMaker doesn't apply this setting to shared spaces. |
| `SecurityGroups` | list<string> | no | length 0..5 | The security groups for the Amazon Virtual Private Cloud (VPC) that the domain uses for communication.<br>Optional when the `CreateDomain.AppNetworkAccessType` parameter is set to `PublicInternetOnly`.<br>Required when the `CreateDomain.AppNetworkAccessType` parameter is set to `VpcOnly`, unless specified as part of the `DefaultUserSettings` for the domain.<br>Amazon SageMaker AI adds a security group to allow NFS traffic from Amazon SageMaker AI Studio. Therefore, the number of security groups that you can specify is one less than the maximum number shown.<br>SageMaker applies these settings only to private spaces that the user creates in the domain. SageMaker doesn't apply these settings to shared spaces. |
| `SharingSettings` | [SharingSettings](shapes-9.md#sharingsettings) | no |  | Specifies options for sharing Amazon SageMaker AI Studio notebooks. |
| `JupyterServerAppSettings` | [JupyterServerAppSettings](shapes-9.md#jupyterserverappsettings) | no |  | The Jupyter server's app settings. |
| `KernelGatewayAppSettings` | [KernelGatewayAppSettings](shapes-9.md#kernelgatewayappsettings) | no |  | The kernel gateway app settings. |
| `TensorBoardAppSettings` | [TensorBoardAppSettings](shapes-10.md#tensorboardappsettings) | no |  | The TensorBoard app settings. |
| `RStudioServerProAppSettings` | [RStudioServerProAppSettings](shapes-8.md#rstudioserverproappsettings) | no |  | A collection of settings that configure user interaction with the `RStudioServerPro` app. |
| `RSessionAppSettings` | [RSessionAppSettings](shapes-9.md#rsessionappsettings) | no |  | A collection of settings that configure the `RSessionGateway` app. |
| `CanvasAppSettings` | [CanvasAppSettings](shapes-12.md#canvasappsettings) | no |  | The Canvas app settings.<br>SageMaker applies these settings only to private spaces that SageMaker creates for the Canvas app. |
| `CodeEditorAppSettings` | [CodeEditorAppSettings](shapes-8.md#codeeditorappsettings) | no |  | The Code Editor application settings.<br>SageMaker applies these settings only to private spaces that the user creates in the domain. SageMaker doesn't apply these settings to shared spaces. |
| `JupyterLabAppSettings` | [JupyterLabAppSettings](shapes-9.md#jupyterlabappsettings) | no |  | The settings for the JupyterLab application.<br>SageMaker applies these settings only to private spaces that the user creates in the domain. SageMaker doesn't apply these settings to shared spaces. |
| `SpaceStorageSettings` | [DefaultSpaceStorageSettings](shapes-3.md#defaultspacestoragesettings) | no |  | The storage settings for a space.<br>SageMaker applies these settings only to private spaces that the user creates in the domain. SageMaker doesn't apply these settings to shared spaces. |
| `DefaultLandingUri` | string | no | length 0..1023 | The default experience that the user is directed to when accessing the domain. The supported values are:<br>- `studio::`: Indicates that Studio is the default experience. This value can only be passed if `StudioWebPortal` is set to `ENABLED`.<br>- `app:JupyterServer:`: Indicates that Studio Classic is the default experience. |
| `StudioWebPortal` | [StudioWebPortal](shapes-10.md#studiowebportal) | no |  | Whether the user can access Studio. If this value is set to `DISABLED`, the user cannot access Studio, even if that is the default experience for the domain. |
| `CustomPosixUserConfig` | [CustomPosixUserConfig](shapes-3.md#customposixuserconfig) | no |  | Details about the POSIX identity that is used for file system operations.<br>SageMaker applies these settings only to private spaces that the user creates in the domain. SageMaker doesn't apply these settings to shared spaces. |
| `CustomFileSystemConfigs` | list<[CustomFileSystemConfig](shapes-9.md#customfilesystemconfig)> | no | length 0..10 | The settings for assigning a custom file system to a user profile. Permitted users can access this file system in Amazon SageMaker AI Studio.<br>SageMaker applies these settings only to private spaces that the user creates in the domain. SageMaker doesn't apply these settings to shared spaces. |
| `StudioWebPortalSettings` | [StudioWebPortalSettings](shapes-10.md#studiowebportalsettings) | no |  | Studio settings. If these settings are applied on a user level, they take priority over the settings applied on a domain level. |
| `AutoMountHomeEFS` | [AutoMountHomeEFS](shapes-2.md#automounthomeefs) | no |  | Indicates whether auto-mounting of an EFS volume is supported for the user profile. The `DefaultAsDomain` value is only supported for user profiles. Do not use the `DefaultAsDomain` value when setting this parameter for a domain.<br>SageMaker applies this setting only to private spaces that the user creates in the domain. SageMaker doesn't apply this setting to shared spaces. |

### VpcConfig

- Kind: structure
- Specifies an Amazon Virtual Private Cloud (VPC) that your SageMaker jobs, hosted models, and compute resources have access to. You can control access to and from your resources by configuring a VPC. For more information, see [Give SageMaker Access to Resources in your Amazon VPC](https://docs.aws.amazon.com/sagemaker/latest/dg/infrastructure-give-access.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The VPC security group IDs, in the form `sg-xxxxxxxx`. Specify the security groups for the VPC that is specified in the `Subnets` field. |
| `Subnets` | list<string> | yes | length 1..16 | The ID of the subnets in the VPC to which you want to connect your training job or model. For information about the availability of specific instance types, see [Supported Instance Types and Availability Zones](https://docs.aws.amazon.com/sagemaker/latest/dg/instance-types-az.html). |

### WarmPoolResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `Available` |  |
| `Terminated` |  |
| `Reused` |  |
| `InUse` |  |

### WarmPoolStatus

- Kind: structure
- Status and billing information about the warm pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WarmPoolResourceStatus](shapes-12.md#warmpoolresourcestatus) | yes |  | The status of the warm pool.<br>- `InUse`: The warm pool is in use for the training job.<br>- `Available`: The warm pool is available to reuse for a matching training job.<br>- `Reused`: The warm pool moved to a matching training job for reuse.<br>- `Terminated`: The warm pool is no longer available. Warm pools are unavailable if they are terminated by a user, terminated for a patch update, or terminated for exceeding the specified `KeepAlivePeriodInSeconds`. |
| `ResourceRetainedBillableTimeInSeconds` | integer | no | range 0.. | The billable time in seconds used by the warm pool. Billable time refers to the absolute wall-clock time.<br>Multiply `ResourceRetainedBillableTimeInSeconds` by the number of instances (`InstanceCount`) in your training cluster to get the total compute time SageMaker bills you if you run warm pool training. The formula is as follows: `ResourceRetainedBillableTimeInSeconds * InstanceCount`. |
| `ReusedByJob` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the matching training job that reused the warm pool. |

### WorkerAccessConfiguration

- Kind: structure
- Use this optional parameter to constrain access to an Amazon S3 resource based on the IP address using supported IAM global condition keys. The Amazon S3 resource is accessed in the worker portal using a Amazon S3 presigned URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Presign` | [S3Presign](shapes-9.md#s3presign) | no |  | Defines any Amazon S3 resource constraints. |

### Workforce

- Kind: structure
- A single private workforce, which is automatically created when you create your first private work team. You can create one private work force in each Amazon Web Services Region. By default, any workforce-related API operation used in a specific region will apply to the workforce created in that region. To learn how to create a private workforce, see [Create a Private Workforce](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-workforce-create-private.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkforceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]){0,62}$` | The name of the private workforce. |
| `WorkforceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workforce/` | The Amazon Resource Name (ARN) of the private workforce. |
| `LastUpdatedDate` | timestamp | no |  | The most recent date that [UpdateWorkforce](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateWorkforce.html) was used to successfully add one or more IP address ranges ([CIDRs](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html)) to a private workforce's allow list. |
| `SourceIpConfig` | [SourceIpConfig](shapes-9.md#sourceipconfig) | no |  | A list of one to ten IP address ranges ([CIDRs](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html)) to be added to the workforce allow list. By default, a workforce isn't restricted to specific IP addresses. |
| `SubDomain` | string | no |  | The subdomain for your OIDC Identity Provider. |
| `CognitoConfig` | [CognitoConfig](shapes-3.md#cognitoconfig) | no |  | The configuration of an Amazon Cognito workforce. A single Cognito workforce is created using and corresponds to a single [Amazon Cognito user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html). |
| `OidcConfig` | [OidcConfigForResponse](shapes-7.md#oidcconfigforresponse) | no |  | The configuration of an OIDC Identity Provider (IdP) private workforce. |
| `CreateDate` | timestamp | no |  | The date that the workforce is created. |
| `WorkforceVpcConfig` | [WorkforceVpcConfigResponse](shapes-12.md#workforcevpcconfigresponse) | no |  | The configuration of a VPC workforce. |
| `Status` | [WorkforceStatus](shapes-12.md#workforcestatus) | no |  | The status of your workforce. |
| `FailureReason` | string | no | length 1..1024; pattern `^.+$` | The reason your workforce failed. |
| `IpAddressType` | [WorkforceIpAddressType](shapes-12.md#workforceipaddresstype) | no |  | The IP address type you specify - either `IPv4` only or `dualstack` (`IPv4` and `IPv6`) - to support your labeling workforce. |

### WorkforceIpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |

### WorkforceStatus

- Kind: enum

| Value | Description |
|---|---|
| `Initializing` |  |
| `Updating` |  |
| `Deleting` |  |
| `Failed` |  |
| `Active` |  |

### WorkforceVpcConfigRequest

- Kind: structure
- The VPC object you use to create or update a workforce.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no | length 0..32; pattern `^vpc-[0-9a-z]*$` | The ID of the VPC that the workforce uses for communication. |
| `SecurityGroupIds` | list<string> | no | length 1..5 | The VPC security group IDs, in the form `sg-xxxxxxxx`. The security groups must be for the same VPC as specified in the subnet. |
| `Subnets` | list<string> | no | length 1..16 | The ID of the subnets in the VPC that you want to connect. |

### WorkforceVpcConfigResponse

- Kind: structure
- A VpcConfig object that specifies the VPC that you want your workforce to connect to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes | length 0..32; pattern `^vpc-[0-9a-z]*$` | The ID of the VPC that the workforce uses for communication. |
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The VPC security group IDs, in the form sg-xxxxxxxx. The security groups must be for the same VPC as specified in the subnet. |
| `Subnets` | list<string> | yes | length 1..16 | The ID of the subnets in the VPC that you want to connect. |
| `VpcEndpointId` | string | no | length 1..255; pattern `^vpce-[0-9a-z]*$` | The IDs for the VPC service endpoints of your VPC workforce when it is created and updated. |

### WorkloadSpec

- Kind: union
- The workload specification for benchmark tool configuration. Provide an inline YAML or JSON string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Inline` | string | no |  | An inline YAML or JSON string that defines benchmark parameters. |

### WorkspaceSettings

- Kind: structure
- The workspace settings for the SageMaker Canvas application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ArtifactPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 bucket used to store artifacts generated by Canvas. Updating the Amazon S3 location impacts existing configuration settings, and Canvas users no longer have access to their artifacts. Canvas users must log out and log back in to apply the new location. |
| `S3KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (KMS) encryption key ID that is used to encrypt artifacts generated by Canvas in the Amazon S3 bucket. |

### Workteam

- Kind: structure
- Provides details about a labeling work team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the work team. |
| `MemberDefinitions` | list<[MemberDefinition](shapes-7.md#memberdefinition)> | yes | length 1..10 | A list of `MemberDefinition` objects that contains objects that identify the workers that make up the work team.<br>Workforces can be created using Amazon Cognito or your own OIDC Identity Provider (IdP). For private workforces created using Amazon Cognito use `CognitoMemberDefinition`. For workforces created using your own OIDC identity provider (IdP) use `OidcMemberDefinition`. |
| `WorkteamArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | The Amazon Resource Name (ARN) that identifies the work team. |
| `WorkforceArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workforce/` | The Amazon Resource Name (ARN) of the workforce. |
| `ProductListingIds` | list<string> | no |  | The Amazon Marketplace identifier for a vendor's work team. |
| `Description` | string | yes | length 1..200; pattern `^.+$` | A description of the work team. |
| `SubDomain` | string | no |  | The URI of the labeling job's user interface. Workers open this URI to start labeling your data objects. |
| `CreateDate` | timestamp | no |  | The date and time that the work team was created (timestamp). |
| `LastUpdatedDate` | timestamp | no |  | The date and time that the work team was last updated (timestamp). |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-7.md#notificationconfiguration) | no |  | Configures SNS notifications of available or expiring work items for work teams. |
| `WorkerAccessConfiguration` | [WorkerAccessConfiguration](shapes-12.md#workeraccessconfiguration) | no |  | Describes any access constraints that have been defined for Amazon S3 resources. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
