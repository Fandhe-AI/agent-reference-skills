---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 20/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJob`

- Represents a job that runs periodically to monitor the deployed models in an endpoint. It will analyze the logged training & prediction data to detect any abnormal behaviors.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJobLatestMonitoringPipelineMetadata`

- All metadata of most recent monitoring pipelines.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringObjectiveConfig`

- ModelDeploymentMonitoringObjectiveConfig contains the pair of deployed_model_id to ModelMonitoringObjectiveConfig.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringScheduleConfig`

- The config for scheduling monitoring job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluation`

- A collection of metrics calculated by comparing Model's predictions on all of the test data against annotations from the test data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationBiasConfig`

- Configuration for bias detection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationModelEvaluationExplanationSpec`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationSlice`

- A collection of metrics calculated by comparing Model's predictions on a slice of the test data against ground truth annotations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSlice`

- Definition of a slice.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpec`

- Specification for how the data should be sliced.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecRange`

- A range of values for slice(s). `low` is inclusive, `high` is exclusive.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecSliceConfig`

- Specification message containing the config for this SliceSpec. When `kind` is selected as `value` and/or `range`, only a single slice will be computed. When `all_values` is present, a separate slice will be computed for each possible label/value for the corresponding key in `config`. Examples, with feature zip_code with values 12345, 23334, 88888 and feature country with values "US", "Canada", "Mexico" in the dataset: Example 1: { "zip_code": { "value": { "float_value": 12345.0 } } } A single slice for any data with zip_code 12345 in the dataset. Example 2: { "zip_code": { "range": { "low": 12345, "high": 20000 } } } A single slice containing data where the zip_codes between 12345 and 20000 For this example, data with the zip_code of 12345 will be in this slice. Example 3: { "zip_code": { "range": { "low": 10000, "high": 20000 } }, "country": { "value": { "string_value": "US" } } } A single slice containing data where the zip_codes between 10000 and 20000 has the country "US". For this example, data with the zip_code of 12345 and country "US" will be in this slice. Example 4: { "country": {"all_values": { "value": true } } } Three slices are computed, one for each unique country in the dataset. Example 5: { "country": { "all_values": { "value": true } }, "zip_code": { "value": { "float_value": 12345.0 } } } Three slices are computed, one for each unique country in the dataset where the zip_code is also 12345. For this example, data with zip_code 12345 and country "US" will be in one slice, zip_code 12345 and country "Canada" in another slice, and zip_code 12345 and country "Mexico" in another slice, totaling 3 slices.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecValue`

- Single value that supports strings and floats.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelExplanation`

- Aggregated explanation metrics for a Model over a set of instances.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelExportFormat`

- Represents export format supported by the Model. All formats export to Google Cloud Storage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelGardenSource`

- Contains information about the source of the models generated from Model Garden.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitor`

- Vertex AI Model Monitoring Service serves as a central hub for the analysis and visualization of data quality and performance related to models. ModelMonitor stands as a top level resource for overseeing your model monitoring tasks.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitorModelMonitoringTarget`

- The monitoring target refers to the entity that is subject to analysis. e.g. Vertex AI Model version.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitorModelMonitoringTargetVertexModelSource`

- Model in Vertex AI Model Registry.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlert`

- Represents a single monitoring alert. This is currently used in the SearchModelMonitoringAlerts api, thus the alert wrapped in this message belongs to the resource asked in the request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition`

- Monitoring alert triggered condition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfig`

- The alert config for model monitoring.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfigEmailAlertConfig`

- The config for email alert.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringAnomaly`

- Represents a single model monitoring anomaly.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringAnomalyTabularAnomaly`

- Tabular anomaly details.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringConfig`

- The model monitoring configuration used for Batch Prediction Job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringInput`

- Model monitoring data input spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputBatchPredictionOutput`

- Data from Vertex AI Batch prediction job output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDataset`

- Input dataset spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDatasetModelMonitoringBigQuerySource`

- Dataset spec for data sotred in BigQuery.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDatasetModelMonitoringGcsSource`

- Dataset spec for data stored in Google Cloud Storage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputTimeOffset`

- Time offset setting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputVertexEndpointLogs`

- Data from Vertex AI Endpoint request response logging.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringJob`

- Represents a model monitoring job that analyze dataset using different monitoring algorithm.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringJobExecutionDetail`

- Represent the execution details of the job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringJobExecutionDetailProcessedDataset`

- Processed dataset information.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpec`

- Notification spec(email, notification channel) for model monitoring statistics/alerts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpecEmailConfig`

- The config for email alerts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpecNotificationChannelConfig`

- Google Cloud Notification Channel config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfig`

- The objective configuration for model monitoring, including the information needed to detect anomalies for one particular model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigExplanationConfig`

- The config for integrating with Vertex Explainable AI. Only applicable if the Model has explanation_spec populated.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigExplanationConfigExplanationBaseline`

- Output from BatchPredictionJob for Model Monitoring baseline dataset, which can be used to generate baseline attribution scores.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigPredictionDriftDetectionConfig`

- The config for Prediction data drift detection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigTrainingDataset`

- Training Dataset information.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigTrainingPredictionSkewDetectionConfig`

- The config for Training & Prediction data skew detection. It specifies the training dataset sources and the skew detection parameters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpec`

- Monitoring objectives spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecDataDriftSpec`

- Data drift monitoring spec. Data drift measures the distribution distance between the current dataset and a baseline dataset. A typical use case is to detect data drift between the recent production serving dataset and the training dataset, or to compare the recent production dataset with a dataset from a previous period.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecFeatureAttributionSpec`

- Feature attribution monitoring spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecTabularObjective`

- Tabular monitoring objective.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringOutputSpec`

- Specification for the export destination of monitoring results, including metrics, logs, etc.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringSchema`

- The Model Monitoring Schema definition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringSchemaFieldSchema`

- Schema field definition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringSpec`

- Monitoring monitoring job spec. It outlines the specifications for monitoring objectives, notifications, and result exports.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringStats`

- Represents the collection of statistics for a metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsAnomalies`

- Statistics and anomalies generated by Model Monitoring.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsAnomaliesFeatureHistoricStatsAnomalies`

- Historical Stats (and Anomalies) for a specific Feature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPoint`

- Represents a single statistics data point.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPointTypedValue`

- Typed value of the statistics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPointTypedValueDistributionDataValue`

- Summary statistics for a population of values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelMonitoringTabularStats`

- A collection of data points that describes the time-varying values of a tabular metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelOriginalModelInfo`

- Contains information about the original Model if this Model is a copy.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelSourceInfo`

- Detail description of the source information of the model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ModelVersionCheckpoint`

- Describes the machine learning model version checkpoint.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MonitoredAgent`

- Represents a monitored agent in a specific Location.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MoveArtifactRequest`

- Request for ArtifactService.MoveArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MoveArtifactResponse`

- Response for ArtifactService.MoveArtifact.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1MultiSpeakerVoiceConfig`

- Configuration for a multi-speaker text-to-speech request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MutateDeployedIndexOperationMetadata`

- Runtime operation information for IndexEndpointService.MutateDeployedIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MutateDeployedIndexResponse`

- Response message for IndexEndpointService.MutateDeployedIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MutateDeployedModelOperationMetadata`

- Runtime operation information for EndpointService.MutateDeployedModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MutateDeployedModelRequest`

- Request message for EndpointService.MutateDeployedModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1MutateDeployedModelResponse`

- Response message for EndpointService.MutateDeployedModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJob`

- Represents a Neural Architecture Search (NAS) job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJobOutput`

- Represents a uCAIP NasJob output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJobOutputMultiTrialJobOutput`

- The output of a multi-trial Neural Architecture Search (NAS) jobs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJobSpec`

- Represents the spec of a NasJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpec`

- The spec of multi-trial Neural Architecture Search (NAS).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecMetricSpec`

- Represents a metric to optimize.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecSearchTrialSpec`

- Represent spec for search trials.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecTrainTrialSpec`

- Represent spec for train trials.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasTrial`

- Represents a uCAIP NasJob trial.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NasTrialDetail`

- Represents a NasTrial details along with its parameters. If there is a corresponding train NasTrial, the train NasTrial is also returned.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborQuery`

- A query to find a number of similar entities.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryEmbedding`

- The embedding vector.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryNumericFilter`

- Numeric filter is used to search a subset of the entities by using boolean rules on numeric columns. For example: Database Point 0: {name: "a" value_int: 42} {name: "b" value_float: 1.0} Database Point 1: {name: "a" value_int: 10} {name: "b" value_float: 2.0} Database Point 2: {name: "a" value_int: -1} {name: "b" value_float: 3.0} Query: {name: "a" value_int: 12 operator: LESS} // Matches Point 1, 2 {name: "b" value_float: 2.0 operator: EQUAL} // Matches Point 1
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryParameters`

- Parameters that can be overrided in each query to tune query latency and recall.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryStringFilter`

- String filter is used to search a subset of the entities by using boolean rules on string columns. For example: if a query specifies string filter with 'name = color, allow_tokens = {red, blue}, deny_tokens = {purple}',' then that query will match entities that are red or blue, but if those points are also purple, then they will be excluded even if they are red/blue. Only string filter is supported for now, numeric filter will be supported in the near future.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadata`

- Runtime operation metadata with regard to Matching Engine Index.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadataContentValidationStats`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadataRecordError`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighbors`

- Nearest neighbors for one query.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NearestNeighborsNeighbor`

- A neighbor of the query vector.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Neighbor`

- Neighbors for example-based explanations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NetworkSpec`

- Network spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NfsMount`

- Represents a mount configuration for Network File System (NFS) to mount.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NlCriteria`

- An automated natural-language criterion evaluated by an autorater/agent. Wrapped in a message (rather than a bare string) so evaluation parameters (e.g. model, temperature, language) can be added without a breaking change.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookEucConfig`

- The euc configuration of NotebookRuntimeTemplate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJob`

- NotebookExecutionJob represents an instance of a notebook execution.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobCustomEnvironmentSpec`

- Compute configuration to use for an execution job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobCustomEnvironmentSpecShieldedInstanceConfig`

- A set of Shielded VM options for the execution VM. Mirrors `google.cloud.notebooks.v2.ShieldedInstanceConfig`. See https://cloud.google.com/compute/docs/instances/modifying-shielded-vm.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobDataformRepositorySource`

- The Dataform Repository containing the input notebook.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobDirectNotebookSource`

- The content of the input notebook in ipynb format.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobGcsNotebookSource`

- The Cloud Storage uri for the input notebook.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntime`

- Configuration for a Workbench Instances-based environment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntimeContainerImage`

- The definition of a user-provided container image to run the notebook execution in. Mirrors `google.cloud.notebooks.v2.ContainerImage`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntimeVmImage`

- The definition of a Compute Engine VM image to run the notebook execution on. Mirrors `google.cloud.notebooks.v2.VmImage`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookIdleShutdownConfig`

- The idle shutdown configuration of NotebookRuntimeTemplate, which contains the idle_timeout as required field.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookReservationAffinity`

- Notebook Reservation Affinity for consuming Zonal reservation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookRuntime`

- A runtime is a virtual machine allocated to a particular user for a particular Notebook file on temporary basis with lifetime. Default runtimes have a lifetime of 18 hours, while custom runtimes last for 6 months from their creation or last upgrade.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate`

- A template that specifies runtime configurations such as machine type, runtime version, network configurations, etc. Multiple runtimes can be created from a runtime template.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookRuntimeTemplateRef`

- Points to a NotebookRuntimeTemplateRef.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1NotebookSoftwareConfig`

- Notebook Software Config. This is passed to the backend when user makes software configurations in UI.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ObservabilityConfig`

- Observability settings for one agent's sessions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OmniHyperParameters`

- Hyperparameters for Omni LoRA tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OmniLoraTuningSpec`

- Tuning Spec for Omni LoRA Model Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OneOffSchedule`

- A one-off (single) run trigger.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluator`

- An OnlineEvaluator contains the configuration for an Online Evaluation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservability`

- Data source for the OnlineEvaluator, based on Google Cloud Observability stack (Cloud Trace & Cloud Logging).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate`

- Defines a predicate for filtering based on a numeric value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityOpenTelemetry`

- Configuration for data source following OpenTelemetry.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScope`

- If chosen, the online evaluator will evaluate sessions matching specified `filter`. A session is a group of traces with a common `gen_ai.conversation.id`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScopeInactivityTrigger`

