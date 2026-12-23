---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1
---

# Agent Platform API message schemas (aiplatform) (part 6/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1EvaluationInstanceMapInstance`

- Instance data specified as a map.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationItem`

- EvaluationItem is a single evaluation request or result. The content of an EvaluationItem is immutable - it cannot be updated once created. EvaluationItems can be deleted when no longer needed.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationMetric`

- EvaluationMetric is a resource that represents a reusable metric configuration.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationParserConfig`

- Config for parsing LLM responses. It can be used to parse the LLM response to be evaluated, or the LLM response from LLM-based metrics/Autoraters.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationParserConfigCustomCodeParserConfig`

- Configuration for parsing the LLM response using custom code.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationPrompt`

- Prompt to be evaluated. This can represent a single-turn prompt or a multi-turn conversation for agent evaluations.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationPromptPromptTemplateData`

- Message to hold a prompt template and the values to populate the template.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationPromptUserScenario`

- User scenario to help simulate multi-turn agent running results.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRequest`

- A single evaluation request supporting input for both single-turn model generation and multi-turn agent execution traces. Valid input modes: 1. Inference Mode: `prompt` is set (containing text or AgentData context). 2. Offline Eval Mode: `prompt` is unset, and `candidate_responses` contains `agent_data` (the completed execution trace). Validation Rule: Either `prompt` must be set, OR at least one of the `candidate_responses` must contain `agent_data`. Metrics receive each candidate as an `EvaluationInstance`, whose fields are the names metrics can reference: `prompt` -> `prompt`, the candidate -> `response` (or `agent_eval_data` for `agent_data`), `golden_response` -> `reference`, `rubrics` -> `rubric_groups`, and `prompt.prompt_template_data.values` and `extra_context` -> `other_data`.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationResult`

- Evaluation result.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationResults`

- The results of the evaluation run.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRubricConfig`

- Configuration for a rubric group to be generated/saved for evaluation.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRun`

- EvaluationRun is a resource that represents a single evaluation run, which includes a set of prompts, model responses, evaluation configuration and the resulting metrics.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunDataSource`

- The data source for the evaluation run.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfig`

- The Evalution configuration used for the evaluation run.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfigAutoraterConfig`

- The autorater config used for the evaluation run.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfigOutputConfig`

- The output config for the evaluation run.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfigPromptTemplate`

- Prompt template used for inference.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfig`

- Defines the configuration for a candidate model or agent being evaluated. `InferenceConfig` encapsulates all the necessary information to invoke or scrape the candidate during the evaluation run. This includes direct model inference parameters, agent execution settings, and multi-turn scraping configurations (such as user simulators). It serves as the primary representation of the candidate across different stages of the evaluation process.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfigAgentRunConfig`

- Configuration for Agent Run.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfigAgentRunConfigUserSimulatorConfig`

- Used for multi-turn agent scraping. Contains configuration for a user simulator that uses an LLM to generate messages on behalf of the user.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfigSessionInput`

- Session input to run an Agent.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunMetric`

- The metric used for evaluation runs.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunMetricComputationBasedMetricSpec`

- Specification for a computation based metric.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunMetricLLMBasedMetricSpec`

- Specification for an LLM based metric.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunMetricPredefinedMetricSpec`

- Specification for a pre-defined metric.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunMetricRubricBasedMetricSpec`

- Specification for a metric that is based on rubrics.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunMetricRubricBasedMetricSpecRepeatedRubrics`

- Defines a list of rubrics, used when providing rubrics inline.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationRunMetricRubricGenerationSpec`

- Specification for how rubrics should be generated.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationSet`

- EvaluationSet is a collection of related EvaluationItems that are evaluated together.
- Version: v1

### `GoogleCloudAiplatformV1Event`

- An edge describing the relationship between an Artifact and an Execution in a lineage graph.
- Version: v1

### `GoogleCloudAiplatformV1EventActions`

- Actions are parts of events that are executed by the agent.
- Version: v1

### `GoogleCloudAiplatformV1EventMetadata`

- Metadata relating to a LLM response event.
- Version: v1

### `GoogleCloudAiplatformV1ExactMatchInput`

- Input for exact match metric.
- Version: v1

### `GoogleCloudAiplatformV1ExactMatchInstance`

- Spec for exact match instance.
- Version: v1

### `GoogleCloudAiplatformV1ExactMatchMetricValue`

- Exact match metric value for an instance.
- Version: v1

### `GoogleCloudAiplatformV1ExactMatchResults`

- Results for exact match metric.
- Version: v1

### `GoogleCloudAiplatformV1ExactMatchSpec`

- Spec for exact match metric - returns 1 if prediction and reference exactly matches, otherwise 0.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1Examples`

- Example-based explainability that returns the nearest neighbors from the provided dataset.
- Version: v1

### `GoogleCloudAiplatformV1ExamplesExampleGcsSource`

- The Cloud Storage input instances.
- Version: v1

### `GoogleCloudAiplatformV1ExamplesOverride`

- Overrides for example-based explanations.
- Version: v1

### `GoogleCloudAiplatformV1ExamplesRestrictionsNamespace`

- Restrictions namespace for example-based explanations overrides.
- Version: v1

### `GoogleCloudAiplatformV1ExecutableCode`

- Code generated by the model that is meant to be executed, and the result returned to the model. Generated when using the `CodeExecution` tool, in which the code will be automatically executed, and a corresponding CodeExecutionResult will also be generated.
- Version: v1

### `GoogleCloudAiplatformV1ExecuteCodeRequest`

- Request message for SandboxEnvironmentExecutionService.ExecuteCode.
- Version: v1

### `GoogleCloudAiplatformV1ExecuteCodeResponse`

- Response message for SandboxEnvironmentExecutionService.ExecuteCode.
- Version: v1

### `GoogleCloudAiplatformV1ExecuteSandboxEnvironmentRequest`

- Request message for SandboxEnvironmentExecutionService.Execute.
- Version: v1

### `GoogleCloudAiplatformV1ExecuteSandboxEnvironmentResponse`

- Response message for SandboxEnvironmentExecutionService.Execute.
- Version: v1

### `GoogleCloudAiplatformV1Execution`

- Instance of a general execution.
- Version: v1

### `GoogleCloudAiplatformV1ExplainRequest`

- Request message for PredictionService.Explain.
- Version: v1

### `GoogleCloudAiplatformV1ExplainResponse`

- Response message for PredictionService.Explain.
- Version: v1

### `GoogleCloudAiplatformV1Explanation`

- Explanation of a prediction (provided in PredictResponse.predictions) produced by the Model on a given instance.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationMetadata`

- Metadata describing the Model's input and output for explanation.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationMetadataInputMetadata`

- Metadata of the input of a feature. Fields other than InputMetadata.input_baselines are applicable only for Models that are using Vertex AI-provided images for Tensorflow.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationMetadataInputMetadataFeatureValueDomain`

- Domain details of the input feature value. Provides numeric information about the feature, such as its range (min, max). If the feature has been pre-processed, for example with z-scoring, then it provides information about how to recover the original feature. For example, if the input feature is an image and it has been pre-processed to obtain 0-mean and stddev = 1 values, then original_mean, and original_stddev refer to the mean and stddev of the original feature (e.g. image tensor) from which input feature (with mean = 0 and stddev = 1) was obtained.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationMetadataInputMetadataVisualization`

- Visualization configurations for image explanation.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationMetadataOutputMetadata`

- Metadata of the prediction output to be explained.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationMetadataOverride`

- The ExplanationMetadata entries that can be overridden at online explanation time.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationMetadataOverrideInputMetadataOverride`

- The input metadata entries to be overridden.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationParameters`

- Parameters to configure explaining for Model's predictions.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationSpec`

- Specification of Model explanation.
- Version: v1

### `GoogleCloudAiplatformV1ExplanationSpecOverride`

- The ExplanationSpec entries that can be overridden at online explanation time.
- Version: v1

### `GoogleCloudAiplatformV1ExportDataConfig`

- Describes what part of the Dataset is to be exported, the destination of the export and how to export.
- Version: v1

### `GoogleCloudAiplatformV1ExportDataOperationMetadata`

- Runtime operation information for DatasetService.ExportData.
- Version: v1

### `GoogleCloudAiplatformV1ExportDataRequest`

- Request message for DatasetService.ExportData.
- Version: v1

### `GoogleCloudAiplatformV1ExportDataResponse`

- Response message for DatasetService.ExportData.
- Version: v1

### `GoogleCloudAiplatformV1ExportFeatureValuesOperationMetadata`

- Details of operations that exports Features values.
- Version: v1

### `GoogleCloudAiplatformV1ExportFeatureValuesRequest`

- Request message for FeaturestoreService.ExportFeatureValues.
- Version: v1

### `GoogleCloudAiplatformV1ExportFeatureValuesRequestFullExport`

- Describes exporting all historical Feature values of all entities of the EntityType between \[start_time, end_time\].
- Version: v1

### `GoogleCloudAiplatformV1ExportFeatureValuesRequestSnapshotExport`

- Describes exporting the latest Feature values of all entities of the EntityType between \[start_time, snapshot_time\].
- Version: v1

### `GoogleCloudAiplatformV1ExportFeatureValuesResponse`

- Response message for FeaturestoreService.ExportFeatureValues.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1ExportFilterSplit`

- Assigns input data to training, validation, and test sets based on the given filters, data pieces not matched by any filter are ignored. Currently only supported for Datasets containing DataItems. If any of the filters in this message are to match nothing, then they can be set as '-' (the minus sign). Supported only for unstructured Datasets.
- Version: v1

### `GoogleCloudAiplatformV1ExportFractionSplit`

- Assigns the input data to training, validation, and test sets as per the given fractions. Any of `training_fraction`, `validation_fraction` and `test_fraction` may optionally be provided, they must sum to up to 1. If the provided ones sum to less than 1, the remainder is assigned to sets as decided by Vertex AI. If none of the fractions are set, by default roughly 80% of data is used for training, 10% for validation, and 10% for test.
- Version: v1

### `GoogleCloudAiplatformV1ExportModelOperationMetadata`

- Details of ModelService.ExportModel operation.
- Version: v1

### `GoogleCloudAiplatformV1ExportModelOperationMetadataOutputInfo`

- Further describes the output of the ExportModel. Supplements ExportModelRequest.OutputConfig.
- Version: v1

### `GoogleCloudAiplatformV1ExportModelRequest`

- Request message for ModelService.ExportModel.
- Version: v1

### `GoogleCloudAiplatformV1ExportModelRequestOutputConfig`

- Output configuration for the Model export.
- Version: v1

### `GoogleCloudAiplatformV1ExportModelResponse`

- Response message of ModelService.ExportModel operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1ExportTensorboardTimeSeriesDataRequest`

- Request message for TensorboardService.ExportTensorboardTimeSeriesData.
- Version: v1

### `GoogleCloudAiplatformV1ExportTensorboardTimeSeriesDataResponse`

- Response message for TensorboardService.ExportTensorboardTimeSeriesData.
- Version: v1

### `GoogleCloudAiplatformV1ExternalApi`

- Retrieve from data source powered by external API for grounding. The external API is not owned by Google, but need to follow the pre-defined API spec.
- Version: v1

### `GoogleCloudAiplatformV1ExternalApiElasticSearchParams`

- The search parameters to use for the ELASTIC_SEARCH spec.
- Version: v1

### `GoogleCloudAiplatformV1ExternalApiSimpleSearchParams`

- The search parameters to use for SIMPLE_SEARCH spec.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1Fact`

- The fact used in grounding.
- Version: v1

### `GoogleCloudAiplatformV1FasterDeploymentConfig`

- Configuration for faster model deployment.
- Version: v1

### `GoogleCloudAiplatformV1Feature`

- Feature Metadata information. For example, color is a feature that describes an apple.
- Version: v1

### `GoogleCloudAiplatformV1FeatureGroup`

- Vertex AI Feature Group.
- Version: v1

### `GoogleCloudAiplatformV1FeatureGroupBigQuery`

- Input source type for BigQuery Tables and Views.
- Version: v1

### `GoogleCloudAiplatformV1FeatureGroupBigQueryTimeSeries`

- Version: v1

### `GoogleCloudAiplatformV1FeatureMonitoringStatsAnomaly`

- A list of historical SnapshotAnalysis or ImportFeaturesAnalysis stats requested by user, sorted by FeatureStatsAnomaly.start_time descending.
- Version: v1

### `GoogleCloudAiplatformV1FeatureNoiseSigma`

- Noise sigma by features. Noise sigma represents the standard deviation of the gaussian kernel that will be used to add noise to interpolated inputs prior to computing gradients.
- Version: v1

### `GoogleCloudAiplatformV1FeatureNoiseSigmaNoiseSigmaForFeature`

- Noise sigma for a single feature.
- Version: v1

### `GoogleCloudAiplatformV1FeatureOnlineStore`

- Vertex AI Feature Online Store provides a centralized repository for serving ML features and embedding indexes at low latency. The Feature Online Store is a top-level container.
- Version: v1

### `GoogleCloudAiplatformV1FeatureOnlineStoreBigtable`

- Version: v1

### `GoogleCloudAiplatformV1FeatureOnlineStoreBigtableAutoScaling`

- Version: v1

### `GoogleCloudAiplatformV1FeatureOnlineStoreBigtableBigtableMetadata`

- Metadata of the Bigtable instance. This is used by direct read access to the Bigtable in tenant project.
- Version: v1

### `GoogleCloudAiplatformV1FeatureOnlineStoreDedicatedServingEndpoint`

- The dedicated serving endpoint for this FeatureOnlineStore. Only need to set when you choose Optimized storage type. Public endpoint is provisioned by default.
- Version: v1

### `GoogleCloudAiplatformV1FeatureOnlineStoreOptimized`

- Optimized storage type
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1FeatureSelector`

- Selector for Features of an EntityType.
- Version: v1

