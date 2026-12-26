---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 6/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L71893-L71899 (shape `MonitoringParquetDatasetFormat`, lines 71893-71899 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#MonitoringParquetDatasetFormat": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Represents the Parquet dataset format used when running a monitoring job.</p>"
      }
    },
```

## Options / Props

### Bias

- Kind: structure
- Contains bias metrics for a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Report` | [MetricsSource](shapes-6.md#metricssource) | no |  | The bias report for a model |
| `PreTrainingReport` | [MetricsSource](shapes-6.md#metricssource) | no |  | The pre-training bias report for a model. |
| `PostTrainingReport` | [MetricsSource](shapes-6.md#metricssource) | no |  | The post-training bias report for a model. |

### CandidateProperties

- Kind: structure
- The properties of an AutoML candidate job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CandidateArtifactLocations` | [CandidateArtifactLocations](shapes-2.md#candidateartifactlocations) | no |  | The Amazon S3 prefix to the artifacts generated for an AutoML candidate. |
| `CandidateMetrics` | list<[MetricDatum](shapes-6.md#metricdatum)> | no | length 0..40 | Information about the candidate metrics for an AutoML job. |

### CapacitySizeConfig

- Kind: structure
- The configuration of the size measurements of the AMI update. Using this configuration, you can specify whether SageMaker should update your instance group by an amount or percentage of instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [NodeUnavailabilityType](shapes-6.md#nodeunavailabilitytype) | yes |  | Specifies whether SageMaker should process the update by amount or percentage of instances. |
| `Value` | integer | yes | range 1.. | Specifies the amount or percentage of instances SageMaker updates at a time. |

### ContainerMetricsConfig

- Kind: structure
- The configuration for container-level metrics scraping. Use this configuration to specify a custom metrics endpoint path and publishing frequency for container metrics. When `EnableDetailedObservability` is set to `True` in `MetricsConfig`, metrics are scraped from the container's Prometheus endpoint. If this configuration is not provided, the default path `/metrics` on port `8080` is used with a default publishing frequency of `60` seconds. For first-party and Deep Learning Containers (DLC), the endpoint path is determined automatically and this configuration is optional.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricsEndpoints` | list<[MetricsEndpoint](shapes-6.md#metricsendpoint)> | no | length ..1 | A list of metrics endpoints to scrape from the container. Each endpoint specifies the path where the container exposes Prometheus-formatted metrics and the frequency at which to publish them. You can specify a maximum of 1 endpoint. |

### DataQualityBaselineConfig

- Kind: structure
- Configuration for monitoring constraints and monitoring statistics. These baseline resources are compared against the results of the current job from the series of jobs scheduled to collect data periodically.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseliningJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job that performs baselining for the data quality monitoring job. |
| `ConstraintsResource` | [MonitoringConstraintsResource](shapes-6.md#monitoringconstraintsresource) | no |  |  |
| `StatisticsResource` | [MonitoringStatisticsResource](shapes-6.md#monitoringstatisticsresource) | no |  |  |

### DriftCheckBaselines

- Kind: structure
- Represents the drift check baselines that can be used when the model monitor is set using the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bias` | [DriftCheckBias](shapes-6.md#driftcheckbias) | no |  | Represents the drift check bias baselines that can be used when the model monitor is set using the model package. |
| `Explainability` | [DriftCheckExplainability](shapes-6.md#driftcheckexplainability) | no |  | Represents the drift check explainability baselines that can be used when the model monitor is set using the model package. |
| `ModelQuality` | [DriftCheckModelQuality](shapes-6.md#driftcheckmodelquality) | no |  | Represents the drift check model quality baselines that can be used when the model monitor is set using the model package. |
| `ModelDataQuality` | [DriftCheckModelDataQuality](shapes-6.md#driftcheckmodeldataquality) | no |  | Represents the drift check model data quality baselines that can be used when the model monitor is set using the model package. |

### DriftCheckBias

- Kind: structure
- Represents the drift check bias baselines that can be used when the model monitor is set using the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigFile` | [FileSource](shapes-4.md#filesource) | no |  | The bias config file for a model. |
| `PreTrainingConstraints` | [MetricsSource](shapes-6.md#metricssource) | no |  | The pre-training constraints. |
| `PostTrainingConstraints` | [MetricsSource](shapes-6.md#metricssource) | no |  | The post-training constraints. |

### DriftCheckExplainability

- Kind: structure
- Represents the drift check explainability baselines that can be used when the model monitor is set using the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Constraints` | [MetricsSource](shapes-6.md#metricssource) | no |  | The drift check explainability constraints. |
| `ConfigFile` | [FileSource](shapes-4.md#filesource) | no |  | The explainability config file for the model. |

### DriftCheckModelDataQuality

- Kind: structure
- Represents the drift check data quality baselines that can be used when the model monitor is set using the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statistics` | [MetricsSource](shapes-6.md#metricssource) | no |  | The drift check model data quality statistics. |
| `Constraints` | [MetricsSource](shapes-6.md#metricssource) | no |  | The drift check model data quality constraints. |

### DriftCheckModelQuality

- Kind: structure
- Represents the drift check model quality baselines that can be used when the model monitor is set using the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statistics` | [MetricsSource](shapes-6.md#metricssource) | no |  | The drift check model quality statistics. |
| `Constraints` | [MetricsSource](shapes-6.md#metricssource) | no |  | The drift check model quality constraints. |

### EvalCriteriaConfig

- Kind: structure
- One Eval Criteria and the sampling settings that every evaluator under it shares.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvalCriteriaArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:hub-content/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/[A-Za-z]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}(/[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4})?$` | The Amazon Resource Name (ARN) of the Eval Criteria, a SageMaker AI hub content resource. The ARN can end with a version in the form `major.minor.patch`. |
| `EvalCriteriaVersion` | string | no | length 5..14; pattern `^[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}$` | The version of the Eval Criteria, in the form `major.minor.patch`. Each part is 1 to 4 digits. |
| `Sampling` | [ModelMonitorSampling](shapes-6.md#modelmonitorsampling) | yes |  | The sampling settings that every evaluator under the Eval Criteria shares. |

### EvaluationConfig

- Kind: union
- The evaluation monitoring settings. Specify exactly one member: `EvalCriteria` for one Eval Criteria, or `EvalCriteriaList` for a list of Eval Criteria, each with its own sampling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvalCriteria` | [EvalCriteriaConfig](shapes-6.md#evalcriteriaconfig) | no |  | One Eval Criteria and its sampling settings. |
| `EvalCriteriaList` | list<[EvalCriteriaConfig](shapes-6.md#evalcriteriaconfig)> | no | length 1..1 | A list of Eval Criteria, each with its own sampling settings. |

### Explainability

- Kind: structure
- Contains explainability metrics for a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Report` | [MetricsSource](shapes-6.md#metricssource) | no |  | The explainability report for a model. |

### InferenceComponentContainerSpecification

- Kind: structure
- Defines a container that provides the runtime environment for a model that you deploy with an inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | string | no | length 0..255; pattern `^[\S]+$` | The Amazon Elastic Container Registry (Amazon ECR) path where the Docker image for the model is stored. |
| `ArtifactUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where the model artifacts, which result from model training, are stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix). |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the Docker container. Each key and value in the Environment string-to-string map can have length of up to 1024. We support up to 16 entries in the map. |
| `ContainerMetricsConfig` | [ContainerMetricsConfig](shapes-6.md#containermetricsconfig) | no |  | The configuration for container metrics scraping. Specifies the metrics endpoint path and publishing frequency for the inference component's container. If not specified when `EnableDetailedObservability` is `True`, the default path `/metrics` on port `8080` is used. For first-party and Deep Learning Containers (DLC), the endpoint path is determined automatically and this configuration is optional. |

### InferenceComponentContainerSpecificationSummary

- Kind: structure
- Details about the resources that are deployed with this inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeployedImage` | [DeployedImage](shapes-3.md#deployedimage) | no |  |  |
| `ArtifactUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where the model artifacts are stored. |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the Docker container. |
| `ContainerMetricsConfig` | [ContainerMetricsConfig](shapes-6.md#containermetricsconfig) | no |  | The container metrics scraping configuration for this inference component, including the metrics endpoint path and publishing frequency. |

### MetricDatum

- Kind: structure
- Information about the metric for a candidate produced by an AutoML job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | [AutoMLMetricEnum](shapes-1.md#automlmetricenum) | no |  | The name of the metric. |
| `StandardMetricName` | [AutoMLMetricExtendedEnum](shapes-1.md#automlmetricextendedenum) | no |  | The name of the standard metric.<br>Note:<br>For definitions of the standard metrics, see [`Autopilot candidate metrics`](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-metrics). |
| `Value` | float | no |  | The value of the metric. |
| `Set` | [MetricSetSource](shapes-5.md#metricsetsource) | no |  | The dataset split from which the AutoML job produced the metric. |

### MetricsConfig

- Kind: structure
- The configuration for Utilization metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableEnhancedMetrics` | boolean | no |  | Specifies whether to enable enhanced metrics for the endpoint. Enhanced metrics provide utilization and invocation data at instance and container granularity. Container granularity is supported for Inference Components. The default is `False`. |
| `EnableDetailedObservability` | boolean | no |  | Indicates whether detailed observability is enabled for the endpoint. When set to `True`, the following metrics are published at the configured frequency:<br>- Container-level inference metrics scraped from the container's Prometheus endpoint (such as request latency, error counts, and throughput). Available metrics vary by framework.<br>- Per-GPU metrics (utilization, memory, and temperature) attributed to individual inference components.<br>- Per-instance host metrics (CPU, memory, and disk utilization).<br>- Inference component placement metrics (copy count per Availability Zone).<br>For first-party and Deep Learning Containers (DLC), the Prometheus endpoint path is determined automatically. For Bring-Your-Own-Container (BYOC) cases, you can optionally set `ContainerMetricsConfig` to specify a custom endpoint path. If not specified, the default path `/metrics` on port `8080` is used.<br>When set to `False`, these additional metrics are not published. Standard invocation and utilization metrics controlled by `EnableEnhancedMetrics` are unaffected.<br>The default value for new endpoint configurations is `True`. For existing endpoint configurations created before this feature, the value is `False` unless explicitly set. |
| `MetricPublishFrequencyInSeconds` | [MetricPublishFrequencyInSeconds](shapes-5.md#metricpublishfrequencyinseconds) | no |  | The interval, in seconds, at which metrics are published to Amazon CloudWatch. Defaults to `60`. Valid values: `10`, `30`, `60`, `120`, `180`, `240`, `300`.<br>When `EnableEnhancedMetrics` is set to `False`, this interval applies to utilization metrics only. Invocation metrics continue to be published at the default 60-second interval. When `EnableEnhancedMetrics` is set to `True`, this interval applies to both utilization and invocation metrics.<br>When `EnableDetailedObservability` is set to `True`, this interval applies to per-GPU metrics, per-instance host metrics, container metrics, and fleet-level inference component lifecycle and placement metrics. |

### MetricsEndpoint

- Kind: structure
- Specifies a metrics endpoint for a container, including the path where the container exposes Prometheus-formatted metrics and the frequency at which to publish them to Amazon CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricsEndpointPath` | string | yes | length ..256; pattern `^/(?!.*\.\.)[a-zA-Z0-9/_.\-]+$` | The path to the metrics endpoint exposed by the container. For example, `/metrics` or `/server/metrics`. The path must start with `/` and can contain alphanumeric characters, forward slashes, underscores, hyphens, and periods. Maximum length is 256 characters. If not specified, defaults to `/metrics`. |
| `MetricPublishFrequencyInSeconds` | [MetricPublishFrequencyInSeconds](shapes-5.md#metricpublishfrequencyinseconds) | no |  | The interval, in seconds, at which container metrics scraped from the endpoint are published to Amazon CloudWatch. Valid values: `10`, `30`, `60`, `120`, `180`, `240`, `300`. Defaults to `60`. |

### MetricsSource

- Kind: structure
- Details about the metrics source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | yes | length 0..256; pattern `.*` | The metric source content type. |
| `ContentDigest` | string | no | length 0..72; pattern `^[Ss][Hh][Aa]256:[0-9a-fA-F]{64}$` | The hash key used for the metrics source. |
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 URI for the metrics source. |

### MlTools

- Kind: enum

| Value | Description |
|---|---|
| `DataWrangler` |  |
| `FeatureStore` |  |
| `EmrClusters` |  |
| `AutoMl` |  |
| `Experiments` |  |
| `Training` |  |
| `ModelEvaluation` |  |
| `Pipelines` |  |
| `Models` |  |
| `JumpStart` |  |
| `InferenceRecommender` |  |
| `Endpoints` |  |
| `Projects` |  |
| `InferenceOptimization` |  |
| `PerformanceEvaluation` |  |
| `LakeraGuard` |  |
| `Comet` |  |
| `DeepchecksLLMEvaluation` |  |
| `Fiddler` |  |
| `HyperPodClusters` |  |
| `RunningInstances` |  |
| `Datasets` |  |
| `Evaluators` |  |
| `Optimizer` |  |

### MlflowAppStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Created` |  |
| `CreateFailed` |  |
| `Updating` |  |
| `Updated` |  |
| `UpdateFailed` |  |
| `Deleting` |  |
| `DeleteFailed` |  |
| `Deleted` |  |

### MlflowAppSummary

- Kind: structure
- The summary of the Mlflow App to list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of a listed MLflow App. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the MLflow App. |
| `Status` | [MlflowAppStatus](shapes-6.md#mlflowappstatus) | no |  | The status of the MLflow App. |
| `CreationTime` | timestamp | no |  | The creation time of a listed MLflow App. |
| `LastModifiedTime` | timestamp | no |  | The last modified time of a listed MLflow App. |
| `MlflowVersion` | string | no | length 0..16; pattern `^[0-9]*.[0-9]*.[0-9]*$` | The version of a listed MLflow App. |

### MlflowConfig

- Kind: structure
- The MLflow configuration using SageMaker managed MLflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlflowResourceArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-[a-zA-Z-]*/` | The Amazon Resource Name (ARN) of the MLflow resource. |
| `MlflowExperimentName` | string | no | length 1..256; pattern `.*` | The MLflow experiment name used for this job. |
| `MlflowRunName` | string | no | length 1..256; pattern `.*` | The MLflow run name used for this job. |

### MlflowDetails

- Kind: structure
- The MLflow details of this job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlflowExperimentId` | string | no | length 1..256; pattern `.*` | The MLflow experiment ID used for this job. |
| `MlflowRunId` | string | no | length 1..256; pattern `.*` | The MLflow run ID used for this job. |

### ModelAccessConfig

- Kind: structure
- The access configuration file to control access to the ML model. You can explicitly accept the model end-user license agreement (EULA) within the `ModelAccessConfig`.<br>- If you are a Jumpstart user, see the [End-user license agreements](https://docs.aws.amazon.com/sagemaker/latest/dg/jumpstart-foundation-models-choose.html#jumpstart-foundation-models-choose-eula) section for more details on accepting the EULA.<br>- If you are an AutoML user, see the Optional Parameters section of Create an AutoML job to fine-tune text generation models using the API for details on [How to set the EULA acceptance when fine-tuning a model using the AutoML API](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-create-experiment-finetune-llms.html#autopilot-llms-finetuning-api-optional-params).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptEula` | boolean | yes |  | Specifies agreement to the model end-user license agreement (EULA). The `AcceptEula` value must be explicitly defined as `True` in order to accept the EULA that this model requires. You are responsible for reviewing and complying with any applicable license terms and making sure they are acceptable for your use case before downloading or using a model. |

### ModelApprovalStatus

- Kind: enum

| Value | Description |
|---|---|
| `Approved` |  |
| `Rejected` |  |
| `PendingManualApproval` |  |

### ModelArtifacts

- Kind: structure
- Provides information about the location that is configured for storing model artifacts.<br>Model artifacts are outputs that result from training a model. They typically consist of trained parameters, a model definition that describes how to compute inferences, and other metadata. A SageMaker container stores your trained model artifacts in the `/opt/ml/model` directory. After training has completed, by default, these artifacts are uploaded to your Amazon S3 bucket as compressed files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ModelArtifacts` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The path of the S3 object that contains the model artifacts. For example, `s3://bucket-name/keynameprefix/model.tar.gz`. |

### ModelBiasAppSpecification

- Kind: structure
- Docker container image configuration object for the model bias job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageUri` | string | yes | length 0..255; pattern `.*` | The container image to be run by the model bias job. |
| `ConfigUri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | JSON formatted S3 file that defines bias parameters. For more information on this JSON configuration file, see [Configure bias parameters](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-config-json-monitor-bias-parameters.html). |
| `Environment` | map<string, string> | no | length 0..50 | Sets the environment variables in the Docker container. |

### ModelBiasBaselineConfig

- Kind: structure
- The configuration for a baseline model bias job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseliningJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the baseline model bias job. |
| `ConstraintsResource` | [MonitoringConstraintsResource](shapes-6.md#monitoringconstraintsresource) | no |  |  |

### ModelCacheSetting

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ModelCardExportArtifacts

- Kind: structure
- The artifacts of the model card export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3ExportArtifacts` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the exported model artifacts. |

### ModelCardExportJobSortBy

- Kind: enum
- Attribute by which to sort returned export jobs.

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### ModelCardExportJobSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### ModelCardExportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### ModelCardExportJobSummary

- Kind: structure
- The summary of the Amazon SageMaker Model Card export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardExportJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card export job. |
| `ModelCardExportJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/export-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card export job. |
| `Status` | [ModelCardExportJobStatus](shapes-6.md#modelcardexportjobstatus) | yes |  | The completion status of the model card export job. |
| `ModelCardName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card that the export job exports. |
| `ModelCardVersion` | integer | yes |  | The version of the model card that the export job exports. |
| `CreatedAt` | timestamp | yes |  | The date and time that the model card export job was created. |
| `LastModifiedAt` | timestamp | yes |  | The date and time that the model card export job was last modified.. |

### ModelCardExportOutputConfig

- Kind: structure
- Configure the export output details for an Amazon SageMaker Model Card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 output path to export your model card PDF. |

### ModelCardProcessingStatus

- Kind: enum

| Value | Description |
|---|---|
| `DeleteInProgress` |  |
| `DeletePending` |  |
| `ContentDeleted` |  |
| `ExportJobsDeleted` |  |
| `DeleteCompleted` |  |
| `DeleteFailed` |  |

### ModelCardSecurityConfig

- Kind: structure
- Configure the security settings to protect model card data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | A Key Management Service [key ID](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id) to use for encrypting a model card. |

### ModelCardSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### ModelCardSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### ModelCardStatus

- Kind: enum

| Value | Description |
|---|---|
| `Draft` |  |
| `PendingReview` |  |
| `Approved` |  |
| `Archived` |  |

### ModelCardSummary

- Kind: structure
- A summary of the model card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card. |
| `ModelCardArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | yes |  | The approval status of the model card within your organization. Different organizations might have different criteria for model card review and approval.<br>- `Draft`: The model card is a work in progress.<br>- `PendingReview`: The model card is pending review.<br>- `Approved`: The model card is approved.<br>- `Archived`: The model card is archived. No more updates should be made to the model card, but it can still be exported. |
| `CreationTime` | timestamp | yes |  | The date and time that the model card was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the model card was last modified. |

### ModelCardVersionSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Version` |  |

### ModelCardVersionSummary

- Kind: structure
- A summary of a specific version of the model card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card. |
| `ModelCardArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | yes |  | The approval status of the model card version within your organization. Different organizations might have different criteria for model card review and approval.<br>- `Draft`: The model card is a work in progress.<br>- `PendingReview`: The model card is pending review.<br>- `Approved`: The model card is approved.<br>- `Archived`: The model card is archived. No more updates should be made to the model card, but it can still be exported. |
| `ModelCardVersion` | integer | yes |  | A version of the model card. |
| `CreationTime` | timestamp | yes |  | The date and time that the model card version was created. |
| `LastModifiedTime` | timestamp | no |  | The time date and time that the model card version was last modified. |

### ModelClientConfig

- Kind: structure
- Configures the timeout and maximum number of retries for processing a transform job invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationsTimeoutInSeconds` | integer | no | range 1..3600 | The timeout value in seconds for an invocation request. The default value is 600. |
| `InvocationsMaxRetries` | integer | no | range 0..3 | The maximum number of retries when invocation requests are failing. The default value is 3. |

### ModelCompilationConfig

- Kind: structure
- Settings for the model compilation technique that's applied by a model optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | string | no | length 0..255; pattern `^[\S]+$` | The URI of an LMI DLC in Amazon ECR. SageMaker uses this image to run the optimization. |
| `OverrideEnvironment` | map<string, string> | no | length 0..25 | Environment variables that override the default ones in the model container. |

### ModelCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Gzip` |  |

### ModelConfiguration

- Kind: structure
- Defines the model configuration. Includes the specification name and environment parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceSpecificationName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The inference specification name in the model package version. |
| `EnvironmentParameters` | list<[EnvironmentParameter](shapes-3.md#environmentparameter)> | no | length 1..10 | Defines the environment parameters that includes key, value types, and values. |
| `CompilationJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the compilation job used to create the recommended model artifacts. |

### ModelDashboardEndpoint

- Kind: structure
- An endpoint that hosts a model displayed in the Amazon SageMaker Model Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The endpoint name. |
| `EndpointArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |
| `CreationTime` | timestamp | yes |  | A timestamp that indicates when the endpoint was created. |
| `LastModifiedTime` | timestamp | yes |  | The last time the endpoint was modified. |
| `EndpointStatus` | [EndpointStatus](shapes-3.md#endpointstatus) | yes |  | The endpoint status. |

### ModelDashboardIndicatorAction

- Kind: structure
- An alert action taken to light up an icon on the Amazon SageMaker Model Dashboard when an alert goes into `InAlert` status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether the alert action is turned on. |

### ModelDataQuality

- Kind: structure
- Data quality constraints and statistics for a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statistics` | [MetricsSource](shapes-6.md#metricssource) | no |  | Data quality statistics for a model. |
| `Constraints` | [MetricsSource](shapes-6.md#metricssource) | no |  | Data quality constraints for a model. |

### ModelDeployConfig

- Kind: structure
- Specifies how to generate the endpoint name for an automatic one-click Autopilot model deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoGenerateEndpointName` | boolean | no |  | Set to `True` to automatically generate an endpoint name for a one-click Autopilot model deployment; set to `False` otherwise. The default value is `False`.<br>Note:<br>If you set `AutoGenerateEndpointName` to `True`, do not specify the `EndpointName`; otherwise a 400 error is thrown. |
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Specifies the endpoint name to use for a one-click Autopilot model deployment if the endpoint name is not generated automatically.<br>Note:<br>Specify the `EndpointName` if and only if you set `AutoGenerateEndpointName` to `False`; otherwise a 400 error is thrown. |

### ModelDeployResult

- Kind: structure
- Provides information about the endpoint of the model deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint to which the model has been deployed.<br>Note:<br>If model deployment fails, this field is omitted from the response. |

### ModelDigests

- Kind: structure
- Provides information to verify the integrity of stored model artifacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactDigest` | string | no | pattern `^[\w:]+$` | Provides a hash value that uniquely identifies the stored model artifacts. |

### ModelExplainabilityAppSpecification

- Kind: structure
- Docker container image configuration object for the model explainability job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageUri` | string | yes | length 0..255; pattern `.*` | The container image to be run by the model explainability job. |
| `ConfigUri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | JSON formatted Amazon S3 file that defines explainability parameters. For more information on this JSON configuration file, see [Configure model explainability parameters](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-config-json-monitor-model-explainability-parameters.html). |
| `Environment` | map<string, string> | no | length 0..50 | Sets the environment variables in the Docker container. |

### ModelExplainabilityBaselineConfig

- Kind: structure
- The configuration for a baseline model explainability job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseliningJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the baseline model explainability job. |
| `ConstraintsResource` | [MonitoringConstraintsResource](shapes-6.md#monitoringconstraintsresource) | no |  |  |

### ModelInfrastructureType

- Kind: enum

| Value | Description |
|---|---|
| `RealTimeInference` |  |

### ModelInput

- Kind: structure
- Input object for the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataInputConfig` | string | yes | length 1..16384; pattern `^[\S\s]+$` | The input configuration object for the model. |

### ModelLatencyThreshold

- Kind: structure
- The model latency threshold.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Percentile` | string | no | length 0..64 | The model latency percentile threshold. Acceptable values are `P95` and `P99`. For custom load tests, specify the value as `P95`. |
| `ValueInMilliseconds` | integer | no |  | The model latency percentile value in milliseconds. |

### ModelLifeCycle

- Kind: structure
- A structure describing the current state of the model in its life cycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Stage` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The current stage in the model life cycle. |
| `StageStatus` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The current status of a stage in model life cycle. |
| `StageDescription` | string | no | length 0..1024; pattern `^.{0,1024}$` | Describes the stage related details. |

### ModelMetadataFilter

- Kind: structure
- Part of the search expression. You can specify the name and value (domain, task, framework, framework version, task, and model).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ModelMetadataFilterType](shapes-6.md#modelmetadatafiltertype) | yes |  | The name of the of the model to filter by. |
| `Value` | string | yes | length 0..256 | The value to filter the model metadata. |

### ModelMetadataFilterType

- Kind: enum

| Value | Description |
|---|---|
| `Domain` |  |
| `Framework` |  |
| `Task` |  |
| `FrameworkVersion` |  |

### ModelMetadataSearchExpression

- Kind: structure
- One or more filters that searches for the specified resource or resources in a search. All resource objects that satisfy the expression's condition are included in the search results

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[ModelMetadataFilter](shapes-6.md#modelmetadatafilter)> | no | length 1..4 | A list of filter objects. |

### ModelMetadataSummary

- Kind: structure
- A summary of the model metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The machine learning domain of the model. |
| `Framework` | string | yes |  | The machine learning framework of the model. |
| `Task` | string | yes |  | The machine learning task of the model. |
| `Model` | string | yes |  | The name of the model. |
| `FrameworkVersion` | string | yes |  | The framework version of the model. |

### ModelMetrics

- Kind: structure
- Contains metrics captured from a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelQuality` | [ModelQuality](shapes-6.md#modelquality) | no |  | Metrics that measure the quality of a model. |
| `ModelDataQuality` | [ModelDataQuality](shapes-6.md#modeldataquality) | no |  | Metrics that measure the quality of the input data for a model. |
| `Bias` | [Bias](shapes-6.md#bias) | no |  | Metrics that measure bias in a model. |
| `Explainability` | [Explainability](shapes-6.md#explainability) | no |  | Metrics that help explain a model. |

### ModelMonitorConfigStatus

- Kind: enum
- The status of a model monitor configuration.

| Value | Description |
|---|---|
| `Creating` | The configuration is being created. |
| `Active` | The configuration is enabled and runs on its schedule. |
| `Inactive` | The configuration is paused. Its schedule is kept, but the configuration doesn't run. |
| `Updating` | The configuration is being updated. |
| `Deleting` | The configuration is being deleted. |
| `Failed` | The configuration failed. For details, see `StatusReason`. |
| `DeleteFailed` | The configuration couldn't be deleted. For details, see `StatusReason`. |

### ModelMonitorConfigSummary

- Kind: structure
- Summary information about a model monitor configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelMonitorConfigArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+$` | The Amazon Resource Name (ARN) of the model monitor configuration. |
| `ModelMonitorConfigName` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,127}$` | The name of the model monitor configuration. |
| `Status` | [ModelMonitorConfigStatus](shapes-6.md#modelmonitorconfigstatus) | yes |  | The status of the model monitor configuration. |
| `Target` | [ModelMonitorTarget](shapes-6.md#modelmonitortarget) | yes |  | The target that the model monitor configuration is attached to. |
| `CreatedAt` | timestamp | yes |  | The date and time that the model monitor configuration was created. |

### ModelMonitorExecutionReasonCode

- Kind: enum
- The reason that an execution produced no scored result.

| Value | Description |
|---|---|
| `NoTraffic` | No traces were found in the window. |
| `MostlyUnparsable` | Most of the records in the window couldn't be parsed, so too few usable spans remained to score. |
| `SpansMissingTraceId` | Spans were received, but none had a trace ID, so none could be grouped into a trace. |
| `NoUsableSpans` | The records were parsed, but they produced no usable span content for the window. |
| `TracesIncomplete` | Traces were assembled, but none had a captured response, so none could be sampled. |
| `SamplingExcludedAll` | Complete traces were available, but sampling excluded all of them for the window. |
| `AllUnevaluable` | Every sampled trace reached a scorer, but every scorer abstained, so there's no gradeable score. |
| `TraceFormatNotSupported` | None of the records in the window could be parsed in the configured trace format. |

### ModelMonitorExecutionStatus

- Kind: enum
- The status of an execution of a model monitor configuration.

| Value | Description |
|---|---|
| `Pending` | The execution is pending. |
| `InProgress` | The execution is in progress. |
| `Completed` | The execution completed. |
| `Failed` | The execution failed. |
| `Stopping` | The execution is stopping. |
| `Stopped` | The execution stopped. |

### ModelMonitorExecutionSummary

- Kind: structure
- Summary information about an execution of a model monitor configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledAt` | timestamp | yes |  | The date and time that the execution was scheduled to run. |
| `Status` | [ModelMonitorExecutionStatus](shapes-6.md#modelmonitorexecutionstatus) | yes |  | The status of the execution. |
| `StartedAt` | timestamp | no |  | The date and time that the execution started. |
| `EndedAt` | timestamp | no |  | The date and time that the execution ended. |
| `TracesSampled` | long | no | range 0.. | The number of traces that the execution sampled. |
| `ReasonCode` | [ModelMonitorExecutionReasonCode](shapes-6.md#modelmonitorexecutionreasoncode) | no |  | The reason that the execution produced no scored result. This field is absent when the execution produced a scored result. |

### ModelMonitorSampling

- Kind: structure
- The settings that determine how many traces a model monitor configuration samples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SamplingPercentage` | double | yes | range 0.01..100 | The percentage of traces to sample. Valid values are from 0.01 to 100. |
| `MaxRecords` | integer | no | range 1..10000 | The maximum number of records to sample. Valid values are from 1 to 5000. |

### ModelMonitorScheduleConfig

- Kind: structure
- The schedule on which a model monitor configuration runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleExpression` | string | yes | length 1..256 | The schedule expression for the model monitor configuration. |

### ModelMonitorScorerStat

- Kind: structure
- The invocation counts for one scorer in an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluatorArn` | string | no | length 20..1011 | The Amazon Resource Name (ARN) of the evaluator. |
| `ScorerInvocationsRun` | long | no | range 0.. | The number of scorer invocations that ran. |
| `ScorerInvocationsSucceeded` | long | no | range 0.. | The number of scorer invocations that succeeded. |
| `ScorerInvocationsFailed` | long | no | range 0.. | The number of scorer invocations that failed. |
| `FailureKind` | string | no |  | The kind of failure, if the scorer's invocations failed. |

### ModelMonitorTarget

- Kind: structure
- A monitored target: one SageMaker AI endpoint or Amazon Bedrock model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetType` | [ModelMonitorTargetType](shapes-6.md#modelmonitortargettype) | yes |  | The type of the target. |
| `TargetName` | string | yes | length 1..1024 | The name of the target: the endpoint name or the Amazon Bedrock model ID, depending on `TargetType`. |

### ModelMonitorTargetType

- Kind: enum
- The type of target that a model monitor configuration is attached to. A configuration that you create with `MonitoringSource.SageMakerEndpoint` is listed under `SageMakerEndpoint`, and a configuration that you create with `MonitoringSource.BedrockModel` is listed under `BedrockModel`.

| Value | Description |
|---|---|
| `SageMakerEndpoint` | A SageMaker AI endpoint. |
| `BedrockModel` | An Amazon Bedrock model. |

### ModelPackageConfig

- Kind: structure
- The configuration for the Model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package group of output model package. |
| `SourceModelPackageArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the source model package used for continued fine-tuning and custom model evaluation. |

### ModelPackageGroupSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### ModelPackageGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Deleting` |  |
| `DeleteFailed` |  |

### ModelPackageGroupSummary

- Kind: structure
- Summary information about a model group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model group. |
| `ModelPackageGroupArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model group. |
| `ModelPackageGroupDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description of the model group. |
| `CreationTime` | timestamp | yes |  | The time that the model group was created. |
| `ModelPackageGroupStatus` | [ModelPackageGroupStatus](shapes-6.md#modelpackagegroupstatus) | yes |  | The status of the model group. |
| `ManagedConfiguration` | [ManagedConfiguration](shapes-5.md#managedconfiguration) | no |  | The managed configuration of the model package group. |

### ModelPackageModelCard

- Kind: structure
- The model card associated with the model package. Since `ModelPackageModelCard` is tied to a model package, it is a specific usage of a model card and its schema is simplified compared to the schema of `ModelCard`. The `ModelPackageModelCard` schema does not include `model_package_details`, and `model_overview` is composed of the `model_creator` and `model_artifact` properties. For more information about the model package model card schema, see [Model package model card schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html#model-card-schema). For more information about the model card associated with the model package, see [View the Details of a Model Version](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardContent` | string | no | length 0..100000; pattern `.*`; sensitive | The content of the model card. The content must follow the schema described in [Model Package Model Card Schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html#model-card-schema). |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | no |  | The approval status of the model card within your organization. Different organizations might have different criteria for model card review and approval.<br>- `Draft`: The model card is a work in progress.<br>- `PendingReview`: The model card is pending review.<br>- `Approved`: The model card is approved.<br>- `Archived`: The model card is archived. No more updates can be made to the model card content. If you try to update the model card content, you will receive the message `Model Card is in Archived state`. |

### ModelPackageRegistrationType

- Kind: enum

| Value | Description |
|---|---|
| `Logged` |  |
| `Registered` |  |

### ModelPackageSecurityConfig

- Kind: structure
- An optional Key Management Service key to encrypt, decrypt, and re-encrypt model package information for regulated workloads with highly sensitive data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | yes | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The KMS Key ID (`KMSKeyId`) used for encryption of model package information. |

### ModelPackageSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### ModelPackageStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Deleting` |  |

### ModelPackageStatusDetails

- Kind: structure
- Specifies the validation and image scan statuses of the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationStatuses` | list<[ModelPackageStatusItem](shapes-6.md#modelpackagestatusitem)> | yes |  | The validation status of the model package. |
| `ImageScanStatuses` | list<[ModelPackageStatusItem](shapes-6.md#modelpackagestatusitem)> | no |  | The status of the scan of the Docker image container for the model package. |

### ModelPackageStatusItem

- Kind: structure
- Represents the overall status of a model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model package for which the overall status is being reported. |
| `Status` | [DetailedModelPackageStatus](shapes-3.md#detailedmodelpackagestatus) | yes |  | The current status. |
| `FailureReason` | string | no |  | if the overall status is `Failed`, the reason for the failure. |

### ModelPackageSummary

- Kind: structure
- Provides summary information about a model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model package. |
| `ModelPackageGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | If the model package is a versioned model, the model group that the versioned model belongs to. |
| `ModelPackageVersion` | integer | no | range 1.. | If the model package is a versioned model, the version of the model. |
| `ModelPackageArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package. |
| `ModelPackageDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A brief description of the model package. |
| `CreationTime` | timestamp | yes |  | A timestamp that shows when the model package was created. |
| `ModelPackageStatus` | [ModelPackageStatus](shapes-6.md#modelpackagestatus) | yes |  | The overall status of the model package. |
| `ModelApprovalStatus` | [ModelApprovalStatus](shapes-6.md#modelapprovalstatus) | no |  | The approval status of the model. This can be one of the following values.<br>- `APPROVED` - The model is approved<br>- `REJECTED` - The model is rejected.<br>- `PENDING_MANUAL_APPROVAL` - The model is waiting for manual approval. |
| `ModelLifeCycle` | [ModelLifeCycle](shapes-6.md#modellifecycle) | no |  |  |
| `ModelPackageRegistrationType` | [ModelPackageRegistrationType](shapes-6.md#modelpackageregistrationtype) | no |  | The package registration type of the model package summary. |

### ModelPackageType

- Kind: enum

| Value | Description |
|---|---|
| `Versioned` |  |
| `Unversioned` |  |
| `Both` |  |

### ModelQuality

- Kind: structure
- Model quality statistics and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statistics` | [MetricsSource](shapes-6.md#metricssource) | no |  | Model quality statistics. |
| `Constraints` | [MetricsSource](shapes-6.md#metricssource) | no |  | Model quality constraints. |

### ModelQualityAppSpecification

- Kind: structure
- Container image configuration object for the monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageUri` | string | yes | length 0..255; pattern `.*` | The address of the container image that the monitoring job runs. |
| `ContainerEntrypoint` | list<string> | no | length 1..100 | Specifies the entrypoint for a container that the monitoring job runs. |
| `ContainerArguments` | list<string> | no | length 1..50 | An array of arguments for the container used to run the monitoring job. |
| `RecordPreprocessorSourceUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 URI to a script that is called per row prior to running analysis. It can base64 decode the payload and convert it into a flattened JSON so that the built-in container can use the converted data. Applicable only for the built-in (first party) containers. |
| `PostAnalyticsProcessorSourceUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 URI to a script that is called after analysis has been performed. Applicable only for the built-in (first party) containers. |
| `ProblemType` | [MonitoringProblemType](shapes-6.md#monitoringproblemtype) | no |  | The machine learning problem type of the model that the monitoring job monitors. |
| `Environment` | map<string, string> | no | length 0..50 | Sets the environment variables in the container that the monitoring job runs. |

### ModelQualityBaselineConfig

- Kind: structure
- Configuration for monitoring constraints and monitoring statistics. These baseline resources are compared against the results of the current job from the series of jobs scheduled to collect data periodically.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseliningJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job that performs baselining for the monitoring job. |
| `ConstraintsResource` | [MonitoringConstraintsResource](shapes-6.md#monitoringconstraintsresource) | no |  |  |

### ModelQuantizationConfig

- Kind: structure
- Settings for the model quantization technique that's applied by a model optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | string | no | length 0..255; pattern `^[\S]+$` | The URI of an LMI DLC in Amazon ECR. SageMaker uses this image to run the optimization. |
| `OverrideEnvironment` | map<string, string> | no | length 0..25 | Environment variables that override the default ones in the model container. |

### ModelRegisterSettings

- Kind: structure
- The model registry settings for the SageMaker Canvas application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Describes whether the integration to the model registry is enabled or disabled in the Canvas application. |
| `CrossAccountModelRegisterRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the SageMaker model registry account. Required only to register model versions created by a different SageMaker Canvas Amazon Web Services account than the Amazon Web Services account in which SageMaker model registry is set up. |

### ModelRegistrationMode

- Kind: enum

| Value | Description |
|---|---|
| `AutoModelRegistrationEnabled` |  |
| `AutoModelRegistrationDisabled` |  |

### ModelShardingConfig

- Kind: structure
- Settings for the model sharding technique that's applied by a model optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Image` | string | no | length 0..255; pattern `^[\S]+$` | The URI of an LMI DLC in Amazon ECR. SageMaker uses this image to run the optimization. |
| `OverrideEnvironment` | map<string, string> | no | length 0..25 | Environment variables that override the default ones in the model container. |

### ModelSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### ModelSpeculativeDecodingConfig

- Kind: structure
- Settings for the model speculative decoding technique that's applied by a model optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Technique` | [ModelSpeculativeDecodingTechnique](shapes-6.md#modelspeculativedecodingtechnique) | yes |  | The speculative decoding technique to apply during model optimization. |
| `TrainingDataSource` | [ModelSpeculativeDecodingTrainingDataSource](shapes-6.md#modelspeculativedecodingtrainingdatasource) | no |  | The location of the training data to use for speculative decoding. The data must be formatted as ShareGPT, OpenAI Completions or OpenAI Chat Completions. The input can also be unencrypted captured data from a SageMaker endpoint as long as the endpoint uses one of the above formats. |

### ModelSpeculativeDecodingS3DataType

- Kind: enum

| Value | Description |
|---|---|
| `S3Prefix` |  |
| `ManifestFile` |  |

### ModelSpeculativeDecodingTechnique

- Kind: enum

| Value | Description |
|---|---|
| `EAGLE` |  |

### ModelSpeculativeDecodingTrainingDataSource

- Kind: structure
- Contains information about the training data source for speculative decoding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI that points to the training data for speculative decoding. |
| `S3DataType` | [ModelSpeculativeDecodingS3DataType](shapes-6.md#modelspeculativedecodings3datatype) | yes |  | The type of data stored in the Amazon S3 location. Valid values are `S3Prefix` or `ManifestFile`. |

### ModelStepMetadata

- Kind: structure
- Metadata for Model steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the created model. |

### ModelSummary

- Kind: structure
- Provides summary information about a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model that you want a summary for. |
| `ModelArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model/` | The Amazon Resource Name (ARN) of the model. |
| `CreationTime` | timestamp | yes |  | A timestamp that indicates when the model was created. |

### ModelVariantAction

- Kind: enum

| Value | Description |
|---|---|
| `Retain` |  |
| `Remove` |  |
| `Promote` |  |

### ModelVariantStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Updating` |  |
| `InService` |  |
| `Deleting` |  |
| `Deleted` |  |

### MonitoringAlertActions

- Kind: structure
- A list of alert actions taken in response to an alert going into `InAlert` status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelDashboardIndicator` | [ModelDashboardIndicatorAction](shapes-6.md#modeldashboardindicatoraction) | no |  | An alert action taken to light up an icon on the Model Dashboard when an alert goes into `InAlert` status. |

### MonitoringAlertHistorySortKey

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `Status` |  |

### MonitoringAlertHistorySummary

- Kind: structure
- Provides summary information of an alert's history.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring schedule. |
| `MonitoringAlertName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring alert. |
| `CreationTime` | timestamp | yes |  | A timestamp that indicates when the first alert transition occurred in an alert history. An alert transition can be from status `InAlert` to `OK`, or from `OK` to `InAlert`. |
| `AlertStatus` | [MonitoringAlertStatus](shapes-6.md#monitoringalertstatus) | yes |  | The current alert status of an alert. |

### MonitoringAlertStatus

- Kind: enum

| Value | Description |
|---|---|
| `InAlert` |  |
| `OK` |  |

### MonitoringAlertSummary

- Kind: structure
- Provides summary information about a monitor alert.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringAlertName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring alert. |
| `CreationTime` | timestamp | yes |  | A timestamp that indicates when a monitor alert was created. |
| `LastModifiedTime` | timestamp | yes |  | A timestamp that indicates when a monitor alert was last updated. |
| `AlertStatus` | [MonitoringAlertStatus](shapes-6.md#monitoringalertstatus) | yes |  | The current status of an alert. |
| `DatapointsToAlert` | integer | yes | range 1..100 | Within `EvaluationPeriod`, how many execution failures will raise an alert. |
| `EvaluationPeriod` | integer | yes | range 1..100 | The number of most recent monitoring executions to consider when evaluating alert status. |
| `Actions` | [MonitoringAlertActions](shapes-6.md#monitoringalertactions) | yes |  | A list of alert actions taken in response to an alert going into `InAlert` status. |

### MonitoringAppSpecification

- Kind: structure
- Container image configuration object for the monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageUri` | string | yes | length 0..255; pattern `.*` | The container image to be run by the monitoring job. |
| `ContainerEntrypoint` | list<string> | no | length 1..100 | Specifies the entrypoint for a container used to run the monitoring job. |
| `ContainerArguments` | list<string> | no | length 1..50 | An array of arguments for the container used to run the monitoring job. |
| `RecordPreprocessorSourceUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 URI to a script that is called per row prior to running analysis. It can base64 decode the payload and convert it into a flattened JSON so that the built-in container can use the converted data. Applicable only for the built-in (first party) containers. |
| `PostAnalyticsProcessorSourceUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 URI to a script that is called after analysis has been performed. Applicable only for the built-in (first party) containers. |

### MonitoringBaselineConfig

- Kind: structure
- Configuration for monitoring constraints and monitoring statistics. These baseline resources are compared against the results of the current job from the series of jobs scheduled to collect data periodically.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseliningJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job that performs baselining for the monitoring job. |
| `ConstraintsResource` | [MonitoringConstraintsResource](shapes-6.md#monitoringconstraintsresource) | no |  | The baseline constraint file in Amazon S3 that the current monitoring job should validated against. |
| `StatisticsResource` | [MonitoringStatisticsResource](shapes-6.md#monitoringstatisticsresource) | no |  | The baseline statistics file in Amazon S3 that the current monitoring job should be validated against. |

### MonitoringConstraintsResource

- Kind: structure
- The constraints resource for a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI for the constraints resource. |

### MonitoringCsvDatasetFormat

- Kind: structure
- Represents the CSV dataset format used when running a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Header` | boolean | no |  | Indicates if the CSV data has a header. |

### MonitoringDatasetFormat

- Kind: structure
- Represents the dataset format used when running a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Csv` | [MonitoringCsvDatasetFormat](shapes-6.md#monitoringcsvdatasetformat) | no |  | The CSV dataset used in the monitoring job. |
| `Json` | [MonitoringJsonDatasetFormat](shapes-6.md#monitoringjsondatasetformat) | no |  | The JSON dataset used in the monitoring job |
| `Parquet` | [MonitoringParquetDatasetFormat](shapes-6.md#monitoringparquetdatasetformat) | no |  | The Parquet dataset used in the monitoring job |

### MonitoringExecutionSortKey

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `ScheduledTime` |  |
| `Status` |  |

### MonitoringExecutionSummary

- Kind: structure
- Summary of information about the last monitoring job to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring schedule. |
| `ScheduledTime` | timestamp | yes |  | The time the monitoring job was scheduled. |
| `CreationTime` | timestamp | yes |  | The time at which the monitoring job was created. |
| `LastModifiedTime` | timestamp | yes |  | A timestamp that indicates the last time the monitoring job was modified. |
| `MonitoringExecutionStatus` | [ExecutionStatus](shapes-4.md#executionstatus) | yes |  | The status of the monitoring job. |
| `ProcessingJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the monitoring job. |
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint used to run the monitoring job. |
| `FailureReason` | string | no | length 0..1024 | Contains the reason a monitoring job failed, if it failed. |
| `MonitoringJobDefinitionName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring job. |
| `MonitoringType` | [MonitoringType](shapes-6.md#monitoringtype) | no |  | The type of the monitoring job. |

### MonitoringGroundTruthS3Input

- Kind: structure
- The ground truth labels for the dataset used for the monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | no | length 0..512; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The address of the Amazon S3 location of the ground truth labels. |

### MonitoringJobDefinitionSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### MonitoringJobDefinitionSummary

- Kind: structure
- Summary information about a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringJobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring job. |
| `MonitoringJobDefinitionArn` | string | yes | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the monitoring job. |
| `CreationTime` | timestamp | yes |  | The time that the monitoring job was created. |
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint that the job monitors. |

### MonitoringJsonDatasetFormat

- Kind: structure
- Represents the JSON dataset format used when running a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Line` | boolean | no |  | Indicates if the file should be read as a JSON object per line. |

### MonitoringParquetDatasetFormat

- Kind: structure
- Represents the Parquet dataset format used when running a monitoring job.

(no members)

### MonitoringProblemType

- Kind: enum

| Value | Description |
|---|---|
| `BinaryClassification` |  |
| `MulticlassClassification` |  |
| `Regression` |  |

### MonitoringScheduleSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### MonitoringStatisticsResource

- Kind: structure
- The statistics resource for a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI for the statistics resource. |

### MonitoringStoppingCondition

- Kind: structure
- A time limit for how long the monitoring job is allowed to run before stopping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRuntimeInSeconds` | integer | yes | range 1..86400 | The maximum runtime allowed in seconds.<br>Note:<br>The `MaxRuntimeInSeconds` cannot exceed the frequency of the job. For data quality and model explainability, this can be up to 3600 seconds for an hourly schedule. For model bias and model quality hourly schedules, this can be up to 1800 seconds. |

### MonitoringType

- Kind: enum

| Value | Description |
|---|---|
| `DataQuality` |  |
| `ModelQuality` |  |
| `ModelBias` |  |
| `ModelExplainability` |  |

### MoveClusterNodeLogicalIdsError

- Kind: structure
- Describes why a node, identified by its `NodeLogicalId`, could not be moved in a `MoveClusterNodes` request. Contains the `NodeLogicalId`, an error code, and an error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [MoveClusterNodesErrorCode](shapes-6.md#moveclusternodeserrorcode) | yes |  | The error code associated with the error encountered when moving the node. The error code is one of the following values:<br>- `NodeIdNotFound`: The node does not exist in the source instance group.<br>- `InvalidNodeStatus`: The node is not in a state that allows the move. For example, the node is not `Running`, is not in a subnet of the target instance group, or has an attached Amazon EBS volume that you must detach first.<br>- `NodeIdInUse`: Another operation is already in progress for this node. Wait for the operation to complete before retrying.<br>- `NodeInstanceTypeMismatch`: The target instance group does not support the node's instance type. |
| `Message` | string | yes |  | A human-readable message describing the error encountered when moving the node. |
| `NodeLogicalId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | The `NodeLogicalId` of the node that could not be moved. |

### MoveClusterNodesError

- Kind: structure
- Describes why a node, identified by its instance ID, could not be moved in a `MoveClusterNodes` request. Contains the instance ID, an error code, and an error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [MoveClusterNodesErrorCode](shapes-6.md#moveclusternodeserrorcode) | yes |  | The error code associated with the error encountered when moving the node. The error code is one of the following values:<br>- `NodeIdNotFound`: The node does not exist in the source instance group.<br>- `InvalidNodeStatus`: The node is not in a state that allows the move. For example, the node is not `Running`, is not in a subnet of the target instance group, or has an attached Amazon EBS volume that you must detach first.<br>- `NodeIdInUse`: Another operation is already in progress for this node. Wait for the operation to complete before retrying.<br>- `NodeInstanceTypeMismatch`: The target instance group does not support the node's instance type. |
| `Message` | string | yes |  | A human-readable message describing the error encountered when moving the node. |
| `NodeId` | string | yes | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The instance ID of the node that could not be moved. |

### MoveClusterNodesErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `NodeIdNotFound` |  |
| `InvalidNodeStatus` |  |
| `NodeIdInUse` |  |
| `NodeInstanceTypeMismatch` |  |

### MultiModelConfig

- Kind: structure
- Specifies additional configuration for hosting multi-model endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCacheSetting` | [ModelCacheSetting](shapes-6.md#modelcachesetting) | no |  | Whether to cache models for a multi-model endpoint. By default, multi-model endpoints cache models so that a model does not have to be loaded into memory each time it is invoked. Some use cases do not benefit from model caching. For example, if an endpoint hosts a large number of models that are each invoked infrequently, the endpoint might perform better if you disable model caching. To disable model caching, set the value of this parameter to `Disabled`. |

### NeoVpcConfig

- Kind: structure
- The [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) configuration object that specifies the VPC that you want the compilation jobs to connect to. For more information on controlling access to your Amazon S3 buckets used for compilation job, see [Give Amazon SageMaker AI Compilation Jobs Access to Resources in Your Amazon VPC](https://docs.aws.amazon.com/sagemaker/latest/dg/neo-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The VPC security group IDs. IDs have the form of `sg-xxxxxxxx`. Specify the security groups for the VPC that is specified in the `Subnets` field. |
| `Subnets` | list<string> | yes | length 1..16 | The ID of the subnets in the VPC that you want to connect the compilation job to for accessing the model in Amazon S3. |

### NodeAdditionResult

- Kind: structure
- Information about a node that was successfully added to the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeLogicalId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | A unique identifier assigned to the node that can be used to track its provisioning status through the `DescribeClusterNode` operation. |
| `InstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group to which the node was added. |
| `Status` | [ClusterInstanceStatus](shapes-2.md#clusterinstancestatus) | yes |  | The current status of the node. Possible values include `Pending`, `Running`, `Failed`, `ShuttingDown`, `SystemUpdating`, `DeepHealthCheckInProgress`, and `NotFound`. |
| `AvailabilityZones` | list<string> | no | length 1..10 | The availability zones associated with the successfully added node. |
| `InstanceTypes` | list<[ClusterInstanceType](shapes-2.md#clusterinstancetype)> | no | length 1..20 | The instance types associated with the successfully added node. |

### NodeUnavailabilityType

- Kind: enum

| Value | Description |
|---|---|
| `INSTANCE_COUNT` |  |
| `CAPACITY_PERCENTAGE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- In `ModelMonitorSampling.MaxRecords`, the model is inconsistent with itself: the description says "Valid values are from 1 to 5000" but the `smithy.api#range` trait of the target shape is 1..10000. Both are kept as published.

## Related

- [README](README.md)
