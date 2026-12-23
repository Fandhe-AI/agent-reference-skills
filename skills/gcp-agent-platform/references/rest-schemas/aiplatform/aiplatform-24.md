---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 24/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetection`

- A TrainingJob that trains and uploads an AutoML Image Object Detection Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentation`

- A TrainingJob that trains and uploads an AutoML Image Segmentation Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTables`

- A TrainingJob that trains and uploads an AutoML Tables Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformation`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationAutoTransformation`

- Training pipeline will infer the proper transformation based on the statistic of dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalArrayTransformation`

- Treats the column as categorical array and performs following transformation functions. \* For each element in the array, convert the category name to a dictionary lookup index and generate an embedding for each index. Combine the embedding of all elements into a single embedding using the mean. \* Empty arrays treated as an embedding of zeroes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalTransformation`

- Training pipeline will perform following transformation functions. \* The categorical string as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index. \* Categories that appear less than 5 times in the training dataset are treated as the "unknown" category. The "unknown" category gets its own special lookup index and resulting embedding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation`

- Treats the column as numerical array and performs following transformation functions. \* All transformations for Numerical types applied to the average of the all elements. \* The average of empty arrays is treated as zero.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* A boolean value that indicates whether the value is valid.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation`

- Treats the column as text array and performs following transformation functions. \* Concatenate all text values in the array into a single text value using a space (" ") as a delimiter, and then treat the result as a single text value. Apply the transformations for Text columns. \* Empty arrays treated as an empty text.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Tokenize text to words. Convert each words to a dictionary lookup index and generate an embedding for each index. Combine the embedding of all elements into a single embedding using the mean. \* Tokenization is based on unicode script boundaries. \* Missing values get their own lookup index and resulting embedding. \* Stop-words receive no special treatment and are not removed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the \* timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesMetadata`

- Model metadata specific to AutoML Tables.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextClassification`

- A TrainingJob that trains and uploads an AutoML Text Classification Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextClassificationInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextExtraction`

- A TrainingJob that trains and uploads an AutoML Text Extraction Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextExtractionInputs`

- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextSentiment`

- A TrainingJob that trains and uploads an AutoML Text Sentiment Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextSentimentInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoActionRecognition`

- A TrainingJob that trains and uploads an AutoML Video Action Recognition Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoActionRecognitionInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoClassification`

- A TrainingJob that trains and uploads an AutoML Video Classification Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoClassificationInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoObjectTracking`

- A TrainingJob that trains and uploads an AutoML Video ObjectTracking Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoObjectTrackingInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter`

- A wrapper class which contains the tunable parameters in an AutoML Image training job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionCustomJobMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionCustomTask`

- A TrainingJob that trains a custom code Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig`

- Configuration for exporting test set predictions to a BigQuery table.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHierarchyConfig`

- Configuration that defines the hierarchical relationship of time series and parameters for hierarchical forecasting strategies.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningJobMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningJobSpec`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningTask`

- A TrainingJob that tunes Hypererparameters of a custom code Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecasting`

- A TrainingJob that trains and uploads an AutoML Forecasting Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsGranularity`

- A duration of time expressed in time granularity units.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformation`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationAutoTransformation`

- Training pipeline will infer the proper transformation based on the statistic of dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationCategoricalTransformation`

- Training pipeline will perform following transformation functions. \* The categorical string as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index. \* Categories that appear less than 5 times in the training dataset are treated as the "unknown" category. The "unknown" category gets its own special lookup index and resulting embedding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingMetadata`

- Model metadata specific to Seq2Seq Plus Forecasting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecasting`

- A TrainingJob that trains and uploads an AutoML Forecasting Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputs`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsGranularity`

- A duration of time expressed in time granularity units.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformation`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationAutoTransformation`

- Training pipeline will infer the proper transformation based on the statistic of dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationCategoricalTransformation`

- Training pipeline will perform following transformation functions. \* The categorical string as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index. \* Categories that appear less than 5 times in the training dataset are treated as the "unknown" category. The "unknown" category gets its own special lookup index and resulting embedding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingMetadata`

- Model metadata specific to TFT Forecasting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionWindowConfig`

- Config that contains the strategy used to generate sliding windows in time series training. A window is a series of rows that comprise the context up to the time of prediction, and the horizon following. The corresponding row for each window marks the start of the forecast horizon. Each window is used as an input example for training/evaluation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVertex`

- Represents a 2D point in the image. Vertex coordinates are normalized to be relative to the original image dimensions and range from 0 to 1. The origin of the coordinate system (0,0) is the top-left corner of the image. x increases to the right, and y increases to the bottom.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVideoActionRecognitionAnnotation`

- Annotation details specific to video action recognition.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVideoClassificationAnnotation`

- Annotation details specific to video classification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVideoDataItem`

- Payload of Video DataItem.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVideoDatasetMetadata`

- The metadata of Datasets that contain Video DataItems.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVideoObjectTrackingAnnotation`

- Annotation details specific to video object tracking.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVisualInspectionClassificationLabelSavedQueryMetadata`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SchemaVisualInspectionMaskSavedQueryMetadata`

- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1SearchAgentsResponse`

- Response message for AgentService.SearchAgents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchDataItemsResponse`

- Response message for DatasetService.SearchDataItems.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchEntryPoint`

- An entry point for displaying Google Search results. A `SearchEntryPoint` is populated when the grounding source for a model's response is Google Search. It provides information that you can use to display the search results in your application.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchExamplesRequest`

- Request message for ExampleStoreService.SearchExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchExamplesResponse`

- Response message for ExampleStoreService.SearchExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchExamplesResponseSimilarExample`

- The result of the similar example.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchFeaturesResponse`

- Response message for FeaturestoreService.SearchFeatures.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchMigratableResourcesRequest`

- Request message for MigrationService.SearchMigratableResources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponse`

- Response message for MigrationService.SearchMigratableResources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesRequest`

- Request message for JobService.SearchModelDeploymentMonitoringStatsAnomalies.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesRequestStatsAnomaliesObjective`

- Stats requested for specific objective.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponse`

- Response message for JobService.SearchModelDeploymentMonitoringStatsAnomalies.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsRequest`

- Request message for ModelMonitoringService.SearchModelMonitoringAlerts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponse`

- Response message for ModelMonitoringService.SearchModelMonitoringAlerts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsFilter`

- Filter for searching ModelMonitoringStats.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsFilterTabularStatsFilter`

- Tabular statistics filter.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsRequest`

- Request message for ModelMonitoringService.SearchModelMonitoringStats.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponse`

- Response message for ModelMonitoringService.SearchModelMonitoringStats.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchNearestEntitiesRequest`

- The request message for FeatureOnlineStoreService.SearchNearestEntities.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SearchNearestEntitiesResponse`

- Response message for FeatureOnlineStoreService.SearchNearestEntities
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SecretEnvVar`

- Represents an environment variable where the value is a secret in Cloud Secret Manager.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SecretRef`

- Reference to a secret stored in the Cloud Secret Manager that will provide the value for this environment variable.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Segment`

- A segment of the content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SemanticGovernancePolicy`

- Represents a governance policy applied to a specific Agent and optionally a specific Tool within that Agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngine`

- Define a singleton SemanticGovernancePolicyEngine resource under a project and location.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SemanticGovernancePolicyMcpTool`

- Represents a governance policy applied to MCP tools used by an Agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SendEnvironmentIceCandidatesRequest`

- Request for TaskService.SendEnvironmentIceCandidates.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SendEnvironmentIceCandidatesResponse`

- Response for TaskService.SendEnvironmentIceCandidates.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1SendEnvironmentSdpOfferRequest`

- Request for TaskService.SendEnvironmentSdpOffer.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SendEnvironmentSdpOfferResponse`

- Response for TaskService.SendEnvironmentSdpOffer.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ServiceAccountSpec`

- Configuration for the use of custom service account to run the workloads.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ServingProfile`

- Configures the serving behavior for a resource-less GenAI serving.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ServingProfileCmekConfig`

- Configuration for Customer-Managed Encryption Keys (CMEK).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Session`

- A session contains a set of actions between users and Vertex agents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SessionEvent`

- An event represents a message from either the user or agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateRequest`

- Request message for NotebookService.SetDefaultNotebookRuntimeTemplate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateResponse`

- Response message for NotebookService.SetDefaultNotebookRuntimeTemplate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SetPublisherModelConfigRequest`

- Request message for EndpointService.SetPublisherModelConfig.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SharePointSources`

- The SharePointSources to pass to ImportRagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SharePointSourcesSharePointSource`

- An individual SharePointSource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ShieldedVmConfig`

- A set of Shielded Instance options. See Images using supported Shielded VM features (https://cloud.google.com/compute/docs/instances/modifying-shielded-vm).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SignUpRequest`

- Request message for ExpressModeService.SignUp.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SingleReinforcementTuningRewardConfig`

- SingleReinforcementTuningRewardConfig defines a single reward function configuration for RL tuning. Each reward calculation/evaluation consists of two stages: 1. Stage 1: Parses the part of information important from sample response via regex extract, or simply takes the sample response unmodified. 2. Stage 2: Calls the configured reward scorer to compute the reward.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Skill`

- A skill.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SkillRevision`

- A revision of a Skill.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SlackSource`

- The Slack source for the ImportRagFilesRequest.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SlackSourceSlackChannels`

- SlackChannels contains the Slack channels and corresponding access token.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SlackSourceSlackChannelsSlackChannel`

- SlackChannel contains the Slack channel ID and the time range to import.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SmoothGradConfig`

- Config for SmoothGrad approximation of gradients. When enabled, the gradients are approximated by averaging the gradients from noisy samples in the vicinity of the inputs. Adding noise can help improve the computed gradients. Refer to this paper for more details: https://arxiv.org/pdf/1706.03825.pdf
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpeakerVoiceConfig`

- Configuration for a single speaker in a multi-speaker setup.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpecialistPool`

- SpecialistPool represents customers' own workforce to work on their data labeling jobs. It includes a group of specialist managers and workers. Managers are responsible for managing the workers in this pool as well as customers' data labeling jobs associated with this pool. Customers create specialist pool as well as start data labeling jobs on Cloud, managers and workers handle the jobs using CrowdCompute console.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpeculativeDecodingSpec`

- Configuration for Speculative Decoding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpeculativeDecodingSpecDraftModelSpeculation`

- Draft model speculation works by using the smaller model to generate candidate tokens for speculative decoding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpeculativeDecodingSpecNgramSpeculation`

- N-Gram speculation works by trying to find matching tokens in the previous prompt sequence and use those as speculation for generating new tokens.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpeechConfig`

- Configuration for speech generation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpeechMetadata`

- Structured Metadata Sub-Message for Part
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SpreadsheetMetadata`

- Metadata describes the input spreadsheet content. Set this in `Part.spreadsheet_metadata` or `FunctionResponsePart.spreadsheet_metadata` when `inline_data` or `file_data` contains a spreadsheet to configure static spreadsheet preprocessing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StartNotebookRuntimeOperationMetadata`

- Metadata information for NotebookService.StartNotebookRuntime.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StartNotebookRuntimeRequest`

- Request message for NotebookService.StartNotebookRuntime.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1SteerTaskRequest`

- Request for TaskService.SteerTask.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SteerTaskRequestTriggerNow`

- Fires an immediate execution of a scheduled task. Carries no fields yet; it is a message so that trigger-specific options can be added later without a breaking change.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1SteerTaskResponse`

- Response for TaskService.SteerTask.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpec`

- Spec for a configurable multi-step LLM autorater. This spec runs an optional `AgentData` preprocessor followed by an ordered list of LLM steps, where each step can reference the outputs of earlier steps. To evaluate a multi-agent system at the system, main-agent, or sub-agent level, use one spec per level with a different `preprocessor`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecAgentDataPreprocessor`

