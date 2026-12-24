---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1
---

# Agent Platform API message schemas (aiplatform) (part 12/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation`

- Treats the column as numerical array and performs following transformation functions. \* All transformations for Numerical types applied to the average of the all elements. \* The average of empty arrays is treated as zero.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* A boolean value that indicates whether the value is valid.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation`

- Treats the column as text array and performs following transformation functions. \* Concatenate all text values in the array into a single text value using a space (" ") as a delimiter, and then treat the result as a single text value. Apply the transformations for Text columns. \* Empty arrays treated as an empty text.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Tokenize text to words. Convert each words to a dictionary lookup index and generate an embedding for each index. Combine the embedding of all elements into a single embedding using the mean. \* Tokenization is based on unicode script boundaries. \* Missing values get their own lookup index and resulting embedding. \* Stop-words receive no special treatment and are not removed.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the \* timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesMetadata`

- Model metadata specific to AutoML Tables.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextClassification`

- A TrainingJob that trains and uploads an AutoML Text Classification Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextClassificationInputs`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextExtraction`

- A TrainingJob that trains and uploads an AutoML Text Extraction Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextExtractionInputs`

- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextSentiment`

- A TrainingJob that trains and uploads an AutoML Text Sentiment Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextSentimentInputs`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoActionRecognition`

- A TrainingJob that trains and uploads an AutoML Video Action Recognition Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoActionRecognitionInputs`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoClassification`

- A TrainingJob that trains and uploads an AutoML Video Classification Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoClassificationInputs`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoObjectTracking`

- A TrainingJob that trains and uploads an AutoML Video ObjectTracking Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoObjectTrackingInputs`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter`

- A wrapper class which contains the tunable parameters in an AutoML Image training job.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionCustomJobMetadata`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionCustomTask`

- A TrainingJob that trains a custom code Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig`

- Configuration for exporting test set predictions to a BigQuery table.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHierarchyConfig`

- Configuration that defines the hierarchical relationship of time series and parameters for hierarchical forecasting strategies.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningJobMetadata`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningJobSpec`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningTask`

- A TrainingJob that tunes Hypererparameters of a custom code Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecasting`

- A TrainingJob that trains and uploads an AutoML Forecasting Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputs`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsGranularity`

- A duration of time expressed in time granularity units.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformation`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationAutoTransformation`

- Training pipeline will infer the proper transformation based on the statistic of dataset.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationCategoricalTransformation`

- Training pipeline will perform following transformation functions. \* The categorical string as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index. \* Categories that appear less than 5 times in the training dataset are treated as the "unknown" category. The "unknown" category gets its own special lookup index and resulting embedding.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingMetadata`

- Model metadata specific to Seq2Seq Plus Forecasting.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecasting`

- A TrainingJob that trains and uploads an AutoML Forecasting Model.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputs`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsGranularity`

- A duration of time expressed in time granularity units.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformation`

- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationAutoTransformation`

- Training pipeline will infer the proper transformation based on the statistic of dataset.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationCategoricalTransformation`

- Training pipeline will perform following transformation functions. \* The categorical string as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index. \* Categories that appear less than 5 times in the training dataset are treated as the "unknown" category. The "unknown" category gets its own special lookup index and resulting embedding.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationNumericTransformation`

- Training pipeline will perform following transformation functions. \* The value converted to float32. \* The z_score of the value. \* log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value. \* z_score of log(value+1) when the value is greater than or equal to 0. Otherwise, this transformation is not applied and the value is considered a missing value.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTextTransformation`

- Training pipeline will perform following transformation functions. \* The text as is--no change to case, punctuation, spelling, tense, and so on. \* Convert the category name to a dictionary lookup index and generate an embedding for each index.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTimestampTransformation`

- Training pipeline will perform following transformation functions. \* Apply the transformation functions for Numerical columns. \* Determine the year, month, day,and weekday. Treat each value from the timestamp as a Categorical column. \* Invalid numerical values (for example, values that fall outside of a typical timestamp range, or are extreme values) receive no special treatment and are not removed.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingMetadata`

- Model metadata specific to TFT Forecasting.
- Version: v1

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionWindowConfig`

- Config that contains the strategy used to generate sliding windows in time series training. A window is a series of rows that comprise the context up to the time of prediction, and the horizon following. The corresponding row for each window marks the start of the forecast horizon. Each window is used as an input example for training/evaluation.
- Version: v1

### `GoogleCloudAiplatformV1SchemaVertex`

- Represents a 2D point in the image. Vertex coordinates are normalized to be relative to the original image dimensions and range from 0 to 1. The origin of the coordinate system (0,0) is the top-left corner of the image. x increases to the right, and y increases to the bottom.
- Version: v1

### `GoogleCloudAiplatformV1SchemaVideoActionRecognitionAnnotation`

- Annotation details specific to video action recognition.
- Version: v1

### `GoogleCloudAiplatformV1SchemaVideoClassificationAnnotation`

- Annotation details specific to video classification.
- Version: v1

### `GoogleCloudAiplatformV1SchemaVideoDataItem`

- Payload of Video DataItem.
- Version: v1

### `GoogleCloudAiplatformV1SchemaVideoDatasetMetadata`

- The metadata of Datasets that contain Video DataItems.
- Version: v1

### `GoogleCloudAiplatformV1SchemaVideoObjectTrackingAnnotation`

- Annotation details specific to video object tracking.
- Version: v1

### `GoogleCloudAiplatformV1SchemaVisualInspectionClassificationLabelSavedQueryMetadata`

- Version: v1

### `GoogleCloudAiplatformV1SchemaVisualInspectionMaskSavedQueryMetadata`

- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1SearchAgentsResponse`

- Response message for AgentService.SearchAgents.
- Version: v1

### `GoogleCloudAiplatformV1SearchDataItemsResponse`

- Response message for DatasetService.SearchDataItems.
- Version: v1

### `GoogleCloudAiplatformV1SearchEntryPoint`

- An entry point for displaying Google Search results. A `SearchEntryPoint` is populated when the grounding source for a model's response is Google Search. It provides information that you can use to display the search results in your application.
- Version: v1

### `GoogleCloudAiplatformV1SearchFeaturesResponse`

- Response message for FeaturestoreService.SearchFeatures.
- Version: v1

### `GoogleCloudAiplatformV1SearchMigratableResourcesRequest`

- Request message for MigrationService.SearchMigratableResources.
- Version: v1

### `GoogleCloudAiplatformV1SearchMigratableResourcesResponse`

- Response message for MigrationService.SearchMigratableResources.
- Version: v1

### `GoogleCloudAiplatformV1SearchModelDeploymentMonitoringStatsAnomaliesRequest`

- Request message for JobService.SearchModelDeploymentMonitoringStatsAnomalies.
- Version: v1

### `GoogleCloudAiplatformV1SearchModelDeploymentMonitoringStatsAnomaliesRequestStatsAnomaliesObjective`

- Stats requested for specific objective.
- Version: v1

### `GoogleCloudAiplatformV1SearchModelDeploymentMonitoringStatsAnomaliesResponse`

- Response message for JobService.SearchModelDeploymentMonitoringStatsAnomalies.
- Version: v1

### `GoogleCloudAiplatformV1SearchNearestEntitiesRequest`

- The request message for FeatureOnlineStoreService.SearchNearestEntities.
- Version: v1

### `GoogleCloudAiplatformV1SearchNearestEntitiesResponse`

- Response message for FeatureOnlineStoreService.SearchNearestEntities
- Version: v1

### `GoogleCloudAiplatformV1SecretEnvVar`

- Represents an environment variable where the value is a secret in Cloud Secret Manager.
- Version: v1

### `GoogleCloudAiplatformV1SecretRef`

- Reference to a secret stored in the Cloud Secret Manager that will provide the value for this environment variable.
- Version: v1

### `GoogleCloudAiplatformV1Segment`

- A segment of the content.
- Version: v1

### `GoogleCloudAiplatformV1SemanticGovernancePolicy`

- Represents a governance policy applied to a specific Agent and optionally a specific Tool within that Agent.
- Version: v1

### `GoogleCloudAiplatformV1SemanticGovernancePolicyEngine`

- Define a singleton SemanticGovernancePolicyEngine resource under a project and location.
- Version: v1

### `GoogleCloudAiplatformV1SemanticGovernancePolicyMcpTool`

- Represents a governance policy applied to MCP tools used by an Agent.
- Version: v1

### `GoogleCloudAiplatformV1ServiceAccountSpec`

- Configuration for the use of custom service account to run the workloads.
- Version: v1

### `GoogleCloudAiplatformV1ServingProfile`

- Configures the serving behavior for a resource-less GenAI serving.
- Version: v1

### `GoogleCloudAiplatformV1ServingProfileCmekConfig`

- Configuration for Customer-Managed Encryption Keys (CMEK).
- Version: v1

### `GoogleCloudAiplatformV1Session`

- A session contains a set of actions between users and Vertex agents.
- Version: v1

### `GoogleCloudAiplatformV1SessionEvent`

- An event represents a message from either the user or agent.
- Version: v1

### `GoogleCloudAiplatformV1SetDefaultNotebookRuntimeTemplateRequest`

- Request message for NotebookService.SetDefaultNotebookRuntimeTemplate.
- Version: v1

### `GoogleCloudAiplatformV1SetDefaultNotebookRuntimeTemplateResponse`

- Response message for NotebookService.SetDefaultNotebookRuntimeTemplate.
- Version: v1

### `GoogleCloudAiplatformV1SharePointSources`

- The SharePointSources to pass to ImportRagFiles.
- Version: v1

### `GoogleCloudAiplatformV1SharePointSourcesSharePointSource`

- An individual SharePointSource.
- Version: v1

### `GoogleCloudAiplatformV1ShieldedVmConfig`

- A set of Shielded Instance options. See Images using supported Shielded VM features (https://cloud.google.com/compute/docs/instances/modifying-shielded-vm).
- Version: v1

### `GoogleCloudAiplatformV1SlackSource`

- The Slack source for the ImportRagFilesRequest.
- Version: v1

### `GoogleCloudAiplatformV1SlackSourceSlackChannels`

- SlackChannels contains the Slack channels and corresponding access token.
- Version: v1

### `GoogleCloudAiplatformV1SlackSourceSlackChannelsSlackChannel`

- SlackChannel contains the Slack channel ID and the time range to import.
- Version: v1

### `GoogleCloudAiplatformV1SmoothGradConfig`

- Config for SmoothGrad approximation of gradients. When enabled, the gradients are approximated by averaging the gradients from noisy samples in the vicinity of the inputs. Adding noise can help improve the computed gradients. Refer to this paper for more details: https://arxiv.org/pdf/1706.03825.pdf
- Version: v1

### `GoogleCloudAiplatformV1SpeakerVoiceConfig`

- Configuration for a single speaker in a multi-speaker setup.
- Version: v1

### `GoogleCloudAiplatformV1SpecialistPool`

- SpecialistPool represents customers' own workforce to work on their data labeling jobs. It includes a group of specialist managers and workers. Managers are responsible for managing the workers in this pool as well as customers' data labeling jobs associated with this pool. Customers create specialist pool as well as start data labeling jobs on Cloud, managers and workers handle the jobs using CrowdCompute console.
- Version: v1

### `GoogleCloudAiplatformV1SpeculativeDecodingSpec`

- Configuration for Speculative Decoding.
- Version: v1

### `GoogleCloudAiplatformV1SpeculativeDecodingSpecDraftModelSpeculation`

- Draft model speculation works by using the smaller model to generate candidate tokens for speculative decoding.
- Version: v1

### `GoogleCloudAiplatformV1SpeculativeDecodingSpecNgramSpeculation`

- N-Gram speculation works by trying to find matching tokens in the previous prompt sequence and use those as speculation for generating new tokens.
- Version: v1

### `GoogleCloudAiplatformV1SpeechConfig`

- Configuration for speech generation.
- Version: v1

### `GoogleCloudAiplatformV1SpeechMetadata`

- Structured Metadata Sub-Message for Part
- Version: v1

### `GoogleCloudAiplatformV1SpreadsheetMetadata`

- Metadata describes the input spreadsheet content. Set this in `Part.spreadsheet_metadata` or `FunctionResponsePart.spreadsheet_metadata` when `inline_data` or `file_data` contains a spreadsheet to configure static spreadsheet preprocessing.
- Version: v1

### `GoogleCloudAiplatformV1StartNotebookRuntimeOperationMetadata`

- Metadata information for NotebookService.StartNotebookRuntime.
- Version: v1

### `GoogleCloudAiplatformV1StartNotebookRuntimeRequest`

- Request message for NotebookService.StartNotebookRuntime.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1StopNotebookRuntimeRequest`