### `GoogleCloudAiplatformV1FeatureStatsAnomaly`

- Stats and Anomaly generated at specific timestamp for specific Feature. The start_time and end_time are used to define the time range of the dataset that current stats belongs to, e.g. prediction traffic is bucketed into prediction datasets by time window. If the Dataset is not defined by time window, start_time = end_time. Timestamp of the stats and anomalies always refers to end_time. Raw stats and anomalies are stored in stats_uri or anomaly_uri in the tensorflow defined protos. Field data_stats contains almost identical information with the raw stats in Vertex AI defined proto, for UI to display.
- Version: v1

### `GoogleCloudAiplatformV1FeatureValue`

- Value for a feature.
- Version: v1

### `GoogleCloudAiplatformV1FeatureValueDestination`

- A destination location for Feature values and format.
- Version: v1

### `GoogleCloudAiplatformV1FeatureValueList`

- Container for list of values.
- Version: v1

### `GoogleCloudAiplatformV1FeatureValueMetadata`

- Metadata of feature value.
- Version: v1

### `GoogleCloudAiplatformV1FeatureView`

- FeatureView is representation of values that the FeatureOnlineStore will serve based on its syncConfig.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewBigQuerySource`

- Version: v1

### `GoogleCloudAiplatformV1FeatureViewBigtableMetadata`

- Metadata for the Cloud Bigtable that supports directly interacting Bigtable instances.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewDataKey`

- Lookup key for a feature view.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewDataKeyCompositeKey`

- ID that is comprised from several parts (columns).
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewDirectWriteRequest`

- Request message for FeatureOnlineStoreService.FeatureViewDirectWrite.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewDirectWriteRequestDataKeyAndFeatureValues`

- A data key and associated feature values to write to the feature view.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeature`

- Feature name & value pair.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewDirectWriteResponse`

- Response message for FeatureOnlineStoreService.FeatureViewDirectWrite.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewDirectWriteResponseWriteResponse`

- Details about the write for each key.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewFeatureRegistrySource`

- A Feature Registry source for features that need to be synced to Online Store.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewFeatureRegistrySourceFeatureGroup`

- Features belonging to a single feature group that will be synced to Online Store.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewIndexConfig`

- Configuration for vector indexing.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewIndexConfigBruteForceConfig`

- Configuration options for using brute force search.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1FeatureViewIndexConfigTreeAHConfig`

- Configuration options for the tree-AH algorithm.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewOptimizedConfig`

- Configuration for FeatureViews created in Optimized FeatureOnlineStore.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewSync`

- FeatureViewSync is a representation of sync operation which copies data from data source to Feature View in Online Store.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewSyncConfig`

- Configuration for Sync. Only one option is set.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewSyncSyncSummary`

- Summary from the Sync job. For continuous syncs, the summary is updated periodically. For batch syncs, it gets updated on completion of the sync.
- Version: v1

### `GoogleCloudAiplatformV1FeatureViewVertexRagSource`

- A Vertex Rag source for features that need to be synced to Online Store.
- Version: v1

### `GoogleCloudAiplatformV1Featurestore`

- Vertex AI Feature Store provides a centralized repository for organizing, storing, and serving ML features. The Featurestore is a top-level container for your features and their values.
- Version: v1

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfig`

- Configuration of how features in Featurestore are monitored.
- Version: v1

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfigImportFeaturesAnalysis`

- Configuration of the Featurestore's ImportFeature Analysis Based Monitoring. This type of analysis generates statistics for values of each Feature imported by every ImportFeatureValues operation.
- Version: v1

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfigSnapshotAnalysis`

- Configuration of the Featurestore's Snapshot Analysis Based Monitoring. This type of analysis generates statistics for each Feature based on a snapshot of the latest feature value of each entities every monitoring_interval.
- Version: v1

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfigThresholdConfig`

- The config for Featurestore Monitoring threshold.
- Version: v1

### `GoogleCloudAiplatformV1FeaturestoreOnlineServingConfig`

- OnlineServingConfig specifies the details for provisioning online serving resources.
- Version: v1

### `GoogleCloudAiplatformV1FeaturestoreOnlineServingConfigScaling`

- Online serving scaling configuration. If min_node_count and max_node_count are set to the same value, the cluster will be configured with the fixed number of node (no auto-scaling).
- Version: v1

### `GoogleCloudAiplatformV1FetchFeatureValuesRequest`

- Request message for FeatureOnlineStoreService.FetchFeatureValues. All the features under the requested feature view will be returned.
- Version: v1

### `GoogleCloudAiplatformV1FetchFeatureValuesResponse`

- Response message for FeatureOnlineStoreService.FetchFeatureValues
- Version: v1

### `GoogleCloudAiplatformV1FetchFeatureValuesResponseFeatureNameValuePairList`

- Response structure in the format of key (feature name) and (feature) value pair.
- Version: v1

### `GoogleCloudAiplatformV1FetchFeatureValuesResponseFeatureNameValuePairListFeatureNameValuePair`

- Feature name & value pair.
- Version: v1

### `GoogleCloudAiplatformV1FetchPredictOperationRequest`

- Request message for PredictionService.FetchPredictOperation.
- Version: v1

### `GoogleCloudAiplatformV1FileData`

- URI-based data. A FileData message contains a URI pointing to data of a specific media type. It is used to represent images, audio, and video stored in Google Cloud Storage.
- Version: v1

### `GoogleCloudAiplatformV1FileStatus`

- RagFile status.
- Version: v1

### `GoogleCloudAiplatformV1FilterSplit`

- Assigns input data to training, validation, and test sets based on the given filters, data pieces not matched by any filter are ignored. Currently only supported for Datasets containing DataItems. If any of the filters in this message are to match nothing, then they can be set as '-' (the minus sign). Supported only for unstructured Datasets.
- Version: v1

### `GoogleCloudAiplatformV1FindNeighborsRequest`

- The request message for MatchService.FindNeighbors.
- Version: v1

### `GoogleCloudAiplatformV1FindNeighborsRequestQuery`

- A query to find a number of the nearest neighbors (most similar vectors) of a vector.
- Version: v1

### `GoogleCloudAiplatformV1FindNeighborsRequestQueryRRF`

- Parameters for RRF algorithm that combines search results.
- Version: v1

### `GoogleCloudAiplatformV1FindNeighborsResponse`

- The response message for MatchService.FindNeighbors.
- Version: v1

### `GoogleCloudAiplatformV1FindNeighborsResponseNearestNeighbors`

- Nearest neighbors for one query.
- Version: v1

### `GoogleCloudAiplatformV1FindNeighborsResponseNeighbor`

- A neighbor of the query vector.
- Version: v1

### `GoogleCloudAiplatformV1FluencyInput`

- Input for fluency metric.
- Version: v1

### Shape of `GoogleCloudAiplatformV1EvaluationInstanceMapInstance`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "mapInstance": "map<string, GoogleCloudAiplatformV1EvaluationInstanceInstanceData>"
}
```

### Example `GoogleCloudAiplatformV1EvaluationInstanceMapInstance` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "mapInstance": {}
}
```

## Options / Props

### `GoogleCloudAiplatformV1EvaluationInstanceMapInstance` fields

| Field | Type | Description |
|---|---|---|
| `mapInstance` | `map<string, GoogleCloudAiplatformV1EvaluationInstanceInstanceData>` | Optional. Map of instance data. |

### `GoogleCloudAiplatformV1EvaluationItem` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this item was created. |
| `displayName` | string | Required. The display name of the EvaluationItem. |
| `error` | GoogleRpcStatus | Output only. Error for the evaluation item. |
| `evaluationItemType` | string enum | Required. The type of the EvaluationItem. Values: `EVALUATION_ITEM_TYPE_UNSPECIFIED`, `REQUEST`, `RESULT`. |
| `evaluationRequest` | GoogleCloudAiplatformV1EvaluationRequest | The request to evaluate. |
| `evaluationResponse` | GoogleCloudAiplatformV1EvaluationResult | Output only. The response from evaluation. |
| `gcsUri` | string | The Cloud Storage object where the request or response is stored. |
| `labels` | `map<string, string>` | Optional. Labels for the EvaluationItem. |
| `metadata` | any | Optional. Metadata for the EvaluationItem. |
| `name` | string | Identifier. The resource name of the EvaluationItem. Format: `projects/{project}/locations/{location}/evaluationItems/{evaluation_item}` |

### `GoogleCloudAiplatformV1EvaluationMetric` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the EvaluationMetric was created. |
| `description` | string | Optional. A description of the EvaluationMetric. |
| `displayName` | string | Required. The user-friendly display name for the EvaluationMetric. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Customer-managed encryption key spec for this EvaluationMetric. If set, this EvaluationMetric will be secured by this key. |
| `gcsUri` | string | Optional. The Google Cloud Storage URI that stores the metric specification.. |
| `labels` | `map<string, string>` | Optional. Labels for the evaluation metric. |
| `metric` | GoogleCloudAiplatformV1Metric | Optional. The metric configuration. Only LLMMetric and CustomCodeExecutionMetric are supported. |
| `name` | string | Identifier. The resource name of the EvaluationMetric. Format: `projects/{project}/locations/{location}/evaluationMetrics/{evaluation_metric}` |
| `updateTime` | string (google-datetime) | Output only. The time when the EvaluationMetric was last updated. |

### `GoogleCloudAiplatformV1EvaluationParserConfig` fields

| Field | Type | Description |
|---|---|---|
| `customCodeParserConfig` | GoogleCloudAiplatformV1EvaluationParserConfigCustomCodeParserConfig | Optional. Use custom code to parse the LLM response. |

### `GoogleCloudAiplatformV1EvaluationParserConfigCustomCodeParserConfig` fields

| Field | Type | Description |
|---|---|---|
| `parsingFunction` | string | Required. Python function for parsing results. The function should be defined within this string. The function takes a list of strings (LLM responses) and should return either a list of dictionaries (for rubrics) or a single dictionary (for a metric result). Example function signature: def parse(responses: list\[str\]) -> list\[dict\[str, Any\]\] \| dict\[str, Any\]: When parsing rubrics, return a list of dictionaries, where each dictionary represents a Rubric. Example for rubrics: \[ { "content": {"property": {"description": "The response is factual."}}, "type": "FACTUALITY", "importance": "HIGH" }, { "content": {"property": {"description": "The response is fluent."}}, "type": "FLUENCY", "importance": "MEDIUM" } \] When parsing critique results, return a dictionary representing a MetricResult. Example for a metric result: { "score": 0.8, "explanation": "The model followed most instructions.", "rubric_verdicts": \[...\] } ... code for result extraction and aggregation |

### `GoogleCloudAiplatformV1EvaluationPrompt` fields

| Field | Type | Description |
|---|---|---|
| `agentData` | GoogleCloudAiplatformV1AgentData | Optional. Represents the complete execution trace of a multi-turn conversation, which can involve single or multiple agents. This serves as the input context for agent scraping. |
| `promptTemplateData` | GoogleCloudAiplatformV1EvaluationPromptPromptTemplateData | Prompt template data. |
| `text` | string | Text prompt. |
| `userScenario` | GoogleCloudAiplatformV1EvaluationPromptUserScenario | Optional. The generated user scenario used to drive multi-turn agent running results. |
| `value` | any | Fields and values that can be used to populate the prompt template. |

### `GoogleCloudAiplatformV1EvaluationPromptPromptTemplateData` fields

| Field | Type | Description |
|---|---|---|
| `values` | `map<string, GoogleCloudAiplatformV1Content>` | The values for fields in the prompt template. |

### `GoogleCloudAiplatformV1EvaluationPromptUserScenario` fields

| Field | Type | Description |
|---|---|---|
| `conversationPlan` | string | Required. The plan for the conversation, used to drive the multi-turn agent run and generate the simulated agent evaluation dataset. |
| `startingPrompt` | string | Required. The prompt that starts the conversation between the simulated user and the agent under test. |

### `GoogleCloudAiplatformV1EvaluationRequest` fields

| Field | Type | Description |
|---|---|---|
| `candidateResponses` | `array<GoogleCloudAiplatformV1CandidateResponse>` | Optional. Responses from model under test and other baseline models for comparison. |
| `goldenResponse` | GoogleCloudAiplatformV1CandidateResponse | Optional. The Ideal response or ground truth. |
| `prompt` | GoogleCloudAiplatformV1EvaluationPrompt | Optional. The request/prompt to evaluate. |
| `rubrics` | `map<string, GoogleCloudAiplatformV1RubricGroup>` | Optional. Named groups of rubrics associated with this prompt. The key is a user-defined name for the rubric group. |

### `GoogleCloudAiplatformV1EvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `candidateResults` | `array<GoogleCloudAiplatformV1CandidateResult>` | Optional. The results for the metric. |
| `evaluationRequest` | string | Required. The request item that was evaluated. Format: projects/{project}/locations/{location}/evaluationItems/{evaluation_item} |
| `evaluationRun` | string | Required. The evaluation run that was used to generate the result. Format: projects/{project}/locations/{location}/evaluationRuns/{evaluation_run} |
| `metadata` | any | Optional. Metadata about the evaluation result. |
| `metric` | string | Required. The metric that was evaluated. |
| `request` | GoogleCloudAiplatformV1EvaluationRequest | Required. The request that was evaluated. |

### `GoogleCloudAiplatformV1EvaluationResults` fields

| Field | Type | Description |
|---|---|---|
| `evaluationSet` | string | The evaluation set where item level results are stored. |
| `summaryMetrics` | GoogleCloudAiplatformV1SummaryMetrics | Optional. The summary metrics for the evaluation run. |

### `GoogleCloudAiplatformV1EvaluationRubricConfig` fields