- Preprocessing applied to an `AgentData` trace before any step runs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecCodePreprocessorConfig`

- Custom Python preprocessing of an `AgentData` trace.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecFilterPreprocessorConfig`

- Config-driven preprocessing of an `AgentData` trace.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecFilterPreprocessorConfigTraceCompressionConfig`

- Compression for long traces.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecStep`

- A single step in the pipeline. The step calls the judge model with its `prompt_template`, parses the responses with `response_parser_config`, and stores the result for later steps.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StopNotebookRuntimeRequest`

- Request message for NotebookService.StopNotebookRuntime.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1StopTrialRequest`

- Request message for VizierService.StopTrial.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1StoredContentsExample`

- A ContentsExample to be used with GenerateContent alongside information required for storage and retrieval with Example Store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StoredContentsExampleFilter`

- The metadata filters that will be used to remove or fetch StoredContentsExamples. If a field is unspecified, then no filtering for that field will be applied.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StoredContentsExampleParameters`

- The metadata filters that will be used to search StoredContentsExamples. If a field is unspecified, then no filtering for that field will be applied
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StoredContentsExampleParametersContentSearchKey`

- The chat history to use to generate the search key for retrieval.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StoredContentsExampleSearchKeyGenerationMethod`

- Options for generating the search key from the conversation history.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StoredContentsExampleSearchKeyGenerationMethodLastEntry`

- Configuration for using only the last entry of the conversation history as the search key.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1StratifiedSplit`

- Assigns input data to the training, validation, and test sets so that the distribution of values found in the categorical column (as specified by the `key` field) is mirrored within each split. The fraction values determine the relative sizes of the splits. For example, if the specified column has three values, with 50% of the rows having value "A", 25% value "B", and 25% value "C", and the split fractions are specified as 80/10/10, then the training set will constitute 80% of the training data, with about 50% of the training set rows having the value "A" for the specified column, about 25% having the value "B", and about 25% having the value "C". Only the top 500 occurring values are used; any values not in the top 500 values are randomly assigned to a split. If less than three rows contain a specific value, those rows are randomly assigned. Supported only for tabular Datasets.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest`

- Request message for ReasoningEngineExecutionService.StreamQueryReasoningEngine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StreamRawPredictRequest`

- Request message for PredictionService.StreamRawPredict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesRequest`

- Request message for FeatureOnlineStoreService.StreamingFetchFeatureValues. For the entities requested, all features under the requested feature view will be returned.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesResponse`

- Response message for FeatureOnlineStoreService.StreamingFetchFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StreamingPredictRequest`

- Request message for PredictionService.StreamingPredict. The first message must contain endpoint field and optionally input. The subsequent messages must contain input.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StreamingPredictResponse`

- Response message for PredictionService.StreamingPredict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StreamingReadFeatureValuesRequest`

- Request message for FeaturestoreOnlineServingService.StreamingReadFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StringArray`

- A list of string values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StructFieldValue`

- One field of a Struct (or object) type feature value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StructValue`

- Struct (or object) type feature value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StructuredMemoryConfig`

- Represents configuration for organizing structured memories for a particular scope.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StructuredMemoryConfigSchemaConfig`

- Schema configuration for structured memories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Study`

- A message representing a Study.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StudySpec`

- Represents specification of a Study.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StudySpecConvexAutomatedStoppingSpec`

- Configuration for ConvexAutomatedStoppingSpec. When there are enough completed trials (configured by min_measurement_count), for pending trials with enough measurements and steps, the policy first computes an overestimate of the objective value at max_num_steps according to the slope of the incomplete objective value curve. No prediction can be made if the curve is completely flat. If the overestimation is worse than the best objective value of the completed trials, this pending trial will be early-stopped, but a last measurement will be added to the pending trial with max_num_steps and predicted objective value from the autoregression model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StudySpecConvexStopConfig`

- Configuration for ConvexStopPolicy.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1StudySpecDecayCurveAutomatedStoppingSpec`

- The decay curve automated stopping rule builds a Gaussian Process Regressor to predict the final objective value of a Trial based on the already completed Trials and the intermediate measurements of the current Trial. Early stopping is requested for the current Trial if there is very low probability to exceed the optimal value found so far.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationInputs`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "baseModelId": "string",
  "budgetMilliNodeHours": "string (int64)",
  "disableEarlyStopping": "boolean",
  "modelType": "string enum",
  "multiLabel": "boolean",
  "tunableParameter": "GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter",
  "uptrainBaseModelId": "string"
}
```

### Example `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationInputs` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "baseModelId": "",
  "budgetMilliNodeHours": "0",
  "disableEarlyStopping": false,
  "modelType": "MODEL_TYPE_UNSPECIFIED",
  "multiLabel": false,
  "tunableParameter": {},
  "uptrainBaseModelId": ""
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationInputs` fields

| Field | Type | Description |
|---|---|---|
| `baseModelId` | string | The ID of the `base` model. If it is specified, the new model will be trained based on the `base` model. Otherwise, the new model will be trained from scratch. The `base` model must be in the same Project and Location as the new Model to train, and have the same modelType. |
| `budgetMilliNodeHours` | string (int64) | The training budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The actual metadata.costMilliNodeHours will be equal or less than this value. If further model training ceases to provide any improvements, it will stop without using the full budget and the metadata.successfulStopReason will be `model-converged`. Note, node_hour = actual_hour \* number_of_nodes_involved. For modelType `cloud`(default), the budget must be between 8,000 and 800,000 milli node hours, inclusive. The default value is 192,000 which represents one day in wall time, considering 8 nodes are used. For model types `mobile-tf-low-latency-1`, `mobile-tf-versatile-1`, `mobile-tf-high-accuracy-1`, the training budget must be between 1,000 and 100,000 milli node hours, inclusive. The default value is 24,000 which represents one day in wall time on a single node that is used. |
| `disableEarlyStopping` | boolean | Use the entire training budget. This disables the early stopping feature. When false the early stopping feature is enabled, which means that AutoML Image Classification might stop training before the entire training budget has been used. |
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `CLOUD_1`, `MOBILE_TF_LOW_LATENCY_1`, `MOBILE_TF_VERSATILE_1`, `MOBILE_TF_HIGH_ACCURACY_1`, `EFFICIENTNET`, `MAXVIT`, `VIT`, `COCA`. |
| `multiLabel` | boolean | If false, a single-label (multi-class) Model will be trained (i.e. assuming that for each image just up to one annotation may be applicable). If true, a multi-label Model will be trained (i.e. assuming that for each image multiple annotations may be applicable). |
| `tunableParameter` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter | Trainer type for Vision TrainRequest. |
| `uptrainBaseModelId` | string | The ID of `base` model for upTraining. If it is specified, the new model will be upTrained based on the `base` model for upTraining. Otherwise, the new model will be trained from scratch. The `base` model for upTraining must be in the same Project and Location as the new Model to train, and have the same modelType. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageClassificationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `costMilliNodeHours` | string (int64) | The actual training cost of creating this model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed inputs.budgetMilliNodeHours. |
| `successfulStopReason` | string enum | For successful job completions, this is the reason why the job has finished. Values: `SUCCESSFUL_STOP_REASON_UNSPECIFIED`, `BUDGET_REACHED`, `MODEL_CONVERGED`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetection` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionMetadata | The metadata information |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionInputs` fields

| Field | Type | Description |
|---|---|---|
| `budgetMilliNodeHours` | string (int64) | The training budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The actual metadata.costMilliNodeHours will be equal or less than this value. If further model training ceases to provide any improvements, it will stop without using the full budget and the metadata.successfulStopReason will be `model-converged`. Note, node_hour = actual_hour \* number_of_nodes_involved. For modelType `cloud`(default), the budget must be between 20,000 and 900,000 milli node hours, inclusive. The default value is 216,000 which represents one day in wall time, considering 9 nodes are used. For model types `mobile-tf-low-latency-1`, `mobile-tf-versatile-1`, `mobile-tf-high-accuracy-1` the training budget must be between 1,000 and 100,000 milli node hours, inclusive. The default value is 24,000 which represents one day in wall time on a single node that is used. |
| `disableEarlyStopping` | boolean | Use the entire training budget. This disables the early stopping feature. When false the early stopping feature is enabled, which means that AutoML Image Object Detection might stop training before the entire training budget has been used. |
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD_HIGH_ACCURACY_1`, `CLOUD_LOW_LATENCY_1`, `CLOUD_1`, `MOBILE_TF_LOW_LATENCY_1`, `MOBILE_TF_VERSATILE_1`, `MOBILE_TF_HIGH_ACCURACY_1`, `CLOUD_STREAMING_1`, `SPINENET`, `YOLO`. |
| `tunableParameter` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter | Trainer type for Vision TrainRequest. |
| `uptrainBaseModelId` | string | The ID of `base` model for upTraining. If it is specified, the new model will be upTrained based on the `base` model for upTraining. Otherwise, the new model will be trained from scratch. The `base` model for upTraining must be in the same Project and Location as the new Model to train, and have the same modelType. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageObjectDetectionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `costMilliNodeHours` | string (int64) | The actual training cost of creating this model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed inputs.budgetMilliNodeHours. |
| `successfulStopReason` | string enum | For successful job completions, this is the reason why the job has finished. Values: `SUCCESSFUL_STOP_REASON_UNSPECIFIED`, `BUDGET_REACHED`, `MODEL_CONVERGED`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentation` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationInputs` fields

| Field | Type | Description |
|---|---|---|
| `baseModelId` | string | The ID of the `base` model. If it is specified, the new model will be trained based on the `base` model. Otherwise, the new model will be trained from scratch. The `base` model must be in the same Project and Location as the new Model to train, and have the same modelType. |
| `budgetMilliNodeHours` | string (int64) | The training budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The actual metadata.costMilliNodeHours will be equal or less than this value. If further model training ceases to provide any improvements, it will stop without using the full budget and the metadata.successfulStopReason will be `model-converged`. Note, node_hour = actual_hour \* number_of_nodes_involved. Or actual_wall_clock_hours = train_budget_milli_node_hours / (number_of_nodes_involved \* 1000) For modelType `cloud-high-accuracy-1`(default), the budget must be between 20,000 and 2,000,000 milli node hours, inclusive. The default value is 192,000 which represents one day in wall time (1000 milli \* 24 hours \* 8 nodes). |
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD_HIGH_ACCURACY_1`, `CLOUD_LOW_ACCURACY_1`, `MOBILE_TF_LOW_LATENCY_1`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlImageSegmentationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `costMilliNodeHours` | string (int64) | The actual training cost of creating this model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed inputs.budgetMilliNodeHours. |
| `successfulStopReason` | string enum | For successful job completions, this is the reason why the job has finished. Values: `SUCCESSFUL_STOP_REASON_UNSPECIFIED`, `BUDGET_REACHED`, `MODEL_CONVERGED`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTables` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputs` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the Tables training pipeline. |
| `disableEarlyStopping` | boolean | Use the entire training budget. This disables the early stopping feature. By default, the early stopping feature is enabled, which means that AutoML Tables might stop training before the entire training budget has been used. |
| `exportEvaluatedDataItemsConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig | Configuration for exporting test set predictions to a BigQuery table. If this configuration is absent, then the export is not performed. |
| `optimizationObjective` | string | Objective function the model is optimizing towards. The training process creates a model that maximizes/minimizes the value of the objective function over the validation set. The supported optimization objectives depend on the prediction type. If the field is not set, a default objective function is used. classification (binary): "maximize-au-roc" (default) - Maximize the area under the receiver operating characteristic (ROC) curve. "minimize-log-loss" - Minimize log loss. "maximize-au-prc" - Maximize the area under the precision-recall curve. "maximize-precision-at-recall" - Maximize precision for a specified recall value. "maximize-recall-at-precision" - Maximize recall for a specified precision value. classification (multi-class): "minimize-log-loss" (default) - Minimize log loss. regression: "minimize-rmse" (default) - Minimize root-mean-squared error (RMSE). "minimize-mae" - Minimize mean-absolute error (MAE). "minimize-rmsle" - Minimize root-mean-squared log error (RMSLE). |
| `optimizationObjectivePrecisionValue` | number (float) | Required when optimization_objective is "maximize-recall-at-precision". Must be between 0 and 1, inclusive. |
| `optimizationObjectiveRecallValue` | number (float) | Required when optimization_objective is "maximize-precision-at-recall". Must be between 0 and 1, inclusive. |
| `predictionType` | string | The type of prediction the Model is to produce. "classification" - Predict one out of multiple target values is picked for each row. "regression" - Predict a value based on its relation to other values. This type is available only to columns that contain semantically numeric values, i.e. integers or floating point number, even if stored as e.g. strings. |
| `targetColumn` | string | The column name of the target column that the model is to predict. |
| `trainBudgetMilliNodeHours` | string (int64) | Required. The train budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The training cost of the model will not exceed this budget. The final cost will be attempted to be close to the budget, though may end up being (even) noticeably smaller - at the backend's discretion. This especially may happen when further model training ceases to provide any improvements. If the budget is set to a value known to be insufficient to train a model for the given dataset, the training won't be attempted and will error. The train budget must be between 1,000 and 72,000 milli node hours, inclusive. |
| `transformations` | `array<GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformation>` | Each transformation will apply transform function to given input column. And the result will be used for training. When creating transformation for BigQuery Struct column, the column should be flattened using "." as the delimiter. |
| `weightColumnName` | string | Column name that should be used as the weight column. Higher values in this column give more importance to the row during model training. The column must have numeric values between 0 and 10000 inclusively; 0 means the row is ignored for training. If weight column field is not set, then all rows are assumed to have equal weight of 1. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformation` fields

| Field | Type | Description |
|---|---|---|
| `auto` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationAutoTransformation | — |
| `categorical` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalTransformation | — |
| `numeric` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation | — |
| `repeatedCategorical` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalArrayTransformation | — |
| `repeatedNumeric` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation | — |
| `repeatedText` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation | — |
| `text` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation | — |
| `timestamp` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationAutoTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationCategoricalTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTablesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDataItemsBigqueryUri` | string | BigQuery destination uri for exported evaluated examples. |
| `trainCostMilliNodeHours` | string (int64) | Output only. The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextClassification` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextClassificationInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextClassificationInputs` fields

