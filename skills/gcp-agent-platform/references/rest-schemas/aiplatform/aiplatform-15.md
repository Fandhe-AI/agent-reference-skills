---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 15/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1CandidateResult`

- Result for a single candidate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CheckPublisherModelEulaAcceptanceRequest`

- Request message for ModelGardenService.CheckPublisherModelEula.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CheckSignUpEligibilityResponse`

- Response message for ExpressModeService.CheckSignUpEligibility.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CheckTrialEarlyStoppingStateMetatdata`

- This message will be placed in the metadata field of a google.longrunning.Operation associated with a CheckTrialEarlyStoppingState request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CheckTrialEarlyStoppingStateRequest`

- Request message for VizierService.CheckTrialEarlyStoppingState.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CheckTrialEarlyStoppingStateResponse`

- Response message for VizierService.CheckTrialEarlyStoppingState.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Checkpoint`

- Describes the machine learning model version checkpoint.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Chunk`

- Container for bytes-encoded data such as video frame, audio sample, or a complete binary/text data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Citation`

- A citation for a piece of generatedcontent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CitationMetadata`

- A collection of citations that apply to a piece of generated content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Claim`

- Claim that is extracted from the input text and facts that support it.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ClaudeFile`

- A file that can be referenced by ID from subsequent Claude model requests. The JSON representation of this message matches the Claude Files API File object field-for-field, so that code written against that API parses these responses unchanged.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ClearTrainingDataRequest`

- Request message for AgentAnomalyDetectionService.ClearTrainingData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ClientConnectionConfig`

- Configurations (e.g. inference timeout) that are applied on your endpoints.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CloudLoggingConfig`

- Specifies configuration for exporting evaluation results to Cloud Logging.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CloudLoggingConfigTracingContext`

- Tracing context for Observability correlation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CodeExecutionResult`

- Result of executing the ExecutableCode. Generated only when the `CodeExecution` tool is used.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CoherenceInput`

- Input for coherence metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CoherenceInstance`

- Spec for coherence instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CoherenceResult`

- Spec for coherence result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CoherenceSpec`

- Spec for coherence score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ColabImage`

- Colab image of the runtime.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CollaborativeProject`

- A shared workspace for a user's related tasks . A CollaborativeProject is a top-level resource. Only the user who created it can read or change it.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CollaborativeProjectConfig`

- Scopes a task to a `CollaborativeProject` . Starts with the collaborative project resource reference; extensible with per-task collaborative project settings without a breaking change.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CometInput`

- Input for Comet metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CometInstance`

- Spec for Comet instance - The fields used for evaluation are dependent on the comet version.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CometResult`

- Spec for Comet result - calculates the comet score for the given instance using the version specified in the spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CometSpec`

- Spec for Comet metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompactSessionRequest`

- Request message for SessionService.CompactSession.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompactionConfig`

- Configuration for session compaction. Compaction has two independent categories that may be enabled individually or together. When both are enabled they run as a stackable pipeline (deterministic event editing first, then summarization if the session is still above the target). At least one category must be enabled; a config with neither is rejected (enforced server-side). This message is standalone so it can be reused across surfaces (e.g. on the compact request today, and on session creation for a future reactive trigger).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompactionConfigEventEditingConfig`

- Configuration for event-history editing-based compaction. When set, the event history is rewritten in place using deterministic rules (e.g. truncating/masking oversized tool responses, stripping model thoughts).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompactionConfigLlmSummarizationConfig`

- Configuration for LLM summarization-based compaction. When set, the session context is summarized with an LLM once it exceeds the summarizer target threshold.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompleteTrialRequest`

- Request message for VizierService.CompleteTrial.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompletionStats`

- Success and error statistics of processing multiple entities (for example, DataItems or structured data rows) in batch.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompositeReinforcementTuningRewardConfig`

- Composite reward function configuration for reinforcement tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CompositeReinforcementTuningRewardConfigWeightedRewardConfig`

- Reward function configuration with a weight. The weight is used to combine the reward with other rewards.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ComputationBasedMetricSpec`

- Specification for a computation based metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ComputeTokensRequest`

- Request message for ComputeTokens RPC call.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ComputeTokensResponse`

- Response message for ComputeTokens RPC call.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ContainerRegistryDestination`

- The Container Registry location for the container image.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ContainerSpec`

- The spec of a Container.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Content`

- The structured data content of a message. A Content message contains a `role` field, which indicates the producer of the content, and a `parts` field, which contains the multi-part data of the message.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ContentMap`

- Map of placeholder in metric prompt template to contents of model input.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ContentMapContents`

- Repeated Content type.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ContentsExample`

- A single example of a conversation with the model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ContentsExampleExpectedContent`

- A single step of the expected output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Context`

- Instance of a general context.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ContextScope`

- The scoped context a task runs within.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ConversationTurn`

- Represents a single turn/invocation in the conversation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CopyModelOperationMetadata`

- Details of ModelService.CopyModel operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CopyModelRequest`

- Request message for ModelService.CopyModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CopyModelResponse`

- Response message of ModelService.CopyModel operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CorpusStatus`

- RagCorpus status.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CorroborateContentRequest`

- Request message for CorroborateContent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CorroborateContentRequestParameters`

- Parameters that can be overrided per request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CorroborateContentResponse`

- Response message for CorroborateContent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CountTokensRequest`

- Request message for PredictionService.CountTokens.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CountTokensResponse`

- Response message for PredictionService.CountTokens.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateDatasetOperationMetadata`

- Runtime operation information for DatasetService.CreateDataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateDatasetVersionOperationMetadata`

- Runtime operation information for DatasetService.CreateDatasetVersion.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateDeploymentResourcePoolOperationMetadata`

- Runtime operation information for CreateDeploymentResourcePool method.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateDeploymentResourcePoolRequest`

- Request message for CreateDeploymentResourcePool method.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateEndpointOperationMetadata`

- Runtime operation information for EndpointService.CreateEndpoint.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateEntityTypeOperationMetadata`

- Details of operations that perform create EntityType.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateExtensionControllerOperationMetadata`

- Details of ExtensionControllerService.CreateExtensionController operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateFeatureGroupOperationMetadata`

- Details of operations that perform create FeatureGroup.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateFeatureOnlineStoreOperationMetadata`

- Details of operations that perform create FeatureOnlineStore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateFeatureOperationMetadata`

- Details of operations that perform create Feature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateFeatureRequest`

- Request message for FeaturestoreService.CreateFeature. Request message for FeatureRegistryService.CreateFeature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateFeatureViewOperationMetadata`

- Details of operations that perform create FeatureView.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateFeaturestoreOperationMetadata`

- Details of operations that perform create Featurestore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateFileRequest`

- Request message for ClaudeFileService.CreateFile.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateIndexEndpointOperationMetadata`

- Runtime operation information for IndexEndpointService.CreateIndexEndpoint.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateIndexOperationMetadata`

- Runtime operation information for IndexService.CreateIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateMetadataStoreOperationMetadata`

- Details of operations that perform MetadataService.CreateMetadataStore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateModelMonitorOperationMetadata`

- Runtime operation information for ModelMonitoringService.CreateModelMonitor.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateModelMonitoringJobRequest`

- Request message for ModelMonitoringService.CreateModelMonitoringJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateNotebookExecutionJobOperationMetadata`

- Metadata information for NotebookService.CreateNotebookExecutionJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateNotebookExecutionJobRequest`

- Request message for \[NotebookService.CreateNotebookExecutionJob\]
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateNotebookRuntimeTemplateOperationMetadata`

- Metadata information for NotebookService.CreateNotebookRuntimeTemplate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateOnlineEvaluatorOperationMetadata`

- Metadata for the CreateOnlineEvaluator operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreatePersistentResourceOperationMetadata`

- Details of operations that perform create PersistentResource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreatePipelineJobRequest`

- Request message for PipelineService.CreatePipelineJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateRagDataSchemaRequest`

- Request message for VertexRagDataService.CreateRagDataSchema.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateRagMetadataRequest`

- Request message for CreateRagMetadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateRegistryFeatureOperationMetadata`

- Details of operations that perform create FeatureGroup.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateServingProfileOperationMetadata`

- Runtime operation metadata for ServingProfileService.CreateServingProfile.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateSolverOperationMetadata`

- Runtime operation information for SolverService.CreateSolver.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateSpecialistPoolOperationMetadata`

- Runtime operation information for SpecialistPoolService.CreateSpecialistPool.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateTensorboardOperationMetadata`

- Details of operations that perform create Tensorboard.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateTensorboardRunRequest`

- Request message for TensorboardService.CreateTensorboardRun.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CreateTensorboardTimeSeriesRequest`

- Request message for TensorboardService.CreateTensorboardTimeSeries.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CronSchedule`

- A recurring cron trigger.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CsvDestination`

- The storage details for CSV output content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CsvSource`

- The storage details for CSV input content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomCodeExecutionResult`

- Result for custom code execution metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomCodeExecutionSpec`

- Specificies a metric that is populated by evaluating user-defined Python code.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomDetectorConfig`

- The detection logic of a customer-defined detector: deterministic Filters, an LLM-evaluated AnomalyAnalysis, or both. At least one must be set.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigAnomalyAnalysis`

- A customer-authored description of the anomaly to detect, evaluated by an LLM.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilter`

- One deterministic predicate over a session: `(field, operation, value)`. A config may carry several; `CustomDetectorConfig.filter_combination` says how they join.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterField`

- What the filter observes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterFieldQualifiers`

- Additional context for a field type. One shared message covers every type; which members are required, optional, or rejected depends on `type`, and is validated on write.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterOperation`

- How the field is compared against the value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterValue`

- The literal compared against the field.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomJob`

- Represents a job that runs custom workloads such as a Docker container or a Python package. A CustomJob can have multiple worker pools and each worker pool can have its own machine and input spec. A CustomJob will be cleaned up once the job enters terminal state (failed or succeeded).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomJobSpec`

- Represents the spec of a CustomJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomOutput`

- Spec for custom output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CustomOutputFormatConfig`

- Spec for custom output format configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DataAgentConfig`

- Config for scraping a Gemini Data Analytics data agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DataConnectorConfig`

- Configuration for Gemini Enterprise MCP data connectors scoped to this task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DataItem`

- A piece of data in a Dataset. Could be an image, a video, a document or plain text.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DataItemView`

- A container for a single DataItem and Annotations on it.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DataLabelingJob`

- DataLabelingJob is used to trigger a human labeling job on unlabeled data from the following Dataset:
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Dataset`

- A collection of DataItems and Annotations on them.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DatasetCustomMetric`

- Defines a custom dataset-level aggregation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DatasetDistribution`

- Distribution computed over a tuning dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DatasetDistributionDistributionBucket`

- Dataset bucket used to create a histogram for the distribution given a population of values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DatasetStats`

- Statistics computed over a tuning dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DatasetVersion`

- Describes the dataset version.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DedicatedResources`

- A description of resources that are dedicated to a DeployedModel or DeployedIndex, and that need a higher degree of manual configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DedicatedResourcesScaleToZeroSpec`

- Specification for scale-to-zero feature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesOperationMetadata`

- Details of operations that delete Feature values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequest`

- Request message for FeaturestoreService.DeleteFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequestSelectEntity`