- Request message for NotebookService.StopNotebookRuntime.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1StopTrialRequest`

- Request message for VizierService.StopTrial.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1StratifiedSplit`

- Assigns input data to the training, validation, and test sets so that the distribution of values found in the categorical column (as specified by the `key` field) is mirrored within each split. The fraction values determine the relative sizes of the splits. For example, if the specified column has three values, with 50% of the rows having value "A", 25% value "B", and 25% value "C", and the split fractions are specified as 80/10/10, then the training set will constitute 80% of the training data, with about 50% of the training set rows having the value "A" for the specified column, about 25% having the value "B", and about 25% having the value "C". Only the top 500 occurring values are used; any values not in the top 500 values are randomly assigned to a split. If less than three rows contain a specific value, those rows are randomly assigned. Supported only for tabular Datasets.
- Version: v1

### `GoogleCloudAiplatformV1StreamQueryReasoningEngineRequest`

- Request message for ReasoningEngineExecutionService.StreamQueryReasoningEngine.
- Version: v1

### `GoogleCloudAiplatformV1StreamRawPredictRequest`

- Request message for PredictionService.StreamRawPredict.
- Version: v1

### `GoogleCloudAiplatformV1StreamingPredictRequest`

- Request message for PredictionService.StreamingPredict. The first message must contain endpoint field and optionally input. The subsequent messages must contain input.
- Version: v1

### `GoogleCloudAiplatformV1StreamingPredictResponse`

- Response message for PredictionService.StreamingPredict.
- Version: v1

### `GoogleCloudAiplatformV1StreamingReadFeatureValuesRequest`

- Request message for FeaturestoreOnlineServingService.StreamingReadFeatureValues.
- Version: v1

### `GoogleCloudAiplatformV1StringArray`

- A list of string values.
- Version: v1

### `GoogleCloudAiplatformV1StructFieldValue`

- One field of a Struct (or object) type feature value.
- Version: v1

### `GoogleCloudAiplatformV1StructValue`

- Struct (or object) type feature value.
- Version: v1

### `GoogleCloudAiplatformV1Study`

- A message representing a Study.
- Version: v1

### `GoogleCloudAiplatformV1StudySpec`

- Represents specification of a Study.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecConvexAutomatedStoppingSpec`

- Configuration for ConvexAutomatedStoppingSpec. When there are enough completed trials (configured by min_measurement_count), for pending trials with enough measurements and steps, the policy first computes an overestimate of the objective value at max_num_steps according to the slope of the incomplete objective value curve. No prediction can be made if the curve is completely flat. If the overestimation is worse than the best objective value of the completed trials, this pending trial will be early-stopped, but a last measurement will be added to the pending trial with max_num_steps and predicted objective value from the autoregression model.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecDecayCurveAutomatedStoppingSpec`

- The decay curve automated stopping rule builds a Gaussian Process Regressor to predict the final objective value of a Trial based on the already completed Trials and the intermediate measurements of the current Trial. Early stopping is requested for the current Trial if there is very low probability to exceed the optimal value found so far.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecMedianAutomatedStoppingSpec`

- The median automated stopping rule stops a pending Trial if the Trial's best objective_value is strictly below the median 'performance' of all completed Trials reported up to the Trial's last measurement. Currently, 'performance' refers to the running average of the objective values reported by the Trial in each measurement.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecMetricSpec`

- Represents a metric to optimize.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecMetricSpecSafetyMetricConfig`

- Used in safe optimization to specify threshold levels and risk tolerance.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpec`

- Represents a single parameter to optimize.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecCategoricalValueSpec`

- Value specification for a parameter in `CATEGORICAL` type.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpec`

- Represents a parameter spec with condition from its parent parameter.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecCategoricalValueCondition`

- Represents the spec to match categorical values from parent parameter.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecDiscreteValueCondition`

- Represents the spec to match discrete values from parent parameter.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecIntValueCondition`

- Represents the spec to match integer values from parent parameter.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecDiscreteValueSpec`

- Value specification for a parameter in `DISCRETE` type.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecDoubleValueSpec`

- Value specification for a parameter in `DOUBLE` type.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecParameterSpecIntegerValueSpec`

- Value specification for a parameter in `INTEGER` type.
- Version: v1

### `GoogleCloudAiplatformV1StudySpecStudyStoppingConfig`

- The configuration (stopping conditions) for automated stopping of a Study. Conditions include trial budgets, time budgets, and convergence detection.
- Version: v1

### `GoogleCloudAiplatformV1StudyTimeConstraint`

- Time-based Constraint for Study
- Version: v1

### `GoogleCloudAiplatformV1SuggestTrialsMetadata`

- Details of operations that perform Trials suggestion.
- Version: v1

### `GoogleCloudAiplatformV1SuggestTrialsRequest`

- Request message for VizierService.SuggestTrials.
- Version: v1

### `GoogleCloudAiplatformV1SuggestTrialsResponse`

- Response message for VizierService.SuggestTrials.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationHelpfulnessInput`

- Input for summarization helpfulness metric.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationHelpfulnessInstance`

- Spec for summarization helpfulness instance.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationHelpfulnessResult`

- Spec for summarization helpfulness result.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationHelpfulnessSpec`

- Spec for summarization helpfulness score metric.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationQualityInput`

- Input for summarization quality metric.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationQualityInstance`

- Spec for summarization quality instance.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationQualityResult`

- Spec for summarization quality result.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationQualitySpec`

- Spec for summarization quality score metric.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationVerbosityInput`

- Input for summarization verbosity metric.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationVerbosityInstance`

- Spec for summarization verbosity instance.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationVerbosityResult`

- Spec for summarization verbosity result.
- Version: v1

### `GoogleCloudAiplatformV1SummarizationVerbositySpec`

- Spec for summarization verbosity score metric.
- Version: v1

### `GoogleCloudAiplatformV1SummaryMetrics`

- The summary metrics for the evaluation run.
- Version: v1

### `GoogleCloudAiplatformV1SupervisedHyperParameters`

- Hyperparameters for SFT.
- Version: v1

### `GoogleCloudAiplatformV1SupervisedTuningDataStats`

- Tuning data statistics for Supervised Tuning.
- Version: v1

### `GoogleCloudAiplatformV1SupervisedTuningDatasetDistribution`

- Dataset distribution for Supervised Tuning.
- Version: v1

### `GoogleCloudAiplatformV1SupervisedTuningDatasetDistributionDatasetBucket`

- Dataset bucket used to create a histogram for the distribution given a population of values.
- Version: v1

### `GoogleCloudAiplatformV1SupervisedTuningSpec`

- Tuning Spec for Supervised Tuning for first party models.
- Version: v1

### `GoogleCloudAiplatformV1SuspendOnlineEvaluatorOperationMetadata`

- Metadata for the SuspendOnlineEvaluator operation.
- Version: v1

### `GoogleCloudAiplatformV1SuspendOnlineEvaluatorRequest`

- Request message for SuspendOnlineEvaluator.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1SyncFeatureViewRequest`

- Request message for FeatureOnlineStoreAdminService.SyncFeatureView.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1SyncFeatureViewResponse`

- Response message for FeatureOnlineStoreAdminService.SyncFeatureView.
- Version: v1

### `GoogleCloudAiplatformV1SyntheticExample`

- A single instance of generated synthetic data. Each example is made up of one or more named fields, as defined in `OutputFieldSpec`. These examples are used as few-shot examples to show the model what you want (in `GenerateSyntheticDataRequest.examples`) and to return generated examples in the response (in `GenerateSyntheticDataResponse.synthetic_examples`).
- Version: v1

### `GoogleCloudAiplatformV1SyntheticField`

- Represents a single named field within a synthetic example, consisting of a name and the actual content.
- Version: v1

### `GoogleCloudAiplatformV1TFRecordDestination`

- The storage details for TFRecord output content.
- Version: v1

### `GoogleCloudAiplatformV1TaskDescriptionStrategy`

- Defines a generation strategy based on a general task description.
- Version: v1

### `GoogleCloudAiplatformV1Teammate`

- One identity an agent is allowed to contact. A message rather than a bare string so a teammate can carry more than an address -- a display name, a group rather than a person, a scope limiting which surfaces the agent may reach them on -- without a breaking change to `AllowedTeammates`. Every field is optional, but a teammate identifying nobody is meaningless: at least one identifier must be set, and `UpdateAgent` rejects a teammate with none.
- Version: v1

### `GoogleCloudAiplatformV1Tenant`

- Represents an enterprise tenant.
- Version: v1

### Shape of `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "columnName": "string",
  "invalidValuesAllowed": "boolean"
}
```

### Example `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "columnName": "",
  "invalidValuesAllowed": false
}
```

## Options / Props

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextArrayTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `invalidValuesAllowed` | boolean | If invalid values is allowed, the training pipeline will create a boolean feature that indicated whether the value is valid. Otherwise, the training pipeline will discard the input row from trainining data. |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTablesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDataItemsBigqueryUri` | string | BigQuery destination uri for exported evaluated examples. |
| `trainCostMilliNodeHours` | string (int64) | Output only. The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextClassification` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextClassificationInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextClassificationInputs` fields