- Configuration for inactivity based session completion.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScopePredicate`

- Defines a single filter predicate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityStringPredicate`

- Defines a predicate for filtering based on a string value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityTraceScope`

- If chosen, the online evaluator will evaluate single traces matching specified `filter`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityTraceScopePredicate`

- Defines a single filter predicate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorConfig`

- Configuration for sampling behavior of the OnlineEvaluator. The OnlineEvaluator runs at a fixed interval of 10 minutes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorConfigRandomSampling`

- Configuration for random sampling.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorStateDetails`

- Contains additional information about the state of the OnlineEvaluator.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OptimizePromptRequest`

- Request message for GenAiTuningService.OptimizePrompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OptimizePromptResponse`

- Response message for GenAiTuningService.OptimizePrompt
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OutputConfig`

- Config for evaluation output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OutputFieldSpec`

- Specifies the properties of a single field that are included in each generated synthetic example. This helps the model understand what kind of data to generate for each field.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1OutputInfo`

- Describes the info for output of EvaluationService.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PSCAutomationConfig`

- PSC config that is used to automatically create PSC endpoints in the user projects.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseMetricInput`

- Input for pairwise metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseMetricInstance`

- Pairwise metric instance. Usually one instance corresponds to one row in an evaluation dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseMetricResult`

- Spec for pairwise metric result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseMetricSpec`

- Spec for pairwise metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityInput`

- Input for pairwise question answering quality metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityInstance`

- Spec for pairwise question answering quality instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityResult`

- Spec for pairwise question answering quality result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualitySpec`

- Spec for pairwise question answering quality score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityInput`

- Input for pairwise summarization quality metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityInstance`

- Spec for pairwise summarization quality instance.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJob`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "analysisInstanceSchemaUri": "string",
  "bigqueryTables": "array<GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringBigQueryTable>",
  "createTime": "string (google-datetime)",
  "displayName": "string",
  "enableMonitoringPipelineLogs": "boolean",
  "encryptionSpec": "GoogleCloudAiplatformV1beta1EncryptionSpec",
  "endpoint": "string",
  "error": "GoogleRpcStatus",
  "labels": "map<string, string>",
  "latestMonitoringPipelineMetadata": "GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJobLatestMonitoringPipelineMetadata",
  "logTtl": "string (google-duration)",
  "loggingSamplingStrategy": "GoogleCloudAiplatformV1beta1SamplingStrategy",
  "modelDeploymentMonitoringObjectiveConfigs": "array<GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringObjectiveConfig>",
  "modelDeploymentMonitoringScheduleConfig": "GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringScheduleConfig",
  "modelMonitoringAlertConfig": "GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfig",
  "name": "string",
  "nextScheduleTime": "string (google-datetime)",
  "predictInstanceSchemaUri": "string",
  "samplePredictInstance": "any",
  "satisfiesPzi": "boolean",
  "satisfiesPzs": "boolean",
  "scheduleState": "string enum",
  "state": "string enum",
  "statsAnomaliesBaseDirectory": "GoogleCloudAiplatformV1beta1GcsDestination",
  "updateTime": "string (google-datetime)"
}
```

### Example `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJob` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `DISPLAY_NAME`; replace it with your value.

```json
{
  "analysisInstanceSchemaUri": "",
  "bigqueryTables": [],
  "createTime": "",
  "displayName": "DISPLAY_NAME",
  "enableMonitoringPipelineLogs": false,
  "encryptionSpec": {},
  "endpoint": "ENDPOINT",
  "error": {},
  "labels": {},
  "latestMonitoringPipelineMetadata": {},
  "logTtl": "0s",
  "loggingSamplingStrategy": {},
  "modelDeploymentMonitoringObjectiveConfigs": [],
  "modelDeploymentMonitoringScheduleConfig": {},
  "modelMonitoringAlertConfig": {},
  "name": "",
  "nextScheduleTime": "",
  "predictInstanceSchemaUri": "",
  "samplePredictInstance": null,
  "satisfiesPzi": false,
  "satisfiesPzs": false,
  "scheduleState": "MONITORING_SCHEDULE_STATE_UNSPECIFIED",
  "state": "JOB_STATE_UNSPECIFIED",
  "statsAnomaliesBaseDirectory": {},
  "updateTime": ""
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJob` fields

| Field | Type | Description |
|---|---|---|
| `analysisInstanceSchemaUri` | string | YAML schema file uri describing the format of a single instance that you want Tensorflow Data Validation (TFDV) to analyze. If this field is empty, all the feature data types are inferred from predict_instance_schema_uri, meaning that TFDV will use the data in the exact format(data type) as prediction request/response. If there are any data type differences between predict instance and TFDV instance, this field can be used to override the schema. For models trained with Vertex AI, this field must be set as all the fields in predict instance formatted as string. |
| `bigqueryTables` | `array<GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringBigQueryTable>` | Output only. The created bigquery tables for the job under customer project. Customer could do their own query & analysis. There could be 4 log tables in maximum: 1. Training data logging predict request/response 2. Serving data logging predict request/response |
| `createTime` | string (google-datetime) | Output only. Timestamp when this ModelDeploymentMonitoringJob was created. |
| `displayName` | string | Required. The user-defined name of the ModelDeploymentMonitoringJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. Display name of a ModelDeploymentMonitoringJob. |
| `enableMonitoringPipelineLogs` | boolean | If true, the scheduled monitoring pipeline logs are sent to Google Cloud Logging, including pipeline status and anomalies detected. Please note the logs incur cost, which are subject to Cloud Logging pricing (https://cloud.google.com/logging#pricing). |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a ModelDeploymentMonitoringJob. If set, this ModelDeploymentMonitoringJob and all sub-resources of this ModelDeploymentMonitoringJob will be secured by this key. |
| `endpoint` | string | Required. Endpoint resource name. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `error` | GoogleRpcStatus | Output only. Only populated when the job's state is `JOB_STATE_FAILED` or `JOB_STATE_CANCELLED`. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your ModelDeploymentMonitoringJob. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `latestMonitoringPipelineMetadata` | GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJobLatestMonitoringPipelineMetadata | Output only. Latest triggered monitoring pipeline metadata. |
| `logTtl` | string (google-duration) | The TTL of BigQuery tables in user projects which stores logs. A day is the basic unit of the TTL and we take the ceil of TTL/86400(a day). e.g. { second: 3600} indicates ttl = 1 day. |
| `loggingSamplingStrategy` | GoogleCloudAiplatformV1beta1SamplingStrategy | Required. Sample Strategy for logging. |
| `modelDeploymentMonitoringObjectiveConfigs` | `array<GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringObjectiveConfig>` | Required. The config for monitoring objectives. This is a per DeployedModel config. Each DeployedModel needs to be configured separately. |
| `modelDeploymentMonitoringScheduleConfig` | GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringScheduleConfig | Required. Schedule config for running the monitoring job. |
| `modelMonitoringAlertConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfig | Alert config for model monitoring. |
| `name` | string | Output only. Resource name of a ModelDeploymentMonitoringJob. |
| `nextScheduleTime` | string (google-datetime) | Output only. Timestamp when this monitoring pipeline will be scheduled to run for the next round. |
| `predictInstanceSchemaUri` | string | YAML schema file uri describing the format of a single instance, which are given to format this Endpoint's prediction (and explanation). If not set, we will generate predict schema from collected predict requests. |
| `samplePredictInstance` | any | Sample Predict instance, same format as PredictRequest.instances, this can be set as a replacement of ModelDeploymentMonitoringJob.predict_instance_schema_uri. If not set, we will generate predict schema from collected predict requests. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `scheduleState` | string enum | Output only. Schedule state when the monitoring job is in Running state. Values: `MONITORING_SCHEDULE_STATE_UNSPECIFIED`, `PENDING`, `OFFLINE`, `RUNNING`. |
| `state` | string enum | Output only. The detailed state of the monitoring job. When the job is still creating, the state will be 'PENDING'. Once the job is successfully created, the state will be 'RUNNING'. Pause the job, the state will be 'PAUSED'. Resume the job, the state will return to 'RUNNING'. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `statsAnomaliesBaseDirectory` | GoogleCloudAiplatformV1beta1GcsDestination | Stats anomalies base folder path. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this ModelDeploymentMonitoringJob was updated most recently. |

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringJobLatestMonitoringPipelineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `runTime` | string (google-datetime) | The time that most recent monitoring pipelines that is related to this run. |
| `status` | GoogleRpcStatus | The status of the most recent monitoring pipeline. |

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringObjectiveConfig` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | The DeployedModel ID of the objective config. |
| `objectiveConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfig | The objective config of for the modelmonitoring job of this deployed model. |

### `GoogleCloudAiplatformV1beta1ModelDeploymentMonitoringScheduleConfig` fields

| Field | Type | Description |
|---|---|---|
| `monitorInterval` | string (google-duration) | Required. The model monitoring job scheduling interval. It will be rounded up to next full hour. This defines how often the monitoring jobs are triggered. |
| `monitorWindow` | string (google-duration) | The time window of the prediction data being included in each prediction dataset. This window specifies how long the data should be collected from historical model results for each run. If not set, ModelDeploymentMonitoringScheduleConfig.monitor_interval will be used. e.g. If currently the cutoff time is 2022-01-08 14:30:00 and the monitor_window is set to be 3600, then data from 2022-01-08 13:30:00 to 2022-01-08 14:30:00 will be retrieved and aggregated to calculate the monitoring statistics. |

### `GoogleCloudAiplatformV1beta1ModelEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `biasConfigs` | GoogleCloudAiplatformV1beta1ModelEvaluationBiasConfig | Specify the configuration for bias detection. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this ModelEvaluation was created. |
| `displayName` | string | The display name of the ModelEvaluation. |
| `explanationSpecs` | `array<GoogleCloudAiplatformV1beta1ModelEvaluationModelEvaluationExplanationSpec>` | Describes the values of ExplanationSpec that are used for explaining the predicted values on the evaluated data. |
| `metadata` | any | The metadata of the ModelEvaluation. For the ModelEvaluation uploaded from Managed Pipeline, metadata contains a structured value with keys of "pipeline_job_id", "evaluation_dataset_type", "evaluation_dataset_path", "row_based_metrics_path". |
| `metrics` | any | Evaluation metrics of the Model. The schema of the metrics is stored in metrics_schema_uri |
| `metricsSchemaUri` | string | Points to a YAML file stored on Google Cloud Storage describing the metrics of this ModelEvaluation. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). |
| `modelExplanation` | GoogleCloudAiplatformV1beta1ModelExplanation | Aggregated explanation metrics for the Model's prediction output over the data this ModelEvaluation uses. This field is populated only if the Model is evaluated with explanations, and only for AutoML tabular Models. |
| `name` | string | Output only. The resource name of the ModelEvaluation. |
| `sliceDimensions` | `array<string>` | All possible dimensions of ModelEvaluationSlices. The dimensions can be used as the filter of the ModelService.ListModelEvaluationSlices request, in the form of `slice.dimension = `. |

### `GoogleCloudAiplatformV1beta1ModelEvaluationBiasConfig` fields

| Field | Type | Description |
|---|---|---|
| `biasSlices` | GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpec | Specification for how the data should be sliced for bias. It contains a list of slices, with limitation of two slices. The first slice of data will be the slice_a. The second slice in the list (slice_b) will be compared against the first slice. If only a single slice is provided, then slice_a will be compared against "not slice_a". Below are examples with feature "education" with value "low", "medium", "high" in the dataset: Example 1: bias_slices = \[{'education': 'low'}\] A single slice provided. In this case, slice_a is the collection of data with 'education' equals 'low', and slice_b is the collection of data with 'education' equals 'medium' or 'high'. Example 2: bias_slices = \[{'education': 'low'}, {'education': 'high'}\] Two slices provided. In this case, slice_a is the collection of data with 'education' equals 'low', and slice_b is the collection of data with 'education' equals 'high'. |
| `labels` | `array<string>` | Positive labels selection on the target field. |

### `GoogleCloudAiplatformV1beta1ModelEvaluationModelEvaluationExplanationSpec` fields

| Field | Type | Description |
|---|---|---|
| `explanationSpec` | GoogleCloudAiplatformV1beta1ExplanationSpec | Explanation spec details. |
| `explanationType` | string | Explanation type. For AutoML Image Classification models, possible values are: \* `image-integrated-gradients` \* `image-xrai` |