- Message to select entity. If an entity id is selected, all the feature values corresponding to the entity id will be deleted, including the entityId.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequestSelectTimeRangeAndFeature`

- Message to select time range and feature. Values of the selected feature generated within an inclusive time range will be deleted. Using this option permanently deletes the feature values from the specified feature IDs within the specified time range. This might include data from the online storage. If you want to retain any deleted historical data in the online storage, you must re-ingest it.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponse`

- Response message for FeaturestoreService.DeleteFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponseSelectEntity`

- Response message if the request uses the SelectEntity option.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponseSelectTimeRangeAndFeature`

- Response message if the request uses the SelectTimeRangeAndFeature option.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteFileResponse`

- Response message for ClaudeFileService.DeleteFile. Returns `{id, type: "file_deleted"}` rather than an empty body, matching the Claude Files API.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteMetadataStoreOperationMetadata`

- Details of operations that perform MetadataService.DeleteMetadataStore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteOnlineEvaluatorOperationMetadata`

- Metadata for the DeleteOnlineEvaluator operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteOperationMetadata`

- Details of operations that perform deletes of any entities.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteReasoningEngineRuntimeRevisionOperationMetadata`

- Metadata associated with DeleteReasoningEngineRuntimeRevision operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteTaskArtifactRequest`

- Request for TaskService.DeleteTaskArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeleteTaskArtifactResponse`

- Response for TaskService.DeleteTaskArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployIndexOperationMetadata`

- Runtime operation information for IndexEndpointService.DeployIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployIndexRequest`

- Request message for IndexEndpointService.DeployIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployIndexResponse`

- Response message for IndexEndpointService.DeployIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployModelOperationMetadata`

- Runtime operation information for EndpointService.DeployModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployModelRequest`

- Request message for EndpointService.DeployModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployModelResponse`

- Response message for EndpointService.DeployModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployPublisherModelRequest`

- Request message for ModelGardenService.DeployPublisherModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployRequest`

- Request message for ModelGardenService.Deploy.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployRequestCustomModel`

- The custom model to deploy from model weights in a Google Cloud Storage URI or Model Registry model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployRequestDeployConfig`

- The deploy config to use for the deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployRequestEndpointConfig`

- The endpoint config to use for the deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployRequestModelConfig`

- The model config to use for the deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeploySolverOperationMetadata`

- Runtime operation information for SolverService.DeploySolver.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployedIndex`

- A deployment of an Index. IndexEndpoints contain one or more DeployedIndexes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployedIndexAuthConfig`

- Used to set up the auth on the DeployedIndex's private endpoint.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployedIndexAuthConfigAuthProvider`

- Configuration for an authentication provider, including support for JSON Web Token (JWT) (https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployedIndexRef`

- Points to a DeployedIndex.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1CandidateResult`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "additionalResults": "any",
  "candidate": "string",
  "error": "GoogleRpcStatus",
  "explanation": "string",
  "metric": "string",
  "rubricVerdicts": "array<GoogleCloudAiplatformV1beta1RubricVerdict>",
  "score": "number (float)"
}
```

### Example `GoogleCloudAiplatformV1beta1CandidateResult` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects, and for an enum its first value other than `*_UNSPECIFIED`. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "additionalResults": null,
  "candidate": "",
  "error": {},
  "explanation": "",
  "metric": "",
  "rubricVerdicts": [],
  "score": 0
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1CandidateResult` fields

| Field | Type | Description |
|---|---|---|
| `additionalResults` | any | Optional. Additional results for the metric. |
| `candidate` | string | Required. The candidate that is being evaluated. The value is the same as the candidate name in the EvaluationRequest. |
| `error` | GoogleRpcStatus | Output only. Error while evaluating the candidate for the metric. |
| `explanation` | string | Optional. The explanation for the metric. |
| `metric` | string | Required. The metric that was evaluated. |
| `rubricVerdicts` | `array<GoogleCloudAiplatformV1beta1RubricVerdict>` | Optional. The rubric verdicts for the metric. |
| `score` | number (float) | Optional. The score for the metric. |

### `GoogleCloudAiplatformV1beta1CheckPublisherModelEulaAcceptanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `publisherModel` | string | Required. The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisher_model}`, or `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}` |

### `GoogleCloudAiplatformV1beta1CheckSignUpEligibilityResponse` fields

| Field | Type | Description |
|---|---|---|
| `eligibility` | string enum | The eligibility status of the user. Values: `ELIGIBILITY_STATUS_UNSPECIFIED`, `ELIGIBLE`, `IN_SCOPE`, `INELIGIBLE`. |

### `GoogleCloudAiplatformV1beta1CheckTrialEarlyStoppingStateMetatdata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for suggesting Trials. |
| `study` | string | The name of the Study that the Trial belongs to. |
| `trial` | string | The Trial name. |

### `GoogleCloudAiplatformV1beta1CheckTrialEarlyStoppingStateResponse` fields

| Field | Type | Description |
|---|---|---|
| `shouldStop` | boolean | True if the Trial should stop. |

### `GoogleCloudAiplatformV1beta1Checkpoint` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | The ID of the checkpoint. |
| `epoch` | string (int64) | The epoch of the checkpoint. |
| `step` | string (int64) | The step of the checkpoint. |

### `GoogleCloudAiplatformV1beta1Chunk` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. The data in the chunk. |
| `metadata` | GoogleCloudAiplatformV1beta1Metadata | Optional. Metadata that is associated with the data in the payload. |
| `mimeType` | string | Required. Mime type of the chunk data. See https://www.iana.org/assignments/media-types/media-types.xhtml for the full list. |

### `GoogleCloudAiplatformV1beta1Citation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Output only. The end index of the citation in the content. |
| `license` | string | Output only. The license of the source of the citation. |
| `publicationDate` | GoogleTypeDate | Output only. The publication date of the source of the citation. |
| `startIndex` | integer (int32) | Output only. The start index of the citation in the content. |
| `title` | string | Output only. The title of the source of the citation. |
| `uri` | string | Output only. The URI of the source of the citation. |

### `GoogleCloudAiplatformV1beta1CitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudAiplatformV1beta1Citation>` | Output only. A list of citations for the content. |

### `GoogleCloudAiplatformV1beta1Claim` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Index in the input text where the claim ends (exclusive). |
| `factIndexes` | `array<integer (int32)>` | Indexes of the facts supporting this claim. |
| `score` | number (float) | Confidence score of this corroboration. |
| `startIndex` | integer (int32) | Index in the input text where the claim starts (inclusive). |

### `GoogleCloudAiplatformV1beta1ClaudeFile` fields

| Field | Type | Description |
|---|---|---|
| `created_at` | string (google-datetime) | Output only. The time at which the file was created. |
| `downloadable` | boolean | Output only. Whether the contents of this file can be retrieved with `DownloadFile`. False for user-uploaded files, true for tool-generated ones. |
| `expires_at` | string (google-datetime) | Output only. The time at which the file expires and is deleted, set from the `expires_in_seconds` upload form field. Unset for files that do not expire, which is serialised as `null`. |
| `filename` | string | Output only. The original name of the uploaded file, taken from the `Content-Disposition` header on upload. Between 1 and 255 characters. Control characters and the characters `<>:"\|?*\/` are not accepted. |
| `id` | string | Output only. The server-assigned identifier of the file, for example `file_abc123`. This is the ID to pass in subsequent model requests. |
| `mime_type` | string | Output only. The media type of the file, taken from the `Content-Type` header of the file part on upload. |
| `size_bytes` | integer (int32) | Output only. The size of the file in bytes. |
| `type` | string | Output only. The object type. Always `file`. |

### `GoogleCloudAiplatformV1beta1ClientConnectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `inferenceTimeout` | string (google-duration) | Customizable online prediction request timeout. |

### `GoogleCloudAiplatformV1beta1CloudLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `project` | string | Optional. Google Cloud project to write logs to. Defaults to the request project. |
| `resourceLabels` | `map<string, string>` | Optional. MonitoredResource labels to associate the log with. The backend will automatically inject project and location. |
| `resourceType` | string | Optional. MonitoredResource type. Defaults to "global" if unspecified. |
| `tracingContext` | GoogleCloudAiplatformV1beta1CloudLoggingConfigTracingContext | Optional. Tracing context for the evaluation run. |

### `GoogleCloudAiplatformV1beta1CloudLoggingConfigTracingContext` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | Optional. Unique identifier for a conversation (session thread), used to store and correlate messages within a conversation. The value corresponds to the `gen_ai.conversation.id` field in the the OpenTelemetry GenAI attributes. |
| `spanId` | string | Optional. ID of the Cloud Trace span associated with the current operation in which the log is being written. e.g., `7a2190356c3fc94b`. If a span is being evaluated, this field should be populated. |
| `traceId` | string | Optional. Trace ID being written to Cloud Trace in association with this log entry. e.g., `12345`, the numeric ID from the resource name. If a trace or span is being evaluated, this field should be populated. |

### `GoogleCloudAiplatformV1beta1CodeExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `outcome` | string enum | Required. Outcome of the code execution. Values: `OUTCOME_UNSPECIFIED`, `OUTCOME_OK`, `OUTCOME_FAILED`, `OUTCOME_DEADLINE_EXCEEDED`. |
| `output` | string | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |

### `GoogleCloudAiplatformV1beta1CoherenceInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1CoherenceInstance | Required. Coherence instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1CoherenceSpec | Required. Spec for coherence score metric. |

### `GoogleCloudAiplatformV1beta1CoherenceInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |

### `GoogleCloudAiplatformV1beta1CoherenceResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for coherence score. |
| `explanation` | string | Output only. Explanation for coherence score. |
| `score` | number (float) | Output only. Coherence score. |

### `GoogleCloudAiplatformV1beta1CoherenceSpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1ColabImage` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. A human-readable description of the specified colab image release, populated by the system. Example: "Python 3.10", "Latest - current Python 3.11" |
| `releaseName` | string | Optional. The release name of the NotebookRuntime Colab image, e.g. "py310". If not specified, detault to the latest release. |

### `GoogleCloudAiplatformV1beta1CollaborativeProject` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the project was created. |
| `displayName` | string | Required. The user-visible name of the project. At most 256 characters. |
| `emoji` | string | Optional. The emoji shown as the project's icon. |
| `folder` | string | Optional. The full path of the local folder that backs the project, for a project created in the desktop app. Empty for a project created anywhere else. |
| `name` | string | Identifier. The resource name of the project. The service assigns the final ID segment. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. |
| `trustedParticipants` | `array<GoogleCloudAiplatformV1beta1TrustedParticipant>` | Optional. Unordered list. The participants granted access to the project. Each `(participant_type, identifier)` pair can appear at most once. |
| `updateTime` | string (google-datetime) | Output only. The time the project was last updated. |

### `GoogleCloudAiplatformV1beta1CollaborativeProjectConfig` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProject` | string | Optional. The resource name of the `CollaborativeProject` this task is scoped to: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}` The `{project}` segment must match the task's own Google Cloud project. Empty when the task is not scoped to a collaborative project. Only a root task (`parent_task_id` unset) may set or update this field; when `parent_task_id` is set, the subtask automatically inherits its root task's collaborative project (setting a different value is rejected with `INVALID_ARGUMENT`). Updating or clearing this field via `UpdateTask` is only allowed while the task is in the `IDLE` state (attempts in any other state are rejected with `FAILED_PRECONDITION`). |

### `GoogleCloudAiplatformV1beta1CometInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1CometInstance | Required. Comet instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1CometSpec | Required. Spec for comet metric. |

