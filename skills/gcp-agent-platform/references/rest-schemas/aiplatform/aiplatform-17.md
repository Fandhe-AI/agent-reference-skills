---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 17/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1ExplainRequest`

- Request message for PredictionService.Explain.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplainResponse`

- Response message for PredictionService.Explain.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplainResponseConcurrentExplanation`

- This message is a wrapper grouping Concurrent Explanations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Explanation`

- Explanation of a prediction (provided in PredictResponse.predictions) produced by the Model on a given instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationMetadata`

- Metadata describing the Model's input and output for explanation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadata`

- Metadata of the input of a feature. Fields other than InputMetadata.input_baselines are applicable only for Models that are using Vertex AI-provided images for Tensorflow.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadataFeatureValueDomain`

- Domain details of the input feature value. Provides numeric information about the feature, such as its range (min, max). If the feature has been pre-processed, for example with z-scoring, then it provides information about how to recover the original feature. For example, if the input feature is an image and it has been pre-processed to obtain 0-mean and stddev = 1 values, then original_mean, and original_stddev refer to the mean and stddev of the original feature (e.g. image tensor) from which input feature (with mean = 0 and stddev = 1) was obtained.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadataVisualization`

- Visualization configurations for image explanation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationMetadataOutputMetadata`

- Metadata of the prediction output to be explained.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationMetadataOverride`

- The ExplanationMetadata entries that can be overridden at online explanation time.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationMetadataOverrideInputMetadataOverride`

- The input metadata entries to be overridden.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationParameters`

- Parameters to configure explaining for Model's predictions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationSpec`

- Specification of Model explanation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExplanationSpecOverride`

- The ExplanationSpec entries that can be overridden at online explanation time.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportDataConfig`

- Describes what part of the Dataset is to be exported, the destination of the export and how to export.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportDataOperationMetadata`

- Runtime operation information for DatasetService.ExportData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportDataRequest`

- Request message for DatasetService.ExportData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportDataResponse`

- Response message for DatasetService.ExportData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesOperationMetadata`

- Details of operations that exports Features values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesRequest`

- Request message for FeaturestoreService.ExportFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesRequestFullExport`

- Describes exporting all historical Feature values of all entities of the EntityType between \[start_time, end_time\].
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesRequestSnapshotExport`

- Describes exporting the latest Feature values of all entities of the EntityType between \[start_time, snapshot_time\].
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesResponse`

- Response message for FeaturestoreService.ExportFeatureValues.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ExportFractionSplit`

- Assigns the input data to training, validation, and test sets as per the given fractions. Any of `training_fraction`, `validation_fraction` and `test_fraction` may optionally be provided, they must sum to up to 1. If the provided ones sum to less than 1, the remainder is assigned to sets as decided by Vertex AI. If none of the fractions are set, by default roughly 80% of data is used for training, 10% for validation, and 10% for test.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportModelOperationMetadata`

- Details of ModelService.ExportModel operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportModelOperationMetadataOutputInfo`

- Further describes the output of the ExportModel. Supplements ExportModelRequest.OutputConfig.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportModelRequest`

- Request message for ModelService.ExportModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportModelRequestOutputConfig`

- Output configuration for the Model export.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportModelResponse`

- Response message of ModelService.ExportModel operation.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ExportPublisherModelOperationMetadata`

- Runtime operation information for ModelGardenService.ExportPublisherModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportPublisherModelRequest`

- Request message for ModelGardenService.ExportPublisherModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportPublisherModelResponse`

- Response message for ModelGardenService.ExportPublisherModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataRequest`

- Request message for TensorboardService.ExportTensorboardTimeSeriesData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponse`

- Response message for TensorboardService.ExportTensorboardTimeSeriesData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExpressProject`

- The project for Vertex AI Express Mode.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Extension`

- Extensions are tools for large language models to access external data, run computations, etc.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExtensionManifest`

- Manifest spec of an Extension needed for runtime execution.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExtensionManifestApiSpec`

- The API specification shown to the LLM.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExtensionOperation`

- Operation of an extension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExtensionPrivateServiceConnectConfig`

- PrivateExtensionConfig configuration for the extension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExternalApi`

- Retrieve from data source powered by external API for grounding. The external API is not owned by Google, but need to follow the pre-defined API spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExternalApiElasticSearchParams`

- The search parameters to use for the ELASTIC_SEARCH spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExternalApiSimpleSearchParams`

- The search parameters to use for SIMPLE_SEARCH spec.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ExternalBrowser`

- A browser on the connecting client (e.g. the user's own, signed-in Chrome) that a task's browser actions run on. The actions are relayed to the client, so the client must stay connected while they happen. The task's other operations (files, commands) still run where `environment_config` puts them.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ExternalMount`