| Field | Type | Description |
|---|---|---|
| `multiLabel` | boolean | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextExtraction` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextExtractionInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextSentiment` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextSentimentInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlTextSentimentInputs` fields

| Field | Type | Description |
|---|---|---|
| `sentimentMax` | integer (int32) | A sentiment is expressed as an integer ordinal, where higher value means a more positive sentiment. The range of sentiments that will be used is between 0 and sentimentMax (inclusive on both ends), and all the values in the range must be represented in the dataset before a model can be created. Only the Annotations with this sentimentMax will be used for training. sentimentMax value must be between 1 and 10 (inclusive). |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoActionRecognition` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoActionRecognitionInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoActionRecognitionInputs` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `MOBILE_VERSATILE_1`, `MOBILE_JETSON_VERSATILE_1`, `MOBILE_CORAL_VERSATILE_1`. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoClassification` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoClassificationInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoClassificationInputs` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `MOBILE_VERSATILE_1`, `MOBILE_JETSON_VERSATILE_1`. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoObjectTracking` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoObjectTrackingInputs | The input parameters of this TrainingJob. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutoMlVideoObjectTrackingInputs` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | — Values: `MODEL_TYPE_UNSPECIFIED`, `CLOUD`, `MOBILE_VERSATILE_1`, `MOBILE_CORAL_VERSATILE_1`, `MOBILE_CORAL_LOW_LATENCY_1`, `MOBILE_JETSON_VERSATILE_1`, `MOBILE_JETSON_LOW_LATENCY_1`. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionAutomlImageTrainingTunableParameter` fields

| Field | Type | Description |
|---|---|---|
| `checkpointName` | string | Optional. An unique name of pretrained model checkpoint provided in model garden, it will be mapped to a GCS location internally. |
| `datasetConfig` | `map<string, string>` | Customizable dataset settings, used in the `model_garden_trainer`. |
| `studySpec` | GoogleCloudAiplatformV1StudySpec | Optioinal. StudySpec of hyperparameter tuning job. Required for `model_garden_trainer`. |
| `trainerConfig` | `map<string, string>` | Customizable trainer settings, used in the `model_garden_trainer`. |
| `trainerType` | string enum | — Values: `TRAINER_TYPE_UNSPECIFIED`, `AUTOML_TRAINER`, `MODEL_GARDEN_TRAINER`. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionCustomJobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `backingCustomJob` | string | The resource name of the CustomJob that has been created to carry out this custom task. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionCustomTask` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1CustomJobSpec | The input parameters of this CustomTask. |
| `metadata` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionCustomJobMetadata | The metadata information. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig` fields

| Field | Type | Description |
|---|---|---|
| `destinationBigqueryUri` | string | URI of desired destination BigQuery table. Expected format: `bq://{project_id}:{dataset_id}:{table}` If not specified, then results are exported to the following auto-created BigQuery table: `{project_id}:export_evaluated_examples_{model_name}_{yyyy_MM_dd'T'HH_mm_ss_SSS'Z'}.evaluated_examples` |
| `overrideExistingTable` | boolean | If true and an export destination is specified, then the contents of the destination are overwritten. Otherwise, if the export destination already exists, then the export operation fails. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHierarchyConfig` fields

| Field | Type | Description |
|---|---|---|
| `groupColumns` | `array<string>` | A list of time series attribute column names that define the time series hierarchy. Only one level of hierarchy is supported, ex. 'region' for a hierarchy of stores or 'department' for a hierarchy of products. If multiple columns are specified, time series will be grouped by their combined values, ex. ('blue', 'large') for 'color' and 'size', up to 5 columns are accepted. If no group columns are specified, all time series are considered to be part of the same group. |
| `groupTemporalTotalWeight` | number (double) | The weight of the loss for predictions aggregated over both the horizon and time series in the same hierarchy group. |
| `groupTotalWeight` | number (double) | The weight of the loss for predictions aggregated over time series in the same group. |
| `temporalTotalWeight` | number (double) | The weight of the loss for predictions aggregated over the horizon for a single time series. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningJobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `backingHyperparameterTuningJob` | string | The resource name of the HyperparameterTuningJob that has been created to carry out this HyperparameterTuning task. |
| `bestTrialBackingCustomJob` | string | The resource name of the CustomJob that has been created to run the best Trial of this HyperparameterTuning task. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningJobSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxFailedTrialCount` | integer (int32) | The number of failed Trials that need to be seen before failing the HyperparameterTuningJob. If set to 0, Vertex AI decides how many Trials must fail before the whole job fails. |
| `maxTrialCount` | integer (int32) | The desired total number of Trials. |
| `parallelTrialCount` | integer (int32) | The desired number of Trials to run in parallel. |
| `studySpec` | GoogleCloudAiplatformV1StudySpec | Study configuration of the HyperparameterTuningJob. |
| `trialJobSpec` | GoogleCloudAiplatformV1CustomJobSpec | The spec of a trial job. The same spec applies to the CustomJobs created in all the trials. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningTask` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningJobSpec | The input parameters of this HyperparameterTuningTask. |
| `metadata` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHyperparameterTuningJobMetadata | The metadata information. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecasting` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingMetadata | The metadata information. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputs` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the time series forcasting training. |
| `availableAtForecastColumns` | `array<string>` | Names of columns that are available and provided when a forecast is requested. These columns contain information for the given entity (identified by the time_series_identifier_column column) that is known at forecast. For example, predicted weather for a specific day. |
| `contextWindow` | string (int64) | The amount of time into the past training and prediction data is used for model training and prediction respectively. Expressed in number of units defined by the `data_granularity` field. |
| `dataGranularity` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsGranularity | Expected difference in time granularity between rows in the data. |
| `exportEvaluatedDataItemsConfig` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig | Configuration for exporting test set predictions to a BigQuery table. If this configuration is absent, then the export is not performed. |
| `forecastHorizon` | string (int64) | The amount of time into the future for which forecasted values for the target are returned. Expressed in number of units defined by the `data_granularity` field. |
| `hierarchyConfig` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHierarchyConfig | Configuration that defines the hierarchical relationship of time series and parameters for hierarchical forecasting strategies. |
| `holidayRegions` | `array<string>` | The geographical region based on which the holiday effect is applied in modeling by adding holiday categorical array feature that include all holidays matching the date. This option only allowed when data_granularity is day. By default, holiday effect modeling is disabled. To turn it on, specify the holiday region using this option. |
| `optimizationObjective` | string | Objective function the model is optimizing towards. The training process creates a model that optimizes the value of the objective function over the validation set. The supported optimization objectives: \* "minimize-rmse" (default) - Minimize root-mean-squared error (RMSE). \* "minimize-mae" - Minimize mean-absolute error (MAE). \* "minimize-rmsle" - Minimize root-mean-squared log error (RMSLE). \* "minimize-rmspe" - Minimize root-mean-squared percentage error (RMSPE). \* "minimize-wape-mae" - Minimize the combination of weighted absolute percentage error (WAPE) and mean-absolute-error (MAE). \* "minimize-quantile-loss" - Minimize the quantile loss at the quantiles defined in `quantiles`. \* "minimize-mape" - Minimize the mean absolute percentage error. |
| `quantiles` | `array<number (double)>` | Quantiles to use for minimize-quantile-loss `optimization_objective`. Up to 5 quantiles are allowed of values between 0 and 1, exclusive. Required if the value of optimization_objective is minimize-quantile-loss. Represents the percent quantiles to use for that objective. Quantiles must be unique. |
| `targetColumn` | string | The name of the column that the Model is to predict values for. This column must be unavailable at forecast. |
| `timeColumn` | string | The name of the column that identifies time order in the time series. This column must be available at forecast. |
| `timeSeriesAttributeColumns` | `array<string>` | Column names that should be used as attribute columns. The value of these columns does not vary as a function of time. For example, store ID or item color. |
| `timeSeriesIdentifierColumn` | string | The name of the column that identifies the time series. |
| `trainBudgetMilliNodeHours` | string (int64) | Required. The train budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The training cost of the model will not exceed this budget. The final cost will be attempted to be close to the budget, though may end up being (even) noticeably smaller - at the backend's discretion. This especially may happen when further model training ceases to provide any improvements. If the budget is set to a value known to be insufficient to train a model for the given dataset, the training won't be attempted and will error. The train budget must be between 1,000 and 72,000 milli node hours, inclusive. |
| `transformations` | `array<GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformation>` | Each transformation will apply transform function to given input column. And the result will be used for training. When creating transformation for BigQuery Struct column, the column should be flattened using "." as the delimiter. |
| `unavailableAtForecastColumns` | `array<string>` | Names of columns that are unavailable when a forecast is requested. This column contains information for the given entity (identified by the time_series_identifier_column) that is unknown before the forecast For example, actual weather on a given day. |
| `validationOptions` | string | Validation options for the data validation component. The available options are: \* "fail-pipeline" - default, will validate against the validation and fail the pipeline if it fails. \* "ignore-validation" - ignore the results of the validation and continue |
| `weightColumn` | string | Column name that should be used as the weight column. Higher values in this column give more importance to the row during model training. The column must have numeric values between 0 and 10000 inclusively; 0 means the row is ignored for training. If weight column field is not set, then all rows are assumed to have equal weight of 1. This column must be available at forecast. |
| `windowConfig` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionWindowConfig | Config containing strategy for generating sliding windows. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsGranularity` fields