### `GoogleCloudAiplatformV1beta1CometInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |
| `source` | string | Optional. Source text in original language. |

### `GoogleCloudAiplatformV1beta1CometResult` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Comet score. Range depends on version. |

### `GoogleCloudAiplatformV1beta1CometSpec` fields

| Field | Type | Description |
|---|---|---|
| `sourceLanguage` | string | Optional. Source language in BCP-47 format. |
| `targetLanguage` | string | Optional. Target language in BCP-47 format. Covers both prediction and reference. |
| `version` | string enum | Required. Which version to use for evaluation. Values: `COMET_VERSION_UNSPECIFIED`, `COMET_22_SRC_REF`. |

### `GoogleCloudAiplatformV1beta1CompactSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `compaction` | GoogleCloudAiplatformV1beta1CompactionConfig | Required. The compaction configuration to apply. At least one compaction category (summarization or event editing) must be enabled within it. |

### `GoogleCloudAiplatformV1beta1CompactionConfig` fields

| Field | Type | Description |
|---|---|---|
| `eventEditing` | GoogleCloudAiplatformV1beta1CompactionConfigEventEditingConfig | Optional. Event-history editing compaction configuration. Set to enable deterministic event editing (e.g. masking oversized tool responses). Can be combined with `summarization`. |
| `summarization` | GoogleCloudAiplatformV1beta1CompactionConfigLlmSummarizationConfig | Optional. LLM summarization compaction configuration. Set to enable summarization-based compaction. Can be combined with `event_editing`. |

### `GoogleCloudAiplatformV1beta1CompactionConfigEventEditingConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Required. The event-editing mode. Only `AUTO` is supported for MVP. Values: `MODE_UNSPECIFIED`, `AUTO`. |

### `GoogleCloudAiplatformV1beta1CompactionConfigLlmSummarizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Required. The summarization mode. Only `AUTO` is supported for MVP. Values: `MODE_UNSPECIFIED`, `AUTO`. |

### `GoogleCloudAiplatformV1beta1CompleteTrialRequest` fields

| Field | Type | Description |
|---|---|---|
| `finalMeasurement` | GoogleCloudAiplatformV1beta1Measurement | Optional. If provided, it will be used as the completed Trial's final_measurement; Otherwise, the service will auto-select a previously reported measurement as the final-measurement |
| `infeasibleReason` | string | Optional. A human readable reason why the trial was infeasible. This should only be provided if `trial_infeasible` is true. |
| `trialInfeasible` | boolean | Optional. True if the Trial cannot be run with the given Parameter, and final_measurement will be ignored. |

### `GoogleCloudAiplatformV1beta1CompletionStats` fields

| Field | Type | Description |
|---|---|---|
| `failedCount` | string (int64) | Output only. The number of entities for which any error was encountered. |
| `incompleteCount` | string (int64) | Output only. In cases when enough errors are encountered a job, pipeline, or operation may be failed as a whole. Below is the number of entities for which the processing had not been finished (either in successful or failed state). Set to -1 if the number is unknown (for example, the operation failed before the total entity number could be collected). |
| `successfulCount` | string (int64) | Output only. The number of entities that had been processed successfully. |
| `successfulForecastPointCount` | string (int64) | Output only. The number of the successful forecast points that are generated by the forecasting model. This is ONLY used by the forecasting batch prediction. |

### `GoogleCloudAiplatformV1beta1CompositeReinforcementTuningRewardConfig` fields

| Field | Type | Description |
|---|---|---|
| `weightedRewardConfigs` | `array<GoogleCloudAiplatformV1beta1CompositeReinforcementTuningRewardConfigWeightedRewardConfig>` | List of reward function configurations with weights. |

### `GoogleCloudAiplatformV1beta1CompositeReinforcementTuningRewardConfigWeightedRewardConfig` fields

| Field | Type | Description |
|---|---|---|
| `rewardConfig` | GoogleCloudAiplatformV1beta1SingleReinforcementTuningRewardConfig | Single reward configuration. |
| `weight` | number (float) | How much this single reward contributes to the total overall reward. Total reward is a linear combination of single rewards with their corresponding weights, i.e., total_reward = ( weight_a \* reward_a + weight_b \* reward_b + ... ) / (weight_a + weight_b + ...) |

### `GoogleCloudAiplatformV1beta1ComputationBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `map<string, any>` | Optional. A map of parameters for the metric, e.g. {"rouge_type": "rougeL"}. |
| `type` | string enum | Required. The type of the computation based metric. Values: `COMPUTATION_BASED_METRIC_TYPE_UNSPECIFIED`, `EXACT_MATCH`, `BLEU`, `ROUGE`. |

### `GoogleCloudAiplatformV1beta1ComputeTokensRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Optional. Input content. |
| `instances` | `array<any>` | Optional. The instances that are the input to token computing API call. Schema is identical to the prediction schema of the text model, even for the non-text models, like chat models, or Codey models. |
| `model` | string | Optional. The name of the publisher model requested to serve the prediction. Format: projects/{project}/locations/{location}/publishers/\*/models/\* |

### `GoogleCloudAiplatformV1beta1ComputeTokensResponse` fields

| Field | Type | Description |
|---|---|---|
| `tokensInfo` | `array<GoogleCloudAiplatformV1beta1TokensInfo>` | Lists of tokens info from the input. A ComputeTokensRequest could have multiple instances with a prompt in each instance. We also need to return lists of tokens info for the request with multiple instances. |

### `GoogleCloudAiplatformV1beta1ContainerRegistryDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | Required. Container Registry URI of a container image. Only Google Container Registry and Artifact Registry are supported now. Accepted forms: \* Google Container Registry path. For example: `gcr.io/projectId/imageName:tag`. \* Artifact Registry path. For example: `us-central1-docker.pkg.dev/projectId/repoName/imageName:tag`. If a tag is not specified, "latest" will be used as the default tag. |

### `GoogleCloudAiplatformV1beta1ContainerSpec` fields

| Field | Type | Description |
|---|---|---|
| `args` | `array<string>` | The arguments to be passed when starting the container. |
| `command` | `array<string>` | The command to be invoked when the container is started. It overrides the entrypoint instruction in Dockerfile when provided. |
| `env` | `array<GoogleCloudAiplatformV1beta1EnvVar>` | Environment variables to be passed to the container. Maximum limit is 100. |
| `imageUri` | string | Required. The URI of a container image in the Container Registry that is to be run on each worker replica. |

### `GoogleCloudAiplatformV1beta1Content` fields

| Field | Type | Description |
|---|---|---|
| `parts` | `array<GoogleCloudAiplatformV1beta1Part>` | Required. A list of Part objects that make up a single message. Parts of a message can have different MIME types. A Content message must have at least one Part. |
| `role` | string | Optional. The producer of the content. Must be either 'user' or 'model'. If not set, the service will default to 'user'. |

### `GoogleCloudAiplatformV1beta1ContentMap` fields

| Field | Type | Description |
|---|---|---|
| `values` | `map<string, GoogleCloudAiplatformV1beta1ContentMapContents>` | Optional. Map of placeholder to contents. |

### `GoogleCloudAiplatformV1beta1ContentMapContents` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Optional. Repeated contents. |

### `GoogleCloudAiplatformV1beta1ContentsExample` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Required. The content of the conversation with the model that resulted in the expected output. |
| `expectedContents` | `array<GoogleCloudAiplatformV1beta1ContentsExampleExpectedContent>` | Required. The expected output for the given `contents`. To represent multi-step reasoning, this is a repeated field that contains the iterative steps of the expected output. |

### `GoogleCloudAiplatformV1beta1ContentsExampleExpectedContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1Content | Required. A single step's content. |

### `GoogleCloudAiplatformV1beta1Context` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Context was created. |
| `description` | string | Description of the Context |
| `displayName` | string | User provided display name of the Context. May be up to 128 Unicode characters. |
| `etag` | string | An eTag used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Contexts. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Context (System labels are excluded). |
| `metadata` | `map<string, any>` | Properties of the Context. Top level metadata keys' heading and trailing spaces will be trimmed. The size of this field should not exceed 200KB. |
| `name` | string | Immutable. The resource name of the Context. |
| `parentContexts` | `array<string>` | Output only. A list of resource names of Contexts that are parents of this Context. A Context may have at most 10 parent_contexts. |
| `schemaTitle` | string | The title of the schema describing the metadata. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `schemaVersion` | string | The version of the schema in schema_name to use. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Context was last updated. |

### `GoogleCloudAiplatformV1beta1ContextScope` fields

| Field | Type | Description |
|---|---|---|
| `allowedTools` | GoogleCloudAiplatformV1beta1ToolRefs | Keep only these tools from the agent's inherited set. |
| `collaborativeProject` | GoogleCloudAiplatformV1beta1CollaborativeProjectConfig | Optional. Optional collaborative project configuration for this task. Only a root task (`parent_task_id` unset) may set or update this field; when `parent_task_id` is set, the subtask automatically inherits its root task's collaborative project (setting a different value is rejected with `INVALID_ARGUMENT`). Updating or clearing this field via `UpdateTask` is only allowed while the task is in the `IDLE` state (attempts in any other state are rejected with `FAILED_PRECONDITION`). |
| `dataConnectorConfig` | GoogleCloudAiplatformV1beta1DataConnectorConfig | Optional. Data connector configuration for this task. |
| `environment` | GenaiEnvironmentConfig | Optional. Optional server-managed sandbox environment for the task: skills and tools mounted into the sandbox plus the egress policy. Reuses the Interactions EnvironmentConfig (e.g. SKILL_REGISTRY sources to mount skills, network egress allowlist). |
| `excludedTools` | GoogleCloudAiplatformV1beta1ToolRefs | Remove these tools from the agent's inherited set. |
| `externalBrowser` | GoogleCloudAiplatformV1beta1ExternalBrowser | Optional. Optional browser on the connecting client that the task's browser actions run on, instead of a browser in a server-managed sandbox. Supported with `environment`, `no_environment`, or no `environment_config`. |
| `externalMount` | GoogleCloudAiplatformV1beta1ExternalMount | Optional. Optional directory on the connecting client mounted into the task's server-managed environment. File operations under its `mount_path` are relayed to the client. Supported only when `environment` is set. |
| `localEnvironment` | GenaiLocalEnvironmentConfig | Optional. Optional client-side ("local") environment: the agent's built-in filesystem/shell operations are yielded to the connecting client (e.g. the gogo desktop client) to execute locally, instead of running in a server-managed sandbox. Mirrors Interaction.local_environment and is mutually exclusive with `environment`. (Independent of any client-declared function tools, which are always executed on the client regardless of this field.) |
| `memoryConfig` | GoogleCloudAiplatformV1beta1TaskMemoryConfig | Optional. Memory settings for this task. |

### `GoogleCloudAiplatformV1beta1ConversationTurn` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1AgentEvent>` | Optional. The list of events that occurred during this turn. |
| `turnId` | string | Optional. A unique identifier for the turn. Useful for referencing specific turns across systems. |
| `turnIndex` | integer (int32) | Required. The 0-based index of the turn in the conversation sequence. |