### `GoogleCloudAiplatformV1beta1ModelEvaluationSlice` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this ModelEvaluationSlice was created. |
| `metrics` | any | Output only. Sliced evaluation metrics of the Model. The schema of the metrics is stored in metrics_schema_uri |
| `metricsSchemaUri` | string | Output only. Points to a YAML file stored on Google Cloud Storage describing the metrics of this ModelEvaluationSlice. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). |
| `modelExplanation` | GoogleCloudAiplatformV1beta1ModelExplanation | Output only. Aggregated explanation metrics for the Model's prediction output over the data this ModelEvaluation uses. This field is populated only if the Model is evaluated with explanations, and only for tabular Models. |
| `name` | string | Output only. The resource name of the ModelEvaluationSlice. |
| `slice` | GoogleCloudAiplatformV1beta1ModelEvaluationSliceSlice | Output only. The slice of the test data that is used to evaluate the Model. |

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSlice` fields

| Field | Type | Description |
|---|---|---|
| `dimension` | string | Output only. The dimension of the slice. Well-known dimensions are: \* `annotationSpec`: This slice is on the test data that has either ground truth or prediction with AnnotationSpec.display_name equals to value. \* `slice`: This slice is a user customized slice defined by its SliceSpec. |
| `sliceSpec` | GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpec | Output only. Specification for how the data was sliced. |
| `value` | string | Output only. The value of the dimension in this slice. |

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpec` fields

| Field | Type | Description |
|---|---|---|
| `configs` | `map<string, GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecSliceConfig>` | Mapping configuration for this SliceSpec. The key is the name of the feature. By default, the key will be prefixed by "instance" as a dictionary prefix for Vertex Batch Predictions output format. |

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecRange` fields

| Field | Type | Description |
|---|---|---|
| `high` | number (float) | Exclusive high value for the range. |
| `low` | number (float) | Inclusive low value for the range. |

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecSliceConfig` fields

| Field | Type | Description |
|---|---|---|
| `allValues` | boolean | If all_values is set to true, then all possible labels of the keyed feature will have another slice computed. Example: `{"all_values":{"value":true}}` |
| `range` | GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecRange | A range of values for a numerical feature. Example: `{"range":{"low":10000.0,"high":50000.0}}` will capture 12345 and 23334 in the slice. |
| `value` | GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecValue | A unique specific value for a given feature. Example: `{ "value": { "string_value": "12345" } }` |

### `GoogleCloudAiplatformV1beta1ModelEvaluationSliceSliceSliceSpecValue` fields

| Field | Type | Description |
|---|---|---|
| `floatValue` | number (float) | Float type. |
| `stringValue` | string | String type. |

### `GoogleCloudAiplatformV1beta1ModelExplanation` fields

| Field | Type | Description |
|---|---|---|
| `meanAttributions` | `array<GoogleCloudAiplatformV1beta1Attribution>` | Output only. Aggregated attributions explaining the Model's prediction outputs over the set of instances. The attributions are grouped by outputs. For Models that predict only one output, such as regression Models that predict only one score, there is only one attibution that explains the predicted output. For Models that predict multiple outputs, such as multiclass Models that predict multiple classes, each element explains one specific item. Attribution.output_index can be used to identify which output this attribution is explaining. The baselineOutputValue, instanceOutputValue and featureAttributions fields are averaged over the test data. NOTE: Currently AutoML tabular classification Models produce only one attribution, which averages attributions over all the classes it predicts. Attribution.approximation_error is not populated. |

### `GoogleCloudAiplatformV1beta1ModelExportFormat` fields