- A directory on the connecting client (e.g. the user's local machine) mounted into a task's server-managed environment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Fact`

- The fact used in grounding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FailedRubric`

- Represents a specific failed rubric and the associated analysis.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FasterDeploymentConfig`

- Configuration for faster model deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Feature`

- Feature Metadata information. For example, color is a feature that describes an apple.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureGroup`

- Vertex AI Feature Group.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureGroupBigQuery`

- Input source type for BigQuery Tables and Views.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureGroupBigQueryTimeSeries`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureMonitor`

- Vertex AI Feature Monitor.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureMonitorJob`

- Vertex AI Feature Monitor Job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureMonitorJobJobSummary`

- Summary from the FeatureMonitorJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureMonitoringStatsAnomaly`

- A list of historical SnapshotAnalysis or ImportFeaturesAnalysis stats requested by user, sorted by FeatureStatsAnomaly.start_time descending.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureNoiseSigma`

- Noise sigma by features. Noise sigma represents the standard deviation of the gaussian kernel that will be used to add noise to interpolated inputs prior to computing gradients.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureNoiseSigmaNoiseSigmaForFeature`

- Noise sigma for a single feature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureOnlineStore`

- Vertex AI Feature Online Store provides a centralized repository for serving ML features and embedding indexes at low latency. The Feature Online Store is a top-level container.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtable`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtableAutoScaling`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtableBigtableMetadata`

- Metadata of the Bigtable instance. This is used by direct read access to the Bigtable in tenant project.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreDedicatedServingEndpoint`

- The dedicated serving endpoint for this FeatureOnlineStore. Only need to set when you choose Optimized storage type. Public endpoint is provisioned by default.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreEmbeddingManagement`

- Deprecated: This sub message is no longer needed anymore and embedding management is automatically enabled when specifying Optimized storage type. Contains settings for embedding management.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreOptimized`

- Optimized storage type
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1FeatureSelectionConfig`

- Feature selection configuration for the FeatureMonitor.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureSelectionConfigFeatureConfig`

- Feature configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureSelector`

- Selector for Features of an EntityType.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureStatsAndAnomaly`

- Stats and Anomaly generated by FeatureMonitorJobs. Anomaly only includes Drift.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureStatsAnomaly`

- Stats and Anomaly generated at specific timestamp for specific Feature. The start_time and end_time are used to define the time range of the dataset that current stats belongs to, e.g. prediction traffic is bucketed into prediction datasets by time window. If the Dataset is not defined by time window, start_time = end_time. Timestamp of the stats and anomalies always refers to end_time. Raw stats and anomalies are stored in stats_uri or anomaly_uri in the tensorflow defined protos. Field data_stats contains almost identical information with the raw stats in Vertex AI defined proto, for UI to display.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureValue`

- Value for a feature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureValueDestination`

- A destination location for Feature values and format.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureValueList`

- Container for list of values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureValueMetadata`

- Metadata of feature value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureView`

- FeatureView is representation of values that the FeatureOnlineStore will serve based on its syncConfig.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewBigQuerySource`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewBigtableMetadata`

- Metadata for the Cloud Bigtable that supports directly interacting Bigtable instances.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDataKey`

- Lookup key for a feature view.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDataKeyCompositeKey`

- ID that is comprised from several parts (columns).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequest`

- Request message for FeatureOnlineStoreService.FeatureViewDirectWrite.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValues`

- A data key and associated feature values to write to the feature view.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeature`

- Feature name & value pair.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeatureFeatureValueAndTimestamp`

- Feature value and timestamp.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponse`

- Response message for FeatureOnlineStoreService.FeatureViewDirectWrite.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponseWriteResponse`

- Details about the write for each key.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewFeatureRegistrySource`

- A Feature Registry source for features that need to be synced to Online Store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewFeatureRegistrySourceFeatureGroup`

- Features belonging to a single feature group that will be synced to Online Store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewIndexConfig`

- Configuration for vector indexing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewIndexConfigBruteForceConfig`

- Configuration options for using brute force search.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1FeatureViewIndexConfigTreeAHConfig`

- Configuration options for the tree-AH algorithm.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewOptimizedConfig`

- Configuration for FeatureViews created in Optimized FeatureOnlineStore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewSync`

- FeatureViewSync is a representation of sync operation which copies data from data source to Feature View in Online Store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewSyncConfig`

- Configuration for Sync. Only one option is set.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewSyncSyncSummary`

- Summary from the Sync job. For continuous syncs, the summary is updated periodically. For batch syncs, it gets updated on completion of the sync.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfig`

- Deprecated. Use IndexConfig instead.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfigBruteForceConfig`

- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfigTreeAHConfig`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeatureViewVertexRagSource`

- A Vertex Rag source for features that need to be synced to Online Store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Featurestore`

- Vertex AI Feature Store provides a centralized repository for organizing, storing, and serving ML features. The Featurestore is a top-level container for your features and their values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfig`

- Configuration of how features in Featurestore are monitored.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigImportFeaturesAnalysis`

- Configuration of the Featurestore's ImportFeature Analysis Based Monitoring. This type of analysis generates statistics for values of each Feature imported by every ImportFeatureValues operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigSnapshotAnalysis`

- Configuration of the Featurestore's Snapshot Analysis Based Monitoring. This type of analysis generates statistics for each Feature based on a snapshot of the latest feature value of each entities every monitoring_interval.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigThresholdConfig`

- The config for Featurestore Monitoring threshold.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeaturestoreOnlineServingConfig`

- OnlineServingConfig specifies the details for provisioning online serving resources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeaturestoreOnlineServingConfigScaling`

- Online serving scaling configuration. If min_node_count and max_node_count are set to the same value, the cluster will be configured with the fixed number of node (no auto-scaling).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeedbackContext`

- Feedback context is a resource that represents additional information about the conversation where the feedback was given, such as the conversation history, system instructions, etc. If provided, feedback context allows to correlate the feedback with the conversation, even if the original session is deleted or not available.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FeedbackEntry`

- FeedbackEntry is a resource that represents a user's feedback on a conversation with an agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchEnvironmentIceConfigRequest`

- Request for TaskService.FetchEnvironmentIceConfig.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1FetchEnvironmentIceConfigResponse`

- Response for TaskService.FetchEnvironmentIceConfig.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchExamplesRequest`

- Request message for ExampleStoreService.FetchExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchExamplesResponse`

- Response message for ExampleStoreService.FetchExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesRequest`

- Request message for FeatureOnlineStoreService.FetchFeatureValues. All the features under the requested feature view will be returned.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesResponse`

- Response message for FeatureOnlineStoreService.FetchFeatureValues
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseFeatureNameValuePairList`

- Response structure in the format of key (feature name) and (feature) value pair.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseFeatureNameValuePairListFeatureNameValuePair`

- Feature name & value pair.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FetchPredictOperationRequest`

- Request message for PredictionService.FetchPredictOperation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FileData`

- URI-based data. A FileData message contains a URI pointing to data of a specific media type. It is used to represent images, audio, and video stored in Google Cloud Storage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FileStatus`

- RagFile status.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FilterSplit`

- Assigns input data to training, validation, and test sets based on the given filters, data pieces not matched by any filter are ignored. Currently only supported for Datasets containing DataItems. If any of the filters in this message are to match nothing, then they can be set as '-' (the minus sign). Supported only for unstructured Datasets.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FindNeighborsRequest`

- The request message for MatchService.FindNeighbors.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FindNeighborsRequestQuery`

- A query to find a number of the nearest neighbors (most similar vectors) of a vector.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FindNeighborsRequestQueryRRF`

- Parameters for RRF algorithm that combines search results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FindNeighborsResponse`

- The response message for MatchService.FindNeighbors.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FindNeighborsResponseNearestNeighbors`

- Nearest neighbors for one query.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FindNeighborsResponseNeighbor`

- A neighbor of the query vector.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FlexStart`

- FlexStart is used to schedule the deployment workload on DWS resource. It contains the max duration of the deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FluencyInput`

- Input for fluency metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FluencyInstance`

- Spec for fluency instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FluencyResult`

- Spec for fluency result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FluencySpec`

- Spec for fluency score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FractionSplit`

- Assigns the input data to training, validation, and test sets as per the given fractions. Any of `training_fraction`, `validation_fraction` and `test_fraction` may optionally be provided, they must sum to up to 1. If the provided ones sum to less than 1, the remainder is assigned to sets as decided by Vertex AI. If none of the fractions are set, by default roughly 80% of data is used for training, 10% for validation, and 10% for test.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FulfillmentInput`

- Input for fulfillment metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FulfillmentInstance`

- Spec for fulfillment instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FulfillmentResult`

- Spec for fulfillment result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FulfillmentSpec`

- Spec for fulfillment metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FullFineTunedResources`

- Resources for an fft model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FullFineTuningSpec`

- Tuning Spec for Full Fine Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionCall`

- A predicted FunctionCall returned from the model that contains a string representing the FunctionDeclaration.name and a structured JSON object containing the parameters and their values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionCallingConfig`

- Function calling config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionDeclaration`

- Structured representation of a function declaration as defined by the OpenAPI 3.0 specification (https://spec.openapis.org/oas/v3.0.3). Included in this declaration are the function name, description, parameters and response type. This FunctionDeclaration is a representation of a block of code that can be used as a `Tool` by the model and executed by the client.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionResponse`

- The result output from a FunctionCall that contains a string representing the FunctionDeclaration.name and a structured JSON object containing any output from the function is used as context to the model. This should contain the result of a `FunctionCall` made based on model prediction.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionResponseBlob`

- Raw media bytes for function response. Text should not be sent as raw bytes, use the 'text' field.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionResponseFileData`

- URI based data for function response.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionResponseMediaResolution`

- Media resolution for the input media of a `FunctionResponsePart`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionResponsePart`

- A datatype containing media that is part of a `FunctionResponse` message. A `FunctionResponsePart` consists of data which has an associated datatype. A `FunctionResponsePart` can only contain one of the accepted types in `FunctionResponsePart.data`. A `FunctionResponsePart` must have a fixed IANA MIME type identifying the type and subtype of the media if the `inline_data` field is filled with raw bytes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1FunctionResponseVideoMetadata`

- Metadata describes the input video content of a `FunctionResponsePart`. Set this in `FunctionResponsePart.video_metadata` when `inline_data` or `file_data` contains video to configure static video preprocessing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GatewayConfig`

- Configuration for a single gateway.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GcsDestination`

- The Google Cloud Storage location where the output is to be written to.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GcsSource`

- The Google Cloud Storage location for the input content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GdcConfig`

- Google Distributed Cloud (GDC) config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GeminiAgentConfig`

- Config for scraping a Gemini Agent (a Vertex AI Agent resource scraped via the Vertex Interactions API).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GeminiExample`

- Format for Gemini examples used for Vertex Multimodal datasets.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1ExplainRequest`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "concurrentExplanationSpecOverride": "map<string, GoogleCloudAiplatformV1beta1ExplanationSpecOverride>",
  "deployedModelId": "string",
  "explanationSpecOverride": "GoogleCloudAiplatformV1beta1ExplanationSpecOverride",
  "instances": "array<any>",
  "parameters": "any"
}
```

### Example `GoogleCloudAiplatformV1beta1ExplainRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "concurrentExplanationSpecOverride": {},
  "deployedModelId": "",
  "explanationSpecOverride": {},
  "instances": [],
  "parameters": null
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1ExplainRequest` fields

| Field | Type | Description |
|---|---|---|
| `concurrentExplanationSpecOverride` | `map<string, GoogleCloudAiplatformV1beta1ExplanationSpecOverride>` | Optional. This field is the same as the one above, but supports multiple explanations to occur in parallel. The key can be any string. Each override will be run against the model, then its explanations will be grouped together. Note - these explanations are run \*\*In Addition\*\* to the default Explanation in the deployed model. |
| `deployedModelId` | string | If specified, this ExplainRequest will be served by the chosen DeployedModel, overriding Endpoint.traffic_split. |
| `explanationSpecOverride` | GoogleCloudAiplatformV1beta1ExplanationSpecOverride | If specified, overrides the explanation_spec of the DeployedModel. Can be used for explaining prediction results with different configurations, such as: - Explaining top-5 predictions results as opposed to top-1; - Increasing path count or step count of the attribution methods to reduce approximate errors; - Using different baselines for explaining the prediction results. |
| `instances` | `array<any>` | Required. The instances that are the input to the explanation call. A DeployedModel may have an upper limit on the number of instances it supports per request, and when it is exceeded the explanation call errors in case of AutoML Models, or, in case of customer created Models, the behaviour is as documented by that Model. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `parameters` | any | The parameters that govern the prediction. The schema of the parameters may be specified via Endpoint's DeployedModels' Model's PredictSchemata's parameters_schema_uri. |

### `GoogleCloudAiplatformV1beta1ExplainResponse` fields

| Field | Type | Description |
|---|---|---|
| `concurrentExplanations` | `map<string, GoogleCloudAiplatformV1beta1ExplainResponseConcurrentExplanation>` | This field stores the results of the explanations run in parallel with The default explanation strategy/method. |
| `deployedModelId` | string | ID of the Endpoint's DeployedModel that served this explanation. |
| `explanations` | `array<GoogleCloudAiplatformV1beta1Explanation>` | The explanations of the Model's PredictResponse.predictions. It has the same number of elements as instances to be explained. |
| `predictions` | `array<any>` | The predictions that are the output of the predictions call. Same as PredictResponse.predictions. |

### `GoogleCloudAiplatformV1beta1ExplainResponseConcurrentExplanation` fields

| Field | Type | Description |
|---|---|---|
| `explanations` | `array<GoogleCloudAiplatformV1beta1Explanation>` | The explanations of the Model's PredictResponse.predictions. It has the same number of elements as instances to be explained. |

### `GoogleCloudAiplatformV1beta1Explanation` fields

| Field | Type | Description |
|---|---|---|
| `attributions` | `array<GoogleCloudAiplatformV1beta1Attribution>` | Output only. Feature attributions grouped by predicted outputs. For Models that predict only one output, such as regression Models that predict only one score, there is only one attibution that explains the predicted output. For Models that predict multiple outputs, such as multiclass Models that predict multiple classes, each element explains one specific item. Attribution.output_index can be used to identify which output this attribution is explaining. By default, we provide Shapley values for the predicted class. However, you can configure the explanation request to generate Shapley values for any other classes too. For example, if a model predicts a probability of `0.4` for approving a loan application, the model's decision is to reject the application since `p(reject) = 0.6 > p(approve) = 0.4`, and the default Shapley values would be computed for rejection decision and not approval, even though the latter might be the positive class. If users set ExplanationParameters.top_k, the attributions are sorted by instance_output_value in descending order. If ExplanationParameters.output_indices is specified, the attributions are stored by Attribution.output_index in the same order as they appear in the output_indices. |
| `neighbors` | `array<GoogleCloudAiplatformV1beta1Neighbor>` | Output only. List of the nearest neighbors for example-based explanations. For models deployed with the examples explanations feature enabled, the attributions field is empty and instead the neighbors field is populated. |

### `GoogleCloudAiplatformV1beta1ExplanationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `featureAttributionsSchemaUri` | string | Points to a YAML file stored on Google Cloud Storage describing the format of the feature attributions. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML tabular Models always have this field populated by Vertex AI. Note: The URI given on output may be different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `inputs` | `map<string, GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadata>` | Required. Map from feature names to feature input metadata. Keys are the name of the features. Values are the specification of the feature. An empty InputMetadata is valid. It describes a text feature which has the name specified as the key in ExplanationMetadata.inputs. The baseline of the empty feature is chosen by Vertex AI. For Vertex AI-provided Tensorflow images, the key can be any friendly name of the feature. Once specified, featureAttributions are keyed by this key (if not grouped with another feature). For custom images, the key must match with the key in instance. |
| `latentSpaceSource` | string | Name of the source to generate embeddings for example based explanations. |
| `outputs` | `map<string, GoogleCloudAiplatformV1beta1ExplanationMetadataOutputMetadata>` | Required. Map from output names to output metadata. For Vertex AI-provided Tensorflow images, keys can be any user defined string that consists of any UTF-8 characters. For custom images, keys are the name of the output field in the prediction to be explained. Currently only one key is allowed. |

### `GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadata` fields

| Field | Type | Description |
|---|---|---|
| `denseShapeTensorName` | string | Specifies the shape of the values of the input if the input is a sparse representation. Refer to Tensorflow documentation for more details: https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor. |
| `encodedBaselines` | `array<any>` | A list of baselines for the encoded tensor. The shape of each baseline should match the shape of the encoded tensor. If a scalar is provided, Vertex AI broadcasts to the same shape as the encoded tensor. |
| `encodedTensorName` | string | Encoded tensor is a transformation of the input tensor. Must be provided if choosing Integrated Gradients attribution or XRAI attribution and the input tensor is not differentiable. An encoded tensor is generated if the input tensor is encoded by a lookup table. |
| `encoding` | string enum | Defines how the feature is encoded into the input tensor. Defaults to IDENTITY. Values: `ENCODING_UNSPECIFIED`, `IDENTITY`, `BAG_OF_FEATURES`, `BAG_OF_FEATURES_SPARSE`, `INDICATOR`, `COMBINED_EMBEDDING`, `CONCAT_EMBEDDING`. |
| `featureValueDomain` | GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadataFeatureValueDomain | The domain details of the input feature value. Like min/max, original mean or standard deviation if normalized. |
| `groupName` | string | Name of the group that the input belongs to. Features with the same group name will be treated as one feature when computing attributions. Features grouped together can have different shapes in value. If provided, there will be one single attribution generated in Attribution.feature_attributions, keyed by the group name. |
| `indexFeatureMapping` | `array<string>` | A list of feature names for each index in the input tensor. Required when the input InputMetadata.encoding is BAG_OF_FEATURES, BAG_OF_FEATURES_SPARSE, INDICATOR. |
| `indicesTensorName` | string | Specifies the index of the values of the input tensor. Required when the input tensor is a sparse representation. Refer to Tensorflow documentation for more details: https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor. |
| `inputBaselines` | `array<any>` | Baseline inputs for this feature. If no baseline is specified, Vertex AI chooses the baseline for this feature. If multiple baselines are specified, Vertex AI returns the average attributions across them in Attribution.feature_attributions. For Vertex AI-provided Tensorflow images (both 1.x and 2.x), the shape of each baseline must match the shape of the input tensor. If a scalar is provided, we broadcast to the same shape as the input tensor. For custom images, the element of the baselines must be in the same format as the feature's input in the instance\[\]. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `inputTensorName` | string | Name of the input tensor for this feature. Required and is only applicable to Vertex AI-provided images for Tensorflow. |
| `modality` | string | Modality of the feature. Valid values are: numeric, image. Defaults to numeric. |
| `visualization` | GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadataVisualization | Visualization configurations for image explanation. |

### `GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadataFeatureValueDomain` fields

| Field | Type | Description |
|---|---|---|
| `maxValue` | number (float) | The maximum permissible value for this feature. |
| `minValue` | number (float) | The minimum permissible value for this feature. |
| `originalMean` | number (float) | If this input feature has been normalized to a mean value of 0, the original_mean specifies the mean value of the domain prior to normalization. |
| `originalStddev` | number (float) | If this input feature has been normalized to a standard deviation of 1.0, the original_stddev specifies the standard deviation of the domain prior to normalization. |

### `GoogleCloudAiplatformV1beta1ExplanationMetadataInputMetadataVisualization` fields

| Field | Type | Description |
|---|---|---|
| `clipPercentLowerbound` | number (float) | Excludes attributions below the specified percentile, from the highlighted areas. Defaults to 62. |
| `clipPercentUpperbound` | number (float) | Excludes attributions above the specified percentile from the highlighted areas. Using the clip_percent_upperbound and clip_percent_lowerbound together can be useful for filtering out noise and making it easier to see areas of strong attribution. Defaults to 99.9. |
| `colorMap` | string enum | The color scheme used for the highlighted areas. Defaults to PINK_GREEN for Integrated Gradients attribution, which shows positive attributions in green and negative in pink. Defaults to VIRIDIS for XRAI attribution, which highlights the most influential regions in yellow and the least influential in blue. Values: `COLOR_MAP_UNSPECIFIED`, `PINK_GREEN`, `VIRIDIS`, `RED`, `GREEN`, `RED_GREEN`, `PINK_WHITE_GREEN`. |
| `overlayType` | string enum | How the original image is displayed in the visualization. Adjusting the overlay can help increase visual clarity if the original image makes it difficult to view the visualization. Defaults to NONE. Values: `OVERLAY_TYPE_UNSPECIFIED`, `NONE`, `ORIGINAL`, `GRAYSCALE`, `MASK_BLACK`. |
| `polarity` | string enum | Whether to only highlight pixels with positive contributions, negative or both. Defaults to POSITIVE. Values: `POLARITY_UNSPECIFIED`, `POSITIVE`, `NEGATIVE`, `BOTH`. |
| `type` | string enum | Type of the image visualization. Only applicable to Integrated Gradients attribution. OUTLINES shows regions of attribution, while PIXELS shows per-pixel attribution. Defaults to OUTLINES. Values: `TYPE_UNSPECIFIED`, `PIXELS`, `OUTLINES`. |

### `GoogleCloudAiplatformV1beta1ExplanationMetadataOutputMetadata` fields

| Field | Type | Description |
|---|---|---|
| `displayNameMappingKey` | string | Specify a field name in the prediction to look for the display name. Use this if the prediction contains the display names for the outputs. The display names in the prediction must have the same shape of the outputs, so that it can be located by Attribution.output_index for a specific output. |
| `indexDisplayNameMapping` | any | Static mapping between the index and display name. Use this if the outputs are a deterministic n-dimensional array, e.g. a list of scores of all the classes in a pre-defined order for a multi-classification Model. It's not feasible if the outputs are non-deterministic, e.g. the Model produces top-k classes or sort the outputs by their values. The shape of the value must be an n-dimensional array of strings. The number of dimensions must match that of the outputs to be explained. The Attribution.output_display_name is populated by locating in the mapping with Attribution.output_index. |
| `outputTensorName` | string | Name of the output tensor. Required and is only applicable to Vertex AI provided images for Tensorflow. |

### `GoogleCloudAiplatformV1beta1ExplanationMetadataOverride` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `map<string, GoogleCloudAiplatformV1beta1ExplanationMetadataOverrideInputMetadataOverride>` | Required. Overrides the input metadata of the features. The key is the name of the feature to be overridden. The keys specified here must exist in the input metadata to be overridden. If a feature is not specified here, the corresponding feature's input metadata is not overridden. |

### `GoogleCloudAiplatformV1beta1ExplanationMetadataOverrideInputMetadataOverride` fields

| Field | Type | Description |
|---|---|---|
| `inputBaselines` | `array<any>` | Baseline inputs for this feature. This overrides the `input_baseline` field of the ExplanationMetadata.InputMetadata object of the corresponding feature's input metadata. If it's not specified, the original baselines are not overridden. |

### `GoogleCloudAiplatformV1beta1ExplanationParameters` fields

| Field | Type | Description |
|---|---|---|
| `examples` | GoogleCloudAiplatformV1beta1Examples | Example-based explanations that returns the nearest neighbors from the provided dataset. |
| `integratedGradientsAttribution` | GoogleCloudAiplatformV1beta1IntegratedGradientsAttribution | An attribution method that computes Aumann-Shapley values taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365 |
| `outputIndices` | `array<any>` | If populated, only returns attributions that have output_index contained in output_indices. It must be an ndarray of integers, with the same shape of the output it's explaining. If not populated, returns attributions for top_k indices of outputs. If neither top_k nor output_indices is populated, returns the argmax index of the outputs. Only applicable to Models that predict multiple outputs (e,g, multi-class Models that predict multiple classes). |
| `sampledShapleyAttribution` | GoogleCloudAiplatformV1beta1SampledShapleyAttribution | An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features. Refer to this paper for model details: https://arxiv.org/abs/1306.4265. |
| `topK` | integer (int32) | If populated, returns attributions for top K indices of outputs (defaults to 1). Only applies to Models that predicts more than one outputs (e,g, multi-class Models). When set to -1, returns explanations for all outputs. |
| `xraiAttribution` | GoogleCloudAiplatformV1beta1XraiAttribution | An attribution method that redistributes Integrated Gradients attribution to segmented regions, taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 XRAI currently performs better on natural images, like a picture of a house or an animal. If the images are taken in artificial environments, like a lab or manufacturing line, or from diagnostic equipment, like x-rays or quality-control cameras, use Integrated Gradients instead. |

### `GoogleCloudAiplatformV1beta1ExplanationSpec` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | GoogleCloudAiplatformV1beta1ExplanationMetadata | Optional. Metadata describing the Model's input and output for explanation. |
| `parameters` | GoogleCloudAiplatformV1beta1ExplanationParameters | Required. Parameters that configure explaining of the Model's predictions. |

### `GoogleCloudAiplatformV1beta1ExplanationSpecOverride` fields

| Field | Type | Description |
|---|---|---|
| `examplesOverride` | GoogleCloudAiplatformV1beta1ExamplesOverride | The example-based explanations parameter overrides. |
| `metadata` | GoogleCloudAiplatformV1beta1ExplanationMetadataOverride | The metadata to be overridden. If not specified, no metadata is overridden. |
| `parameters` | GoogleCloudAiplatformV1beta1ExplanationParameters | The parameters to be overridden. Note that the attribution method cannot be changed. If not specified, no parameter is overridden. |

### `GoogleCloudAiplatformV1beta1ExportDataConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationsFilter` | string | An expression for filtering what part of the Dataset is to be exported. Only Annotations that match this filter will be exported. The filter syntax is the same as in ListAnnotations. |
| `fractionSplit` | GoogleCloudAiplatformV1beta1ExportFractionSplit | Split based on fractions defining the size of each set. |
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | The Google Cloud Storage location where the output is to be written to. In the given directory a new directory will be created with name: `export-data--` where timestamp is in YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 format. All export output will be written into that directory. Inside that directory, annotations with the same schema will be grouped into sub directories which are named with the corresponding annotations' schema title. Inside these sub directories, a schema.yaml will be created to describe the output format. |

### `GoogleCloudAiplatformV1beta1ExportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `gcsOutputDirectory` | string | A Google Cloud Storage directory which path ends with '/'. The exported data is stored in the directory. |
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1ExportDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `exportConfig` | GoogleCloudAiplatformV1beta1ExportDataConfig | Required. The desired output location. |

### `GoogleCloudAiplatformV1beta1ExportDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `exportedFiles` | `array<string>` | All of the files that are exported in this export operation. For custom code training export, only three (training, validation and test) Cloud Storage paths in wildcard format are populated (for example, gs://.../training-\*). |

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Featurestore export Feature values. |

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `destination` | GoogleCloudAiplatformV1beta1FeatureValueDestination | Required. Specifies destination location and format. |
| `featureSelector` | GoogleCloudAiplatformV1beta1FeatureSelector | Required. Selects Features to export values of. |
| `fullExport` | GoogleCloudAiplatformV1beta1ExportFeatureValuesRequestFullExport | Exports all historical values of all entities of the EntityType within a time range |
| `settings` | `array<GoogleCloudAiplatformV1beta1DestinationFeatureSetting>` | Per-Feature export settings. |
| `snapshotExport` | GoogleCloudAiplatformV1beta1ExportFeatureValuesRequestSnapshotExport | Exports the latest Feature values of all entities of the EntityType within a time range. |

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesRequestFullExport` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Exports Feature values as of this timestamp. If not set, retrieve values as of now. Timestamp, if present, must not have higher than millisecond precision. |
| `startTime` | string (google-datetime) | Excludes Feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in Feature Store. Timestamp, if present, must not have higher than millisecond precision. |

### `GoogleCloudAiplatformV1beta1ExportFeatureValuesRequestSnapshotExport` fields

| Field | Type | Description |
|---|---|---|
| `snapshotTime` | string (google-datetime) | Exports Feature values as of this timestamp. If not set, retrieve values as of now. Timestamp, if present, must not have higher than millisecond precision. |
| `startTime` | string (google-datetime) | Excludes Feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in Feature Store. Timestamp, if present, must not have higher than millisecond precision. |

### `GoogleCloudAiplatformV1beta1ExportFractionSplit` fields

| Field | Type | Description |
|---|---|---|
| `testFraction` | number (double) | The fraction of the input data that is to be used to evaluate the Model. |
| `trainingFraction` | number (double) | The fraction of the input data that is to be used to train the Model. |
| `validationFraction` | number (double) | The fraction of the input data that is to be used to validate the Model. |

### `GoogleCloudAiplatformV1beta1ExportModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |
| `outputInfo` | GoogleCloudAiplatformV1beta1ExportModelOperationMetadataOutputInfo | Output only. Information further describing the output of this Model export. |

### `GoogleCloudAiplatformV1beta1ExportModelOperationMetadataOutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `artifactOutputUri` | string | Output only. If the Model artifact is being exported to Google Cloud Storage this is the full path of the directory created, into which the Model files are being written to. |
| `imageOutputUri` | string | Output only. If the Model image is being exported to Google Container Registry or Artifact Registry this is the full path of the image created. |

### `GoogleCloudAiplatformV1beta1ExportModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | GoogleCloudAiplatformV1beta1ExportModelRequestOutputConfig | Required. The desired output location and configuration. |

### `GoogleCloudAiplatformV1beta1ExportModelRequestOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `artifactDestination` | GoogleCloudAiplatformV1beta1GcsDestination | The Cloud Storage location where the Model artifact is to be written to. Under the directory given as the destination a new one with name "`model-export--`", where timestamp is in YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 format, will be created. Inside, the Model and any of its supporting files will be written. This field should only be set when the `exportableContent` field of the \[Model.supported_export_formats\] object contains `ARTIFACT`. |
| `exportFormatId` | string | The ID of the format in which the Model must be exported. Each Model lists the export formats it supports. If no value is provided here, then the first from the list of the Model's supported formats is used by default. |
| `imageDestination` | GoogleCloudAiplatformV1beta1ContainerRegistryDestination | The Google Container Registry or Artifact Registry uri where the Model container image will be copied to. This field should only be set when the `exportableContent` field of the \[Model.supported_export_formats\] object contains `IMAGE`. |

### `GoogleCloudAiplatformV1beta1ExportPublisherModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1ExportPublisherModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `destination` | GoogleCloudAiplatformV1beta1GcsDestination | Required. The target where we are exporting the model weights to |

### `GoogleCloudAiplatformV1beta1ExportPublisherModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `destinationUri` | string | The destination uri of the model weights. |
| `publisherModel` | string | The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisher_model}@{version_id}` |

### `GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Exports the TensorboardTimeSeries' data that match the filter expression. |
| `orderBy` | string | Field to use to sort the TensorboardTimeSeries' data. By default, TensorboardTimeSeries' data is returned in a pseudo random order. |
| `pageSize` | integer (int32) | The maximum number of data points to return per page. The default page_size is 1000. Values must be between 1 and 10000. Values above 10000 are coerced to 10000. |
| `pageToken` | string | A page token, received from a previous ExportTensorboardTimeSeriesData call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ExportTensorboardTimeSeriesData must match the call that provided the page token. |