| Field | Type | Description |
|---|---|---|
| `predefinedRubricGenerationSpec` | GoogleCloudAiplatformV1EvaluationRunMetricPredefinedMetricSpec | Dynamically generate rubrics using a predefined spec. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1EvaluationRunMetricRubricGenerationSpec | Dynamically generate rubrics using this specification. |
| `rubricGroupKey` | string | Required. The key used to save the generated rubrics. If a generation spec is provided, this key will be used for the name of the generated rubric group. Otherwise, this key will be used to look up the existing rubric group on the evaluation item. Note that if a rubric group key is specified on both a rubric config and an evaluation metric, the key from the metric will be used to select the rubrics for evaluation. |

### `GoogleCloudAiplatformV1EvaluationRun` fields

| Field | Type | Description |
|---|---|---|
| `completionTime` | string (google-datetime) | Output only. Time when the evaluation run was completed. |
| `createTime` | string (google-datetime) | Output only. Time when the evaluation run was created. |
| `dataSource` | GoogleCloudAiplatformV1EvaluationRunDataSource | Required. The data source for the evaluation run. |
| `displayName` | string | Required. The display name of the Evaluation Run. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Customer-managed encryption key spec for this EvaluationRun. If set, this EvaluationRun will be secured by this key. |
| `error` | GoogleRpcStatus | Output only. Only populated when the evaluation run's state is FAILED or CANCELLED. |
| `evaluationConfig` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfig | Optional. The configuration used for the evaluation. Optional when analysis_configs is provided. |
| `evaluationResults` | GoogleCloudAiplatformV1EvaluationResults | Output only. The results of the evaluation run. Only populated when the evaluation run's state is SUCCEEDED. |
| `evaluationSetSnapshot` | string | Output only. The specific evaluation set of the evaluation run. For runs with an evaluation set input, this will be that same set. For runs with BigQuery input, it's the sampled BigQuery dataset. |
| `inferenceConfigs` | `map<string, GoogleCloudAiplatformV1EvaluationRunInferenceConfig>` | Optional. The candidate to inference config map for the evaluation run. The candidate can be up to 128 characters long and can consist of any UTF-8 characters. |
| `labels` | `map<string, string>` | Optional. Labels for the evaluation run. |
| `metadata` | any | Optional. Metadata about the evaluation run, can be used by the caller to store additional tracking information about the evaluation run. |
| `name` | string | Identifier. The resource name of the EvaluationRun. This is a unique identifier. Format: `projects/{project}/locations/{location}/evaluationRuns/{evaluation_run}` |
| `serviceAccount` | string | Optional. The service account to run the evaluation run as. If set, the run uses this service account to access Google Cloud resources. Access is limited to the IAM permissions that you grant to the service account. Must be provided if an inference config sets `harbor_run_config`, `data_agent_config`. If no inference config requires this field, setting it returns an error. The caller must have the `iam.serviceAccounts.actAs` permission on this service account, and the project's Vertex AI Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) must have the `roles/iam.serviceAccountTokenCreator` role on it. |
| `state` | string enum | Output only. The state of the evaluation run. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `INFERENCE`, `GENERATING_RUBRICS`, `GENERATING_LOSS_CLUSTERS`. |

### `GoogleCloudAiplatformV1EvaluationRunDataSource` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryRequestSet` | GoogleCloudAiplatformV1BigQueryRequestSet | Evaluation data in bigquery. |
| `evaluationSet` | string | The EvaluationSet resource name. Format: `projects/{project}/locations/{location}/evaluationSets/{evaluation_set}` |

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowCrossRegionModel` | boolean | Optional. Allows judge models to be called outside the data residency jurisdiction of the run location (for example, on the `global` endpoint). A jurisdiction is the boundary ML processing is guaranteed to stay in, such as the US for `us-central1`. The service picks where to call each judge model as follows: 1. Fully-qualified model name (`projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}`): called in `{location}`. If `{location}` is outside the run location's jurisdiction, this flag must be true or the request fails. 2. Gemini model given by ID, or chosen by the service (for example, for predefined metrics): called in the run location. If the model isn't served there, it's called on the jurisdiction's multi-region endpoint (`us` for `us-*` regions). If it isn't served in the jurisdiction either, it's called on the `global` endpoint when this flag is true; otherwise the request fails. 3. Partner model given by ID: called in the model's default region. If that region is outside the run location's jurisdiction, this flag must be true or the request fails. |
| `autoraterConfig` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfigAutoraterConfig | Optional. The autorater config for the evaluation run. |
| `cloudLoggingConfig` | GoogleCloudAiplatformV1CloudLoggingConfig | Optional. Configuration for exporting evaluation results to Cloud Logging. |
| `datasetCustomMetrics` | `array<GoogleCloudAiplatformV1DatasetCustomMetric>` | Optional. Specifications for custom dataset-level aggregations. |
| `lossAnalysisConfig` | `array<GoogleCloudAiplatformV1LossAnalysisConfig>` | Optional. Specifications for loss analysis. Each config can be specified for one metric. |
| `metrics` | `array<GoogleCloudAiplatformV1EvaluationRunMetric>` | Optional. The metrics to be calculated in the evaluation run. Required when analysis_configs is not set. |
| `outputConfig` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfigOutputConfig | Optional. The output config for the evaluation run. |
| `promptTemplate` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfigPromptTemplate | The prompt template used for inference. The values for variables in the prompt template are defined in EvaluationItem.EvaluationPrompt.PromptTemplateData.values. |
| `rubricConfigs` | `array<GoogleCloudAiplatformV1EvaluationRubricConfig>` | Optional. The rubric configs for the evaluation run. They are used to generate rubrics which can be used by rubric-based metrics. Multiple rubric configs can be specified for rubric generation but only one rubric config can be used for a rubric-based metric. If more than one rubric config is provided, the evaluation metric must specify a rubric group key. Note that if a generation spec is specified on both a rubric config and an evaluation metric, the rubrics generated for the metric will be used for evaluation. |

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfigAutoraterConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoraterModel` | string | Optional. The fully qualified name of the publisher model or tuned autorater endpoint to use. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Tuned model endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `generationConfig` | GoogleCloudAiplatformV1GenerationConfig | Optional. Configuration options for model generation and outputs. |
| `sampleCount` | integer (int32) | Optional. Number of samples for each instance in the dataset. If not specified, the default is 4. Minimum value is 1, maximum value is 32. |

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfigOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1BigQueryDestination | BigQuery destination for evaluation output. |
| `gcsDestination` | GoogleCloudAiplatformV1GcsDestination | Cloud Storage destination for evaluation output. |

### `GoogleCloudAiplatformV1EvaluationRunEvaluationConfigPromptTemplate` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Prompt template stored in Cloud Storage. Format: "gs://my-bucket/file-name.txt". |
| `promptTemplate` | string | Inline prompt template. Template variables should be in the format "{var_name}". Example: "Translate the following from {source_lang} to {target_lang}: {text}" |

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentRunConfig` | GoogleCloudAiplatformV1EvaluationRunInferenceConfigAgentRunConfig | Optional. Agent run config. |
| `agents` | `map<string, GoogleCloudAiplatformV1AgentConfig>` | Optional. Contains the static configurations for each agent in the system. Key: agent_id (matches the `author` field in events). Value: The static configuration of the agent. |
| `generationConfig` | GoogleCloudAiplatformV1GenerationConfig | Optional. Generation config. |
| `model` | string | Optional. The fully qualified name of the publisher model or endpoint to use. Anthropic and Llama third-party models are also supported through Model Garden. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Third-party model formats: `projects/{project}/locations/{location}/publishers/anthropic/models/{model}` or `projects/{project}/locations/{location}/publishers/llama/models/{model}` Endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `parallelism` | integer (int32) | Optional. The parallelism of the evaluation run for the inference step. If not specified, the default parallelism will be used. |
| `promptTemplate` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfigPromptTemplate | Optional. The prompt template used for inference. The values for variables in the prompt template are defined in EvaluationItem.EvaluationPrompt.PromptTemplateData.values. If not specified, the prompt template in the EvaluationConfig will be used. |

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfigAgentRunConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentEngine` | string | Optional. The resource name of the Agent Engine. Format: projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine} For example: projects/123/locations/us-central1/reasoningEngines/456 |
| `dataAgentConfig` | GoogleCloudAiplatformV1DataAgentConfig | Optional. Config for scraping a Gemini Data Analytics data agent. The scraping service runs the agent via the DataChatService Chat API and returns the resulting trajectory for evaluation. |
| `geminiAgentConfig` | GoogleCloudAiplatformV1GeminiAgentConfig | Optional. Config for scraping a Gemini Agent via the Interactions API. The scraping service creates interactions against the agent and returns the resulting interaction traces for evaluation. |
| `sessionInput` | GoogleCloudAiplatformV1EvaluationRunInferenceConfigSessionInput | Optional. The session input to get agent running results. |
| `userSimulatorConfig` | GoogleCloudAiplatformV1EvaluationRunInferenceConfigAgentRunConfigUserSimulatorConfig | The configuration for a user simulator that uses an LLM to generate messages on behalf of the user. |

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfigAgentRunConfigUserSimulatorConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxTurn` | integer (int32) | Maximum number of invocations allowed by the multi-turn agent scraping. This property allows us to stop a run-off conversation, where the agent and the user simulator get into a never ending loop. The initial fixed prompt is also counted as an invocation. |
| `modelConfig` | GoogleCloudAiplatformV1GenerationConfig | The configuration for the model. |
| `modelName` | string | The model name to use for multi-turn agent scraping to get next user message, e.g. "gemini-3-flash-preview". |

### `GoogleCloudAiplatformV1EvaluationRunInferenceConfigSessionInput` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `map<string, string>` | Optional. Additional parameters for the session, like app_name, etc. For example, {"app_name": "my-app"}. |
| `sessionState` | `map<string, any>` | Optional. Session specific memory which stores key conversation points. |
| `userId` | string | Optional. The user id for the agent session. The ID can be up to 128 characters long. |

### `GoogleCloudAiplatformV1EvaluationRunMetric` fields

| Field | Type | Description |
|---|---|---|
| `computationBasedMetricSpec` | GoogleCloudAiplatformV1EvaluationRunMetricComputationBasedMetricSpec | Spec for a computation based metric. |
| `llmBasedMetricSpec` | GoogleCloudAiplatformV1EvaluationRunMetricLLMBasedMetricSpec | Spec for an LLM based metric. |
| `metric` | string | Required. The name of the metric. |
| `metricConfig` | GoogleCloudAiplatformV1Metric | The metric config. |
| `metricResourceName` | string | Optional. The resource name of the metric definition. |
| `predefinedMetricSpec` | GoogleCloudAiplatformV1EvaluationRunMetricPredefinedMetricSpec | Spec for a pre-defined metric. |
| `rubricBasedMetricSpec` | GoogleCloudAiplatformV1EvaluationRunMetricRubricBasedMetricSpec | Spec for rubric based metric. |

### `GoogleCloudAiplatformV1EvaluationRunMetricComputationBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `map<string, any>` | Optional. A map of parameters for the metric, e.g. {"rouge_type": "rougeL"}. |
| `type` | string enum | Required. The type of the computation based metric. Values: `COMPUTATION_BASED_METRIC_TYPE_UNSPECIFIED`, `EXACT_MATCH`, `BLEU`, `ROUGE`. |

### `GoogleCloudAiplatformV1EvaluationRunMetricLLMBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `additionalConfig` | `map<string, any>` | Optional. Optional additional configuration for the metric. |
| `judgeAutoraterConfig` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfigAutoraterConfig | Optional. Optional configuration for the judge LLM (Autorater). |
| `metricPromptTemplate` | string | Required. Template for the prompt sent to the judge model. |
| `predefinedRubricGenerationSpec` | GoogleCloudAiplatformV1EvaluationRunMetricPredefinedMetricSpec | Dynamically generate rubrics using a predefined spec. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1EvaluationRunMetricRubricGenerationSpec | Dynamically generate rubrics using this specification. |
| `rubricGroupKey` | string | Use a pre-defined group of rubrics associated with the input. Refers to a key in the rubric_groups map of EvaluationInstance. |
| `systemInstruction` | string | Optional. System instructions for the judge model. |

### `GoogleCloudAiplatformV1EvaluationRunMetricPredefinedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricSpecName` | string | Required. The name of a pre-defined metric, such as "instruction_following_v1" or "text_quality_v1". |
| `parameters` | `map<string, any>` | Optional. The parameters needed to run the pre-defined metric. |

### `GoogleCloudAiplatformV1EvaluationRunMetricRubricBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `inlineRubrics` | GoogleCloudAiplatformV1EvaluationRunMetricRubricBasedMetricSpecRepeatedRubrics | Use rubrics provided directly in the spec. |
| `judgeAutoraterConfig` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfigAutoraterConfig | Optional. Optional configuration for the judge LLM (Autorater). The definition of AutoraterConfig needs to be provided. |
| `metricPromptTemplate` | string | Optional. Template for the prompt used by the judge model to evaluate against rubrics. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1EvaluationRunMetricRubricGenerationSpec | Dynamically generate rubrics for evaluation using this specification. |
| `rubricGroupKey` | string | Use a pre-defined group of rubrics associated with the input content. This refers to a key in the `rubric_groups` map of `RubricEnhancedContents`. |

### `GoogleCloudAiplatformV1EvaluationRunMetricRubricBasedMetricSpecRepeatedRubrics` fields

| Field | Type | Description |
|---|---|---|
| `rubrics` | `array<GoogleCloudAiplatformV1Rubric>` | The list of rubrics. |

### `GoogleCloudAiplatformV1EvaluationRunMetricRubricGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricResourceName` | string | Optional. Resource name of the metric definition. |
| `modelConfig` | GoogleCloudAiplatformV1EvaluationRunEvaluationConfigAutoraterConfig | Optional. Configuration for the model used in rubric generation. Configs including sampling count and base model can be specified here. Flipping is not supported for rubric generation. |
| `promptTemplate` | string | Optional. Template for the prompt used to generate rubrics. The details should be updated based on the most-recent recipe requirements. |
| `rubricContentType` | string enum | Optional. The type of rubric content to be generated. Values: `RUBRIC_CONTENT_TYPE_UNSPECIFIED`, `PROPERTY`, `NL_QUESTION_ANSWER`, `PYTHON_CODE_ASSERTION`. |
| `rubricTypeOntology` | `array<string>` | Optional. An optional, pre-defined list of allowed types for generated rubrics. If this field is provided, it implies `include_rubric_type` should be true, and the generated rubric types should be chosen from this ontology. |