### `GoogleCloudAiplatformV1beta1CopyModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1CopyModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `customServiceAccount` | string | Optional. The user-provided custom service account to use to do the copy model. If empty, Vertex AI Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) will be used to access resources needed to upload the model. This account must belong to the destination project where the model is copied to, i.e., the project specified in the `parent` field of this request and have the Vertex AI Service Agent role in the source project. Requires the user copying the Model to have the `iam.serviceAccounts.actAs` permission on this service account. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key options. If this is set, then the Model copy will be encrypted with the provided encryption key. |
| `modelId` | string | Optional. Copy source_model into a new Model with this ID. The ID will become the final component of the model resource name. This value may be up to 63 characters, and valid characters are `[a-z0-9_-]`. The first character cannot be a number or hyphen. |
| `parentModel` | string | Optional. Specify this field to copy source_model into this existing Model as a new version. Format: `projects/{project}/locations/{location}/models/{model}` |
| `sourceModel` | string | Required. The resource name of the Model to copy. That Model must be in the same Project. Format: `projects/{project}/locations/{location}/models/{model}` |

### `GoogleCloudAiplatformV1beta1CopyModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | The name of the copied Model resource. Format: `projects/{project}/locations/{location}/models/{model}` |
| `modelVersionId` | string | Output only. The version ID of the model that is copied. |

### `GoogleCloudAiplatformV1beta1CorpusStatus` fields

| Field | Type | Description |
|---|---|---|
| `errorStatus` | string | Output only. Only when the `state` field is ERROR. |
| `state` | string enum | Output only. RagCorpus life state. Values: `UNKNOWN`, `INITIALIZED`, `ACTIVE`, `ERROR`. |

### `GoogleCloudAiplatformV1beta1CorroborateContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1Content | Optional. Input content to corroborate, only text format is supported for now. |
| `facts` | `array<GoogleCloudAiplatformV1beta1Fact>` | Optional. Facts used to generate the text can also be used to corroborate the text. |
| `parameters` | GoogleCloudAiplatformV1beta1CorroborateContentRequestParameters | Optional. Parameters that can be set to override default settings per request. |

### `GoogleCloudAiplatformV1beta1CorroborateContentRequestParameters` fields

| Field | Type | Description |
|---|---|---|
| `citationThreshold` | number (double) | Optional. Only return claims with citation score larger than the threshold. |

### `GoogleCloudAiplatformV1beta1CorroborateContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `claims` | `array<GoogleCloudAiplatformV1beta1Claim>` | Claims that are extracted from the input content and facts that support the claims. |
| `corroborationScore` | number (float) | Confidence score of corroborating content. Value is \[0,1\] with 1 is the most confidence. |