| Field | Type | Description |
|---|---|---|
| `multiLabel` | boolean | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextExtraction` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextExtractionInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextSentiment` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextSentimentInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlTextSentimentInputs` fields

| Field | Type | Description |
|---|---|---|
| `sentimentMax` | integer (int32) | A sentiment is expressed as an integer ordinal, where higher value means a more positive sentiment. The range of sentiments that will be used is between 0 and sentimentMax (inclusive on both ends), and all the values in the range must be represented in the dataset before a model can be created. Only the Annotations with this sentimentMax will be used for training. sentimentMax value must be between 1 and 10 (inclusive). |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoActionRecognition` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoActionRecognitionInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoActionRecognitionInputs` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `MOBILE_VERSATILE_1`, `MOBILE_JETSON_VERSATILE_1`, `MOBILE_CORAL_VERSATILE_1`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoClassification` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoClassificationInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoClassificationInputs` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `MOBILE_VERSATILE_1`, `MOBILE_JETSON_VERSATILE_1`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoObjectTracking` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoObjectTrackingInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutoMlVideoObjectTrackingInputs` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `MOBILE_VERSATILE_1`, `MOBILE_CORAL_VERSATILE_1`, `MOBILE_CORAL_LOW_LATENCY_1`, `MOBILE_JETSON_VERSATILE_1`, `MOBILE_JETSON_LOW_LATENCY_1`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter` fields

| Field | Type | Description |
|---|---|---|
| `checkpointName` | string | Optional. An unique name of pretrained model checkpoint provided in model garden, it will be mapped to a GCS location internally. |
| `datasetConfig` | `map<string, string>` | Customizable dataset settings, used in the `model_garden_trainer`. |
| `studySpec` | GoogleCloudAiplatformV1beta1StudySpec | Optioinal. StudySpec of hyperparameter tuning job. Required for `model_garden_trainer`. |
| `trainerConfig` | `map<string, string>` | Customizable trainer settings, used in the `model_garden_trainer`. |
| `trainerType` | string enum | — Values: `TRAINER_TYPE_UNSPECIFIED`, `AUTOML_TRAINER`, `MODEL_GARDEN_TRAINER`. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionCustomJobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `backingCustomJob` | string | The resource name of the CustomJob that has been created to carry out this custom task. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionCustomTask` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1CustomJobSpec | The input parameters of this CustomTask. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionCustomJobMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig` fields

| Field | Type | Description |
|---|---|---|
| `destinationBigqueryUri` | string | URI of desired destination BigQuery table. Expected format: `bq://{project_id}:{dataset_id}:{table}` If not specified, then results are exported to the following auto-created BigQuery table: `{project_id}:export_evaluated_examples_{model_name}_{yyyy_MM_dd'T'HH_mm_ss_SSS'Z'}.evaluated_examples` |
| `overrideExistingTable` | boolean | If true and an export destination is specified, then the contents of the destination are overwritten. Otherwise, if the export destination already exists, then the export operation fails. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHierarchyConfig` fields

| Field | Type | Description |
|---|---|---|
| `groupColumns` | `array<string>` | A list of time series attribute column names that define the time series hierarchy. Only one level of hierarchy is supported, ex. 'region' for a hierarchy of stores or 'department' for a hierarchy of products. If multiple columns are specified, time series will be grouped by their combined values, ex. ('blue', 'large') for 'color' and 'size', up to 5 columns are accepted. If no group columns are specified, all time series are considered to be part of the same group. |
| `groupTemporalTotalWeight` | number (double) | The weight of the loss for predictions aggregated over both the horizon and time series in the same hierarchy group. |
| `groupTotalWeight` | number (double) | The weight of the loss for predictions aggregated over time series in the same group. |
| `temporalTotalWeight` | number (double) | The weight of the loss for predictions aggregated over the horizon for a single time series. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningJobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `backingHyperparameterTuningJob` | string | The resource name of the HyperparameterTuningJob that has been created to carry out this HyperparameterTuning task. |
| `bestTrialBackingCustomJob` | string | The resource name of the CustomJob that has been created to run the best Trial of this HyperparameterTuning task. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningJobSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxFailedTrialCount` | integer (int32) | The number of failed Trials that need to be seen before failing the HyperparameterTuningJob. If set to 0, Vertex AI decides how many Trials must fail before the whole job fails. |
| `maxTrialCount` | integer (int32) | The desired total number of Trials. |
| `parallelTrialCount` | integer (int32) | The desired number of Trials to run in parallel. |
| `studySpec` | GoogleCloudAiplatformV1beta1StudySpec | Study configuration of the HyperparameterTuningJob. |
| `trialJobSpec` | GoogleCloudAiplatformV1beta1CustomJobSpec | The spec of a trial job. The same spec applies to the CustomJobs created in all the trials. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningTask` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningJobSpec | The input parameters of this HyperparameterTuningTask. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHyperparameterTuningJobMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecasting` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputs` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the time series forcasting training. |
| `availableAtForecastColumns` | `array<string>` | Names of columns that are available and provided when a forecast is requested. These columns contain information for the given entity (identified by the time_series_identifier_column column) that is known at forecast. For example, predicted weather for a specific day. |
| `contextWindow` | string (int64) | The amount of time into the past training and prediction data is used for model training and prediction respectively. Expressed in number of units defined by the `data_granularity` field. |
| `dataGranularity` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsGranularity | Expected difference in time granularity between rows in the data. |
| `exportEvaluatedDataItemsConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig | Configuration for exporting test set predictions to a BigQuery table. If this configuration is absent, then the export is not performed. |
| `forecastHorizon` | string (int64) | The amount of time into the future for which forecasted values for the target are returned. Expressed in number of units defined by the `data_granularity` field. |
| `hierarchyConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHierarchyConfig | Configuration that defines the hierarchical relationship of time series and parameters for hierarchical forecasting strategies. |
| `holidayRegions` | `array<string>` | The geographical region based on which the holiday effect is applied in modeling by adding holiday categorical array feature that include all holidays matching the date. This option only allowed when data_granularity is day. By default, holiday effect modeling is disabled. To turn it on, specify the holiday region using this option. |
| `optimizationObjective` | string | Objective function the model is optimizing towards. The training process creates a model that optimizes the value of the objective function over the validation set. The supported optimization objectives: \* "minimize-rmse" (default) - Minimize root-mean-squared error (RMSE). \* "minimize-mae" - Minimize mean-absolute error (MAE). \* "minimize-rmsle" - Minimize root-mean-squared log error (RMSLE). \* "minimize-rmspe" - Minimize root-mean-squared percentage error (RMSPE). \* "minimize-wape-mae" - Minimize the combination of weighted absolute percentage error (WAPE) and mean-absolute-error (MAE). \* "minimize-quantile-loss" - Minimize the quantile loss at the quantiles defined in `quantiles`. \* "minimize-mape" - Minimize the mean absolute percentage error. |
| `quantiles` | `array<number (double)>` | Quantiles to use for minimize-quantile-loss `optimization_objective`. Up to 5 quantiles are allowed of values between 0 and 1, exclusive. Required if the value of optimization_objective is minimize-quantile-loss. Represents the percent quantiles to use for that objective. Quantiles must be unique. |
| `targetColumn` | string | The name of the column that the Model is to predict values for. This column must be unavailable at forecast. |
| `timeColumn` | string | The name of the column that identifies time order in the time series. This column must be available at forecast. |
| `timeSeriesAttributeColumns` | `array<string>` | Column names that should be used as attribute columns. The value of these columns does not vary as a function of time. For example, store ID or item color. |
| `timeSeriesIdentifierColumn` | string | The name of the column that identifies the time series. |
| `trainBudgetMilliNodeHours` | string (int64) | Required. The train budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The training cost of the model will not exceed this budget. The final cost will be attempted to be close to the budget, though may end up being (even) noticeably smaller - at the backend's discretion. This especially may happen when further model training ceases to provide any improvements. If the budget is set to a value known to be insufficient to train a model for the given dataset, the training won't be attempted and will error. The train budget must be between 1,000 and 72,000 milli node hours, inclusive. |
| `transformations` | `array<GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformation>` | Each transformation will apply transform function to given input column. And the result will be used for training. When creating transformation for BigQuery Struct column, the column should be flattened using "." as the delimiter. |
| `unavailableAtForecastColumns` | `array<string>` | Names of columns that are unavailable when a forecast is requested. This column contains information for the given entity (identified by the time_series_identifier_column) that is unknown before the forecast For example, actual weather on a given day. |
| `validationOptions` | string | Validation options for the data validation component. The available options are: \* "fail-pipeline" - default, will validate against the validation and fail the pipeline if it fails. \* "ignore-validation" - ignore the results of the validation and continue |
| `weightColumn` | string | Column name that should be used as the weight column. Higher values in this column give more importance to the row during model training. The column must have numeric values between 0 and 10000 inclusively; 0 means the row is ignored for training. If weight column field is not set, then all rows are assumed to have equal weight of 1. This column must be available at forecast. |
| `windowConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionWindowConfig | Config containing strategy for generating sliding windows. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsGranularity` fields

| Field | Type | Description |
|---|---|---|
| `quantity` | string (int64) | The number of granularity_units between data points in the training data. If `granularity_unit` is `minute`, can be 1, 5, 10, 15, or 30. For all other values of `granularity_unit`, must be 1. |
| `unit` | string | The time granularity unit of this time period. The supported units are: \* "minute" \* "hour" \* "day" \* "week" \* "month" \* "year" |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformation` fields