| Field | Type | Description |
|---|---|---|
| `quantity` | string (int64) | The number of granularity_units between data points in the training data. If `granularity_unit` is `minute`, can be 1, 5, 10, 15, or 30. For all other values of `granularity_unit`, must be 1. |
| `unit` | string | The time granularity unit of this time period. The supported units are: \* "minute" \* "hour" \* "day" \* "week" \* "month" \* "year" |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformation` fields

| Field | Type | Description |
|---|---|---|
| `auto` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationAutoTransformation | — |
| `categorical` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationCategoricalTransformation | — |
| `numeric` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationNumericTransformation | — |
| `text` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTextTransformation | — |
| `timestamp` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTimestampTransformation | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationAutoTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationCategoricalTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionSeq2SeqPlusForecastingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDataItemsBigqueryUri` | string | BigQuery destination uri for exported evaluated examples. |
| `trainCostMilliNodeHours` | string (int64) | Output only. The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecasting` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputs | The input parameters of this TrainingJob. |
| `metadata` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingMetadata | The metadata information. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputs` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the time series forcasting training. |
| `availableAtForecastColumns` | `array<string>` | Names of columns that are available and provided when a forecast is requested. These columns contain information for the given entity (identified by the time_series_identifier_column column) that is known at forecast. For example, predicted weather for a specific day. |
| `contextWindow` | string (int64) | The amount of time into the past training and prediction data is used for model training and prediction respectively. Expressed in number of units defined by the `data_granularity` field. |
| `dataGranularity` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsGranularity | Expected difference in time granularity between rows in the data. |
| `exportEvaluatedDataItemsConfig` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionExportEvaluatedDataItemsConfig | Configuration for exporting test set predictions to a BigQuery table. If this configuration is absent, then the export is not performed. |
| `forecastHorizon` | string (int64) | The amount of time into the future for which forecasted values for the target are returned. Expressed in number of units defined by the `data_granularity` field. |
| `hierarchyConfig` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionHierarchyConfig | Configuration that defines the hierarchical relationship of time series and parameters for hierarchical forecasting strategies. |
| `holidayRegions` | `array<string>` | The geographical region based on which the holiday effect is applied in modeling by adding holiday categorical array feature that include all holidays matching the date. This option only allowed when data_granularity is day. By default, holiday effect modeling is disabled. To turn it on, specify the holiday region using this option. |
| `optimizationObjective` | string | Objective function the model is optimizing towards. The training process creates a model that optimizes the value of the objective function over the validation set. The supported optimization objectives: \* "minimize-rmse" (default) - Minimize root-mean-squared error (RMSE). \* "minimize-mae" - Minimize mean-absolute error (MAE). \* "minimize-rmsle" - Minimize root-mean-squared log error (RMSLE). \* "minimize-rmspe" - Minimize root-mean-squared percentage error (RMSPE). \* "minimize-wape-mae" - Minimize the combination of weighted absolute percentage error (WAPE) and mean-absolute-error (MAE). \* "minimize-quantile-loss" - Minimize the quantile loss at the quantiles defined in `quantiles`. \* "minimize-mape" - Minimize the mean absolute percentage error. |
| `quantiles` | `array<number (double)>` | Quantiles to use for minimize-quantile-loss `optimization_objective`. Up to 5 quantiles are allowed of values between 0 and 1, exclusive. Required if the value of optimization_objective is minimize-quantile-loss. Represents the percent quantiles to use for that objective. Quantiles must be unique. |
| `targetColumn` | string | The name of the column that the Model is to predict values for. This column must be unavailable at forecast. |
| `timeColumn` | string | The name of the column that identifies time order in the time series. This column must be available at forecast. |
| `timeSeriesAttributeColumns` | `array<string>` | Column names that should be used as attribute columns. The value of these columns does not vary as a function of time. For example, store ID or item color. |
| `timeSeriesIdentifierColumn` | string | The name of the column that identifies the time series. |
| `trainBudgetMilliNodeHours` | string (int64) | Required. The train budget of creating this model, expressed in milli node hours i.e. 1,000 value in this field means 1 node hour. The training cost of the model will not exceed this budget. The final cost will be attempted to be close to the budget, though may end up being (even) noticeably smaller - at the backend's discretion. This especially may happen when further model training ceases to provide any improvements. If the budget is set to a value known to be insufficient to train a model for the given dataset, the training won't be attempted and will error. The train budget must be between 1,000 and 72,000 milli node hours, inclusive. |
| `transformations` | `array<GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformation>` | Each transformation will apply transform function to given input column. And the result will be used for training. When creating transformation for BigQuery Struct column, the column should be flattened using "." as the delimiter. |
| `unavailableAtForecastColumns` | `array<string>` | Names of columns that are unavailable when a forecast is requested. This column contains information for the given entity (identified by the time_series_identifier_column) that is unknown before the forecast For example, actual weather on a given day. |
| `validationOptions` | string | Validation options for the data validation component. The available options are: \* "fail-pipeline" - default, will validate against the validation and fail the pipeline if it fails. \* "ignore-validation" - ignore the results of the validation and continue |
| `weightColumn` | string | Column name that should be used as the weight column. Higher values in this column give more importance to the row during model training. The column must have numeric values between 0 and 10000 inclusively; 0 means the row is ignored for training. If weight column field is not set, then all rows are assumed to have equal weight of 1. This column must be available at forecast. |
| `windowConfig` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionWindowConfig | Config containing strategy for generating sliding windows. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsGranularity` fields

| Field | Type | Description |
|---|---|---|
| `quantity` | string (int64) | The number of granularity_units between data points in the training data. If `granularity_unit` is `minute`, can be 1, 5, 10, 15, or 30. For all other values of `granularity_unit`, must be 1. |
| `unit` | string | The time granularity unit of this time period. The supported units are: \* "minute" \* "hour" \* "day" \* "week" \* "month" \* "year" |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformation` fields

| Field | Type | Description |
|---|---|---|
| `auto` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationAutoTransformation | — |
| `categorical` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationCategoricalTransformation | — |
| `numeric` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationNumericTransformation | — |
| `text` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTextTransformation | — |
| `timestamp` | GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTimestampTransformation | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationAutoTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationCategoricalTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationNumericTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTextTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingInputsTransformationTimestampTransformation` fields

| Field | Type | Description |
|---|---|---|
| `columnName` | string | — |
| `timeFormat` | string | The format in which that time field is expressed. The time_format must either be one of: \* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds` (for respectively number of seconds, milliseconds, microseconds and nanoseconds since start of the Unix epoch); or be written in `strftime` syntax. If time_format is not set, then the default format is RFC 3339 `date-time` format, where `time-offset` = `"Z"` (e.g. 1985-04-12T23:20:50.52Z) |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionTftForecastingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDataItemsBigqueryUri` | string | BigQuery destination uri for exported evaluated examples. |
| `trainCostMilliNodeHours` | string (int64) | Output only. The actual training cost of the model, expressed in milli node hours, i.e. 1,000 value in this field means 1 node hour. Guaranteed to not exceed the train budget. |

### `GoogleCloudAiplatformV1SchemaTrainingjobDefinitionWindowConfig` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | Name of the column that should be used to generate sliding windows. The column should contain either booleans or string booleans; if the value of the row is True, generate a sliding window with the horizon starting at that row. The column will not be used as a feature in training. |
| `maxCount` | string (int64) | Maximum number of windows that should be generated across all time series. |
| `strideLength` | string (int64) | Stride length used to generate input examples. Within one time series, every {$STRIDE_LENGTH} rows will be used to generate a sliding window. |

### `GoogleCloudAiplatformV1SchemaVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (double) | X coordinate of the vertex, normalized to \[0.0, 1.0\]. |
| `y` | number (double) | Y coordinate of the vertex, normalized to \[0.0, 1.0\]. |

### `GoogleCloudAiplatformV1SchemaVideoActionRecognitionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `timeSegment` | GoogleCloudAiplatformV1SchemaTimeSegment | This Annotation applies to the time period represented by the TimeSegment. If it's not set, the Annotation applies to the whole video. |

### `GoogleCloudAiplatformV1SchemaVideoClassificationAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSpecId` | string | The resource Id of the AnnotationSpec that this Annotation pertains to. |
| `displayName` | string | The display name of the AnnotationSpec that this Annotation pertains to. |
| `timeSegment` | GoogleCloudAiplatformV1SchemaTimeSegment | This Annotation applies to the time period represented by the TimeSegment. If it's not set, the Annotation applies to the whole video. |

### `GoogleCloudAiplatformV1SchemaVideoDataItem` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Required. Google Cloud Storage URI points to the original video in user's bucket. The video is up to 50 GB in size and up to 3 hour in duration. |
| `mimeType` | string | Output only. The mime type of the content of the video. Only the videos in below listed mime types are supported. Supported mime_type: - video/mp4 - video/avi - video/quicktime |

### `GoogleCloudAiplatformV1SchemaVideoDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataItemSchemaUri` | string | Points to a YAML file stored on Google Cloud Storage describing payload of the Video DataItems that belong to this Dataset. |
| `gcsBucket` | string | Google Cloud Storage Bucket name that contains the blob data of this Dataset. |

### `GoogleCloudAiplatformV1SchemaVideoObjectTrackingAnnotation` fields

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

### `GoogleCloudAiplatformV1SchemaVisualInspectionClassificationLabelSavedQueryMetadata` fields

| Field | Type | Description |
|---|---|---|
| `multiLabel` | boolean | Whether or not the classification label is multi_label. |

### `GoogleCloudAiplatformV1SearchAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<GoogleCloudAiplatformV1Agent>` | The agents matching the request. |
| `nextPageToken` | string | A token to retrieve the next page of results. |

### `GoogleCloudAiplatformV1SearchDataItemsResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataItemViews` | `array<GoogleCloudAiplatformV1DataItemView>` | The DataItemViews read. |
| `nextPageToken` | string | A token to retrieve next page of results. Pass to SearchDataItemsRequest.page_token to obtain that page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1SearchEntryPoint` fields

| Field | Type | Description |
|---|---|---|
| `renderedContent` | string | Optional. An HTML snippet that can be embedded in a web page or an application's webview. This snippet displays a search result, including the title, URL, and a brief description of the search result. |
| `sdkBlob` | string (byte) | Optional. A base64-encoded JSON object that contains a list of search queries and their corresponding search URLs. This information can be used to build a custom search UI. |

### `GoogleCloudAiplatformV1SearchFeaturesResponse` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudAiplatformV1Feature>` | The Features matching the request. Fields returned: \* `name` \* `description` \* `labels` \* `create_time` \* `update_time` |
| `nextPageToken` | string | A token, which can be sent as SearchFeaturesRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1SearchMigratableResourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter for your search. You can use the following types of filters: \* Resource type filters. The following strings filter for a specific type of MigratableResource: \* `ml_engine_model_version:*` \* `automl_model:*` \* `automl_dataset:*` \* `data_labeling_dataset:*` \* "Migrated or not" filters. The following strings filter for resources that either have or have not already been migrated: \* `last_migrate_time:*` filters for migrated resources. \* `NOT last_migrate_time:*` filters for not yet migrated resources. |
| `pageSize` | integer (int32) | The standard page size. The default and maximum value is 100. |
| `pageToken` | string | The standard page token. |

### `GoogleCloudAiplatformV1SearchMigratableResourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `migratableResources` | `array<GoogleCloudAiplatformV1MigratableResource>` | All migratable resources that can be migrated to the location specified in the request. |
| `nextPageToken` | string | The standard next-page token. The migratable_resources may not fill page_size in SearchMigratableResourcesRequest even when there are subsequent pages. |

### `GoogleCloudAiplatformV1SearchModelDeploymentMonitoringStatsAnomaliesRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | Required. The DeployedModel ID of the \[ModelDeploymentMonitoringObjectiveConfig.deployed_model_id\]. |
| `endTime` | string (google-datetime) | The latest timestamp of stats being generated. If not set, indicates feching stats till the latest possible one. |
| `featureDisplayName` | string | The feature display name. If specified, only return the stats belonging to this feature. Format: ModelMonitoringStatsAnomalies.FeatureHistoricStatsAnomalies.feature_display_name, example: "user_destination". |
| `objectives` | `array<GoogleCloudAiplatformV1SearchModelDeploymentMonitoringStatsAnomaliesRequestStatsAnomaliesObjective>` | Required. Objectives of the stats to retrieve. |
| `pageSize` | integer (int32) | The standard list page size. |
| `pageToken` | string | A page token received from a previous JobService.SearchModelDeploymentMonitoringStatsAnomalies call. |
| `startTime` | string (google-datetime) | The earliest timestamp of stats being generated. If not set, indicates fetching stats till the earliest possible one. |