### `GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `timeSeriesDataPoints` | `array<GoogleCloudAiplatformV1beta1TimeSeriesDataPoint>` | The returned time series data points. |

### `GoogleCloudAiplatformV1beta1ExpressProject` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the project was created. |
| `defaultApiKey` | string | Output only. The default API key string of the project. |
| `projectId` | string | Output only. The ID of the project. |
| `projectNumber` | string (int64) | Output only. The number of the project. |
| `region` | string | Output only. The region of the project. |
| `tier` | string enum | Output only. The tier of the project. Values: `TIER_UNSPECIFIED`, `TIER_FREE`, `TIER_PAID`. |

### `GoogleCloudAiplatformV1beta1Extension` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Extension was created. |
| `description` | string | Optional. The description of the Extension. |
| `displayName` | string | Required. The display name of the Extension. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `extensionOperations` | `array<GoogleCloudAiplatformV1beta1ExtensionOperation>` | Output only. Supported operations. |
| `manifest` | GoogleCloudAiplatformV1beta1ExtensionManifest | Required. Manifest of the Extension. |
| `name` | string | Identifier. The resource name of the Extension. |
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1beta1ExtensionPrivateServiceConnectConfig | Optional. The PrivateServiceConnect config for the extension. If specified, the service endpoints associated with the Extension should be registered with private network access in the provided Service Directory (https://cloud.google.com/service-directory/docs/configuring-private-network-access). If the service contains more than one endpoint with a network, the service will arbitrarilty choose one of the endpoints to use for extension execution. |
| `runtimeConfig` | GoogleCloudAiplatformV1beta1RuntimeConfig | Optional. Runtime config controlling the runtime behavior of this Extension. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `toolUseExamples` | `array<GoogleCloudAiplatformV1beta1ToolUseExample>` | Optional. Examples to illustrate the usage of the extension as a tool. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Extension was most recently updated. |

### `GoogleCloudAiplatformV1beta1ExtensionManifest` fields

| Field | Type | Description |
|---|---|---|
| `apiSpec` | GoogleCloudAiplatformV1beta1ExtensionManifestApiSpec | Required. Immutable. The API specification shown to the LLM. |
| `authConfig` | GoogleCloudAiplatformV1beta1AuthConfig | Required. Immutable. Type of auth supported by this extension. |
| `description` | string | Required. The natural language description shown to the LLM. It should describe the usage of the extension, and is essential for the LLM to perform reasoning. e.g., if the extension is a data store, you can let the LLM know what data it contains. |
| `name` | string | Required. Extension name shown to the LLM. The name can be up to 128 characters long. |

### `GoogleCloudAiplatformV1beta1ExtensionManifestApiSpec` fields

| Field | Type | Description |
|---|---|---|
| `openApiGcsUri` | string | Cloud Storage URI pointing to the OpenAPI spec. |
| `openApiYaml` | string | The API spec in Open API standard and YAML format. |

### `GoogleCloudAiplatformV1beta1ExtensionOperation` fields

| Field | Type | Description |
|---|---|---|
| `functionDeclaration` | GoogleCloudAiplatformV1beta1FunctionDeclaration | Output only. Structured representation of a function declaration as defined by the OpenAPI Spec. |
| `operationId` | string | Operation ID that uniquely identifies the operations among the extension. See: "Operation Object" in https://swagger.io/specification/. This field is parsed from the OpenAPI spec. For HTTP extensions, if it does not exist in the spec, we will generate one from the HTTP method and path. |

### `GoogleCloudAiplatformV1beta1ExtensionPrivateServiceConnectConfig` fields

| Field | Type | Description |
|---|---|---|
| `serviceDirectory` | string | Required. The Service Directory resource name in which the service endpoints associated to the extension are registered. Format: `projects/{project_id}/locations/{location_id}/namespaces/{namespace_id}/services/{service_id}` - The Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) should be granted `servicedirectory.viewer` and `servicedirectory.pscAuthorizedService` roles on the resource. |

### `GoogleCloudAiplatformV1beta1ExternalApi` fields