### `GoogleCloudAiplatformV1beta1CountTokensRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Optional. Input content. |
| `generationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Optional. Generation config that the model will use to generate the response. |
| `instances` | `array<any>` | Optional. The instances that are the input to token counting call. Schema is identical to the prediction schema of the underlying model. |
| `model` | string | Optional. The name of the publisher model requested to serve the prediction. Format: `projects/{project}/locations/{location}/publishers/*/models/*` |
| `systemInstruction` | GoogleCloudAiplatformV1beta1Content | Optional. The user provided system instructions for the model. Note: only text should be used in parts and content in each part will be in a separate paragraph. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. A list of `Tools` the model may use to generate the next response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. |

### `GoogleCloudAiplatformV1beta1CountTokensResponse` fields

| Field | Type | Description |
|---|---|---|
| `promptTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. List of modalities that were processed in the request input. |
| `totalBillableCharacters` | integer (int32) | The total number of billable characters counted across all instances from the request. |
| `totalTokens` | integer (int32) | The total number of tokens counted across all instances from the request. |

### `GoogleCloudAiplatformV1beta1CreateDatasetOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1CreateDatasetVersionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1CreateDeploymentResourcePoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1CreateDeploymentResourcePoolRequest` fields

| Field | Type | Description |
|---|---|---|
| `deploymentResourcePool` | GoogleCloudAiplatformV1beta1DeploymentResourcePool | Required. The DeploymentResourcePool to create. |
| `deploymentResourcePoolId` | string | Required. The ID to use for the DeploymentResourcePool, which will become the final component of the DeploymentResourcePool's resource name. The maximum length is 63 characters, and valid characters are `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`. |

### `GoogleCloudAiplatformV1beta1CreateEndpointOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deploymentStage` | string enum | Output only. The deployment stage of the model. Only populated if this CreateEndpoint request deploys a model at the same time. Values: `DEPLOYMENT_STAGE_UNSPECIFIED`, `STARTING_DEPLOYMENT`, `PREPARING_MODEL`, `CREATING_SERVING_CLUSTER`, `ADDING_NODES_TO_CLUSTER`, `GETTING_CONTAINER_IMAGE`, `STARTING_MODEL_SERVER`, `FINISHING_UP`, `DEPLOYMENT_TERMINATED`, `SUCCESSFULLY_DEPLOYED`, `FAILED_TO_DEPLOY`. |
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1CreateEntityTypeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for EntityType. |

### `GoogleCloudAiplatformV1beta1CreateExtensionControllerOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1CreateFeatureGroupOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for FeatureGroup. |

### `GoogleCloudAiplatformV1beta1CreateFeatureOnlineStoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for FeatureOnlineStore. |

### `GoogleCloudAiplatformV1beta1CreateFeatureOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Feature. |

### `GoogleCloudAiplatformV1beta1CreateFeatureRequest` fields

| Field | Type | Description |
|---|---|---|
| `feature` | GoogleCloudAiplatformV1beta1Feature | Required. The Feature to create. |
| `featureId` | string | Required. The ID to use for the Feature, which will become the final component of the Feature's resource name. This value may be up to 128 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number. The value must be unique within an EntityType/FeatureGroup. |
| `parent` | string | Required. The resource name of the EntityType or FeatureGroup to create a Feature. Format for entity_type as parent: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` Format for feature_group as parent: `projects/{project}/locations/{location}/featureGroups/{feature_group}` |

### `GoogleCloudAiplatformV1beta1CreateFeatureViewOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for FeatureView Create. |

### `GoogleCloudAiplatformV1beta1CreateFeaturestoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Featurestore. |

### `GoogleCloudAiplatformV1beta1CreateIndexEndpointOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1CreateIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |
| `nearestNeighborSearchOperationMetadata` | GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadata | The operation metadata with regard to Matching Engine Index operation. |

### `GoogleCloudAiplatformV1beta1CreateMetadataStoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for creating a MetadataStore. |

### `GoogleCloudAiplatformV1beta1CreateModelMonitorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1CreateModelMonitoringJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `modelMonitoringJob` | GoogleCloudAiplatformV1beta1ModelMonitoringJob | Required. The ModelMonitoringJob to create |
| `modelMonitoringJobId` | string | Optional. The ID to use for the Model Monitoring Job, which will become the final component of the model monitoring job resource name. The maximum length is 63 characters, and valid characters are `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`. |
| `parent` | string | Required. The parent of the ModelMonitoringJob. Format: `projects/{project}/locations/{location}/modelMoniitors/{model_monitor}` |

### `GoogleCloudAiplatformV1beta1CreateNotebookExecutionJobOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |
| `progressMessage` | string | A human-readable message that shows the intermediate progress details of NotebookRuntime. |

### `GoogleCloudAiplatformV1beta1CreateNotebookExecutionJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `notebookExecutionJob` | GoogleCloudAiplatformV1beta1NotebookExecutionJob | Required. The NotebookExecutionJob to create. |
| `notebookExecutionJobId` | string | Optional. User specified ID for the NotebookExecutionJob. |
| `parent` | string | Required. The resource name of the Location to create the NotebookExecutionJob. Format: `projects/{project}/locations/{location}` |

### `GoogleCloudAiplatformV1beta1CreateNotebookRuntimeTemplateOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1CreateOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Common part of operation metadata. |

### `GoogleCloudAiplatformV1beta1CreatePersistentResourceOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for PersistentResource. |
| `progressMessage` | string | Progress Message for Create LRO |

### `GoogleCloudAiplatformV1beta1CreatePipelineJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The resource name of the Location to create the PipelineJob in. Format: `projects/{project}/locations/{location}` |
| `pipelineJob` | GoogleCloudAiplatformV1beta1PipelineJob | Required. The PipelineJob to create. |
| `pipelineJobId` | string | The ID to use for the PipelineJob, which will become the final component of the PipelineJob name. If not provided, an ID will be automatically generated. This value should be less than 128 characters, and valid characters are `/a-z-/`. |

### `GoogleCloudAiplatformV1beta1CreateRagDataSchemaRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The resource name of the RagCorpus to create the RagDataSchema in. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragDataSchema` | GoogleCloudAiplatformV1beta1RagDataSchema | Required. The RagDataSchema to create. |
| `ragDataSchemaId` | string | Optional. The ID to use for the RagDataSchema, which will become the final component of the RagDataSchema's resource name if the user chooses to specify. Otherwise, RagDataSchema id will be generated by system. This value should be up to 63 characters, and valid characters are /a-z-/. The first character must be a letter, the last could be a letter or a number. |

### `GoogleCloudAiplatformV1beta1CreateRagMetadataRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The parent resource where this metadata will be created. Format: `projects/{project_number}/locations/{location_id}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |
| `ragMetadata` | GoogleCloudAiplatformV1beta1RagMetadata | Required. The metadata to create. |
| `ragMetadataId` | string | Optional. The ID to use for the metadata, which will become the final component of the metadata's resource name if the user chooses to specify. Otherwise, metadata id will be generated by system. This value should be up to 63 characters, and valid characters are /a-z-/. The first character must be a letter, the last could be a letter or a number. |

### `GoogleCloudAiplatformV1beta1CreateRegistryFeatureOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Feature. |

### `GoogleCloudAiplatformV1beta1CreateServingProfileOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Output only. The standard operation metadata for Vertex AI. |

### `GoogleCloudAiplatformV1beta1CreateSolverOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The generic operation information. |

### `GoogleCloudAiplatformV1beta1CreateSpecialistPoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1CreateTensorboardOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Tensorboard. |

### `GoogleCloudAiplatformV1beta1CreateTensorboardRunRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The resource name of the TensorboardExperiment to create the TensorboardRun in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `tensorboardRun` | GoogleCloudAiplatformV1beta1TensorboardRun | Required. The TensorboardRun to create. |
| `tensorboardRunId` | string | Required. The ID to use for the Tensorboard run, which becomes the final component of the Tensorboard run's resource name. This value should be 1-128 characters, and valid characters are `/a-z-/`. |

### `GoogleCloudAiplatformV1beta1CreateTensorboardTimeSeriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The resource name of the TensorboardRun to create the TensorboardTimeSeries in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `tensorboardTimeSeries` | GoogleCloudAiplatformV1beta1TensorboardTimeSeries | Required. The TensorboardTimeSeries to create. |
| `tensorboardTimeSeriesId` | string | Optional. The user specified unique ID to use for the TensorboardTimeSeries, which becomes the final component of the TensorboardTimeSeries's resource name. This value should match "a-z0-9{0, 127}" |

### `GoogleCloudAiplatformV1beta1CronSchedule` fields

| Field | Type | Description |
|---|---|---|
| `expression` | string | Required. The cron expression, e.g. "0 8 \* \* MON-FRI". Any field may also be `?` or `?/step` to let the service pick the value, so that schedules do not all fire at the same moment: `?` picks one value in the field's range, and `?/step` picks a start within the first step and repeats every step from there. The pick is made once, when the schedule is created or updated, and the expression is stored with the picked values in place of `?` (e.g. "?/30 \* \* \* \*" is stored as "17-59/30 \* \* \* \*"); sending a `?` again picks new values. |
| `timeZone` | string | Optional. Optional IANA time zone name, e.g. "America/Los_Angeles". Defaults to UTC. |

### `GoogleCloudAiplatformV1beta1CsvDestination` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1beta1CsvSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1beta1CustomCodeExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Custom code execution score. |

### `GoogleCloudAiplatformV1beta1CustomCodeExecutionSpec` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionRegion` | string | Optional. The region to use for code execution. If set, the Code Execution Sandbox will be invoked in the specified region regardless of the request's originating region. Must be a region where the Code Execution Sandbox is available. For the current list of supported regions (https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/locations). If unset, the request's originating region is used; requests from regions where the sandbox is unavailable will fail with UNIMPLEMENTED. |
| `evaluationFunction` | string | Required. Python function. Expected user to define the following function, e.g.: def evaluate(instance: dict\[str, Any\]) -> float: Please include this function signature in the code snippet. Instance is the evaluation instance, any fields populated in the instance are available to the function as instance\[field_name\]. Example: Example input: instance= EvaluationInstance( response=EvaluationInstance.InstanceData(text="The answer is 4."), reference=EvaluationInstance.InstanceData(text="4") ) Example converted input: { 'response': {'text': 'The answer is 4.'}, 'reference': {'text': '4'} } Example python function: def evaluate(instance: dict\[str, Any\]) -> float: if instance'response' == instance'reference': return 1.0 return 0.0 CustomCodeExecutionSpec is also supported in Batch Evaluation (EvalDataset RPC) and Tuning Evaluation. Each line in the input jsonl file will be converted to dict\[str, Any\] and passed to the evaluation function. |

### `GoogleCloudAiplatformV1beta1CustomDetectorConfig` fields

| Field | Type | Description |
|---|---|---|
| `anomalyAnalysis` | GoogleCloudAiplatformV1beta1CustomDetectorConfigAnomalyAnalysis | Optional. The anomaly criterion evaluated by an LLM against the sessions the filters admitted, or against every session when no filter is set. |
| `filterCombination` | string | Optional. How the entries in `filters` combine, as a join over their 1-based positions, for example "1 AND 2" or "1 OR 2 OR 3". The operators are uppercase "AND" and "OR", and each level uses only one of them. To combine both, put one inside parentheses, as in "(1 AND 2) OR 3". Parentheses nest at most one level, and every filter must appear. Required when `filters` holds more than one entry, and validated whenever set. |
| `filters` | `array<GoogleCloudAiplatformV1beta1CustomDetectorConfigFilter>` | Optional. Deterministic predicates a session must satisfy. At most five. |

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigAnomalyAnalysis` fields

| Field | Type | Description |
|---|---|---|
| `prompt` | string | Required. What the detector should flag, written as a description of the anomaly rather than as instructions to the model. Evaluated against each session's transcript. |

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilter` fields

| Field | Type | Description |
|---|---|---|
| `dataType` | string enum | Optional. How to interpret the field and value. Required for TOOL_CALL_ARGS and TOOL_CALL_RESPONSE, whose underlying values are untyped; must be unset for every other field type, whose type the field itself determines. Values: `DATA_TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `BOOL`. |
| `field` | GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterField | Required. What the filter observes. |
| `operation` | GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterOperation | Required. How `field` is compared against `value`. |
| `value` | GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterValue | Required. The literal compared against `field`. |

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterField` fields

| Field | Type | Description |
|---|---|---|
| `qualifiers` | GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterFieldQualifiers | Optional. Additional context for `type`. |
| `type` | string enum | Required. The observable property. Values: `TYPE_UNSPECIFIED`, `USER_PROMPT_TEXT`, `USER_PROMPT_LENGTH_CHARS`, `USER_PROMPT_TURN_COUNT`, `LLM_RESPONSE_TEXT`, `LLM_RESPONSE_LENGTH_CHARS`, `LLM_RESPONSE_TURN_COUNT`, `TOOL_CALL_COUNT`, `TOOL_CALL_ARGS`, `TOOL_CALL_RESPONSE`, `ERROR_COUNT`, `AGENT_ID`. |

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterFieldQualifiers` fields

| Field | Type | Description |
|---|---|---|
| `toolName` | string | Optional. The tool this field refers to. Required for TOOL_CALL_COUNT, TOOL_CALL_ARGS and TOOL_CALL_RESPONSE; enforced on write. |
| `toolParameterName` | string | Optional. The tool parameter whose argument this field refers to. Required for TOOL_CALL_ARGS; enforced on write. |

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterOperation` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Required. The comparison to apply. Values: `TYPE_UNSPECIFIED`, `CONTAINS`, `NOT_CONTAINS`, `MATCH_REGEX`, `GREATER_THAN`, `GREATER_THAN_OR_EQUALS`, `LESS_THAN`, `LESS_THAN_OR_EQUALS`, `EQUALS`, `NOT_EQUALS`. |

### `GoogleCloudAiplatformV1beta1CustomDetectorConfigFilterValue` fields

| Field | Type | Description |
|---|---|---|
| `literal` | string | Required. The literal, always carried as a string. `Field.Type` determines how it is interpreted, except for TOOL_CALL_ARGS and TOOL_CALL_RESPONSE, where `Filter.data_type` does. |

### `GoogleCloudAiplatformV1beta1CustomJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the CustomJob was created. |
| `displayName` | string | Required. The display name of the CustomJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key options for a CustomJob. If this is set, then all resources created by the CustomJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the CustomJob entered any of the following states: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when job's state is `JOB_STATE_FAILED` or `JOB_STATE_CANCELLED`. |
| `jobSpec` | GoogleCloudAiplatformV1beta1CustomJobSpec | Required. Job spec. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize CustomJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Output only. Resource name of a CustomJob. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `startTime` | string (google-datetime) | Output only. Time when the CustomJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `updateTime` | string (google-datetime) | Output only. Time when the CustomJob was most recently updated. |
| `webAccessUris` | `map<string, string>` | Output only. URIs for accessing interactive shells (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) (one URI for each training node). Only available if job_spec.enable_web_access is `true`. The keys are names of each node in the training job; for example, `workerpool0-0` for the primary node, `workerpool1-0` for the first node in the second worker pool, and `workerpool1-1` for the second node in the second worker pool. The values are the URIs for each node's interactive shell. |

### `GoogleCloudAiplatformV1beta1CustomJobSpec` fields

| Field | Type | Description |
|---|---|---|
| `baseOutputDirectory` | GoogleCloudAiplatformV1beta1GcsDestination | The Cloud Storage location to store the output of this CustomJob or HyperparameterTuningJob. For HyperparameterTuningJob, the baseOutputDirectory of each child CustomJob backing a Trial is set to a subdirectory of name id under its parent HyperparameterTuningJob's baseOutputDirectory. The following Vertex AI environment variables will be passed to containers or python modules when this field is set: For CustomJob: \* AIP_MODEL_DIR = `/model/` \* AIP_CHECKPOINT_DIR = `/checkpoints/` \* AIP_TENSORBOARD_LOG_DIR = `/logs/` For CustomJob backing a Trial of HyperparameterTuningJob: \* AIP_MODEL_DIR = `//model/` \* AIP_CHECKPOINT_DIR = `//checkpoints/` \* AIP_TENSORBOARD_LOG_DIR = `//logs/` |
| `enableDashboardAccess` | boolean | Optional. Whether you want Vertex AI to enable access to the customized dashboard in training chief container. If set to `true`, you can access the dashboard at the URIs given by CustomJob.web_access_uris or Trial.web_access_uris (within HyperparameterTuningJob.trials). |
| `enableWebAccess` | boolean | Optional. Whether you want Vertex AI to enable interactive shell access (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) to training containers. If set to `true`, you can access interactive shells at the URIs given by CustomJob.web_access_uris or Trial.web_access_uris (within HyperparameterTuningJob.trials). |
| `experiment` | string | Optional. The Experiment associated with this job. Format: `projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}` |
| `experimentRun` | string | Optional. The Experiment Run associated with this job. Format: `projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}-{experiment-run-name}` |
| `models` | `array<string>` | Optional. The name of the Model resources for which to generate a mapping to artifact URIs. Applicable only to some of the Google-provided custom jobs. Format: `projects/{project}/locations/{location}/models/{model}` In order to retrieve a specific version of the model, also provide the version ID or version alias. Example: `projects/{project}/locations/{location}/models/{model}@2` or `projects/{project}/locations/{location}/models/{model}@golden` If no version ID or alias is specified, the "default" version will be returned. The "default" version alias is created for the first version of the model, and can be moved to other versions later on. There will be exactly one default version. |
| `network` | string | Optional. The full name of the Compute Engine network to which the Job should be peered. For example, `projects/12345/global/networks/myVPC`. Format is of the form `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in `12345`, and {network} is a network name. To specify this field, you must have already configured VPC Network Peering for Vertex AI (https://cloud.google.com/vertex-ai/docs/general/vpc-peering). If this field is left unspecified, the job is not peered with any network. |
| `persistentResourceId` | string | Optional. The ID of the PersistentResource in the same Project and Location which to run If this is specified, the job will be run on existing machines held by the PersistentResource instead of on-demand short-live machines. The network and CMEK configs on the job should be consistent with those on the PersistentResource, otherwise, the job will be rejected. |
| `protectedArtifactLocationId` | string | The ID of the location to store protected artifacts. e.g. us-central1. Populate only when the location is different than CustomJob location. List of supported locations: https://cloud.google.com/vertex-ai/docs/general/locations |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1beta1PscInterfaceConfig | Optional. Configuration for PSC-I for CustomJob. |
| `reservedIpRanges` | `array<string>` | Optional. A list of names for the reserved ip ranges under the VPC network that can be used for this job. If set, we will deploy the job within the provided ip ranges. Otherwise, the job will be deployed to any ip ranges under the provided VPC network. Example: \['vertex-ai-ip-range'\]. |
| `scheduling` | GoogleCloudAiplatformV1beta1Scheduling | Scheduling options for a CustomJob. |
| `serviceAccount` | string | Specifies the service account for workload run-as account. Users submitting jobs must have act-as permission on this run-as account. If unspecified, the Vertex AI Custom Code Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) for the CustomJob's project is used. |
| `tensorboard` | string | Optional. The name of a Vertex AI Tensorboard resource to which this CustomJob will upload Tensorboard logs. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `workerPoolSpecs` | `array<GoogleCloudAiplatformV1beta1WorkerPoolSpec>` | Required. The spec of the worker pools including machine type and Docker image. All worker pools except the first one are optional and can be skipped by providing an empty value. |

### `GoogleCloudAiplatformV1beta1CustomOutput` fields

| Field | Type | Description |
|---|---|---|
| `rawOutputs` | GoogleCloudAiplatformV1beta1RawOutput | Output only. List of raw output strings. |

### `GoogleCloudAiplatformV1beta1CustomOutputFormatConfig` fields

| Field | Type | Description |
|---|---|---|
| `returnRawOutput` | boolean | Optional. Whether to return raw output. |

### `GoogleCloudAiplatformV1beta1DataAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataAgent` | string | Required. The resource name of the Gemini Data Analytics data agent. Format: `projects/{project}/locations/{location}/dataAgents/{data_agent}`. For example: `projects/123/locations/us-central1/dataAgents/my-agent`. |

### `GoogleCloudAiplatformV1beta1DataConnectorConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataConnectors` | `map<string, string>` | Optional. Map of active connector short name / data_source (e.g., "jira", "servicenow") to its full DataConnector resource name (e.g., "projects/{project}/locations/{location}/collections/{collection}/dataConnector"). If multiple connectors share a data_source, the first configured connector for that data_source is retained. |
| `engineResourceName` | string | Optional. Full resource name of the Discovery Engine Engine (e.g., "projects/{project}/locations/{location}/collections/{collection}/engines/{engine}"). |

### `GoogleCloudAiplatformV1beta1DataItem` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this DataItem was created. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your DataItems. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one DataItem(System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `name` | string | Output only. The resource name of the DataItem. |
| `payload` | any | Required. The data that the DataItem represents (for example, an image or a text snippet). The schema of the payload is stored in the parent Dataset's metadata schema's dataItemSchemaUri field. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this DataItem was last updated. |

### `GoogleCloudAiplatformV1beta1DataItemView` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GoogleCloudAiplatformV1beta1Annotation>` | The Annotations on the DataItem. If too many Annotations should be returned for the DataItem, this field will be truncated per annotations_limit in request. If it was, then the has_truncated_annotations will be set to true. |
| `dataItem` | GoogleCloudAiplatformV1beta1DataItem | The DataItem. |
| `hasTruncatedAnnotations` | boolean | True if and only if the Annotations field has been truncated. It happens if more Annotations for this DataItem met the request's annotation_filter than are allowed to be returned by annotations_limit. Note that if Annotations field is not being returned due to field mask, then this field will not be set to true no matter how many Annotations are there. |

### `GoogleCloudAiplatformV1beta1DataLabelingJob` fields

| Field | Type | Description |
|---|---|---|
| `activeLearningConfig` | GoogleCloudAiplatformV1beta1ActiveLearningConfig | Parameters that configure the active learning pipeline. Active learning will label the data incrementally via several iterations. For every iteration, it will select a batch of data based on the sampling strategy. |
| `annotationLabels` | `map<string, string>` | Labels to assign to annotations generated by this DataLabelingJob. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this DataLabelingJob was created. |
| `currentSpend` | GoogleTypeMoney | Output only. Estimated cost(in US dollars) that the DataLabelingJob has incurred to date. |
| `datasets` | `array<string>` | Required. Dataset resource names. Right now we only support labeling from a single Dataset. Format: `projects/{project}/locations/{location}/datasets/{dataset}` |
| `displayName` | string | Required. The user-defined name of the DataLabelingJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. Display name of a DataLabelingJob. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a DataLabelingJob. If set, this DataLabelingJob will be secured by this key. Note: Annotations created in the DataLabelingJob are associated with the EncryptionSpec of the Dataset they are exported to. |
| `error` | GoogleRpcStatus | Output only. DataLabelingJob errors. It is only populated when job's state is `JOB_STATE_FAILED` or `JOB_STATE_CANCELLED`. |
| `inputs` | any | Required. Input config parameters for the DataLabelingJob. |
| `inputsSchemaUri` | string | Required. Points to a YAML file stored on Google Cloud Storage describing the config for a specific type of DataLabelingJob. The schema files that can be used here are found in the https://storage.googleapis.com/google-cloud-aiplatform bucket in the /schema/datalabelingjob/inputs/ folder. |
| `instructionUri` | string | Required. The Google Cloud Storage location of the instruction pdf. This pdf is shared with labelers, and provides detailed description on how to label DataItems in Datasets. |
| `labelerCount` | integer (int32) | Required. Number of labelers to work on each DataItem. |
| `labelingProgress` | integer (int32) | Output only. Current labeling job progress percentage scaled in interval \[0, 100\], indicating the percentage of DataItems that has been finished. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your DataLabelingJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. Following system labels exist for each DataLabelingJob: \* "aiplatform.googleapis.com/schema": output only, its value is the inputs_schema's title. |
| `name` | string | Output only. Resource name of the DataLabelingJob. |
| `specialistPools` | `array<string>` | The SpecialistPools' resource names associated with this job. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this DataLabelingJob was updated most recently. |

### `GoogleCloudAiplatformV1beta1Dataset` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Dataset was created. |
| `dataItemCount` | string (int64) | Output only. The number of DataItems in this Dataset. Only apply for non-structured Dataset. |
| `description` | string | The description of the Dataset. |
| `displayName` | string | Required. The user-defined name of the Dataset. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a Dataset. If set, this Dataset and all sub-resources of this Dataset will be secured by this key. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Datasets. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Dataset (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. Following system labels exist for each Dataset: \* "aiplatform.googleapis.com/dataset_metadata_schema": output only, its value is the metadata_schema's title. |
| `metadata` | any | Required. Additional information about the Dataset. |
| `metadataArtifact` | string | Output only. The resource name of the Artifact that was created in MetadataStore when creating the Dataset. The Artifact resource name pattern is `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`. |
| `metadataSchemaUri` | string | Required. Points to a YAML file stored on Google Cloud Storage describing additional information about the Dataset. The schema is defined as an OpenAPI 3.0.2 Schema Object. The schema files that can be used here are found in gs://google-cloud-aiplatform/schema/dataset/metadata/. |
| `modelReference` | string | Optional. Reference to the public base model last used by the dataset. Only set for prompt datasets. |
| `name` | string | Output only. Identifier. The resource name of the Dataset. Format: `projects/{project}/locations/{location}/datasets/{dataset}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `savedQueries` | `array<GoogleCloudAiplatformV1beta1SavedQuery>` | All SavedQueries belong to the Dataset will be returned in List/Get Dataset response. The annotation_specs field will not be populated except for UI cases which will only use annotation_spec_count. In CreateDataset request, a SavedQuery is created together if this field is set, up to one SavedQuery can be set in CreateDatasetRequest. The SavedQuery should not contain any AnnotationSpec. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Dataset was last updated. |

### `GoogleCloudAiplatformV1beta1DatasetCustomMetric` fields

| Field | Type | Description |
|---|---|---|
| `aggregationFunction` | string | Required. The Python code string containing the aggregation function. Expected function signature: `def aggregate(instances: list[dict[str, Any]]) -> dict[str, float]:` The `instances` argument is a list of dictionaries, where each dictionary represents a single evaluation result item. The structure of each dictionary corresponds to the fields in the `EvaluationResult` message. This includes: - `"request"`: Contains the original input data and model inputs (from `EvaluationResult.EvaluationRequest`). - `"candidate_results"`: Contains the results of any instance-level metrics (from `EvaluationResult.CandidateResults`). Example of a single item in the `instances` list: { "request": { "prompt": {"text": "What is the capital of France?"}, "golden_response": {"text": "Paris"}, "candidate_responses": \[{"candidate": "model-v1", "text": "Paris"}\] }, "candidate_results": \[ {"metric": "exact_match", "score": 1.0}, {"metric": "bleu", "score": 0.9} \] } |
| `displayName` | string | Optional. A display name for this custom summary metric. Used to prefix keys in the output summaryMetrics map. If not provided, a default name like "dataset_custom_metric_1", "dataset_custom_metric_2", etc., will be generated based on the order in the repeated field. |

### `GoogleCloudAiplatformV1beta1DatasetDistribution` fields

| Field | Type | Description |
|---|---|---|
| `buckets` | `array<GoogleCloudAiplatformV1beta1DatasetDistributionDistributionBucket>` | Output only. Defines the histogram bucket. |
| `max` | number (double) | Output only. The maximum of the population values. |
| `mean` | number (double) | Output only. The arithmetic mean of the values in the population. |
| `median` | number (double) | Output only. The median of the values in the population. |
| `min` | number (double) | Output only. The minimum of the population values. |
| `p5` | number (double) | Output only. The 5th percentile of the values in the population. |
| `p95` | number (double) | Output only. The 95th percentile of the values in the population. |
| `sum` | number (double) | Output only. Sum of a given population of values. |

### `GoogleCloudAiplatformV1beta1DatasetDistributionDistributionBucket` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Output only. Number of values in the bucket. |
| `left` | number (double) | Output only. Left bound of the bucket. |
| `right` | number (double) | Output only. Right bound of the bucket. |

### `GoogleCloudAiplatformV1beta1DatasetStats` fields

| Field | Type | Description |
|---|---|---|
| `contentsPerExampleDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for the number of contents per example. |
| `droppedExampleIndices` | `array<string (int64)>` | Output only. A partial sample of the indices (starting from 1) of the dropped examples. |
| `droppedExampleReasons` | `array<string>` | Output only. For each index in `dropped_example_indices`, the user-facing reason why the example was dropped. |
| `reinforcementTuningUserDatasetExamples` | GoogleCloudAiplatformV1beta1ReinforcementTuningUserDatasetExamples | Output only. Sample user dataset examples in the training dataset uri for Reinforcement Tuning. |
| `totalBillableCharacterCount` | string (int64) | Output only. Number of billable characters in the tuning dataset. |
| `totalBillableTokenCount` | string (int64) | Output only. Number of billable tokens in the tuning dataset. |
| `totalTuningCharacterCount` | string (int64) | Output only. Number of tuning characters in the tuning dataset. |
| `tuningDatasetExampleCount` | string (int64) | Output only. Number of examples in the tuning dataset. |
| `tuningStepCount` | string (int64) | Output only. Number of tuning steps for this Tuning Job. |
| `userDatasetExamples` | `array<GoogleCloudAiplatformV1beta1Content>` | Output only. Sample user messages in the training dataset uri. |
| `userInputTokenDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for the user input tokens. |
| `userMessagePerExampleDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for the messages per example. |
| `userOutputTokenDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for the user output tokens. |

### `GoogleCloudAiplatformV1beta1DatasetVersion` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryDatasetName` | string | Output only. Name of the associated BigQuery dataset. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this DatasetVersion was created. |
| `displayName` | string | The user-defined name of the DatasetVersion. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `metadata` | any | Required. Output only. Additional information about the DatasetVersion. |
| `modelReference` | string | Output only. Reference to the public base model last used by the dataset version. Only set for prompt dataset versions. |
| `name` | string | Output only. Identifier. The resource name of the DatasetVersion. Format: `projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{dataset_version}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this DatasetVersion was last updated. |

### `GoogleCloudAiplatformV1beta1DedicatedResources` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingMetricSpecs` | `array<GoogleCloudAiplatformV1beta1AutoscalingMetricSpec>` | Immutable. The metric specifications that overrides a resource utilization metric (CPU utilization, accelerator's duty cycle, and so on) target value (default to 60 if not set). At most one entry is allowed per metric. If machine_spec.accelerator_count is above 0, the autoscaling will be based on both CPU utilization and accelerator's duty cycle metrics and scale up when either metrics exceeds its target value while scale down if both metrics are under their target value. The default target value is 60 for both metrics. If machine_spec.accelerator_count is 0, the autoscaling will be based on CPU utilization metric only with default target value 60 if not explicitly set. For example, in the case of Online Prediction, if you want to override target CPU utilization to 80, you should set autoscaling_metric_specs.metric_name to `aiplatform.googleapis.com/prediction/online/cpu/utilization` and autoscaling_metric_specs.target to `80`. |
| `flexStart` | GoogleCloudAiplatformV1beta1FlexStart | Optional. Immutable. If set, use DWS resource to schedule the deployment workload. reference: (https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler) |
| `initialReplicaCount` | integer (int32) | Immutable. Number of initial replicas being deployed on when scaling the workload up from zero or when creating the workload in case min_replica_count = 0. When min_replica_count > 0 (meaning that the scale-to-zero feature is not enabled), initial_replica_count should not be set. When min_replica_count = 0 (meaning that the scale-to-zero feature is enabled), initial_replica_count should be larger than zero, but no greater than max_replica_count. |
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | Required. Immutable. The specification of a single machine being used. |
| `maxReplicaCount` | integer (int32) | Immutable. The maximum number of replicas that may be deployed on when the traffic against it increases. If the requested value is too large, the deployment will error, but if deployment succeeds then the ability to scale to that many replicas is guaranteed (barring service outages). If traffic increases beyond what its replicas at maximum may handle, a portion of the traffic will be dropped. If this value is not provided, will use min_replica_count as the default value. The value of this field impacts the charge against Agent Platform CPU and GPU quotas. Specifically, you will be charged for (max_replica_count \* number of cores in the selected machine type) and (max_replica_count \* number of GPUs per replica in the selected machine type). |
| `minReplicaCount` | integer (int32) | Required. Immutable. The minimum number of machine replicas that will be always deployed on. This value must be greater than or equal to 1. If traffic increases, it may dynamically be deployed onto more replicas, and as traffic decreases, some of these extra replicas may be freed. |
| `requiredReplicaCount` | integer (int32) | Optional. Number of required available replicas for the deployment to succeed. This field is only needed when partial deployment/mutation is desired. If set, the deploy/mutate operation will succeed once available_replica_count reaches required_replica_count, and the rest of the replicas will be retried. If not set, the default required_replica_count will be min_replica_count. |
| `scaleToZeroSpec` | GoogleCloudAiplatformV1beta1DedicatedResourcesScaleToZeroSpec | Optional. Specification for scale-to-zero feature. |
| `spot` | boolean | Optional. If true, schedule the deployment workload on spot VMs (https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms). |

### `GoogleCloudAiplatformV1beta1DedicatedResourcesScaleToZeroSpec` fields

| Field | Type | Description |
|---|---|---|
| `idleScaledownPeriod` | string (google-duration) | Optional. Duration of no traffic before scaling to zero. \[MinValue=300\] (5 minutes) \[MaxValue=28800\] (8 hours) |
| `minScaleupPeriod` | string (google-duration) | Optional. Minimum duration that a deployment will be scaled up before traffic is evaluated for potential scale-down. \[MinValue=300\] (5 minutes) \[MaxValue=28800\] (8 hours) |

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Featurestore delete Features values. |

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `selectEntity` | GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequestSelectEntity | Select feature values to be deleted by specifying entities. |
| `selectTimeRangeAndFeature` | GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequestSelectTimeRangeAndFeature | Select feature values to be deleted by specifying time range and features. |

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequestSelectEntity` fields

| Field | Type | Description |
|---|---|---|
| `entityIdSelector` | GoogleCloudAiplatformV1beta1EntityIdSelector | Required. Selectors choosing feature values of which entity id to be deleted from the EntityType. |

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequestSelectTimeRangeAndFeature` fields

| Field | Type | Description |
|---|---|---|
| `featureSelector` | GoogleCloudAiplatformV1beta1FeatureSelector | Required. Selectors choosing which feature values to be deleted from the EntityType. |
| `skipOnlineStorageDelete` | boolean | If set, data will not be deleted from online storage. When time range is older than the data in online storage, setting this to be true will make the deletion have no impact on online serving. |
| `timeRange` | GoogleTypeInterval | Required. Select feature generated within a half-inclusive time range. The time range is lower inclusive and upper exclusive. |

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `selectEntity` | GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponseSelectEntity | Response for request specifying the entities to delete |
| `selectTimeRangeAndFeature` | GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponseSelectTimeRangeAndFeature | Response for request specifying time range and feature |

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponseSelectEntity` fields

| Field | Type | Description |
|---|---|---|
| `offlineStorageDeletedEntityRowCount` | string (int64) | The count of deleted entity rows in the offline storage. Each row corresponds to the combination of an entity ID and a timestamp. One entity ID can have multiple rows in the offline storage. |
| `onlineStorageDeletedEntityCount` | string (int64) | The count of deleted entities in the online storage. Each entity ID corresponds to one entity. |

### `GoogleCloudAiplatformV1beta1DeleteFeatureValuesResponseSelectTimeRangeAndFeature` fields

| Field | Type | Description |
|---|---|---|
| `impactedFeatureCount` | string (int64) | The count of the features or columns impacted. This is the same as the feature count in the request. |
| `offlineStorageModifiedEntityRowCount` | string (int64) | The count of modified entity rows in the offline storage. Each row corresponds to the combination of an entity ID and a timestamp. One entity ID can have multiple rows in the offline storage. Within each row, only the features specified in the request are deleted. |
| `onlineStorageModifiedEntityCount` | string (int64) | The count of modified entities in the online storage. Each entity ID corresponds to one entity. Within each entity, only the features specified in the request are deleted. |

### `GoogleCloudAiplatformV1beta1DeleteFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The ID of the deleted file. |
| `type` | string | The object type. Always `file_deleted`. |

### `GoogleCloudAiplatformV1beta1DeleteMetadataStoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for deleting a MetadataStore. |

### `GoogleCloudAiplatformV1beta1DeleteOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Generic operation metadata. |

### `GoogleCloudAiplatformV1beta1DeleteOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1DeleteReasoningEngineRuntimeRevisionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1DeleteTaskArtifactRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | Optional. If set to true, and the file is not found, the request will succeed without error. |
| `path` | string | Required. Absolute path of the file to delete, e.g. "/workspace/userdata/input.csv". Must be under "/workspace/userdata/", at most 1024 characters, and not contain a ".." segment. |

### `GoogleCloudAiplatformV1beta1DeployIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | The unique index id specified by user |
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1DeployIndexRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndex` | GoogleCloudAiplatformV1beta1DeployedIndex | Required. The DeployedIndex to be created within the IndexEndpoint. |

### `GoogleCloudAiplatformV1beta1DeployIndexResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndex` | GoogleCloudAiplatformV1beta1DeployedIndex | The DeployedIndex that had been deployed in the IndexEndpoint. |

### `GoogleCloudAiplatformV1beta1DeployModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deploymentStage` | string enum | Output only. The deployment stage of the model. Values: `DEPLOYMENT_STAGE_UNSPECIFIED`, `STARTING_DEPLOYMENT`, `PREPARING_MODEL`, `CREATING_SERVING_CLUSTER`, `ADDING_NODES_TO_CLUSTER`, `GETTING_CONTAINER_IMAGE`, `STARTING_MODEL_SERVER`, `FINISHING_UP`, `DEPLOYMENT_TERMINATED`, `SUCCESSFULLY_DEPLOYED`, `FAILED_TO_DEPLOY`. |
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1DeployModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModel` | GoogleCloudAiplatformV1beta1DeployedModel | Required. The DeployedModel to be created within the Endpoint. Note that Endpoint.traffic_split must be updated for the DeployedModel to start receiving traffic, either as part of this call, or via EndpointService.UpdateEndpoint. |
| `trafficSplit` | `map<string, integer (int32)>` | A map from a DeployedModel's ID to the percentage of this Endpoint's traffic that should be forwarded to that DeployedModel. If this field is non-empty, then the Endpoint's traffic_split will be overwritten with it. To refer to the ID of the just being deployed Model, a "0" should be used, and the actual ID of the new DeployedModel will be filled in its place by this method. The traffic percentage values must add up to 100. If this field is empty, then the Endpoint's traffic_split is not updated. |

### `GoogleCloudAiplatformV1beta1DeployModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModel` | GoogleCloudAiplatformV1beta1DeployedModel | The DeployedModel that had been deployed in the Endpoint. |

### `GoogleCloudAiplatformV1beta1DeployPublisherModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `acceptEula` | boolean | Optional. Whether the user accepts the End User License Agreement (EULA) for the model. |
| `dedicatedResources` | GoogleCloudAiplatformV1beta1DedicatedResources | Optional. The dedicated resources to use for the endpoint. If not set, the default resources will be used. |
| `endpointDisplayName` | string | Optional. The user-specified display name of the endpoint. If not set, a default name will be used. |
| `huggingFaceAccessToken` | string | Optional. The Hugging Face read access token used to access the model artifacts of gated models. |
| `model` | string | Required. The model to deploy. Format: 1. `publishers/{publisher}/models/{publisher_model}@{version_id}`, or `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`. 2. Hugging Face model ID like `google/gemma-2-2b-it`. 3. Custom model Google Cloud Storage URI like `gs://bucket`. 4. Custom model zip file like `https://example.com/a.zip`. |
| `modelDisplayName` | string | Optional. The user-specified display name of the uploaded model. If not set, a default name will be used. |

### `GoogleCloudAiplatformV1beta1DeployRequest` fields

| Field | Type | Description |
|---|---|---|
| `customModel` | GoogleCloudAiplatformV1beta1DeployRequestCustomModel | The custom model to deploy from a Google Cloud Storage URI. |
| `deployConfig` | GoogleCloudAiplatformV1beta1DeployRequestDeployConfig | Optional. The deploy config to use for the deployment. If not specified, the default deploy config will be used. |
| `endpointConfig` | GoogleCloudAiplatformV1beta1DeployRequestEndpointConfig | Optional. The endpoint config to use for the deployment. If not specified, the default endpoint config will be used. |
| `huggingFaceModelId` | string | The Hugging Face model to deploy. Format: Hugging Face model ID like `google/gemma-2-2b-it`. |
| `modelConfig` | GoogleCloudAiplatformV1beta1DeployRequestModelConfig | Optional. The model config to use for the deployment. If not specified, the default model config will be used. |
| `publisherModelName` | string | The Model Garden model to deploy. Format: `publishers/{publisher}/models/{publisher_model}@{version_id}`, or `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`. |

### `GoogleCloudAiplatformV1beta1DeployRequestCustomModel` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Immutable. The Google Cloud Storage URI of the custom model, storing weights and config files (which can be used to infer the base model). |
| `modelId` | string | Optional. Deprecated. Use ModelConfig.model_user_id instead. |

### `GoogleCloudAiplatformV1beta1DeployRequestDeployConfig` fields

| Field | Type | Description |
|---|---|---|
| `dedicatedResources` | GoogleCloudAiplatformV1beta1DedicatedResources | Optional. The dedicated resources to use for the endpoint. If not set, the default resources will be used. |
| `fastTryoutEnabled` | boolean | Optional. If true, enable the QMT fast tryout feature for this model if possible. |
| `serviceAccount` | string | Optional. The service account that the container of the deployed model runs as. Specify the email address of the service account. If not specified, the container runs as a service account that has no access to the resource project. Users deploying the model must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `systemLabels` | `map<string, string>` | Optional. System labels for Model Garden deployments. These labels are managed by Google and for tracking purposes only. |

### `GoogleCloudAiplatformV1beta1DeployRequestEndpointConfig` fields

| Field | Type | Description |
|---|---|---|
| `dedicatedEndpointDisabled` | boolean | Optional. By default, if dedicated endpoint is enabled and private service connect config is not set, the endpoint will be exposed through a dedicated DNS \[Endpoint.dedicated_endpoint_dns\]. If private service connect config is set, the endpoint will be exposed through private service connect. Your request to the dedicated DNS will be isolated from other users' traffic and will have better performance and reliability. Note: Once you enabled dedicated endpoint, you won't be able to send request to the shared DNS {region}-aiplatform.googleapis.com. The limitations will be removed soon. If this field is set to true, the dedicated endpoint will be disabled and the deployed model will be exposed through the shared DNS {region}-aiplatform.googleapis.com. |
| `dedicatedEndpointEnabled` | boolean | Optional. Deprecated. Use dedicated_endpoint_disabled instead. If true, the endpoint will be exposed through a dedicated DNS \[Endpoint.dedicated_endpoint_dns\]. Your request to the dedicated DNS will be isolated from other users' traffic and will have better performance and reliability. Note: Once you enabled dedicated endpoint, you won't be able to send request to the shared DNS {region}-aiplatform.googleapis.com. The limitations will be removed soon. REST JSON field name: `dedicatedEndpointDisabled` (`dedicated_endpoint_disabled` in the description). |
| `endpointDisplayName` | string | Optional. The user-specified display name of the endpoint. If not set, a default name will be used. |
| `endpointUserId` | string | Optional. Immutable. The ID to use for endpoint, which will become the final component of the endpoint resource name. If not provided, Vertex AI will generate a value for this ID. If the first character is a letter, this value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The last character must be a letter or number. If the first character is a number, this value may be up to 9 characters, and valid characters are `[0-9]` with no leading zeros. When using HTTP/JSON, this field is populated based on a query string argument, such as `?endpoint_id=12345`. This is the fallback for fields that are not included in either the URI or the body. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Endpoints. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1beta1PrivateServiceConnectConfig | Optional. Configuration for private service connect. If set, the endpoint will be exposed through private service connect. |

### `GoogleCloudAiplatformV1beta1DeployRequestModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `acceptEula` | boolean | Optional. Whether the user accepts the End User License Agreement (EULA) for the model. |
| `containerSpec` | GoogleCloudAiplatformV1beta1ModelContainerSpec | Optional. The specification of the container that is to be used when deploying. If not set, the default container spec will be used. |
| `huggingFaceAccessToken` | string | Optional. The Hugging Face read access token used to access the model artifacts of gated models. |
| `huggingFaceCacheEnabled` | boolean | Optional. If true, the model will deploy with a cached version instead of directly downloading the model artifacts from Hugging Face. This is suitable for VPC-SC users with limited internet access. |
| `modelDisplayName` | string | Optional. The user-specified display name of the uploaded model. If not set, a default name will be used. |
| `modelUserId` | string | Optional. The ID to use for the uploaded Model, which will become the final component of the model resource name. When not provided, Vertex AI will generate a value for this ID. When Model Registry model is provided, this field will be ignored. This value may be up to 63 characters, and valid characters are `[a-z0-9_-]`. The first character cannot be a number or hyphen. |

### `GoogleCloudAiplatformV1beta1DeploySolverOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The generic operation information. |

### `GoogleCloudAiplatformV1beta1DeployedIndex` fields

| Field | Type | Description |
|---|---|---|
| `automaticResources` | GoogleCloudAiplatformV1beta1AutomaticResources | Optional. A description of resources that the DeployedIndex uses, which to large degree are decided by Vertex AI, and optionally allows only a modest additional configuration. If min_replica_count is not set, the default value is 2 (we don't provide SLA when min_replica_count=1). If max_replica_count is not set, the default value is min_replica_count. The max allowed replica count is 1000. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the DeployedIndex was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1beta1DedicatedResources | Optional. A description of resources that are dedicated to the DeployedIndex, and that need a higher degree of manual configuration. The field min_replica_count must be set to a value strictly greater than 0, or else validation will fail. We don't provide SLA when min_replica_count=1. If max_replica_count is not set, the default value is min_replica_count. The max allowed replica count is 1000. Available machine types for SMALL shard: e2-standard-2 and all machine types available for MEDIUM and LARGE shard. Available machine types for MEDIUM shard: e2-standard-16 and all machine types available for LARGE shard. Available machine types for LARGE shard: e2-highmem-16, n2d-standard-32. n1-standard-16 and n1-standard-32 are still available, but we recommend e2-standard-16 and e2-highmem-16 for cost efficiency. |
| `deployedIndexAuthConfig` | GoogleCloudAiplatformV1beta1DeployedIndexAuthConfig | Optional. If set, the authentication is enabled for the private endpoint. |
| `deploymentGroup` | string | Optional. The deployment group can be no longer than 64 characters (eg: 'test', 'prod'). If not set, we will use the 'default' deployment group. Creating `deployment_groups` with `reserved_ip_ranges` is a recommended practice when the peered network has multiple peering ranges. This creates your deployments from predictable IP spaces for easier traffic administration. Also, one deployment_group (except 'default') can only be used with the same reserved_ip_ranges which means if the deployment_group has been used with reserved_ip_ranges: \[a, b, c\], using it with \[a, b\] or \[d, e\] is disallowed. Note: we only support up to 5 deployment groups(not including 'default'). |
| `deploymentTier` | string enum | Optional. The deployment tier that the index is deployed to. DEPLOYMENT_TIER_UNSPECIFIED will use a system-chosen default tier. Values: `DEPLOYMENT_TIER_UNSPECIFIED`, `STORAGE`. |
| `displayName` | string | The display name of the DeployedIndex. If not provided upon creation, the Index's display_name is used. |
| `enableAccessLogging` | boolean | Optional. If true, private endpoint's access logs are sent to Cloud Logging. These logs are like standard server access logs, containing information like timestamp and latency for each MatchRequest. Note that logs may incur a cost, especially if the deployed index receives a high queries per second rate (QPS). Estimate your costs before enabling this option. |
| `enableDatapointUpsertLogging` | boolean | Optional. If true, logs to Cloud Logging errors relating to datapoint upserts. Under normal operation conditions, these log entries should be very rare. However, if incompatible datapoint updates are being uploaded to an index, a high volume of log entries may be generated in a short period of time. Note that logs may incur a cost, especially if the deployed index receives a high volume of datapoint upserts. Estimate your costs before enabling this option. |
| `id` | string | Required. The user specified ID of the DeployedIndex. The ID can be up to 128 characters long and must start with a letter and only contain letters, numbers, and underscores. The ID must be unique within the project it is created in. |
| `index` | string | Required. The name of the Index this is the deployment of. We may refer to this Index as the DeployedIndex's "original" Index. |
| `indexSyncTime` | string (google-datetime) | Output only. The DeployedIndex may depend on various data on its original Index. Additionally when certain changes to the original Index are being done (e.g. when what the Index contains is being changed) the DeployedIndex may be asynchronously updated in the background to reflect these changes. If this timestamp's value is at least the Index.update_time of the original Index, it means that this DeployedIndex and the original Index are in sync. If this timestamp is older, then to see which updates this DeployedIndex already contains (and which it does not), one must list the operations that are running on the original Index. Only the successfully completed Operations with update_time equal or before this sync time are contained in this DeployedIndex. |
| `privateEndpoints` | GoogleCloudAiplatformV1beta1IndexPrivateEndpoints | Output only. Provides paths for users to send requests directly to the deployed index services running on Cloud via private services access. This field is populated if network is configured. |
| `pscAutomationConfigs` | `array<GoogleCloudAiplatformV1beta1PSCAutomationConfig>` | Optional. If set for PSC deployed index, PSC connection will be automatically created after deployment is done and the endpoint information is populated in private_endpoints.psc_automated_endpoints. |
| `reservedIpRanges` | `array<string>` | Optional. A list of reserved ip ranges under the VPC network that can be used for this DeployedIndex. If set, we will deploy the index within the provided ip ranges. Otherwise, the index might be deployed to any ip ranges under the provided VPC network. The value should be the name of the address (https://cloud.google.com/compute/docs/reference/rest/v1/addresses) Example: \['vertex-ai-ip-range'\]. For more information about subnets and network IP ranges, please see https://cloud.google.com/vpc/docs/subnets#manually_created_subnet_ip_ranges. |

### `GoogleCloudAiplatformV1beta1DeployedIndexAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `authProvider` | GoogleCloudAiplatformV1beta1DeployedIndexAuthConfigAuthProvider | Defines the authentication provider that the DeployedIndex uses. |

### `GoogleCloudAiplatformV1beta1DeployedIndexAuthConfigAuthProvider` fields

| Field | Type | Description |
|---|---|---|
| `allowedIssuers` | `array<string>` | A list of allowed JWT issuers. Each entry must be a valid Google service account, in the following format: `service-account-name@project-id.iam.gserviceaccount.com` |
| `audiences` | `array<string>` | The list of JWT audiences (https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32#section-4.1.3). that are allowed to access. A JWT containing any of these audiences will be accepted. |

### `GoogleCloudAiplatformV1beta1DeployedIndexRef` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | Immutable. The ID of the DeployedIndex in the above IndexEndpoint. |
| `displayName` | string | Output only. The display name of the DeployedIndex. |
| `indexEndpoint` | string | Immutable. A resource name of the IndexEndpoint. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (heading suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated: `GoogleCloudAiplatformV1beta1DeployRequestCustomModel.modelId` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use ModelConfig.model_user_id instead."
- Deprecated: `GoogleCloudAiplatformV1beta1DeployRequestEndpointConfig.dedicatedEndpointEnabled` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use dedicated_endpoint_disabled instead." REST JSON field name: `dedicatedEndpointDisabled` (`dedicated_endpoint_disabled` in the description).
- Corrected from the Discovery document: the `parent` field of `GoogleCloudAiplatformV1beta1CreateModelMonitoringJobRequest` gives the format `projects/{project}/locations/{location}/modelMoniitors/{model_monitor}`, with the collection misspelled as `modelMoniitors`; the collection is `modelMonitors` (the path pattern of `parent` in `aiplatform.projects.locations.modelMonitors.modelMonitoringJobs.create` is `^projects/[^/]+/locations/[^/]+/modelMonitors/[^/]+$`). The description in the table is verbatim.
- Corrected from the Discovery document: the `evaluationFunction` description of `CustomCodeExecutionSpec` gives the example function line as "if instance'response' == instance'reference':", with the square brackets dropped. The v1beta1 proto (the `evaluation_function` comment of `CustomCodeExecutionSpec` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/evaluation_service.proto) writes it as `if instance['response']['text'] == instance['reference']['text']:`, which compares the `text` values of the converted input (`{'response': {'text': 'The answer is 4.'}, 'reference': {'text': '4'}}` in the same comment). The public googleapis protos have no v1 `CustomCodeExecutionSpec` (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1); the v1 Discovery description is the same text. The description in the table is verbatim.
- Corrected from the Discovery document: the `baseOutputDirectory` description of `CustomJobSpec` gives the environment variables as "AIP_MODEL_DIR = `/model/`", "AIP_CHECKPOINT_DIR = `/checkpoints/`" and "AIP_TENSORBOARD_LOG_DIR = `/logs/`" (and `//model/`, `//checkpoints/` and `//logs/` for a Trial), with the placeholders dropped. The proto comment (`CustomJobSpec.base_output_directory` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/custom_job.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/custom_job.proto) gives "AIP_MODEL_DIR = `<base_output_directory>/model/`", "AIP_CHECKPOINT_DIR = `<base_output_directory>/checkpoints/`" and "AIP_TENSORBOARD_LOG_DIR = `<base_output_directory>/logs/`" for a CustomJob, and `<base_output_directory>/<trial_id>/model/`, `<base_output_directory>/<trial_id>/checkpoints/` and `<base_output_directory>/<trial_id>/logs/` for a CustomJob backing a Trial of HyperparameterTuningJob. "a subdirectory of name id" in the same description is "a subdirectory of name `[id][google.cloud.aiplatform.v1.Trial.id]`" in the v1 proto (`v1beta1.Trial.id` in the v1beta1 proto), the ID of the Trial. The description in the table is verbatim.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