| Field | Type | Description |
|---|---|---|
| `exportableContents` | `array<string enum>` | Output only. The content of this Model that may be exported. Values: `EXPORTABLE_CONTENT_UNSPECIFIED`, `ARTIFACT`, `IMAGE`. |
| `id` | string | Output only. The ID of the export format. The possible format IDs are: \* `tflite` Used for Android mobile devices. \* `edgetpu-tflite` Used for Edge TPU (https://cloud.google.com/edge-tpu/) devices. \* `tf-saved-model` A tensorflow model in SavedModel format. \* `tf-js` A TensorFlow.js (https://www.tensorflow.org/js) model that can be used in the browser and in Node.js using JavaScript. \* `core-ml` Used for iOS mobile devices. \* `custom-trained` A Model that was uploaded or trained by custom code. \* `genie` A tuned Model Garden model. |

### `GoogleCloudAiplatformV1beta1ModelGardenSource` fields

| Field | Type | Description |
|---|---|---|
| `publicModelName` | string | Required. The model garden source model resource name. |
| `skipHfModelCache` | boolean | Optional. Whether to avoid pulling the model from the HF cache. |
| `versionId` | string | Optional. The model garden source model version ID. |

### `GoogleCloudAiplatformV1beta1ModelMonitor` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this ModelMonitor was created. |
| `displayName` | string | The display name of the ModelMonitor. The name can be up to 128 characters long and can consist of any UTF-8. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a ModelMonitor. If set, this ModelMonitor and all sub-resources of this ModelMonitor will be secured by this key. |
| `explanationSpec` | GoogleCloudAiplatformV1beta1ExplanationSpec | Optional model explanation spec. It is used for feature attribution monitoring. |
| `modelMonitoringSchema` | GoogleCloudAiplatformV1beta1ModelMonitoringSchema | Monitoring Schema is to specify the model's features, prediction outputs and ground truth properties. It is used to extract pertinent data from the dataset and to process features based on their properties. Make sure that the schema aligns with your dataset, if it does not, we will be unable to extract data from the dataset. It is required for most models, but optional for Vertex AI AutoML Tables unless the schem information is not available. |
| `modelMonitoringTarget` | GoogleCloudAiplatformV1beta1ModelMonitorModelMonitoringTarget | The entity that is subject to analysis. Currently only models in Vertex AI Model Registry are supported. If you want to analyze the model which is outside the Vertex AI, you could register a model in Vertex AI Model Registry using just a display name. |
| `name` | string | Immutable. Resource name of the ModelMonitor. Format: `projects/{project}/locations/{location}/modelMonitors/{model_monitor}`. |
| `notificationSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpec | Optional default notification spec, it can be overridden in the ModelMonitoringJob notification spec. |
| `outputSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringOutputSpec | Optional default monitoring metrics/logs export spec, it can be overridden in the ModelMonitoringJob output spec. If not specified, a default Google Cloud Storage bucket will be created under your project. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `tabularObjective` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecTabularObjective | Optional default tabular model monitoring objective. |
| `trainingDataset` | GoogleCloudAiplatformV1beta1ModelMonitoringInput | Optional training dataset used to train the model. It can serve as a reference dataset to identify changes in production. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this ModelMonitor was updated most recently. |

### `GoogleCloudAiplatformV1beta1ModelMonitorModelMonitoringTarget` fields

| Field | Type | Description |
|---|---|---|
| `vertexModel` | GoogleCloudAiplatformV1beta1ModelMonitorModelMonitoringTargetVertexModelSource | Model in Vertex AI Model Registry. |

### `GoogleCloudAiplatformV1beta1ModelMonitorModelMonitoringTargetVertexModelSource` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model resource name. Format: projects/{project}/locations/{location}/models/{model}. |
| `modelVersionId` | string | Model version id. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlert` fields

| Field | Type | Description |
|---|---|---|
| `alertTime` | string (google-datetime) | Alert creation time. |
| `anomaly` | GoogleCloudAiplatformV1beta1ModelMonitoringAnomaly | Anomaly details. |
| `objectiveType` | string | One of the supported monitoring objectives: `raw-feature-drift` `prediction-output-drift` `feature-attribution` |
| `statsName` | string | The stats name. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition` fields

| Field | Type | Description |
|---|---|---|
| `threshold` | number (double) | A condition that compares a stats value against a threshold. Alert will be triggered if value above the threshold. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfig` fields

| Field | Type | Description |
|---|---|---|
| `emailAlertConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfigEmailAlertConfig | Email alert config. |
| `enableLogging` | boolean | Dump the anomalies to Cloud Logging. The anomalies will be put to json payload encoded from proto ModelMonitoringStatsAnomalies. This can be further synced to Pub/Sub or any other services supported by Cloud Logging. |
| `notificationChannels` | `array<string>` | Resource names of the NotificationChannels to send alert. Must be of the format `projects//notificationChannels/` |

### `GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfigEmailAlertConfig` fields

| Field | Type | Description |
|---|---|---|
| `userEmails` | `array<string>` | The email addresses to send the alert. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringAnomaly` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string | Algorithm used to calculated the metrics, eg: jensen_shannon_divergence, l_infinity. |
| `modelMonitoringJob` | string | Model monitoring job resource name. |
| `tabularAnomaly` | GoogleCloudAiplatformV1beta1ModelMonitoringAnomalyTabularAnomaly | Tabular anomaly. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringAnomalyTabularAnomaly` fields

| Field | Type | Description |
|---|---|---|
| `anomaly` | any | Anomaly body. |
| `anomalyUri` | string | Additional anomaly information. e.g. Google Cloud Storage uri. |
| `condition` | GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition | The alert condition associated with this anomaly. |
| `summary` | string | Overview of this anomaly. |
| `triggerTime` | string (google-datetime) | The time the anomaly was triggered. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringConfig` fields

| Field | Type | Description |
|---|---|---|
| `alertConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfig | Model monitoring alert config. |
| `analysisInstanceSchemaUri` | string | YAML schema file uri in Cloud Storage describing the format of a single instance that you want Tensorflow Data Validation (TFDV) to analyze. If there are any data type differences between predict instance and TFDV instance, this field can be used to override the schema. For models trained with Vertex AI, this field must be set as all the fields in predict instance formatted as string. |
| `objectiveConfigs` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfig>` | Model monitoring objective config. |
| `statsAnomaliesBaseDirectory` | GoogleCloudAiplatformV1beta1GcsDestination | A Google Cloud Storage location for batch prediction model monitoring to dump statistics and anomalies. If not provided, a folder will be created in customer project to hold statistics and anomalies. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringInput` fields

| Field | Type | Description |
|---|---|---|
| `batchPredictionOutput` | GoogleCloudAiplatformV1beta1ModelMonitoringInputBatchPredictionOutput | Vertex AI Batch prediction Job. |
| `columnizedDataset` | GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDataset | Columnized dataset. |
| `timeInterval` | GoogleTypeInterval | The time interval (pair of start_time and end_time) for which results should be returned. |
| `timeOffset` | GoogleCloudAiplatformV1beta1ModelMonitoringInputTimeOffset | The time offset setting for which results should be returned. |
| `vertexEndpointLogs` | GoogleCloudAiplatformV1beta1ModelMonitoringInputVertexEndpointLogs | Vertex AI Endpoint request & response logging. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputBatchPredictionOutput` fields

| Field | Type | Description |
|---|---|---|
| `batchPredictionJob` | string | Vertex AI Batch prediction job resource name. The job must match the model version specified in \[ModelMonitor\].\[model_monitoring_target\]. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDataset` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDatasetModelMonitoringBigQuerySource | BigQuery data source. |
| `gcsSource` | GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDatasetModelMonitoringGcsSource | Google Cloud Storage data source. |
| `timestampField` | string | The timestamp field. Usually for serving data. |
| `vertexDataset` | string | Resource name of the Vertex AI managed dataset. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDatasetModelMonitoringBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | Standard SQL to be used instead of the `table_uri`. |
| `tableUri` | string | BigQuery URI to a table, up to 2000 characters long. All the columns in the table will be selected. Accepted forms: \* BigQuery path. For example: `bq://projectId.bqDatasetId.bqTableId`. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputModelMonitoringDatasetModelMonitoringGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `format` | string enum | Data format of the dataset. Values: `DATA_FORMAT_UNSPECIFIED`, `CSV`, `TF_RECORD`, `JSONL`. |
| `gcsUri` | string | Google Cloud Storage URI to the input file(s). May contain wildcards. For more information on wildcards, see https://cloud.google.com/storage/docs/wildcards. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputTimeOffset` fields

| Field | Type | Description |
|---|---|---|
| `offset` | string | \[offset\] is the time difference from the cut-off time. For scheduled jobs, the cut-off time is the scheduled time. For non-scheduled jobs, it's the time when the job was created. Currently we support the following format: 'w\|W': Week, 'd\|D': Day, 'h\|H': Hour E.g. '1h' stands for 1 hour, '2d' stands for 2 days. |
| `window` | string | \[window\] refers to the scope of data selected for analysis. It allows you to specify the quantity of data you wish to examine. Currently we support the following format: 'w\|W': Week, 'd\|D': Day, 'h\|H': Hour E.g. '1h' stands for 1 hour, '2d' stands for 2 days. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringInputVertexEndpointLogs` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<string>` | List of endpoint resource names. The endpoints must enable the logging with the \[Endpoint\].\[request_response_logging_config\], and must contain the deployed model corresponding to the model version specified in \[ModelMonitor\].\[model_monitoring_target\]. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this ModelMonitoringJob was created. |
| `displayName` | string | The display name of the ModelMonitoringJob. The name can be up to 128 characters long and can consist of any UTF-8. |
| `jobExecutionDetail` | GoogleCloudAiplatformV1beta1ModelMonitoringJobExecutionDetail | Output only. Execution results for all the monitoring objectives. |
| `modelMonitoringSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringSpec | Monitoring monitoring job spec. It outlines the specifications for monitoring objectives, notifications, and result exports. If left blank, the default monitoring specifications from the top-level resource 'ModelMonitor' will be applied. If provided, we will use the specification defined here rather than the default one. |
| `name` | string | Output only. Resource name of a ModelMonitoringJob. Format: `projects/{project_id}/locations/{location_id}/modelMonitors/{model_monitor_id}/modelMonitoringJobs/{model_monitoring_job_id}` |
| `schedule` | string | Output only. Schedule resource name. It will only appear when this job is triggered by a schedule. |
| `scheduleTime` | string (google-datetime) | Output only. Timestamp when this ModelMonitoringJob was scheduled. It will only appear when this job is triggered by a schedule. |
| `state` | string enum | Output only. The state of the monitoring job. \* When the job is still creating, the state will be 'JOB_STATE_PENDING'. \* Once the job is successfully created, the state will be 'JOB_STATE_RUNNING'. \* Once the job is finished, the state will be one of 'JOB_STATE_FAILED', 'JOB_STATE_SUCCEEDED', 'JOB_STATE_PARTIALLY_SUCCEEDED'. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this ModelMonitoringJob was updated most recently. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringJobExecutionDetail` fields

| Field | Type | Description |
|---|---|---|
| `baselineDatasets` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringJobExecutionDetailProcessedDataset>` | Processed baseline datasets. |
| `error` | GoogleRpcStatus | Additional job error status. |
| `objectiveStatus` | `map<string, GoogleRpcStatus>` | Status of data processing for each monitoring objective. Key is the objective. |
| `targetDatasets` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringJobExecutionDetailProcessedDataset>` | Processed target datasets. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringJobExecutionDetailProcessedDataset` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Actual data location of the processed dataset. |
| `timeRange` | GoogleTypeInterval | Dataset time range information if any. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpec` fields

| Field | Type | Description |
|---|---|---|
| `emailConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpecEmailConfig | Email alert config. |
| `enableCloudLogging` | boolean | Dump the anomalies to Cloud Logging. The anomalies will be put to json payload encoded from proto google.cloud.aiplatform.logging.ModelMonitoringAnomaliesLogEntry. This can be further sinked to Pub/Sub or any other services supported by Cloud Logging. |
| `notificationChannelConfigs` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpecNotificationChannelConfig>` | Notification channel config. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpecEmailConfig` fields

| Field | Type | Description |
|---|---|---|
| `userEmails` | `array<string>` | The email addresses to send the alerts. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpecNotificationChannelConfig` fields

| Field | Type | Description |
|---|---|---|
| `notificationChannel` | string | Resource names of the NotificationChannels. Must be of the format `projects//notificationChannels/` |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfig` fields

| Field | Type | Description |
|---|---|---|
| `explanationConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigExplanationConfig | The config for integrating with Vertex Explainable AI. |
| `predictionDriftDetectionConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigPredictionDriftDetectionConfig | The config for drift of prediction data. |
| `trainingDataset` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigTrainingDataset | Training dataset for models. This field has to be set only if TrainingPredictionSkewDetectionConfig is specified. |
| `trainingPredictionSkewDetectionConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigTrainingPredictionSkewDetectionConfig | The config for skew between training data and prediction data. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigExplanationConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableFeatureAttributes` | boolean | If want to analyze the Vertex Explainable AI feature attribute scores or not. If set to true, Vertex AI will log the feature attributions from explain response and do the skew/drift detection for them. |
| `explanationBaseline` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigExplanationConfigExplanationBaseline | Predictions generated by the BatchPredictionJob using baseline dataset. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigExplanationConfigExplanationBaseline` fields

| Field | Type | Description |
|---|---|---|
| `bigquery` | GoogleCloudAiplatformV1beta1BigQueryDestination | BigQuery location for BatchExplain output. |
| `gcs` | GoogleCloudAiplatformV1beta1GcsDestination | Cloud Storage location for BatchExplain output. |
| `predictionFormat` | string enum | The storage format of the predictions generated BatchPrediction job. Values: `PREDICTION_FORMAT_UNSPECIFIED`, `JSONL`, `BIGQUERY`. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigPredictionDriftDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `attributionScoreDriftThresholds` | `map<string, GoogleCloudAiplatformV1beta1ThresholdConfig>` | Key is the feature name and value is the threshold. The threshold here is against attribution score distance between different time windows. |
| `defaultDriftThreshold` | GoogleCloudAiplatformV1beta1ThresholdConfig | Drift anomaly detection threshold used by all features. When the per-feature thresholds are not set, this field can be used to specify a threshold for all features. |
| `driftThresholds` | `map<string, GoogleCloudAiplatformV1beta1ThresholdConfig>` | Key is the feature name and value is the threshold. If a feature needs to be monitored for drift, a value threshold must be configured for that feature. The threshold here is against feature distribution distance between different time windws. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigTrainingDataset` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1beta1BigQuerySource | The BigQuery table of the unmanaged Dataset used to train this Model. |
| `dataFormat` | string | Data format of the dataset, only applicable if the input is from Google Cloud Storage. The possible formats are: "tf-record" The source file is a TFRecord file. "csv" The source file is a CSV file. "jsonl" The source file is a JSONL file. |
| `dataset` | string | The resource name of the Dataset used to train this Model. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | The Google Cloud Storage uri of the unmanaged Dataset used to train this Model. |
| `loggingSamplingStrategy` | GoogleCloudAiplatformV1beta1SamplingStrategy | Strategy to sample data from Training Dataset. If not set, we process the whole dataset. |
| `targetField` | string | The target field name the model is to predict. This field will be excluded when doing Predict and (or) Explain for the training data. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveConfigTrainingPredictionSkewDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `attributionScoreSkewThresholds` | `map<string, GoogleCloudAiplatformV1beta1ThresholdConfig>` | Key is the feature name and value is the threshold. The threshold here is against attribution score distance between the training and prediction feature. |
| `defaultSkewThreshold` | GoogleCloudAiplatformV1beta1ThresholdConfig | Skew anomaly detection threshold used by all features. When the per-feature thresholds are not set, this field can be used to specify a threshold for all features. |
| `skewThresholds` | `map<string, GoogleCloudAiplatformV1beta1ThresholdConfig>` | Key is the feature name and value is the threshold. If a feature needs to be monitored for skew, a value threshold must be configured for that feature. The threshold here is against feature distribution distance between the training and prediction feature. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpec` fields

| Field | Type | Description |
|---|---|---|
| `baselineDataset` | GoogleCloudAiplatformV1beta1ModelMonitoringInput | Baseline dataset. It could be the training dataset or production serving dataset from a previous period. |
| `explanationSpec` | GoogleCloudAiplatformV1beta1ExplanationSpec | The explanation spec. This spec is required when the objectives spec includes feature attribution objectives. |
| `tabularObjective` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecTabularObjective | Tabular monitoring objective. |
| `targetDataset` | GoogleCloudAiplatformV1beta1ModelMonitoringInput | Target dataset. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecDataDriftSpec` fields

| Field | Type | Description |
|---|---|---|
| `categoricalMetricType` | string | Supported metrics type: \* l_infinity \* jensen_shannon_divergence |
| `defaultCategoricalAlertCondition` | GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition | Default alert condition for all the categorical features. |
| `defaultNumericAlertCondition` | GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition | Default alert condition for all the numeric features. |
| `featureAlertConditions` | `map<string, GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition>` | Per feature alert condition will override default alert condition. |
| `features` | `array<string>` | Feature names / Prediction output names interested in monitoring. These should be a subset of the input feature names or prediction output names specified in the monitoring schema. If the field is not specified all features / prediction outputs outlied in the monitoring schema will be used. |
| `numericMetricType` | string | Supported metrics type: \* jensen_shannon_divergence |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecFeatureAttributionSpec` fields

| Field | Type | Description |
|---|---|---|
| `batchExplanationDedicatedResources` | GoogleCloudAiplatformV1beta1BatchDedicatedResources | The config of resources used by the Model Monitoring during the batch explanation for non-AutoML models. If not set, `n1-standard-2` machine type will be used by default. |
| `defaultAlertCondition` | GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition | Default alert condition for all the features. |
| `featureAlertConditions` | `map<string, GoogleCloudAiplatformV1beta1ModelMonitoringAlertCondition>` | Per feature alert condition will override default alert condition. |
| `features` | `array<string>` | Feature names interested in monitoring. These should be a subset of the input feature names specified in the monitoring schema. If the field is not specified all features outlied in the monitoring schema will be used. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecTabularObjective` fields

| Field | Type | Description |
|---|---|---|
| `featureAttributionSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecFeatureAttributionSpec | Feature attribution monitoring spec. |
| `featureDriftSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecDataDriftSpec | Input feature distribution drift monitoring spec. |
| `predictionOutputDriftSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpecDataDriftSpec | Prediction output distribution drift monitoring spec. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringOutputSpec` fields

| Field | Type | Description |
|---|---|---|
| `gcsBaseDirectory` | GoogleCloudAiplatformV1beta1GcsDestination | Google Cloud Storage base folder path for metrics, error logs, etc. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringSchema` fields

| Field | Type | Description |
|---|---|---|
| `featureFields` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringSchemaFieldSchema>` | Feature names of the model. Vertex AI will try to match the features from your dataset as follows: \* For 'csv' files, the header names are required, and we will extract the corresponding feature values when the header names align with the feature names. \* For 'jsonl' files, we will extract the corresponding feature values if the key names match the feature names. Note: Nested features are not supported, so please ensure your features are flattened. Ensure the feature values are scalar or an array of scalars. \* For 'bigquery' dataset, we will extract the corresponding feature values if the column names match the feature names. Note: The column type can be a scalar or an array of scalars. STRUCT or JSON types are not supported. You may use SQL queries to select or aggregate the relevant features from your original table. However, ensure that the 'schema' of the query results meets our requirements. \* For the Vertex AI Endpoint Request Response Logging table or Vertex AI Batch Prediction Job results. If the instance_type is an array, ensure that the sequence in feature_fields matches the order of features in the prediction instance. We will match the feature with the array in the order specified in \[feature_fields\]. |
| `groundTruthFields` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringSchemaFieldSchema>` | Target /ground truth names of the model. |
| `predictionFields` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringSchemaFieldSchema>` | Prediction output names of the model. The requirements are the same as the feature_fields. For AutoML Tables, the prediction output name presented in schema will be: `predicted_{target_column}`, the `target_column` is the one you specified when you train the model. For Prediction output drift analysis: \* AutoML Classification, the distribution of the argmax label will be analyzed. \* AutoML Regression, the distribution of the value will be analyzed. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringSchemaFieldSchema` fields

| Field | Type | Description |
|---|---|---|
| `dataType` | string | Supported data types are: `float` `integer` `boolean` `string` `categorical` |
| `name` | string | Field name. |
| `repeated` | boolean | Describes if the schema field is an array of given data type. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringSpec` fields

| Field | Type | Description |
|---|---|---|
| `notificationSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpec | The model monitoring notification spec. |
| `objectiveSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringObjectiveSpec | The monitoring objective spec. |
| `outputSpec` | GoogleCloudAiplatformV1beta1ModelMonitoringOutputSpec | The Output destination spec for metrics, error logs, etc. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringStats` fields

| Field | Type | Description |
|---|---|---|
| `tabularStats` | GoogleCloudAiplatformV1beta1ModelMonitoringTabularStats | Generated tabular statistics. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsAnomalies` fields

| Field | Type | Description |
|---|---|---|
| `anomalyCount` | integer (int32) | Number of anomalies within all stats. |
| `deployedModelId` | string | Deployed Model ID. |
| `featureStats` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringStatsAnomaliesFeatureHistoricStatsAnomalies>` | A list of historical Stats and Anomalies generated for all Features. |
| `objective` | string enum | Model Monitoring Objective those stats and anomalies belonging to. Values: `MODEL_DEPLOYMENT_MONITORING_OBJECTIVE_TYPE_UNSPECIFIED`, `RAW_FEATURE_SKEW`, `RAW_FEATURE_DRIFT`, `FEATURE_ATTRIBUTION_SKEW`, `FEATURE_ATTRIBUTION_DRIFT`. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsAnomaliesFeatureHistoricStatsAnomalies` fields

| Field | Type | Description |
|---|---|---|
| `featureDisplayName` | string | Display Name of the Feature. |
| `predictionStats` | `array<GoogleCloudAiplatformV1beta1FeatureStatsAnomaly>` | A list of historical stats generated by different time window's Prediction Dataset. |
| `threshold` | GoogleCloudAiplatformV1beta1ThresholdConfig | Threshold for anomaly detection. |
| `trainingStats` | GoogleCloudAiplatformV1beta1FeatureStatsAnomaly | Stats calculated for the Training Dataset. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPoint` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string | Algorithm used to calculated the metrics, eg: jensen_shannon_divergence, l_infinity. |
| `baselineStats` | GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPointTypedValue | Statistics from baseline dataset. |
| `createTime` | string (google-datetime) | Statistics create time. |
| `currentStats` | GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPointTypedValue | Statistics from current dataset. |
| `hasAnomaly` | boolean | Indicate if the statistics has anomaly. |
| `modelMonitoringJob` | string | Model monitoring job resource name. |
| `schedule` | string | Schedule resource name. |
| `thresholdValue` | number (double) | Threshold value. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPointTypedValue` fields

| Field | Type | Description |
|---|---|---|
| `distributionValue` | GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPointTypedValueDistributionDataValue | Distribution. |
| `doubleValue` | number (double) | Double. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPointTypedValueDistributionDataValue` fields

| Field | Type | Description |
|---|---|---|
| `distribution` | any | Predictive monitoring drift distribution in `tensorflow.metadata.v0.DatasetFeatureStatistics` format. |
| `distributionDeviation` | number (double) | Distribution distance deviation from the current dataset's statistics to baseline dataset's statistics. \* For categorical feature, the distribution distance is calculated by L-inifinity norm or Jensen–Shannon divergence. \* For numerical feature, the distribution distance is calculated by Jensen–Shannon divergence. |

### `GoogleCloudAiplatformV1beta1ModelMonitoringTabularStats` fields

| Field | Type | Description |
|---|---|---|
| `dataPoints` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringStatsDataPoint>` | The data points of this time series. When listing time series, points are returned in reverse time order. |
| `objectiveType` | string | One of the supported monitoring objectives: `raw-feature-drift` `prediction-output-drift` `feature-attribution` |
| `statsName` | string | The stats name. |

### `GoogleCloudAiplatformV1beta1ModelOriginalModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Output only. The resource name of the Model this Model is a copy of, including the revision. Format: `projects/{project}/locations/{location}/models/{model_id}@{version_id}` |

### `GoogleCloudAiplatformV1beta1ModelSourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `copy` | boolean | If this Model is copy of another Model. If true then source_type pertains to the original. |
| `sourceType` | string enum | Type of the model source. Values: `MODEL_SOURCE_TYPE_UNSPECIFIED`, `AUTOML`, `CUSTOM`, `BQML`, `MODEL_GARDEN`, `GENIE`, `CUSTOM_TEXT_EMBEDDING`, `MARKETPLACE`. |

### `GoogleCloudAiplatformV1beta1ModelVersionCheckpoint` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | The ID of the checkpoint. |
| `epoch` | string (int64) | The epoch of the checkpoint. |
| `step` | string (int64) | The step of the checkpoint. |

### `GoogleCloudAiplatformV1beta1MonitoredAgent` fields

| Field | Type | Description |
|---|---|---|
| `agentResource` | GoogleCloudAiplatformV1beta1AgentResource | Required. The configuration for the agent being monitored. |
| `createTime` | string (google-datetime) | Output only. The time the MonitoredAgent was created. |
| `displayName` | string | Optional. The display name of the MonitoredAgent. |
| `name` | string | Identifier. The resource name of the MonitoredAgent. |
| `state` | string enum | Output only. The current state of the agent's enablement. Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ACTIVE`, `ENABLING`, `DISABLED`. |
| `statusMessage` | string | Output only. A brief message explaining the current state. |
| `updateTime` | string (google-datetime) | Output only. The time the MonitoredAgent was last updated. |

### `GoogleCloudAiplatformV1beta1MoveArtifactRequest` fields

| Field | Type | Description |
|---|---|---|
| `destinationParent` | string | Required. The task or collaborative project to move the file into, in the same project and location as `parent`. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} |
| `destinationPath` | string | Required. Absolute path for the file in `destination_parent`'s workspace: under `/workspace/project/` for a collaborative project, and not under it for a task. Fails with `ALREADY_EXISTS` if a file is already there. |
| `path` | string | Required. Absolute path of the file in the task's workspace, e.g. `/workspace/deliverables/report.md`. |