| Field | Type | Description |
|---|---|---|
| `auto` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationAutoTransformation | — |
| `categorical` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationCategoricalTransformation | — |
| `numeric` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationNumericTransformation | — |
| `text` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTextTransformation | — |
| `timestamp` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTimestampTransformation | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationAutoTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationCategoricalTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDataItemsBigqueryUri` | string | BigQuery destination uri for exported evaluated examples. |
| `trainCostMilliNodeHours` | string (int64) | Output only. The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecasting` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingMetadata | The metadata information. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputs` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the time series forcasting training. |
| `availableAtForecastColumns` | `array<string>` | Names of columns that are available and provided when a forecast is requested. These columns contain information for the given entity (identified by the time_series_identifier_column column) that is known at forecast. For example, predicted weather for a specific day. |
| `contextWindow` | string (int64) | The amount of time into the past training and prediction data is used for model training and prediction respectively. Expressed in number of units defined by the `data_granularity` field. |
| `dataGranularity` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsGranularity | Expected difference in time granularity between rows in the data. |
| `exportEvaluatedDataItemsConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig | Configuration for exporting test set predictions to a BigQuery table. If this configuration is absent, then the export is not performed. |
| `forecastHorizon` | string (int64) | The amount of time into the future for which forecasted values for the target are returned. Expressed in number of units defined by the `data_granularity` field. |
| `hierarchyConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionHierarchyConfig | Configuration that defines the hierarchical relationship of time series and parameters for hierarchical forecasting strategies. |
| `holidayRegions` | `array<string>` | The geographical region based on which the holiday effect is applied in modeling by adding holiday categorical array feature that include all holidays matching the date. This option only allowed when data_granularity is day. By default, holiday effect modeling is disabled. To turn it on, specify the holiday region using this option. |
| `optimizationObjective` | string | Objective function the model is optimizing towards. The training process creates a model that optimizes the value of the objective function over the validation set. The supported optimization objectives: \* "minimize-rmse" (default) - Minimize root-mean-squared error (RMSE). \* "minimize-mae" - Minimize mean-absolute error (MAE). \* "minimize-rmsle" - Minimize root-mean-squared log error (RMSLE). \* "minimize-rmspe" - Minimize root-mean-squared percentage error (RMSPE). \* "minimize-wape-mae" - Minimize the combination of weighted absolute percentage error (WAPE) and mean-absolute-error (MAE). \* "minimize-quantile-loss" - Minimize the quantile loss at the quantiles defined in `quantiles`. \* "minimize-mape" - Minimize the mean absolute percentage error. |
| `quantiles` | `array<number (double)>` | Quantiles to use for minimize-quantile-loss `optimization_objective`. Up to 5 quantiles are allowed of values between 0 and 1, exclusive. Required if the value of optimization_objective is minimize-quantile-loss. Represents the percent quantiles to use for that objective. Quantiles must be unique. |
| `targetColumn` | string | The name of the column that the Model is to predict values for. This column must be unavailable at forecast. |
| `timeColumn` | string | The name of the column that identifies time order in the time series. This column must be available at forecast. |
| `timeSeriesAttributeColumns` | `array<string>` | Column names that should be used as attribute columns. The value of these columns does not vary as a function of time. For example, store ID or item color. |
| `timeSeriesIdentifierColumn` | string | The name of the column that identifies the time series. |
| `trainBudgetMilliNodeHours` | string (int64) | Required. The train budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The training cost of the model will not exceed this budget. The final cost will be attempted to be close to the budget, though may end up being (even) noticeably smaller - at the backend's discretion. This especially may happen when further model training ceases to provide any improvements. If the budget is set to a value known to be insufficient to train a model for the given dataset, the training won't be attempted and will error. The train budget must be between 1,000 and 72,000 milli node hours, inclusive. |
| `transformations` | `array<GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformation>` | Each transformation will apply transform function to given input column. And the result will be used for training. When creating transformation for BigQuery Struct column, the column should be flattened using "." as the delimiter. |
| `unavailableAtForecastColumns` | `array<string>` | Names of columns that are unavailable when a forecast is requested. This column contains information for the given entity (identified by the time_series_identifier_column) that is unknown before the forecast For example, actual weather on a given day. |
| `validationOptions` | string | Validation options for the data validation component. The available options are: \* "fail-pipeline" - default, will validate against the validation and fail the pipeline if it fails. \* "ignore-validation" - ignore the results of the validation and continue |
| `weightColumn` | string | Column name that should be used as the weight column. Higher values in this column give more importance to the row during model training. The column must have numeric values between 0 and 10000 inclusively; 0 means the row is ignored for training. If weight column field is not set, then all rows are assumed to have equal weight of 1. This column must be available at forecast. |
| `windowConfig` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionWindowConfig | Config containing strategy for generating sliding windows. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsGranularity` fields

| Field | Type | Description |
|---|---|---|
| `quantity` | string (int64) | The number of granularity_units between data points in the training data. If `granularity_unit` is `minute`, can be 1, 5, 10, 15, or 30. For all other values of `granularity_unit`, must be 1. |
| `unit` | string | The time granularity unit of this time period. The supported units are: \* "minute" \* "hour" \* "day" \* "week" \* "month" \* "year" |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformation` fields

| Field | Type | Description |
|---|---|---|
| `auto` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationAutoTransformation | — |
| `categorical` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationCategoricalTransformation | — |
| `numeric` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationNumericTransformation | — |
| `text` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTextTransformation | — |
| `timestamp` | GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTimestampTransformation | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationAutoTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationCategoricalTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionTftForecastingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDataItemsBigqueryUri` | string | BigQuery destination uri for exported evaluated examples. |
| `trainCostMilliNodeHours` | string (int64) | Output only. The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `GoogleCloudAiplatformV1beta1SchemaTrainingjobDefinitionWindowConfig` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | Name of the column that should be used to generate sliding windows. The column should contain either booleans or string booleans; if the value of the row is True, generate a sliding window with the horizon starting at that row. The column will not be used as a feature in training. |
| `maxCount` | string (int64) | Maximum number of windows that should be generated across all time series. |
| `strideLength` | string (int64) | Stride length used to generate input examples. Within one time series, every {$STRIDE_LENGTH} rows will be used to generate a sliding window. |

### `GoogleCloudAiplatformV1beta1SchemaVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (double) | X coordinate of the vertex, normalized to \[0.0, 1.0\]. |
| `y` | number (double) | Y coordinate of the vertex, normalized to \[0.0, 1.0\]. |

### `GoogleCloudAiplatformV1beta1SchemaVideoActionRecognitionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `timeSegment` | GoogleCloudAiplatformV1beta1SchemaTimeSegment | This Annotation applies to the time period represented by the TimeSegment. If it's not set, the Annotation applies to the whole video. |

### `GoogleCloudAiplatformV1beta1SchemaVideoClassificationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `timeSegment` | GoogleCloudAiplatformV1beta1SchemaTimeSegment | This Annotation applies to the time period represented by the TimeSegment. If it's not set, the Annotation applies to the whole video. |

### `GoogleCloudAiplatformV1beta1SchemaVideoDataItem` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Required. Google Cloud Storage URI points to the original video in user's bucket. The video is up to 50 GB in size and up to 3 hour in duration. |
| `mimeType` | string | Output only. The mime type of the content of the video. Only the videos in below listed mime types are supported. Supported mime_type: - video/mp4 - video/avi - video/quicktime |

### `GoogleCloudAiplatformV1beta1SchemaVideoDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataItemSchemaUri` | string | Points to a YAML file stored on Google Cloud Storage describing payload of the Video DataItems that belong to this Dataset. |
| `gcsBucket` | string | Google Cloud Storage Bucket name that contains the blob data of this Dataset. |

### `GoogleCloudAiplatformV1beta1SchemaVideoObjectTrackingAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `instanceId` | string (int64) | The instance of the object, expressed as a positive integer. Used to track the same object across different frames. |
| `timeOffset` | string (google-duration) | A time (frame) of a video to which this annotation pertains. Represented as the duration since the video's start. |
| `xMax` | number (double) | The rightmost coordinate of the bounding box. |
| `xMin` | number (double) | The leftmost coordinate of the bounding box. |
| `yMax` | number (double) | The bottommost coordinate of the bounding box. |
| `yMin` | number (double) | The topmost coordinate of the bounding box. |

### `GoogleCloudAiplatformV1beta1SchemaVisualInspectionClassificationLabelSavedQueryMetadata` fields

| Field | Type | Description |
|---|---|---|
| `multiLabel` | boolean | Whether or not the classification label is multi_label. |

### `GoogleCloudAiplatformV1beta1SearchAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<GoogleCloudAiplatformV1beta1Agent>` | The agents matching the request. |
| `nextPageToken` | string | A token to retrieve the next page of results. |

### `GoogleCloudAiplatformV1beta1SearchDataItemsResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataItemViews` | `array<GoogleCloudAiplatformV1beta1DataItemView>` | The DataItemViews read. |
| `nextPageToken` | string | A token to retrieve next page of results. Pass to SearchDataItemsRequest.page_token to obtain that page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1SearchEntryPoint` fields

| Field | Type | Description |
|---|---|---|
| `renderedContent` | string | Optional. An HTML snippet that can be embedded in a web page or an application's webview. This snippet displays a search result, including the title, URL, and a brief description of the search result. |
| `sdkBlob` | string (byte) | Optional. A base64-encoded JSON object that contains a list of search queries and their corresponding search URLs. This information can be used to build a custom search UI. |

### `GoogleCloudAiplatformV1beta1SearchExamplesRequest` fields

| Field | Type | Description |
|---|---|---|
| `storedContentsExampleParameters` | GoogleCloudAiplatformV1beta1StoredContentsExampleParameters | The parameters of StoredContentsExamples to be searched. |
| `topK` | string (int64) | Optional. The number of similar examples to return. |

### `GoogleCloudAiplatformV1beta1SearchExamplesResponse` fields

| Field | Type | Description |
|---|---|---|
| `results` | `array<GoogleCloudAiplatformV1beta1SearchExamplesResponseSimilarExample>` | The results of searching for similar examples. |

### `GoogleCloudAiplatformV1beta1SearchExamplesResponseSimilarExample` fields

| Field | Type | Description |
|---|---|---|
| `example` | GoogleCloudAiplatformV1beta1Example | The example that is similar to the searched query. |
| `similarityScore` | number (float) | The similarity score of this example. |

### `GoogleCloudAiplatformV1beta1SearchFeaturesResponse` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudAiplatformV1beta1Feature>` | The Features matching the request. Fields returned: \* `name` \* `description` \* `labels` \* `create_time` \* `update_time` |
| `nextPageToken` | string | A token, which can be sent as SearchFeaturesRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1SearchMigratableResourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter for your search. You can use the following types of filters: \* Resource type filters. The following strings filter for a specific type of MigratableResource: \* `ml_engine_model_version:*` \* `automl_model:*` \* `automl_dataset:*` \* `data_labeling_dataset:*` \* "Migrated or not" filters. The following strings filter for resources that either have or have not already been migrated: \* `last_migrate_time:*` filters for migrated resources. \* `NOT last_migrate_time:*` filters for not yet migrated resources. |
| `pageSize` | integer (int32) | The standard page size. The default and maximum value is 100. |
| `pageToken` | string | The standard page token. |

### `GoogleCloudAiplatformV1beta1SearchMigratableResourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `migratableResources` | `array<GoogleCloudAiplatformV1beta1MigratableResource>` | All migratable resources that can be migrated to the location specified in the request. |
| `nextPageToken` | string | The standard next-page token. The migratable_resources may not fill page_size in SearchMigratableResourcesRequest even when there are subsequent pages. |