### `GoogleCloudAiplatformV1SearchModelDeploymentMonitoringStatsAnomaliesRequestStatsAnomaliesObjective` fields

| Field | Type | Description |
|---|---|---|
| `topFeatureCount` | integer (int32) | If set, all attribution scores between SearchModelDeploymentMonitoringStatsAnomaliesRequest.start_time and SearchModelDeploymentMonitoringStatsAnomaliesRequest.end_time are fetched, and page token doesn't take effect in this case. Only used to retrieve attribution score for the top Features which has the highest attribution score in the latest monitoring run. |
| `type` | string enum | — Values: `MODEL_DEPLOYMENT_MONITORING_OBJECTIVE_TYPE_UNSPECIFIED`, `RAW_FEATURE_SKEW`, `RAW_FEATURE_DRIFT`, `FEATURE_ATTRIBUTION_SKEW`, `FEATURE_ATTRIBUTION_DRIFT`. |

### `GoogleCloudAiplatformV1SearchModelDeploymentMonitoringStatsAnomaliesResponse` fields

| Field | Type | Description |
|---|---|---|
| `monitoringStats` | `array<GoogleCloudAiplatformV1ModelMonitoringStatsAnomalies>` | Stats retrieved for requested objectives. There are at most 1000 ModelMonitoringStatsAnomalies.FeatureHistoricStatsAnomalies.prediction_stats in the response. |
| `nextPageToken` | string | The page token that can be used by the next JobService.SearchModelDeploymentMonitoringStatsAnomalies call. |

### `GoogleCloudAiplatformV1SearchNearestEntitiesRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1NearestNeighborQuery | Required. The query. |
| `returnFullEntity` | boolean | Optional. If set to true, the full entities (including all vector values and metadata) of the nearest neighbors are returned; otherwise only entity id of the nearest neighbors will be returned. Note that returning full entities will significantly increase the latency and cost of the query. |

### `GoogleCloudAiplatformV1SearchNearestEntitiesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nearestNeighbors` | GoogleCloudAiplatformV1NearestNeighbors | The nearest neighbors of the query entity. |

### `GoogleCloudAiplatformV1SecretEnvVar` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Name of the secret environment variable. |
| `secretRef` | GoogleCloudAiplatformV1SecretRef | Required. Reference to a secret stored in the Cloud Secret Manager that will provide the value for this environment variable. |

### `GoogleCloudAiplatformV1SecretRef` fields

| Field | Type | Description |
|---|---|---|
| `secret` | string | Required. The name of the secret in Cloud Secret Manager. Format: {secret_name}. |
| `version` | string | The Cloud Secret Manager secret version. Can be 'latest' for the latest version, an integer for a specific version, or a version alias. |

### `GoogleCloudAiplatformV1Segment` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Output only. The end index of the segment in the `Part`, measured in bytes. This marks the end of the segment and is exclusive, meaning the segment includes content up to, but not including, the byte at this index. |
| `partIndex` | integer (int32) | Output only. The index of the `Part` object that this segment belongs to. This is useful for associating the segment with a specific part of the content. |
| `startIndex` | integer (int32) | Output only. The start index of the segment in the `Part`, measured in bytes. This marks the beginning of the segment and is inclusive, meaning the byte at this index is the first byte of the segment. |
| `text` | string | Output only. The text of the segment. |

### `GoogleCloudAiplatformV1SemanticGovernancePolicy` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Required. The name of the agent in Agent Registry that is affected by this policy. Format: `projects/{project}/locations/{location}/agents/{agent}` |
| `agentIdentity` | string | Output only. Represents the principal of the agent, used by the Policy Decision Point (PDP) for governance checks. For more information, see https://docs.cloud.google.com/agent-builder/agent-engine/agent-identity Format: `principal://TRUST_DOMAIN/NAMESPACE/AGENT_NAME` Example: `principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID` |
| `agentResponseCustomization` | GoogleCloudAiplatformV1AgentResponseCustomization | Optional. Settings for customizing the agent's response to end users when this policy is evaluated, such as messages displayed when the policy denies a request. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicy was created. |
| `description` | string | Optional. The description of the SemanticGovernancePolicy. |
| `displayName` | string | Optional. The user-defined name of the SemanticGovernancePolicy. |
| `dryRun` | boolean | Optional. If true, this policy is evaluated and its result is reported, but the policy is not enforced: a violation does not block the agent's action. Use this to validate a policy against real traffic before turning enforcement on. Defaults to `false`, meaning the policy is enforced. This setting applies only to this policy. If the SemanticGovernancePolicyEngine for the project is itself in dry run, every policy behaves as dry run regardless of this field. |
| `etag` | string | Optional. Used to perform consistent read-modify-write transactions. If provided, the request will only succeed if the etag matches the current value. Otherwise, an ABORTED error will be returned. |
| `mcpTools` | `array<GoogleCloudAiplatformV1SemanticGovernancePolicyMcpTool>` | Optional. The McpTools that are affected by this policy. |
| `name` | string | Identifier. Resource name of the SemanticGovernancePolicy. |
| `naturalLanguageConstraint` | string | Required. The natural language constraint of the SemanticGovernancePolicy. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicy was last updated. |

### `GoogleCloudAiplatformV1SemanticGovernancePolicyEngine` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicyEngine was created. |
| `gatewayConfigs` | `map<string, GoogleCloudAiplatformV1GatewayConfig>` | Optional. Configurations for gateways. The keys are user-defined names for each gateway. At most 5 gateway configurations are allowed. |
| `ipAddress` | string | Output only. The private IPv4 address of the PSC endpoint. |
| `name` | string | Identifier. The resource name of the SemanticGovernancePolicyEngine. Format: projects/{project}/locations/{location}/semanticGovernancePolicyEngine |
| `pscForwardingRule` | string | Output only. The URI of the PSC endpoint resource created in customer project. Format: projects/{project}/regions/{region}/forwardingRules/{forwarding_rule} |
| `pscServiceAttachment` | string | Output only. URI of the PSC attachment resource provided by SGP. Format: projects/{project}/regions/{region}/serviceAttachments/{service_attachment} |
| `state` | string enum | Output only. The state of the SemanticGovernancePolicyEngine. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `ACTIVE`, `DEPROVISIONING`, `INACTIVE`, `FAILED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this SemanticGovernancePolicyEngine was last updated. |

### `GoogleCloudAiplatformV1SemanticGovernancePolicyMcpTool` fields

| Field | Type | Description |
|---|---|---|
| `mcpServer` | string | Required. The resource name of the McpServer in Agent Registry that is affected by this policy. Format: `projects/{project}/locations/{location}/mcpServers/{mcp_server}` |
| `tools` | `array<string>` | Required. The resource names of the tools used by the Agent that is affected by this policy. Currently, exactly one tool must be specified. |

### `GoogleCloudAiplatformV1ServiceAccountSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableCustomServiceAccount` | boolean | Required. If true, custom user-managed service account is enforced to run any workloads (for example, Vertex Jobs) on the resource. Otherwise, uses the Vertex AI Custom Code Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents). |
| `serviceAccount` | string | Optional. Required when all below conditions are met \* `enable_custom_service_account` is true; \* any runtime is specified via `ResourceRuntimeSpec` on creation time, for example, Ray The users must have `iam.serviceAccounts.actAs` permission on this service account and then the specified runtime containers will run as it. Do not set this field if you want to submit jobs using custom service account to this PersistentResource after creation, but only specify the `service_account` inside the job. |

### `GoogleCloudAiplatformV1ServingProfile` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfig` | GoogleCloudAiplatformV1ServingProfileCmekConfig | CMEK configuration for the ServingProfile. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the ServingProfile was created. |
| `description` | string | Optional. The description of the ServingProfile. |
| `displayName` | string | Required. The display name of the ServingProfile. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `name` | string | Identifier. The resource name of the ServingProfile. |
| `scope` | string enum | Required. The specific API this ServingProfile applies to. Values: `SERVING_PROFILE_SCOPE_UNSPECIFIED`, `GEMINI_LIVE`, `INTERACTIONS_API`, `RESPONSE_API`, `VOICES_API`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the ServingProfile was last updated. |

### `GoogleCloudAiplatformV1ServingProfileCmekConfig` fields

| Field | Type | Description |
|---|---|---|
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Required. The customer-managed encryption key spec for the Serving Profile. |

### `GoogleCloudAiplatformV1Session` fields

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

### `GoogleCloudAiplatformV1SessionEvent` fields

| Field | Type | Description |
|---|---|---|
| `actions` | GoogleCloudAiplatformV1EventActions | Optional. Actions executed by the agent. |
| `author` | string | Required. The name of the agent that sent the event, or user. |
| `content` | GoogleCloudAiplatformV1Content | Optional. Content of the event provided by the author. |
| `errorCode` | string | Optional. Error code if the response is an error. Code varies by model. |
| `errorMessage` | string | Optional. Error message if the response is an error. |
| `eventMetadata` | GoogleCloudAiplatformV1EventMetadata | Optional. Metadata relating to this event. |
| `invocationId` | string | Required. The invocation id of the event, multiple events can have the same invocation id. |
| `name` | string | Identifier. The resource name of the event. Format:`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}/events/{event}`. |
| `rawEvent` | `map<string, any>` | Optional. Weakly typed raw event data in proto struct format. |
| `timestamp` | string (google-datetime) | Required. Timestamp when the event was created on client side. |

### `GoogleCloudAiplatformV1SetDefaultNotebookRuntimeTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The resource name of the NotebookRuntimeTemplate to set as default. Format: `projects/{project}/locations/{location}/notebookRuntimeTemplates/{notebook_runtime_template}` |

### `GoogleCloudAiplatformV1SetDefaultNotebookRuntimeTemplateResponse` fields

| Field | Type | Description |
|---|---|---|
| `notebookRuntimeTemplate` | GoogleCloudAiplatformV1NotebookRuntimeTemplate | The NotebookRuntimeTemplate that was set as default. |

### `GoogleCloudAiplatformV1SharePointSources` fields

| Field | Type | Description |
|---|---|---|
| `sharePointSources` | `array<GoogleCloudAiplatformV1SharePointSourcesSharePointSource>` | The SharePoint sources. |

### `GoogleCloudAiplatformV1SharePointSourcesSharePointSource` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | The Application ID for the app registered in Microsoft Azure Portal. The application must also be configured with MS Graph permissions "Files.ReadAll", "Sites.ReadAll" and BrowserSiteLists.Read.All. |
| `clientSecret` | GoogleCloudAiplatformV1ApiAuthApiKeyConfig | The application secret for the app registered in Azure. |
| `driveId` | string | The ID of the drive to download from. |
| `driveName` | string | The name of the drive to download from. |
| `fileId` | string | Output only. The SharePoint file id. Output only. |
| `sharepointFolderId` | string | The ID of the SharePoint folder to download from. |
| `sharepointFolderPath` | string | The path of the SharePoint folder to download from. |
| `sharepointSiteName` | string | The name of the SharePoint site to download from. This can be the site name or the site id. |
| `tenantId` | string | Unique identifier of the Azure Active Directory Instance. |