### `GoogleCloudAiplatformV1beta1MultiSpeakerVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `speakerVoiceConfigs` | `array<GoogleCloudAiplatformV1beta1SpeakerVoiceConfig>` | Required. A list of configurations for the voices of the speakers. Between two and ten speaker voice configurations must be provided. |

### `GoogleCloudAiplatformV1beta1MutateDeployedIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | The unique index id specified by user |
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1MutateDeployedIndexResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndex` | GoogleCloudAiplatformV1beta1DeployedIndex | The DeployedIndex that had been updated in the IndexEndpoint. |

### `GoogleCloudAiplatformV1beta1MutateDeployedModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1MutateDeployedModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModel` | GoogleCloudAiplatformV1beta1DeployedModel | Required. The DeployedModel to be mutated within the Endpoint. Only the following fields can be mutated: \* `min_replica_count` in either DedicatedResources or AutomaticResources \* `max_replica_count` in either DedicatedResources or AutomaticResources \* `required_replica_count` in DedicatedResources \* autoscaling_metric_specs \* `disable_container_logging` (v1 only) \* `enable_container_logging` (v1beta1 only) \* `scale_to_zero_spec` in DedicatedResources (v1beta1 only) \* `initial_replica_count` in DedicatedResources (v1beta1 only) |
| `updateMask` | string (google-fieldmask) | Required. The update mask applies to the resource. See google.protobuf.FieldMask. |

### `GoogleCloudAiplatformV1beta1MutateDeployedModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModel` | GoogleCloudAiplatformV1beta1DeployedModel | The DeployedModel that's being mutated. |

### `GoogleCloudAiplatformV1beta1NasJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the NasJob was created. |
| `displayName` | string | Required. The display name of the NasJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `enableRestrictedImageTraining` | boolean | Optional. Enable a separation of Custom model training and restricted image training for tenant project. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key options for a NasJob. If this is set, then all resources created by the NasJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the NasJob entered any of the following states: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when job's state is JOB_STATE_FAILED or JOB_STATE_CANCELLED. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize NasJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Output only. Resource name of the NasJob. |
| `nasJobOutput` | GoogleCloudAiplatformV1beta1NasJobOutput | Output only. Output of the NasJob. |
| `nasJobSpec` | GoogleCloudAiplatformV1beta1NasJobSpec | Required. The specification of a NasJob. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `startTime` | string (google-datetime) | Output only. Time when the NasJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `updateTime` | string (google-datetime) | Output only. Time when the NasJob was most recently updated. |

### `GoogleCloudAiplatformV1beta1NasJobOutput` fields

| Field | Type | Description |
|---|---|---|
| `multiTrialJobOutput` | GoogleCloudAiplatformV1beta1NasJobOutputMultiTrialJobOutput | Output only. The output of this multi-trial Neural Architecture Search (NAS) job. |

### `GoogleCloudAiplatformV1beta1NasJobOutputMultiTrialJobOutput` fields

| Field | Type | Description |
|---|---|---|
| `searchTrials` | `array<GoogleCloudAiplatformV1beta1NasTrial>` | Output only. List of NasTrials that were started as part of search stage. |
| `trainTrials` | `array<GoogleCloudAiplatformV1beta1NasTrial>` | Output only. List of NasTrials that were started as part of train stage. |

### `GoogleCloudAiplatformV1beta1NasJobSpec` fields

| Field | Type | Description |
|---|---|---|
| `multiTrialAlgorithmSpec` | GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpec | The spec of multi-trial algorithms. |
| `resumeNasJobId` | string | The ID of the existing NasJob in the same Project and Location which will be used to resume search. search_space_spec and nas_algorithm_spec are obtained from previous NasJob hence should not provide them again for this NasJob. |
| `searchSpaceSpec` | string | It defines the search space for Neural Architecture Search (NAS). |

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpec` fields

| Field | Type | Description |
|---|---|---|
| `metric` | GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecMetricSpec | Metric specs for the NAS job. Validation for this field is done at `multi_trial_algorithm_spec` field. |
| `multiTrialAlgorithm` | string enum | The multi-trial Neural Architecture Search (NAS) algorithm type. Defaults to `REINFORCEMENT_LEARNING`. Values: `MULTI_TRIAL_ALGORITHM_UNSPECIFIED`, `REINFORCEMENT_LEARNING`, `GRID_SEARCH`. `MULTI_TRIAL_ALGORITHM_UNSPECIFIED` defaults to `REINFORCEMENT_LEARNING`. |
| `searchTrialSpec` | GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecSearchTrialSpec | Required. Spec for search trials. |
| `trainTrialSpec` | GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecTrainTrialSpec | Spec for train trials. Top N \[TrainTrialSpec.max_parallel_trial_count\] search trials will be trained for every M \[TrainTrialSpec.frequency\] trials searched. |

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `goal` | string enum | Required. The optimization goal of the metric. Values: `GOAL_TYPE_UNSPECIFIED`, `MAXIMIZE`, `MINIMIZE`. |
| `metricId` | string | Required. The ID of the metric. Must not contain whitespaces. |

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecSearchTrialSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxFailedTrialCount` | integer (int32) | The number of failed trials that need to be seen before failing the NasJob. If set to 0, Vertex AI decides how many trials must fail before the whole job fails. |
| `maxParallelTrialCount` | integer (int32) | Required. The maximum number of trials to run in parallel. |
| `maxTrialCount` | integer (int32) | Required. The maximum number of Neural Architecture Search (NAS) trials to run. |
| `searchTrialJobSpec` | GoogleCloudAiplatformV1beta1CustomJobSpec | Required. The spec of a search trial job. The same spec applies to all search trials. |

### `GoogleCloudAiplatformV1beta1NasJobSpecMultiTrialAlgorithmSpecTrainTrialSpec` fields

| Field | Type | Description |
|---|---|---|
| `frequency` | integer (int32) | Required. Frequency of search trials to start train stage. Top N \[TrainTrialSpec.max_parallel_trial_count\] search trials will be trained for every M \[TrainTrialSpec.frequency\] trials searched. |
| `maxParallelTrialCount` | integer (int32) | Required. The maximum number of trials to run in parallel. |
| `trainTrialJobSpec` | GoogleCloudAiplatformV1beta1CustomJobSpec | Required. The spec of a train trial job. The same spec applies to all train trials. |

### `GoogleCloudAiplatformV1beta1NasTrial` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. Time when the NasTrial's status changed to `SUCCEEDED` or `INFEASIBLE`. |
| `finalMeasurement` | GoogleCloudAiplatformV1beta1Measurement | Output only. The final measurement containing the objective value. |
| `id` | string | Output only. The identifier of the NasTrial assigned by the service. |
| `startTime` | string (google-datetime) | Output only. Time when the NasTrial was started. |
| `state` | string enum | Output only. The detailed state of the NasTrial. Values: `STATE_UNSPECIFIED`, `REQUESTED`, `ACTIVE`, `STOPPING`, `SUCCEEDED`, `INFEASIBLE`. |

### `GoogleCloudAiplatformV1beta1NasTrialDetail` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Output only. Resource name of the NasTrialDetail. |
| `parameters` | string | The parameters for the NasJob NasTrial. |
| `searchTrial` | GoogleCloudAiplatformV1beta1NasTrial | The requested search NasTrial. |
| `trainTrial` | GoogleCloudAiplatformV1beta1NasTrial | The train NasTrial corresponding to search_trial. Only populated if search_trial is used for training. |