| Field | Type | Description |
|---|---|---|
| `apiAuth` | GoogleCloudAiplatformV1beta1ApiAuth | The authentication config to access the API. Deprecated. Please use auth_config instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `authConfig` (`auth_config` in the description). |
| `apiSpec` | string enum | The API spec that the external API implements. Values: `API_SPEC_UNSPECIFIED`, `SIMPLE_SEARCH`, `ELASTIC_SEARCH`. |
| `authConfig` | GoogleCloudAiplatformV1beta1AuthConfig | The authentication config to access the API. |
| `elasticSearchParams` | GoogleCloudAiplatformV1beta1ExternalApiElasticSearchParams | Parameters for the elastic search API. |
| `endpoint` | string | The endpoint of the external API. The system will call the API at this endpoint to retrieve the data for grounding. Example: https://acme.com:443/search |
| `simpleSearchParams` | GoogleCloudAiplatformV1beta1ExternalApiSimpleSearchParams | Parameters for the simple search API. |

### `GoogleCloudAiplatformV1beta1ExternalApiElasticSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `index` | string | The ElasticSearch index to use. |
| `numHits` | integer (int32) | Optional. Number of hits (chunks) to request. When specified, it is passed to Elasticsearch as the `num_hits` param. |
| `searchTemplate` | string | The ElasticSearch search template to use. |

### `GoogleCloudAiplatformV1beta1ExternalMount` fields

| Field | Type | Description |
|---|---|---|
| `mountPath` | string | Optional. Absolute path in the environment where the directory is mounted. Empty means `/workspace/desktop`. When set, must be `/workspace/{name}`, where `{name}` is 1-63 lowercase letters, digits, `_` or `-`, starts with a letter or digit, and is not one of the names other mounts own under `/workspace`: `skills`, `core`, `memory`, `inputs`, `artifacts`, `deliverables` or `userdata`. |
| `sourcePath` | string | Optional. Absolute path of the folder on the connecting client (the mount source). Interpreted only by the client; the server never resolves it. |

### `GoogleCloudAiplatformV1beta1Fact` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | GoogleCloudAiplatformV1beta1RagChunk | If present, chunk properties. |
| `query` | string | Query that is used to retrieve this fact. |
| `score` | number (double) | If present, according to the underlying Vector DB and the selected metric type, the score can be either the distance or the similarity between the query and the fact and its range depends on the metric type. For example, if the metric type is COSINE_DISTANCE, it represents the distance between the query and the fact. The larger the distance, the less relevant the fact is to the query. The range is \[0, 2\], while 0 means the most relevant and 2 means the least relevant. |
| `summary` | string | If present, the summary/snippet of the fact. |
| `title` | string | If present, it refers to the title of this fact. |
| `uri` | string | If present, this uri links to the source of the fact. |
| `vectorDistance` | number (double) | If present, the distance between the query vector and this fact vector. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1FailedRubric` fields

| Field | Type | Description |
|---|---|---|
| `classificationRationale` | string | The rationale provided by the Loss Analysis Classifier for why this failure maps to this specific Loss Cluster. e.g., "The agent claimed an action without a tool call, matching 'Hallucination of Action'." |
| `rubricId` | string | The unique ID of the rubric (if available from the metric source). Clients use this ID to query the corresponding rubric verdict. |

### `GoogleCloudAiplatformV1beta1FasterDeploymentConfig` fields

| Field | Type | Description |
|---|---|---|
| `fastTryoutEnabled` | boolean | If true, enable fast tryout feature for this deployed model. |

### `GoogleCloudAiplatformV1beta1Feature` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Only applicable for Vertex AI Feature Store (Legacy). Timestamp when this EntityType was created. |
| `description` | string | Description of the Feature. |
| `disableMonitoring` | boolean | Optional. Only applicable for Vertex AI Feature Store (Legacy). If not set, use the monitoring_config defined for the EntityType this Feature belongs to. Only Features with type (Feature.ValueType) BOOL, STRING, DOUBLE or INT64 can enable monitoring. If set to true, all types of data monitoring are disabled despite the config on EntityType. |
| `etag` | string | Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `featureStatsAndAnomaly` | `array<GoogleCloudAiplatformV1beta1FeatureStatsAndAnomaly>` | Output only. Only applicable for Vertex AI Feature Store. The list of historical stats and anomalies. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Features. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one Feature (System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `monitoringConfig` | GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfig | Optional. Only applicable for Vertex AI Feature Store (Legacy). Deprecated: The custom monitoring configuration for this Feature, if not set, use the monitoring_config defined for the EntityType this Feature belongs to. Only Features with type (Feature.ValueType) BOOL, STRING, DOUBLE or INT64 can enable monitoring. If this is populated with FeaturestoreMonitoringConfig.disabled = true, snapshot analysis monitoring is disabled; if FeaturestoreMonitoringConfig.monitoring_interval specified, snapshot analysis monitoring is enabled. Otherwise, snapshot analysis monitoring config is same as the EntityType's this Feature belongs to. |
| `monitoringStats` | `array<GoogleCloudAiplatformV1beta1FeatureStatsAnomaly>` | Output only. Only applicable for Vertex AI Feature Store (Legacy). A list of historical SnapshotAnalysis stats requested by user, sorted by FeatureStatsAnomaly.start_time descending. |
| `monitoringStatsAnomalies` | `array<GoogleCloudAiplatformV1beta1FeatureMonitoringStatsAnomaly>` | Output only. Only applicable for Vertex AI Feature Store (Legacy). The list of historical stats and anomalies with specified objectives. |
| `name` | string | Immutable. Name of the Feature. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` The last part feature is assigned by the client. The feature can be up to 64 characters long and can consist only of ASCII Latin letters A-Z and a-z, underscore(\_), and ASCII digits 0-9 starting with a letter. The value will be unique given an entity type. |
| `pointOfContact` | string | Entity responsible for maintaining this feature. Can be comma separated list of email addresses or URIs. |
| `updateTime` | string (google-datetime) | Output only. Only applicable for Vertex AI Feature Store (Legacy). Timestamp when this EntityType was most recently updated. |
| `valueType` | string enum | Immutable. Only applicable for Vertex AI Feature Store (Legacy). Type of Feature value. Values: `VALUE_TYPE_UNSPECIFIED`, `BOOL`, `BOOL_ARRAY`, `DOUBLE`, `DOUBLE_ARRAY`, `INT64`, `INT64_ARRAY`, `STRING`, `STRING_ARRAY`, `BYTES`, `STRUCT`. |
| `versionColumnName` | string | Only applicable for Vertex AI Feature Store. The name of the BigQuery Table/View column hosting data for this version. If no value is provided, will use feature_id. |

### `GoogleCloudAiplatformV1beta1FeatureGroup` fields