### `GoogleCloudAiplatformV1ShieldedVmConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableSecureBoot` | boolean | Defines whether the instance has Secure Boot (https://cloud.google.com/compute/shielded-vm/docs/shielded-vm#secure-boot) enabled. Secure Boot helps ensure that the system only runs authentic software by verifying the digital signature of all boot components, and halting the boot process if signature verification fails. |

### `GoogleCloudAiplatformV1SlackSource` fields

| Field | Type | Description |
|---|---|---|
| `channels` | `array<GoogleCloudAiplatformV1SlackSourceSlackChannels>` | Required. The Slack channels. |

### `GoogleCloudAiplatformV1SlackSourceSlackChannels` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudAiplatformV1ApiAuthApiKeyConfig | Required. The SecretManager secret version resource name (e.g. projects/{project}/secrets/{secret}/versions/{version}) storing the Slack channel access token that has access to the slack channel IDs. See: https://api.slack.com/tutorials/tracks/getting-a-token. |
| `channels` | `array<GoogleCloudAiplatformV1SlackSourceSlackChannelsSlackChannel>` | Required. The Slack channel IDs. |

### `GoogleCloudAiplatformV1SlackSourceSlackChannelsSlackChannel` fields

| Field | Type | Description |
|---|---|---|
| `channelId` | string | Required. The Slack channel ID. |
| `endTime` | string (google-datetime) | Optional. The ending timestamp for messages to import. |
| `startTime` | string (google-datetime) | Optional. The starting timestamp for messages to import. |

### `GoogleCloudAiplatformV1SmoothGradConfig` fields