### `GoogleCloudAiplatformV1EvaluationSet` fields

| Field | Type | Description |
|---|---|---|
| `agentConfigs` | `map<string, GoogleCloudAiplatformV1AgentConfig>` | Optional. Static configurations for each agent associated with the items in this set. Key: `agent_id` (matches the `author` field in `events`). Value: The static configuration of the agent. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this item was created. |
| `displayName` | string | Required. The display name of the EvaluationSet. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Customer-managed encryption key spec for this EvaluationSet. If set, this EvaluationSet and its sub-resources will be secured by this key. |
| `evaluationItems` | `array<string>` | Required. The EvaluationItems that are part of this dataset. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your EvaluationSets. An EvaluationSet can have at most 64 labels. Label keys must be 1 to 63 characters (Unicode code points) long and must start with a lowercase letter. Label values can be empty and can be at most 63 characters long. Keys and values can each be at most 128 bytes when encoded in UTF-8, and can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. |
| `metadata` | any | Optional. Metadata for the EvaluationSet. |
| `name` | string | Identifier. The resource name of the EvaluationSet. Format: `projects/{project}/locations/{location}/evaluationSets/{evaluation_set}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this item was last updated. |

### `GoogleCloudAiplatformV1Event` fields

| Field | Type | Description |
|---|---|---|
| `artifact` | string | Required. The relative resource name of the Artifact in the Event. |
| `eventTime` | string (google-datetime) | Output only. Time the Event occurred. |
| `execution` | string | Output only. The relative resource name of the Execution in the Event. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to annotate Events. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Event (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `type` | string enum | Required. The type of the Event. Values: `TYPE_UNSPECIFIED`, `INPUT`, `OUTPUT`. |

### `GoogleCloudAiplatformV1EventActions` fields

| Field | Type | Description |
|---|---|---|
| `artifactDelta` | `map<string, integer (int32)>` | Optional. Indicates that the event is updating an artifact. key is the filename, value is the version. |
| `escalate` | boolean | Optional. The agent is escalating to a higher level agent. |
| `requestedAuthConfigs` | `map<string, any>` | Optional. Will only be set by a tool response indicating tool request euc. Struct key is the function call id since one function call response (from model) could correspond to multiple function calls. Struct value is the required auth config, which can be another struct. |
| `skipSummarization` | boolean | Optional. If true, it won't call model to summarize function response. Only used for function_response event. |
| `stateDelta` | `map<string, any>` | Optional. Indicates that the event is updating the state with the given delta. |
| `transferAgent` | string | Optional. If set, the event transfers to the specified agent. |

### `GoogleCloudAiplatformV1EventMetadata` fields

| Field | Type | Description |
|---|---|---|
| `branch` | string | Optional. The branch of the event. The format is like agent_1.agent_2.agent_3, where agent_1 is the parent of agent_2, and agent_2 is the parent of agent_3. Branch is used when multiple child agents shouldn't see their siblings' conversation history. |
| `customMetadata` | `map<string, any>` | The custom metadata of the LlmResponse. |
| `groundingMetadata` | GoogleCloudAiplatformV1GroundingMetadata | Optional. Metadata returned to client when grounding is enabled. |
| `inputTranscription` | GoogleCloudAiplatformV1Transcription | Optional. Audio transcription of user input. |
| `interrupted` | boolean | Optional. Flag indicating that LLM was interrupted when generating the content. Usually it's due to user interruption during a bidi streaming. |
| `longRunningToolIds` | `array<string>` | Optional. Set of ids of the long running function calls. Agent client will know from this field about which function call is long running. Only valid for function call event. |
| `outputTranscription` | GoogleCloudAiplatformV1Transcription | Optional. Audio transcription of model output. |
| `partial` | boolean | Optional. Indicates whether the text content is part of a unfinished text stream. Only used for streaming mode and when the content is plain text. |
| `turnComplete` | boolean | Optional. Indicates whether the response from the model is complete. Only used for streaming mode. |

### `GoogleCloudAiplatformV1ExactMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1ExactMatchInstance>` | Required. Repeated exact match instances. |
| `metricSpec` | GoogleCloudAiplatformV1ExactMatchSpec | Required. Spec for exact match metric. |

### `GoogleCloudAiplatformV1ExactMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1ExactMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Exact match score. |

### `GoogleCloudAiplatformV1ExactMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `exactMatchMetricValues` | `array<GoogleCloudAiplatformV1ExactMatchMetricValue>` | Output only. Exact match metric values. |

### `GoogleCloudAiplatformV1Examples` fields