### `GoogleCloudAiplatformV1beta1NearestNeighborQuery` fields

| Field | Type | Description |
|---|---|---|
| `embedding` | GoogleCloudAiplatformV1beta1NearestNeighborQueryEmbedding | Optional. The embedding vector that be used for similar search. |
| `entityId` | string | Optional. The entity id whose similar entities should be searched for. If embedding is set, search will use embedding instead of entity_id. |
| `neighborCount` | integer (int32) | Optional. The number of similar entities to be retrieved from feature view for each query. |
| `numericFilters` | `array<GoogleCloudAiplatformV1beta1NearestNeighborQueryNumericFilter>` | Optional. The list of numeric filters. |
| `parameters` | GoogleCloudAiplatformV1beta1NearestNeighborQueryParameters | Optional. Parameters that can be set to tune query on the fly. |
| `perCrowdingAttributeNeighborCount` | integer (int32) | Optional. Crowding is a constraint on a neighbor list produced by nearest neighbor search requiring that no more than sper_crowding_attribute_neighbor_count of the k neighbors returned have the same value of crowding_attribute. It's used for improving result diversity. |
| `stringFilters` | `array<GoogleCloudAiplatformV1beta1NearestNeighborQueryStringFilter>` | Optional. The list of string filters. |

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryEmbedding` fields

| Field | Type | Description |
|---|---|---|
| `value` | `array<number (float)>` | Optional. Individual value in the embedding. |

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryNumericFilter` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Column name in BigQuery that used as filters. |
| `op` | string enum | Optional. This MUST be specified for queries and must NOT be specified for database points. Values: `OPERATOR_UNSPECIFIED`, `LESS`, `LESS_EQUAL`, `EQUAL`, `GREATER_EQUAL`, `GREATER`, `NOT_EQUAL`. |
| `valueDouble` | number (double) | double value type. |
| `valueFloat` | number (float) | float value type. |
| `valueInt` | string (int64) | int value type. |

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryParameters` fields

| Field | Type | Description |
|---|---|---|
| `approximateNeighborCandidates` | integer (int32) | Optional. The number of neighbors to find via approximate search before exact reordering is performed; if set, this value must be > neighbor_count. |
| `leafNodesSearchFraction` | number (double) | Optional. The fraction of the number of leaves to search, set at query time allows user to tune search performance. This value increase result in both search accuracy and latency increase. The value should be between 0.0 and 1.0. |

### `GoogleCloudAiplatformV1beta1NearestNeighborQueryStringFilter` fields

| Field | Type | Description |
|---|---|---|
| `allowTokens` | `array<string>` | Optional. The allowed tokens. |
| `denyTokens` | `array<string>` | Optional. The denied tokens. |
| `name` | string | Required. Column names in BigQuery that used as filters. |

### `GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentValidationStats` | `array<GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadataContentValidationStats>` | The validation stats of the content (per file) to be inserted or updated on the Matching Engine Index resource. Populated if contentsDeltaUri is provided as part of Index.metadata. Please note that, currently for those files that are broken or has unsupported file format, we will not have the stats for those files. |
| `dataBytesCount` | string (int64) | The ingested data size in bytes. |

### `GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadataContentValidationStats` fields

| Field | Type | Description |
|---|---|---|
| `invalidRecordCount` | string (int64) | Number of records in this file we skipped due to validate errors. |
| `invalidSparseRecordCount` | string (int64) | Number of sparse records in this file we skipped due to validate errors. |
| `partialErrors` | `array<GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadataRecordError>` | The detail information of the partial failures encountered for those invalid records that couldn't be parsed. Up to 50 partial errors will be reported. |
| `sourceGcsUri` | string | Cloud Storage URI pointing to the original file in user's bucket. |
| `validRecordCount` | string (int64) | Number of records in this file that were successfully processed. |
| `validSparseRecordCount` | string (int64) | Number of sparse records in this file that were successfully processed. |

### `GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadataRecordError` fields

| Field | Type | Description |
|---|---|---|
| `embeddingId` | string | Empty if the embedding id is failed to parse. |
| `errorMessage` | string | A human-readable message that is shown to the user to help them fix the error. Note that this message may change from time to time, your code should check against error_type as the source of truth. |
| `errorType` | string enum | The error type of this record. Values: `ERROR_TYPE_UNSPECIFIED`, `EMPTY_LINE`, `INVALID_JSON_SYNTAX`, `INVALID_CSV_SYNTAX`, `INVALID_AVRO_SYNTAX`, `INVALID_EMBEDDING_ID`, `EMBEDDING_SIZE_MISMATCH`, `NAMESPACE_MISSING`, `PARSING_ERROR`, `DUPLICATE_NAMESPACE`, `OP_IN_DATAPOINT`, `MULTIPLE_VALUES`, `INVALID_NUMERIC_VALUE`, `INVALID_ENCODING`, `INVALID_SPARSE_DIMENSIONS`, `INVALID_TOKEN_VALUE`, `INVALID_SPARSE_EMBEDDING`, `INVALID_EMBEDDING`, `INVALID_EMBEDDING_METADATA`, `EMBEDDING_METADATA_EXCEEDS_SIZE_LIMIT`, `DUPLICATE_ID`. |
| `rawRecord` | string | The original content of this record. |
| `sourceGcsUri` | string | Cloud Storage URI pointing to the original file in user's bucket. |

### `GoogleCloudAiplatformV1beta1NearestNeighbors` fields

| Field | Type | Description |
|---|---|---|
| `neighbors` | `array<GoogleCloudAiplatformV1beta1NearestNeighborsNeighbor>` | All its neighbors. |

### `GoogleCloudAiplatformV1beta1NearestNeighborsNeighbor` fields

| Field | Type | Description |
|---|---|---|
| `distance` | number (double) | The distance between the neighbor and the query vector. |
| `entityId` | string | The id of the similar entity. |
| `entityKeyValues` | GoogleCloudAiplatformV1beta1FetchFeatureValuesResponse | The attributes of the neighbor, e.g. filters, crowding and metadata Note that full entities are returned only when "return_full_entity" is set to true. Otherwise, only the "entity_id" and "distance" fields are populated. |

### `GoogleCloudAiplatformV1beta1Neighbor` fields

| Field | Type | Description |
|---|---|---|
| `neighborDistance` | number (double) | Output only. The neighbor distance. |
| `neighborId` | string | Output only. The neighbor id. |

### `GoogleCloudAiplatformV1beta1NetworkSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableInternetAccess` | boolean | Whether to enable public internet access. Default false. |
| `network` | string | The full name of the Google Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks) |
| `subnetwork` | string | The name of the subnet that this instance is in. Format: `projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### `GoogleCloudAiplatformV1beta1NfsMount` fields

| Field | Type | Description |
|---|---|---|
| `mountPoint` | string | Required. Destination mount path. The NFS will be mounted for the user under /mnt/nfs/ |
| `path` | string | Required. Source path exported from NFS server. Has to start with '/', and combined with the ip address, it indicates the source mount path in the form of `server:path` |
| `server` | string | Required. IP address of the NFS server. |

### `GoogleCloudAiplatformV1beta1NlCriteria` fields

| Field | Type | Description |
|---|---|---|
| `criteria` | string | Required. The rubric to evaluate (e.g. "Every unread high-priority thread has a summary and a draft"). |

### `GoogleCloudAiplatformV1beta1NotebookEucConfig` fields

| Field | Type | Description |
|---|---|---|
| `bypassActasCheck` | boolean | Output only. Whether ActAs check is bypassed for service account attached to the VM. If false, we need ActAs check for the default Compute Engine Service account. When a Runtime is created, a VM is allocated using Default Compute Engine Service Account. Any user requesting to use this Runtime requires Service Account User (ActAs) permission over this SA. If true, Runtime owner is using EUC and does not require the above permission as VM no longer use default Compute Engine SA, but a P4SA. |
| `eucDisabled` | boolean | Input only. Whether EUC is disabled in this NotebookRuntimeTemplate. In proto3, the default value of a boolean is false. In this way, by default EUC will be enabled for NotebookRuntimeTemplate. |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this NotebookExecutionJob was created. |
| `customEnvironmentSpec` | GoogleCloudAiplatformV1beta1NotebookExecutionJobCustomEnvironmentSpec | The custom compute configuration for an execution job. |
| `dataformRepositorySource` | GoogleCloudAiplatformV1beta1NotebookExecutionJobDataformRepositorySource | The Dataform Repository pointing to a single file notebook repository. |
| `directNotebookSource` | GoogleCloudAiplatformV1beta1NotebookExecutionJobDirectNotebookSource | The contents of an input notebook file. |
| `displayName` | string | The display name of the NotebookExecutionJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for the notebook execution job. This field is auto-populated if the NotebookRuntimeTemplate has an encryption spec. |
| `executionTimeout` | string (google-duration) | Max running time of the execution job in seconds (default 86400s / 24 hrs). |
| `executionUser` | string | The user email to run the execution as. Only supported by Colab runtimes. |
| `gcsNotebookSource` | GoogleCloudAiplatformV1beta1NotebookExecutionJobGcsNotebookSource | The Cloud Storage url pointing to the ipynb file. Format: `gs://bucket/notebook_file.ipynb` |
| `gcsOutputUri` | string | The Cloud Storage location to upload the result to. Format: `gs://bucket-name` |
| `jobState` | string enum | Output only. The state of the NotebookExecutionJob. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `kernelName` | string | The name of the kernel to use during notebook execution. If unset, the default kernel is used. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize NotebookExecutionJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Output only. The resource name of this NotebookExecutionJob. Format: `projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `notebookRuntimeTemplateResourceName` | string | The NotebookRuntimeTemplate to source compute configuration from. |
| `scheduleResourceName` | string | The Schedule resource name if this job is triggered by one. Format: `projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `serviceAccount` | string | The service account to run the execution as. |
| `status` | GoogleRpcStatus | Output only. Populated when the NotebookExecutionJob is completed. When there is an error during notebook execution, the error details are populated. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this NotebookExecutionJob was most recently updated. |
| `workbenchRuntime` | GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntime | The Workbench runtime configuration to use for the notebook execution. |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobCustomEnvironmentSpec` fields

| Field | Type | Description |
|---|---|---|
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | The specification of a single machine for the execution job. |
| `networkSpec` | GoogleCloudAiplatformV1beta1NetworkSpec | The network configuration to use for the execution job. |
| `persistentDiskSpec` | GoogleCloudAiplatformV1beta1PersistentDiskSpec | The specification of a persistent disk to attach for the execution job. |
| `shieldedInstanceConfig` | GoogleCloudAiplatformV1beta1NotebookExecutionJobCustomEnvironmentSpecShieldedInstanceConfig | Optional. Shielded VM configuration (for example, Secure Boot) for the execution VM. |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobCustomEnvironmentSpecShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Optional. Whether the VM instance has integrity monitoring enabled. |
| `enableSecureBoot` | boolean | Optional. Whether the VM instance has Secure Boot enabled. Disabled by default. |
| `enableVtpm` | boolean | Optional. Whether the VM instance has vTPM enabled. |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobDataformRepositorySource` fields

| Field | Type | Description |
|---|---|---|
| `commitSha` | string | The commit SHA to read repository with. If unset, the file will be read at HEAD. |
| `dataformRepositoryResourceName` | string | The resource name of the Dataform Repository. Format: `projects/{project_id}/locations/{location}/repositories/{repository_id}` |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobDirectNotebookSource` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | The base64-encoded contents of the input notebook file. |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobGcsNotebookSource` fields

| Field | Type | Description |
|---|---|---|
| `generation` | string | The version of the Cloud Storage object to read. If unset, the current version of the object is read. See https://cloud.google.com/storage/docs/metadata#generation-number. |
| `uri` | string | The Cloud Storage uri pointing to the ipynb file. Format: `gs://bucket/notebook_file.ipynb` |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntime` fields

| Field | Type | Description |
|---|---|---|
| `customContainerImage` | GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntimeContainerImage | A user-provided container image. The notebook executes inside this container on a managed container-host (COS) VM. |
| `vmImage` | GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntimeVmImage | A specific Compute Engine VM image to run the notebook on. |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntimeContainerImage` fields

| Field | Type | Description |
|---|---|---|
| `repository` | string | Required. The path to the container image repository. For example: `gcr.io/{project_id}/{image_name}`. |
| `tag` | string | Optional. The tag of the container image. If unset, defaults to `latest`. |