| Field | Type | Description |
|---|---|---|
| `featureNoiseSigma` | GoogleCloudAiplatformV1FeatureNoiseSigma | This is similar to noise_sigma, but provides additional flexibility. A separate noise sigma can be provided for each feature, which is useful if their distributions are different. No noise is added to features that are not set. If this field is unset, noise_sigma will be used for all features. |
| `noiseSigma` | number (float) | This is a single float value and will be used to add noise to all the features. Use this field when all features are normalized to have the same distribution: scale to range \[0, 1\], \[-1, 1\] or z-scoring, where features are normalized to have 0-mean and 1-variance. Learn more about normalization (https://developers.google.com/machine-learning/data-prep/transform/normalization). For best results the recommended value is about 10% - 20% of the standard deviation of the input feature. Refer to section 3.2 of the SmoothGrad paper: https://arxiv.org/pdf/1706.03825.pdf. Defaults to 0.1. If the distribution is different per feature, set feature_noise_sigma instead for each feature. |
| `noisySampleCount` | integer (int32) | The number of gradient samples to use for approximation. The higher this number, the more accurate the gradient is, but the runtime complexity increases by this factor as well. Valid range of its value is \[1, 50\]. Defaults to 3. |

### `GoogleCloudAiplatformV1SpeakerVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `speaker` | string | Required. The name of the speaker. This should be the same as the speaker name used in the prompt. |
| `voiceConfig` | GoogleCloudAiplatformV1VoiceConfig | Required. The configuration for the voice of this speaker. |

### `GoogleCloudAiplatformV1SpecialistPool` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. The user-defined name of the SpecialistPool. The name can be up to 128 characters long and can consist of any UTF-8 characters. This field should be unique on project-level. |
| `name` | string | Required. The resource name of the SpecialistPool. |
| `pendingDataLabelingJobs` | `array<string>` | Output only. The resource name of the pending data labeling jobs. |
| `specialistManagerEmails` | `array<string>` | The email addresses of the managers in the SpecialistPool. |
| `specialistManagersCount` | integer (int32) | Output only. The number of managers in this SpecialistPool. |
| `specialistWorkerEmails` | `array<string>` | The email addresses of workers in the SpecialistPool. |

### `GoogleCloudAiplatformV1SpeculativeDecodingSpec` fields

| Field | Type | Description |
|---|---|---|
| `draftModelSpeculation` | GoogleCloudAiplatformV1SpeculativeDecodingSpecDraftModelSpeculation | draft model speculation. |
| `ngramSpeculation` | GoogleCloudAiplatformV1SpeculativeDecodingSpecNgramSpeculation | N-Gram speculation. |
| `speculativeTokenCount` | integer (int32) | The number of speculative tokens to generate at each step. |

### `GoogleCloudAiplatformV1SpeculativeDecodingSpecDraftModelSpeculation` fields

| Field | Type | Description |
|---|---|---|
| `draftModel` | string | Required. The resource name of the draft model. |

### `GoogleCloudAiplatformV1SpeculativeDecodingSpecNgramSpeculation` fields

| Field | Type | Description |
|---|---|---|
| `ngramSize` | integer (int32) | The number of last N input tokens used as ngram to search/match against the previous prompt sequence. This is equal to the N in N-Gram. The default value is 3 if not specified. |

### `GoogleCloudAiplatformV1SpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | Optional. The language code (ISO 639-1) for the speech synthesis. |
| `multiSpeakerVoiceConfig` | GoogleCloudAiplatformV1MultiSpeakerVoiceConfig | The configuration for a multi-speaker text-to-speech request. This field is mutually exclusive with `voice_config`. |
| `textNormalization` | string enum | Optional. Controls text normalization before speech synthesis. Values: `TEXT_NORMALIZATION_UNSPECIFIED`, `AUTO`, `ENABLED`, `DISABLED`. `TEXT_NORMALIZATION_UNSPECIFIED` defaults to `AUTO`. |
| `voiceConfig` | GoogleCloudAiplatformV1VoiceConfig | The configuration for the voice to use. |

### `GoogleCloudAiplatformV1SpeechMetadata` fields

| Field | Type | Description |
|---|---|---|
| `speaker` | string | Optional. Identifies which speaker is speaking this turn. |
| `style` | string | Optional. Natural language description of the vocal style (e.g., "cheerful"). |

### `GoogleCloudAiplatformV1SpreadsheetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to return. If empty, defaults to \[DATA, FORMULAS\] when SpreadsheetMetadata is set. Values: `CONTENT_LAYER_UNSPECIFIED`, `DATA`, `FORMULAS`, `VISUAL`. |
| `sheetIndex` | integer (int32) | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `visibleCells` | string | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |

### `GoogleCloudAiplatformV1StartNotebookRuntimeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |
| `progressMessage` | string | A human-readable message that shows the intermediate progress details of NotebookRuntime. |

### `GoogleCloudAiplatformV1StratifiedSplit` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The key is a name of one of the Dataset's data columns. The key provided must be for a categorical column. |
| `testFraction` | number (double) | The fraction of the input data that is to be used to evaluate the Model. |
| `trainingFraction` | number (double) | The fraction of the input data that is to be used to train the Model. |
| `validationFraction` | number (double) | The fraction of the input data that is to be used to validate the Model. |

### `GoogleCloudAiplatformV1StreamQueryReasoningEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `classMethod` | string | Optional. Class method to be used for the stream query. It is optional and defaults to "stream_query" if unspecified. |
| `input` | `map<string, any>` | Optional. Input content provided by users in JSON object format. Examples include text query, function calling parameters, media bytes, etc. |

### `GoogleCloudAiplatformV1StreamRawPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApiHttpBody | The prediction input. Supports HTTP headers and arbitrary data payload. |

### `GoogleCloudAiplatformV1StreamingPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1Tensor>` | The prediction input. |
| `parameters` | GoogleCloudAiplatformV1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1StreamingPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1Tensor>` | The prediction output. |
| `parameters` | GoogleCloudAiplatformV1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1StreamingReadFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `entityIds` | `array<string>` | Required. IDs of entities to read Feature values of. The maximum number of IDs is 100. For example, for a machine learning model predicting user clicks on a website, an entity ID could be `user_123`. |
| `featureSelector` | GoogleCloudAiplatformV1FeatureSelector | Required. Selector choosing Features of the target EntityType. Feature IDs will be deduplicated. |

### `GoogleCloudAiplatformV1StringArray` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | A list of string values. |

### `GoogleCloudAiplatformV1StructFieldValue` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the field in the struct feature. |
| `value` | GoogleCloudAiplatformV1FeatureValue | The value for this field. |

### `GoogleCloudAiplatformV1StructValue` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GoogleCloudAiplatformV1StructFieldValue>` | A list of field values. |

### `GoogleCloudAiplatformV1Study` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time at which the study was created. |
| `displayName` | string | Required. Describes the Study, default value is empty string. |
| `inactiveReason` | string | Output only. A human readable reason why the Study is inactive. This should be empty if a study is ACTIVE or COMPLETED. |
| `name` | string | Output only. The name of a study. The study's globally unique identifier. Format: `projects/{project}/locations/{location}/studies/{study}` |
| `state` | string enum | Output only. The detailed state of a Study. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `COMPLETED`. |
| `studySpec` | GoogleCloudAiplatformV1StudySpec | Required. Configuration of the Study. |

### `GoogleCloudAiplatformV1StudySpec` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string enum | The search algorithm specified for the Study. Values: `ALGORITHM_UNSPECIFIED`, `GRID_SEARCH`, `RANDOM_SEARCH`. |
| `convexAutomatedStoppingSpec` | GoogleCloudAiplatformV1StudySpecConvexAutomatedStoppingSpec | The automated early stopping spec using convex stopping rule. |
| `decayCurveStoppingSpec` | GoogleCloudAiplatformV1StudySpecDecayCurveAutomatedStoppingSpec | The automated early stopping spec using decay curve rule. |
| `measurementSelectionType` | string enum | Describe which measurement selection type will be used Values: `MEASUREMENT_SELECTION_TYPE_UNSPECIFIED`, `LAST_MEASUREMENT`, `BEST_MEASUREMENT`. |
| `medianAutomatedStoppingSpec` | GoogleCloudAiplatformV1StudySpecMedianAutomatedStoppingSpec | The automated early stopping spec using median rule. |
| `metrics` | `array<GoogleCloudAiplatformV1StudySpecMetricSpec>` | Required. Metric specs for the Study. |
| `observationNoise` | string enum | The observation noise level of the study. Currently only supported by the Vertex AI Vizier service. Not supported by HyperparameterTuningJob or TrainingPipeline. Values: `OBSERVATION_NOISE_UNSPECIFIED`, `LOW`, `HIGH`. |
| `parameters` | `array<GoogleCloudAiplatformV1StudySpecParameterSpec>` | Required. The set of parameters to tune. |
| `studyStoppingConfig` | GoogleCloudAiplatformV1StudySpecStudyStoppingConfig | Conditions for automated stopping of a Study. Enable automated stopping by configuring at least one condition. |

### `GoogleCloudAiplatformV1StudySpecConvexAutomatedStoppingSpec` fields

| Field | Type | Description |
|---|---|---|
| `learningRateParameterName` | string | The hyper-parameter name used in the tuning job that stands for learning rate. Leave it blank if learning rate is not in a parameter in tuning. The learning_rate is used to estimate the objective value of the ongoing trial. |
| `maxStepCount` | string (int64) | Steps used in predicting the final objective for early stopped trials. In general, it's set to be the same as the defined steps in training / tuning. If not defined, it will learn it from the completed trials. When use_steps is false, this field is set to the maximum elapsed seconds. |
| `minMeasurementCount` | string (int64) | The minimal number of measurements in a Trial. Early-stopping checks will not trigger if less than min_measurement_count+1 completed trials or pending trials with less than min_measurement_count measurements. If not defined, the default value is 5. |
| `minStepCount` | string (int64) | Minimum number of steps for a trial to complete. Trials which do not have a measurement with step_count > min_step_count won't be considered for early stopping. It's ok to set it to 0, and a trial can be early stopped at any stage. By default, min_step_count is set to be one-tenth of the max_step_count. When use_elapsed_duration is true, this field is set to the minimum elapsed seconds. |
| `updateAllStoppedTrials` | boolean | ConvexAutomatedStoppingSpec by default only updates the trials that needs to be early stopped using a newly trained auto-regressive model. When this flag is set to True, all stopped trials from the beginning are potentially updated in terms of their `final_measurement`. Also, note that the training logic of autoregressive models is different in this case. Enabling this option has shown better results and this may be the default option in the future. |
| `useElapsedDuration` | boolean | This bool determines whether or not the rule is applied based on elapsed_secs or steps. If use_elapsed_duration==false, the early stopping decision is made according to the predicted objective values according to the target steps. If use_elapsed_duration==true, elapsed_secs is used instead of steps. Also, in this case, the parameters max_num_steps and min_num_steps are overloaded to contain max_elapsed_seconds and min_elapsed_seconds. |

### `GoogleCloudAiplatformV1StudySpecDecayCurveAutomatedStoppingSpec` fields

| Field | Type | Description |
|---|---|---|
| `useElapsedDuration` | boolean | True if Measurement.elapsed_duration is used as the x-axis of each Trials Decay Curve. Otherwise, Measurement.step_count will be used as the x-axis. |

### `GoogleCloudAiplatformV1StudySpecMedianAutomatedStoppingSpec` fields

| Field | Type | Description |
|---|---|---|
| `useElapsedDuration` | boolean | True if median automated stopping rule applies on Measurement.elapsed_duration. It means that elapsed_duration field of latest measurement of current Trial is used to compute median objective value for each completed Trials. |

### `GoogleCloudAiplatformV1StudySpecMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `goal` | string enum | Required. The optimization goal of the metric. Values: `GOAL_TYPE_UNSPECIFIED`, `MAXIMIZE`, `MINIMIZE`. |
| `metricId` | string | Required. The ID of the metric. Must not contain whitespaces and must be unique amongst all MetricSpecs. |
| `safetyConfig` | GoogleCloudAiplatformV1StudySpecMetricSpecSafetyMetricConfig | Used for safe search. In the case, the metric will be a safety metric. You must provide a separate metric for objective metric. |

### `GoogleCloudAiplatformV1StudySpecMetricSpecSafetyMetricConfig` fields

| Field | Type | Description |
|---|---|---|
| `desiredMinSafeTrialsFraction` | number (double) | Desired minimum fraction of safe trials (over total number of trials) that should be targeted by the algorithm at any time during the study (best effort). This should be between 0.0 and 1.0 and a value of 0.0 means that there is no minimum and an algorithm proceeds without targeting any specific fraction. A value of 1.0 means that the algorithm attempts to only Suggest safe Trials. |
| `safetyThreshold` | number (double) | Safety threshold (boundary value between safe and unsafe). NOTE that if you leave SafetyMetricConfig unset, a default value of 0 will be used. |

### `GoogleCloudAiplatformV1StudySpecParameterSpec` fields

| Field | Type | Description |
|---|---|---|
| `categoricalValueSpec` | GoogleCloudAiplatformV1StudySpecParameterSpecCategoricalValueSpec | The value spec for a 'CATEGORICAL' parameter. |
| `conditionalParameterSpecs` | `array<GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpec>` | A conditional parameter node is active if the parameter's value matches the conditional node's parent_value_condition. If two items in conditional_parameter_specs have the same name, they must have disjoint parent_value_condition. |
| `discreteValueSpec` | GoogleCloudAiplatformV1StudySpecParameterSpecDiscreteValueSpec | The value spec for a 'DISCRETE' parameter. |
| `doubleValueSpec` | GoogleCloudAiplatformV1StudySpecParameterSpecDoubleValueSpec | The value spec for a 'DOUBLE' parameter. |
| `integerValueSpec` | GoogleCloudAiplatformV1StudySpecParameterSpecIntegerValueSpec | The value spec for an 'INTEGER' parameter. |
| `parameterId` | string | Required. The ID of the parameter. Must not contain whitespaces and must be unique amongst all ParameterSpecs. |
| `scaleType` | string enum | How the parameter should be scaled. Leave unset for `CATEGORICAL` parameters. Values: `SCALE_TYPE_UNSPECIFIED`, `UNIT_LINEAR_SCALE`, `UNIT_LOG_SCALE`, `UNIT_REVERSE_LOG_SCALE`. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecCategoricalValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `defaultValue` | string | A default value for a `CATEGORICAL` parameter that is assumed to be a relatively good starting point. Unset value signals that there is no offered starting point. Currently only supported by the Vertex AI Vizier service. Not supported by HyperparameterTuningJob or TrainingPipeline. |
| `values` | `array<string>` | Required. The list of possible categories. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpec` fields

| Field | Type | Description |
|---|---|---|
| `parameterSpec` | GoogleCloudAiplatformV1StudySpecParameterSpec | Required. The spec for a conditional parameter. |
| `parentCategoricalValues` | GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecCategoricalValueCondition | The spec for matching values from a parent parameter of `CATEGORICAL` type. |
| `parentDiscreteValues` | GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecDiscreteValueCondition | The spec for matching values from a parent parameter of `DISCRETE` type. |
| `parentIntValues` | GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecIntValueCondition | The spec for matching values from a parent parameter of `INTEGER` type. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecCategoricalValueCondition` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Required. Matches values of the parent parameter of 'CATEGORICAL' type. All values must exist in `categorical_value_spec` of parent parameter. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecDiscreteValueCondition` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | Required. Matches values of the parent parameter of 'DISCRETE' type. All values must exist in `discrete_value_spec` of parent parameter. The Epsilon of the value matching is 1e-10. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecConditionalParameterSpecIntValueCondition` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string (int64)>` | Required. Matches values of the parent parameter of 'INTEGER' type. All values must lie in `integer_value_spec` of parent parameter. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecDiscreteValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `defaultValue` | number (double) | A default value for a `DISCRETE` parameter that is assumed to be a relatively good starting point. Unset value signals that there is no offered starting point. It automatically rounds to the nearest feasible discrete point. Currently only supported by the Vertex AI Vizier service. Not supported by HyperparameterTuningJob or TrainingPipeline. |
| `values` | `array<number (double)>` | Required. A list of possible values. The list should be in increasing order and at least 1e-10 apart. For instance, this parameter might have possible settings of 1.5, 2.5, and 4.0. This list should not contain more than 1,000 values. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecDoubleValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `defaultValue` | number (double) | A default value for a `DOUBLE` parameter that is assumed to be a relatively good starting point. Unset value signals that there is no offered starting point. Currently only supported by the Vertex AI Vizier service. Not supported by HyperparameterTuningJob or TrainingPipeline. |
| `maxValue` | number (double) | Required. Inclusive maximum value of the parameter. |
| `minValue` | number (double) | Required. Inclusive minimum value of the parameter. |

### `GoogleCloudAiplatformV1StudySpecParameterSpecIntegerValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `defaultValue` | string (int64) | A default value for an `INTEGER` parameter that is assumed to be a relatively good starting point. Unset value signals that there is no offered starting point. Currently only supported by the Vertex AI Vizier service. Not supported by HyperparameterTuningJob or TrainingPipeline. |
| `maxValue` | string (int64) | Required. Inclusive maximum value of the parameter. |
| `minValue` | string (int64) | Required. Inclusive minimum value of the parameter. |

### `GoogleCloudAiplatformV1StudySpecStudyStoppingConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxDurationNoProgress` | string (google-duration) | If the objective value has not improved for this much time, stop the study. WARNING: Effective only for single-objective studies. |
| `maxNumTrials` | integer (int32) | If there are more than this many trials, stop the study. |
| `maxNumTrialsNoProgress` | integer (int32) | If the objective value has not improved for this many consecutive trials, stop the study. WARNING: Effective only for single-objective studies. |
| `maximumRuntimeConstraint` | GoogleCloudAiplatformV1StudyTimeConstraint | If the specified time or duration has passed, stop the study. |
| `minNumTrials` | integer (int32) | If there are fewer than this many COMPLETED trials, do not stop the study. |
| `minimumRuntimeConstraint` | GoogleCloudAiplatformV1StudyTimeConstraint | Each "stopping rule" in this proto specifies an "if" condition. Before Vizier would generate a new suggestion, it first checks each specified stopping rule, from top to bottom in this list. Note that the first few rules (e.g. minimum_runtime_constraint, min_num_trials) will prevent other stopping rules from being evaluated until they are met. For example, setting `min_num_trials=5` and `always_stop_after= 1 hour` means that the Study will ONLY stop after it has 5 COMPLETED trials, even if more than an hour has passed since its creation. It follows the first applicable rule (whose "if" condition is satisfied) to make a stopping decision. If none of the specified rules are applicable, then Vizier decides that the study should not stop. If Vizier decides that the study should stop, the study enters STOPPING state (or STOPPING_ASAP if should_stop_asap = true). IMPORTANT: The automatic study state transition happens precisely as described above; that is, deleting trials or updating StudyConfig NEVER automatically moves the study state back to ACTIVE. If you want to \_resume\_ a Study that was stopped, 1) change the stopping conditions if necessary, 2) activate the study, and then 3) ask for suggestions. If the specified time or duration has not passed, do not stop the study. |
| `shouldStopAsap` | boolean | If true, a Study enters STOPPING_ASAP whenever it would normally enters STOPPING state. The bottom line is: set to true if you want to interrupt on-going evaluations of Trials as soon as the study stopping condition is met. (Please see Study.State documentation for the source of truth). |

### `GoogleCloudAiplatformV1StudyTimeConstraint` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Compares the wallclock time to this time. Must use UTC timezone. |
| `maxDuration` | string (google-duration) | Counts the wallclock time passed since the creation of this Study. |

### `GoogleCloudAiplatformV1SuggestTrialsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | The identifier of the client that is requesting the suggestion. If multiple SuggestTrialsRequests have the same `client_id`, the service will return the identical suggested Trial if the Trial is pending, and provide a new Trial if the last suggested Trial was completed. |
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for suggesting Trials. |