### `GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | Required. The DeployedModel ID of the \[ModelDeploymentMonitoringObjectiveConfig.deployed_model_id\]. |
| `endTime` | string (google-datetime) | The latest timestamp of stats being generated. If not set, indicates feching stats till the latest possible one. |
| `featureDisplayName` | string | The feature display name. If specified, only return the stats belonging to this feature. Format: ModelMonitoringStatsAnomalies.FeatureHistoricStatsAnomalies.feature_display_name, example: "user_destination". |
| `objectives` | `array<GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesRequestStatsAnomaliesObjective>` | Required. Objectives of the stats to retrieve. |
| `pageSize` | integer (int32) | The standard list page size. |
| `pageToken` | string | A page token received from a previous JobService.SearchModelDeploymentMonitoringStatsAnomalies call. |
| `startTime` | string (google-datetime) | The earliest timestamp of stats being generated. If not set, indicates fetching stats till the earliest possible one. |

### `GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesRequestStatsAnomaliesObjective` fields

| Field | Type | Description |
|---|---|---|
| `topFeatureCount` | integer (int32) | If set, all attribution scores between SearchModelDeploymentMonitoringStatsAnomaliesRequest.start_time and SearchModelDeploymentMonitoringStatsAnomaliesRequest.end_time are fetched, and page token doesn't take effect in this case. Only used to retrieve attribution score for the top Features which has the highest attribution score in the latest monitoring run. |
| `type` | string enum | — Values: `MODEL_DEPLOYMENT_MONITORING_OBJECTIVE_TYPE_UNSPECIFIED`, `RAW_FEATURE_SKEW`, `RAW_FEATURE_DRIFT`, `FEATURE_ATTRIBUTION_SKEW`, `FEATURE_ATTRIBUTION_DRIFT`. |

### `GoogleCloudAiplatformV1beta1SearchModelDeploymentMonitoringStatsAnomaliesResponse` fields

| Field | Type | Description |
|---|---|---|
| `monitoringStats` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringStatsAnomalies>` | Stats retrieved for requested objectives. There are at most 1000 ModelMonitoringStatsAnomalies.FeatureHistoricStatsAnomalies.prediction_stats in the response. |
| `nextPageToken` | string | The page token that can be used by the next JobService.SearchModelDeploymentMonitoringStatsAnomalies call. |

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsRequest` fields

| Field | Type | Description |
|---|---|---|
| `alertTimeInterval` | GoogleTypeInterval | If non-empty, returns the alerts in this time interval. |
| `modelMonitoringJob` | string | If non-empty, returns the alerts of this model monitoring job. |
| `objectiveType` | string | If non-empty, returns the alerts of this objective type. Supported monitoring objectives: `raw-feature-drift` `prediction-output-drift` `feature-attribution` |
| `pageSize` | integer (int32) | The standard list page size. |
| `pageToken` | string | A page token received from a previous ModelMonitoringService.SearchModelMonitoringAlerts call. |
| `statsName` | string | If non-empty, returns the alerts of this stats_name. |

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringAlertsResponse` fields

| Field | Type | Description |
|---|---|---|
| `modelMonitoringAlerts` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringAlert>` | Alerts retrieved for the requested objectives. Sorted by alert time descendingly. |
| `nextPageToken` | string | The page token that can be used by the next ModelMonitoringService.SearchModelMonitoringAlerts call. |
| `totalNumberAlerts` | string (int64) | The total number of alerts retrieved by the requested objectives. |

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsFilter` fields

| Field | Type | Description |
|---|---|---|
| `tabularStatsFilter` | GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsFilterTabularStatsFilter | Tabular statistics filter. |

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsFilterTabularStatsFilter` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string | Specify the algorithm type used for distance calculation, eg: jensen_shannon_divergence, l_infinity. |
| `modelMonitoringJob` | string | From a particular monitoring job. |
| `modelMonitoringSchedule` | string | From a particular monitoring schedule. |
| `objectiveType` | string | One of the supported monitoring objectives: `raw-feature-drift` `prediction-output-drift` `feature-attribution` |
| `statsName` | string | If not specified, will return all the stats_names. |

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsRequest` fields

| Field | Type | Description |
|---|---|---|
| `pageSize` | integer (int32) | The standard list page size. |
| `pageToken` | string | A page token received from a previous ModelMonitoringService.SearchModelMonitoringStats call. |
| `statsFilter` | GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsFilter | Filter for search different stats. |
| `timeInterval` | GoogleTypeInterval | The time interval for which results should be returned. |

### `GoogleCloudAiplatformV1beta1SearchModelMonitoringStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `monitoringStats` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringStats>` | Stats retrieved for requested objectives. |
| `nextPageToken` | string | The page token that can be used by the next ModelMonitoringService.SearchModelMonitoringStats call. |

### `GoogleCloudAiplatformV1beta1SearchNearestEntitiesRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1beta1NearestNeighborQuery | Required. The query. |
| `returnFullEntity` | boolean | Optional. If set to true, the full entities (including all vector values and metadata) of the nearest neighbors are returned; otherwise only entity id of the nearest neighbors will be returned. Note that returning full entities will significantly increase the latency and cost of the query. |

### `GoogleCloudAiplatformV1beta1SearchNearestEntitiesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nearestNeighbors` | GoogleCloudAiplatformV1beta1NearestNeighbors | The nearest neighbors of the query entity. |

### `GoogleCloudAiplatformV1beta1SecretEnvVar` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Name of the secret environment variable. |
| `secretRef` | GoogleCloudAiplatformV1beta1SecretRef | Required. Reference to a secret stored in the Cloud Secret Manager that will provide the value for this environment variable. |

### `GoogleCloudAiplatformV1beta1SecretRef` fields

| Field | Type | Description |
|---|---|---|
| `secret` | string | Required. The name of the secret in Cloud Secret Manager. Format: {secret_name}. |
| `version` | string | The Cloud Secret Manager secret version. Can be 'latest' for the latest version, an integer for a specific version, or a version alias. |

### `GoogleCloudAiplatformV1beta1Segment` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Output only. The end index of the segment in the `Part`, measured in bytes. This marks the end of the segment and is exclusive, meaning the segment includes content up to, but not including, the byte at this index. |
| `partIndex` | integer (int32) | Output only. The index of the `Part` object that this segment belongs to. This is useful for associating the segment with a specific part of the content. |
| `startIndex` | integer (int32) | Output only. The start index of the segment in the `Part`, measured in bytes. This marks the beginning of the segment and is inclusive, meaning the byte at this index is the first byte of the segment. |
| `text` | string | Output only. The text of the segment. |

### `GoogleCloudAiplatformV1beta1SemanticGovernancePolicy` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Required. The name of the agent in Agent Registry that is affected by this policy. Format: `projects/{project}/locations/{location}/agents/{agent}` |
| `agentIdentity` | string | Output only. Represents the principal of the agent, used by the Policy Decision Point (PDP) for governance checks. For more information, see https://docs.cloud.google.com/agent-builder/agent-engine/agent-identity Format: `principal://TRUST_DOMAIN/NAMESPACE/AGENT_NAME` Example: `principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID` |
| `agentResponseCustomization` | GoogleCloudAiplatformV1beta1AgentResponseCustomization | Optional. Settings for customizing the agent's response to end users when this policy is evaluated, such as messages displayed when the policy denies a request. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicy was created. |
| `description` | string | Optional. The description of the SemanticGovernancePolicy. |
| `displayName` | string | Optional. The user-defined name of the SemanticGovernancePolicy. |
| `dryRun` | boolean | Optional. If true, this policy is evaluated and its result is reported, but the policy is not enforced: a violation does not block the agent's action. Use this to validate a policy against real traffic before turning enforcement on. Defaults to `false`, meaning the policy is enforced. This setting applies only to this policy. If the SemanticGovernancePolicyEngine for the project is itself in dry run, every policy behaves as dry run regardless of this field. |
| `etag` | string | Optional. Used to perform consistent read-modify-write transactions. If provided, the request will only succeed if the etag matches the current value. Otherwise, an ABORTED error will be returned. |
| `mcpTools` | `array<GoogleCloudAiplatformV1beta1SemanticGovernancePolicyMcpTool>` | Optional. The McpTools that are affected by this policy. |
| `name` | string | Identifier. Resource name of the SemanticGovernancePolicy. |
| `naturalLanguageConstraint` | string | Required. The natural language constraint of the SemanticGovernancePolicy. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicy was last updated. |

### `GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngine` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicyEngine was created. |
| `gatewayConfigs` | `map<string, GoogleCloudAiplatformV1beta1GatewayConfig>` | Optional. Configurations for gateways. The keys are user-defined names for each gateway. At most 5 gateway configurations are allowed. |
| `ipAddress` | string | Output only. The private IPv4 address of the PSC endpoint. |
| `name` | string | Identifier. The resource name of the SemanticGovernancePolicyEngine. Format: projects/{project}/locations/{location}/semanticGovernancePolicyEngine |
| `pscForwardingRule` | string | Output only. The URI of the PSC endpoint resource created in customer project. Format: projects/{project}/regions/{region}/forwardingRules/{forwarding_rule} |
| `pscServiceAttachment` | string | Output only. URI of the PSC attachment resource provided by SGP. Format: projects/{project}/regions/{region}/serviceAttachments/{service_attachment} |
| `state` | string enum | Output only. The state of the SemanticGovernancePolicyEngine. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `ACTIVE`, `DEPROVISIONING`, `INACTIVE`, `FAILED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicyEngine was last updated. |

### `GoogleCloudAiplatformV1beta1SemanticGovernancePolicyMcpTool` fields

| Field | Type | Description |
|---|---|---|
| `mcpServer` | string | Required. The resource name of the McpServer in Agent Registry that is affected by this policy. Format: `projects/{project}/locations/{location}/mcpServers/{mcp_server}` |
| `tools` | `array<string>` | Required. The resource names of the tools used by the Agent that is affected by this policy. Currently, exactly one tool must be specified. |

### `GoogleCloudAiplatformV1beta1SendEnvironmentIceCandidatesRequest` fields

| Field | Type | Description |
|---|---|---|
| `candidates` | `array<GoogleCloudAiplatformV1beta1IceCandidate>` | Required. The client's newly gathered ICE candidates. |
| `connectionId` | string | Required. The connection, from SendEnvironmentSdpOfferResponse.connection_id. |

### `GoogleCloudAiplatformV1beta1SendEnvironmentSdpOfferRequest` fields

| Field | Type | Description |
|---|---|---|
| `offerType` | string | Optional. The SDP type of the offer (`RTCSessionDescription.type`). Must be "offer" when set. |
| `sdpOffer` | string | Required. The client's SDP offer (`RTCSessionDescription.sdp`). |

### `GoogleCloudAiplatformV1beta1SendEnvironmentSdpOfferResponse` fields

| Field | Type | Description |
|---|---|---|
| `answerType` | string | The SDP type of the answer. Always "answer". |
| `connectionId` | string | Identifies the stream's connection. Pass it to SendEnvironmentIceCandidates. |
| `environmentIceCandidates` | `array<GoogleCloudAiplatformV1beta1IceCandidate>` | The relay candidates the environment gathered before it answered. The client adds each with `RTCPeerConnection.addIceCandidate`. |
| `sdpAnswer` | string | The environment's SDP answer (`RTCSessionDescription.sdp`). |

### `GoogleCloudAiplatformV1beta1ServiceAccountSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableCustomServiceAccount` | boolean | Required. If true, custom user-managed service account is enforced to run any workloads (for example, Vertex Jobs) on the resource. Otherwise, uses the Vertex AI Custom Code Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents). |
| `serviceAccount` | string | Optional. Required when all below conditions are met \* `enable_custom_service_account` is true; \* any runtime is specified via `ResourceRuntimeSpec` on creation time, for example, Ray The users must have `iam.serviceAccounts.actAs` permission on this service account and then the specified runtime containers will run as it. Do not set this field if you want to submit jobs using custom service account to this PersistentResource after creation, but only specify the `service_account` inside the job. |

### `GoogleCloudAiplatformV1beta1ServingProfile` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfig` | GoogleCloudAiplatformV1beta1ServingProfileCmekConfig | CMEK configuration for the ServingProfile. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the ServingProfile was created. |
| `description` | string | Optional. The description of the ServingProfile. |
| `displayName` | string | Required. The display name of the ServingProfile. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `name` | string | Identifier. The resource name of the ServingProfile. |
| `scope` | string enum | Required. The specific API this ServingProfile applies to. Values: `SERVING_PROFILE_SCOPE_UNSPECIFIED`, `GEMINI_LIVE`, `INTERACTIONS_API`, `RESPONSE_API`, `VOICES_API`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the ServingProfile was last updated. |