### `GoogleCloudAiplatformV1beta1NotebookExecutionJobWorkbenchRuntimeVmImage` fields

| Field | Type | Description |
|---|---|---|
| `family` | string | Use this VM image family to find the image; the newest image in this family is used. |
| `name` | string | Use this VM image name to find the image. |
| `project` | string | Required. The name of the Google Cloud project that this VM image belongs to. Format: `{project_id}`. |

### `GoogleCloudAiplatformV1beta1NotebookIdleShutdownConfig` fields

| Field | Type | Description |
|---|---|---|
| `idleShutdownDisabled` | boolean | Whether Idle Shutdown is disabled in this NotebookRuntimeTemplate. |
| `idleTimeout` | string (google-duration) | Required. Duration is accurate to the second. In Notebook, Idle Timeout is accurate to minute so the range of idle_timeout (second) is: 10 \* 60 ~ 1440 \* 60. |

### `GoogleCloudAiplatformV1beta1NotebookReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `consumeReservationType` | string enum | Required. Specifies the type of reservation from which this instance can consume resources: RESERVATION_ANY (default), RESERVATION_SPECIFIC, or RESERVATION_NONE. See Consuming reserved instances for examples. Values: `RESERVATION_AFFINITY_TYPE_UNSPECIFIED`, `RESERVATION_NONE`, `RESERVATION_ANY`, `RESERVATION_SPECIFIC`. |
| `key` | string | Optional. Corresponds to the label key of a reservation resource. To target a RESERVATION_SPECIFIC by name, use compute.googleapis.com/reservation-name as the key and specify the name of your reservation as its value. |
| `values` | `array<string>` | Optional. Corresponds to the label values of a reservation resource. This must be the full path name of Reservation. |