### `GoogleCloudAiplatformV1SuggestTrialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Required. The identifier of the client that is requesting the suggestion. If multiple SuggestTrialsRequests have the same `client_id`, the service will return the identical suggested Trial if the Trial is pending, and provide a new Trial if the last suggested Trial was completed. |
| `contexts` | `array<GoogleCloudAiplatformV1TrialContext>` | Optional. This allows you to specify the "context" for a Trial; a context is a slice (a subspace) of the search space. Typical uses for contexts: 1) You are using Vizier to tune a server for best performance, but there's a strong weekly cycle. The context specifies the day-of-week. This allows Tuesday to generalize from Wednesday without assuming that everything is identical. 2) Imagine you're optimizing some medical treatment for people. As they walk in the door, you know certain facts about them (e.g. sex, weight, height, blood-pressure). Put that information in the context, and Vizier will adapt its suggestions to the patient. 3) You want to do a fair A/B test efficiently. Specify the "A" and "B" conditions as contexts, and Vizier will generalize between "A" and "B" conditions. If they are similar, this will allow Vizier to converge to the optimum faster than if "A" and "B" were separate Studies. NOTE: You can also enter contexts as REQUESTED Trials, e.g. via the CreateTrial() RPC; that's the asynchronous option where you don't need a close association between contexts and suggestions. NOTE: All the Parameters you set in a context MUST be defined in the Study. NOTE: You must supply 0 or $suggestion_count contexts. If you don't supply any contexts, Vizier will make suggestions from the full search space specified in the StudySpec; if you supply a full set of context, each suggestion will match the corresponding context. NOTE: A Context with no features set matches anything, and allows suggestions from the full search space. NOTE: Contexts MUST lie within the search space specified in the StudySpec. It's an error if they don't. NOTE: Contexts preferentially match ACTIVE then REQUESTED trials before new suggestions are generated. NOTE: Generation of suggestions involves a match between a Context and (optionally) a REQUESTED trial; if that match is not fully specified, a suggestion will be geneated in the merged subspace. |
| `suggestionCount` | integer (int32) | Required. The number of suggestions requested. It must be positive. |

### `GoogleCloudAiplatformV1SuggestTrialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time at which operation processing completed. |
| `startTime` | string (google-datetime) | The time at which the operation was started. |
| `studyState` | string enum | The state of the Study. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `COMPLETED`. |
| `trials` | `array<GoogleCloudAiplatformV1Trial>` | A list of Trials. |

### `GoogleCloudAiplatformV1SummarizationHelpfulnessInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1SummarizationHelpfulnessInstance | Required. Summarization helpfulness instance. |
| `metricSpec` | GoogleCloudAiplatformV1SummarizationHelpfulnessSpec | Required. Spec for summarization helpfulness score metric. |

### `GoogleCloudAiplatformV1SummarizationHelpfulnessInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Optional. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1SummarizationHelpfulnessResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization helpfulness score. |
| `explanation` | string | Output only. Explanation for summarization helpfulness score. |
| `score` | number (float) | Output only. Summarization Helpfulness score. |

### `GoogleCloudAiplatformV1SummarizationHelpfulnessSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute summarization helpfulness. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1SummarizationQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1SummarizationQualityInstance | Required. Summarization quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1SummarizationQualitySpec | Required. Spec for summarization quality score metric. |

### `GoogleCloudAiplatformV1SummarizationQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Required. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1SummarizationQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization quality score. |
| `explanation` | string | Output only. Explanation for summarization quality score. |
| `score` | number (float) | Output only. Summarization Quality score. |

### `GoogleCloudAiplatformV1SummarizationQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute summarization quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1SummarizationVerbosityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1SummarizationVerbosityInstance | Required. Summarization verbosity instance. |
| `metricSpec` | GoogleCloudAiplatformV1SummarizationVerbositySpec | Required. Spec for summarization verbosity score metric. |

### `GoogleCloudAiplatformV1SummarizationVerbosityInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to be summarized. |
| `instruction` | string | Optional. Summarization prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1SummarizationVerbosityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization verbosity score. |
| `explanation` | string | Output only. Explanation for summarization verbosity score. |
| `score` | number (float) | Output only. Summarization Verbosity score. |

### `GoogleCloudAiplatformV1SummarizationVerbositySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute summarization verbosity. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1SummaryMetrics` fields

| Field | Type | Description |
|---|---|---|
| `failedItems` | integer (int32) | Optional. The number of items that failed to be evaluated. |
| `metrics` | `map<string, any>` | Optional. Map of metric name to metric value. |
| `totalItems` | integer (int32) | Optional. The total number of items that were evaluated. |

### `GoogleCloudAiplatformV1SupervisedHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. Adapter size for tuning. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_ONE`, `ADAPTER_SIZE_TWO`, `ADAPTER_SIZE_FOUR`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `epochCount` | string (int64) | Optional. Number of complete passes the model makes over the entire training dataset during training. |
| `learningRateMultiplier` | number (double) | Optional. Multiplier for adjusting the default learning rate. Mutually exclusive with `learning_rate`. This feature is only available for 1P models. |

### `GoogleCloudAiplatformV1SupervisedTuningDataStats` fields

| Field | Type | Description |
|---|---|---|
| `droppedExampleReasons` | `array<string>` | Output only. For each index in `truncated_example_indices`, the user-facing reason why the example was dropped. |
| `totalBillableCharacterCount` | string (int64) | Output only. Number of billable characters in the tuning dataset. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `totalBillableTokenCount` | string (int64) | Output only. Number of billable tokens in the tuning dataset. |
| `totalTruncatedExampleCount` | string (int64) | Output only. The number of examples in the dataset that have been dropped. An example can be dropped for reasons including: too many tokens, contains an invalid image, contains too many images, etc. |
| `totalTuningCharacterCount` | string (int64) | Output only. Number of tuning characters in the tuning dataset. |
| `truncatedExampleIndices` | `array<string (int64)>` | Output only. A partial sample of the indices (starting from 1) of the dropped examples. |
| `tuningDatasetExampleCount` | string (int64) | Output only. Number of examples in the tuning dataset. |
| `tuningStepCount` | string (int64) | Output only. Number of tuning steps for this Tuning Job. |
| `userDatasetExamples` | `array<GoogleCloudAiplatformV1Content>` | Output only. Sample user messages in the training dataset uri. |
| `userInputTokenDistribution` | GoogleCloudAiplatformV1SupervisedTuningDatasetDistribution | Output only. Dataset distributions for the user input tokens. |
| `userMessagePerExampleDistribution` | GoogleCloudAiplatformV1SupervisedTuningDatasetDistribution | Output only. Dataset distributions for the messages per example. |
| `userOutputTokenDistribution` | GoogleCloudAiplatformV1SupervisedTuningDatasetDistribution | Output only. Dataset distributions for the user output tokens. |

### `GoogleCloudAiplatformV1SupervisedTuningDatasetDistribution` fields

| Field | Type | Description |
|---|---|---|
| `billableSum` | string (int64) | Output only. Sum of a given population of values that are billable. |
| `buckets` | `array<GoogleCloudAiplatformV1SupervisedTuningDatasetDistributionDatasetBucket>` | Output only. Defines the histogram bucket. |
| `max` | number (double) | Output only. The maximum of the population values. |
| `mean` | number (double) | Output only. The arithmetic mean of the values in the population. |
| `median` | number (double) | Output only. The median of the values in the population. |
| `min` | number (double) | Output only. The minimum of the population values. |
| `p5` | number (double) | Output only. The 5th percentile of the values in the population. |
| `p95` | number (double) | Output only. The 95th percentile of the values in the population. |
| `sum` | string (int64) | Output only. Sum of a given population of values. |

### `GoogleCloudAiplatformV1SupervisedTuningDatasetDistributionDatasetBucket` fields

| Field | Type | Description |
|---|---|---|
| `count` | number (double) | Output only. Number of values in the bucket. |
| `left` | number (double) | Output only. Left bound of the bucket. |
| `right` | number (double) | Output only. Right bound of the bucket. |

### `GoogleCloudAiplatformV1SupervisedTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `evaluationConfig` | GoogleCloudAiplatformV1EvaluationConfig | Optional. Evaluation Config for Tuning Job. |
| `exportLastCheckpointOnly` | boolean | Optional. If set to true, disable intermediate checkpoints for SFT and only the last checkpoint will be exported. Otherwise, enable intermediate checkpoints for SFT. Default is false. |
| `hyperParameters` | GoogleCloudAiplatformV1SupervisedHyperParameters | Optional. Hyperparameters for SFT. |
| `trainingDatasetUri` | string | Required. Training dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |
| `validationDatasetUri` | string | Optional. Validation dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |

### `GoogleCloudAiplatformV1SuspendOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Common part of operation metadata. |

### `GoogleCloudAiplatformV1SyncFeatureViewResponse` fields

| Field | Type | Description |
|---|---|---|
| `featureViewSync` | string | Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}/featureViewSyncs/{feature_view_sync}` |

### `GoogleCloudAiplatformV1SyntheticExample` fields

| Field | Type | Description |
|---|---|---|
| `fields` | `array<GoogleCloudAiplatformV1SyntheticField>` | Required. A list of fields that constitute an example. |

### `GoogleCloudAiplatformV1SyntheticField` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1Content | Required. The actual content or value for this field. This can be text, images, or other types of data. |
| `fieldName` | string | Optional. The name of the specific field, such as "product_name" or "review_text". |

### `GoogleCloudAiplatformV1TFRecordDestination` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudAiplatformV1GcsDestination | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1TaskDescriptionStrategy` fields

| Field | Type | Description |
|---|---|---|
| `taskDescription` | string | Required. A general description of the type of synthetic data you want to generate. For example, "Generate customer reviews for a new smartphone." |

### `GoogleCloudAiplatformV1Teammate` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. Email address of the teammate. |
| `expansionMode` | string enum | Optional. Expansion mode for group or space teammates. Values: `EXPANSION_MODE_UNSPECIFIED`, `INFER`, `EXPANDED`, `NON_EXPANDED`. |
| `gaiaId` | string | Optional. Obfuscated Gaia id of the teammate. OBFUSCATED, never a raw Gaia id -- the same form as `Principal.id` and every other Gaia id this API surfaces, so the two are comparable. A string rather than an int64 for that reason: the obfuscated form is not a number. |

### `GoogleCloudAiplatformV1Tenant` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The unique raw ID of the tenant. |
| `type` | string enum | Optional. The type of the tenant. Values: `TYPE_UNSPECIFIED`, `WORKSPACE_CUSTOMER`. |

## Notes

- Generated from the Discovery document(s) v1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `GoogleCloudAiplatformV1SearchDataItemsResponse` and `GoogleCloudAiplatformV1SearchFeaturesResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1SupervisedTuningDataStats.totalBillableCharacterCount` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