### `GoogleCloudAiplatformV1beta1ServingProfileCmekConfig` fields

| Field | Type | Description |
|---|---|---|
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Required. The customer-managed encryption key spec for the Serving Profile. |

### `GoogleCloudAiplatformV1beta1Session` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the session was created. |
| `displayName` | string | Optional. The display name of the session. |
| `expireTime` | string (google-datetime) | Optional. Timestamp of when this session is considered expired. This is \*always\* provided on output, regardless of what was sent on input. The minimum value is 24 hours from the time of creation. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Sessions. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Identifier. The resource name of the session. Format: 'projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}'. |
| `sessionState` | `map<string, any>` | Optional. Session specific memory which stores key conversation points. |
| `ttl` | string (google-duration) | Optional. Input only. The TTL for this session. The minimum value is 24 hours. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the session was updated. |
| `userId` | string | Required. Immutable. String id provided by the user |

### `GoogleCloudAiplatformV1beta1SessionEvent` fields

| Field | Type | Description |
|---|---|---|
| `actions` | GoogleCloudAiplatformV1beta1EventActions | Optional. Actions executed by the agent. |
| `author` | string | Required. The name of the agent that sent the event, or user. |
| `content` | GoogleCloudAiplatformV1beta1Content | Optional. Content of the event provided by the author. |
| `errorCode` | string | Optional. Error code if the response is an error. Code varies by model. |
| `errorMessage` | string | Optional. Error message if the response is an error. |
| `eventMetadata` | GoogleCloudAiplatformV1beta1EventMetadata | Optional. Metadata relating to this event. |
| `invocationId` | string | Required. The invocation id of the event, multiple events can have the same invocation id. |
| `name` | string | Identifier. The resource name of the event. Format:`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}/events/{event}`. |
| `rawEvent` | `map<string, any>` | Optional. Weakly typed raw event data in proto struct format. |
| `timestamp` | string (google-datetime) | Required. Timestamp when the event was created on client side. |

### `GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The resource name of the NotebookRuntimeTemplate to set as default. Format: `projects/{project}/locations/{location}/notebookRuntimeTemplates/{notebook_runtime_template}` |

### `GoogleCloudAiplatformV1beta1SetDefaultNotebookRuntimeTemplateResponse` fields

| Field | Type | Description |
|---|---|---|
| `notebookRuntimeTemplate` | GoogleCloudAiplatformV1beta1NotebookRuntimeTemplate | The NotebookRuntimeTemplate that was set as default. |

### `GoogleCloudAiplatformV1beta1SetPublisherModelConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `publisherModelConfig` | GoogleCloudAiplatformV1beta1PublisherModelConfig | Required. The publisher model config. |
| `updateMask` | string (google-fieldmask) | Optional. The fields of `publisher_model_config` to overwrite. If empty, the entire config is replaced. If set, only the listed fields are overwritten and the others are left unchanged; this lets you update one setting (for example `inference_event_logging_config`) without clearing its siblings. |

### `GoogleCloudAiplatformV1beta1SharePointSources` fields

| Field | Type | Description |
|---|---|---|
| `sharePointSources` | `array<GoogleCloudAiplatformV1beta1SharePointSourcesSharePointSource>` | The SharePoint sources. |

### `GoogleCloudAiplatformV1beta1SharePointSourcesSharePointSource` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | The Application ID for the app registered in Microsoft Azure Portal. The application must also be configured with MS Graph permissions "Files.ReadAll", "Sites.ReadAll" and BrowserSiteLists.Read.All. |
| `clientSecret` | GoogleCloudAiplatformV1beta1ApiAuthApiKeyConfig | The application secret for the app registered in Azure. |
| `driveId` | string | The ID of the drive to download from. |
| `driveName` | string | The name of the drive to download from. |
| `fileId` | string | Output only. The SharePoint file id. Output only. |
| `sharepointFolderId` | string | The ID of the SharePoint folder to download from. |
| `sharepointFolderPath` | string | The path of the SharePoint folder to download from. |
| `sharepointSiteName` | string | The name of the SharePoint site to download from. This can be the site name or the site id. |
| `tenantId` | string | Unique identifier of the Azure Active Directory Instance. |

### `GoogleCloudAiplatformV1beta1ShieldedVmConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableSecureBoot` | boolean | Defines whether the instance has Secure Boot (https://cloud.google.com/compute/shielded-vm/docs/shielded-vm#secure-boot) enabled. Secure Boot helps ensure that the system only runs authentic software by verifying the digital signature of all boot components, and halting the boot process if signature verification fails. |

### `GoogleCloudAiplatformV1beta1SignUpRequest` fields

| Field | Type | Description |
|---|---|---|
| `getDefaultApiKey` | boolean | Optional. Whether to return the default API key string in the response. |
| `region` | string | Required. The desired region for the express project. |
| `tosAccepted` | boolean | Required. Whether the Terms of Service are accepted. |

### `GoogleCloudAiplatformV1beta1SingleReinforcementTuningRewardConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoraterScorer` | GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorer | ReinforcementTuningAutoraterScorer is used to score parsed responses based on score computed by an autorater. |
| `cloudRunRewardScorer` | GoogleCloudAiplatformV1beta1ReinforcementTuningCloudRunRewardScorer | ReinforcementTuningCloudRunRewardScorer is used to score parsed responses by calling a Cloud Run service. |
| `codeExecutionRewardScorer` | GoogleCloudAiplatformV1beta1ReinforcementTuningCodeExecutionRewardScorer | ReinforcementTuningCodeExecutionRewardScorer is used to score parsed responses for code execution use cases. |
| `parseResponseConfig` | GoogleCloudAiplatformV1beta1ReinforcementTuningParseResponseConfig | Defines how to parse sample response. For example, given a sample response for evaluating the reward, users might want to extract the text only between `` and `` in the sample response, and keeps only the last one in case there are multiple such tags. To achieve such a purpose, they can define a regex `".*(.*?)"` using the ReinforcementTuningParseResponseConfig.ResponseParseType.REGEX_EXTRACT parse type. |
| `rewardName` | string | A unique reward name for identifying each single reinforcement tuning reward. |
| `stringMatchRewardScorer` | GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorer | ReinforcementTuningStringMatchRewardScorer is used to score parsed responses for simple string matching use cases against reference answers. |

### `GoogleCloudAiplatformV1beta1Skill` fields

| Field | Type | Description |
|---|---|---|
| `compatibility` | string | Optional. Specifies the compatibility of the Skill. Indicates environment requirements (intended product, system packages, network access, etc.). This should align with `compatibility` in the `SKILL.md` file. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Skill was created. |
| `description` | string | Required. Describes the Skill. Should describe both what the skill does and when to use it. Should include specific keywords that help agents identify relevant tasks. This should align with `description` in the `SKILL.md` file. |
| `displayName` | string | Required. Provides the display name of the Skill. This should align with `name` in the `SKILL.md` file. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize Skills. |
| `license` | string | Optional. Specifies the license of the Skill. This should be an SPDX license identifier (e.g., "MIT", "Apache-2.0"). See https://spdx.org/licenses/. This should align with `license` in the `SKILL.md` file. |
| `name` | string | Identifier. The resource name of the Skill. Format: `projects/{project}/locations/{location}/skills/{skill}` |
| `sha256` | string | Output only. The SHA256 checksum of the zipped filesystem. |
| `skillSource` | string enum | Output only. The source of the Skill. Values: `SKILL_SOURCE_UNSPECIFIED`, `USER`, `SYSTEM`. |
| `state` | string enum | Output only. The state of the Skill. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `FAILED`, `DELETING`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Skill was most recently updated. |
| `zippedFilesystem` | string (byte) | Required. Provides the zipped filesystem of the Skill. This should contain the `SKILL.md` file at the root of the zip and optional directories for scripts, references, and assets. Directory should align with the directory structure specified at https://agentskills.io/specification#directory-structure. |

### `GoogleCloudAiplatformV1beta1SkillRevision` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Skill Revision was created. |
| `name` | string | Identifier. The resource name of the Skill Revision. Format: `projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}` |
| `skill` | GoogleCloudAiplatformV1beta1Skill | Output only. The state of the Skill at this revision. |
| `state` | string enum | Output only. The state of the Skill Revision. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `CREATING`, `FAILED`, `DELETING`. |

### `GoogleCloudAiplatformV1beta1SlackSource` fields

| Field | Type | Description |
|---|---|---|
| `channels` | `array<GoogleCloudAiplatformV1beta1SlackSourceSlackChannels>` | Required. The Slack channels. |

### `GoogleCloudAiplatformV1beta1SlackSourceSlackChannels` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudAiplatformV1beta1ApiAuthApiKeyConfig | Required. The SecretManager secret version resource name (e.g. projects/{project}/secrets/{secret}/versions/{version}) storing the Slack channel access token that has access to the slack channel IDs. See: https://api.slack.com/tutorials/tracks/getting-a-token. |
| `channels` | `array<GoogleCloudAiplatformV1beta1SlackSourceSlackChannelsSlackChannel>` | Required. The Slack channel IDs. |

### `GoogleCloudAiplatformV1beta1SlackSourceSlackChannelsSlackChannel` fields

| Field | Type | Description |
|---|---|---|
| `channelId` | string | Required. The Slack channel ID. |
| `endTime` | string (google-datetime) | Optional. The ending timestamp for messages to import. |
| `startTime` | string (google-datetime) | Optional. The starting timestamp for messages to import. |

### `GoogleCloudAiplatformV1beta1SmoothGradConfig` fields