### `GoogleCloudAiplatformV1beta1NotebookRuntime` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntime was created. |
| `dataPersistentDiskSpec` | GoogleCloudAiplatformV1beta1PersistentDiskSpec | Output only. The specification of persistent disk attached to the notebook runtime as data disk storage. |
| `description` | string | The description of the NotebookRuntime. |
| `displayName` | string | Required. The display name of the NotebookRuntime. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Output only. Customer-managed encryption key spec for the notebook runtime. |
| `eucConfig` | GoogleCloudAiplatformV1beta1NotebookEucConfig | Output only. EUC configuration of the notebook runtime. |
| `expirationTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntime will be expired: 1. System Predefined NotebookRuntime: 24 hours after creation. After expiration, system predifined runtime will be deleted. 2. User created NotebookRuntime: 6 months after last upgrade. After expiration, user created runtime will be stopped and allowed for upgrade. |
| `healthState` | string enum | Output only. The health state of the NotebookRuntime. Values: `HEALTH_STATE_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`. |
| `idleShutdownConfig` | GoogleCloudAiplatformV1beta1NotebookIdleShutdownConfig | Output only. The idle shutdown configuration of the notebook runtime. |
| `isUpgradable` | boolean | Output only. Whether NotebookRuntime is upgradable. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your NotebookRuntime. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one NotebookRuntime (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. Following system labels exist for NotebookRuntime: \* "aiplatform.googleapis.com/notebook_runtime_gce_instance_id": output only, its value is the Compute Engine instance id. \* "aiplatform.googleapis.com/colab_enterprise_entry_service": its value is either "bigquery" or "vertex"; if absent, it should be "vertex". This is to describe the entry service, either BigQuery or Vertex. |
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | Output only. The specification of a single machine used by the notebook runtime. |
| `name` | string | Output only. The resource name of the NotebookRuntime. |
| `networkSpec` | GoogleCloudAiplatformV1beta1NetworkSpec | Output only. Network spec of the notebook runtime. |
| `networkTags` | `array<string>` | Optional. The Compute Engine tags to add to runtime (see Tagging instances (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `notebookRuntimeTemplateRef` | GoogleCloudAiplatformV1beta1NotebookRuntimeTemplateRef | Output only. The pointer to NotebookRuntimeTemplate this NotebookRuntime is created from. |
| `notebookRuntimeType` | string enum | Output only. The type of the notebook runtime. Values: `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED`, `USER_DEFINED`, `ONE_CLICK`. `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED` defaults to `USER_DEFINED`. |
| `proxyUri` | string | Output only. The proxy endpoint used to access the NotebookRuntime. |
| `reservationAffinity` | GoogleCloudAiplatformV1beta1NotebookReservationAffinity | Output only. Reservation Affinity of the notebook runtime. |
| `runtimeState` | string enum | Output only. The runtime (instance) state of the NotebookRuntime. Values: `RUNTIME_STATE_UNSPECIFIED`, `RUNNING`, `BEING_STARTED`, `BEING_STOPPED`, `STOPPED`, `BEING_UPGRADED`, `ERROR`, `INVALID`. |
| `runtimeUser` | string | Required. The user email of the NotebookRuntime. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | Output only. Deprecated: This field is no longer used and the "Vertex AI Notebook Service Account" (service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com) is used for the runtime workload identity. See https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account for more details. The service account that the NotebookRuntime workload runs as. |
| `shieldedVmConfig` | GoogleCloudAiplatformV1beta1ShieldedVmConfig | Output only. Runtime Shielded VM spec. |
| `softwareConfig` | GoogleCloudAiplatformV1beta1NotebookSoftwareConfig | Output only. Software config of the notebook runtime. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntime was most recently updated. |
| `version` | string | Output only. The VM os image version of NotebookRuntime. |

### `GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntimeTemplate was created. |
| `dataPersistentDiskSpec` | GoogleCloudAiplatformV1beta1PersistentDiskSpec | Optional. The specification of persistent disk attached to the runtime as data disk storage. |
| `description` | string | The description of the NotebookRuntimeTemplate. |
| `displayName` | string | Required. The display name of the NotebookRuntimeTemplate. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for the notebook runtime. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `eucConfig` | GoogleCloudAiplatformV1beta1NotebookEucConfig | EUC configuration of the NotebookRuntimeTemplate. |
| `idleShutdownConfig` | GoogleCloudAiplatformV1beta1NotebookIdleShutdownConfig | The idle shutdown configuration of NotebookRuntimeTemplate. This config will only be set when idle shutdown is enabled. |
| `isDefault` | boolean | Output only. Deprecated: This field has no behavior. Use notebook_runtime_type = 'ONE_CLICK' instead. The default template to use if not specified. REST JSON field name of the replacement (a separate field with its own type; see its row): `notebookRuntimeType` (`notebook_runtime_type` in the description). |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize the NotebookRuntimeTemplates. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | Optional. Immutable. The specification of a single machine for the template. |
| `name` | string | The resource name of the NotebookRuntimeTemplate. |
| `networkSpec` | GoogleCloudAiplatformV1beta1NetworkSpec | Optional. Network spec. |
| `networkTags` | `array<string>` | Optional. The Compute Engine tags to add to runtime (see Tagging instances (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `notebookRuntimeType` | string enum | Optional. Immutable. The type of the notebook runtime template. Values: `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED`, `USER_DEFINED`, `ONE_CLICK`. `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED` defaults to `USER_DEFINED`. |
| `reservationAffinity` | GoogleCloudAiplatformV1beta1NotebookReservationAffinity | Optional. Reservation Affinity of the notebook runtime template. |
| `serviceAccount` | string | Deprecated: This field is ignored and the "Vertex AI Notebook Service Account" (service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com) is used for the runtime workload identity. See https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account for more details. For NotebookExecutionJob, use NotebookExecutionJob.service_account instead. The service account that the runtime workload runs as. You can use any service account within the same project, but you must have the service account user permission to use the instance. If not specified, the Compute Engine default service account (https://cloud.google.com/compute/docs/access/service-accounts#default_service_account) is used. |
| `shieldedVmConfig` | GoogleCloudAiplatformV1beta1ShieldedVmConfig | Optional. Immutable. Runtime Shielded VM spec. |
| `softwareConfig` | GoogleCloudAiplatformV1beta1NotebookSoftwareConfig | Optional. The notebook software configuration of the notebook runtime. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this NotebookRuntimeTemplate was most recently updated. |

### `GoogleCloudAiplatformV1beta1NotebookRuntimeTemplateRef` fields

| Field | Type | Description |
|---|---|---|
| `notebookRuntimeTemplate` | string | Immutable. A resource name of the NotebookRuntimeTemplate. |

### `GoogleCloudAiplatformV1beta1NotebookSoftwareConfig` fields

| Field | Type | Description |
|---|---|---|
| `colabImage` | GoogleCloudAiplatformV1beta1ColabImage | Optional. Google-managed NotebookRuntime colab image. |
| `env` | `array<GoogleCloudAiplatformV1beta1EnvVar>` | Optional. Environment variables to be passed to the container. Maximum limit is 100. |
| `postStartupScriptConfig` | GoogleCloudAiplatformV1beta1PostStartupScriptConfig | Optional. Post startup script config. |

### `GoogleCloudAiplatformV1beta1ObservabilityConfig` fields

| Field | Type | Description |
|---|---|---|
| `artifactGcsBucket` | string | Optional. Customer bucket (`gs://bucket`) the media of observed turns is written to; unset means media is not persisted. |
| `observabilityEnabled` | boolean | Optional. Enables observability for this agent's sessions: OpenTelemetry span emission covering tool names, model names, token counts, latencies and status. If `false`, the other fields here are ignored. |
| `sensitiveLoggingEnabled` | boolean | Optional. Enables sensitive logging. Sensitive logging includes customer core content (prompts, model completions, tool argument payloads and tool responses). If `false`, those are sanitized and only structural attributes are recorded. No effect unless `observability_enabled` is true. Settable and returned, but NOT YET ENFORCED. Nothing reads it at runtime, so `true` does not currently cause content to be captured, and `false` is not what keeps content from being captured. Treat it as a recorded intention that takes effect when enforcement lands. |

### `GoogleCloudAiplatformV1beta1OmniHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. Adapter size for Omni LoRA tuning. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `epochCount` | string (int64) | Optional. Number of complete passes the model makes over the entire training dataset during training. |
| `learningRateMultiplier` | number (double) | Optional. Multiplier for adjusting the default learning rate. |
| `tuningTask` | string enum | Optional. The tuning task for Omni LoRA tuning. Values: `TUNING_TASK_UNSPECIFIED`, `TUNING_TASK_I2V`, `TUNING_TASK_T2V`. |

### `GoogleCloudAiplatformV1beta1OmniLoraTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `hyperParameters` | GoogleCloudAiplatformV1beta1OmniHyperParameters | Optional. Hyperparameters for Omni LoRA tuning. |
| `trainingDatasetUri` | string | Required. Cloud Storage path to the file containing training dataset for Omni LoRA tuning. The dataset must be formatted as a JSONL file. |

### `GoogleCloudAiplatformV1beta1OneOffSchedule` fields

| Field | Type | Description |
|---|---|---|
| `delay` | string (google-duration) | Relative delay before the single run. |
| `runAt` | string (google-datetime) | Absolute time to run at (e.g. 8 PM today). |

### `GoogleCloudAiplatformV1beta1OnlineEvaluator` fields

| Field | Type | Description |
|---|---|---|
| `agentResource` | string | Required. Immutable. The name of the agent that the OnlineEvaluator evaluates periodically. This value is used to filter the traces with a matching cloud.resource_id and link the evaluation results with relevant dashboards/UIs. This field is immutable. Once set, it cannot be changed. |
| `cloudObservability` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservability | Data source for the OnlineEvaluator, based on Google Cloud Observability stack (Cloud Trace & Cloud Logging). |
| `config` | GoogleCloudAiplatformV1beta1OnlineEvaluatorConfig | Required. Configuration for the OnlineEvaluator. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the OnlineEvaluator was created. |
| `displayName` | string | Optional. Human-readable name for the OnlineEvaluator. The name doesn't have to be unique. The name can consist of any UTF-8 characters. The maximum length is `63` characters. If the display name exceeds max characters, an `INVALID_ARGUMENT` error is returned. |
| `metricSources` | `array<GoogleCloudAiplatformV1beta1MetricSource>` | Required. A list of metric sources to be used for evaluating samples. At least one MetricSource must be provided. Right now, only predefined metrics and registered metrics are supported. Every registered metric must have `display_name` (or `title`) and `score_range` defined. Otherwise, the evaluations will fail. The maximum number of `metric_sources` is 25. |
| `name` | string | Identifier. The resource name of the OnlineEvaluator. Format: projects/{project}/locations/{location}/onlineEvaluators/{id}. |
| `state` | string enum | Output only. The state of the OnlineEvaluator. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `SUSPENDED`, `FAILED`, `WARNING`. |
| `stateDetails` | `array<GoogleCloudAiplatformV1beta1OnlineEvaluatorStateDetails>` | Output only. Contains additional information about the state of the OnlineEvaluator. This is used to provide more details in the event of a failure. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the OnlineEvaluator was last updated. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservability` fields

| Field | Type | Description |
|---|---|---|
| `logView` | string | Optional. Optional log view that will be used to query logs. If empty, the project's default view (`projects/{project_id}`) will be used. |
| `openTelemetry` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityOpenTelemetry | Data source follows OpenTelemetry convention. |
| `sessionScope` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScope | Scope online evaluation to OTel sessions (i.e. group of traces with the same conversation ID). |
| `traceScope` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityTraceScope | Scope online evaluation to single traces. |
| `traceView` | string | Optional. Optional trace view that will be used to query traces. If empty, the `_AllSpans` view from `_Trace` US bucket will be used, i.e. `projects/{project_id}/locations/us/buckets/_Trace/datasets/Spans/views/_AllSpans`. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate` fields

| Field | Type | Description |
|---|---|---|
| `comparisonOperator` | string enum | Required. The comparison operator to apply. Values: `COMPARISON_OPERATOR_UNSPECIFIED`, `LESS`, `LESS_OR_EQUAL`, `EQUAL`, `NOT_EQUAL`, `GREATER_OR_EQUAL`, `GREATER`. |
| `value` | number (float) | Required. The value to compare against. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityOpenTelemetry` fields

| Field | Type | Description |
|---|---|---|
| `semconvVersion` | string | Required. Defines which version OTel Semantic Convention the data follows. Can be "1.39.0" or newer. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScope` fields

| Field | Type | Description |
|---|---|---|
| `filter` | `array<GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScopePredicate>` | Optional. A list of predicates to filter sessions. Multiple predicates are combined using AND. The maximum number of predicates is 10. |
| `inactivityTrigger` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScopeInactivityTrigger | Session is considered ready for evaluation when there are no new traces for a specified period of inactivity. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScopeInactivityTrigger` fields

| Field | Type | Description |
|---|---|---|
| `threshold` | string (google-duration) | Required. The amount of time that must pass with no new traces before a session is considered ready for evaluation. This is a required field if InactivityTrigger is used. The value must be a positive duration no greater than 7 days (604800 seconds). |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilitySessionScopePredicate` fields

| Field | Type | Description |
|---|---|---|
| `duration` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the duration of a session (in seconds). |
| `modelCallErrors` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of LLM call errors within a session. |
| `modelCalls` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of underlying LLM calls within a session. |
| `serviceVersion` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityStringPredicate | Filter on the versions that served a session (`service.version` OTel resource attribute); matches if any of them is listed. At most one is allowed. On Vertex AI Agent Engine, this is the runtime revision id, currently set only for agents created via v1beta1. |
| `toolCallErrors` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of tool call errors within a session. |
| `toolCalls` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of underlying tool calls within a session. |
| `totalTokenUsage` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the total token usage within a session. |
| `userTurns` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the number of user turns within a session. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityStringPredicate` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Required. The values to match exactly (case-sensitive). Requires 1 to 20 values, each at most 128 characters long. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityTraceScope` fields

| Field | Type | Description |
|---|---|---|
| `filter` | `array<GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityTraceScopePredicate>` | Optional. A list of predicates to filter traces. Multiple predicates are combined using AND. The maximum number of predicates is 10. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityTraceScopePredicate` fields

| Field | Type | Description |
|---|---|---|
| `duration` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the duration of a trace (in seconds). |
| `serviceVersion` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityStringPredicate | Filter on the version that served a trace (`service.version` OTel resource attribute). At most one is allowed. On Vertex AI Agent Engine, this is the runtime revision id, currently set only for agents created via v1beta1. |
| `totalTokenUsage` | GoogleCloudAiplatformV1beta1OnlineEvaluatorCloudObservabilityNumericPredicate | Filter on the total token usage within a trace. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxEvaluatedSamplesPerRun` | string (int64) | Optional. The maximum number of evaluations to perform per run. If set to 0, the number is unbounded. |
| `randomSampling` | GoogleCloudAiplatformV1beta1OnlineEvaluatorConfigRandomSampling | Random sampling method. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorConfigRandomSampling` fields

| Field | Type | Description |
|---|---|---|
| `percentage` | integer (int32) | Required. The percentage of traces to sample for evaluation. Must be an integer between `1` and `100`. |

### `GoogleCloudAiplatformV1beta1OnlineEvaluatorStateDetails` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | Output only. Human-readable message describing the state of the OnlineEvaluator. |

### `GoogleCloudAiplatformV1beta1OptimizePromptRequest` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1Content | Required. The content of the prompt to optimize. |
| `optimizationTarget` | string enum | Optional. The optimization strategy to use. Values: `OPTIMIZATION_TARGET_UNSPECIFIED`, `OPTIMIZATION_TARGET_GENERAL`, `OPTIMIZATION_TARGET_GEMINI_NANO`, `OPTIMIZATION_TARGET_FEW_SHOT_RUBRICS`, `OPTIMIZATION_TARGET_FEW_SHOT_TARGET_RESPONSE`. `OPTIMIZATION_TARGET_UNSPECIFIED` defaults to `OPTIMIZATION_TARGET_GENERAL`. |

### `GoogleCloudAiplatformV1beta1OptimizePromptResponse` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1Content | Output only. The optimized prompt. |

### `GoogleCloudAiplatformV1beta1OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Cloud storage destination for evaluation output. |

### `GoogleCloudAiplatformV1beta1OutputFieldSpec` fields

| Field | Type | Description |
|---|---|---|
| `fieldName` | string | Required. The name of this field in the generated synthetic data, such as "email_subject" or "customer_review". |
| `fieldType` | string enum | Optional. The data type of the field. Defaults to CONTENT if not set. Values: `FIELD_TYPE_UNSPECIFIED`, `CONTENT`, `TEXT`, `IMAGE`, `AUDIO`. `FIELD_TYPE_UNSPECIFIED` defaults to `CONTENT`. |
| `guidance` | string | Optional. Specific instructions for the large language model on how to generate content for this particular field. While the LLM can sometimes infer content from the field name, providing explicit guidance is preferred. For example, for a field named "review", the guidance could be "A positive review about a coffee maker." |

### `GoogleCloudAiplatformV1beta1OutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `gcsOutputDirectory` | string | Output only. The full path of the Cloud Storage directory created, into which the evaluation results and aggregation results are written. |

### `GoogleCloudAiplatformV1beta1PSCAutomationConfig` fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | Output only. Error message if the PSC service automation failed. |
| `forwardingRule` | string | Output only. Forwarding rule created by the PSC service automation. |
| `ipAddress` | string | Output only. IP address rule created by the PSC service automation. |
| `network` | string | Required. The full name of the Google Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks). Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/get): `projects/{project}/global/networks/{network}`. |
| `projectId` | string | Required. Project id used to create forwarding rule. |
| `state` | string enum | Output only. The state of the PSC service automation. Values: `PSC_AUTOMATION_STATE_UNSPECIFIED`, `PSC_AUTOMATION_STATE_SUCCESSFUL`, `PSC_AUTOMATION_STATE_FAILED`. |

### `GoogleCloudAiplatformV1beta1PairwiseMetricInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1PairwiseMetricInstance | Required. Pairwise metric instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1PairwiseMetricSpec | Required. Spec for pairwise metric. |

### `GoogleCloudAiplatformV1beta1PairwiseMetricInstance` fields

| Field | Type | Description |
|---|---|---|
| `contentMapInstance` | GoogleCloudAiplatformV1beta1ContentMap | Key-value contents for the mutlimodality input, including text, image, video, audio, and pdf, etc. The key is placeholder in metric prompt template, and the value is the multimodal content. |
| `jsonInstance` | string | Instance specified as a json string. String key-value pairs are expected in the json_instance to render PairwiseMetricSpec.instance_prompt_template. |

### `GoogleCloudAiplatformV1beta1PairwiseMetricResult` fields

| Field | Type | Description |
|---|---|---|
| `customOutput` | GoogleCloudAiplatformV1beta1CustomOutput | Output only. Spec for custom output. |
| `explanation` | string | Output only. Explanation for pairwise metric score. |
| `pairwiseChoice` | string enum | Output only. Pairwise metric choice. Values: `PAIRWISE_CHOICE_UNSPECIFIED`, `BASELINE`, `CANDIDATE`, `TIE`. |

### `GoogleCloudAiplatformV1beta1PairwiseMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `baselineResponseFieldName` | string | Optional. The field name of the baseline response. |
| `candidateResponseFieldName` | string | Optional. The field name of the candidate response. |
| `customOutputFormatConfig` | GoogleCloudAiplatformV1beta1CustomOutputFormatConfig | Optional. CustomOutputFormatConfig allows customization of metric output. When this config is set, the default output is replaced with the raw output string. If a custom format is chosen, the `pairwise_choice` and `explanation` fields in the corresponding metric result will be empty. |
| `metricPromptTemplate` | string | Required. Metric prompt template for pairwise metric. |
| `systemInstruction` | string | Optional. System instructions for pairwise metric. |

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityInstance | Required. Pairwise question answering quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualitySpec | Required. Spec for pairwise question answering quality score metric. |

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `baselinePrediction` | string | Required. Output of the baseline model. |
| `context` | string | Required. Text to answer the question. |
| `instruction` | string | Required. Question Answering prompt for LLM. |
| `prediction` | string | Required. Output of the candidate model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering quality score. |
| `explanation` | string | Output only. Explanation for question answering quality score. |
| `pairwiseChoice` | string enum | Output only. Pairwise question answering prediction choice. Values: `PAIRWISE_CHOICE_UNSPECIFIED`, `BASELINE`, `CANDIDATE`, `TIE`. |

### `GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityInstance | Required. Pairwise summarization quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1PairwiseSummarizationQualitySpec | Required. Spec for pairwise summarization quality score metric. |

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `baselinePrediction` | string | Required. Output of the baseline model. |
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Required. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the candidate model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate.isDefault` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Corrected from the Discovery document: the `sliceDimensions` description of `ModelEvaluation` gives the filter as `slice.dimension = `, with the value dropped; the proto comment (`ModelEvaluation.slice_dimensions` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/model_evaluation.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/model_evaluation.proto) gives `slice.dimension = <dimension>`.
- Source inconsistency: the `allValues` description of `ModelEvaluationSlice.Slice.SliceSpec.SliceConfig` gives the example `{"all_values":{"value":true}}`, and Examples 4 and 5 of the `SliceConfig` schema description write `"all_values": { "value": true }`; the proto comments (https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/model_evaluation_slice.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/model_evaluation_slice.proto) have the same examples, and the field is `google.protobuf.BoolValue all_values = 3`. The Discovery type of `allValues` is boolean, and protobuf's `wrappers.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/wrappers.proto) says "The JSON representation for `BoolValue` is JSON `true` and `false`.", so in a REST JSON request the field is `"allValues": true`. The descriptions in the table are verbatim.
- Corrected from the Discovery document: the link https://cloud.google.com//compute/docs/networks-and-firewalls#networks has a double slash after the host name; this page shows it as https://cloud.google.com/compute/docs/networks-and-firewalls#networks.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudAiplatformV1beta1ModelMonitoringAlertConfig.notificationChannels`, `GoogleCloudAiplatformV1beta1ModelMonitoringNotificationSpecNotificationChannelConfig.notificationChannel`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1ModelVersionCheckpoint` (the schema; `deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1NasJob.enableRestrictedImageTraining` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1NotebookRuntime.serviceAccount` (its Discovery description). Replacement or status stated in the description: "Deprecated: This field is no longer used and the "Vertex AI Notebook Service Account" (service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com) is used for the runtime workload identity."
- Deprecated: `GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate.isDefault` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use notebook_runtime_type = 'ONE_CLICK' instead." "The default template to use if not specified." REST JSON field name of the replacement (a separate field with its own type; see its row): `notebookRuntimeType` (`notebook_runtime_type` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate.serviceAccount` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "For NotebookExecutionJob, use NotebookExecutionJob.service_account instead." "You can use any service account within the same project, but you must have the service account user permission to use the instance."
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