| Field | Type | Description |
|---|---|---|
| `exampleGcsSource` | GoogleCloudAiplatformV1ExamplesExampleGcsSource | The Cloud Storage input instances. |
| `nearestNeighborSearchConfig` | any | The full configuration for the generated index, the semantics are the same as metadata and should match NearestNeighborSearchConfig (https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `neighborCount` | integer (int32) | The number of neighbors to return when querying for examples. |
| `presets` | GoogleCloudAiplatformV1Presets | Simplified preset configuration, which automatically sets configuration values based on the desired query speed-precision trade-off and modality. |

### `GoogleCloudAiplatformV1ExamplesExampleGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataFormat` | string enum | The format in which instances are given, if not specified, assume it's JSONL format. Currently only JSONL format is supported. Values: `DATA_FORMAT_UNSPECIFIED`, `JSONL`. |
| `gcsSource` | GoogleCloudAiplatformV1GcsSource | The Cloud Storage location for the input instances. |

### `GoogleCloudAiplatformV1ExamplesOverride` fields

| Field | Type | Description |
|---|---|---|
| `crowdingCount` | integer (int32) | The number of neighbors to return that have the same crowding tag. |
| `dataFormat` | string enum | The format of the data being provided with each call. Values: `DATA_FORMAT_UNSPECIFIED`, `INSTANCES`, `EMBEDDINGS`. |
| `neighborCount` | integer (int32) | The number of neighbors to return. |
| `restrictions` | `array<GoogleCloudAiplatformV1ExamplesRestrictionsNamespace>` | Restrict the resulting nearest neighbors to respect these constraints. |
| `returnEmbeddings` | boolean | If true, return the embeddings instead of neighbors. |

### `GoogleCloudAiplatformV1ExamplesRestrictionsNamespace` fields

| Field | Type | Description |
|---|---|---|
| `allow` | `array<string>` | The list of allowed tags. |
| `deny` | `array<string>` | The list of deny tags. |
| `namespaceName` | string | The namespace name. |

### `GoogleCloudAiplatformV1ExecutableCode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Required. The code to be executed. |
| `id` | string | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `language` | string enum | Required. Programming language of the `code`. Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`. |

### `GoogleCloudAiplatformV1ExecuteCodeRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1Chunk>` | Required. The inputs used for the stateless code execution. |

### `GoogleCloudAiplatformV1ExecuteCodeResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1Chunk>` | The outputs from the sandbox environment. |

### `GoogleCloudAiplatformV1ExecuteSandboxEnvironmentRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1Chunk>` | Required. The inputs to the sandbox environment. |

### `GoogleCloudAiplatformV1ExecuteSandboxEnvironmentResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1Chunk>` | The outputs from the sandbox environment. |

### `GoogleCloudAiplatformV1Execution` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Execution was created. |
| `description` | string | Description of the Execution |
| `displayName` | string | User provided display name of the Execution. May be up to 128 Unicode characters. |
| `etag` | string | An eTag used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Executions. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Execution (System labels are excluded). |
| `metadata` | `map<string, any>` | Properties of the Execution. Top level metadata keys' heading and trailing spaces will be trimmed. The size of this field should not exceed 200KB. |
| `name` | string | Output only. The resource name of the Execution. |
| `schemaTitle` | string | The title of the schema describing the metadata. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `schemaVersion` | string | The version of the schema in `schema_title` to use. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `state` | string enum | The state of this Execution. This is a property of the Execution, and does not imply or capture any ongoing process. This property is managed by clients (such as Vertex AI Pipelines) and the system does not prescribe or check the validity of state transitions. Values: `STATE_UNSPECIFIED`, `NEW`, `RUNNING`, `COMPLETE`, `FAILED`, `CACHED`, `CANCELLED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Execution was last updated. |

### `GoogleCloudAiplatformV1ExplainRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | If specified, this ExplainRequest will be served by the chosen DeployedModel, overriding Endpoint.traffic_split. |
| `explanationSpecOverride` | GoogleCloudAiplatformV1ExplanationSpecOverride | If specified, overrides the explanation_spec of the DeployedModel. Can be used for explaining prediction results with different configurations, such as: - Explaining top-5 predictions results as opposed to top-1; - Increasing path count or step count of the attribution methods to reduce approximate errors; - Using different baselines for explaining the prediction results. |
| `instances` | `array<any>` | Required. The instances that are the input to the explanation call. A DeployedModel may have an upper limit on the number of instances it supports per request, and when it is exceeded the explanation call errors in case of AutoML Models, or, in case of customer created Models, the behaviour is as documented by that Model. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `parameters` | any | The parameters that govern the prediction. The schema of the parameters may be specified via Endpoint's DeployedModels' Model's PredictSchemata's parameters_schema_uri. |

### `GoogleCloudAiplatformV1ExplainResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | ID of the Endpoint's DeployedModel that served this explanation. |
| `explanations` | `array<GoogleCloudAiplatformV1Explanation>` | The explanations of the Model's PredictResponse.predictions. It has the same number of elements as instances to be explained. |
| `predictions` | `array<any>` | The predictions that are the output of the predictions call. Same as PredictResponse.predictions. |

### `GoogleCloudAiplatformV1Explanation` fields

| Field | Type | Description |
|---|---|---|
| `attributions` | `array<GoogleCloudAiplatformV1Attribution>` | Output only. Feature attributions grouped by predicted outputs. For Models that predict only one output, such as regression Models that predict only one score, there is only one attibution that explains the predicted output. For Models that predict multiple outputs, such as multiclass Models that predict multiple classes, each element explains one specific item. Attribution.output_index can be used to identify which output this attribution is explaining. By default, we provide Shapley values for the predicted class. However, you can configure the explanation request to generate Shapley values for any other classes too. For example, if a model predicts a probability of `0.4` for approving a loan application, the model's decision is to reject the application since `p(reject) = 0.6 > p(approve) = 0.4`, and the default Shapley values would be computed for rejection decision and not approval, even though the latter might be the positive class. If users set ExplanationParameters.top_k, the attributions are sorted by instance_output_value in descending order. If ExplanationParameters.output_indices is specified, the attributions are stored by Attribution.output_index in the same order as they appear in the output_indices. |
| `neighbors` | `array<GoogleCloudAiplatformV1Neighbor>` | Output only. List of the nearest neighbors for example-based explanations. For models deployed with the examples explanations feature enabled, the attributions field is empty and instead the neighbors field is populated. |

### `GoogleCloudAiplatformV1ExplanationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `featureAttributionsSchemaUri` | string | Points to a YAML file stored on Google Cloud Storage describing the format of the feature attributions. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML tabular Models always have this field populated by Vertex AI. Note: The URI given on output may be different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `inputs` | `map<string, GoogleCloudAiplatformV1ExplanationMetadataInputMetadata>` | Required. Map from feature names to feature input metadata. Keys are the name of the features. Values are the specification of the feature. An empty InputMetadata is valid. It describes a text feature which has the name specified as the key in ExplanationMetadata.inputs. The baseline of the empty feature is chosen by Vertex AI. For Vertex AI-provided Tensorflow images, the key can be any friendly name of the feature. Once specified, featureAttributions are keyed by this key (if not grouped with another feature). For custom images, the key must match with the key in instance. |
| `latentSpaceSource` | string | Name of the source to generate embeddings for example based explanations. |
| `outputs` | `map<string, GoogleCloudAiplatformV1ExplanationMetadataOutputMetadata>` | Required. Map from output names to output metadata. For Vertex AI-provided Tensorflow images, keys can be any user defined string that consists of any UTF-8 characters. For custom images, keys are the name of the output field in the prediction to be explained. Currently only one key is allowed. |

### `GoogleCloudAiplatformV1ExplanationMetadataInputMetadata` fields

| Field | Type | Description |
|---|---|---|
| `denseShapeTensorName` | string | Specifies the shape of the values of the input if the input is a sparse representation. Refer to Tensorflow documentation for more details: https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor. |
| `encodedBaselines` | `array<any>` | A list of baselines for the encoded tensor. The shape of each baseline should match the shape of the encoded tensor. If a scalar is provided, Vertex AI broadcasts to the same shape as the encoded tensor. |
| `encodedTensorName` | string | Encoded tensor is a transformation of the input tensor. Must be provided if choosing Integrated Gradients attribution or XRAI attribution and the input tensor is not differentiable. An encoded tensor is generated if the input tensor is encoded by a lookup table. |
| `encoding` | string enum | Defines how the feature is encoded into the input tensor. Defaults to IDENTITY. Values: `ENCODING_UNSPECIFIED`, `IDENTITY`, `BAG_OF_FEATURES`, `BAG_OF_FEATURES_SPARSE`, `INDICATOR`, `COMBINED_EMBEDDING`, `CONCAT_EMBEDDING`. |
| `featureValueDomain` | GoogleCloudAiplatformV1ExplanationMetadataInputMetadataFeatureValueDomain | The domain details of the input feature value. Like min/max, original mean or standard deviation if normalized. |
| `groupName` | string | Name of the group that the input belongs to. Features with the same group name will be treated as one feature when computing attributions. Features grouped together can have different shapes in value. If provided, there will be one single attribution generated in Attribution.feature_attributions, keyed by the group name. |
| `indexFeatureMapping` | `array<string>` | A list of feature names for each index in the input tensor. Required when the input InputMetadata.encoding is BAG_OF_FEATURES, BAG_OF_FEATURES_SPARSE, INDICATOR. |
| `indicesTensorName` | string | Specifies the index of the values of the input tensor. Required when the input tensor is a sparse representation. Refer to Tensorflow documentation for more details: https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor. |
| `inputBaselines` | `array<any>` | Baseline inputs for this feature. If no baseline is specified, Vertex AI chooses the baseline for this feature. If multiple baselines are specified, Vertex AI returns the average attributions across them in Attribution.feature_attributions. For Vertex AI-provided Tensorflow images (both 1.x and 2.x), the shape of each baseline must match the shape of the input tensor. If a scalar is provided, we broadcast to the same shape as the input tensor. For custom images, the element of the baselines must be in the same format as the feature's input in the instance\[\]. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `inputTensorName` | string | Name of the input tensor for this feature. Required and is only applicable to Vertex AI-provided images for Tensorflow. |
| `modality` | string | Modality of the feature. Valid values are: numeric, image. Defaults to numeric. |
| `visualization` | GoogleCloudAiplatformV1ExplanationMetadataInputMetadataVisualization | Visualization configurations for image explanation. |

### `GoogleCloudAiplatformV1ExplanationMetadataInputMetadataFeatureValueDomain` fields

| Field | Type | Description |
|---|---|---|
| `maxValue` | number (float) | The maximum permissible value for this feature. |
| `minValue` | number (float) | The minimum permissible value for this feature. |
| `originalMean` | number (float) | If this input feature has been normalized to a mean value of 0, the original_mean specifies the mean value of the domain prior to normalization. |
| `originalStddev` | number (float) | If this input feature has been normalized to a standard deviation of 1.0, the original_stddev specifies the standard deviation of the domain prior to normalization. |

### `GoogleCloudAiplatformV1ExplanationMetadataInputMetadataVisualization` fields

| Field | Type | Description |
|---|---|---|
| `clipPercentLowerbound` | number (float) | Excludes attributions below the specified percentile, from the highlighted areas. Defaults to 62. |
| `clipPercentUpperbound` | number (float) | Excludes attributions above the specified percentile from the highlighted areas. Using the clip_percent_upperbound and clip_percent_lowerbound together can be useful for filtering out noise and making it easier to see areas of strong attribution. Defaults to 99.9. |
| `colorMap` | string enum | The color scheme used for the highlighted areas. Defaults to PINK_GREEN for Integrated Gradients attribution, which shows positive attributions in green and negative in pink. Defaults to VIRIDIS for XRAI attribution, which highlights the most influential regions in yellow and the least influential in blue. Values: `COLOR_MAP_UNSPECIFIED`, `PINK_GREEN`, `VIRIDIS`, `RED`, `GREEN`, `RED_GREEN`, `PINK_WHITE_GREEN`. |
| `overlayType` | string enum | How the original image is displayed in the visualization. Adjusting the overlay can help increase visual clarity if the original image makes it difficult to view the visualization. Defaults to NONE. Values: `OVERLAY_TYPE_UNSPECIFIED`, `NONE`, `ORIGINAL`, `GRAYSCALE`, `MASK_BLACK`. |
| `polarity` | string enum | Whether to only highlight pixels with positive contributions, negative or both. Defaults to POSITIVE. Values: `POLARITY_UNSPECIFIED`, `POSITIVE`, `NEGATIVE`, `BOTH`. |
| `type` | string enum | Type of the image visualization. Only applicable to Integrated Gradients attribution. OUTLINES shows regions of attribution, while PIXELS shows per-pixel attribution. Defaults to OUTLINES. Values: `TYPE_UNSPECIFIED`, `PIXELS`, `OUTLINES`. |

### `GoogleCloudAiplatformV1ExplanationMetadataOutputMetadata` fields

| Field | Type | Description |
|---|---|---|
| `displayNameMappingKey` | string | Specify a field name in the prediction to look for the display name. Use this if the prediction contains the display names for the outputs. The display names in the prediction must have the same shape of the outputs, so that it can be located by Attribution.output_index for a specific output. |
| `indexDisplayNameMapping` | any | Static mapping between the index and display name. Use this if the outputs are a deterministic n-dimensional array, e.g. a list of scores of all the classes in a pre-defined order for a multi-classification Model. It's not feasible if the outputs are non-deterministic, e.g. the Model produces top-k classes or sort the outputs by their values. The shape of the value must be an n-dimensional array of strings. The number of dimensions must match that of the outputs to be explained. The Attribution.output_display_name is populated by locating in the mapping with Attribution.output_index. |
| `outputTensorName` | string | Name of the output tensor. Required and is only applicable to Vertex AI provided images for Tensorflow. |

### `GoogleCloudAiplatformV1ExplanationMetadataOverride` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `map<string, GoogleCloudAiplatformV1ExplanationMetadataOverrideInputMetadataOverride>` | Required. Overrides the input metadata of the features. The key is the name of the feature to be overridden. The keys specified here must exist in the input metadata to be overridden. If a feature is not specified here, the corresponding feature's input metadata is not overridden. |

### `GoogleCloudAiplatformV1ExplanationMetadataOverrideInputMetadataOverride` fields

| Field | Type | Description |
|---|---|---|
| `inputBaselines` | `array<any>` | Baseline inputs for this feature. This overrides the `input_baseline` field of the ExplanationMetadata.InputMetadata object of the corresponding feature's input metadata. If it's not specified, the original baselines are not overridden. |

### `GoogleCloudAiplatformV1ExplanationParameters` fields

| Field | Type | Description |
|---|---|---|
| `examples` | GoogleCloudAiplatformV1Examples | Example-based explanations that returns the nearest neighbors from the provided dataset. |
| `integratedGradientsAttribution` | GoogleCloudAiplatformV1IntegratedGradientsAttribution | An attribution method that computes Aumann-Shapley values taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365 |
| `outputIndices` | `array<any>` | If populated, only returns attributions that have output_index contained in output_indices. It must be an ndarray of integers, with the same shape of the output it's explaining. If not populated, returns attributions for top_k indices of outputs. If neither top_k nor output_indices is populated, returns the argmax index of the outputs. Only applicable to Models that predict multiple outputs (e,g, multi-class Models that predict multiple classes). |
| `sampledShapleyAttribution` | GoogleCloudAiplatformV1SampledShapleyAttribution | An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features. Refer to this paper for model details: https://arxiv.org/abs/1306.4265. |
| `topK` | integer (int32) | If populated, returns attributions for top K indices of outputs (defaults to 1). Only applies to Models that predicts more than one outputs (e,g, multi-class Models). When set to -1, returns explanations for all outputs. |
| `xraiAttribution` | GoogleCloudAiplatformV1XraiAttribution | An attribution method that redistributes Integrated Gradients attribution to segmented regions, taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 XRAI currently performs better on natural images, like a picture of a house or an animal. If the images are taken in artificial environments, like a lab or manufacturing line, or from diagnostic equipment, like x-rays or quality-control cameras, use Integrated Gradients instead. |

### `GoogleCloudAiplatformV1ExplanationSpec` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | GoogleCloudAiplatformV1ExplanationMetadata | Optional. Metadata describing the Model's input and output for explanation. |
| `parameters` | GoogleCloudAiplatformV1ExplanationParameters | Required. Parameters that configure explaining of the Model's predictions. |

### `GoogleCloudAiplatformV1ExplanationSpecOverride` fields

| Field | Type | Description |
|---|---|---|
| `examplesOverride` | GoogleCloudAiplatformV1ExamplesOverride | The example-based explanations parameter overrides. |
| `metadata` | GoogleCloudAiplatformV1ExplanationMetadataOverride | The metadata to be overridden. If not specified, no metadata is overridden. |
| `parameters` | GoogleCloudAiplatformV1ExplanationParameters | The parameters to be overridden. Note that the attribution method cannot be changed. If not specified, no parameter is overridden. |

### `GoogleCloudAiplatformV1ExportDataConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSchemaUri` | string | The Cloud Storage URI that points to a YAML file describing the annotation schema. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). The schema files that can be used here are found in gs://google-cloud-aiplatform/schema/dataset/annotation/, note that the chosen schema must be consistent with metadata of the Dataset specified by ExportDataRequest.name. Only used for custom training data export use cases. Only applicable to Datasets that have DataItems and Annotations. Only Annotations that both match this schema and belong to DataItems not ignored by the split method are used in respectively training, validation or test role, depending on the role of the DataItem they are on. When used in conjunction with annotations_filter, the Annotations used for training are filtered by both annotations_filter and annotation_schema_uri. |
| `annotationsFilter` | string | An expression for filtering what part of the Dataset is to be exported. Only Annotations that match this filter will be exported. The filter syntax is the same as in ListAnnotations. |
| `exportUse` | string enum | Indicates the usage of the exported files. Values: `EXPORT_USE_UNSPECIFIED`, `CUSTOM_CODE_TRAINING`. |
| `filterSplit` | GoogleCloudAiplatformV1ExportFilterSplit | Split based on the provided filters for each set. |
| `fractionSplit` | GoogleCloudAiplatformV1ExportFractionSplit | Split based on fractions defining the size of each set. |
| `gcsDestination` | GoogleCloudAiplatformV1GcsDestination | The Google Cloud Storage location where the output is to be written to. In the given directory a new directory will be created with name: `export-data--` where timestamp is in YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 format. All export output will be written into that directory. Inside that directory, annotations with the same schema will be grouped into sub directories which are named with the corresponding annotations' schema title. Inside these sub directories, a schema.yaml will be created to describe the output format. |
| `savedQueryId` | string | The ID of a SavedQuery (annotation set) under the Dataset specified by ExportDataRequest.name used for filtering Annotations for training. Only used for custom training data export use cases. Only applicable to Datasets that have SavedQueries. Only Annotations that are associated with this SavedQuery are used in respectively training. When used in conjunction with annotations_filter, the Annotations used for training are filtered by both saved_query_id and annotations_filter. Only one of saved_query_id and annotation_schema_uri should be specified as both of them represent the same thing: problem type. |

### `GoogleCloudAiplatformV1ExportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `gcsOutputDirectory` | string | A Google Cloud Storage directory which path ends with '/'. The exported data is stored in the directory. |
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1ExportDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `exportConfig` | GoogleCloudAiplatformV1ExportDataConfig | Required. The desired output location. |

### `GoogleCloudAiplatformV1ExportDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataStats` | GoogleCloudAiplatformV1ModelDataStats | Only present for custom code training export use case. Records data stats, i.e., train/validation/test item/annotation counts calculated during the export operation. |
| `exportedFiles` | `array<string>` | All of the files that are exported in this export operation. For custom code training export, only three (training, validation and test) Cloud Storage paths in wildcard format are populated (for example, gs://.../training-\*). |

### `GoogleCloudAiplatformV1ExportFeatureValuesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Featurestore export Feature values. |

### `GoogleCloudAiplatformV1ExportFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `destination` | GoogleCloudAiplatformV1FeatureValueDestination | Required. Specifies destination location and format. |
| `featureSelector` | GoogleCloudAiplatformV1FeatureSelector | Required. Selects Features to export values of. |
| `fullExport` | GoogleCloudAiplatformV1ExportFeatureValuesRequestFullExport | Exports all historical values of all entities of the EntityType within a time range |
| `settings` | `array<GoogleCloudAiplatformV1DestinationFeatureSetting>` | Per-Feature export settings. |
| `snapshotExport` | GoogleCloudAiplatformV1ExportFeatureValuesRequestSnapshotExport | Exports the latest Feature values of all entities of the EntityType within a time range. |

### `GoogleCloudAiplatformV1ExportFeatureValuesRequestFullExport` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Exports Feature values as of this timestamp. If not set, retrieve values as of now. Timestamp, if present, must not have higher than millisecond precision. |
| `startTime` | string (google-datetime) | Excludes Feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in Feature Store. Timestamp, if present, must not have higher than millisecond precision. |

### `GoogleCloudAiplatformV1ExportFeatureValuesRequestSnapshotExport` fields

| Field | Type | Description |
|---|---|---|
| `snapshotTime` | string (google-datetime) | Exports Feature values as of this timestamp. If not set, retrieve values as of now. Timestamp, if present, must not have higher than millisecond precision. |
| `startTime` | string (google-datetime) | Excludes Feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in Feature Store. Timestamp, if present, must not have higher than millisecond precision. |

### `GoogleCloudAiplatformV1ExportFilterSplit` fields

| Field | Type | Description |
|---|---|---|
| `testFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to test the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |
| `trainingFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to train the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |
| `validationFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to validate the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |

### `GoogleCloudAiplatformV1ExportFractionSplit` fields

| Field | Type | Description |
|---|---|---|
| `testFraction` | number (double) | The fraction of the input data that is to be used to evaluate the Model. |
| `trainingFraction` | number (double) | The fraction of the input data that is to be used to train the Model. |
| `validationFraction` | number (double) | The fraction of the input data that is to be used to validate the Model. |

### `GoogleCloudAiplatformV1ExportModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The common part of the operation metadata. |
| `outputInfo` | GoogleCloudAiplatformV1ExportModelOperationMetadataOutputInfo | Output only. Information further describing the output of this Model export. |

### `GoogleCloudAiplatformV1ExportModelOperationMetadataOutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `artifactOutputUri` | string | Output only. If the Model artifact is being exported to Google Cloud Storage this is the full path of the directory created, into which the Model files are being written to. |
| `imageOutputUri` | string | Output only. If the Model image is being exported to Google Container Registry or Artifact Registry this is the full path of the image created. |

### `GoogleCloudAiplatformV1ExportModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudAiplatformV1ExportModelRequestOutputConfig | Required. The desired output location and configuration. |

### `GoogleCloudAiplatformV1ExportModelRequestOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `artifactDestination` | GoogleCloudAiplatformV1GcsDestination | The Cloud Storage location where the Model artifact is to be written to. Under the directory given as the destination a new one with name "`model-export--`", where timestamp is in YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 format, will be created. Inside, the Model and any of its supporting files will be written. This field should only be set when the `exportableContent` field of the \[Model.supported_export_formats\] object contains `ARTIFACT`. |
| `exportFormatId` | string | The ID of the format in which the Model must be exported. Each Model lists the export formats it supports. If no value is provided here, then the first from the list of the Model's supported formats is used by default. |
| `imageDestination` | GoogleCloudAiplatformV1ContainerRegistryDestination | The Google Container Registry or Artifact Registry uri where the Model container image will be copied to. This field should only be set when the `exportableContent` field of the \[Model.supported_export_formats\] object contains `IMAGE`. |

### `GoogleCloudAiplatformV1ExportTensorboardTimeSeriesDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Exports the TensorboardTimeSeries' data that match the filter expression. |
| `orderBy` | string | Field to use to sort the TensorboardTimeSeries' data. By default, TensorboardTimeSeries' data is returned in a pseudo random order. |
| `pageSize` | integer (int32) | The maximum number of data points to return per page. The default page_size is 1000. Values must be between 1 and 10000. Values above 10000 are coerced to 10000. |
| `pageToken` | string | A page token, received from a previous ExportTensorboardTimeSeriesData call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ExportTensorboardTimeSeriesData must match the call that provided the page token. |

### `GoogleCloudAiplatformV1ExportTensorboardTimeSeriesDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `timeSeriesDataPoints` | `array<GoogleCloudAiplatformV1TimeSeriesDataPoint>` | The returned time series data points. |

### `GoogleCloudAiplatformV1ExternalApi` fields

| Field | Type | Description |
|---|---|---|
| `apiAuth` | GoogleCloudAiplatformV1ApiAuth | The authentication config to access the API. Deprecated. Please use auth_config instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `authConfig` (`auth_config` in the description). |
| `apiSpec` | string enum | The API spec that the external API implements. Values: `API_SPEC_UNSPECIFIED`, `SIMPLE_SEARCH`, `ELASTIC_SEARCH`. |
| `authConfig` | GoogleCloudAiplatformV1AuthConfig | The authentication config to access the API. |
| `elasticSearchParams` | GoogleCloudAiplatformV1ExternalApiElasticSearchParams | Parameters for the elastic search API. |
| `endpoint` | string | The endpoint of the external API. The system will call the API at this endpoint to retrieve the data for grounding. Example: https://acme.com:443/search |
| `simpleSearchParams` | GoogleCloudAiplatformV1ExternalApiSimpleSearchParams | Parameters for the simple search API. |

### `GoogleCloudAiplatformV1ExternalApiElasticSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `index` | string | The ElasticSearch index to use. |
| `numHits` | integer (int32) | Optional. Number of hits (chunks) to request. When specified, it is passed to Elasticsearch as the `num_hits` param. |
| `searchTemplate` | string | The ElasticSearch search template to use. |

### `GoogleCloudAiplatformV1Fact` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | GoogleCloudAiplatformV1RagChunk | If present, chunk properties. |
| `query` | string | Query that is used to retrieve this fact. |
| `score` | number (double) | If present, according to the underlying Vector DB and the selected metric type, the score can be either the distance or the similarity between the query and the fact and its range depends on the metric type. For example, if the metric type is COSINE_DISTANCE, it represents the distance between the query and the fact. The larger the distance, the less relevant the fact is to the query. The range is \[0, 2\], while 0 means the most relevant and 2 means the least relevant. |
| `summary` | string | If present, the summary/snippet of the fact. |
| `title` | string | If present, it refers to the title of this fact. |
| `uri` | string | If present, this uri links to the source of the fact. |
| `vectorDistance` | number (double) | If present, the distance between the query vector and this fact vector. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1FasterDeploymentConfig` fields

| Field | Type | Description |
|---|---|---|
| `fastTryoutEnabled` | boolean | If true, enable fast tryout feature for this deployed model. |

### `GoogleCloudAiplatformV1Feature` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Only applicable for Vertex AI Feature Store (Legacy). Timestamp when this EntityType was created. |
| `description` | string | Description of the Feature. |
| `disableMonitoring` | boolean | Optional. Only applicable for Vertex AI Feature Store (Legacy). If not set, use the monitoring_config defined for the EntityType this Feature belongs to. Only Features with type (Feature.ValueType) BOOL, STRING, DOUBLE or INT64 can enable monitoring. If set to true, all types of data monitoring are disabled despite the config on EntityType. |
| `etag` | string | Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Features. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one Feature (System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `monitoringStatsAnomalies` | `array<GoogleCloudAiplatformV1FeatureMonitoringStatsAnomaly>` | Output only. Only applicable for Vertex AI Feature Store (Legacy). The list of historical stats and anomalies with specified objectives. |
| `name` | string | Immutable. Name of the Feature. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` The last part feature is assigned by the client. The feature can be up to 64 characters long and can consist only of ASCII Latin letters A-Z and a-z, underscore(\_), and ASCII digits 0-9 starting with a letter. The value will be unique given an entity type. |
| `pointOfContact` | string | Entity responsible for maintaining this feature. Can be comma separated list of email addresses or URIs. |
| `updateTime` | string (google-datetime) | Output only. Only applicable for Vertex AI Feature Store (Legacy). Timestamp when this EntityType was most recently updated. |
| `valueType` | string enum | Immutable. Only applicable for Vertex AI Feature Store (Legacy). Type of Feature value. Values: `VALUE_TYPE_UNSPECIFIED`, `BOOL`, `BOOL_ARRAY`, `DOUBLE`, `DOUBLE_ARRAY`, `INT64`, `INT64_ARRAY`, `STRING`, `STRING_ARRAY`, `BYTES`, `STRUCT`. |
| `versionColumnName` | string | Only applicable for Vertex AI Feature Store. The name of the BigQuery Table/View column hosting data for this version. If no value is provided, will use feature_id. |

### `GoogleCloudAiplatformV1FeatureGroup` fields

| Field | Type | Description |
|---|---|---|
| `bigQuery` | GoogleCloudAiplatformV1FeatureGroupBigQuery | Indicates that features for this group come from BigQuery Table/View. By default treats the source as a sparse time series source. The BigQuery source table or view must have at least one entity ID column and a column named `feature_timestamp`. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureGroup was created. |
| `description` | string | Optional. Description of the FeatureGroup. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureGroup. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureGroup(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureGroup. Format: `projects/{project}/locations/{location}/featureGroups/{featureGroup}` |
| `serviceAccountEmail` | string | Output only. A Service Account unique to this FeatureGroup. The role bigquery.dataViewer should be granted to this service account to allow Vertex AI Feature Store to access source data while running jobs under this FeatureGroup. |
| `serviceAgentType` | string enum | Optional. Service agent type used during jobs under a FeatureGroup. By default, the Vertex AI Service Agent is used. When using an IAM Policy to isolate this FeatureGroup within a project, a separate service account should be provisioned by setting this field to `SERVICE_AGENT_TYPE_FEATURE_GROUP`. This will generate a separate service account to access the BigQuery source table. Values: `SERVICE_AGENT_TYPE_UNSPECIFIED`, `SERVICE_AGENT_TYPE_PROJECT`, `SERVICE_AGENT_TYPE_FEATURE_GROUP`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this FeatureGroup was last updated. |

### `GoogleCloudAiplatformV1FeatureGroupBigQuery` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudAiplatformV1BigQuerySource | Required. Immutable. The BigQuery source URI that points to either a BigQuery Table or View. |
| `dense` | boolean | Optional. If set, all feature values will be fetched from a single row per unique entityId including nulls. If not set, will collapse all rows for each unique entityId into a singe row with any non-null values if present, if no non-null values are present will sync null. ex: If source has schema `(entity_id, feature_timestamp, f0, f1)` and the following rows: `(e1, 2020-01-01T10:00:00.123Z, 10, 15)` `(e1, 2020-02-01T10:00:00.123Z, 20, null)` If dense is set, `(e1, 20, null)` is synced to online stores. If dense is not set, `(e1, 20, 15)` is synced to online stores. |
| `entityIdColumns` | `array<string>` | Optional. Columns to construct entity_id / row keys. If not provided defaults to `entity_id`. |
| `staticDataSource` | boolean | Optional. Set if the data source is not a time-series. |
| `timeSeries` | GoogleCloudAiplatformV1FeatureGroupBigQueryTimeSeries | Optional. If the source is a time-series source, this can be set to control how downstream sources (ex: FeatureView ) will treat time-series sources. If not set, will treat the source as a time-series source with `feature_timestamp` as timestamp column and no scan boundary. |

### `GoogleCloudAiplatformV1FeatureGroupBigQueryTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `timestampColumn` | string | Optional. Column hosting timestamp values for a time-series source. Will be used to determine the latest `feature_values` for each entity. Optional. If not provided, column named `feature_timestamp` of type `TIMESTAMP` will be used. |

### `GoogleCloudAiplatformV1FeatureMonitoringStatsAnomaly` fields

| Field | Type | Description |
|---|---|---|
| `featureStatsAnomaly` | GoogleCloudAiplatformV1FeatureStatsAnomaly | Output only. The stats and anomalies generated at specific timestamp. |
| `objective` | string enum | Output only. The objective for each stats. Values: `OBJECTIVE_UNSPECIFIED`, `IMPORT_FEATURE_ANALYSIS`, `SNAPSHOT_ANALYSIS`. |

### `GoogleCloudAiplatformV1FeatureNoiseSigma` fields

| Field | Type | Description |
|---|---|---|
| `noiseSigma` | `array<GoogleCloudAiplatformV1FeatureNoiseSigmaNoiseSigmaForFeature>` | Noise sigma per feature. No noise is added to features that are not set. |

### `GoogleCloudAiplatformV1FeatureNoiseSigmaNoiseSigmaForFeature` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the input feature for which noise sigma is provided. The features are defined in explanation metadata inputs. |
| `sigma` | number (float) | This represents the standard deviation of the Gaussian kernel that will be used to add noise to the feature prior to computing gradients. Similar to noise_sigma but represents the noise added to the current feature. Defaults to 0.1. |

### `GoogleCloudAiplatformV1FeatureOnlineStore` fields

| Field | Type | Description |
|---|---|---|
| `bigtable` | GoogleCloudAiplatformV1FeatureOnlineStoreBigtable | Contains settings for the Cloud Bigtable instance that will be created to serve featureValues for all FeatureViews under this FeatureOnlineStore. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureOnlineStore was created. |
| `dedicatedServingEndpoint` | GoogleCloudAiplatformV1FeatureOnlineStoreDedicatedServingEndpoint | Optional. The dedicated serving endpoint for this FeatureOnlineStore, which is different from common Vertex service endpoint. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Customer-managed encryption key spec for data storage. If set, online store will be secured by this key. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureOnlineStore. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureOnlineStore(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureOnlineStore. Format: `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}` |
| `optimized` | GoogleCloudAiplatformV1FeatureOnlineStoreOptimized | Contains settings for the Optimized store that will be created to serve featureValues for all FeatureViews under this FeatureOnlineStore. When choose Optimized storage type, need to set PrivateServiceConnectConfig.enable_private_service_connect to use private endpoint. Otherwise will use public endpoint by default. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. State of the featureOnlineStore. Values: `STATE_UNSPECIFIED`, `STABLE`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this FeatureOnlineStore was last updated. |

### `GoogleCloudAiplatformV1FeatureOnlineStoreBigtable` fields

| Field | Type | Description |
|---|---|---|
| `autoScaling` | GoogleCloudAiplatformV1FeatureOnlineStoreBigtableAutoScaling | Required. Autoscaling config applied to Bigtable Instance. |
| `bigtableMetadata` | GoogleCloudAiplatformV1FeatureOnlineStoreBigtableBigtableMetadata | Output only. Metadata of the Bigtable instance. Output only. |
| `enableDirectBigtableAccess` | boolean | Optional. It true, enable direct access to the Bigtable instance. |
| `zone` | string | Optional. The zone where the underlying Bigtable cluster for the primary Bigtable instance will be provisioned. Only the zone must be provided. For example, only "us-central1-a" should be provided. |

### `GoogleCloudAiplatformV1FeatureOnlineStoreBigtableAutoScaling` fields

| Field | Type | Description |
|---|---|---|
| `cpuUtilizationTarget` | integer (int32) | Optional. A percentage of the cluster's CPU capacity. Can be from 10% to 80%. When a cluster's CPU utilization exceeds the target that you have set, Bigtable immediately adds nodes to the cluster. When CPU utilization is substantially lower than the target, Bigtable removes nodes. If not set will default to 50%. |
| `maxNodeCount` | integer (int32) | Required. The maximum number of nodes to scale up to. Must be greater than or equal to min_node_count, and less than or equal to 10 times of 'min_node_count'. |
| `minNodeCount` | integer (int32) | Required. The minimum number of nodes to scale down to. Must be greater than or equal to 1. |

### `GoogleCloudAiplatformV1FeatureOnlineStoreBigtableBigtableMetadata` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string | The Cloud Bigtable instance id. |
| `tableId` | string | The Cloud Bigtable table id. |
| `tenantProjectId` | string | Tenant project ID. |

### `GoogleCloudAiplatformV1FeatureOnlineStoreDedicatedServingEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1PrivateServiceConnectConfig | Optional. Private service connect config. The private service connection is available only for Optimized storage type, not for embedding management now. If PrivateServiceConnectConfig.enable_private_service_connect set to true, customers will use private service connection to send request. Otherwise, the connection will set to public endpoint. |
| `publicEndpointDomainName` | string | Output only. This field will be populated with the domain name to use for this FeatureOnlineStore |
| `serviceAttachment` | string | Output only. The name of the service attachment resource. Populated if private service connect is enabled and after FeatureViewSync is created. |

### `GoogleCloudAiplatformV1FeatureSelector` fields

| Field | Type | Description |
|---|---|---|
| `idMatcher` | GoogleCloudAiplatformV1IdMatcher | Required. Matches Features based on ID. |

### `GoogleCloudAiplatformV1FeatureStatsAnomaly` fields

| Field | Type | Description |
|---|---|---|
| `anomalyDetectionThreshold` | number (double) | This is the threshold used when detecting anomalies. The threshold can be changed by user, so this one might be different from ThresholdConfig.value. |
| `anomalyUri` | string | Path of the anomaly file for current feature values in Cloud Storage bucket. Format: gs:////anomalies. Example: gs://monitoring_bucket/feature_name/anomalies. Stats are stored as binary format with Protobuf message Anoamlies are stored as binary format with Protobuf message tensorflow.metadata.v0.AnomalyInfo (https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto). |
| `distributionDeviation` | number (double) | Deviation from the current stats to baseline stats. 1. For categorical feature, the distribution distance is calculated by L-inifinity norm. 2. For numerical feature, the distribution distance is calculated by Jensen–Shannon divergence. |
| `endTime` | string (google-datetime) | The end timestamp of window where stats were generated. For objectives where time window doesn't make sense (e.g. Featurestore Snapshot Monitoring), end_time indicates the timestamp of the data used to generate stats (e.g. timestamp we take snapshots for feature values). |
| `score` | number (double) | Feature importance score, only populated when cross-feature monitoring is enabled. For now only used to represent feature attribution score within range \[0, 1\] for ModelDeploymentMonitoringObjectiveType.FEATURE_ATTRIBUTION_SKEW and ModelDeploymentMonitoringObjectiveType.FEATURE_ATTRIBUTION_DRIFT. |
| `startTime` | string (google-datetime) | The start timestamp of window where stats were generated. For objectives where time window doesn't make sense (e.g. Featurestore Snapshot Monitoring), start_time is only used to indicate the monitoring intervals, so it always equals to (end_time - monitoring_interval). |
| `statsUri` | string | Path of the stats file for current feature values in Cloud Storage bucket. Format: gs:////stats. Example: gs://monitoring_bucket/feature_name/stats. Stats are stored as binary format with Protobuf message tensorflow.metadata.v0.FeatureNameStatistics (https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/statistics.proto). |

### `GoogleCloudAiplatformV1FeatureValue` fields

| Field | Type | Description |
|---|---|---|
| `boolArrayValue` | GoogleCloudAiplatformV1BoolArray | A list of bool type feature value. |
| `boolValue` | boolean | Bool type feature value. |
| `bytesValue` | string (byte) | Bytes feature value. |
| `doubleArrayValue` | GoogleCloudAiplatformV1DoubleArray | A list of double type feature value. |
| `doubleValue` | number (double) | Double type feature value. |
| `int64ArrayValue` | GoogleCloudAiplatformV1Int64Array | A list of int64 type feature value. |
| `int64Value` | string (int64) | Int64 feature value. |
| `metadata` | GoogleCloudAiplatformV1FeatureValueMetadata | Metadata of feature value. |
| `stringArrayValue` | GoogleCloudAiplatformV1StringArray | A list of string type feature value. |
| `stringValue` | string | String feature value. |
| `structValue` | GoogleCloudAiplatformV1StructValue | A struct type feature value. |

### `GoogleCloudAiplatformV1FeatureValueDestination` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1BigQueryDestination | Output in BigQuery format. BigQueryDestination.output_uri in FeatureValueDestination.bigquery_destination must refer to a table. |
| `csvDestination` | GoogleCloudAiplatformV1CsvDestination | Output in CSV format. Array Feature value types are not allowed in CSV format. |
| `tfrecordDestination` | GoogleCloudAiplatformV1TFRecordDestination | Output in TFRecord format. Below are the mapping from Feature value type in Featurestore to Feature value type in TFRecord: Value type in Featurestore \| Value type in TFRecord DOUBLE, DOUBLE_ARRAY \| FLOAT_LIST INT64, INT64_ARRAY \| INT64_LIST STRING, STRING_ARRAY, BYTES \| BYTES_LIST true -> byte_string("true"), false -> byte_string("false") BOOL, BOOL_ARRAY (true, false) \| BYTES_LIST |

### `GoogleCloudAiplatformV1FeatureValueList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GoogleCloudAiplatformV1FeatureValue>` | A list of feature values. All of them should be the same data type. |

### `GoogleCloudAiplatformV1FeatureValueMetadata` fields

| Field | Type | Description |
|---|---|---|
| `generateTime` | string (google-datetime) | Feature generation timestamp. Typically, it is provided by user at feature ingestion time. If not, feature store will use the system timestamp when the data is ingested into feature store. Legacy Feature Store: For streaming ingestion, the time, aligned by days, must be no older than five years (1825 days) and no later than one year (366 days) in the future. |

### `GoogleCloudAiplatformV1FeatureView` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudAiplatformV1FeatureViewBigQuerySource | Optional. Configures how data is supposed to be extracted from a BigQuery source to be loaded onto the FeatureOnlineStore. |
| `bigtableMetadata` | GoogleCloudAiplatformV1FeatureViewBigtableMetadata | Output only. Metadata containing information about the Cloud Bigtable. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureView was created. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `featureRegistrySource` | GoogleCloudAiplatformV1FeatureViewFeatureRegistrySource | Optional. Configures the features from a Feature Registry source that need to be loaded onto the FeatureOnlineStore. |
| `indexConfig` | GoogleCloudAiplatformV1FeatureViewIndexConfig | Optional. Configuration for index preparation for vector search. It contains the required configurations to create an index from source data, so that approximate nearest neighbor (a.k.a ANN) algorithms search can be performed during online serving. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureViews. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureOnlineStore(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureView. Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |
| `optimizedConfig` | GoogleCloudAiplatformV1FeatureViewOptimizedConfig | Optional. Configuration for FeatureView created under Optimized FeatureOnlineStore. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccountEmail` | string | Output only. A Service Account unique to this FeatureView. The role bigquery.dataViewer should be granted to this service account to allow Vertex AI Feature Store to sync data to the online store. |
| `serviceAgentType` | string enum | Optional. Service agent type used during data sync. By default, the Vertex AI Service Agent is used. When using an IAM Policy to isolate this FeatureView within a project, a separate service account should be provisioned by setting this field to `SERVICE_AGENT_TYPE_FEATURE_VIEW`. This will generate a separate service account to access the BigQuery source table. Values: `SERVICE_AGENT_TYPE_UNSPECIFIED`, `SERVICE_AGENT_TYPE_PROJECT`, `SERVICE_AGENT_TYPE_FEATURE_VIEW`. |
| `syncConfig` | GoogleCloudAiplatformV1FeatureViewSyncConfig | Configures when data is to be synced/updated for this FeatureView. At the end of the sync the latest featureValues for each entityId of this FeatureView are made ready for online serving. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this FeatureView was last updated. |
| `vertexRagSource` | GoogleCloudAiplatformV1FeatureViewVertexRagSource | Optional. The Vertex RAG Source that the FeatureView is linked to. |

### `GoogleCloudAiplatformV1FeatureViewBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `entityIdColumns` | `array<string>` | Required. Columns to construct entity_id / row keys. |
| `uri` | string | Required. The BigQuery view URI that will be materialized on each sync trigger based on FeatureView.SyncConfig. |

### `GoogleCloudAiplatformV1FeatureViewBigtableMetadata` fields

| Field | Type | Description |
|---|---|---|
| `readAppProfile` | string | Output only. The Bigtable App Profile to use for reading from Bigtable. |

### `GoogleCloudAiplatformV1FeatureViewDataKey` fields

| Field | Type | Description |
|---|---|---|
| `compositeKey` | GoogleCloudAiplatformV1FeatureViewDataKeyCompositeKey | The actual Entity ID will be composed from this struct. This should match with the way ID is defined in the FeatureView spec. |
| `key` | string | String key to use for lookup. |

### `GoogleCloudAiplatformV1FeatureViewDataKeyCompositeKey` fields

| Field | Type | Description |
|---|---|---|
| `parts` | `array<string>` | Parts to construct Entity ID. Should match with the same ID columns as defined in FeatureView in the same order. |

### `GoogleCloudAiplatformV1FeatureViewDirectWriteRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataKeyAndFeatureValues` | `array<GoogleCloudAiplatformV1FeatureViewDirectWriteRequestDataKeyAndFeatureValues>` | Required. The data keys and associated feature values. |

### `GoogleCloudAiplatformV1FeatureViewDirectWriteRequestDataKeyAndFeatureValues` fields

| Field | Type | Description |
|---|---|---|
| `dataKey` | GoogleCloudAiplatformV1FeatureViewDataKey | The data key. |
| `features` | `array<GoogleCloudAiplatformV1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeature>` | List of features to write. |

### `GoogleCloudAiplatformV1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeature` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Feature short name. |
| `value` | GoogleCloudAiplatformV1FeatureValue | Feature value. A user provided timestamp may be set in the `FeatureValue.metadata.generate_time` field. |

### `GoogleCloudAiplatformV1FeatureViewDirectWriteResponse` fields

| Field | Type | Description |
|---|---|---|
| `status` | GoogleRpcStatus | Response status for the keys listed in FeatureViewDirectWriteResponse.write_responses. The error only applies to the listed data keys - the stream will remain open for further FeatureOnlineStoreService.FeatureViewDirectWriteRequest requests. Partial failures (e.g. if the first 10 keys of a request fail, but the rest succeed) from a single request may result in multiple responses - there will be one response for the successful request keys and one response for the failing request keys. |
| `writeResponses` | `array<GoogleCloudAiplatformV1FeatureViewDirectWriteResponseWriteResponse>` | Details about write for each key. If status is not OK, WriteResponse.data_key will have the key with error, but WriteResponse.online_store_write_time will not be present. |

### `GoogleCloudAiplatformV1FeatureViewDirectWriteResponseWriteResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataKey` | GoogleCloudAiplatformV1FeatureViewDataKey | What key is this write response associated with. |
| `onlineStoreWriteTime` | string (google-datetime) | When the feature values were written to the online store. If FeatureViewDirectWriteResponse.status is not OK, this field is not populated. |

### `GoogleCloudAiplatformV1FeatureViewFeatureRegistrySource` fields

| Field | Type | Description |
|---|---|---|
| `featureGroups` | `array<GoogleCloudAiplatformV1FeatureViewFeatureRegistrySourceFeatureGroup>` | Required. List of features that need to be synced to Online Store. |
| `projectNumber` | string (int64) | Optional. The project number of the parent project of the Feature Groups. |

### `GoogleCloudAiplatformV1FeatureViewFeatureRegistrySourceFeatureGroup` fields

| Field | Type | Description |
|---|---|---|
| `featureGroupId` | string | Required. Identifier of the feature group. |
| `featureIds` | `array<string>` | Required. Identifiers of features under the feature group. |

### `GoogleCloudAiplatformV1FeatureViewIndexConfig` fields

| Field | Type | Description |
|---|---|---|
| `bruteForceConfig` | GoogleCloudAiplatformV1FeatureViewIndexConfigBruteForceConfig | Optional. Configuration options for using brute force search, which simply implements the standard linear search in the database for each query. It is primarily meant for benchmarking and to generate the ground truth for approximate search. |
| `crowdingColumn` | string | Optional. Column of crowding. This column contains crowding attribute which is a constraint on a neighbor list produced by FeatureOnlineStoreService.SearchNearestEntities to diversify search results. If NearestNeighborQuery.per_crowding_attribute_neighbor_count is set to K in SearchNearestEntitiesRequest, it's guaranteed that no more than K entities of the same crowding attribute are returned in the response. |
| `distanceMeasureType` | string enum | Optional. The distance measure used in nearest neighbor search. Values: `DISTANCE_MEASURE_TYPE_UNSPECIFIED`, `SQUARED_L2_DISTANCE`, `COSINE_DISTANCE`, `DOT_PRODUCT_DISTANCE`. |
| `embeddingColumn` | string | Optional. Column of embedding. This column contains the source data to create index for vector search. embedding_column must be set when using vector search. |
| `embeddingDimension` | integer (int32) | Optional. The number of dimensions of the input embedding. |
| `filterColumns` | `array<string>` | Optional. Columns of features that're used to filter vector search results. |
| `treeAhConfig` | GoogleCloudAiplatformV1FeatureViewIndexConfigTreeAHConfig | Optional. Configuration options for the tree-AH algorithm (Shallow tree + Asymmetric Hashing). Please refer to this paper for more details: https://arxiv.org/abs/1908.10396 |

### `GoogleCloudAiplatformV1FeatureViewIndexConfigTreeAHConfig` fields

| Field | Type | Description |
|---|---|---|
| `leafNodeEmbeddingCount` | string (int64) | Optional. Number of embeddings on each leaf node. The default value is 1000 if not set. |

### `GoogleCloudAiplatformV1FeatureViewOptimizedConfig` fields

| Field | Type | Description |
|---|---|---|
| `automaticResources` | GoogleCloudAiplatformV1AutomaticResources | Optional. A description of resources that the FeatureView uses, which to large degree are decided by Vertex AI, and optionally allows only a modest additional configuration. If min_replica_count is not set, the default value is 2. If max_replica_count is not set, the default value is 6. The max allowed replica count is 1000. |

### `GoogleCloudAiplatformV1FeatureViewSync` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when this FeatureViewSync is created. Creation of a FeatureViewSync means that the job is pending / waiting for sufficient resources but may not have started the actual data transfer yet. |
| `finalStatus` | GoogleRpcStatus | Output only. Final status of the FeatureViewSync. |
| `name` | string | Identifier. Name of the FeatureViewSync. Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}/featureViewSyncs/{feature_view_sync}` |
| `runTime` | GoogleTypeInterval | Output only. Time when this FeatureViewSync is finished. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `syncSummary` | GoogleCloudAiplatformV1FeatureViewSyncSyncSummary | Output only. Summary of the sync job. |

### `GoogleCloudAiplatformV1FeatureViewSyncConfig` fields

| Field | Type | Description |
|---|---|---|
| `continuous` | boolean | Optional. If true, syncs the FeatureView in a continuous manner to Online Store. |
| `cron` | string | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. To explicitly set a timezone to the cron tab, apply a prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid string from IANA time zone database. For example, "CRON_TZ=America/New_York 1 \* \* \* \*", or "TZ=America/New_York 1 \* \* \* \*". |

### `GoogleCloudAiplatformV1FeatureViewSyncSyncSummary` fields

| Field | Type | Description |
|---|---|---|
| `rowSynced` | string (int64) | Output only. Total number of rows synced. |
| `systemWatermarkTime` | string (google-datetime) | Lower bound of the system time watermark for the sync job. This is only set for continuously syncing feature views. |
| `totalSlot` | string (int64) | Output only. BigQuery slot milliseconds consumed for the sync job. |

### `GoogleCloudAiplatformV1FeatureViewVertexRagSource` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpusId` | string (int64) | Optional. The RAG corpus id corresponding to this FeatureView. |
| `uri` | string | Required. The BigQuery view/table URI that will be materialized on each manual sync trigger. The table/view is expected to have the following columns and types at least: - `corpus_id` (STRING, NULLABLE/REQUIRED) - `file_id` (STRING, NULLABLE/REQUIRED) - `chunk_id` (STRING, NULLABLE/REQUIRED) - `chunk_data_type` (STRING, NULLABLE/REQUIRED) - `chunk_data` (STRING, NULLABLE/REQUIRED) - `embeddings` (FLOAT, REPEATED) - `file_original_uri` (STRING, NULLABLE/REQUIRED) |

### `GoogleCloudAiplatformV1Featurestore` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Featurestore was created. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Customer-managed encryption key spec for data storage. If set, both of the online and offline data storage will be secured by this key. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Featurestore. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one Featurestore(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Output only. Name of the Featurestore. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `onlineServingConfig` | GoogleCloudAiplatformV1FeaturestoreOnlineServingConfig | Optional. Config for online storage resources. The field should not co-exist with the field of `OnlineStoreReplicationConfig`. If both of it and OnlineStoreReplicationConfig are unset, the feature store will not have an online store and cannot be used for online serving. |
| `onlineStorageTtlDays` | integer (int32) | Optional. TTL in days for feature values that will be stored in online serving storage. The Feature Store online storage periodically removes obsolete feature values older than `online_storage_ttl_days` since the feature generation time. Note that `online_storage_ttl_days` should be less than or equal to `offline_storage_ttl_days` for each EntityType under a featurestore. If not set, default to 4000 days |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. State of the featurestore. Values: `STATE_UNSPECIFIED`, `STABLE`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Featurestore was last updated. |

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfig` fields

| Field | Type | Description |
|---|---|---|
| `categoricalThresholdConfig` | GoogleCloudAiplatformV1FeaturestoreMonitoringConfigThresholdConfig | Threshold for categorical features of anomaly detection. This is shared by all types of Featurestore Monitoring for categorical features (i.e. Features with type (Feature.ValueType) BOOL or STRING). |
| `importFeaturesAnalysis` | GoogleCloudAiplatformV1FeaturestoreMonitoringConfigImportFeaturesAnalysis | The config for ImportFeatures Analysis Based Feature Monitoring. |
| `numericalThresholdConfig` | GoogleCloudAiplatformV1FeaturestoreMonitoringConfigThresholdConfig | Threshold for numerical features of anomaly detection. This is shared by all objectives of Featurestore Monitoring for numerical features (i.e. Features with type (Feature.ValueType) DOUBLE or INT64). |
| `snapshotAnalysis` | GoogleCloudAiplatformV1FeaturestoreMonitoringConfigSnapshotAnalysis | The config for Snapshot Analysis Based Feature Monitoring. |

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfigImportFeaturesAnalysis` fields

| Field | Type | Description |
|---|---|---|
| `anomalyDetectionBaseline` | string enum | The baseline used to do anomaly detection for the statistics generated by import features analysis. Values: `BASELINE_UNSPECIFIED`, `LATEST_STATS`, `MOST_RECENT_SNAPSHOT_STATS`, `PREVIOUS_IMPORT_FEATURES_STATS`. |
| `state` | string enum | Whether to enable / disable / inherite default hebavior for import features analysis. Values: `STATE_UNSPECIFIED`, `DEFAULT`, `ENABLED`, `DISABLED`. |

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfigSnapshotAnalysis` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | The monitoring schedule for snapshot analysis. For EntityType-level config: unset / disabled = true indicates disabled by default for Features under it; otherwise by default enable snapshot analysis monitoring with monitoring_interval for Features under it. Feature-level config: disabled = true indicates disabled regardless of the EntityType-level config; unset monitoring_interval indicates going with EntityType-level config; otherwise run snapshot analysis monitoring with monitoring_interval regardless of the EntityType-level config. Explicitly Disable the snapshot analysis based monitoring. |
| `monitoringIntervalDays` | integer (int32) | Configuration of the snapshot analysis based monitoring pipeline running interval. The value indicates number of days. |
| `stalenessDays` | integer (int32) | Customized export features time window for snapshot analysis. Unit is one day. Default value is 3 weeks. Minimum value is 1 day. Maximum value is 4000 days. |

### `GoogleCloudAiplatformV1FeaturestoreMonitoringConfigThresholdConfig` fields

| Field | Type | Description |
|---|---|---|
| `value` | number (double) | Specify a threshold value that can trigger the alert. 1. For categorical feature, the distribution distance is calculated by L-inifinity norm. 2. For numerical feature, the distribution distance is calculated by Jensen–Shannon divergence. Each feature must have a non-zero threshold if they need to be monitored. Otherwise no alert will be triggered for that feature. |

### `GoogleCloudAiplatformV1FeaturestoreOnlineServingConfig` fields

| Field | Type | Description |
|---|---|---|
| `fixedNodeCount` | integer (int32) | The number of nodes for the online store. The number of nodes doesn't scale automatically, but you can manually update the number of nodes. If set to 0, the featurestore will not have an online store and cannot be used for online serving. |
| `scaling` | GoogleCloudAiplatformV1FeaturestoreOnlineServingConfigScaling | Online serving scaling configuration. Only one of `fixed_node_count` and `scaling` can be set. Setting one will reset the other. |

### `GoogleCloudAiplatformV1FeaturestoreOnlineServingConfigScaling` fields

| Field | Type | Description |
|---|---|---|
| `cpuUtilizationTarget` | integer (int32) | Optional. The cpu utilization that the Autoscaler should be trying to achieve. This number is on a scale from 0 (no utilization) to 100 (total utilization), and is limited between 10 and 80. When a cluster's CPU utilization exceeds the target that you have set, Bigtable immediately adds nodes to the cluster. When CPU utilization is substantially lower than the target, Bigtable removes nodes. If not set or set to 0, default to 50. |
| `maxNodeCount` | integer (int32) | The maximum number of nodes to scale up to. Must be greater than min_node_count, and less than or equal to 10 times of 'min_node_count'. |
| `minNodeCount` | integer (int32) | Required. The minimum number of nodes to scale down to. Must be greater than or equal to 1. |

### `GoogleCloudAiplatformV1FetchFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataFormat` | string enum | Optional. Response data format. If not set, FeatureViewDataFormat.KEY_VALUE will be used. Values: `FEATURE_VIEW_DATA_FORMAT_UNSPECIFIED`, `KEY_VALUE`, `PROTO_STRUCT`. |
| `dataKey` | GoogleCloudAiplatformV1FeatureViewDataKey | Optional. The request key to fetch feature values for. |

### `GoogleCloudAiplatformV1FetchFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataKey` | GoogleCloudAiplatformV1FeatureViewDataKey | The data key associated with this response. Will only be populated for FeatureOnlineStoreService.StreamingFetchFeatureValues RPCs. |
| `keyValues` | GoogleCloudAiplatformV1FetchFeatureValuesResponseFeatureNameValuePairList | Feature values in KeyValue format. |
| `protoStruct` | `map<string, any>` | Feature values in proto Struct format. |

### `GoogleCloudAiplatformV1FetchFeatureValuesResponseFeatureNameValuePairList` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudAiplatformV1FetchFeatureValuesResponseFeatureNameValuePairListFeatureNameValuePair>` | List of feature names and values. |

### `GoogleCloudAiplatformV1FetchFeatureValuesResponseFeatureNameValuePairListFeatureNameValuePair` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Feature short name. |
| `value` | GoogleCloudAiplatformV1FeatureValue | Feature value. |

### `GoogleCloudAiplatformV1FetchPredictOperationRequest` fields

| Field | Type | Description |
|---|---|---|
| `operationName` | string | Required. The server-assigned name for the operation. |

### `GoogleCloudAiplatformV1FileData` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The display name of the file. Used to provide a label or filename to distinguish files. This field is only returned in `PromptMessage` for prompt management. It is used in the Gemini calls only when server side tools (`code_execution`, `google_search`, and `url_context`) are enabled. |
| `fileUri` | string | Required. The URI of the file in Google Cloud Storage. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `GoogleCloudAiplatformV1FileStatus` fields

| Field | Type | Description |
|---|---|---|
| `errorStatus` | string | Output only. Only when the `state` field is ERROR. |
| `state` | string enum | Output only. RagFile state. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `ERROR`. |

### `GoogleCloudAiplatformV1FilterSplit` fields

| Field | Type | Description |
|---|---|---|
| `testFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to test the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |
| `trainingFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to train the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |
| `validationFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to validate the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |

### `GoogleCloudAiplatformV1FindNeighborsRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | The ID of the DeployedIndex that will serve the request. This request is sent to a specific IndexEndpoint, as per the IndexEndpoint.network. That IndexEndpoint also has IndexEndpoint.deployed_indexes, and each such index has a DeployedIndex.id field. The value of the field below must equal one of the DeployedIndex.id fields of the IndexEndpoint that is being called for this request. |
| `queries` | `array<GoogleCloudAiplatformV1FindNeighborsRequestQuery>` | The list of queries. |
| `returnFullDatapoint` | boolean | If set to true, the full datapoints (including all vector values and restricts) of the nearest neighbors are returned. Note that returning full datapoint will significantly increase the latency and cost of the query. |

### `GoogleCloudAiplatformV1FindNeighborsRequestQuery` fields

| Field | Type | Description |
|---|---|---|
| `approximateNeighborCount` | integer (int32) | The number of neighbors to find via approximate search before exact reordering is performed. If not set, the default value from scam config is used; if set, this value must be > 0. |
| `datapoint` | GoogleCloudAiplatformV1IndexDatapoint | Required. The datapoint/vector whose nearest neighbors should be searched for. |
| `fractionLeafNodesToSearchOverride` | number (double) | The fraction of the number of leaves to search, set at query time allows user to tune search performance. This value increase result in both search accuracy and latency increase. The value should be between 0.0 and 1.0. If not set or set to 0.0, query uses the default value specified in NearestNeighborSearchConfig.TreeAHConfig.fraction_leaf_nodes_to_search. |
| `neighborCount` | integer (int32) | The number of nearest neighbors to be retrieved from database for each query. If not set, will use the default from the service configuration (https://cloud.google.com/vertex-ai/docs/matching-engine/configuring-indexes#nearest-neighbor-search-config). |
| `perCrowdingAttributeNeighborCount` | integer (int32) | Crowding is a constraint on a neighbor list produced by nearest neighbor search requiring that no more than some value k' of the k neighbors returned have the same value of crowding_attribute. It's used for improving result diversity. This field is the maximum number of matches with the same crowding tag. |
| `rrf` | GoogleCloudAiplatformV1FindNeighborsRequestQueryRRF | Optional. Represents RRF algorithm that combines search results. |

### `GoogleCloudAiplatformV1FindNeighborsRequestQueryRRF` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | Required. Users can provide an alpha value to give more weight to dense vs sparse results. For example, if the alpha is 0, we only return sparse and if the alpha is 1, we only return dense. |

### `GoogleCloudAiplatformV1FindNeighborsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nearestNeighbors` | `array<GoogleCloudAiplatformV1FindNeighborsResponseNearestNeighbors>` | The nearest neighbors of the query datapoints. |

### `GoogleCloudAiplatformV1FindNeighborsResponseNearestNeighbors` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The ID of the query datapoint. |
| `neighbors` | `array<GoogleCloudAiplatformV1FindNeighborsResponseNeighbor>` | All its neighbors. |

### `GoogleCloudAiplatformV1FindNeighborsResponseNeighbor` fields

| Field | Type | Description |
|---|---|---|
| `datapoint` | GoogleCloudAiplatformV1IndexDatapoint | The datapoint of the neighbor. Note that full datapoints are returned only when "return_full_datapoint" is set to true. Otherwise, only the "datapoint_id" and "crowding_tag" fields are populated. |
| `distance` | number (double) | The distance between the neighbor and the dense embedding query. |
| `sparseDistance` | number (double) | The distance between the neighbor and the query sparse_embedding. |

### `GoogleCloudAiplatformV1FluencyInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1FluencyInstance | Required. Fluency instance. |
| `metricSpec` | GoogleCloudAiplatformV1FluencySpec | Required. Spec for fluency score metric. |

## Notes

- Generated from the Discovery document(s) v1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `GoogleCloudAiplatformV1ExternalApi.apiAuth` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudAiplatformV1FeatureStatsAnomaly.anomalyUri`, `GoogleCloudAiplatformV1FeatureStatsAnomaly.statsUri`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1ExternalApi.apiAuth` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Please use auth_config instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `authConfig` (`auth_config` in the description).
- Deprecated: `GoogleCloudAiplatformV1Fact.vectorDistance` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