| Field | Type | Description |
|---|---|---|
| `featureNoiseSigma` | GoogleCloudAiplatformV1beta1FeatureNoiseSigma | This is similar to noise_sigma, but provides additional flexibility. A separate noise sigma can be provided for each feature, which is useful if their distributions are different. No noise is added to features that are not set. If this field is unset, noise_sigma will be used for all features. |
| `noiseSigma` | number (float) | This is a single float value and will be used to add noise to all the features. Use this field when all features are normalized to have the same distribution: scale to range \[0, 1\], \[-1, 1\] or z-scoring, where features are normalized to have 0-mean and 1-variance. Learn more about normalization (https://developers.google.com/machine-learning/data-prep/transform/normalization). For best results the recommended value is about 10% - 20% of the standard deviation of the input feature. Refer to section 3.2 of the SmoothGrad paper: https://arxiv.org/pdf/1706.03825.pdf. Defaults to 0.1. If the distribution is different per feature, set feature_noise_sigma instead for each feature. |
| `noisySampleCount` | integer (int32) | The number of gradient samples to use for approximation. The higher this number, the more accurate the gradient is, but the runtime complexity increases by this factor as well. Valid range of its value is \[1, 50\]. Defaults to 3. |

### `GoogleCloudAiplatformV1beta1SpeakerVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `speaker` | string | Required. The name of the speaker. This should be the same as the speaker name used in the prompt. |
| `voiceConfig` | GoogleCloudAiplatformV1beta1VoiceConfig | Required. The configuration for the voice of this speaker. |

### `GoogleCloudAiplatformV1beta1SpecialistPool` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. The user-defined name of the SpecialistPool. The name can be up to 128 characters long and can consist of any UTF-8 characters. This field should be unique on project-level. |
| `name` | string | Required. The resource name of the SpecialistPool. |
| `pendingDataLabelingJobs` | `array<string>` | Output only. The resource name of the pending data labeling jobs. |
| `specialistManagerEmails` | `array<string>` | The email addresses of the managers in the SpecialistPool. |
| `specialistManagersCount` | integer (int32) | Output only. The number of managers in this SpecialistPool. |
| `specialistWorkerEmails` | `array<string>` | The email addresses of workers in the SpecialistPool. |

### `GoogleCloudAiplatformV1beta1SpeculativeDecodingSpec` fields

| Field | Type | Description |
|---|---|---|
| `draftModelSpeculation` | GoogleCloudAiplatformV1beta1SpeculativeDecodingSpecDraftModelSpeculation | draft model speculation. |
| `ngramSpeculation` | GoogleCloudAiplatformV1beta1SpeculativeDecodingSpecNgramSpeculation | N-Gram speculation. |
| `speculativeTokenCount` | integer (int32) | The number of speculative tokens to generate at each step. |

### `GoogleCloudAiplatformV1beta1SpeculativeDecodingSpecDraftModelSpeculation` fields

| Field | Type | Description |
|---|---|---|
| `draftModel` | string | Required. The resource name of the draft model. |

### `GoogleCloudAiplatformV1beta1SpeculativeDecodingSpecNgramSpeculation` fields

| Field | Type | Description |
|---|---|---|
| `ngramSize` | integer (int32) | The number of last N input tokens used as ngram to search/match against the previous prompt sequence. This is equal to the N in N-Gram. The default value is 3 if not specified. |

### `GoogleCloudAiplatformV1beta1SpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | Optional. The language code (ISO 639-1) for the speech synthesis. |
| `multiSpeakerVoiceConfig` | GoogleCloudAiplatformV1beta1MultiSpeakerVoiceConfig | The configuration for a multi-speaker text-to-speech request. This field is mutually exclusive with `voice_config`. |
| `textNormalization` | string enum | Optional. Controls text normalization before speech synthesis. Values: `TEXT_NORMALIZATION_UNSPECIFIED`, `AUTO`, `ENABLED`, `DISABLED`. `TEXT_NORMALIZATION_UNSPECIFIED` defaults to `AUTO`. |
| `voiceConfig` | GoogleCloudAiplatformV1beta1VoiceConfig | The configuration for the voice to use. |

### `GoogleCloudAiplatformV1beta1SpeechMetadata` fields

| Field | Type | Description |
|---|---|---|
| `speaker` | string | Optional. Identifies which speaker is speaking this turn. |
| `style` | string | Optional. Natural language description of the vocal style (e.g., "cheerful"). |

### `GoogleCloudAiplatformV1beta1SpreadsheetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to return. If empty, defaults to \[DATA, FORMULAS\] when SpreadsheetMetadata is set. Values: `CONTENT_LAYER_UNSPECIFIED`, `DATA`, `FORMULAS`, `VISUAL`. |
| `sheetIndex` | integer (int32) | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `visibleCells` | string | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |

### `GoogleCloudAiplatformV1beta1StartNotebookRuntimeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |
| `progressMessage` | string | A human-readable message that shows the intermediate progress details of NotebookRuntime. |

### `GoogleCloudAiplatformV1beta1SteerTaskRequest` fields

| Field | Type | Description |
|---|---|---|
| `eventId` | string | Optional. Opaque, client-chosen identifier for this steering action, capped at 128 characters (see `TaskClientEvent.event_id`). Serves both correlation and retry deduplication: \* Echoed on `SteerTaskResponse.event_id`. When `input` is set, also echoed on the `TaskServerEvent`s derived from this input, so observers on `StreamTask` can match the steered input and resulting reply turn without inspecting content. \* Retrying `SteerTask` on the same task with an `event_id` already accepted for that task returns the existing `SteerTaskResponse` without injecting a duplicate step or firing a duplicate scheduled run. When `input` is set, echoed to every subscriber of the task and persisted with the interaction; do not put sensitive data in it. |
| `input` | GenaiStep | Optional. A client input step to deliver to an execution task (for example, a `ContentStep` carrying follow-up instructions or clarification), matching `TaskClientEvent.input`. Exactly one of `input` and `trigger_now` must be set. |
| `triggerNow` | GoogleCloudAiplatformV1beta1SteerTaskRequestTriggerNow | Optional. Triggers an immediate run of a scheduled task (`Task.spec.schedule` set) without waiting for its next scheduled firing time. Exactly one of `input` and `trigger_now` must be set. |
| `userContext` | GoogleCloudAiplatformV1beta1UserContext | Optional. Context about the end user who produced this steering input, matching `TaskClientEvent.user_context`. Honored only when `input` is set (ignored on `trigger_now`), made available to the agent runtime for the steered turn only, and not echoed on `TaskServerEvent`s. |

### `GoogleCloudAiplatformV1beta1SteerTaskResponse` fields

| Field | Type | Description |
|---|---|---|
| `eventId` | string | The identifier assigned to the accepted steering action: echoes `SteerTaskRequest.event_id` when supplied by the caller, or a server-generated identifier otherwise. When `input` was sent, matches `TaskServerEvent.event_id` on the resulting trajectory events. |
| `task` | GoogleCloudAiplatformV1beta1Task | The target task resource after accepting the steering action. |

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `preprocessor` | GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecAgentDataPreprocessor | Optional. Preprocessing applied once to the `AgentData` trace before any step runs. If unset, every step sees the full trace. |
| `steps` | `array<GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecStep>` | Required. Steps, run sequentially in the given order. A step can reference the output of an earlier step in its `prompt_template` as `{step..output}`. Each step calls the judge model `autorater_config.sampling_count` times, and its `response_parser_config` parses and aggregates the sampled responses into the step's output. `{step..output}` is that aggregated output, and the last step's output is the metric score. |

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecAgentDataPreprocessor` fields

| Field | Type | Description |
|---|---|---|
| `codeConfig` | GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecCodePreprocessorConfig | Custom Python preprocessing, for logic that `filter_config` cannot express, such as extracting the turns of a specific agent. |
| `filterConfig` | GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecFilterPreprocessorConfig | Config-driven filtering and compression. |

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecCodePreprocessorConfig` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Required. Python code that defines a `preprocess` function. The function receives the instance's `AgentData` trace and returns the preprocessed trace as a dict with the same structure as `AgentData`, for example `{"agents": {...}, "turns": [...]}`. Every step then uses the returned trace instead of the original. Expected signature: def preprocess(agent_data: AgentData) -> dict\[str, Any\]: |

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecFilterPreprocessorConfig` fields

| Field | Type | Description |
|---|---|---|
| `traceCompressionConfig` | GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecFilterPreprocessorConfigTraceCompressionConfig | Optional. Compression to apply to the trace. |

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecFilterPreprocessorConfigTraceCompressionConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxTurnCount` | integer (int32) | Optional. If set, keeps only the last `max_turn_count` turns. Must be positive. |
| `thoughtsFiltered` | boolean | Optional. If `true`, removes events whose content parts are all thoughts (`Part.thought` is `true`). Events with tool calls or user-directed content are kept. |

### `GoogleCloudAiplatformV1beta1StepBasedLlmMetricSpecStep` fields

| Field | Type | Description |
|---|---|---|
| `autoraterConfig` | GoogleCloudAiplatformV1beta1AutoraterConfig | Optional. Judge model configuration for this step. If unset, the request-level `autorater_config` is used. |
| `promptTemplate` | string | Required. Prompt template for this step. Variables are written in braces, for example `{response}`, and are filled from: - Fields of the `EvaluationInstance` by name, such as `{prompt}`, `{response}`, `{reference}`, and keys of `other_data`. `{agent_eval_data}` is the agent trace after `preprocessor` runs. - Outputs of earlier steps, as `{step..output}`. |
| `responseParserConfig` | GoogleCloudAiplatformV1beta1EvaluationParserConfig | Optional. How to parse this step's LLM response. |
| `stepId` | string | Required. Identifier of this step, unique within the spec. Must start with a lowercase letter and contain only lowercase letters, digits, and underscores. Later steps reference its output as `{step..output}`. |

### `GoogleCloudAiplatformV1beta1StoredContentsExample` fields

| Field | Type | Description |
|---|---|---|
| `contentsExample` | GoogleCloudAiplatformV1beta1ContentsExample | Required. The example to be used with GenerateContent. |
| `searchKey` | string | Optional. (Optional) the search key used for retrieval. If not provided at upload-time, the search key will be generated from `contents_example.contents` using the method provided by `search_key_generation_method`. The generated search key will be included in retrieved examples. |
| `searchKeyGenerationMethod` | GoogleCloudAiplatformV1beta1StoredContentsExampleSearchKeyGenerationMethod | Optional. The method used to generate the search key from `contents_example.contents`. This is ignored when uploading an example if `search_key` is provided. |

### `GoogleCloudAiplatformV1beta1StoredContentsExampleFilter` fields

| Field | Type | Description |
|---|---|---|
| `functionNames` | GoogleCloudAiplatformV1beta1ExamplesArrayFilter | Optional. The function names for filtering. |
| `searchKeys` | `array<string>` | Optional. The search keys for filtering. Only examples with one of the specified search keys (StoredContentsExample.search_key) are eligible to be returned. |

### `GoogleCloudAiplatformV1beta1StoredContentsExampleParameters` fields

| Field | Type | Description |
|---|---|---|
| `contentSearchKey` | GoogleCloudAiplatformV1beta1StoredContentsExampleParametersContentSearchKey | The chat history to use to generate the search key for retrieval. |
| `functionNames` | GoogleCloudAiplatformV1beta1ExamplesArrayFilter | Optional. The function names for filtering. |
| `searchKey` | string | The exact search key to use for retrieval. |

### `GoogleCloudAiplatformV1beta1StoredContentsExampleParametersContentSearchKey` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Required. The conversation for generating a search key. |
| `searchKeyGenerationMethod` | GoogleCloudAiplatformV1beta1StoredContentsExampleSearchKeyGenerationMethod | Required. The method of generating a search key. |

### `GoogleCloudAiplatformV1beta1StoredContentsExampleSearchKeyGenerationMethod` fields

| Field | Type | Description |
|---|---|---|
| `lastEntry` | GoogleCloudAiplatformV1beta1StoredContentsExampleSearchKeyGenerationMethodLastEntry | Use only the last entry of the conversation history (`contents_example.contents`) as the search key. |

### `GoogleCloudAiplatformV1beta1StratifiedSplit` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The key is a name of one of the Dataset's data columns. The key provided must be for a categorical column. |
| `testFraction` | number (double) | The fraction of the input data that is to be used to evaluate the Model. |
| `trainingFraction` | number (double) | The fraction of the input data that is to be used to train the Model. |
| `validationFraction` | number (double) | The fraction of the input data that is to be used to validate the Model. |

### `GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `classMethod` | string | Optional. Class method to be used for the stream query. It is optional and defaults to "stream_query" if unspecified. |
| `input` | `map<string, any>` | Optional. Input content provided by users in JSON object format. Examples include text query, function calling parameters, media bytes, etc. |

### `GoogleCloudAiplatformV1beta1StreamRawPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApiHttpBody | The prediction input. Supports HTTP headers and arbitrary data payload. |

### `GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataFormat` | string enum | Specify response data format. If not set, KeyValue format will be used. Values: `FEATURE_VIEW_DATA_FORMAT_UNSPECIFIED`, `KEY_VALUE`, `PROTO_STRUCT`. |
| `dataKeys` | `array<GoogleCloudAiplatformV1beta1FeatureViewDataKey>` | — |

### `GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `data` | `array<GoogleCloudAiplatformV1beta1FetchFeatureValuesResponse>` | — |
| `dataKeysWithError` | `array<GoogleCloudAiplatformV1beta1FeatureViewDataKey>` | — |
| `status` | GoogleRpcStatus | Response status. If OK, then StreamingFetchFeatureValuesResponse.data will be populated. Otherwise StreamingFetchFeatureValuesResponse.data_keys_with_error will be populated with the appropriate data keys. The error only applies to the listed data keys - the stream will remain open for further FeatureOnlineStoreService.StreamingFetchFeatureValuesRequest requests. |

### `GoogleCloudAiplatformV1beta1StreamingPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1beta1Tensor>` | The prediction input. |
| `parameters` | GoogleCloudAiplatformV1beta1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1beta1StreamingPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1beta1Tensor>` | The prediction output. |
| `parameters` | GoogleCloudAiplatformV1beta1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1beta1StreamingReadFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `entityIds` | `array<string>` | Required. IDs of entities to read Feature values of. The maximum number of IDs is 100. For example, for a machine learning model predicting user clicks on a website, an entity ID could be `user_123`. |
| `featureSelector` | GoogleCloudAiplatformV1beta1FeatureSelector | Required. Selector choosing Features of the target EntityType. Feature IDs will be deduplicated. |

### `GoogleCloudAiplatformV1beta1StringArray` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | A list of string values. |

### `GoogleCloudAiplatformV1beta1StructFieldValue` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the field in the struct feature. |
| `value` | GoogleCloudAiplatformV1beta1FeatureValue | The value for this field. |

### `GoogleCloudAiplatformV1beta1StructValue` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GoogleCloudAiplatformV1beta1StructFieldValue>` | A list of field values. |

### `GoogleCloudAiplatformV1beta1StructuredMemoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `schemaConfigs` | `array<GoogleCloudAiplatformV1beta1StructuredMemoryConfigSchemaConfig>` | Optional. Represents configuration of the structured memories' schemas. |
| `scopeKeys` | `array<string>` | Optional. Represents the scope keys (i.e. 'user_id') for which to use this config. A request's scope must include all of the provided keys for the config to be used (order does not matter). If empty, then the config will be used for all requests that do not have a more specific config. Only one default config is allowed per Memory Bank. |

### `GoogleCloudAiplatformV1beta1StructuredMemoryConfigSchemaConfig` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. Represents the ID of the schema. Must be 1-63 characters, start with a lowercase letter, and consist of lowercase letters, numbers, and hyphens. |
| `jsonSchema` | any | Optional. Represents the JSON Schema of the structured memories. |
| `memoryType` | string enum | Optional. Represents the type of the structured memories associated with the schema. If not set, then `STRUCTURED_PROFILE` will be used. Values: `MEMORY_TYPE_UNSPECIFIED`, `NATURAL_LANGUAGE_COLLECTION`, `STRUCTURED_PROFILE`. |
| `schema` | GoogleCloudAiplatformV1beta1Schema | Required. Represents the OpenAPI schema of the structured memories. The schema `type` cannot be `ARRAY` when `memory_type` is `STRUCTURED_PROFILE`. |

### `GoogleCloudAiplatformV1beta1Study` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time at which the study was created. |
| `displayName` | string | Required. Describes the Study, default value is empty string. |
| `inactiveReason` | string | Output only. A human readable reason why the Study is inactive. This should be empty if a study is ACTIVE or COMPLETED. |
| `name` | string | Output only. The name of a study. The study's globally unique identifier. Format: `projects/{project}/locations/{location}/studies/{study}` |
| `state` | string enum | Output only. The detailed state of a Study. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `COMPLETED`. |
| `studySpec` | GoogleCloudAiplatformV1beta1StudySpec | Required. Configuration of the Study. |

### `GoogleCloudAiplatformV1beta1StudySpec` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string enum | The search algorithm specified for the Study. Values: `ALGORITHM_UNSPECIFIED`, `GRID_SEARCH`, `RANDOM_SEARCH`. |
| `convexAutomatedStoppingSpec` | GoogleCloudAiplatformV1beta1StudySpecConvexAutomatedStoppingSpec | The automated early stopping spec using convex stopping rule. |
| `convexStopConfig` | GoogleCloudAiplatformV1beta1StudySpecConvexStopConfig | Deprecated. The automated early stopping using convex stopping rule. |
| `decayCurveStoppingSpec` | GoogleCloudAiplatformV1beta1StudySpecDecayCurveAutomatedStoppingSpec | The automated early stopping spec using decay curve rule. |
| `measurementSelectionType` | string enum | Describe which measurement selection type will be used Values: `MEASUREMENT_SELECTION_TYPE_UNSPECIFIED`, `LAST_MEASUREMENT`, `BEST_MEASUREMENT`. |
| `medianAutomatedStoppingSpec` | GoogleCloudAiplatformV1beta1StudySpecMedianAutomatedStoppingSpec | The automated early stopping spec using median rule. |
| `metrics` | `array<GoogleCloudAiplatformV1beta1StudySpecMetricSpec>` | Required. Metric specs for the Study. |
| `observationNoise` | string enum | The observation noise level of the study. Currently only supported by the Vertex AI Vizier service. Not supported by HyperparameterTuningJob or TrainingPipeline. Values: `OBSERVATION_NOISE_UNSPECIFIED`, `LOW`, `HIGH`. |
| `parameters` | `array<GoogleCloudAiplatformV1beta1StudySpecParameterSpec>` | Required. The set of parameters to tune. |
| `studyStoppingConfig` | GoogleCloudAiplatformV1beta1StudySpecStudyStoppingConfig | Conditions for automated stopping of a Study. Enable automated stopping by configuring at least one condition. |
| `transferLearningConfig` | GoogleCloudAiplatformV1beta1StudySpecTransferLearningConfig | The configuration info/options for transfer learning. Currently supported for Vertex AI Vizier service, not HyperParameterTuningJob |

### `GoogleCloudAiplatformV1beta1StudySpecConvexAutomatedStoppingSpec` fields

| Field | Type | Description |
|---|---|---|
| `learningRateParameterName` | string | The hyper-parameter name used in the tuning job that stands for learning rate. Leave it blank if learning rate is not in a parameter in tuning. The learning_rate is used to estimate the objective value of the ongoing trial. |
| `maxStepCount` | string (int64) | Steps used in predicting the final objective for early stopped trials. In general, it's set to be the same as the defined steps in training / tuning. If not defined, it will learn it from the completed trials. When use_steps is false, this field is set to the maximum elapsed seconds. |
| `minMeasurementCount` | string (int64) | The minimal number of measurements in a Trial. Early-stopping checks will not trigger if less than min_measurement_count+1 completed trials or pending trials with less than min_measurement_count measurements. If not defined, the default value is 5. |
| `minStepCount` | string (int64) | Minimum number of steps for a trial to complete. Trials which do not have a measurement with step_count > min_step_count won't be considered for early stopping. It's ok to set it to 0, and a trial can be early stopped at any stage. By default, min_step_count is set to be one-tenth of the max_step_count. When use_elapsed_duration is true, this field is set to the minimum elapsed seconds. |
| `updateAllStoppedTrials` | boolean | ConvexAutomatedStoppingSpec by default only updates the trials that needs to be early stopped using a newly trained auto-regressive model. When this flag is set to True, all stopped trials from the beginning are potentially updated in terms of their `final_measurement`. Also, note that the training logic of autoregressive models is different in this case. Enabling this option has shown better results and this may be the default option in the future. |
| `useElapsedDuration` | boolean | This bool determines whether or not the rule is applied based on elapsed_secs or steps. If use_elapsed_duration==false, the early stopping decision is made according to the predicted objective values according to the target steps. If use_elapsed_duration==true, elapsed_secs is used instead of steps. Also, in this case, the parameters max_num_steps and min_num_steps are overloaded to contain max_elapsed_seconds and min_elapsed_seconds. |

### `GoogleCloudAiplatformV1beta1StudySpecConvexStopConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoregressiveOrder` | string (int64) | The number of Trial measurements used in autoregressive model for value prediction. A trial won't be considered early stopping if has fewer measurement points. |
| `learningRateParameterName` | string | The hyper-parameter name used in the tuning job that stands for learning rate. Leave it blank if learning rate is not in a parameter in tuning. The learning_rate is used to estimate the objective value of the ongoing trial. |
| `maxNumSteps` | string (int64) | Steps used in predicting the final objective for early stopped trials. In general, it's set to be the same as the defined steps in training / tuning. When use_steps is false, this field is set to the maximum elapsed seconds. |
| `minNumSteps` | string (int64) | Minimum number of steps for a trial to complete. Trials which do not have a measurement with num_steps > min_num_steps won't be considered for early stopping. It's ok to set it to 0, and a trial can be early stopped at any stage. By default, min_num_steps is set to be one-tenth of the max_num_steps. When use_steps is false, this field is set to the minimum elapsed seconds. |
| `useSeconds` | boolean | This bool determines whether or not the rule is applied based on elapsed_secs or steps. If use_seconds==false, the early stopping decision is made according to the predicted objective values according to the target steps. If use_seconds==true, elapsed_secs is used instead of steps. Also, in this case, the parameters max_num_steps and min_num_steps are overloaded to contain max_elapsed_seconds and min_elapsed_seconds. |

### `GoogleCloudAiplatformV1beta1StudySpecDecayCurveAutomatedStoppingSpec` fields

| Field | Type | Description |
|---|---|---|
| `useElapsedDuration` | boolean | True if Measurement.elapsed_duration is used as the x-axis of each Trials Decay Curve. Otherwise, Measurement.step_count will be used as the x-axis. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `GoogleCloudAiplatformV1beta1SearchDataItemsResponse` and `GoogleCloudAiplatformV1beta1SearchFeaturesResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Source inconsistency: the `ReinforcementTuningParseResponseConfig` description says that, for the sample response "<ans>Yes</ans>", the parse config `{ "parseType": "REGEX_EXTRACT", "regexExtractExpression": ".*(.*?)" }` gives `"Yes"`, but the expression has no tag parts: in Python, `re.search(r'.*(.*?)', '<ans>Yes</ans>').group(1)` is the empty string (measured), not `Yes`. The same expression `".*(.*?)"` is in the `autoraterResponseParseConfig` description of `ReinforcementTuningAutoraterScorer` (a score "stored in the `2.0` block") and in the `parseResponseConfig` description of `SingleReinforcementTuningRewardConfig` ("the text only between `` and ``"), where the tag names are dropped as well. The public googleapis protos have no reinforcement tuning messages (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1; the descriptions of `ReinforcementTuningParseResponseConfig` and `ReinforcementTuningCodeExecutionRewardScorer` in the java-genai SDK, commit f0114a755612c2f92a0cc351ad7fa15ca32d0e91, have the same text), so the full original form is not confirmed here; write an expression that matches the tags of your responses, and do not copy the example. The descriptions are verbatim.
- Corrected from the Discovery document: the `steps` description of `StepBasedLlmMetricSpec` and the `promptTemplate` and `stepId` descriptions of `StepBasedLlmMetricSpecStep` write the reference to the output of an earlier step as `{step..output}`, with the step ID dropped, so it cannot be used in this form. The public googleapis protos have no step-based metric messages (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1); the Gen AI SDK types in python-aiplatform (`StepBasedLLMMetricStep` and `StepBasedLLMMetric` in https://github.com/googleapis/python-aiplatform/blob/5f33314b8afacd02b390ad9c1bbf9fbd10101a94/agentplatform/_genai/types/common.py, generated by the Google Gen AI SDK generator) write it as `{step.<step_id>.output}` ("Later steps reference its output as `{step.<step_id>.output}`."), where `<step_id>` is the `stepId` of that step. The descriptions in the table are verbatim.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1StudySpec.convexStopConfig` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1StudySpecConvexStopConfig` (the schema; `deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
