---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 1/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L358-L368 (shape `AICapacityReservationPreference`, lines 358-368 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#AICapacityReservationPreference": {
      "type": "enum",
      "members": {
        "CAPACITY_RESERVATIONS_ONLY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "capacity-reservations-only"
          }
        }
      }
    },
```

## Options / Props

### AIAdapterModelPackageEntry

- Kind: structure
- A LoRA adapter entry identified by a model package ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A unique identifier for the adapter. This ID is used as the inference component name when the adapter is deployed. The ID must start and end with an alphanumeric character, can contain hyphens between alphanumeric characters, and can be up to 63 characters long. |
| `ModelPackageArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package that contains the LoRA adapter artifacts. |

### AIAdapterS3Entry

- Kind: structure
- A LoRA adapter entry identified by an Amazon S3 URI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A unique identifier for the adapter. This ID is used as the inference component name when the adapter is deployed. The ID must start and end with an alphanumeric character, can contain hyphens between alphanumeric characters, and can be up to 63 characters long. |
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the directory that contains the LoRA adapter artifacts in PEFT format. |

### AIAdapterSource

- Kind: union
- The source of LoRA adapters for an AI recommendation job. This is a union type — specify exactly one of the members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageArns` | list<[AIAdapterModelPackageEntry](shapes-1.md#aiadaptermodelpackageentry)> | no | length 1..10 | A list of LoRA adapters identified by their model package ARNs. Use this when your adapters were produced by a SageMaker AI fine-tuning workflow that registers model packages. |
| `S3Uris` | list<[AIAdapterS3Entry](shapes-1.md#aiadapters3entry)> | no | length 1..10 | A list of LoRA adapters identified by their Amazon S3 URIs. Use this when your adapters are stored as raw artifacts in Amazon S3. |

### AIBenchmarkEndpoint

- Kind: structure
- The SageMaker endpoint configuration for benchmarking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the SageMaker endpoint to benchmark. |
| `TargetContainerHostname` | string | no |  | The hostname of the specific container to target within a multi-container endpoint. |
| `InferenceComponents` | list<[AIBenchmarkInferenceComponent](shapes-1.md#aibenchmarkinferencecomponent)> | no |  | The list of inference components to benchmark on the endpoint. |

### AIBenchmarkInferenceComponent

- Kind: structure
- An inference component to benchmark.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the inference component. |

### AIBenchmarkJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### AIBenchmarkJobSummary

- Kind: structure
- Summary information about an AI benchmark job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIBenchmarkJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the benchmark job. |
| `AIBenchmarkJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-benchmark-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the benchmark job. |
| `AIBenchmarkJobStatus` | [AIBenchmarkJobStatus](shapes-1.md#aibenchmarkjobstatus) | yes |  | The status of the benchmark job. |
| `CreationTime` | timestamp | yes |  | A timestamp that indicates when the benchmark job was created. |
| `EndTime` | timestamp | no |  | A timestamp that indicates when the benchmark job completed. |
| `AIWorkloadConfigName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI workload configuration used by the benchmark job. |

### AIBenchmarkOutputConfig

- Kind: structure
- The output configuration for an AI benchmark job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputLocation` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI where benchmark results are stored. |
| `MlflowConfig` | [AIMlflowConfig](shapes-1.md#aimlflowconfig) | no |  | The MLflow tracking configuration for the job. If you don't specify this parameter, MLflow tracking is disabled. |

### AIBenchmarkOutputResult

- Kind: structure
- The output result of an AI benchmark job, including the Amazon S3 location and CloudWatch log information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputLocation` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI where benchmark results are stored. |
| `CloudWatchLogs` | list<[AICloudWatchLogs](shapes-1.md#aicloudwatchlogs)> | no |  | The CloudWatch log information for the benchmark job. |
| `MlflowConfig` | [AIMlflowConfig](shapes-1.md#aimlflowconfig) | no |  | The MLflow tracking configuration for the job. |

### AIBenchmarkTarget

- Kind: union
- The target for an AI benchmark job. This is a union type — specify one of the members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | [AIBenchmarkEndpoint](shapes-1.md#aibenchmarkendpoint) | no |  | The SageMaker endpoint to benchmark. |

### AICapacityReservationConfig

- Kind: structure
- The capacity reservation configuration for an AI recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | [AICapacityReservationPreference](shapes-1.md#aicapacityreservationpreference) | no |  | The capacity reservation preference. The only valid value is `capacity-reservations-only`. |
| `MlReservationArns` | list<string> | no |  | The list of ML reservation ARNs to use. |

### AICapacityReservationPreference

- Kind: enum

| Value | Description |
|---|---|
| `capacity-reservations-only` |  |

### AICloudWatchLogs

- Kind: structure
- CloudWatch log information for an AI benchmark or recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the CloudWatch log group. |
| `LogStreamName` | string | no |  | The name of the CloudWatch log stream. |

### AIDatasetConfig

- Kind: union
- The dataset configuration for an AI workload. This is a union type — specify one of the members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | list<[AIWorkloadInputDataConfig](shapes-1.md#aiworkloadinputdataconfig)> | no |  | An array of input data channel configurations for the workload. |

### AIMlflowConfig

- Kind: structure
- The MLflow tracking configuration for logging metrics and parameters to a SageMaker managed MLflow tracking server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlflowResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-(app\|tracking-server)/.*$` | The Amazon Resource Name (ARN) of the SageMaker managed MLflow resource. |
| `MlflowExperimentName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\-_./]+$` | The MLflow experiment name used for tracking. |
| `MlflowRunName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\-_./]+$` | The MLflow run name used for tracking. |

### AIModelSource

- Kind: union
- The source of the model for an AI recommendation job. This is a union type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [AIModelSourceS3](shapes-1.md#aimodelsources3) | no |  | The Amazon S3 location of the model artifacts. |

### AIModelSourceS3

- Kind: structure
- The Amazon S3 model source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the model artifacts. |

### AIRecommendation

- Kind: structure
- An optimization recommendation generated by an AI recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationDescription` | string | no |  | A description of the recommendation. When an `AcceleratorLimits` cap keeps the deployment from carrying the workload's concurrency, it names the accelerator devices the instance type needs and the cap. Such a deployment carries less than the workload needs. On a job with a numeric performance target, its `concurrency` target evaluation is `NOT_MET` and the service doesn't publish it. On a job without one, the service returns and publishes it like the other recommendations. On a job with a numeric performance target that names its instance types, the first recommendation's description also says, for each named instance type with no recommendation, what happened to it. For example, the instance type was benchmarked and its best values were further from the target, no capacity was available, or the model doesn't fit on it. |
| `OptimizationDetails` | list<[AIRecommendationOptimizationDetail](shapes-1.md#airecommendationoptimizationdetail)> | no |  | The optimization techniques applied in this recommendation. |
| `ModelDetails` | [AIRecommendationModelDetails](shapes-1.md#airecommendationmodeldetails) | no |  | Details about the model package associated with this recommendation. |
| `DeploymentConfiguration` | [AIRecommendationDeploymentConfiguration](shapes-1.md#airecommendationdeploymentconfiguration) | no |  | The deployment configuration for this recommendation, including the container image, instance type, instance count, and environment variables. |
| `AIBenchmarkJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-benchmark-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the benchmark job associated with this recommendation. |
| `ExpectedPerformance` | list<[AIRecommendationPerformanceMetric](shapes-1.md#airecommendationperformancemetric)> | no |  | The expected performance metrics for this recommendation, measured on one model copy at the load for each copy in its `ClientSideConcurrency` entry. Rates are for each copy. The deployment's rates at full capacity are these values times `InstanceCount` times `CopyCountPerInstance`, a projection. A deployment of several copies holds the measured latency when it routes requests as `DeploymentConfiguration` `RoutingConfig` says. |
| `AdapterDetails` | [AIRecommendationAdapterDetails](shapes-1.md#airecommendationadapterdetails) | no |  | The LoRA adapter details for this recommendation. This field contains both the model package ARNs and Amazon S3 URIs for each adapter, regardless of which form was originally supplied. This field is absent when the job was created without LoRA adapters. |
| `TargetEvaluations` | list<[AIRecommendationTargetEvaluation](shapes-12.md#airecommendationtargetevaluation)> | no | length ..3 | How this recommendation did against each numeric target, one entry per constraint, plus, when the `AIWorkloadConfig` states a `concurrency`, or a `concurrency_min` above 1 without a `search_recipe`, a last `concurrency` entry for the concurrency the deployment must carry. It meets the targets when the list is non-empty and every `Result` is `MET`. Recommendations that meet every target are listed first, so the job met its targets exactly when the first item does. Present only for jobs with numeric performance targets. A job whose recommendations all fall short of the targets still completes, with no `FailureReason`. When an `AcceleratorLimits` cap is why a deployment can't carry the workload's concurrency, its `RecommendationDescription` names the accelerator devices it needs and the cap. |
| `EstimatedCost` | [AIRecommendationEstimatedCost](shapes-12.md#airecommendationestimatedcost) | no |  | What the whole deployment costs at the public on-demand price when the job ran. Present only for jobs with numeric performance targets, and only when the Amazon Web Services Price List returned the instance's price: a price from any other source is never reported, so an instance the Price List doesn't price in the job's Region has no `EstimatedCost`. |

### AIRecommendationAdapterDetails

- Kind: structure
- The per-recommendation LoRA adapter details. Contains both the model package ARNs and Amazon S3 URIs for each adapter, regardless of which form was originally supplied in the request. When you supply only Amazon S3 URIs, Amazon SageMaker AI creates model packages on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageArns` | list<[AIAdapterModelPackageEntry](shapes-1.md#aiadaptermodelpackageentry)> | yes | length 1..10 | The list of LoRA adapters with their model package ARNs. |
| `S3Uris` | list<[AIAdapterS3Entry](shapes-1.md#aiadapters3entry)> | yes | length 1..10 | The list of LoRA adapters with their Amazon S3 URIs. |

### AIRecommendationComputeSpec

- Kind: structure
- The compute resource specification for an AI recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceTypes` | list<[AIRecommendationInstanceType](shapes-1.md#airecommendationinstancetype)> | no | length ..3 | The list of instance types to consider for recommendations. You can specify up to 3 instance types, each at most once. |
| `CapacityReservationConfig` | [AICapacityReservationConfig](shapes-1.md#aicapacityreservationconfig) | no |  | The capacity reservation configuration. |
| `ClusterConfig` | [AIRecommendationClusterConfig](shapes-12.md#airecommendationclusterconfig) | no |  | The SageMaker HyperPod cluster to benchmark candidate deployments on. While the job runs, SageMaker AI creates an instance group in the cluster, adds nodes of the instance type in `ComputeAllowance` to it, up to `MaxNodes`, and removes them when the job ends. These nodes are billed as part of your cluster. If `OptimizeModel` is true, model optimization runs as SageMaker AI optimization jobs in your account, not on the cluster. You can't specify `ClusterConfig` together with `InstanceTypes` or `CapacityReservationConfig`. |
| `ResourceLimits` | [AIRecommendationResourceLimits](shapes-12.md#airecommendationresourcelimits) | no |  | Limits on the resources a recommended deployment may use. The service chooses each candidate's layout within them. Available where numeric performance targets are enabled. Absent means no limit. These limits cap the recommended deployment; on a job with `ComputeSpec.ClusterConfig`, `ClusterConfig.ComputeAllowance` caps the job's own use of the cluster. |

### AIRecommendationConstraint

- Kind: structure
- A performance constraint for an AI recommendation job. It sets the metric that the service ranks recommendations by or, for a numeric performance target, the `Target` that recommendations must meet (at its `Stat`, for a latency metric). Without a `Target`, the service ranks recommendations by `Metric`. With a numeric performance target, the service lists the recommendations that meet it first, cheapest first: by the deployment's price per hour when the AIWorkloadConfig states a `concurrency`, or a `concurrency_min` above 1 without a `search_recipe`, and otherwise by the cost per million output tokens. At an equal price, deployments with fewer accelerator devices per model copy, and then fewer instances, are listed first. When the AIWorkloadConfig states a `concurrency`, or a `concurrency_min` above 1 without a `search_recipe`, each recommended deployment is sized to carry the larger of those stated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [AIRecommendationMetric](shapes-1.md#airecommendationmetric) | yes |  | The performance metric. Valid values are `ttft-ms` (time to first token in milliseconds), `throughput`, `cost`, `request-latency-ms` (end-to-end request latency in milliseconds), `requests-per-second`, and `cost-per-million-tokens`. You can use the last three where numeric performance targets are enabled, and you must set a `Target` on them. There, you can't set a `Target` on `throughput` or `cost`. |
| `Stat` | [AIRecommendationStat](shapes-12.md#airecommendationstat) | no |  | The statistic `Target` applies to. In a numeric performance target, it may be omitted for `ttft-ms` and `request-latency-ms`, where it defaults to `p50`, and is omitted for every other metric; the valid values are listed on `AIRecommendationStat`. Elsewhere, including on a job with `ComputeSpec.ClusterConfig` (a HyperPod cluster) and on a job with `AdapterSource`, it is required whenever `Target` is set. |
| `Target` | float | no | range 0..1000000000 | A threshold for `Metric` at `Stat`, in the metric's unit. Where numeric performance targets are enabled, on compute that supports them, and there is no `AdapterSource`, `Target` must be positive and makes the constraint a numeric performance target: a ceiling or a floor, as each metric's documentation states. A `Target` on `throughput` or `cost` is rejected there; use `requests-per-second` or `cost-per-million-tokens`. One numeric target is supported for now. A job with `ComputeSpec.ClusterConfig` (a HyperPod cluster) doesn't support numeric performance targets yet: there a single constraint on `ttft-ms`, `throughput`, or `cost` keeps its `Target` unapplied, as before, and any other numeric performance target is rejected. With a `concurrency` value in the workload config, each configuration is judged at that load, on a deployment sized to carry it: latency per copy at each measured level, rates and cost at the stated load, or at the deployment's full capacity when it carries less. The measured levels are the stated value and the highest levels a copy holds, which are normally above it, so on a deployment with several copies latency can be judged at a higher per-copy load than each copy carries. To have a lower per-copy load measured, also set `concurrency_min` to it: it is always one of the measured levels. An instance type the service can tell up front can't carry the load within its `AcceleratorLimits` cap or 1000 instances is left out. A configuration whose measured deployment can't carry the load is never listed as meeting the targets; the closest such configurations are returned as near misses. See `AIRecommendation.TargetEvaluations`. Without a `concurrency` value, the service sweeps the concurrency levels and judges each configuration at each level; a `concurrency_min` above 1 without a `search_recipe` is then the load each deployment is sized to carry, rates and cost are judged at the deployment's full capacity, and a configuration that can't carry it is a near miss in the same way. Numeric targets can't be combined with `AdapterSource` (LoRA adapters) yet: such a request with a constraint on another metric is rejected, and a single constraint on `ttft-ms`, `throughput`, or `cost` keeps its `Target` unapplied, as before. A job with a numeric target can use up to 3 instance types; one whose capacity reservations resolve to more instance types is rejected. Where numeric performance targets aren't enabled, `Target` is not applied, and only `Metric` is used, as the direction recommendations are ranked in. A rejection is a 400 at create, except where the service can only decide it when the job starts: when it couldn't confirm at create that numeric performance targets are enabled for the account, when it couldn't read the `AIWorkloadConfig` at create, when the capacity reservations resolve to more than 3 instance types, and when no instance type is left that can carry the workload's concurrency within its `AcceleratorLimits` cap or 1000 instances. Then the job fails when it starts, before it uses any capacity; in the last case its `FailureReason` says why: when 1000 instances fall short, the highest concurrency the candidates can carry, with the advice to lower `concurrency` and `concurrency_min` to it; and, for each instance type an `AcceleratorLimits` cap holds back, the accelerator devices it needs and its `MaxAcceleratorDevices`. |

### AIRecommendationDeploymentConfiguration

- Kind: structure
- The deployment configuration for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | list<[AIRecommendationDeploymentS3Channel](shapes-1.md#airecommendationdeployments3channel)> | no |  | The Amazon S3 data channels for the deployment. |
| `ImageUri` | string | no |  | The URI of the container image for the deployment. |
| `InstanceType` | [AIRecommendationInstanceType](shapes-1.md#airecommendationinstancetype) | no |  | The recommended instance type for the deployment. |
| `InstanceCount` | integer | no |  | The recommended number of instances for the deployment. |
| `CopyCountPerInstance` | integer | no |  | The number of model copies per instance. |
| `EnvironmentVariables` | map<string, string> | no | length 0..100 | The environment variables for the deployment. |
| `MinCpuMemoryRequiredInMb` | integer | no | range 1.. | The minimum host (CPU) memory, in MiB, to reserve for each model copy when deploying the recommendation as an Inference Component. This value maps to the Inference Component's `ComputeResourceRequirements$MinMemoryRequiredInMb` field. |
| `RoutingConfig` | [AIRecommendationRoutingConfig](shapes-12.md#airecommendationroutingconfig) | no |  | How to route requests across the deployment's model copies. On a SageMaker AI endpoint, set it as the production variant's `RoutingConfig` when you create the endpoint configuration. The service recommends `LEAST_OUTSTANDING_REQUESTS`. `ExpectedPerformance` is measured on one model copy, and least-outstanding-requests routing keeps the load on each copy even, so each copy runs at about the load measured. With random routing, SageMaker AI's default, some copies get more requests than others, and a deployment of several copies can have a tail latency many times the measured one. Absent on recommendations from jobs that finished before the service returned it. |

### AIRecommendationDeploymentS3Channel

- Kind: structure
- An Amazon S3 data channel for a recommended deployment configuration, containing model artifacts or optimized model outputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelName` | string | no | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | A custom name for this Amazon S3 data channel. |
| `Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the data for this channel. |

### AIRecommendationInferenceFramework

- Kind: enum

| Value | Description |
|---|---|
| `LMI` |  |
| `VLLM` |  |

### AIRecommendationInferenceSpecification

- Kind: structure
- The inference framework for an AI recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Framework` | [AIRecommendationInferenceFramework](shapes-1.md#airecommendationinferenceframework) | no |  | The inference framework. Valid values are `LMI` and `VLLM`. |

### AIRecommendationInstanceDetail

- Kind: structure
- Instance details for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [AIRecommendationInstanceType](shapes-1.md#airecommendationinstancetype) | no |  | The recommended instance type. |
| `InstanceCount` | integer | no |  | The recommended number of instances. |
| `CopyCountPerInstance` | integer | no |  | The number of model copies per instance. |

### AIRecommendationInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
| `ml.g7.2xlarge` |  |
| `ml.g7.4xlarge` |  |
| `ml.g7.8xlarge` |  |
| `ml.g7.12xlarge` |  |
| `ml.g7.24xlarge` |  |
| `ml.g7.48xlarge` |  |
| `ml.g7e.2xlarge` |  |
| `ml.g7e.4xlarge` |  |
| `ml.g7e.8xlarge` |  |
| `ml.g7e.12xlarge` |  |
| `ml.g7e.24xlarge` |  |
| `ml.g7e.48xlarge` |  |
| `ml.p3.2xlarge` |  |
| `ml.p3.8xlarge` |  |
| `ml.p3.16xlarge` |  |
| `ml.p4d.24xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.p5.4xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p5e.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.p6-b200.48xlarge` |  |

### AIRecommendationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### AIRecommendationJobSummary

- Kind: structure
- Summary information about an AI recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIRecommendationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the recommendation job. |
| `AIRecommendationJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-recommendation-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the recommendation job. |
| `AIRecommendationJobStatus` | [AIRecommendationJobStatus](shapes-1.md#airecommendationjobstatus) | yes |  | The status of the recommendation job. |
| `CreationTime` | timestamp | yes |  | A timestamp that indicates when the recommendation job was created. |
| `EndTime` | timestamp | no |  | A timestamp that indicates when the recommendation job completed. |

### AIRecommendationMetric

- Kind: enum

| Value | Description |
|---|---|
| `ttft-ms` |  |
| `throughput` |  |
| `cost` |  |
| `request-latency-ms` | End-to-end request latency, in milliseconds: from sending a request to receiving its last output token. As a `Target`, a ceiling. It bounds generation speed at the workload's output length, so set that length to your production `p90`. Available where numeric performance targets are enabled. |
| `requests-per-second` | Requests per second across the deployment. As a `Target`, a floor. Available where numeric performance targets are enabled. |
| `cost-per-million-tokens` | `USD` per one million output tokens for the whole deployment, at the public on-demand price when the job runs. As a `Target`, a ceiling. Available where numeric performance targets are enabled. |

### AIRecommendationModelDetails

- Kind: structure
- Details about the model package in a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package. |
| `InferenceSpecificationName` | string | no | length ..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the inference specification within the model package. |
| `InstanceDetails` | list<[AIRecommendationInstanceDetail](shapes-1.md#airecommendationinstancedetail)> | no |  | The instance details for this recommendation, including instance type, count, and model copies per instance. |

### AIRecommendationOptimizationDetail

- Kind: structure
- Details about an optimization technique applied in a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizationType` | [AIRecommendationOptimizationType](shapes-1.md#airecommendationoptimizationtype) | yes |  | The type of optimization. Valid values are `SpeculativeDecoding` and `KernelTuning`. |
| `OptimizationConfig` | map<string, string> | no |  | A map of configuration parameters for the optimization technique. |

### AIRecommendationOptimizationType

- Kind: enum

| Value | Description |
|---|---|
| `SpeculativeDecoding` |  |
| `KernelTuning` |  |

### AIRecommendationOutputConfig

- Kind: structure
- The output configuration for an AI recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputLocation` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI where recommendation results are stored. |
| `ModelPackageGroupIdentifier` | string | no | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the model package group where the optimized model is registered as a new model package version. |
| `MlflowConfig` | [AIMlflowConfig](shapes-1.md#aimlflowconfig) | no |  | The MLflow tracking configuration for the job. If you don't specify this parameter, MLflow tracking is disabled. |

### AIRecommendationOutputResult

- Kind: structure
- The output configuration for an AI recommendation job, including the S3 location for results and the model package group for deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputLocation` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI where the recommendation job writes its output results. |
| `ModelPackageGroupIdentifier` | string | no | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the model package group where deployment-ready model packages are registered. |
| `MlflowConfig` | [AIMlflowConfig](shapes-1.md#aimlflowconfig) | no |  | The MLflow tracking configuration for the job. |

### AIRecommendationPerformanceMetric

- Kind: structure
- An expected performance metric for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | string | yes |  | The name of the performance metric. |
| `Stat` | string | no |  | The statistical measure for the metric. |
| `Value` | string | yes |  | The value of the metric. |
| `Unit` | string | no |  | The unit of the metric value. |

### AIRecommendationPerformanceTarget

- Kind: structure
- The performance targets for an AI recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Constraints` | list<[AIRecommendationConstraint](shapes-1.md#airecommendationconstraint)> | yes |  | An array with one performance constraint: the metric recommendations are ranked by or, where numeric performance targets are enabled, a `Target` they must meet. A job with a numeric performance target can use up to 3 instance types, including the instance types from your capacity reservations. With `AdapterSource`, a `Target` on `ttft-ms`, `throughput`, or `cost` isn't applied, and a `Target` on any other metric is rejected. |

### AIWorkloadConfigSummary

- Kind: structure
- Summary information about an AI workload configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIWorkloadConfigName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI workload configuration. |
| `AIWorkloadConfigArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-workload-config/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the AI workload configuration. |
| `CreationTime` | timestamp | yes |  | A timestamp that indicates when the configuration was created. |

### AIWorkloadDataSource

- Kind: structure
- The data source for an AI workload input data channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataSource` | [AIWorkloadS3DataSource](shapes-1.md#aiworkloads3datasource) | no |  | The Amazon S3 data source configuration. |

### AIWorkloadInputDataConfig

- Kind: structure
- A channel of input data for an AI workload configuration. Each channel has a name and a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelName` | string | yes | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | The logical name for the data channel. |
| `DataSource` | [AIWorkloadDataSource](shapes-1.md#aiworkloaddatasource) | yes |  | The data source for this channel. |

### AIWorkloadS3DataSource

- Kind: structure
- The Amazon S3 data source for an AI workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the data. |

### AcceleratorPartitionLayout

- Kind: structure
- A layout of accelerator partitions for a production variant. On NVIDIA GPUs, the partitions are Multi-Instance GPU (MIG) instances. SageMaker applies the layout to every accelerator on the variant's instance type. You can't change the layout of a running endpoint. To use a different layout, create a new endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorPartitionTypes` | list<string> | no | length ..32 | The list of partition profiles to carve on each accelerator that this layout applies to. On NVIDIA GPUs these are Multi-Instance GPU (MIG) profiles, for example `["mig-3g.40gb", "mig-4g.40gb"]`. The order of the profiles doesn't change how the accelerator is partitioned. However, when you update an endpoint, a layout with the same profiles in a different order counts as a different layout, and the update is rejected. Repeat a profile to request more than one partition of that size: for example, `["mig-3g.40gb", "mig-3g.40gb"]` requests two `mig-3g.40gb` partitions. |

### AccessControlConfiguration

- Kind: structure
- The fine-grained access control (FGAC) configuration for an MLflow App. FGAC is an optional authorization layer that uses workspaces, roles, and permissions to control what an IAM principal can do with MLflow resources in the app. FGAC supplements IAM: a principal must still have `sagemaker:CallMlflowAppApi` permission to reach the app. For more information, see [Manage fine-grained access control for MLflow Apps](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-fine-grained-access-control.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [AccessControlStatus](shapes-1.md#accesscontrolstatus) | no |  | Specifies whether the MLflow App uses fine-grained access control (FGAC). If you don't specify this parameter, the app doesn't use FGAC. Valid values:<br>- `ENABLED` – You must register each principal other than the Platform Admin and grant it access before it has permissions in the app.<br>- `DISABLED` – The app uses IAM-only access. |
| `AdminPrincipalArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that you designate as the Platform Admin for the MLflow App. When you use this role while FGAC is enabled, you have unrestricted access inside the app. You can set the Platform Admin only with `CreateMlflowApp` or `UpdateMlflowApp`, not from the MLflow UI or MLflow APIs. |

### AccessControlStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AccountDefaultStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ActionSource

- Kind: structure
- A structure describing the source of an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUri` | string | yes | length 1..2048; pattern `.*` | The URI of the source. |
| `SourceType` | string | no | length 0..256 | The type of the source. |
| `SourceId` | string | no | length 0..256 | The ID of the source. |

### ActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Unknown` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### ActionSummary

- Kind: structure
- Lists the properties of an action. An action represents an action or activity. Some examples are a workflow step and a model deployment. Generally, an action involves at least one input artifact or output artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:action/` | The Amazon Resource Name (ARN) of the action. |
| `ActionName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the action. |
| `Source` | [ActionSource](shapes-1.md#actionsource) | no |  | The source of the action. |
| `ActionType` | string | no | length 0..64 | The type of the action. |
| `Status` | [ActionStatus](shapes-1.md#actionstatus) | no |  | The status of the action. |
| `CreationTime` | timestamp | no |  | When the action was created. |
| `LastModifiedTime` | timestamp | no |  | When the action was last modified. |

### ActivationState

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ActiveClusterOperationName

- Kind: enum

| Value | Description |
|---|---|
| `Scaling` |  |

### AdditionalEnis

- Kind: structure
- Information about additional Elastic Network Interfaces (ENIs) associated with an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EfaEnis` | list<string> | no |  | A list of Elastic Fabric Adapter (EFA) ENIs associated with the instance. |

### AdditionalS3DataSourceDataType

- Kind: enum

| Value | Description |
|---|---|
| `S3Object` |  |
| `S3Prefix` |  |

### AgentVersion

- Kind: structure
- Edge Manager agent version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | Version of the agent. |
| `AgentCount` | long | yes |  | The number of Edge Manager agents. |

### AggregationTransformationValue

- Kind: enum

| Value | Description |
|---|---|
| `sum` |  |
| `avg` |  |
| `first` |  |
| `min` |  |
| `max` |  |

### Alarm

- Kind: structure
- An Amazon CloudWatch alarm configured to monitor metrics on an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | no | length 1..255; pattern `^(?!\s*$).+$` | The name of a CloudWatch alarm in your account. |

### AlarmDetails

- Kind: structure
- The details of the alarm to monitor during the AMI update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | yes | length 1..255; pattern `^(?!\s*$).+$` | The name of the alarm. |

### AlgorithmSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### AlgorithmStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Deleting` |  |

### AlgorithmSummary

- Kind: structure
- Provides summary information about an algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the algorithm that is described by the summary. |
| `AlgorithmArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:algorithm/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the algorithm. |
| `AlgorithmDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A brief description of the algorithm. |
| `CreationTime` | timestamp | yes |  | A timestamp that shows when the algorithm was created. |
| `AlgorithmStatus` | [AlgorithmStatus](shapes-1.md#algorithmstatus) | yes |  | The overall status of the algorithm. |

### AliasOperations

- Kind: structure
- The aliases to add to and remove from a pipeline version. An alias can't appear in both lists. After the update, the version can have up to 10 aliases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Add` | list<string> | no | length 0..10 | The aliases to add to the pipeline version. If you assigned an alias to another version of the same pipeline, you must remove it from that version before you add it here. |
| `Remove` | list<string> | no | length 0..10 | The aliases to remove from the pipeline version. |

### AnnotationConsolidationConfig

- Kind: structure
- Configures how labels are consolidated across human workers and processes output data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnnotationConsolidationLambdaArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:lambda:[a-z0-9\-]*:[0-9]{12}:function:` | The Amazon Resource Name (ARN) of a Lambda function implements the logic for [annotation consolidation](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-annotation-consolidation.html) and to process output data.<br>For [built-in task types](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-task-types.html), use one of the following Amazon SageMaker Ground Truth Lambda function ARNs for `AnnotationConsolidationLambdaArn`. For custom labeling workflows, see [Post-annotation Lambda](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-custom-templates-step3.html#sms-custom-templates-step3-postlambda).<br>Bounding box - Finds the most similar boxes from different workers based on the Jaccard index of the boxes.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-BoundingBox`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-BoundingBox`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-BoundingBox`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-BoundingBox`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-BoundingBox`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-BoundingBox`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-BoundingBox`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-BoundingBox`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-BoundingBox`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-BoundingBox`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-BoundingBox`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-BoundingBox`<br>Image classification - Uses a variant of the Expectation Maximization approach to estimate the true class of an image based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-ImageMultiClass`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-ImageMultiClass`<br>Multi-label image classification - Uses a variant of the Expectation Maximization approach to estimate the true classes of an image based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-ImageMultiClassMultiLabel`<br>Semantic segmentation - Treats each pixel in an image as a multi-class classification and treats pixel annotations from workers as "votes" for the correct label.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-SemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-SemanticSegmentation`<br>Text classification - Uses a variant of the Expectation Maximization approach to estimate the true class of text based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-TextMultiClass`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-TextMultiClass`<br>Multi-label text classification - Uses a variant of the Expectation Maximization approach to estimate the true classes of text based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-TextMultiClassMultiLabel`<br>Named entity recognition - Groups similar selections and calculates aggregate boundaries, resolving to most-assigned label.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-NamedEntityRecognition`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-NamedEntityRecognition`<br>Video Classification - Use this task type when you need workers to classify videos using predefined labels that you specify. Workers are shown videos and are asked to choose one label for each video.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-VideoMultiClass`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-VideoMultiClass`<br>Video Frame Object Detection - Use this task type to have workers identify and locate objects in a sequence of video frames (images extracted from a video) using bounding boxes. For example, you can use this task to ask workers to identify and localize various objects in a series of video frames, such as cars, bikes, and pedestrians.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-VideoObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-VideoObjectDetection`<br>Video Frame Object Tracking - Use this task type to have workers track the movement of objects in a sequence of video frames (images extracted from a video) using bounding boxes. For example, you can use this task to ask workers to track the movement of objects, such as cars, bikes, and pedestrians.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-VideoObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-VideoObjectTracking`<br>3D Point Cloud Object Detection - Use this task type when you want workers to classify objects in a 3D point cloud by drawing 3D cuboids around objects. For example, you can use this task type to ask workers to identify different types of objects in a point cloud, such as cars, bikes, and pedestrians.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-3DPointCloudObjectDetection`<br>3D Point Cloud Object Tracking - Use this task type when you want workers to draw 3D cuboids around objects that appear in a sequence of 3D point cloud frames. For example, you can use this task type to ask workers to track the movement of vehicles across multiple point cloud frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-3DPointCloudObjectTracking`<br>3D Point Cloud Semantic Segmentation - Use this task type when you want workers to create a point-level semantic segmentation masks by painting objects in a 3D point cloud using different colors where each color is assigned to one of the classes you specify.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-3DPointCloudSemanticSegmentation`<br>Use the following ARNs for Label Verification and Adjustment Jobs<br>Use label verification and adjustment jobs to review and adjust labels. To learn more, see [Verify and Adjust Labels](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-verification-data.html).<br>Semantic Segmentation Adjustment - Treats each pixel in an image as a multi-class classification and treats pixel adjusted annotations from workers as "votes" for the correct label.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-AdjustmentSemanticSegmentation`<br>Semantic Segmentation Verification - Uses a variant of the Expectation Maximization approach to estimate the true class of verification judgment for semantic segmentation labels based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-VerificationSemanticSegmentation`<br>Bounding Box Adjustment - Finds the most similar boxes from different workers based on the Jaccard index of the adjusted annotations.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-AdjustmentBoundingBox`<br>Bounding Box Verification - Uses a variant of the Expectation Maximization approach to estimate the true class of verification judgement for bounding box labels based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-VerificationBoundingBox`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-VerificationBoundingBox`<br>Video Frame Object Detection Adjustment - Use this task type when you want workers to adjust bounding boxes that workers have added to video frames to classify and localize objects in a sequence of video frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-AdjustmentVideoObjectDetection`<br>Video Frame Object Tracking Adjustment - Use this task type when you want workers to adjust bounding boxes that workers have added to video frames to track object movement across a sequence of video frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-AdjustmentVideoObjectTracking`<br>3D Point Cloud Object Detection Adjustment - Use this task type when you want workers to adjust 3D cuboids around objects in a 3D point cloud.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-Adjustment3DPointCloudObjectDetection`<br>3D Point Cloud Object Tracking Adjustment - Use this task type when you want workers to adjust 3D cuboids around objects that appear in a sequence of 3D point cloud frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-Adjustment3DPointCloudObjectTracking`<br>3D Point Cloud Semantic Segmentation Adjustment - Use this task type when you want workers to adjust a point-level semantic segmentation masks using a paint tool.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-Adjustment3DPointCloudSemanticSegmentation`<br>Generative AI/Custom - Direct passthrough of output data without any transformation.<br>- `arn:aws:lambda:us-east-1:432418664414:function:ACS-PassThrough`<br>- `arn:aws:lambda:us-east-2:266458841044:function:ACS-PassThrough`<br>- `arn:aws:lambda:us-west-2:081040173940:function:ACS-PassThrough`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:ACS-PassThrough`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:ACS-PassThrough`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:ACS-PassThrough`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:ACS-PassThrough`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:ACS-PassThrough`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:ACS-PassThrough`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:ACS-PassThrough`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:ACS-PassThrough`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:ACS-PassThrough` |

### AppImageConfigSortKey

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `LastModifiedTime` |  |
| `Name` |  |

### AppInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `system` |  |
| `ml.t3.micro` |  |
| `ml.t3.small` |  |
| `ml.t3.medium` |  |
| `ml.t3.large` |  |
| `ml.t3.xlarge` |  |
| `ml.t3.2xlarge` |  |
| `ml.m5.large` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.8xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.16xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.m5d.large` |  |
| `ml.m5d.xlarge` |  |
| `ml.m5d.2xlarge` |  |
| `ml.m5d.4xlarge` |  |
| `ml.m5d.8xlarge` |  |
| `ml.m5d.12xlarge` |  |
| `ml.m5d.16xlarge` |  |
| `ml.m5d.24xlarge` |  |
| `ml.c5.large` |  |
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.12xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.c5.24xlarge` |  |
| `ml.p3.2xlarge` |  |
| `ml.p3.8xlarge` |  |
| `ml.p3.16xlarge` |  |
| `ml.p3dn.24xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.r5.large` |  |
| `ml.r5.xlarge` |  |
| `ml.r5.2xlarge` |  |
| `ml.r5.4xlarge` |  |
| `ml.r5.8xlarge` |  |
| `ml.r5.12xlarge` |  |
| `ml.r5.16xlarge` |  |
| `ml.r5.24xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
| `ml.geospatial.interactive` |  |
| `ml.p4d.24xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.trn1.2xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn1n.32xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.p6-b200.48xlarge` |  |
| `ml.m6i.large` |  |
| `ml.m6i.xlarge` |  |
| `ml.m6i.2xlarge` |  |
| `ml.m6i.4xlarge` |  |
| `ml.m6i.8xlarge` |  |
| `ml.m6i.12xlarge` |  |
| `ml.m6i.16xlarge` |  |
| `ml.m6i.24xlarge` |  |
| `ml.m6i.32xlarge` |  |
| `ml.m7i.large` |  |
| `ml.m7i.xlarge` |  |
| `ml.m7i.2xlarge` |  |
| `ml.m7i.4xlarge` |  |
| `ml.m7i.8xlarge` |  |
| `ml.m7i.12xlarge` |  |
| `ml.m7i.16xlarge` |  |
| `ml.m7i.24xlarge` |  |
| `ml.m7i.48xlarge` |  |
| `ml.c6i.large` |  |
| `ml.c6i.xlarge` |  |
| `ml.c6i.2xlarge` |  |
| `ml.c6i.4xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.c6i.32xlarge` |  |
| `ml.c7i.large` |  |
| `ml.c7i.xlarge` |  |
| `ml.c7i.2xlarge` |  |
| `ml.c7i.4xlarge` |  |
| `ml.c7i.8xlarge` |  |
| `ml.c7i.12xlarge` |  |
| `ml.c7i.16xlarge` |  |
| `ml.c7i.24xlarge` |  |
| `ml.c7i.48xlarge` |  |
| `ml.r6i.large` |  |
| `ml.r6i.xlarge` |  |
| `ml.r6i.2xlarge` |  |
| `ml.r6i.4xlarge` |  |
| `ml.r6i.8xlarge` |  |
| `ml.r6i.12xlarge` |  |
| `ml.r6i.16xlarge` |  |
| `ml.r6i.24xlarge` |  |
| `ml.r6i.32xlarge` |  |
| `ml.r7i.large` |  |
| `ml.r7i.xlarge` |  |
| `ml.r7i.2xlarge` |  |
| `ml.r7i.4xlarge` |  |
| `ml.r7i.8xlarge` |  |
| `ml.r7i.12xlarge` |  |
| `ml.r7i.16xlarge` |  |
| `ml.r7i.24xlarge` |  |
| `ml.r7i.48xlarge` |  |
| `ml.m6id.large` |  |
| `ml.m6id.xlarge` |  |
| `ml.m6id.2xlarge` |  |
| `ml.m6id.4xlarge` |  |
| `ml.m6id.8xlarge` |  |
| `ml.m6id.12xlarge` |  |
| `ml.m6id.16xlarge` |  |
| `ml.m6id.24xlarge` |  |
| `ml.m6id.32xlarge` |  |
| `ml.c6id.large` |  |
| `ml.c6id.xlarge` |  |
| `ml.c6id.2xlarge` |  |
| `ml.c6id.4xlarge` |  |
| `ml.c6id.8xlarge` |  |
| `ml.c6id.12xlarge` |  |
| `ml.c6id.16xlarge` |  |
| `ml.c6id.24xlarge` |  |
| `ml.c6id.32xlarge` |  |
| `ml.r6id.large` |  |
| `ml.r6id.xlarge` |  |
| `ml.r6id.2xlarge` |  |
| `ml.r6id.4xlarge` |  |
| `ml.r6id.8xlarge` |  |
| `ml.r6id.12xlarge` |  |
| `ml.r6id.16xlarge` |  |
| `ml.r6id.24xlarge` |  |
| `ml.r6id.32xlarge` |  |
| `ml.p5.4xlarge` |  |
| `ml.g7.2xlarge` |  |
| `ml.g7.4xlarge` |  |
| `ml.g7.8xlarge` |  |
| `ml.g7.12xlarge` |  |
| `ml.g7.24xlarge` |  |
| `ml.g7.48xlarge` |  |
| `ml.g7e.2xlarge` |  |
| `ml.g7e.4xlarge` |  |
| `ml.g7e.8xlarge` |  |
| `ml.g7e.12xlarge` |  |
| `ml.g7e.24xlarge` |  |
| `ml.g7e.48xlarge` |  |

### AppNetworkAccessType

- Kind: enum

| Value | Description |
|---|---|
| `PublicInternetOnly` |  |
| `VpcOnly` |  |

### AppSecurityGroupManagement

- Kind: enum

| Value | Description |
|---|---|
| `Service` |  |
| `Customer` |  |

### AppSortKey

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### AppSpecification

- Kind: structure
- Configuration to run a processing job in a specified container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageUri` | string | yes | length 0..255; pattern `.*` | The container image to be run by the processing job. |
| `ContainerEntrypoint` | list<string> | no | length 1..100 | The entrypoint for a container used to run a processing job. |
| `ContainerArguments` | list<string> | no | length 1..100 | The arguments for a container used to run a processing job. |

### AppStatus

- Kind: enum

| Value | Description |
|---|---|
| `Deleted` |  |
| `Deleting` |  |
| `Failed` |  |
| `InService` |  |
| `Pending` |  |

### AppType

- Kind: enum

| Value | Description |
|---|---|
| `JupyterServer` |  |
| `KernelGateway` |  |
| `DetailedProfiler` |  |
| `TensorBoard` |  |
| `CodeEditor` |  |
| `JupyterLab` |  |
| `RStudioServerPro` |  |
| `RSessionGateway` |  |
| `Canvas` |  |

### ArtifactSource

- Kind: structure
- A structure describing the source of an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUri` | string | yes | length 1..2048; pattern `.*` | The URI of the source. |
| `SourceTypes` | list<[ArtifactSourceType](shapes-1.md#artifactsourcetype)> | no |  | A list of source types. |

### ArtifactSourceIdType

- Kind: enum

| Value | Description |
|---|---|
| `MD5Hash` |  |
| `S3ETag` |  |
| `S3Version` |  |
| `Custom` |  |

### ArtifactSourceType

- Kind: structure
- The ID and ID type of an artifact source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdType` | [ArtifactSourceIdType](shapes-1.md#artifactsourceidtype) | yes |  | The type of ID. |
| `Value` | string | yes | length 0..256 | The ID. |

### ArtifactSummary

- Kind: structure
- Lists a summary of the properties of an artifact. An artifact represents a URI addressable object or data. Some examples are a dataset and a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact. |
| `ArtifactName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the artifact. |
| `Source` | [ArtifactSource](shapes-1.md#artifactsource) | no |  | The source of the artifact. |
| `ArtifactType` | string | no | length 0..256 | The type of the artifact. |
| `CreationTime` | timestamp | no |  | When the artifact was created. |
| `LastModifiedTime` | timestamp | no |  | When the artifact was last modified. |

### AssemblyType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Line` |  |

### AssociationEdgeType

- Kind: enum

| Value | Description |
|---|---|
| `ContributedTo` |  |
| `AssociatedWith` |  |
| `DerivedFrom` |  |
| `Produced` |  |
| `SameAs` |  |

### AssociationInfo

- Kind: structure
- The data type used to describe the relationship between different sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 0..2048 | The Amazon Resource Name (ARN) of the `AssociationInfo` source. |
| `DestinationArn` | string | yes | length 0..2048 | The Amazon Resource Name (ARN) of the `AssociationInfo` destination. |

### AsyncInferenceClientConfig

- Kind: structure
- Configures the behavior of the client used by SageMaker to interact with the model container during asynchronous inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxConcurrentInvocationsPerInstance` | integer | no | range 1..1000 | The maximum number of concurrent requests sent by the SageMaker client to the model container. If no value is provided, SageMaker chooses an optimal value. |

### AsyncInferenceConfig

- Kind: structure
- Specifies configuration for how an endpoint performs asynchronous inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientConfig` | [AsyncInferenceClientConfig](shapes-1.md#asyncinferenceclientconfig) | no |  | Configures the behavior of the client used by SageMaker to interact with the model container during asynchronous inference. |
| `OutputConfig` | [AsyncInferenceOutputConfig](shapes-1.md#asyncinferenceoutputconfig) | yes |  | Specifies the configuration for asynchronous inference invocation outputs. |

### AsyncInferenceNotificationConfig

- Kind: structure
- Specifies the configuration for notifications of inference results for asynchronous inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuccessTopic` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sns:[a-z0-9\-]*:[0-9]{12}:[a-zA-Z0-9_.-]+$` | Amazon SNS topic to post a notification to when inference completes successfully. If no topic is provided, no notification is sent on success. |
| `ErrorTopic` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sns:[a-z0-9\-]*:[0-9]{12}:[a-zA-Z0-9_.-]+$` | Amazon SNS topic to post a notification to when inference fails. If no topic is provided, no notification is sent on failure. |
| `IncludeInferenceResponseIn` | list<[AsyncNotificationTopicTypes](shapes-1.md#asyncnotificationtopictypes)> | no | length 0..2 | The Amazon SNS topics where you want the inference response to be included.<br>Note:<br>The inference response is included only if the response size is less than or equal to 128 KB. |

### AsyncInferenceOutputConfig

- Kind: structure
- Specifies the configuration for asynchronous inference invocation outputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that SageMaker uses to encrypt the asynchronous inference output in Amazon S3. |
| `S3OutputPath` | string | no | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 location to upload inference responses to. |
| `NotificationConfig` | [AsyncInferenceNotificationConfig](shapes-1.md#asyncinferencenotificationconfig) | no |  | Specifies the configuration for notifications of inference results for asynchronous inference. |
| `S3FailurePath` | string | no | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 location to upload failure inference responses to. |

### AsyncNotificationTopicTypes

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS_NOTIFICATION_TOPIC` |  |
| `ERROR_NOTIFICATION_TOPIC` |  |

### AthenaDatasetDefinition

- Kind: structure
- Configuration for Athena Dataset Definition input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Catalog` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` |  |
| `Database` | string | yes | length 1..255; pattern `.*` |  |
| `QueryString` | string | yes | length 1..4096; pattern `^[\s\S]+$` |  |
| `WorkGroup` | string | no | length 1..128; pattern `^[a-zA-Z0-9._-]+$` |  |
| `OutputS3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The location in Amazon S3 where Athena query results are stored. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data generated from an Athena query execution. |
| `OutputFormat` | [AthenaResultFormat](shapes-1.md#athenaresultformat) | yes |  |  |
| `OutputCompression` | [AthenaResultCompressionType](shapes-1.md#athenaresultcompressiontype) | no |  |  |

### AthenaResultCompressionType

- Kind: enum
- The compression used for Athena query results.

| Value | Description |
|---|---|
| `GZIP` |  |
| `SNAPPY` |  |
| `ZLIB` |  |

### AthenaResultFormat

- Kind: enum
- The data storage format for Athena query results.

| Value | Description |
|---|---|
| `PARQUET` |  |
| `ORC` |  |
| `AVRO` |  |
| `JSON` |  |
| `TEXTFILE` |  |

### AthenaStepMetadata

- Kind: structure
- The query execution identifier and the result output location for the Amazon Athena query that an Athena step runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryExecutionId` | string | no | length 0..256 | The unique identifier of the Amazon Athena query execution that was run by this step execution. |
| `S3OutputLocation` | string | no | length 0..1024 | The Amazon S3 location of the Amazon Athena query results. This is the effective output location reported by `GetQueryExecution` for the query. This value can be absent when the query uses Athena managed query results. |

### AuthMode

- Kind: enum

| Value | Description |
|---|---|
| `SSO` |  |
| `IAM` |  |

### AuthorizedUrl

- Kind: structure
- Contains a presigned URL and its associated local file path for downloading hub content artifacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 0..2048; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The presigned S3 URL that provides temporary, secure access to download the file. URLs expire within 15 minutes for security purposes. |
| `LocalPath` | string | no | length 0..1024; pattern `^\/` | The recommended local file path where the downloaded file should be stored to maintain proper directory structure and file organization. |

### AutoMLAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `xgboost` |  |
| `linear-learner` |  |
| `mlp` |  |
| `lightgbm` |  |
| `catboost` |  |
| `randomforest` |  |
| `extra-trees` |  |
| `nn-torch` |  |
| `fastai` |  |
| `cnn-qr` |  |
| `deepar` |  |
| `prophet` |  |
| `npts` |  |
| `arima` |  |
| `ets` |  |

### AutoMLAlgorithmConfig

- Kind: structure
- The selection of algorithms trained on your dataset to generate the model candidates for an Autopilot job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLAlgorithms` | list<[AutoMLAlgorithm](shapes-1.md#automlalgorithm)> | yes | length 0..11 | The selection of algorithms trained on your dataset to generate the model candidates for an Autopilot job.<br>- For the tabular problem type `TabularJobConfig`:<br>Note:<br>Selected algorithms must belong to the list corresponding to the training mode set in [AutoMLJobConfig.Mode](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLJobConfig.html#sagemaker-Type-AutoMLJobConfig-Mode) (`ENSEMBLING` or `HYPERPARAMETER_TUNING`). Choose a minimum of 1 algorithm.<br>- In `ENSEMBLING` mode:<br>- "catboost"<br>- "extra-trees"<br>- "fastai"<br>- "lightgbm"<br>- "linear-learner"<br>- "nn-torch"<br>- "randomforest"<br>- "xgboost"<br>- In `HYPERPARAMETER_TUNING` mode:<br>- "linear-learner"<br>- "mlp"<br>- "xgboost"<br>- For the time-series forecasting problem type `TimeSeriesForecastingJobConfig`:<br>- Choose your algorithms from this list.<br>- "cnn-qr"<br>- "deepar"<br>- "prophet"<br>- "arima"<br>- "npts"<br>- "ets" |

### AutoMLCandidateGenerationConfig

- Kind: structure
- Stores the configuration information for how a candidate is generated (optional).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureSpecificationS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | A URL to the Amazon S3 data source containing selected features from the input data source to run an Autopilot job. You can input `FeatureAttributeNames` (optional) in JSON format as shown below:<br>`{ "FeatureAttributeNames":["col1", "col2", ...] }`.<br>You can also specify the data type of the feature (optional) in the format shown below:<br>`{ "FeatureDataTypes":{"col1":"numeric", "col2":"categorical" ... } }`<br>Note:<br>These column keys may not include the target column.<br>In ensembling mode, Autopilot only supports the following data types: `numeric`, `categorical`, `text`, and `datetime`. In HPO mode, Autopilot can support `numeric`, `categorical`, `text`, `datetime`, and `sequence`.<br>If only `FeatureDataTypes` is provided, the column keys (`col1`, `col2`,..) should be a subset of the column names in the input data.<br>If both `FeatureDataTypes` and `FeatureAttributeNames` are provided, then the column keys should be a subset of the column names provided in `FeatureAttributeNames`.<br>The key name `FeatureAttributeNames` is fixed. The values listed in `["col1", "col2", ...]` are case sensitive and should be a list of strings containing unique values that are a subset of the column names in the input data. The list of columns provided must not include the target column. |
| `AlgorithmsConfig` | list<[AutoMLAlgorithmConfig](shapes-1.md#automlalgorithmconfig)> | no | length 0..1 | Stores the configuration information for the selection of algorithms trained on tabular data.<br>The list of available algorithms to choose from depends on the training mode set in [`TabularJobConfig.Mode`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TabularJobConfig.html).<br>- `AlgorithmsConfig` should not be set if the training mode is set on `AUTO`.<br>- When `AlgorithmsConfig` is provided, one `AutoMLAlgorithms` attribute must be set and one only.<br>If the list of algorithms provided as values for `AutoMLAlgorithms` is empty, `CandidateGenerationConfig` uses the full set of algorithms for the given training mode.<br>- When `AlgorithmsConfig` is not provided, `CandidateGenerationConfig` uses the full set of algorithms for the given training mode.<br>For the list of all algorithms per problem type and training mode, see [AutoMLAlgorithmConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLAlgorithmConfig.html).<br>For more information on each algorithm, see the [Algorithm support](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-algorithm-support) section in Autopilot developer guide. |

### AutoMLChannelType

- Kind: enum

| Value | Description |
|---|---|
| `training` |  |
| `validation` |  |

### AutoMLContainerDefinition

- Kind: structure
- A list of container definitions that describe the different containers that make up an AutoML candidate. For more information, see [ContainerDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ContainerDefinition.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | string | yes | length 0..255; pattern `^[\S]+$` | The Amazon Elastic Container Registry (Amazon ECR) path of the container. For more information, see [ContainerDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ContainerDefinition.html). |
| `ModelDataUrl` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The location of the model artifacts. For more information, see [ContainerDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ContainerDefinition.html). |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the container. For more information, see [ContainerDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ContainerDefinition.html). |

### AutoMLDataSplitConfig

- Kind: structure
- This structure specifies how to split the data into train and validation datasets.<br>The validation and training datasets must contain the same headers. For jobs created by calling `CreateAutoMLJob`, the validation dataset must be less than 2 GB in size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationFraction` | float | no | range 0..1 | The validation fraction (optional) is a float that specifies the portion of the training dataset to be used for validation. The default value is 0.2, and values must be greater than 0 and less than 1. We recommend setting this value to be less than 0.5. |

### AutoMLJobArtifacts

- Kind: structure
- The artifacts that are generated during an AutoML job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CandidateDefinitionNotebookLocation` | string | no | length 1.. | The URL of the notebook location. |
| `DataExplorationNotebookLocation` | string | no | length 1.. | The URL of the notebook location. |

### AutoMLJobCompletionCriteria

- Kind: structure
- How long a job is allowed to run, or how many candidates a job is allowed to generate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxCandidates` | integer | no | range 1..750 | The maximum number of times a training job is allowed to run.<br>For text and image classification, time-series forecasting, as well as text generation (LLMs fine-tuning) problem types, the supported value is 1. For tabular problem types, the maximum value is 750. |
| `MaxRuntimePerTrainingJobInSeconds` | integer | no | range 1.. | The maximum time, in seconds, that each training job executed inside hyperparameter tuning is allowed to run as part of a hyperparameter tuning job. For more information, see the [StoppingCondition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StoppingCondition.html) used by the [CreateHyperParameterTuningJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateHyperParameterTuningJob.html) action.<br>For job V2s (jobs created by calling `CreateAutoMLJobV2`), this field controls the runtime of the job candidate.<br>For [TextGenerationJobConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TextClassificationJobConfig.html) problem types, the maximum time defaults to 72 hours (259200 seconds). |
| `MaxAutoMLJobRuntimeInSeconds` | integer | no | range 1.. | The maximum runtime, in seconds, an AutoML job has to complete.<br>If an AutoML job exceeds the maximum runtime, the job is stopped automatically and its processing is ended gracefully. The AutoML job identifies the best model whose training was completed and marks it as the best-performing model. Any unfinished steps of the job, such as automatic one-click Autopilot model deployment, are not completed. |

### AutoMLJobObjective

- Kind: structure
- Specifies a metric to minimize or maximize as the objective of an AutoML job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | [AutoMLMetricEnum](shapes-1.md#automlmetricenum) | yes |  | The name of the objective metric used to measure the predictive quality of a machine learning system. During training, the model's parameters are updated iteratively to optimize its performance based on the feedback provided by the objective metric when evaluating the model on the validation dataset.<br>The list of available metrics supported by Autopilot and the default metric applied when you do not specify a metric name explicitly depend on the problem type.<br>- For tabular problem types:<br>- List of available metrics:<br>- Regression: `MAE`, `MSE`, `R2`, `RMSE`<br>- Binary classification: `Accuracy`, `AUC`, `BalancedAccuracy`, `F1`, `Precision`, `Recall`<br>- Multiclass classification: `Accuracy`, `BalancedAccuracy`, `F1macro`, `PrecisionMacro`, `RecallMacro`<br>For a description of each metric, see [Autopilot metrics for classification and regression](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-metrics-validation.html#autopilot-metrics).<br>- Default objective metrics:<br>- Regression: `MSE`.<br>- Binary classification: `F1`.<br>- Multiclass classification: `Accuracy`.<br>- For image or text classification problem types:<br>- List of available metrics: `Accuracy`<br>For a description of each metric, see [Autopilot metrics for text and image classification](https://docs.aws.amazon.com/sagemaker/latest/dg/text-classification-data-format-and-metric.html).<br>- Default objective metrics: `Accuracy`<br>- For time-series forecasting problem types:<br>- List of available metrics: `RMSE`, `wQL`, `Average wQL`, `MASE`, `MAPE`, `WAPE`<br>For a description of each metric, see [Autopilot metrics for time-series forecasting](https://docs.aws.amazon.com/sagemaker/latest/dg/timeseries-objective-metric.html).<br>- Default objective metrics: `AverageWeightedQuantileLoss`<br>- For text generation problem types (LLMs fine-tuning): Fine-tuning language models in Autopilot does not require setting the `AutoMLJobObjective` field. Autopilot fine-tunes LLMs without requiring multiple candidates to be trained and evaluated. Instead, using your dataset, Autopilot directly fine-tunes your target model to enhance a default objective metric, the cross-entropy loss. After fine-tuning a language model, you can evaluate the quality of its generated text using different metrics. For a list of the available metrics, see [Metrics for fine-tuning LLMs in Autopilot](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-llms-finetuning-metrics.html). |

### AutoMLJobObjectiveType

- Kind: enum

| Value | Description |
|---|---|
| `Maximize` |  |
| `Minimize` |  |

### AutoMLJobSecondaryStatus

- Kind: enum

| Value | Description |
|---|---|
| `Starting` |  |
| `MaxCandidatesReached` |  |
| `Failed` |  |
| `Stopped` |  |
| `MaxAutoMLJobRuntimeReached` |  |
| `Stopping` |  |
| `CandidateDefinitionsGenerated` |  |
| `Completed` |  |
| `ExplainabilityError` |  |
| `DeployingModel` |  |
| `ModelDeploymentError` |  |
| `GeneratingModelInsightsReport` |  |
| `ModelInsightsError` |  |
| `AnalyzingData` |  |
| `FeatureEngineering` |  |
| `ModelTuning` |  |
| `GeneratingExplainabilityReport` |  |
| `TrainingModels` |  |
| `PreTraining` |  |

### AutoMLJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Completed` |  |
| `InProgress` |  |
| `Failed` |  |
| `Stopped` |  |
| `Stopping` |  |

### AutoMLJobStepMetadata

- Kind: structure
- Metadata for an AutoML job step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The Amazon Resource Name (ARN) of the AutoML job. |

### AutoMLJobSummary

- Kind: structure
- Provides a summary about an AutoML job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the AutoML job you are requesting. |
| `AutoMLJobArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The ARN of the AutoML job. |
| `AutoMLJobStatus` | [AutoMLJobStatus](shapes-1.md#automljobstatus) | yes |  | The status of the AutoML job. |
| `AutoMLJobSecondaryStatus` | [AutoMLJobSecondaryStatus](shapes-1.md#automljobsecondarystatus) | yes |  | The secondary status of the AutoML job. |
| `CreationTime` | timestamp | yes |  | When the AutoML job was created. |
| `EndTime` | timestamp | no |  | The end time of an AutoML job. |
| `LastModifiedTime` | timestamp | yes |  | When the AutoML job was last modified. |
| `FailureReason` | string | no | length 0..1024 | The failure reason of an AutoML job. |
| `PartialFailureReasons` | list<[AutoMLPartialFailureReason](shapes-1.md#automlpartialfailurereason)> | no | length 1..5 | The list of reasons for partial failures within an AutoML job. |

### AutoMLMetricEnum

- Kind: enum

| Value | Description |
|---|---|
| `Accuracy` |  |
| `MSE` |  |
| `F1` |  |
| `F1macro` |  |
| `AUC` |  |
| `RMSE` |  |
| `BalancedAccuracy` |  |
| `R2` |  |
| `Recall` |  |
| `RecallMacro` |  |
| `Precision` |  |
| `PrecisionMacro` |  |
| `MAE` |  |
| `MAPE` |  |
| `MASE` |  |
| `WAPE` |  |
| `AverageWeightedQuantileLoss` |  |

### AutoMLMetricExtendedEnum

- Kind: enum

| Value | Description |
|---|---|
| `Accuracy` |  |
| `MSE` |  |
| `F1` |  |
| `F1macro` |  |
| `AUC` |  |
| `RMSE` |  |
| `MAE` |  |
| `R2` |  |
| `BalancedAccuracy` |  |
| `Precision` |  |
| `PrecisionMacro` |  |
| `Recall` |  |
| `RecallMacro` |  |
| `LogLoss` |  |
| `InferenceLatency` |  |
| `MAPE` |  |
| `MASE` |  |
| `WAPE` |  |
| `AverageWeightedQuantileLoss` |  |
| `Rouge1` |  |
| `Rouge2` |  |
| `RougeL` |  |
| `RougeLSum` |  |
| `Perplexity` |  |
| `ValidationLoss` |  |
| `TrainingLoss` |  |

### AutoMLMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `ENSEMBLING` |  |
| `HYPERPARAMETER_TUNING` |  |

### AutoMLOutputDataConfig

- Kind: structure
- The output data configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Key Management Service encryption key ID. |
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 output path. Must be 512 characters or less. |

### AutoMLPartialFailureReason

- Kind: structure
- The reason for a partial failure of an AutoML job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartialFailureMessage` | string | no | length 0..1024 | The message containing the reason for a partial failure of an AutoML job. |

### AutoMLProblemTypeConfigName

- Kind: enum

| Value | Description |
|---|---|
| `ImageClassification` |  |
| `TextClassification` |  |
| `TimeSeriesForecasting` |  |
| `Tabular` |  |
| `TextGeneration` |  |

### AutoMLProcessingUnit

- Kind: enum

| Value | Description |
|---|---|
| `CPU` |  |
| `GPU` |  |

### AutoMLS3DataSource

- Kind: structure
- Describes the Amazon S3 data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataType` | [AutoMLS3DataType](shapes-1.md#automls3datatype) | yes |  | The data type.<br>- If you choose `S3Prefix`, `S3Uri` identifies a key name prefix. SageMaker AI uses all objects that match the specified key name prefix for model training.<br>The `S3Prefix` should have the following format:<br>`s3://DOC-EXAMPLE-BUCKET/DOC-EXAMPLE-FOLDER-OR-FILE`<br>- If you choose `ManifestFile`, `S3Uri` identifies an object that is a manifest file containing a list of object keys that you want SageMaker AI to use for model training.<br>A `ManifestFile` should have the format shown below:<br>`[ {"prefix": "s3://DOC-EXAMPLE-BUCKET/DOC-EXAMPLE-FOLDER/DOC-EXAMPLE-PREFIX/"},`<br>`"DOC-EXAMPLE-RELATIVE-PATH/DOC-EXAMPLE-FOLDER/DATA-1",`<br>`"DOC-EXAMPLE-RELATIVE-PATH/DOC-EXAMPLE-FOLDER/DATA-2",`<br>`... "DOC-EXAMPLE-RELATIVE-PATH/DOC-EXAMPLE-FOLDER/DATA-N" ]`<br>- If you choose `AugmentedManifestFile`, `S3Uri` identifies an object that is an augmented manifest file in JSON lines format. This file contains the data you want to use for model training. `AugmentedManifestFile` is available for V2 API jobs only (for example, for jobs created by calling `CreateAutoMLJobV2`).<br>Here is a minimal, single-record example of an `AugmentedManifestFile`:<br>`{"source-ref": "s3://DOC-EXAMPLE-BUCKET/DOC-EXAMPLE-FOLDER/cats/cat.jpg",`<br>`"label-metadata": {"class-name": "cat"` }<br>For more information on `AugmentedManifestFile`, see [Provide Dataset Metadata to Training Jobs with an Augmented Manifest File](https://docs.aws.amazon.com/sagemaker/latest/dg/augmented-manifest.html). |
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The URL to the Amazon S3 data source. The Uri refers to the Amazon S3 prefix or ManifestFile depending on the data type. |

### AutoMLS3DataType

- Kind: enum

| Value | Description |
|---|---|
| `ManifestFile` |  |
| `S3Prefix` |  |
| `AugmentedManifestFile` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `AIRecommendationInstanceType`: `ML_P3_2XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ml.p3.\* is deprecated in SageMaker and no longer deployable; requests are rejected.", since "2026-07-01"); `ML_P3_8XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ml.p3.\* is deprecated in SageMaker and no longer deployable; requests are rejected.", since "2026-07-01"); `ML_P3_16XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ml.p3.\* is deprecated in SageMaker and no longer deployable; requests are rejected.", since "2026-07-01").

## Related

- [README](README.md)