| Field | Type | Description |
|---|---|---|
| `bigQuery` | GoogleCloudAiplatformV1beta1FeatureGroupBigQuery | Indicates that features for this group come from BigQuery Table/View. By default treats the source as a sparse time series source. The BigQuery source table or view must have at least one entity ID column and a column named `feature_timestamp`. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureGroup was created. |
| `description` | string | Optional. Description of the FeatureGroup. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureGroup. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureGroup(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureGroup. Format: `projects/{project}/locations/{location}/featureGroups/{featureGroup}` |
| `serviceAccountEmail` | string | Output only. A Service Account unique to this FeatureGroup. The role bigquery.dataViewer should be granted to this service account to allow Vertex AI Feature Store to access source data while running jobs under this FeatureGroup. |
| `serviceAgentType` | string enum | Optional. Service agent type used during jobs under a FeatureGroup. By default, the Vertex AI Service Agent is used. When using an IAM Policy to isolate this FeatureGroup within a project, a separate service account should be provisioned by setting this field to `SERVICE_AGENT_TYPE_FEATURE_GROUP`. This will generate a separate service account to access the BigQuery source table. Values: `SERVICE_AGENT_TYPE_UNSPECIFIED`, `SERVICE_AGENT_TYPE_PROJECT`, `SERVICE_AGENT_TYPE_FEATURE_GROUP`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this FeatureGroup was last updated. |

### `GoogleCloudAiplatformV1beta1FeatureGroupBigQuery` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudAiplatformV1beta1BigQuerySource | Required. Immutable. The BigQuery source URI that points to either a BigQuery Table or View. |
| `dense` | boolean | Optional. If set, all feature values will be fetched from a single row per unique entityId including nulls. If not set, will collapse all rows for each unique entityId into a singe row with any non-null values if present, if no non-null values are present will sync null. ex: If source has schema `(entity_id, feature_timestamp, f0, f1)` and the following rows: `(e1, 2020-01-01T10:00:00.123Z, 10, 15)` `(e1, 2020-02-01T10:00:00.123Z, 20, null)` If dense is set, `(e1, 20, null)` is synced to online stores. If dense is not set, `(e1, 20, 15)` is synced to online stores. |
| `entityIdColumns` | `array<string>` | Optional. Columns to construct entity_id / row keys. If not provided defaults to `entity_id`. |
| `staticDataSource` | boolean | Optional. Set if the data source is not a time-series. |
| `timeSeries` | GoogleCloudAiplatformV1beta1FeatureGroupBigQueryTimeSeries | Optional. If the source is a time-series source, this can be set to control how downstream sources (ex: FeatureView ) will treat time-series sources. If not set, will treat the source as a time-series source with `feature_timestamp` as timestamp column and no scan boundary. |

### `GoogleCloudAiplatformV1beta1FeatureGroupBigQueryTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `timestampColumn` | string | Optional. Column hosting timestamp values for a time-series source. Will be used to determine the latest `feature_values` for each entity. Optional. If not provided, column named `feature_timestamp` of type `TIMESTAMP` will be used. |

### `GoogleCloudAiplatformV1beta1FeatureMonitor` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureMonitor was created. |
| `description` | string | Optional. Description of the FeatureMonitor. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `featureSelectionConfig` | GoogleCloudAiplatformV1beta1FeatureSelectionConfig | Required. Feature selection config for the FeatureMonitor. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureMonitor. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureMonitor(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureMonitor. Format: `projects/{project}/locations/{location}/featureGroups/{featureGroup}/featureMonitors/{featureMonitor}` |
| `scheduleConfig` | GoogleCloudAiplatformV1beta1ScheduleConfig | Required. Schedule config for the FeatureMonitor. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this FeatureMonitor was last updated. |

### `GoogleCloudAiplatformV1beta1FeatureMonitorJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureMonitorJob was created. Creation of a FeatureMonitorJob means that the job is pending / waiting for sufficient resources but may not have started running yet. |
| `description` | string | Optional. Description of the FeatureMonitor. |
| `driftBaseFeatureMonitorJobId` | string (int64) | Output only. FeatureMonitorJob ID comparing to which the drift is calculated. |
| `driftBaseSnapshotTime` | string (google-datetime) | Output only. Data snapshot time comparing to which the drift is calculated. |
| `featureSelectionConfig` | GoogleCloudAiplatformV1beta1FeatureSelectionConfig | Output only. Feature selection config used when creating FeatureMonitorJob. |
| `finalStatus` | GoogleRpcStatus | Output only. Final status of the FeatureMonitorJob. |
| `jobSummary` | GoogleCloudAiplatformV1beta1FeatureMonitorJobJobSummary | Output only. Summary from the FeatureMonitorJob. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureMonitorJob. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureMonitor(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureMonitorJob. Format: `projects/{project}/locations/{location}/featureGroups/{feature_group}/featureMonitors/{feature_monitor}/featureMonitorJobs/{feature_monitor_job}`. |
| `triggerType` | string enum | Output only. Trigger type of the Feature Monitor Job. Values: `FEATURE_MONITOR_JOB_TRIGGER_UNSPECIFIED`, `FEATURE_MONITOR_JOB_TRIGGER_PERIODIC`, `FEATURE_MONITOR_JOB_TRIGGER_ON_DEMAND`. |

### `GoogleCloudAiplatformV1beta1FeatureMonitorJobJobSummary` fields

| Field | Type | Description |
|---|---|---|
| `featureStatsAndAnomalies` | `array<GoogleCloudAiplatformV1beta1FeatureStatsAndAnomaly>` | Output only. Features and their stats and anomalies |
| `totalSlotMs` | string (int64) | Output only. BigQuery slot milliseconds consumed. |

### `GoogleCloudAiplatformV1beta1FeatureMonitoringStatsAnomaly` fields

| Field | Type | Description |
|---|---|---|
| `featureStatsAnomaly` | GoogleCloudAiplatformV1beta1FeatureStatsAnomaly | Output only. The stats and anomalies generated at specific timestamp. |
| `objective` | string enum | Output only. The objective for each stats. Values: `OBJECTIVE_UNSPECIFIED`, `IMPORT_FEATURE_ANALYSIS`, `SNAPSHOT_ANALYSIS`. |

### `GoogleCloudAiplatformV1beta1FeatureNoiseSigma` fields

| Field | Type | Description |
|---|---|---|
| `noiseSigma` | `array<GoogleCloudAiplatformV1beta1FeatureNoiseSigmaNoiseSigmaForFeature>` | Noise sigma per feature. No noise is added to features that are not set. |

### `GoogleCloudAiplatformV1beta1FeatureNoiseSigmaNoiseSigmaForFeature` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the input feature for which noise sigma is provided. The features are defined in explanation metadata inputs. |
| `sigma` | number (float) | This represents the standard deviation of the Gaussian kernel that will be used to add noise to the feature prior to computing gradients. Similar to noise_sigma but represents the noise added to the current feature. Defaults to 0.1. |

### `GoogleCloudAiplatformV1beta1FeatureOnlineStore` fields

| Field | Type | Description |
|---|---|---|
| `bigtable` | GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtable | Contains settings for the Cloud Bigtable instance that will be created to serve featureValues for all FeatureViews under this FeatureOnlineStore. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureOnlineStore was created. |
| `dedicatedServingEndpoint` | GoogleCloudAiplatformV1beta1FeatureOnlineStoreDedicatedServingEndpoint | Optional. The dedicated serving endpoint for this FeatureOnlineStore, which is different from common Vertex service endpoint. |
| `embeddingManagement` | GoogleCloudAiplatformV1beta1FeatureOnlineStoreEmbeddingManagement | Optional. Deprecated: This field is no longer needed anymore and embedding management is automatically enabled when specifying Optimized storage type. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Customer-managed encryption key spec for data storage. If set, online store will be secured by this key. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureOnlineStore. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureOnlineStore(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureOnlineStore. Format: `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}` |
| `optimized` | GoogleCloudAiplatformV1beta1FeatureOnlineStoreOptimized | Contains settings for the Optimized store that will be created to serve featureValues for all FeatureViews under this FeatureOnlineStore. When choose Optimized storage type, need to set PrivateServiceConnectConfig.enable_private_service_connect to use private endpoint. Otherwise will use public endpoint by default. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. State of the featureOnlineStore. Values: `STATE_UNSPECIFIED`, `STABLE`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this FeatureOnlineStore was last updated. |

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtable` fields

| Field | Type | Description |
|---|---|---|
| `autoScaling` | GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtableAutoScaling | Required. Autoscaling config applied to Bigtable Instance. |
| `bigtableMetadata` | GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtableBigtableMetadata | Output only. Metadata of the Bigtable instance. Output only. |
| `enableDirectBigtableAccess` | boolean | Optional. It true, enable direct access to the Bigtable instance. |
| `zone` | string | Optional. The zone where the underlying Bigtable cluster for the primary Bigtable instance will be provisioned. Only the zone must be provided. For example, only "us-central1-a" should be provided. |

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtableAutoScaling` fields

| Field | Type | Description |
|---|---|---|
| `cpuUtilizationTarget` | integer (int32) | Optional. A percentage of the cluster's CPU capacity. Can be from 10% to 80%. When a cluster's CPU utilization exceeds the target that you have set, Bigtable immediately adds nodes to the cluster. When CPU utilization is substantially lower than the target, Bigtable removes nodes. If not set will default to 50%. |
| `maxNodeCount` | integer (int32) | Required. The maximum number of nodes to scale up to. Must be greater than or equal to min_node_count, and less than or equal to 10 times of 'min_node_count'. |
| `minNodeCount` | integer (int32) | Required. The minimum number of nodes to scale down to. Must be greater than or equal to 1. |

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreBigtableBigtableMetadata` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string | The Cloud Bigtable instance id. |
| `tableId` | string | The Cloud Bigtable table id. |
| `tenantProjectId` | string | Tenant project ID. |

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreDedicatedServingEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1beta1PrivateServiceConnectConfig | Optional. Private service connect config. The private service connection is available only for Optimized storage type, not for embedding management now. If PrivateServiceConnectConfig.enable_private_service_connect set to true, customers will use private service connection to send request. Otherwise, the connection will set to public endpoint. |
| `publicEndpointDomainName` | string | Output only. This field will be populated with the domain name to use for this FeatureOnlineStore |
| `serviceAttachment` | string | Output only. The name of the service attachment resource. Populated if private service connect is enabled and after FeatureViewSync is created. |

### `GoogleCloudAiplatformV1beta1FeatureOnlineStoreEmbeddingManagement` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Immutable. Whether to enable embedding management in this FeatureOnlineStore. It's immutable after creation to ensure the FeatureOnlineStore availability. |

### `GoogleCloudAiplatformV1beta1FeatureSelectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `featureConfigs` | `array<GoogleCloudAiplatformV1beta1FeatureSelectionConfigFeatureConfig>` | Optional. A list of features to be monitored and each feature's drift threshold. |

### `GoogleCloudAiplatformV1beta1FeatureSelectionConfigFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `driftThreshold` | number (double) | Optional. Drift threshold. If calculated difference with baseline data larger than threshold, it will be considered as the feature has drift. If not present, the threshold will be default to 0.3. Must be in range \[0, 1). |
| `featureId` | string | Required. The ID of the feature resource. Final component of the Feature's resource name. |

### `GoogleCloudAiplatformV1beta1FeatureSelector` fields

| Field | Type | Description |
|---|---|---|
| `idMatcher` | GoogleCloudAiplatformV1beta1IdMatcher | Required. Matches Features based on ID. |

### `GoogleCloudAiplatformV1beta1FeatureStatsAndAnomaly` fields

| Field | Type | Description |
|---|---|---|
| `distributionDeviation` | number (double) | Deviation from the current stats to baseline stats. 1. For categorical feature, the distribution distance is calculated by L-inifinity norm. 2. For numerical feature, the distribution distance is calculated by Jensen–Shannon divergence. |
| `driftDetected` | boolean | If set to true, indicates current stats is detected as and comparing with baseline stats. |
| `driftDetectionThreshold` | number (double) | This is the threshold used when detecting drifts, which is set in FeatureMonitor.FeatureSelectionConfig.FeatureConfig.drift_threshold |
| `featureId` | string | Feature Id. |
| `featureMonitorId` | string | The ID of the FeatureMonitor that this FeatureStatsAndAnomaly generated according to. |
| `featureMonitorJobId` | string (int64) | The ID of the FeatureMonitorJob that generated this FeatureStatsAndAnomaly. |
| `featureStats` | any | Feature stats. e.g. histogram buckets. In the format of tensorflow.metadata.v0.DatasetFeatureStatistics. |
| `statsTime` | string (google-datetime) | The timestamp we take snapshot for feature values to generate stats. |

### `GoogleCloudAiplatformV1beta1FeatureStatsAnomaly` fields

| Field | Type | Description |
|---|---|---|
| `anomalyDetectionThreshold` | number (double) | This is the threshold used when detecting anomalies. The threshold can be changed by user, so this one might be different from ThresholdConfig.value. |
| `anomalyUri` | string | Path of the anomaly file for current feature values in Cloud Storage bucket. Format: gs:////anomalies. Example: gs://monitoring_bucket/feature_name/anomalies. Stats are stored as binary format with Protobuf message Anoamlies are stored as binary format with Protobuf message tensorflow.metadata.v0.AnomalyInfo (https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto). |
| `distributionDeviation` | number (double) | Deviation from the current stats to baseline stats. 1. For categorical feature, the distribution distance is calculated by L-inifinity norm. 2. For numerical feature, the distribution distance is calculated by Jensen–Shannon divergence. |
| `endTime` | string (google-datetime) | The end timestamp of window where stats were generated. For objectives where time window doesn't make sense (e.g. Featurestore Snapshot Monitoring), end_time indicates the timestamp of the data used to generate stats (e.g. timestamp we take snapshots for feature values). |
| `score` | number (double) | Feature importance score, only populated when cross-feature monitoring is enabled. For now only used to represent feature attribution score within range \[0, 1\] for ModelDeploymentMonitoringObjectiveType.FEATURE_ATTRIBUTION_SKEW and ModelDeploymentMonitoringObjectiveType.FEATURE_ATTRIBUTION_DRIFT. |
| `startTime` | string (google-datetime) | The start timestamp of window where stats were generated. For objectives where time window doesn't make sense (e.g. Featurestore Snapshot Monitoring), start_time is only used to indicate the monitoring intervals, so it always equals to (end_time - monitoring_interval). |
| `statsUri` | string | Path of the stats file for current feature values in Cloud Storage bucket. Format: gs:////stats. Example: gs://monitoring_bucket/feature_name/stats. Stats are stored as binary format with Protobuf message tensorflow.metadata.v0.FeatureNameStatistics (https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/statistics.proto). |

### `GoogleCloudAiplatformV1beta1FeatureValue` fields

| Field | Type | Description |
|---|---|---|
| `boolArrayValue` | GoogleCloudAiplatformV1beta1BoolArray | A list of bool type feature value. |
| `boolValue` | boolean | Bool type feature value. |
| `bytesValue` | string (byte) | Bytes feature value. |
| `doubleArrayValue` | GoogleCloudAiplatformV1beta1DoubleArray | A list of double type feature value. |
| `doubleValue` | number (double) | Double type feature value. |
| `int64ArrayValue` | GoogleCloudAiplatformV1beta1Int64Array | A list of int64 type feature value. |
| `int64Value` | string (int64) | Int64 feature value. |
| `metadata` | GoogleCloudAiplatformV1beta1FeatureValueMetadata | Metadata of feature value. |
| `stringArrayValue` | GoogleCloudAiplatformV1beta1StringArray | A list of string type feature value. |
| `stringValue` | string | String feature value. |
| `structValue` | GoogleCloudAiplatformV1beta1StructValue | A struct type feature value. |

### `GoogleCloudAiplatformV1beta1FeatureValueDestination` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1beta1BigQueryDestination | Output in BigQuery format. BigQueryDestination.output_uri in FeatureValueDestination.bigquery_destination must refer to a table. |
| `csvDestination` | GoogleCloudAiplatformV1beta1CsvDestination | Output in CSV format. Array Feature value types are not allowed in CSV format. |
| `tfrecordDestination` | GoogleCloudAiplatformV1beta1TFRecordDestination | Output in TFRecord format. Below are the mapping from Feature value type in Featurestore to Feature value type in TFRecord: Value type in Featurestore \| Value type in TFRecord DOUBLE, DOUBLE_ARRAY \| FLOAT_LIST INT64, INT64_ARRAY \| INT64_LIST STRING, STRING_ARRAY, BYTES \| BYTES_LIST true -> byte_string("true"), false -> byte_string("false") BOOL, BOOL_ARRAY (true, false) \| BYTES_LIST |

### `GoogleCloudAiplatformV1beta1FeatureValueList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GoogleCloudAiplatformV1beta1FeatureValue>` | A list of feature values. All of them should be the same data type. |

### `GoogleCloudAiplatformV1beta1FeatureValueMetadata` fields

| Field | Type | Description |
|---|---|---|
| `generateTime` | string (google-datetime) | Feature generation timestamp. Typically, it is provided by user at feature ingestion time. If not, feature store will use the system timestamp when the data is ingested into feature store. Legacy Feature Store: For streaming ingestion, the time, aligned by days, must be no older than five years (1825 days) and no later than one year (366 days) in the future. |

### `GoogleCloudAiplatformV1beta1FeatureView` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySource` | GoogleCloudAiplatformV1beta1FeatureViewBigQuerySource | Optional. Configures how data is supposed to be extracted from a BigQuery source to be loaded onto the FeatureOnlineStore. |
| `bigtableMetadata` | GoogleCloudAiplatformV1beta1FeatureViewBigtableMetadata | Output only. Metadata containing information about the Cloud Bigtable. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this FeatureView was created. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `featureRegistrySource` | GoogleCloudAiplatformV1beta1FeatureViewFeatureRegistrySource | Optional. Configures the features from a Feature Registry source that need to be loaded onto the FeatureOnlineStore. |
| `indexConfig` | GoogleCloudAiplatformV1beta1FeatureViewIndexConfig | Optional. Configuration for index preparation for vector search. It contains the required configurations to create an index from source data, so that approximate nearest neighbor (a.k.a ANN) algorithms search can be performed during online serving. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your FeatureViews. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one FeatureOnlineStore(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Identifier. Name of the FeatureView. Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |
| `optimizedConfig` | GoogleCloudAiplatformV1beta1FeatureViewOptimizedConfig | Optional. Configuration for FeatureView created under Optimized FeatureOnlineStore. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccountEmail` | string | Output only. A Service Account unique to this FeatureView. The role bigquery.dataViewer should be granted to this service account to allow Vertex AI Feature Store to sync data to the online store. |
| `serviceAgentType` | string enum | Optional. Service agent type used during data sync. By default, the Vertex AI Service Agent is used. When using an IAM Policy to isolate this FeatureView within a project, a separate service account should be provisioned by setting this field to `SERVICE_AGENT_TYPE_FEATURE_VIEW`. This will generate a separate service account to access the BigQuery source table. Values: `SERVICE_AGENT_TYPE_UNSPECIFIED`, `SERVICE_AGENT_TYPE_PROJECT`, `SERVICE_AGENT_TYPE_FEATURE_VIEW`. |
| `syncConfig` | GoogleCloudAiplatformV1beta1FeatureViewSyncConfig | Configures when data is to be synced/updated for this FeatureView. At the end of the sync the latest featureValues for each entityId of this FeatureView are made ready for online serving. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this FeatureView was last updated. |
| `vectorSearchConfig` | GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfig | Optional. Deprecated: please use FeatureView.index_config instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `indexConfig` (`index_config` in the description). |
| `vertexRagSource` | GoogleCloudAiplatformV1beta1FeatureViewVertexRagSource | Optional. The Vertex RAG Source that the FeatureView is linked to. |

### `GoogleCloudAiplatformV1beta1FeatureViewBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `entityIdColumns` | `array<string>` | Required. Columns to construct entity_id / row keys. |
| `uri` | string | Required. The BigQuery view URI that will be materialized on each sync trigger based on FeatureView.SyncConfig. |

### `GoogleCloudAiplatformV1beta1FeatureViewBigtableMetadata` fields

| Field | Type | Description |
|---|---|---|
| `readAppProfile` | string | Output only. The Bigtable App Profile to use for reading from Bigtable. |

### `GoogleCloudAiplatformV1beta1FeatureViewDataKey` fields

| Field | Type | Description |
|---|---|---|
| `compositeKey` | GoogleCloudAiplatformV1beta1FeatureViewDataKeyCompositeKey | The actual Entity ID will be composed from this struct. This should match with the way ID is defined in the FeatureView spec. |
| `key` | string | String key to use for lookup. |

### `GoogleCloudAiplatformV1beta1FeatureViewDataKeyCompositeKey` fields

| Field | Type | Description |
|---|---|---|
| `parts` | `array<string>` | Parts to construct Entity ID. Should match with the same ID columns as defined in FeatureView in the same order. |

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataKeyAndFeatureValues` | `array<GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValues>` | Required. The data keys and associated feature values. |

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValues` fields

| Field | Type | Description |
|---|---|---|
| `dataKey` | GoogleCloudAiplatformV1beta1FeatureViewDataKey | The data key. |
| `features` | `array<GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeature>` | List of features to write. |

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeature` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Feature short name. |
| `value` | GoogleCloudAiplatformV1beta1FeatureValue | Feature value. A user provided timestamp may be set in the `FeatureValue.metadata.generate_time` field. |
| `valueAndTimestamp` | GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeatureFeatureValueAndTimestamp | Feature value and timestamp. |

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValuesFeatureFeatureValueAndTimestamp` fields

| Field | Type | Description |
|---|---|---|
| `timestamp` | string (google-datetime) | The feature timestamp to store with this value. If not set, then the Feature Store server will generate a timestamp when it receives the write request. |
| `value` | GoogleCloudAiplatformV1beta1FeatureValue | The feature value. |

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponse` fields

| Field | Type | Description |
|---|---|---|
| `status` | GoogleRpcStatus | Response status for the keys listed in FeatureViewDirectWriteResponse.write_responses. The error only applies to the listed data keys - the stream will remain open for further FeatureOnlineStoreService.FeatureViewDirectWriteRequest requests. Partial failures (e.g. if the first 10 keys of a request fail, but the rest succeed) from a single request may result in multiple responses - there will be one response for the successful request keys and one response for the failing request keys. |
| `writeResponses` | `array<GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponseWriteResponse>` | Details about write for each key. If status is not OK, WriteResponse.data_key will have the key with error, but WriteResponse.online_store_write_time will not be present. |

### `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteResponseWriteResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataKey` | GoogleCloudAiplatformV1beta1FeatureViewDataKey | What key is this write response associated with. |
| `onlineStoreWriteTime` | string (google-datetime) | When the feature values were written to the online store. If FeatureViewDirectWriteResponse.status is not OK, this field is not populated. |

### `GoogleCloudAiplatformV1beta1FeatureViewFeatureRegistrySource` fields

| Field | Type | Description |
|---|---|---|
| `featureGroups` | `array<GoogleCloudAiplatformV1beta1FeatureViewFeatureRegistrySourceFeatureGroup>` | Required. List of features that need to be synced to Online Store. |
| `projectNumber` | string (int64) | Optional. The project number of the parent project of the Feature Groups. |

### `GoogleCloudAiplatformV1beta1FeatureViewFeatureRegistrySourceFeatureGroup` fields

| Field | Type | Description |
|---|---|---|
| `featureGroupId` | string | Required. Identifier of the feature group. |
| `featureIds` | `array<string>` | Required. Identifiers of features under the feature group. |

### `GoogleCloudAiplatformV1beta1FeatureViewIndexConfig` fields

| Field | Type | Description |
|---|---|---|
| `bruteForceConfig` | GoogleCloudAiplatformV1beta1FeatureViewIndexConfigBruteForceConfig | Optional. Configuration options for using brute force search, which simply implements the standard linear search in the database for each query. It is primarily meant for benchmarking and to generate the ground truth for approximate search. |
| `crowdingColumn` | string | Optional. Column of crowding. This column contains crowding attribute which is a constraint on a neighbor list produced by FeatureOnlineStoreService.SearchNearestEntities to diversify search results. If NearestNeighborQuery.per_crowding_attribute_neighbor_count is set to K in SearchNearestEntitiesRequest, it's guaranteed that no more than K entities of the same crowding attribute are returned in the response. |
| `distanceMeasureType` | string enum | Optional. The distance measure used in nearest neighbor search. Values: `DISTANCE_MEASURE_TYPE_UNSPECIFIED`, `SQUARED_L2_DISTANCE`, `COSINE_DISTANCE`, `DOT_PRODUCT_DISTANCE`. |
| `embeddingColumn` | string | Optional. Column of embedding. This column contains the source data to create index for vector search. embedding_column must be set when using vector search. |
| `embeddingDimension` | integer (int32) | Optional. The number of dimensions of the input embedding. |
| `filterColumns` | `array<string>` | Optional. Columns of features that're used to filter vector search results. |
| `treeAhConfig` | GoogleCloudAiplatformV1beta1FeatureViewIndexConfigTreeAHConfig | Optional. Configuration options for the tree-AH algorithm (Shallow tree + Asymmetric Hashing). Please refer to this paper for more details: https://arxiv.org/abs/1908.10396 |

### `GoogleCloudAiplatformV1beta1FeatureViewIndexConfigTreeAHConfig` fields

| Field | Type | Description |
|---|---|---|
| `leafNodeEmbeddingCount` | string (int64) | Optional. Number of embeddings on each leaf node. The default value is 1000 if not set. |

### `GoogleCloudAiplatformV1beta1FeatureViewOptimizedConfig` fields

| Field | Type | Description |
|---|---|---|
| `automaticResources` | GoogleCloudAiplatformV1beta1AutomaticResources | Optional. A description of resources that the FeatureView uses, which to large degree are decided by Vertex AI, and optionally allows only a modest additional configuration. If min_replica_count is not set, the default value is 2. If max_replica_count is not set, the default value is 6. The max allowed replica count is 1000. |

### `GoogleCloudAiplatformV1beta1FeatureViewSync` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when this FeatureViewSync is created. Creation of a FeatureViewSync means that the job is pending / waiting for sufficient resources but may not have started the actual data transfer yet. |
| `finalStatus` | GoogleRpcStatus | Output only. Final status of the FeatureViewSync. |
| `name` | string | Identifier. Name of the FeatureViewSync. Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}/featureViewSyncs/{feature_view_sync}` |
| `runTime` | GoogleTypeInterval | Output only. Time when this FeatureViewSync is finished. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `syncSummary` | GoogleCloudAiplatformV1beta1FeatureViewSyncSyncSummary | Output only. Summary of the sync job. |

### `GoogleCloudAiplatformV1beta1FeatureViewSyncConfig` fields

| Field | Type | Description |
|---|---|---|
| `continuous` | boolean | Optional. If true, syncs the FeatureView in a continuous manner to Online Store. |
| `cron` | string | Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs. To explicitly set a timezone to the cron tab, apply a prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid string from IANA time zone database. For example, "CRON_TZ=America/New_York 1 \* \* \* \*", or "TZ=America/New_York 1 \* \* \* \*". |

### `GoogleCloudAiplatformV1beta1FeatureViewSyncSyncSummary` fields

| Field | Type | Description |
|---|---|---|
| `rowSynced` | string (int64) | Output only. Total number of rows synced. |
| `systemWatermarkTime` | string (google-datetime) | Lower bound of the system time watermark for the sync job. This is only set for continuously syncing feature views. |
| `totalSlot` | string (int64) | Output only. BigQuery slot milliseconds consumed for the sync job. |

### `GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `bruteForceConfig` | GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfigBruteForceConfig | Optional. Configuration options for using brute force search, which simply implements the standard linear search in the database for each query. It is primarily meant for benchmarking and to generate the ground truth for approximate search. |
| `crowdingColumn` | string | Optional. Column of crowding. This column contains crowding attribute which is a constraint on a neighbor list produced by FeatureOnlineStoreService.SearchNearestEntities to diversify search results. If NearestNeighborQuery.per_crowding_attribute_neighbor_count is set to K in SearchNearestEntitiesRequest, it's guaranteed that no more than K entities of the same crowding attribute are returned in the response. |
| `distanceMeasureType` | string enum | Optional. The distance measure used in nearest neighbor search. Values: `DISTANCE_MEASURE_TYPE_UNSPECIFIED`, `SQUARED_L2_DISTANCE`, `COSINE_DISTANCE`, `DOT_PRODUCT_DISTANCE`. |
| `embeddingColumn` | string | Optional. Column of embedding. This column contains the source data to create index for vector search. embedding_column must be set when using vector search. |
| `embeddingDimension` | integer (int32) | Optional. The number of dimensions of the input embedding. |
| `filterColumns` | `array<string>` | Optional. Columns of features that're used to filter vector search results. |
| `treeAhConfig` | GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfigTreeAHConfig | Optional. Configuration options for the tree-AH algorithm (Shallow tree + Asymmetric Hashing). Please refer to this paper for more details: https://arxiv.org/abs/1908.10396 |

### `GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfigTreeAHConfig` fields

| Field | Type | Description |
|---|---|---|
| `leafNodeEmbeddingCount` | string (int64) | Optional. Number of embeddings on each leaf node. The default value is 1000 if not set. |

### `GoogleCloudAiplatformV1beta1FeatureViewVertexRagSource` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpusId` | string (int64) | Optional. The RAG corpus id corresponding to this FeatureView. |
| `uri` | string | Required. The BigQuery view/table URI that will be materialized on each manual sync trigger. The table/view is expected to have the following columns and types at least: - `corpus_id` (STRING, NULLABLE/REQUIRED) - `file_id` (STRING, NULLABLE/REQUIRED) - `chunk_id` (STRING, NULLABLE/REQUIRED) - `chunk_data_type` (STRING, NULLABLE/REQUIRED) - `chunk_data` (STRING, NULLABLE/REQUIRED) - `embeddings` (FLOAT, REPEATED) - `file_original_uri` (STRING, NULLABLE/REQUIRED) |

### `GoogleCloudAiplatformV1beta1Featurestore` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Featurestore was created. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Customer-managed encryption key spec for data storage. If set, both of the online and offline data storage will be secured by this key. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Featurestore. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one Featurestore(System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Output only. Name of the Featurestore. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `onlineServingConfig` | GoogleCloudAiplatformV1beta1FeaturestoreOnlineServingConfig | Optional. Config for online storage resources. The field should not co-exist with the field of `OnlineStoreReplicationConfig`. If both of it and OnlineStoreReplicationConfig are unset, the feature store will not have an online store and cannot be used for online serving. |
| `onlineStorageTtlDays` | integer (int32) | Optional. TTL in days for feature values that will be stored in online serving storage. The Feature Store online storage periodically removes obsolete feature values older than `online_storage_ttl_days` since the feature generation time. Note that `online_storage_ttl_days` should be less than or equal to `offline_storage_ttl_days` for each EntityType under a featurestore. If not set, default to 4000 days |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. State of the featurestore. Values: `STATE_UNSPECIFIED`, `STABLE`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Featurestore was last updated. |

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfig` fields

| Field | Type | Description |
|---|---|---|
| `categoricalThresholdConfig` | GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigThresholdConfig | Threshold for categorical features of anomaly detection. This is shared by all types of Featurestore Monitoring for categorical features (i.e. Features with type (Feature.ValueType) BOOL or STRING). |
| `importFeaturesAnalysis` | GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigImportFeaturesAnalysis | The config for ImportFeatures Analysis Based Feature Monitoring. |
| `numericalThresholdConfig` | GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigThresholdConfig | Threshold for numerical features of anomaly detection. This is shared by all objectives of Featurestore Monitoring for numerical features (i.e. Features with type (Feature.ValueType) DOUBLE or INT64). |
| `snapshotAnalysis` | GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigSnapshotAnalysis | The config for Snapshot Analysis Based Feature Monitoring. |

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigImportFeaturesAnalysis` fields

| Field | Type | Description |
|---|---|---|
| `anomalyDetectionBaseline` | string enum | The baseline used to do anomaly detection for the statistics generated by import features analysis. Values: `BASELINE_UNSPECIFIED`, `LATEST_STATS`, `MOST_RECENT_SNAPSHOT_STATS`, `PREVIOUS_IMPORT_FEATURES_STATS`. |
| `state` | string enum | Whether to enable / disable / inherite default hebavior for import features analysis. Values: `STATE_UNSPECIFIED`, `DEFAULT`, `ENABLED`, `DISABLED`. |

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigSnapshotAnalysis` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | The monitoring schedule for snapshot analysis. For EntityType-level config: unset / disabled = true indicates disabled by default for Features under it; otherwise by default enable snapshot analysis monitoring with monitoring_interval for Features under it. Feature-level config: disabled = true indicates disabled regardless of the EntityType-level config; unset monitoring_interval indicates going with EntityType-level config; otherwise run snapshot analysis monitoring with monitoring_interval regardless of the EntityType-level config. Explicitly Disable the snapshot analysis based monitoring. |
| `monitoringInterval` | string (google-duration) | Configuration of the snapshot analysis based monitoring pipeline running interval. The value is rolled up to full day. If both monitoring_interval_days and the deprecated `monitoring_interval` field are set when creating/updating EntityTypes/Features, monitoring_interval_days will be used. |
| `monitoringIntervalDays` | integer (int32) | Configuration of the snapshot analysis based monitoring pipeline running interval. The value indicates number of days. |
| `stalenessDays` | integer (int32) | Customized export features time window for snapshot analysis. Unit is one day. Default value is 3 weeks. Minimum value is 1 day. Maximum value is 4000 days. |

### `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigThresholdConfig` fields

| Field | Type | Description |
|---|---|---|
| `value` | number (double) | Specify a threshold value that can trigger the alert. 1. For categorical feature, the distribution distance is calculated by L-inifinity norm. 2. For numerical feature, the distribution distance is calculated by Jensen–Shannon divergence. Each feature must have a non-zero threshold if they need to be monitored. Otherwise no alert will be triggered for that feature. |

### `GoogleCloudAiplatformV1beta1FeaturestoreOnlineServingConfig` fields

| Field | Type | Description |
|---|---|---|
| `fixedNodeCount` | integer (int32) | The number of nodes for the online store. The number of nodes doesn't scale automatically, but you can manually update the number of nodes. If set to 0, the featurestore will not have an online store and cannot be used for online serving. |
| `scaling` | GoogleCloudAiplatformV1beta1FeaturestoreOnlineServingConfigScaling | Online serving scaling configuration. Only one of `fixed_node_count` and `scaling` can be set. Setting one will reset the other. |

### `GoogleCloudAiplatformV1beta1FeaturestoreOnlineServingConfigScaling` fields

| Field | Type | Description |
|---|---|---|
| `cpuUtilizationTarget` | integer (int32) | Optional. The cpu utilization that the Autoscaler should be trying to achieve. This number is on a scale from 0 (no utilization) to 100 (total utilization), and is limited between 10 and 80. When a cluster's CPU utilization exceeds the target that you have set, Bigtable immediately adds nodes to the cluster. When CPU utilization is substantially lower than the target, Bigtable removes nodes. If not set or set to 0, default to 50. |
| `maxNodeCount` | integer (int32) | The maximum number of nodes to scale up to. Must be greater than min_node_count, and less than or equal to 10 times of 'min_node_count'. |
| `minNodeCount` | integer (int32) | Required. The minimum number of nodes to scale down to. Must be greater than or equal to 1. |

### `GoogleCloudAiplatformV1beta1FeedbackContext` fields

| Field | Type | Description |
|---|---|---|
| `contextEvents` | `array<GoogleCloudAiplatformV1beta1SessionEvent>` | Optional. The session events from the originating session. |
| `name` | string | Identifier. The resource name. Assigned by the server on create. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/feedbackEntries/{feedback_entry}/feedbackContext` |

### `GoogleCloudAiplatformV1beta1FeedbackEntry` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the entry was created. |
| `customMetadata` | `map<string, string>` | Optional. Additional key-value metadata associated with the feedback. |
| `eventId` | string | Required. The ID of the event within the session that the feedback relates to. |
| `feedbackLabels` | `array<string>` | — |
| `feedbackText` | string | Optional. Qualitative free-form comments provided by the user. |
| `feedbackType` | string enum | Required. The coarse-grained type of feedback provided by the user. Must be set to a value other than `FEEDBACK_TYPE_UNSPECIFIED`. Values: `FEEDBACK_TYPE_UNSPECIFIED`, `THUMBS_UP`, `THUMBS_DOWN`. |
| `name` | string | Identifier. The resource name. Assigned by the server on create. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/feedbackEntries/{feedback_entry}` |
| `sessionId` | string | Required. The ID of the session that the feedback relates to. |
| `source` | string | Optional. The surface that the feedback originated from. |
| `updateTime` | string (google-datetime) | Output only. The time at which the entry was most recently updated. |
| `userId` | string | Optional. A caller-supplied identifier for the user who provided the feedback. The semantics of this field (for example whether it is an opaque token, a hashed value, or a user-visible identifier) are determined by the calling application. |

### `GoogleCloudAiplatformV1beta1FetchEnvironmentIceConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `iceServers` | `array<GoogleCloudAiplatformV1beta1IceServer>` | The servers to pass to the client's RTCPeerConnection as `iceServers`. |

### `GoogleCloudAiplatformV1beta1FetchExamplesRequest` fields

| Field | Type | Description |
|---|---|---|
| `exampleIds` | `array<string>` | Optional. Example IDs to fetch. If both metadata filters and Example IDs are specified, then both ID and metadata filtering will be applied. |
| `pageSize` | integer (int32) | Optional. The maximum number of examples to return. The service may return fewer than this value. If unspecified, at most 100 examples will be returned. |
| `pageToken` | string | Optional. The next_page_token value returned from a previous list ExampleStoreService.FetchExamplesResponse call. |
| `storedContentsExampleFilter` | GoogleCloudAiplatformV1beta1StoredContentsExampleFilter | The metadata filters for StoredContentsExamples. |

### `GoogleCloudAiplatformV1beta1FetchExamplesResponse` fields

| Field | Type | Description |
|---|---|---|
| `examples` | `array<GoogleCloudAiplatformV1beta1Example>` | The examples in the Example Store that satisfy the metadata filters. |
| `nextPageToken` | string | A token, which can be sent as FetchExamplesRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataFormat` | string enum | Optional. Response data format. If not set, FeatureViewDataFormat.KEY_VALUE will be used. Values: `FEATURE_VIEW_DATA_FORMAT_UNSPECIFIED`, `KEY_VALUE`, `PROTO_STRUCT`. |
| `dataKey` | GoogleCloudAiplatformV1beta1FeatureViewDataKey | Optional. The request key to fetch feature values for. |
| `format` | string enum | Specify response data format. If not set, KeyValue format will be used. Deprecated. Use FetchFeatureValuesRequest.data_format. REST JSON field name of the replacement (a separate field with its own type; see its row): `dataFormat` (`data_format` in the description). Values: `FORMAT_UNSPECIFIED`, `KEY_VALUE`, `PROTO_STRUCT`. |
| `id` | string | Simple ID. The whole string will be used as is to identify Entity to fetch feature values for. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataKey` | GoogleCloudAiplatformV1beta1FeatureViewDataKey | The data key associated with this response. Will only be populated for FeatureOnlineStoreService.StreamingFetchFeatureValues RPCs. |
| `keyValues` | GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseFeatureNameValuePairList | Feature values in KeyValue format. |
| `protoStruct` | `map<string, any>` | Feature values in proto Struct format. |

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseFeatureNameValuePairList` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseFeatureNameValuePairListFeatureNameValuePair>` | List of feature names and values. |

### `GoogleCloudAiplatformV1beta1FetchFeatureValuesResponseFeatureNameValuePairListFeatureNameValuePair` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Feature short name. |
| `value` | GoogleCloudAiplatformV1beta1FeatureValue | Feature value. |

### `GoogleCloudAiplatformV1beta1FetchPredictOperationRequest` fields

| Field | Type | Description |
|---|---|---|
| `operationName` | string | Required. The server-assigned name for the operation. |

### `GoogleCloudAiplatformV1beta1FileData` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The display name of the file. Used to provide a label or filename to distinguish files. This field is only returned in `PromptMessage` for prompt management. It is used in the Gemini calls only when server side tools (`code_execution`, `google_search`, and `url_context`) are enabled. |
| `fileUri` | string | Required. The URI of the file in Google Cloud Storage. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `GoogleCloudAiplatformV1beta1FileStatus` fields

| Field | Type | Description |
|---|---|---|
| `errorStatus` | string | Output only. Only when the `state` field is ERROR. |
| `state` | string enum | Output only. RagFile state. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `ERROR`. |

### `GoogleCloudAiplatformV1beta1FilterSplit` fields

| Field | Type | Description |
|---|---|---|
| `testFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to test the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |
| `trainingFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to train the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |
| `validationFilter` | string | Required. A filter on DataItems of the Dataset. DataItems that match this filter are used to validate the Model. A filter with same syntax as the one used in DatasetService.ListDataItems may be used. If a single DataItem is matched by more than one of the FilterSplit filters, then it is assigned to the first set that applies to it in the training, validation, test order. |

### `GoogleCloudAiplatformV1beta1FindNeighborsRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | The ID of the DeployedIndex that will serve the request. This request is sent to a specific IndexEndpoint, as per the IndexEndpoint.network. That IndexEndpoint also has IndexEndpoint.deployed_indexes, and each such index has a DeployedIndex.id field. The value of the field below must equal one of the DeployedIndex.id fields of the IndexEndpoint that is being called for this request. |
| `queries` | `array<GoogleCloudAiplatformV1beta1FindNeighborsRequestQuery>` | The list of queries. |
| `returnFullDatapoint` | boolean | If set to true, the full datapoints (including all vector values and restricts) of the nearest neighbors are returned. Note that returning full datapoint will significantly increase the latency and cost of the query. |

### `GoogleCloudAiplatformV1beta1FindNeighborsRequestQuery` fields

| Field | Type | Description |
|---|---|---|
| `approximateNeighborCount` | integer (int32) | The number of neighbors to find via approximate search before exact reordering is performed. If not set, the default value from scam config is used; if set, this value must be > 0. |
| `datapoint` | GoogleCloudAiplatformV1beta1IndexDatapoint | Required. The datapoint/vector whose nearest neighbors should be searched for. |
| `fractionLeafNodesToSearchOverride` | number (double) | The fraction of the number of leaves to search, set at query time allows user to tune search performance. This value increase result in both search accuracy and latency increase. The value should be between 0.0 and 1.0. If not set or set to 0.0, query uses the default value specified in NearestNeighborSearchConfig.TreeAHConfig.fraction_leaf_nodes_to_search. |
| `neighborCount` | integer (int32) | The number of nearest neighbors to be retrieved from database for each query. If not set, will use the default from the service configuration (https://cloud.google.com/vertex-ai/docs/matching-engine/configuring-indexes#nearest-neighbor-search-config). |
| `perCrowdingAttributeNeighborCount` | integer (int32) | Crowding is a constraint on a neighbor list produced by nearest neighbor search requiring that no more than some value k' of the k neighbors returned have the same value of crowding_attribute. It's used for improving result diversity. This field is the maximum number of matches with the same crowding tag. |
| `rrf` | GoogleCloudAiplatformV1beta1FindNeighborsRequestQueryRRF | Optional. Represents RRF algorithm that combines search results. |

### `GoogleCloudAiplatformV1beta1FindNeighborsRequestQueryRRF` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | Required. Users can provide an alpha value to give more weight to dense vs sparse results. For example, if the alpha is 0, we only return sparse and if the alpha is 1, we only return dense. |

### `GoogleCloudAiplatformV1beta1FindNeighborsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nearestNeighbors` | `array<GoogleCloudAiplatformV1beta1FindNeighborsResponseNearestNeighbors>` | The nearest neighbors of the query datapoints. |

### `GoogleCloudAiplatformV1beta1FindNeighborsResponseNearestNeighbors` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The ID of the query datapoint. |
| `neighbors` | `array<GoogleCloudAiplatformV1beta1FindNeighborsResponseNeighbor>` | All its neighbors. |

### `GoogleCloudAiplatformV1beta1FindNeighborsResponseNeighbor` fields

| Field | Type | Description |
|---|---|---|
| `datapoint` | GoogleCloudAiplatformV1beta1IndexDatapoint | The datapoint of the neighbor. Note that full datapoints are returned only when "return_full_datapoint" is set to true. Otherwise, only the "datapoint_id" and "crowding_tag" fields are populated. |
| `distance` | number (double) | The distance between the neighbor and the dense embedding query. |
| `sparseDistance` | number (double) | The distance between the neighbor and the query sparse_embedding. |

### `GoogleCloudAiplatformV1beta1FlexStart` fields

| Field | Type | Description |
|---|---|---|
| `maxRuntimeDuration` | string (google-duration) | The max duration of the deployment is max_runtime_duration. The deployment will be terminated after the duration. The max_runtime_duration can be set up to 7 days. |

### `GoogleCloudAiplatformV1beta1FluencyInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1FluencyInstance | Required. Fluency instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1FluencySpec | Required. Spec for fluency score metric. |

### `GoogleCloudAiplatformV1beta1FluencyInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |

### `GoogleCloudAiplatformV1beta1FluencyResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for fluency score. |
| `explanation` | string | Output only. Explanation for fluency score. |
| `score` | number (float) | Output only. Fluency score. |

### `GoogleCloudAiplatformV1beta1FluencySpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1FractionSplit` fields

| Field | Type | Description |
|---|---|---|
| `testFraction` | number (double) | The fraction of the input data that is to be used to evaluate the Model. |
| `trainingFraction` | number (double) | The fraction of the input data that is to be used to train the Model. |
| `validationFraction` | number (double) | The fraction of the input data that is to be used to validate the Model. |

### `GoogleCloudAiplatformV1beta1FulfillmentInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1FulfillmentInstance | Required. Fulfillment instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1FulfillmentSpec | Required. Spec for fulfillment score metric. |

### `GoogleCloudAiplatformV1beta1FulfillmentInstance` fields

| Field | Type | Description |
|---|---|---|
| `instruction` | string | Required. Inference instruction prompt to compare prediction with. |
| `prediction` | string | Required. Output of the evaluated model. |

### `GoogleCloudAiplatformV1beta1FulfillmentResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for fulfillment score. |
| `explanation` | string | Output only. Explanation for fulfillment score. |
| `score` | number (float) | Output only. Fulfillment score. |

### `GoogleCloudAiplatformV1beta1FulfillmentSpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1FullFineTunedResources` fields

| Field | Type | Description |
|---|---|---|
| `deploymentType` | string enum | Required. The kind of deployment. Values: `DEPLOYMENT_TYPE_UNSPECIFIED`, `DEPLOYMENT_TYPE_EVAL`, `DEPLOYMENT_TYPE_PROD`. |
| `modelInferenceUnitCount` | integer (int32) | Optional. The number of model inference units to use for this deployment. This can only be specified for DEPLOYMENT_TYPE_PROD. The following table lists the number of model inference units for different model types: \* Gemini 2.5 Flash \* Foundation FMIU: 25 \* Expansion FMIU: 4 \* Gemini 2.5 Pro \* Foundation FMIU: 32 \* Expansion FMIU: 16 \* Veo 3.0 (undistilled) \* Foundation FMIU: 63 \* Expansion FMIU: 7 \* Veo 3.0 (distilled) \* Foundation FMIU: 30 \* Expansion FMIU: 10 |

### `GoogleCloudAiplatformV1beta1FullFineTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `hyperParameters` | GoogleCloudAiplatformV1beta1SupervisedHyperParameters | Optional. Hyperparameters for Full Fine Tuning. |
| `trainingDatasetUri` | string | Required. Training dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |
| `validationDatasetUri` | string | Optional. Validation dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |

### `GoogleCloudAiplatformV1beta1FunctionCall` fields

| Field | Type | Description |
|---|---|---|
| `args` | `map<string, any>` | Optional. The function parameters and values in JSON object format. See FunctionDeclaration.parameters for parameter details. |
| `id` | string | Optional. The unique id of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`. |
| `name` | string | Optional. The name of the function to call. Matches FunctionDeclaration.name. |
| `partialArgs` | `array<GoogleCloudAiplatformV1beta1PartialArg>` | Optional. The partial argument value of the function call. If provided, represents the arguments/fields that are streamed incrementally. |
| `willContinue` | boolean | Optional. Whether this is the last part of the FunctionCall. If true, another partial message for the current FunctionCall is expected to follow. |

### `GoogleCloudAiplatformV1beta1FunctionCallingConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedFunctionNames` | `array<string>` | Optional. Function names to call. Only set when the Mode is ANY. Function names should match FunctionDeclaration.name. With mode set to ANY, model will predict a function call from the set of function names provided. |
| `mode` | string enum | Optional. Function calling mode. Values: `MODE_UNSPECIFIED`, `AUTO`, `ANY`, `NONE`, `VALIDATED`. |
| `streamFunctionCallArguments` | boolean | Optional. When set to true, arguments of a single function call will be streamed out in multiple parts/contents/responses. Partial parameter results will be returned in the `FunctionCall.partial_args` field. |

### `GoogleCloudAiplatformV1beta1FunctionDeclaration` fields

| Field | Type | Description |
|---|---|---|
| `behavior` | string enum | Optional. Specifies the function Behavior. If not specified, the system keeps the current function call behavior. This field is currently only supported by the BidiGenerateContent method. Values: `UNSPECIFIED`, `BLOCKING`, `NON_BLOCKING`. |
| `description` | string | Optional. Description and purpose of the function. Model uses it to decide how and whether to call the function. |
| `name` | string | Required. The name of the function to call. Must start with a letter or an underscore. Must be a-z, A-Z, 0-9, or contain underscores, dots, colons and dashes, with a maximum length of 128. |
| `parameters` | GoogleCloudAiplatformV1beta1Schema | Optional. Describes the parameters to this function in JSON Schema Object format. Reflects the Open API 3.03 Parameter Object. string Key: the name of the parameter. Parameter names are case sensitive. Schema Value: the Schema defining the type used for the parameter. For function with no parameters, this can be left unset. Parameter names must start with a letter or an underscore and must only contain chars a-z, A-Z, 0-9, or underscores with a maximum length of 64. Example with 1 required and 1 optional parameter: type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1 |
| `parametersJsonSchema` | any | Optional. Describes the parameters to the function in JSON Schema format. The schema must describe an object where the properties are the parameters to the function. For example: { "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": \["name", "age"\], "propertyOrdering": \["name", "age"\] } This field is mutually exclusive with `parameters`. |
| `response` | GoogleCloudAiplatformV1beta1Schema | Optional. Describes the output from this function in JSON Schema format. Reflects the Open API 3.03 Response Object. The Schema defines the type used for the response value of the function. |
| `responseJsonSchema` | any | Optional. Describes the output from this function in JSON Schema format. The value specified by the schema is the response value of the function. This field is mutually exclusive with `response`. |

### `GoogleCloudAiplatformV1beta1FunctionResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The id of the function call this response is for. Populated by the client to match the corresponding function call `id`. |
| `name` | string | Required. The name of the function to call. Matches FunctionDeclaration.name and FunctionCall.name. |
| `parts` | `array<GoogleCloudAiplatformV1beta1FunctionResponsePart>` | Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types. |
| `response` | `map<string, any>` | Required. The function response in JSON object format. Use "output" key to specify function output and "error" key to specify error details (if any). If "output" and "error" keys are not specified, then whole "response" is treated as function output. |
| `scheduling` | string enum | Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE. Values: `SCHEDULING_UNSPECIFIED`, `SILENT`, `WHEN_IDLE`, `INTERRUPT`. |

### `GoogleCloudAiplatformV1beta1FunctionResponseBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. Raw bytes. |
| `displayName` | string | Optional. Display name of the blob. Used to provide a label or filename to distinguish blobs, and to reference the blob from `FunctionResponse.response` (for example, via `{"$ref": ""}`). |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `GoogleCloudAiplatformV1beta1FunctionResponseFileData` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. Display name of the file. Used to provide a label or filename to distinguish file data, and to reference the file from `FunctionResponse.response` (for example, via `{"$ref": ""}`). |
| `fileUri` | string | Required. URI. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `GoogleCloudAiplatformV1beta1FunctionResponseMediaResolution` fields

| Field | Type | Description |
|---|---|---|
| `level` | string enum | The tokenization quality used for given media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `MEDIA_RESOLUTION_LOW`, `MEDIA_RESOLUTION_MEDIUM`, `MEDIA_RESOLUTION_HIGH`, `MEDIA_RESOLUTION_ULTRA_HIGH`. |

### `GoogleCloudAiplatformV1beta1FunctionResponsePart` fields

| Field | Type | Description |
|---|---|---|
| `audioMetadata` | GoogleCloudAiplatformV1beta1AudioMetadata | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `documentMetadata` | GoogleCloudAiplatformV1beta1DocumentMediaMetadata | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `fileData` | GoogleCloudAiplatformV1beta1FunctionResponseFileData | URI based data. |
| `inlineData` | GoogleCloudAiplatformV1beta1FunctionResponseBlob | Inline media bytes. |
| `mediaProcessing` | string enum | Optional. The strategy used by the model to process this part's media. This field is only meaningful for video parts (`inline_data` or `file_data` with a video MIME type). Non-video parts ignore this field. Values: `MEDIA_PROCESSING_UNSPECIFIED`, `STATIC`, `AGENTIC`. |
| `mediaResolution` | GoogleCloudAiplatformV1beta1FunctionResponseMediaResolution | Optional. Media resolution for the input media. |
| `spreadsheetMetadata` | GoogleCloudAiplatformV1beta1SpreadsheetMetadata | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `videoMetadata` | GoogleCloudAiplatformV1beta1FunctionResponseVideoMetadata | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |

### `GoogleCloudAiplatformV1beta1FunctionResponseVideoMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to return. If empty, defaults to \[FRAMES, AUDIO\]. Values: `CONTENT_LAYER_UNSPECIFIED`, `FRAMES`, `AUDIO`, `TRANSCRIPT`. |
| `endOffset` | string (google-duration) | Optional. The end offset of the video. |
| `fps` | number (double) | Optional. The frame rate of the video sent to the model. If not specified, the default value is 1.0. The valid range is (0.0, 24.0\]. |
| `startOffset` | string (google-duration) | Optional. The start offset of the video. |

### `GoogleCloudAiplatformV1beta1GatewayConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedProjects` | `array<string>` | Optional. Additional consumer projects permitted to attach their own PSC endpoint to this gateway's ServiceAttachment. This is the "decoupled" mode, where the customer creates the PSC endpoint in a project other than this gateway's `network` project. Each listed project is VPC-SC enforced: it must be within the caller's service perimeter. The owning SemanticGovernancePolicyEngine's own project is always permitted implicitly and need not be listed. Format: `projects/{project}` (ID or number). |
| `dnsRecord` | string | Output only. The fully qualified record name of the created A-record in Cloud DNS. |
| `dnsZoneName` | string | Optional. Name of the private Cloud DNS managed zone in which to create the gateway's A-record. This is the managed zone's own name, not its DNS name: for a zone serving `example.internal.`, this field takes the zone name, such as `my-private-zone`. The zone's DNS name is combined with a generated per-gateway label to form the record's fully qualified name, which must stay within the 255-octet DNS limit. If the full name is too long, gateway provisioning fails when it attempts to create the DNS record. |
| `ipAddress` | string | Output only. The private IP address of the PSC endpoint. |
| `network` | string | Optional. The URI of the network resource where PSC-E will be provisioned. if not provided `default` network will be used. Format: projects/{project}/global/networks/{network} |
| `pscEndpoint` | string | Output only. The self-link or name of the Private Service Connect endpoint forwarding rule. |
| `state` | string enum | Output only. The state of the Gateway configuration. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `ACTIVE`, `DEPROVISIONING`, `INACTIVE`, `FAILED`. |
| `subnetwork` | string | Optional. The URI of the subnetwork resource where PSC-E will be provisioned. if not provided `default` subnet will be used from the same {location} Format: projects/{project}/regions/{region}/subnetworks/{subnetwork} |

### `GoogleCloudAiplatformV1beta1GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUriPrefix` | string | Required. Google Cloud Storage URI to output directory. If the uri doesn't end with '/', a '/' will be automatically appended. The directory is created if it doesn't exist. |

### `GoogleCloudAiplatformV1beta1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `uris` | `array<string>` | Required. Google Cloud Storage URI(-s) to the input file(s). May contain wildcards. For more information on wildcards, see https://cloud.google.com/storage/docs/wildcards. |

### `GoogleCloudAiplatformV1beta1GdcConfig` fields

| Field | Type | Description |
|---|---|---|
| `zone` | string | GDC zone. A cluster will be designated for the Vertex AI workload in this zone. |

### `GoogleCloudAiplatformV1beta1GeminiAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `geminiAgent` | string | Required. The resource name of the Gemini Agent. Format: `projects/{project}/locations/{location}/agents/{agent}`. For example: `projects/123/locations/us-central1/agents/my-agent`. |

### `GoogleCloudAiplatformV1beta1GeminiExample` fields

| Field | Type | Description |
|---|---|---|
| `cachedContent` | string | Optional. The name of the cached content used as context to serve the prediction. Note: only used in explicit caching, where users can have control over caching (e.g. what content to cache) and enjoy guaranteed cost savings. Format: `projects/{project}/locations/{location}/cachedContents/{cachedContent}` |
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Required. The content of the current conversation with the model. For single-turn queries, this is a single instance. For multi-turn queries, this is a repeated field that contains conversation history + latest request. |
| `generationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Optional. Generation config. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. It is used for billing and reporting only. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `model` | string | Optional. The fully qualified name of the publisher model or tuned model endpoint to use. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Tuned model endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `modelArmorConfig` | GoogleCloudAiplatformV1beta1ModelArmorConfig | Optional. Settings for prompt and response sanitization using the Model Armor service. If supplied, safety_settings must not be supplied. |
| `safetySettings` | `array<GoogleCloudAiplatformV1beta1SafetySetting>` | Optional. Per request settings for blocking unsafe content. Enforced on GenerateContentResponse.candidates. |
| `systemInstruction` | GoogleCloudAiplatformV1beta1Content | Optional. The user provided system instructions for the model. Note: only text should be used in parts and content in each part will be in a separate paragraph. |
| `toolConfig` | GoogleCloudAiplatformV1beta1ToolConfig | Optional. Tool config. This config is shared for all tools provided in the request. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. A list of `Tools` the model may use to generate the next response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudAiplatformV1beta1FetchExamplesResponse` ends with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1ExternalApi.apiAuth`, `GoogleCloudAiplatformV1beta1FeatureView.vectorSearchConfig` and `GoogleCloudAiplatformV1beta1FetchFeatureValuesRequest.format` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudAiplatformV1beta1FeatureStatsAnomaly.anomalyUri`, `GoogleCloudAiplatformV1beta1FeatureStatsAnomaly.statsUri`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1ExternalApi.apiAuth` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Please use auth_config instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `authConfig` (`auth_config` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1Fact.vectorDistance` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1Feature.monitoringConfig` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: The custom monitoring configuration for this Feature, if not set, use the monitoring_config defined for the EntityType this Feature belongs to."
- Deprecated: `GoogleCloudAiplatformV1beta1FeatureOnlineStore.embeddingManagement` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: This field is no longer needed anymore and embedding management is automatically enabled when specifying Optimized storage type."
- Deprecated: `GoogleCloudAiplatformV1beta1FeatureOnlineStoreEmbeddingManagement` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: This sub message is no longer needed anymore and embedding management is automatically enabled when specifying Optimized storage type."
- Deprecated: `GoogleCloudAiplatformV1beta1FeatureView.vectorSearchConfig` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: please use FeatureView.index_config instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `indexConfig` (`index_config` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1FeatureViewVectorSearchConfig` (the schema; its Discovery description). Replacement or status stated in the description: "Use IndexConfig instead."
- Deprecated: `GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfigSnapshotAnalysis.monitoringInterval` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1FetchFeatureValuesRequest.format` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use FetchFeatureValuesRequest.data_format." REST JSON field name of the replacement (a separate field with its own type; see its row): `dataFormat` (`data_format` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1FetchFeatureValuesRequest.id` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)
- Not confirmed: the `displayName` descriptions of `GoogleCloudAiplatformV1beta1FunctionResponseBlob` and `GoogleCloudAiplatformV1beta1FunctionResponseFileData` give the reference as `{"$ref": ""}`, with an empty value in the Discovery document. The Discovery document drops angle-bracket placeholders of the source comments, so the value may be missing here; do not send an empty `$ref`, and check the product documentation for the value.

## Related

- [README.md](./README.md)
