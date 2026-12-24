---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 4/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GenaiVertexV1beta1VoiceReplicatedVoice`

- Input only. Parameters for replicated voice generation. Required on input when `type` is `"replicated"`. Not returned in responses.
- Version: v1beta1

### `GenaiVertexV1beta1WordInfo`

- Word-level ASR annotation for transcription output. Carries the word text, optional timing, and optional speaker attribution.
- Version: v1beta1

### `GenaiVideoContent`

- A video content block.
- Version: v1beta1

### `GenaiVideoContentMediaProcessing`

- Version: v1beta1

### `GenaiVideoContentStaticMediaProcessing`

- Version: v1beta1

### `GenaiVideoDelta`

- Version: v1beta1

### `GenaiVideoResponseFormat`

- Configuration for video output format.
- Version: v1beta1

### `GenaiWordInfo`

- Word-level ASR annotation for transcription output. Carries the word text, optional timing, and optional speaker attribution.
- Version: v1beta1

### `GoogleApiHttpBody`

- Message that represents an arbitrary HTTP body. It should only be used for payload formats that can't be represented as JSON, such as raw binary or an HTML page. This message can be used both in streaming and non-streaming API methods in the request as well as the response. It can be used as a top-level request field, which is convenient if one wants to extract parameters from either the URL or HTTP template into the request fields and also want access to the raw HTTP body. Example: message GetResourceRequest { // A unique request id. string request_id = 1; // The raw HTTP body is bound to this field. google.api.HttpBody http_body = 2; } service ResourceService { rpc GetResource(GetResourceRequest) returns (google.api.HttpBody); rpc UpdateResource(google.api.HttpBody) returns (google.protobuf.Empty); } Example with streaming methods: service CaldavService { rpc GetCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); rpc UpdateCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); } Use of this type only changes how the request and response bodies are handled, all other features will continue to work unchanged.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudAiplatformV1ActivateOnlineEvaluatorOperationMetadata`

- Metadata for the ActivateOnlineEvaluator operation.
- Version: v1

### `GoogleCloudAiplatformV1ActivateOnlineEvaluatorRequest`

- Request message for ActivateOnlineEvaluator.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1ActiveLearningConfig`

- Parameters that configure the active learning pipeline. Active learning will label the data incrementally by several iterations. For every iteration, it will select a batch of data based on the sampling strategy.
- Version: v1

### `GoogleCloudAiplatformV1AddContextArtifactsAndExecutionsRequest`

- Request message for MetadataService.AddContextArtifactsAndExecutions.
- Version: v1

### `GoogleCloudAiplatformV1AddContextArtifactsAndExecutionsResponse`

- Response message for MetadataService.AddContextArtifactsAndExecutions.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1AddContextChildrenRequest`

- Request message for MetadataService.AddContextChildren.
- Version: v1

### `GoogleCloudAiplatformV1AddContextChildrenResponse`

- Response message for MetadataService.AddContextChildren.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1AddExecutionEventsRequest`

- Request message for MetadataService.AddExecutionEvents.
- Version: v1

### `GoogleCloudAiplatformV1AddExecutionEventsResponse`

- Response message for MetadataService.AddExecutionEvents.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1AddTrialMeasurementRequest`

- Request message for VizierService.AddTrialMeasurement.
- Version: v1

### `GoogleCloudAiplatformV1Agent`

- A Vertex agent contains instructions and configurations for the LLM to execute a certain task.
- Version: v1

### `GoogleCloudAiplatformV1AgentAnomalyDetectionScope`

- Represents an Agent Anomaly Detection Scope.
- Version: v1

### `GoogleCloudAiplatformV1AgentConfig`

- Represents configuration for an Agent.
- Version: v1

### `GoogleCloudAiplatformV1AgentData`

- Represents data specific to multi-turn agent evaluations.
- Version: v1

### `GoogleCloudAiplatformV1AgentEvent`

- Represents a single event in the execution trace.
- Version: v1

### `GoogleCloudAiplatformV1AgentIdentity`

- Identity configuration for an agent.
- Version: v1

### `GoogleCloudAiplatformV1AgentMemoryConfig`

- Agent-level memory settings. These apply across every task the agent runs and every user of the agent: this is an agent-wide control, not a per-user one. To turn memory off for a single end user of a shared agent, the calling surface sets `TaskSpec.scope.memory_config.disable_memory` on that user's tasks.
- Version: v1

### `GoogleCloudAiplatformV1AgentModelConfig`

- Selects the model configuration for an agent. Starts with just the model id/alias; extensible with further model parameters without a breaking change.
- Version: v1

### `GoogleCloudAiplatformV1AgentResource`

- Defines the identity of an agent being monitored.
- Version: v1

### `GoogleCloudAiplatformV1AgentResponseCustomization`

- Customizes the agent's response to the end user when a `SemanticGovernancePolicy` is evaluated (for example, with a custom message shown on denial).
- Version: v1

### `GoogleCloudAiplatformV1AgentStatus`

- Operational state of the agent.
- Version: v1

### `GoogleCloudAiplatformV1AgentStatusSuspensionReason`

- Details about the active suspension. This message is only populated if the state is SUSPENDED.
- Version: v1

### `GoogleCloudAiplatformV1AgentTool`

- A tool provides a list of actions available to the Agent during the process of executing a task. Example JSON for an MCP server tool: { "type": "mcp_server", "name": "my-mcp-server", "url": "https://api.example.com/mcp", "headers": { "Authorization": "Bearer token123" } }
- Version: v1

### `GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponse`

- Contains aggregated AnalyzedSession statistics, grouped by MonitoredAgent.
- Version: v1

### `GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponseAgentAggregate`

- Contains aggregated statistics for one MonitoredAgent.
- Version: v1

### `GoogleCloudAiplatformV1AggregationOutput`

- The aggregation result for the entire dataset and all metrics.
- Version: v1

### `GoogleCloudAiplatformV1AggregationResult`

- The aggregation result for a single metric.
- Version: v1

### `GoogleCloudAiplatformV1AllowedTeammates`

- The set of identities an agent is allowed to contact outbound -- who the agent may talk to, not who may talk to the agent (that is IAM's job). The membership is stored on the agent, so the Agents API is authoritative for what this field reports.
- Version: v1

### `GoogleCloudAiplatformV1AnalyzedInvocation`

- Represents an analyzed invocation for a monitored agent's session.
- Version: v1

### `GoogleCloudAiplatformV1AnalyzedSession`

- Represents an analyzed session for a monitored agent.
- Version: v1

### `GoogleCloudAiplatformV1AnalyzedSessionSeveritySummary`

- Breaks down anomalies by severity.
- Version: v1

### `GoogleCloudAiplatformV1Annotation`

- Used to assign specific AnnotationSpec to a particular area of a DataItem or the whole part of the DataItem.
- Version: v1

### `GoogleCloudAiplatformV1AnnotationSpec`

- Identifies a concept with which DataItems may be annotated with.
- Version: v1

### `GoogleCloudAiplatformV1ApiAuth`

- The generic reusable api auth config. Deprecated. Please use AuthConfig (google/cloud/aiplatform/master/auth.proto) instead.
- Version: v1

### `GoogleCloudAiplatformV1ApiAuthApiKeyConfig`

- The API secret.
- Version: v1

### `GoogleCloudAiplatformV1AppendEventResponse`

- Response message for SessionService.AppendEvent.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1Artifact`

- Instance of a general artifact.
- Version: v1

### `GoogleCloudAiplatformV1AskContextsRequest`

- Agentic Retrieval Ask API for RAG. Request message for VertexRagService.AskContexts.
- Version: v1

### `GoogleCloudAiplatformV1AskContextsResponse`

- Response message for VertexRagService.AskContexts.
- Version: v1

### `GoogleCloudAiplatformV1Assessment`

- Contains the detailed assessment for an analyzed session.
- Version: v1

### `GoogleCloudAiplatformV1AssessmentDetectorFinding`

- The details of a detector's assessment within an analyzed session.
- Version: v1

### `GoogleCloudAiplatformV1AssignNotebookRuntimeOperationMetadata`

- Metadata information for NotebookService.AssignNotebookRuntime.
- Version: v1

### `GoogleCloudAiplatformV1AssignNotebookRuntimeRequest`

- Request message for NotebookService.AssignNotebookRuntime.
- Version: v1

### `GoogleCloudAiplatformV1AsyncQueryReasoningEngineRequest`

- Request message for ReasoningEngineExecutionService.AsyncQueryReasoningEngine.
- Version: v1

### `GoogleCloudAiplatformV1AsyncRetrieveContextsRequest`

- Request message for VertexRagService.AsyncRetrieveContexts.
- Version: v1

### `GoogleCloudAiplatformV1Attribution`

- Attribution that explains a particular prediction output.
- Version: v1

### `GoogleCloudAiplatformV1AudioMetadata`

- Metadata describes the input audio content. Set this in `Part.audio_metadata` or `FunctionResponsePart.audio_metadata` when `inline_data` or `file_data` contains audio to configure static audio preprocessing.
- Version: v1

### `GoogleCloudAiplatformV1AudioResponseFormat`

- Configuration for audio-specific output formatting.
- Version: v1

### `GoogleCloudAiplatformV1AudioTranscription`

- The transcription of an audio part. For multi-speaker audio, each speaker segment is a separate `Part` with its own `AudioTranscription` carrying the `speaker_label`.
- Version: v1

### `GoogleCloudAiplatformV1AudioTranscriptionConfig`

- Configuration for speech recognition (transcription).
- Version: v1

### `GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageAuto`

- Deprecated: Use top-level `language_codes` instead. Indicates the language of the audio should be automatically detected.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageHints`

- Deprecated: Use top-level `language_codes` instead. Provides hints to the model about possible languages present in the audio.
- Version: v1

### `GoogleCloudAiplatformV1AudioTranscriptionWordInfo`

- Information about a single recognized word.
- Version: v1

### `GoogleCloudAiplatformV1AugmentPromptRequest`

- Request message for AugmentPrompt.
- Version: v1

### `GoogleCloudAiplatformV1AugmentPromptRequestModel`

- Metadata of the backend deployed model.
- Version: v1

### `GoogleCloudAiplatformV1AugmentPromptResponse`

- Response message for AugmentPrompt.
- Version: v1

### `GoogleCloudAiplatformV1AuthConfig`

- Auth configuration to run the extension.
- Version: v1

### `GoogleCloudAiplatformV1AuthConfigApiKeyConfig`

- Config for authentication with API key.
- Version: v1

### `GoogleCloudAiplatformV1AuthConfigGoogleServiceAccountConfig`

- Config for Google Service Account Authentication.
- Version: v1

### `GoogleCloudAiplatformV1AuthConfigHttpBasicAuthConfig`

- Config for HTTP Basic Authentication.
- Version: v1

### `GoogleCloudAiplatformV1AuthConfigOauthConfig`

- Config for user oauth.
- Version: v1

### `GoogleCloudAiplatformV1AuthConfigOidcConfig`

- Config for user OIDC auth.
- Version: v1

### `GoogleCloudAiplatformV1AuthorizeSandboxEnvironmentAccessRequest`

- Request message for SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1AuthorizeSandboxEnvironmentAccessResponse`

- Response message for SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess. Intentionally empty: a successful response is the authorization result.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1AutomaticResources`

- A description of resources that to large degree are decided by Agent Platform, and require only a modest additional configuration. Each Model supporting these resources documents its specific guidelines.
- Version: v1

### `GoogleCloudAiplatformV1AutoraterConfig`

- The configs for autorater. This is applicable to both EvaluateInstances and EvaluateDataset.
- Version: v1

### `GoogleCloudAiplatformV1AutoscalingMetricSpec`

- The metric specification that defines the target resource utilization (CPU utilization, accelerator's duty cycle, and so on) for calculating the desired replica count.
- Version: v1

### `GoogleCloudAiplatformV1AvroSource`

- The storage details for Avro input content.
- Version: v1

### `GoogleCloudAiplatformV1BatchCancelPipelineJobsRequest`

- Request message for PipelineService.BatchCancelPipelineJobs.
- Version: v1

### `GoogleCloudAiplatformV1BatchCreateFeaturesOperationMetadata`

- Details of operations that perform batch create Features.
- Version: v1

### `GoogleCloudAiplatformV1BatchCreateFeaturesRequest`

- Request message for FeaturestoreService.BatchCreateFeatures. Request message for FeatureRegistryService.BatchCreateFeatures.
- Version: v1

### `GoogleCloudAiplatformV1BatchCreateFeaturesResponse`

- Response message for FeaturestoreService.BatchCreateFeatures.
- Version: v1

### `GoogleCloudAiplatformV1BatchCreateTensorboardRunsRequest`

- Request message for TensorboardService.BatchCreateTensorboardRuns.
- Version: v1

### `GoogleCloudAiplatformV1BatchCreateTensorboardRunsResponse`

- Response message for TensorboardService.BatchCreateTensorboardRuns.
- Version: v1

### `GoogleCloudAiplatformV1BatchCreateTensorboardTimeSeriesRequest`

- Request message for TensorboardService.BatchCreateTensorboardTimeSeries.
- Version: v1

### `GoogleCloudAiplatformV1BatchCreateTensorboardTimeSeriesResponse`

- Response message for TensorboardService.BatchCreateTensorboardTimeSeries.
- Version: v1

### `GoogleCloudAiplatformV1BatchDedicatedResources`

- A description of resources that are used for performing batch operations, are dedicated to a Model, and need manual configuration.
- Version: v1

### `GoogleCloudAiplatformV1BatchDeletePipelineJobsRequest`

- Request message for PipelineService.BatchDeletePipelineJobs.
- Version: v1

### `GoogleCloudAiplatformV1BatchEmbedContentsRequest`

- Request message for PredictionService.BatchEmbedContents.
- Version: v1

### `GoogleCloudAiplatformV1BatchEmbedContentsResponse`

- Response message for PredictionService.BatchEmbedContents.
- Version: v1

### `GoogleCloudAiplatformV1BatchEmbedContentsResponseEmbedding`

- A list of floats representing an embedding.
- Version: v1

### `GoogleCloudAiplatformV1BatchImportEvaluatedAnnotationsRequest`

- Request message for ModelService.BatchImportEvaluatedAnnotations
- Version: v1

### `GoogleCloudAiplatformV1BatchImportEvaluatedAnnotationsResponse`

- Response message for ModelService.BatchImportEvaluatedAnnotations
- Version: v1

### `GoogleCloudAiplatformV1BatchImportModelEvaluationSlicesRequest`

- Request message for ModelService.BatchImportModelEvaluationSlices
- Version: v1

### `GoogleCloudAiplatformV1BatchImportModelEvaluationSlicesResponse`

- Response message for ModelService.BatchImportModelEvaluationSlices
- Version: v1

### `GoogleCloudAiplatformV1BatchMigrateResourcesOperationMetadata`

- Runtime operation information for MigrationService.BatchMigrateResources.
- Version: v1

### `GoogleCloudAiplatformV1BatchMigrateResourcesOperationMetadataPartialResult`

- Represents a partial result in batch migration operation for one MigrateResourceRequest.
- Version: v1

### `GoogleCloudAiplatformV1BatchMigrateResourcesRequest`

- Request message for MigrationService.BatchMigrateResources.
- Version: v1

### `GoogleCloudAiplatformV1BatchMigrateResourcesResponse`

- Response message for MigrationService.BatchMigrateResources.
- Version: v1

### `GoogleCloudAiplatformV1BatchPredictionJob`

- A job that uses a Model to produce predictions on multiple input instances. If predictions for significant portion of the instances fail, the job may finish without attempting predictions for all remaining instances.
- Version: v1

### `GoogleCloudAiplatformV1BatchPredictionJobInputConfig`

- Configures the input to BatchPredictionJob. See Model.supported_input_storage_formats for Model's supported input formats, and how instances should be expressed via any of them.
- Version: v1

### `GoogleCloudAiplatformV1BatchPredictionJobInstanceConfig`

- Configuration defining how to transform batch prediction input instances to the instances that the Model accepts.
- Version: v1

### `GoogleCloudAiplatformV1BatchPredictionJobOutputConfig`

- Configures the output of BatchPredictionJob. See Model.supported_output_storage_formats for supported output formats, and how predictions are expressed via any of them.
- Version: v1

### `GoogleCloudAiplatformV1BatchPredictionJobOutputInfo`

- Further describes this job's output. Supplements output_config.
- Version: v1

### `GoogleCloudAiplatformV1BatchReadFeatureValuesOperationMetadata`

- Details of operations that batch reads Feature values.
- Version: v1

### `GoogleCloudAiplatformV1BatchReadFeatureValuesRequest`

- Request message for FeaturestoreService.BatchReadFeatureValues.
- Version: v1

### `GoogleCloudAiplatformV1BatchReadFeatureValuesRequestEntityTypeSpec`

- Selects Features of an EntityType to read values of and specifies read settings.
- Version: v1

### `GoogleCloudAiplatformV1BatchReadFeatureValuesRequestPassThroughField`

- Describe pass-through fields in read_instance source.
- Version: v1

### `GoogleCloudAiplatformV1BatchReadFeatureValuesResponse`

- Response message for FeaturestoreService.BatchReadFeatureValues.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1BatchReadTensorboardTimeSeriesDataResponse`

- Response message for TensorboardService.BatchReadTensorboardTimeSeriesData.
- Version: v1

### `GoogleCloudAiplatformV1BigQueryDestination`

- The BigQuery location for the output content.
- Version: v1

### `GoogleCloudAiplatformV1BigQueryRequestSet`

- The request set for the evaluation run.
- Version: v1

### `GoogleCloudAiplatformV1BigQueryRequestSetSamplingConfig`

- The sampling config.
- Version: v1

### `GoogleCloudAiplatformV1BigQuerySource`

- The BigQuery location for the input content.
- Version: v1

### `GoogleCloudAiplatformV1BleuInput`

- Input for bleu metric.
- Version: v1

### `GoogleCloudAiplatformV1BleuInstance`

- Spec for bleu instance.
- Version: v1

### `GoogleCloudAiplatformV1BleuMetricValue`

- Bleu metric value for an instance.
- Version: v1

### `GoogleCloudAiplatformV1BleuResults`

- Results for bleu metric.
- Version: v1

### `GoogleCloudAiplatformV1BleuSpec`

- Spec for bleu score metric - calculates the precision of n-grams in the prediction as compared to reference - returns a score ranging between 0 to 1.
- Version: v1

### `GoogleCloudAiplatformV1Blob`

- A content blob. A Blob contains data of a specific media type. It is used to represent images, audio, and video.
- Version: v1

### `GoogleCloudAiplatformV1BlurBaselineConfig`

- Config for blur baseline. When enabled, a linear path from the maximally blurred image to the input image is created. Using a blurred baseline instead of zero (black image) is motivated by the BlurIG approach explained here: https://arxiv.org/abs/2004.03383
- Version: v1

### `GoogleCloudAiplatformV1BoolArray`

- A list of boolean values.
- Version: v1

### `GoogleCloudAiplatformV1CacheConfig`

- Config of GenAI caching features. This is a singleton resource.
- Version: v1

### `GoogleCloudAiplatformV1CacheConfigRetentionConfig`

- Configures the retention behavior of GenAI implicit (automatic) context caching for this project.
- Version: v1

### `GoogleCloudAiplatformV1CachedContent`

- A resource used in LLM queries for users to explicitly specify what to cache and how to cache.
- Version: v1

### `GoogleCloudAiplatformV1CachedContentUsageMetadata`

- Metadata on the usage of the cached content.
- Version: v1

### `GoogleCloudAiplatformV1CancelAsyncQueryReasoningEngineRequest`

- Request message for ReasoningEngineExecutionService.CancelAsyncQueryReasoningEngine.
- Version: v1

### `GoogleCloudAiplatformV1CancelAsyncQueryReasoningEngineResponse`

- Response message for ReasoningEngineExecutionService.CancelAsyncQueryReasoningEngine.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelBatchPredictionJobRequest`

- Request message for JobService.CancelBatchPredictionJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelCustomJobRequest`

- Request message for JobService.CancelCustomJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelDataLabelingJobRequest`

- Request message for JobService.CancelDataLabelingJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelEvaluationRunRequest`

- Request message for EvaluationManagementService.CancelEvaluationRun.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelHyperparameterTuningJobRequest`

- Request message for JobService.CancelHyperparameterTuningJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelNasJobRequest`

- Request message for JobService.CancelNasJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelPipelineJobRequest`

- Request message for PipelineService.CancelPipelineJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelTrainingPipelineRequest`

- Request message for PipelineService.CancelTrainingPipeline.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CancelTuningJobRequest`

- Request message for GenAiTuningService.CancelTuningJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1Candidate`

- A response candidate generated from the model.
- Version: v1

### `GoogleCloudAiplatformV1CandidateResponse`

- Responses from model or agent.
- Version: v1

### `GoogleCloudAiplatformV1CandidateResult`

- Result for a single candidate.
- Version: v1

### `GoogleCloudAiplatformV1CheckTrialEarlyStoppingStateMetatdata`

- This message will be placed in the metadata field of a google.longrunning.Operation associated with a CheckTrialEarlyStoppingState request.
- Version: v1

### `GoogleCloudAiplatformV1CheckTrialEarlyStoppingStateRequest`

- Request message for VizierService.CheckTrialEarlyStoppingState.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CheckTrialEarlyStoppingStateResponse`

- Response message for VizierService.CheckTrialEarlyStoppingState.
- Version: v1

### `GoogleCloudAiplatformV1Checkpoint`

- Describes the machine learning model version checkpoint.
- Version: v1

### `GoogleCloudAiplatformV1Chunk`

- Container for bytes-encoded data such as video frame, audio sample, or a complete binary/text data.
- Version: v1

### `GoogleCloudAiplatformV1Citation`

- A citation for a piece of generatedcontent.
- Version: v1

### `GoogleCloudAiplatformV1CitationMetadata`

- A collection of citations that apply to a piece of generated content.
- Version: v1

### `GoogleCloudAiplatformV1Claim`

- Claim that is extracted from the input text and facts that support it.
- Version: v1

### `GoogleCloudAiplatformV1ClaudeFile`

- A file that can be referenced by ID from subsequent Claude model requests. The JSON representation of this message matches the Claude Files API File object field-for-field, so that code written against that API parses these responses unchanged.
- Version: v1

### `GoogleCloudAiplatformV1ClearTrainingDataRequest`

- Request message for AgentAnomalyDetectionService.ClearTrainingData.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1ClientConnectionConfig`

- Configurations (e.g. inference timeout) that are applied on your endpoints.
- Version: v1

### `GoogleCloudAiplatformV1CloudLoggingConfig`

- Specifies configuration for exporting evaluation results to Cloud Logging.
- Version: v1

### `GoogleCloudAiplatformV1CloudLoggingConfigTracingContext`

- Tracing context for Observability correlation.
- Version: v1

### `GoogleCloudAiplatformV1CodeExecutionResult`

- Result of executing the ExecutableCode. Generated only when the `CodeExecution` tool is used.
- Version: v1

### `GoogleCloudAiplatformV1CoherenceInput`

- Input for coherence metric.
- Version: v1

### `GoogleCloudAiplatformV1CoherenceInstance`

- Spec for coherence instance.
- Version: v1

### `GoogleCloudAiplatformV1CoherenceResult`

- Spec for coherence result.
- Version: v1

### `GoogleCloudAiplatformV1CoherenceSpec`

- Spec for coherence score metric.
- Version: v1

### `GoogleCloudAiplatformV1ColabImage`

- Colab image of the runtime.
- Version: v1

### `GoogleCloudAiplatformV1CometInput`

- Input for Comet metric.
- Version: v1

### `GoogleCloudAiplatformV1CometInstance`

- Spec for Comet instance - The fields used for evaluation are dependent on the comet version.
- Version: v1

### `GoogleCloudAiplatformV1CometResult`

- Spec for Comet result - calculates the comet score for the given instance using the version specified in the spec.
- Version: v1

### `GoogleCloudAiplatformV1CometSpec`

- Spec for Comet metric.
- Version: v1

### `GoogleCloudAiplatformV1CompactSessionRequest`

- Request message for SessionService.CompactSession.
- Version: v1

### `GoogleCloudAiplatformV1CompactionConfig`

- Configuration for session compaction. Compaction has two independent categories that may be enabled individually or together. When both are enabled they run as a stackable pipeline (deterministic event editing first, then summarization if the session is still above the target). At least one category must be enabled; a config with neither is rejected (enforced server-side). This message is standalone so it can be reused across surfaces (e.g. on the compact request today, and on session creation for a future reactive trigger).
- Version: v1

### `GoogleCloudAiplatformV1CompactionConfigEventEditingConfig`

- Configuration for event-history editing-based compaction. When set, the event history is rewritten in place using deterministic rules (e.g. truncating/masking oversized tool responses, stripping model thoughts).
- Version: v1

### `GoogleCloudAiplatformV1CompactionConfigLlmSummarizationConfig`

- Configuration for LLM summarization-based compaction. When set, the session context is summarized with an LLM once it exceeds the summarizer target threshold.
- Version: v1

### `GoogleCloudAiplatformV1CompleteTrialRequest`

- Request message for VizierService.CompleteTrial.
- Version: v1

### `GoogleCloudAiplatformV1CompletionStats`

- Success and error statistics of processing multiple entities (for example, DataItems or structured data rows) in batch.
- Version: v1

### `GoogleCloudAiplatformV1ComputationBasedMetricSpec`

- Specification for a computation based metric.
- Version: v1

### Shape of `GenaiVertexV1beta1VoiceReplicatedVoice`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "consentAudio": "GenaiVertexV1beta1AudioData",
  "sourceAudio": "GenaiVertexV1beta1AudioData"
}
```

### Example `GenaiVertexV1beta1VoiceReplicatedVoice` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "consentAudio": {},
  "sourceAudio": {}
}
```

## Options / Props

### `GenaiVertexV1beta1VoiceReplicatedVoice` fields

| Field | Type | Description |
|---|---|---|
| `consentAudio` | GenaiVertexV1beta1AudioData | Required. Audio recording of the same speaker reading the required consent phrase, confirming authorization to replicate the voice. |
| `sourceAudio` | GenaiVertexV1beta1AudioData | Required. The reference audio sample of the speaker's voice to replicate. Must be an unmodified recording of an adult human voice. |

### `GenaiVertexV1beta1WordInfo` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `speaker` | string | Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `startOffset` | string (google-duration) | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `text` | string | The transcribed word. |

### `GenaiVideoContent` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The video content. |
| `mimeTypeString` | string | Flexible MIME type string of the video, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `name` | string | A user-defined name for this content block. Can be referenced by the model in the final response. |
| `processingConfig` | GenaiVideoContentMediaProcessing | — |
| `processingType` | string enum | — Values: `PROCESSING_UNSPECIFIED`, `STATIC`, `AGENTIC`. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | The URI of the video. |

### `GenaiVideoContentMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `static` | GenaiVideoContentStaticMediaProcessing | — |

### `GenaiVideoContentStaticMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to extract from the video. Values: `CONTENT_LAYER_UNSPECIFIED`, `FRAMES`, `AUDIO`, `TRANSCRIPT`. |
| `endOffset` | string (google-duration) | Optional. Segment end time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be non-negative and greater than `start_offset` if `start_offset` is set. |
| `fps` | number (double) | Optional. Video frame-rate sampling density. |
| `startOffset` | string (google-duration) | Optional. Segment start time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |

### `GenaiVideoDelta` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_MP4`, `TYPE_MPEG`, `TYPE_MPG`, `TYPE_MOV`, `TYPE_AVI`, `TYPE_X_FLV`, `TYPE_WEBM`, `TYPE_WMV`, `TYPE_3GPP`, `TYPE_JPEG2000`. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | — |

### `GenaiVideoResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string enum | The aspect ratio for the video output. Values: `ASPECT_RATIO_UNSPECIFIED`, `ASPECT_RATIO_SIXTEEN_BY_NINE`, `ASPECT_RATIO_NINE_BY_SIXTEEN`. |
| `delivery` | string enum | The delivery mode for the video output. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `duration` | string (google-duration) | The duration for the video output. |
| `gcsUri` | string | The Cloud Storage URI to store the video output. Required for Vertex if delivery mode is URI. |
| `resolution` | string enum | The video output resolution. Defaults to 720p. Values: `RESOLUTION_UNSPECIFIED`, `RESOLUTION_THREE_SIXTY_P`, `RESOLUTION_SEVEN_TWENTY_P`, `RESOLUTION_TEN_EIGHTY_P`, `RESOLUTION_FOUR_K`. |

### `GenaiWordInfo` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `speaker` | string | Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig. |
| `startOffset` | string (google-duration) | Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word". |
| `text` | string | The transcribed word. |

### `GoogleApiHttpBody` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string | The HTTP Content-Type header value specifying the content type of the body. |
| `data` | string (byte) | The HTTP request/response body as raw binary. |
| `extensions` | `array<map<string, any>>` | Application specific response metadata. Must be set in the first response for streaming APIs. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleCloudAiplatformV1ActivateOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Common part of operation metadata. |

### `GoogleCloudAiplatformV1ActiveLearningConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxDataItemCount` | string (int64) | Max number of human labeled DataItems. |
| `maxDataItemPercentage` | integer (int32) | Max percent of total DataItems for human labeling. |
| `sampleConfig` | GoogleCloudAiplatformV1SampleConfig | Active learning data sampling config. For every active learning labeling iteration, it will select a batch of data based on the sampling strategy. |
| `trainingConfig` | GoogleCloudAiplatformV1TrainingConfig | CMLE training config. For every active learning labeling iteration, system will train a machine learning model on CMLE. The trained model will be used by data sampling algorithm to select DataItems. |

### `GoogleCloudAiplatformV1AddContextArtifactsAndExecutionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<string>` | The resource names of the Artifacts to attribute to the Context. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` |
| `executions` | `array<string>` | The resource names of the Executions to associate with the Context. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |

### `GoogleCloudAiplatformV1AddContextChildrenRequest` fields

| Field | Type | Description |
|---|---|---|
| `childContexts` | `array<string>` | The resource names of the child Contexts. |

### `GoogleCloudAiplatformV1AddExecutionEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1Event>` | The Events to create and add. |

### `GoogleCloudAiplatformV1AddTrialMeasurementRequest` fields

| Field | Type | Description |
|---|---|---|
| `measurement` | GoogleCloudAiplatformV1Measurement | Required. The measurement to be added to a Trial. |

### `GoogleCloudAiplatformV1Agent` fields

| Field | Type | Description |
|---|---|---|
| `agentIdentity` | GoogleCloudAiplatformV1AgentIdentity | Optional. Immutable. The identity configuration of the agent. Immutable: the agent's own identity determines the A2 (CoWorker) archetype and the minted SPIFFE, so it cannot change after creation (no A1<->A2 transition). |
| `aiApplication` | string | Output only. The resource name of the AI Application provisioned for this agent. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}`. |
| `allowedTeammates` | GoogleCloudAiplatformV1AllowedTeammates | Optional. The identities this agent is allowed to contact outbound (for example over Gmail or Chat). Stored on the agent and always returned by `GetAgent`; see the field comments on `AllowedTeammates`. |
| `base_agent` | string | Required. Immutable. The base agent for the agent. Supported values: \* `antigravity-preview-05-2026` Immutable: `UpdateAgent` rejects a change, including clearing it. The kind of agent this is gets derived from this field when the agent is created and is recorded then; nothing recomputes it afterwards, so a later change would leave the agent described as one kind and behaving as another. Create a new agent instead. |
| `base_environment` | any | Optional. The base environment configuration for the agent. Valid types: \* A string value for the environment ID, or `remote` for the default. \* A struct value for the `environment_config`. |
| `created` | string (google-datetime) | Output only. The time the agent was created. |
| `description` | string | Optional. The description of the agent. |
| `effectiveIdentity` | string | Output only. The resolved Agent Identity (SPIFFE principal) of the agent. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Immutable. Customer-managed encryption key spec for an Agent. If set, this agent's user data will be secured by this key; if not set, it is secured by a Google-managed key. Cannot be changed after the agent is created. |
| `id` | string | Immutable. The user-specified ID for the agent. This ID becomes the final component of the agent resource name. If not provided, Vertex AI will generate a value for this ID. The ID can be up to 63 characters and must match the regular expression `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |
| `memoryConfig` | GoogleCloudAiplatformV1AgentMemoryConfig | Optional. Memory settings for the agent. |
| `metadata` | `map<string, string>` | Optional. The metadata for the agent. |
| `modelConfig` | GoogleCloudAiplatformV1AgentModelConfig | Optional. Model configuration for the agent. When set, tasks running under this agent default to this model configuration if they do not specify their own. |
| `name` | string | Identifier. The resource name of the agent. Format: `projects/{project}/locations/{location}/agents/{agent}`. |
| `object` | string | Output only. The object type of the resource. For agents, the value is `agent`. |
| `observabilityConfig` | GoogleCloudAiplatformV1ObservabilityConfig | Optional. Observability settings for this agent's sessions. |
| `owner` | GoogleCloudAiplatformV1Principal | Optional. The human owner (principal) the agent acts on behalf of (A1 Personal). Mutable by design: ownership is meant to be reassignable (e.g. by an admin). On create an A1 (Personal) agent may omit it and the control plane defaults it to the caller; an A2 (CoWorker) agent must set it explicitly. `owner.id` must be an \*obfuscated\* Gaia id. A raw Gaia id is rejected with INVALID_ARGUMENT naming the rule -- both forms are strings of decimal digits, so the surface would otherwise have two indistinguishable spellings of one identity. Not yet: `UpdateAgent` currently rejects a change to this field. The control plane authorizes every agent method against the owner Gaia id it persists internally at create time, and the update path does not maintain that copy — so a field write here would move the reported owner without moving the one access control uses. The guard comes out once reassignment moves both, along with the Workspace identity provisioned under the owner. |
| `persona` | GoogleCloudAiplatformV1Persona | Optional. The persona (presentation) of the agent. Mutable: presentation only, not an archetype-derivation signal. |
| `status` | GoogleCloudAiplatformV1AgentStatus | Optional. The current operational state of the agent. |
| `system_instruction` | string | Optional. The instructions for the agent to follow. These instructions are passed to the LLM as a system instruction. |
| `tools` | `array<GoogleCloudAiplatformV1AgentTool>` | Optional. The tools available to the agent. |
| `updated` | string (google-datetime) | Output only. The time the agent was last updated. |

### `GoogleCloudAiplatformV1AgentAnomalyDetectionScope` fields

| Field | Type | Description |
|---|---|---|
| `autoEnroll` | boolean | Optional. When `true`, newly discovered agents that share log and observability buckets with this scope are automatically enrolled as `ACTIVE` MonitoredAgents, up to the project's monitored agent quota. When `false`, newly discovered agents are added as `DISABLED` MonitoredAgents, and you must enable them explicitly through MonitoredAgent operations. |
| `displayName` | string | Optional. User-provided display name of the AgentAnomalyDetectionScope. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Immutable. Specifies the customer-managed encryption key spec for a Scope. If set, this Scope and all sub-resources will be secured by this key. The key is immutable after the Scope is created and must be a multi-region (`us` or `eu`) key in the same region as the Scope. |
| `logBuckets` | `array<string>` | Required. Customer-owned Cloud Logging bucket resource names attached to this scope. Specify exactly one bucket, in the same project as this scope. Format: `projects/{project}/locations/{location}/buckets/{bucket}`. |
| `name` | string | Identifier. The resource name of the AgentAnomalyDetectionScope. Format: `projects/{project}/locations/{location}/agentAnomalyDetectionScopes/{agent_anomaly_detection_scope}` |
| `observabilityBuckets` | `array<string>` | Required. Customer-owned Cloud Observability datasets attached to this scope. Each value is the resource name of a dataset in an Observability bucket, such as the `Spans` dataset in the `_Trace` bucket. Specify exactly one dataset, in the same project as this scope. Format: `projects/{project}/locations/{location}/buckets/{bucket}/datasets/{dataset}`. |
| `state` | string enum | Output only. The lifecycle state of the scope. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `FAILED`, `UPDATING`. |

### `GoogleCloudAiplatformV1AgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Required. Unique identifier of the agent. This ID is used to refer to this agent, e.g., in AgentEvent.author, or in the `sub_agents` field. It must be unique within the `agents` map. |
| `agentType` | string | Optional. The type or class of the agent (e.g., "LlmAgent", "RouterAgent", "ToolUseAgent"). Useful for the autorater to understand the expected behavior of the agent. |
| `description` | string | Optional. A high-level description of the agent's role and responsibilities. Critical for evaluating if the agent is routing tasks correctly. |
| `instruction` | string | Optional. Provides instructions for the LLM model, guiding the agent's behavior. Can be static or dynamic. Dynamic instructions can contain placeholders like {variable_name} that will be resolved at runtime using the `AgentEvent.state_delta` field. |
| `subAgents` | `array<string>` | Optional. The list of valid agent IDs that this agent can delegate to. This defines the directed edges in the multi-agent system graph topology. |
| `tools` | `array<GoogleCloudAiplatformV1Tool>` | Optional. The list of tools available to this agent. |

### `GoogleCloudAiplatformV1AgentData` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `map<string, GoogleCloudAiplatformV1AgentConfig>` | Optional. A map containing the static configurations for each agent in the system. Key: agent_id (matches the `author` field in events). Value: The static configuration of the agent. |
| `turns` | `array<GoogleCloudAiplatformV1ConversationTurn>` | Optional. A chronological list of conversation turns. Each turn represents a logical execution cycle (e.g., User Input -> Agent Response). |

### `GoogleCloudAiplatformV1AgentEvent` fields

| Field | Type | Description |
|---|---|---|
| `activeTools` | `array<GoogleCloudAiplatformV1Tool>` | Optional. The list of tools that were active/available to the agent at the time of this event. This overrides the `AgentConfig.tools` if set. |
| `author` | string | Required. The ID of the agent or entity that generated this event. Use "user" to denote events generated by the end-user. |
| `content` | GoogleCloudAiplatformV1Content | Required. The content of the event (e.g., text response, tool call, tool response). |
| `eventTime` | string (google-datetime) | Optional. The timestamp when the event occurred. |
| `stateDelta` | `map<string, any>` | Optional. The change in the session state caused by this event. This is a key-value map of fields that were modified or added by the event. |

### `GoogleCloudAiplatformV1AgentIdentity` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. The email address representing the agent's principal identity. For Google Workspace agents, the email should be on a verified customer domain. |
| `gaiaId` | string | Output only. The agent's own obfuscated Gaia id. Set only for an A2 (CoWorker) agent, which is the only kind that has a first-class Gaia account of its own. An A1 (Personal) agent has no `AgentIdentity` at all: it acts on behalf of its owner, so the identity it runs as is `Agent.owner`, and there is no separate Gaia account to name. Populated asynchronously once the agent identity is provisioned, so it may be absent from the `CreateAgent` LRO response and present on `GetAgent`/`ListAgents`. |
| `tenant` | GoogleCloudAiplatformV1Tenant | Optional. The tenant / customer context under which this agent runs. For Google Workspace , this is the obfuscated Customer ID (e.g. "C0123abcd"). |

### `GoogleCloudAiplatformV1AgentMemoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableMemory` | boolean | Optional. If true, memory is disabled for the agent as a whole: across every task it runs, the agent neither reads existing memories into the prompt nor forms new ones. Memory is on by default, and this is the setting that wins. A task may turn memory off for itself alone with `TaskSpec.scope.memory_config.disable_memory`, but cannot turn it back on while this is true; the two are OR'ed. This level wins because it is the mutable one. Turning it on has to cover the tasks that already exist, whose stored specs still say whatever they were created with, so the agent's current value is re-applied every time a session opens, including on a resume. Memories already stored are retained and stay readable by the agent's users; this governs only whether the agent can access and modify them. |

### `GoogleCloudAiplatformV1AgentModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Optional. Publisher model resource name (an `aiplatform.googleapis.com/PublisherModel`) of the form "publishers/{publisher}/models/{model}", e.g. "publishers/anthropic/models/claude-opus-4-8" or "publishers/google/models/gemini-3-flash". Empty means the agent's default gemini model. |
| `temperature` | number (float) | Optional. Sampling temperature for the model's generation config (valid range (0.0, 2.0\]); a value outside that range leaves the backend default standing. |

### `GoogleCloudAiplatformV1AgentResource` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Required. The resource name or identifier of the agent to monitor. The format depends on `agent_type`: \* `REASONING_ENGINE`: `//aiplatform.googleapis.com/projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` \* `CLOUD_RUN_SERVICE`: the full resource name of the Cloud Run service, `//run.googleapis.com/projects/{project}/locations/{location}/services/{service}` \* `GKE_WORKLOAD`: the full resource name of the Google Kubernetes Engine cluster followed by the agent's OpenTelemetry `service.name`, `//container.googleapis.com/projects/{project}/locations/{location}/clusters/{cluster}/{service}`. For a zonal cluster, `zones/{zone}` replaces `locations/{location}`. Some names end in `k8s/namespaces/{namespace}/apps/deployments/{deployment}` instead of `{service}`. \* `GCE_INSTANCE`: the full resource name of the Compute Engine instance followed by the agent's OpenTelemetry `service.name`, `//compute.googleapis.com/projects/{project}/zones/{zone}/instances/{instance}/{service}`, where `{instance}` is the numeric instance ID. \* `AWS` and `AZURE`: an identifier built from the agent's OpenTelemetry resource attributes, usually `{platform}:{account}:{region}:{name}`. `{platform}` is the `cloud.platform` value. `{account}` is `cloud.account.id`, or the ID of the Google Cloud project that receives the telemetry if `cloud.account.id` isn't set. `{region}` is `cloud.region`. `{name}` is `faas.name`, or the Kubernetes cluster name followed by `/k8s/namespaces/{namespace}/apps/deployments/{deployment}` or `/{service}`. For example, `aws_lambda:123456789012:us-east-2:inventory-agent`. \* `AGENT_TYPE_OTHER`: a stable identifier for the agent, such as the full resource name of its runtime or its OpenTelemetry `service.name`. |
| `agentFramework` | string enum | Optional. The framework used to build the agent, orthogonal to the runtime `agent_type`. Values: `AGENT_FRAMEWORK_UNSPECIFIED`, `ADK`. |
| `agentType` | string enum | Required. The runtime type of the agent. Values: `AGENT_TYPE_UNSPECIFIED`, `REASONING_ENGINE`, `CLOUD_RUN_SERVICE`, `GKE_WORKLOAD`, `GCE_INSTANCE`, `AGENT_TYPE_OTHER`, `AWS`, `AZURE`. |
| `location` | string | Output only. The region of the agent resource: a Google Cloud location (for example, `us-central1`), or for an `AWS` or `AZURE` agent, the region in that cloud (for example, `us-east-2`). |

### `GoogleCloudAiplatformV1AgentResponseCustomization` fields

| Field | Type | Description |
|---|---|---|
| `denialMessage` | string | Optional. Custom message shown to the end user when the policy check results in a denial. Use this to explain the rationale to the user. Max 1000 characters. |

### `GoogleCloudAiplatformV1AgentStatus` fields

| Field | Type | Description |
|---|---|---|
| `deleteTime` | string (google-datetime) | Output only. The time at which the agent was soft-deleted. |
| `state` | string enum | Optional. The current state of the agent. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `SUSPENDED`, `ARCHIVED`, `DELETED`, `PROVISIONING`. |
| `suspensionReason` | GoogleCloudAiplatformV1AgentStatusSuspensionReason | Output only. Context about the current active suspension. |

### `GoogleCloudAiplatformV1AgentStatusSuspensionReason` fields

| Field | Type | Description |
|---|---|---|
| `reason` | string enum | Output only. The reason for the current suspension. Values: `REASON_UNSPECIFIED`, `ABUSE`, `ADMIN`, `USER_INITIATED`. |
| `suspensionTime` | string (google-datetime) | Output only. The time when the current suspension was applied. |

### `GoogleCloudAiplatformV1AgentTool` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `map<string, string>` | Optional. Not used; the tool is resolved from `name` via Agent Registry. |
| `name` | string | Optional. The tool's Google Cloud resource name, used to resolve the tool. Applicable when `type` is `mcp_server` or `endpoint` (a tool registered in Agent Registry), for example `projects/{project}/locations/{location}/.../mcpServers/{id}` or `projects/{project}/locations/{location}/.../endpoints/{id}`. |
| `type` | string | Required. The type of the tool. Supported types: \* `audio_generation` \* `endpoint` \* `google_search` \* `image_generation` \* `mcp_server` \* `speech_generation` \* `url_context` \* `video_generation` |
| `url` | string | Optional. The runtime reference is resolved from `name` via Agent Registry (`GetMcpServer` / `GetEndpoint`), so this is not required. |

### `GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentAggregates` | `array<GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponseAgentAggregate>` | Aggregated statistics — exactly one entry per unique MonitoredAgent matched by the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `summary` | GoogleCloudAiplatformV1ListAnalyzedSessionsResponseViewSummary | Overall summary across every MonitoredAgent included in the response. |

### `GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponseAgentAggregate` fields

| Field | Type | Description |
|---|---|---|
| `agentDisplayName` | string | Output only. The human-readable display name of the MonitoredAgent. |
| `agentResourceName` | string | The resource name or identifier of the agent. Matches `AgentResource.agent` on the corresponding `MonitoredAgent`, so the format depends on that agent's `AgentResource.agent_type`. For the format of each agent type, see AgentResource.agent. |
| `agentStatus` | string enum | Output only. The enablement state of the MonitoredAgent (for example, ACTIVE, DISABLED, or ENABLING). Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ACTIVE`, `ENABLING`, `DISABLED`. |
| `agentType` | string enum | Output only. The runtime the agent is hosted on (for example, `CLOUD_RUN_SERVICE`). `AGENT_TYPE_UNSPECIFIED` means the runtime is unknown to this service, which is distinct from `AGENT_TYPE_OTHER` (known, and not one of the other enumerated runtimes). Values: `AGENT_TYPE_UNSPECIFIED`, `REASONING_ENGINE`, `CLOUD_RUN_SERVICE`, `GKE_WORKLOAD`, `GCE_INSTANCE`, `AGENT_TYPE_OTHER`, `AWS`, `AZURE`. |
| `anomalousSessionsCount` | integer (int32) | The number of anomalous (SESSION_STATE_FLAGGED) sessions for this agent. |
| `latestSessionTime` | string (google-datetime) | The latest session update_time observed for this agent. |
| `location` | string | Output only. The region of the agent, in the same form as `AgentResource.location` (for example, `us-central1`). Empty when the agent is not enrolled or its location is unknown. |
| `monitoredAgent` | string | The MonitoredAgent resource name. Format: `projects/{project}/locations/{location}/monitoredAgents/{monitored_agent}` |
| `severities` | `map<string, GoogleCloudAiplatformV1AnalyzedSessionSeveritySummary>` | Map of severity level (string representation of Severity) to detector summaries aggregated across all sessions for this agent. The key is the string representation of Severity enum: "SEVERITY_UNSPECIFIED", "SEVERITY_CRITICAL", "SEVERITY_HIGH", "SEVERITY_MEDIUM", "SEVERITY_LOW". |
| `totalSessionsCount` | integer (int32) | The number of analyzed sessions for this agent matched by the request. |

### `GoogleCloudAiplatformV1AggregationOutput` fields

| Field | Type | Description |
|---|---|---|
| `aggregationResults` | `array<GoogleCloudAiplatformV1AggregationResult>` | One AggregationResult per metric. |
| `dataset` | GoogleCloudAiplatformV1EvaluationDataset | The dataset used for evaluation & aggregation. |

### `GoogleCloudAiplatformV1AggregationResult` fields

| Field | Type | Description |
|---|---|---|
| `aggregationMetric` | string enum | Aggregation metric. Values: `AGGREGATION_METRIC_UNSPECIFIED`, `AVERAGE`, `MODE`, `STANDARD_DEVIATION`, `VARIANCE`, `MINIMUM`, `MAXIMUM`, `MEDIAN`, `PERCENTILE_P90`, `PERCENTILE_P95`, `PERCENTILE_P99`. |
| `bleuMetricValue` | GoogleCloudAiplatformV1BleuMetricValue | Results for bleu metric. |
| `customCodeExecutionResult` | GoogleCloudAiplatformV1CustomCodeExecutionResult | Result for code execution metric. |
| `exactMatchMetricValue` | GoogleCloudAiplatformV1ExactMatchMetricValue | Results for exact match metric. |
| `pairwiseMetricResult` | GoogleCloudAiplatformV1PairwiseMetricResult | Result for pairwise metric. |
| `pointwiseMetricResult` | GoogleCloudAiplatformV1PointwiseMetricResult | Result for pointwise metric. |
| `rougeMetricValue` | GoogleCloudAiplatformV1RougeMetricValue | Results for rouge metric. |

### `GoogleCloudAiplatformV1AllowedTeammates` fields

| Field | Type | Description |
|---|---|---|
| `teammates` | `array<GoogleCloudAiplatformV1Teammate>` | Optional. The teammates the agent is permitted to contact. At most 500. OUTPUT: always returned. An empty list means the agent has no teammates, not that the field went unread. INPUT: the complete desired set, not a delta -- teammates absent from it are removed. The backing roster is updated asynchronously and best-effort after the write returns, so it may briefly lag what `GetAgent` reports. What the agent is actually able to reach follows the roster, not this field, until the two converge. |

### `GoogleCloudAiplatformV1AnalyzedInvocation` fields

| Field | Type | Description |
|---|---|---|
| `assessment` | GoogleCloudAiplatformV1Assessment | Output only. The assessment of the invocation. |
| `invocationId` | string | Output only. The invocation ID. |
| `invocationState` | string enum | Output only. The state of the invocation. Values: `INVOCATION_STATE_UNSPECIFIED`, `INVOCATION_STATE_ANOMALOUS`, `INVOCATION_STATE_NOT_ANOMALOUS`. |
| `name` | string | Identifier. The resource name of the AnalyzedInvocation. |

### `GoogleCloudAiplatformV1AnalyzedSession` fields

| Field | Type | Description |
|---|---|---|
| `agentDisplayName` | string | Output only. The human-readable display name of the MonitoredAgent that owns this session. May be empty when the session's agent is not enrolled as a MonitoredAgent; the `agent_resource_name` is always present and can be used as a fallback identifier. |
| `agentResourceName` | string | Output only. The resource name or identifier of the agent that ran this session. Matches `AgentResource.agent` on the corresponding `MonitoredAgent`, so the format depends on that agent's `AgentResource.agent_type`. For the format of each agent type, see AgentResource.agent. |
| `agentState` | string enum | Output only. The current enablement state of the MonitoredAgent that owns this session (for example, ACTIVE, DISABLED, or ENABLING). Defaults to ENABLEMENT_STATE_UNSPECIFIED when the agent is not enrolled or its state is unknown. Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ACTIVE`, `ENABLING`, `DISABLED`. |
| `agentType` | string enum | Output only. The runtime that the agent which ran this session is hosted on (for example, `CLOUD_RUN_SERVICE`). `AGENT_TYPE_UNSPECIFIED` means the runtime is unknown to this service -- the agent is not enrolled as a `MonitoredAgent`, or was enrolled before its runtime was recorded. That is distinct from `AGENT_TYPE_OTHER`, which means the runtime is known and is not one of the other enumerated runtimes. Values: `AGENT_TYPE_UNSPECIFIED`, `REASONING_ENGINE`, `CLOUD_RUN_SERVICE`, `GKE_WORKLOAD`, `GCE_INSTANCE`, `AGENT_TYPE_OTHER`, `AWS`, `AZURE`. |
| `assessment` | GoogleCloudAiplatformV1Assessment | Output only. Overall security assessment. Populated only in FULL view. |
| `createTime` | string (google-datetime) | Output only. The creation time of the session. |
| `latestAnalyzedTime` | string (google-datetime) | Output only. The latest analyzed time of the session. |
| `location` | string | Output only. The region of the agent that ran this session, in the same form as `AgentResource.location` (for example, `us-central1`). Empty when the agent is not enrolled or its location is unknown. |
| `name` | string | Identifier. The resource name of the AnalyzedSession. |
| `sessionId` | string | Output only. The session ID. |
| `sessionState` | string enum | Output only. The state of the session. Values: `SESSION_STATE_UNSPECIFIED`, `SESSION_STATE_UNANALYZED`, `SESSION_STATE_NOT_FLAGGED`, `SESSION_STATE_FLAGGED`, `SESSION_STATE_LLM_UNFLAGGED`. |
| `severities` | `map<string, GoogleCloudAiplatformV1AnalyzedSessionSeveritySummary>` | Output only. Map of the detectors that flagged this session, grouped by severity. The key is the string representation of `Severity`. Populated only for flagged sessions, in both views. In AgentAnomalyDetectionService.ListAnalyzedSessions responses, the map holds only the session's highest severity. |
| `userId` | string | Output only. The user ID. |

### `GoogleCloudAiplatformV1AnalyzedSessionSeveritySummary` fields

| Field | Type | Description |
|---|---|---|
| `detectorIds` | `array<string>` | The list of detectors summaries for this severity level. |
| `sessionsCount` | integer (int32) | Output only. The number of distinct sessions whose maximum severity equals `severity_level`. Each session is counted in exactly one bucket (its highest severity). Scope depends on where this appears: a global count on `AggregateAnalyzedSessionsResponse.summary`, per-agent on `agent_aggregates` entries, and page-scoped on `ListAnalyzedSessionsResponse`. |
| `severityLevel` | string enum | The severity level of the detector. Values: `SEVERITY_UNSPECIFIED`, `SEVERITY_LOW`, `SEVERITY_MEDIUM`, `SEVERITY_HIGH`, `SEVERITY_CRITICAL`. |

### `GoogleCloudAiplatformV1Annotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSource` | GoogleCloudAiplatformV1UserActionReference | Output only. The source of the Annotation. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Annotation was created. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Annotations. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Annotation(System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. Following system labels exist for each Annotation: \* "aiplatform.googleapis.com/annotation_set_name": optional, name of the UI's annotation set this Annotation belongs to. If not set, the Annotation is not visible in the UI. \* "aiplatform.googleapis.com/payload_schema": output only, its value is the payload_schema's title. |
| `name` | string | Output only. Resource name of the Annotation. |
| `payload` | any | Required. The schema of the payload can be found in payload_schema. |
| `payloadSchemaUri` | string | Required. Google Cloud Storage URI points to a YAML file describing payload. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). The schema files that can be used here are found in gs://google-cloud-aiplatform/schema/dataset/annotation/, note that the chosen schema must be consistent with the parent Dataset's metadata. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Annotation was last updated. |

### `GoogleCloudAiplatformV1AnnotationSpec` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this AnnotationSpec was created. |
| `displayName` | string | Required. The user-defined name of the AnnotationSpec. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `name` | string | Output only. Resource name of the AnnotationSpec. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when AnnotationSpec was last updated. |

### `GoogleCloudAiplatformV1ApiAuth` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudAiplatformV1ApiAuthApiKeyConfig | The API secret. |

### `GoogleCloudAiplatformV1ApiAuthApiKeyConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecretVersion` | string | Required. The SecretManager secret version resource name storing API key. e.g. projects/{project}/secrets/{secret}/versions/{version} |
| `apiKeyString` | string | The API key string. Either this or `api_key_secret_version` must be set. |

### `GoogleCloudAiplatformV1Artifact` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Artifact was created. |
| `description` | string | Description of the Artifact |
| `displayName` | string | User provided display name of the Artifact. May be up to 128 Unicode characters. |
| `etag` | string | An eTag used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Artifacts. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Artifact (System labels are excluded). |
| `metadata` | `map<string, any>` | Properties of the Artifact. Top level metadata keys' heading and trailing spaces will be trimmed. The size of this field should not exceed 200KB. |
| `name` | string | Output only. The resource name of the Artifact. |
| `schemaTitle` | string | The title of the schema describing the metadata. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `schemaVersion` | string | The version of the schema in schema_name to use. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `state` | string enum | The state of this Artifact. This is a property of the Artifact, and does not imply or capture any ongoing process. This property is managed by clients (such as Vertex AI Pipelines), and the system does not prescribe or check the validity of state transitions. Values: `STATE_UNSPECIFIED`, `PENDING`, `LIVE`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Artifact was last updated. |
| `uri` | string | The uniform resource identifier of the artifact file. May be empty if there is no actual artifact file. |

### `GoogleCloudAiplatformV1AskContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1RagQuery | Required. Single RAG retrieve query. |
| `tools` | `array<GoogleCloudAiplatformV1Tool>` | Optional. The tools to use for AskContexts. |

### `GoogleCloudAiplatformV1AskContextsResponse` fields

| Field | Type | Description |
|---|---|---|
| `contexts` | GoogleCloudAiplatformV1RagContexts | The contexts of the query. |
| `response` | string | The Retrieval Response. |

### `GoogleCloudAiplatformV1Assessment` fields

| Field | Type | Description |
|---|---|---|
| `detectorFindings` | `array<GoogleCloudAiplatformV1AssessmentDetectorFinding>` | The list of detector findings. |

### `GoogleCloudAiplatformV1AssessmentDetectorFinding` fields

| Field | Type | Description |
|---|---|---|
| `detectorId` | string | The detector ID. |
| `displayName` | string | The detector display name. |
| `explanation` | string | The explanation of the finding. |
| `probability` | number (double) | The probability that this finding is an anomaly, in the range \[0.0, 1.0\]. |
| `recommendations` | `array<string>` | The list of recommendations for this detector finding. |
| `severity` | string enum | The severity of the finding. Values: `SEVERITY_UNSPECIFIED`, `SEVERITY_LOW`, `SEVERITY_MEDIUM`, `SEVERITY_HIGH`, `SEVERITY_CRITICAL`. |

### `GoogleCloudAiplatformV1AssignNotebookRuntimeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |
| `progressMessage` | string | A human-readable message that shows the intermediate progress details of NotebookRuntime. |

### `GoogleCloudAiplatformV1AssignNotebookRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `notebookRuntime` | GoogleCloudAiplatformV1NotebookRuntime | Required. Provide runtime specific information (e.g. runtime owner, notebook id) used for NotebookRuntime assignment. |
| `notebookRuntimeId` | string | Optional. User specified ID for the notebook runtime. |
| `notebookRuntimeTemplate` | string | Required. The resource name of the NotebookRuntimeTemplate based on which a NotebookRuntime will be assigned (reuse or create a new one). |

### `GoogleCloudAiplatformV1AsyncQueryReasoningEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputGcsUri` | string | Optional. Input Cloud Storage URI for the Async query. If you are not bringing your own container (BYOC), the content of the file should be a JSON object with an `input` field matching the `input` field of `QueryReasoningEngineRequest` (e.g. `{ "input": { "user_id": "hello", "message":"$QUERY"} }`). For BYOC, the content of the file depends on the the agent application. |
| `outputGcsUri` | string | Optional. Output Cloud Storage URI for the Async query. This contains the final response of the query. |

### `GoogleCloudAiplatformV1AsyncRetrieveContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1RagQuery | Required. Single RAG retrieve query. |
| `tools` | `array<GoogleCloudAiplatformV1Tool>` | Optional. The tools to use for AskContexts. |

### `GoogleCloudAiplatformV1Attribution` fields

| Field | Type | Description |
|---|---|---|
| `approximationError` | number (double) | Output only. Error of feature_attributions caused by approximation used in the explanation method. Lower value means more precise attributions. \* For Sampled Shapley attribution, increasing path_count might reduce the error. \* For Integrated Gradients attribution, increasing step_count might reduce the error. \* For XRAI attribution, increasing step_count might reduce the error. See this introduction for more information. |
| `baselineOutputValue` | number (double) | Output only. Model predicted output if the input instance is constructed from the baselines of all the features defined in ExplanationMetadata.inputs. The field name of the output is determined by the key in ExplanationMetadata.outputs. If the Model's predicted output has multiple dimensions (rank > 1), this is the value in the output located by output_index. If there are multiple baselines, their output values are averaged. |
| `featureAttributions` | any | Output only. Attributions of each explained feature. Features are extracted from the prediction instances according to explanation metadata for inputs. The value is a struct, whose keys are the name of the feature. The values are how much the feature in the instance contributed to the predicted result. The format of the value is determined by the feature's input format: \* If the feature is a scalar value, the attribution value is a floating number. \* If the feature is an array of scalar values, the attribution value is an array. \* If the feature is a struct, the attribution value is a struct. The keys in the attribution value struct are the same as the keys in the feature struct. The formats of the values in the attribution struct are determined by the formats of the values in the feature struct. The ExplanationMetadata.feature_attributions_schema_uri field, pointed to by the ExplanationSpec field of the Endpoint.deployed_models object, points to the schema file that describes the features and their attribution values (if it is populated). |
| `instanceOutputValue` | number (double) | Output only. Model predicted output on the corresponding explanation instance. The field name of the output is determined by the key in ExplanationMetadata.outputs. If the Model predicted output has multiple dimensions, this is the value in the output located by output_index. |
| `outputDisplayName` | string | Output only. The display name of the output identified by output_index. For example, the predicted class name by a multi-classification Model. This field is only populated iff the Model predicts display names as a separate field along with the explained output. The predicted display name must has the same shape of the explained output, and can be located using output_index. |
| `outputIndex` | `array<integer (int32)>` | Output only. The index that locates the explained prediction output. If the prediction output is a scalar value, output_index is not populated. If the prediction output has multiple dimensions, the length of the output_index list is the same as the number of dimensions of the output. The i-th element in output_index is the element index of the i-th dimension of the output vector. Indices start from 0. |
| `outputName` | string | Output only. Name of the explain output. Specified as the key in ExplanationMetadata.outputs. |

### `GoogleCloudAiplatformV1AudioMetadata` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `startOffset` | string (google-duration) | Optional. The start offset of the audio, relative to the start of the audio stream. |

### `GoogleCloudAiplatformV1AudioResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `bitRate` | integer (int32) | Optional. Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `delivery` | string enum | Optional. Delivery mode for the generated content. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `mimeType` | string enum | Optional. The MIME type of the audio output. Values: `MIME_TYPE_UNSPECIFIED`, `AUDIO_MP3`, `AUDIO_OGG_OPUS`, `AUDIO_L16`, `AUDIO_WAV`, `AUDIO_ALAW`, `AUDIO_MULAW`. |
| `sampleRate` | integer (int32) | Optional. Sample rate for the generated audio in Hertz. |

### `GoogleCloudAiplatformV1AudioTranscription` fields

| Field | Type | Description |
|---|---|---|
| `speakerLabel` | string | Optional. A label identifying the speaker of this audio segment (e.g. `spk_1`, `spk_2`). Present when `diarization` is set. |
| `text` | string | Required. The transcription text of this audio segment. |
| `words` | `array<GoogleCloudAiplatformV1AudioTranscriptionWordInfo>` | Optional. Detailed word-level transcriptions and timing details. Present when `word_timestamp` is set. |

### `GoogleCloudAiplatformV1AudioTranscriptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `adaptationPhrases` | `array<string>` | Optional. Deprecated: Use `custom_vocabulary` instead. A list of phrases to bias the speech recognition model towards. REST JSON field name of the replacement (a separate field with its own type; see its row): `customVocabulary` (`custom_vocabulary` in the description). |
| `customVocabulary` | `array<string>` | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms. |
| `diarization` | boolean | Optional. Configures speaker diarization. |
| `languageAuto` | GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageAuto | Optional. Deprecated: Use top-level `language_codes` instead. The model will detect the language automatically. REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description). |
| `languageCodes` | `array<string>` | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `languageHints` | GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageHints | Optional. Deprecated: Use top-level `language_codes` instead. Specifies one or more languages in the audio. REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description). |
| `mode` | string enum | Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. Values: `MODE_UNSPECIFIED`, `VERBATIM`, `SMART`. |
| `sourceText` | string | Optional. The source text to be edited or rewritten via voice instructions. When provided in `SMART` mode, the model evaluates the audio input against this text and emits the complete replacement text in the candidate response rather than appending to it. |
| `wordTimestamp` | boolean | Optional. Configures word-level timestamp generation. |

### `GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageHints` fields

| Field | Type | Description |
|---|---|---|
| `languageCodes` | `array<string>` | Required. Deprecated: Use top-level `language_codes` instead. BCP-47 language codes. At least one must be specified. |

### `GoogleCloudAiplatformV1AudioTranscriptionWordInfo` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | Optional. End offset in time of the word relative to the start of the audio. |
| `startOffset` | string (google-duration) | Optional. Start offset in time of the word relative to the start of the audio. |
| `word` | string | Required. Transcript of the word. |

### `GoogleCloudAiplatformV1AugmentPromptRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1Content>` | Optional. Input content to augment, only text format is supported for now. |
| `model` | GoogleCloudAiplatformV1AugmentPromptRequestModel | Optional. Metadata of the backend deployed model. |
| `vertexRagStore` | GoogleCloudAiplatformV1VertexRagStore | Optional. Retrieves contexts from the Vertex RagStore. |

### `GoogleCloudAiplatformV1AugmentPromptRequestModel` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Optional. The model that the user will send the augmented prompt for content generation. |
| `modelVersion` | string | Optional. The model version of the backend deployed model. |

### `GoogleCloudAiplatformV1AugmentPromptResponse` fields

| Field | Type | Description |
|---|---|---|
| `augmentedPrompt` | `array<GoogleCloudAiplatformV1Content>` | Augmented prompt, only text format is supported for now. |
| `facts` | `array<GoogleCloudAiplatformV1Fact>` | Retrieved facts from RAG data sources. |

### `GoogleCloudAiplatformV1AuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudAiplatformV1AuthConfigApiKeyConfig | Config for API key auth. |
| `authType` | string enum | Type of auth scheme. Values: `AUTH_TYPE_UNSPECIFIED`, `NO_AUTH`, `API_KEY_AUTH`, `HTTP_BASIC_AUTH`, `GOOGLE_SERVICE_ACCOUNT_AUTH`, `OAUTH`, `OIDC_AUTH`. |
| `googleServiceAccountConfig` | GoogleCloudAiplatformV1AuthConfigGoogleServiceAccountConfig | Config for Google Service Account auth. |
| `httpBasicAuthConfig` | GoogleCloudAiplatformV1AuthConfigHttpBasicAuthConfig | Config for HTTP Basic auth. |
| `oauthConfig` | GoogleCloudAiplatformV1AuthConfigOauthConfig | Config for user oauth. |
| `oidcConfig` | GoogleCloudAiplatformV1AuthConfigOidcConfig | Config for user OIDC auth. |

### `GoogleCloudAiplatformV1AuthConfigApiKeyConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecret` | string | Optional. The name of the SecretManager secret version resource storing the API key. Format: `projects/{project}/secrets/{secrete}/versions/{version}` - If both `api_key_secret` and `api_key_string` are specified, this field takes precedence over `api_key_string`. - If specified, the `secretmanager.versions.access` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified resource. |
| `apiKeyString` | string | Optional. The API key to be used in the request directly. |
| `httpElementLocation` | string enum | Optional. The location of the API key. Values: `HTTP_IN_UNSPECIFIED`, `HTTP_IN_QUERY`, `HTTP_IN_HEADER`, `HTTP_IN_PATH`, `HTTP_IN_BODY`, `HTTP_IN_COOKIE`. |
| `name` | string | Optional. The parameter name of the API key. E.g. If the API request is "https://example.com/act?api_key=", "api_key" would be the parameter name. |

### `GoogleCloudAiplatformV1AuthConfigGoogleServiceAccountConfig` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | string | Optional. The service account that the extension execution service runs as. - If the service account is specified, the `iam.serviceAccounts.getAccessToken` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified service account. - If not specified, the Vertex AI Extension Service Agent will be used to execute the Extension. |

### `GoogleCloudAiplatformV1AuthConfigHttpBasicAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `credentialSecret` | string | Required. The name of the SecretManager secret version resource storing the base64 encoded credentials. Format: `projects/{project}/secrets/{secrete}/versions/{version}` - If specified, the `secretmanager.versions.access` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified resource. |

### `GoogleCloudAiplatformV1AuthConfigOauthConfig` fields

| Field | Type | Description |
|---|---|---|
| `accessToken` | string | Access token for extension endpoint. Only used to propagate token from \[\[ExecuteExtensionRequest.runtime_auth_config\]\] at request time. |
| `serviceAccount` | string | The service account used to generate access tokens for executing the Extension. - If the service account is specified, the `iam.serviceAccounts.getAccessToken` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the provided service account. |

### `GoogleCloudAiplatformV1AuthConfigOidcConfig` fields

| Field | Type | Description |
|---|---|---|
| `idToken` | string | OpenID Connect formatted ID token for extension endpoint. Only used to propagate token from \[\[ExecuteExtensionRequest.runtime_auth_config\]\] at request time. |
| `serviceAccount` | string | The service account used to generate an OpenID Connect (OIDC)-compatible JWT token signed by the Google OIDC Provider (accounts.google.com) for extension endpoint (https://cloud.google.com/iam/docs/create-short-lived-credentials-direct#sa-credentials-oidc). - The audience for the token will be set to the URL in the server url defined in the OpenApi spec. - If the service account is provided, the service account should grant `iam.serviceAccounts.getOpenIdToken` permission to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents). |

### `GoogleCloudAiplatformV1AutomaticResources` fields

| Field | Type | Description |
|---|---|---|
| `maxReplicaCount` | integer (int32) | Immutable. The maximum number of replicas that may be deployed on when the traffic against it increases. If the requested value is too large, the deployment will error, but if deployment succeeds then the ability to scale to that many replicas is guaranteed (barring service outages). If traffic increases beyond what its replicas at maximum may handle, a portion of the traffic will be dropped. If this value is not provided, a no upper bound for scaling under heavy traffic will be assume, though Agent Platform may be unable to scale beyond certain replica number. |
| `minReplicaCount` | integer (int32) | Immutable. The minimum number of replicas that will be always deployed on. If traffic against it increases, it may dynamically be deployed onto more replicas up to max_replica_count, and as traffic decreases, some of these extra replicas may be freed. If the requested value is too large, the deployment will error. |

### `GoogleCloudAiplatformV1AutoraterConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoraterModel` | string | Optional. The fully qualified name of the publisher model or tuned autorater endpoint to use. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Tuned model endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `flipEnabled` | boolean | Optional. Default is true. Whether to flip the candidate and baseline responses. This is only applicable to the pairwise metric. If enabled, also provide PairwiseMetricSpec.candidate_response_field_name and PairwiseMetricSpec.baseline_response_field_name. When rendering PairwiseMetricSpec.metric_prompt_template, the candidate and baseline fields will be flipped for half of the samples to reduce bias. |
| `generationConfig` | GoogleCloudAiplatformV1GenerationConfig | Optional. Configuration options for model generation and outputs. |
| `samplingCount` | integer (int32) | Optional. Number of samples for each instance in the dataset. If not specified, the default is 4. Minimum value is 1, maximum value is 32. |

### `GoogleCloudAiplatformV1AutoscalingMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricName` | string | Required. The resource metric name. Supported metrics: \* For Online Prediction: \* `aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle` \* `aiplatform.googleapis.com/prediction/online/cpu/utilization` \* `aiplatform.googleapis.com/prediction/online/request_count` \* `pubsub.googleapis.com/subscription/num_undelivered_messages` \* `prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util` \* `prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc` \* `prometheus.googleapis.com/vertex_vllm_num_requests_waiting` |
| `target` | integer (int32) | The target resource utilization in percentage (1% - 100%) for the given metric; once the real usage deviates from the target by a certain percentage, the machine replicas change. The default value is 60 (representing 60%) if not provided. |

### `GoogleCloudAiplatformV1AvroSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudAiplatformV1GcsSource | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1BatchCancelPipelineJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. The names of the PipelineJobs to cancel. A maximum of 32 PipelineJobs can be cancelled in a batch. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}` |

### `GoogleCloudAiplatformV1BatchCreateFeaturesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Feature. |

### `GoogleCloudAiplatformV1BatchCreateFeaturesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1CreateFeatureRequest>` | Required. The request message specifying the Features to create. All Features must be created under the same parent EntityType / FeatureGroup. The `parent` field in each child request message can be omitted. If `parent` is set in a child request, then the value must match the `parent` value in this request message. |

### `GoogleCloudAiplatformV1BatchCreateFeaturesResponse` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudAiplatformV1Feature>` | The Features created. |

### `GoogleCloudAiplatformV1BatchCreateTensorboardRunsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1CreateTensorboardRunRequest>` | Required. The request message specifying the TensorboardRuns to create. A maximum of 1000 TensorboardRuns can be created in a batch. |

### `GoogleCloudAiplatformV1BatchCreateTensorboardRunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `tensorboardRuns` | `array<GoogleCloudAiplatformV1TensorboardRun>` | The created TensorboardRuns. |

### `GoogleCloudAiplatformV1BatchCreateTensorboardTimeSeriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1CreateTensorboardTimeSeriesRequest>` | Required. The request message specifying the TensorboardTimeSeries to create. A maximum of 1000 TensorboardTimeSeries can be created in a batch. |

### `GoogleCloudAiplatformV1BatchCreateTensorboardTimeSeriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `tensorboardTimeSeries` | `array<GoogleCloudAiplatformV1TensorboardTimeSeries>` | The created TensorboardTimeSeries. |

### `GoogleCloudAiplatformV1BatchDedicatedResources` fields

| Field | Type | Description |
|---|---|---|
| `machineSpec` | GoogleCloudAiplatformV1MachineSpec | Required. Immutable. The specification of a single machine. |
| `maxReplicaCount` | integer (int32) | Immutable. The maximum number of machine replicas the batch operation may be scaled to. The default value is 10. |
| `startingReplicaCount` | integer (int32) | Immutable. The number of machine replicas used at the start of the batch operation. If not set, Agent Platform decides starting number, not greater than max_replica_count |

### `GoogleCloudAiplatformV1BatchDeletePipelineJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. The names of the PipelineJobs to delete. A maximum of 32 PipelineJobs can be deleted in a batch. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}` |

### `GoogleCloudAiplatformV1BatchEmbedContentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1EmbedContentRequest>` | Required. Embed requests for the batch. The model in each of these requests must either be empty or match the model specified in `BatchEmbedContentsRequest.model`. All the requests in a batch must have the same output dimensionality and auto truncation parameters. |

### `GoogleCloudAiplatformV1BatchEmbedContentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `embeddings` | `array<GoogleCloudAiplatformV1BatchEmbedContentsResponseEmbedding>` | The embeddings for each request, in the same order as provided in the batch request. |
| `usageMetadata` | GoogleCloudAiplatformV1UsageMetadata | Usage metadata about the response(s). |

### `GoogleCloudAiplatformV1BatchEmbedContentsResponseEmbedding` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (float)>` | Embedding vector values. |

### `GoogleCloudAiplatformV1BatchImportEvaluatedAnnotationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedAnnotations` | `array<GoogleCloudAiplatformV1EvaluatedAnnotation>` | Required. Evaluated annotations resource to be imported. |

### `GoogleCloudAiplatformV1BatchImportEvaluatedAnnotationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `importedEvaluatedAnnotationsCount` | integer (int32) | Output only. Number of EvaluatedAnnotations imported. |

### `GoogleCloudAiplatformV1BatchImportModelEvaluationSlicesRequest` fields

| Field | Type | Description |
|---|---|---|
| `modelEvaluationSlices` | `array<GoogleCloudAiplatformV1ModelEvaluationSlice>` | Required. Model evaluation slice resource to be imported. |

### `GoogleCloudAiplatformV1BatchImportModelEvaluationSlicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `importedModelEvaluationSlices` | `array<string>` | Output only. List of imported ModelEvaluationSlice.name. |

### `GoogleCloudAiplatformV1BatchMigrateResourcesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The common part of the operation metadata. |
| `partialResults` | `array<GoogleCloudAiplatformV1BatchMigrateResourcesOperationMetadataPartialResult>` | Partial results that reflect the latest migration operation progress. |

### `GoogleCloudAiplatformV1BatchMigrateResourcesOperationMetadataPartialResult` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Migrated dataset resource name. |
| `error` | GoogleRpcStatus | The error result of the migration request in case of failure. |
| `model` | string | Migrated model resource name. |
| `request` | GoogleCloudAiplatformV1MigrateResourceRequest | It's the same as the value in BatchMigrateResourcesRequest.migrate_resource_requests. |

### `GoogleCloudAiplatformV1BatchMigrateResourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `migrateResourceRequests` | `array<GoogleCloudAiplatformV1MigrateResourceRequest>` | Required. The request messages specifying the resources to migrate. They must be in the same location as the destination. Up to 50 resources can be migrated in one batch. |

### `GoogleCloudAiplatformV1BatchMigrateResourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `migrateResourceResponses` | `array<GoogleCloudAiplatformV1MigrateResourceResponse>` | Successfully migrated resources. |

### `GoogleCloudAiplatformV1BatchPredictionJob` fields

| Field | Type | Description |
|---|---|---|
| `completionStats` | GoogleCloudAiplatformV1CompletionStats | Output only. Statistics on completed and failed prediction instances. |
| `createTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1BatchDedicatedResources | The config of resources used by the Model during the batch prediction. If the Model supports DEDICATED_RESOURCES this config may be provided (and the job will use these resources), if the Model doesn't support AUTOMATIC_RESOURCES, this config must be provided. |
| `disableContainerLogging` | boolean | For custom-trained Models and AutoML Tabular Models, the container of the DeployedModel instances will send `stderr` and `stdout` streams to Cloud Logging by default. Please note that the logs incur cost, which are subject to Cloud Logging pricing (https://cloud.google.com/logging/pricing). User can disable container logging by setting this flag to true. |
| `displayName` | string | Required. The user-defined name of this BatchPredictionJob. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key options for a BatchPredictionJob. If this is set, then all resources created by the BatchPredictionJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob entered any of the following states: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when the job's state is JOB_STATE_FAILED or JOB_STATE_CANCELLED. |
| `explanationSpec` | GoogleCloudAiplatformV1ExplanationSpec | Explanation configuration for this BatchPredictionJob. Can be specified only if generate_explanation is set to `true`. This value overrides the value of Model.explanation_spec. All fields of explanation_spec are optional in the request. If a field of the explanation_spec object is not populated, the corresponding field of the Model.explanation_spec object is inherited. |
| `generateExplanation` | boolean | Generate explanation with the batch prediction results. When set to `true`, the batch prediction output changes based on the `predictions_format` field of the BatchPredictionJob.output_config object: \* `bigquery`: output includes a column named `explanation`. The value is a struct that conforms to the Explanation object. \* `jsonl`: The JSON objects on each line include an additional entry keyed `explanation`. The value of the entry is a JSON object that conforms to the Explanation object. \* `csv`: Generating explanations for CSV format is not supported. If this field is set to true, either the Model.explanation_spec or explanation_spec must be populated. |
| `inputConfig` | GoogleCloudAiplatformV1BatchPredictionJobInputConfig | Required. Input configuration of the instances on which predictions are performed. The schema of any single instance may be specified via the Model's PredictSchemata's instance_schema_uri. |
| `instanceConfig` | GoogleCloudAiplatformV1BatchPredictionJobInstanceConfig | Configuration for how to convert batch prediction input instances to the prediction instances that are sent to the Model. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize BatchPredictionJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `manualBatchTuningParameters` | GoogleCloudAiplatformV1ManualBatchTuningParameters | Immutable. Parameters configuring the batch behavior. Currently only applicable when dedicated_resources are used (in other cases Vertex AI does the tuning itself). |
| `model` | string | The name of the Model resource that produces the predictions via this job, must share the same ancestor Location. Starting this job has no impact on any existing deployments of the Model and their resources. Exactly one of model, unmanaged_container_model, or endpoint must be set. The model resource name may contain version id or version alias to specify the version. Example: `projects/{project}/locations/{location}/models/{model}@2` or `projects/{project}/locations/{location}/models/{model}@golden` if no version is specified, the default version will be deployed. The model resource could also be a publisher model. Example: `publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` |
| `modelParameters` | any | The parameters that govern the predictions. The schema of the parameters may be specified via the Model's PredictSchemata's parameters_schema_uri. |
| `modelVersionId` | string | Output only. The version ID of the Model that produces the predictions via this job. |
| `name` | string | Output only. Resource name of the BatchPredictionJob. |
| `outputConfig` | GoogleCloudAiplatformV1BatchPredictionJobOutputConfig | Required. The Configuration specifying where output predictions should be written. The schema of any single prediction may be specified as a concatenation of Model's PredictSchemata's instance_schema_uri and prediction_schema_uri. |
| `outputInfo` | GoogleCloudAiplatformV1BatchPredictionJobOutputInfo | Output only. Information further describing the output of this job. |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. For example, single files that can't be read. This field never exceeds 20 entries. Status details fields contain standard Google Cloud error details. |
| `resourcesConsumed` | GoogleCloudAiplatformV1ResourcesConsumed | Output only. Information about resources that had been consumed by this job. Provided in real time at best effort basis, as well as a final value once the job completes. Note: This field currently may be not populated for batch predictions that use AutoML Models. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | The service account that the DeployedModel's container runs as. If not specified, a system generated one will be used, which has minimal permissions and the custom container, if used, may not have enough permission to access other Google Cloud resources. Users deploying the Model must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `startTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `unmanagedContainerModel` | GoogleCloudAiplatformV1UnmanagedContainerModel | Contains model information necessary to perform batch prediction without requiring uploading to model registry. Exactly one of model, unmanaged_container_model, or endpoint must be set. |
| `updateTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob was most recently updated. |

### `GoogleCloudAiplatformV1BatchPredictionJobInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1BigQuerySource | The BigQuery location of the input table. The schema of the table should be in the format described by the given context OpenAPI Schema, if one is provided. The table may contain additional columns that are not described by the schema, and they will be ignored. |
| `gcsSource` | GoogleCloudAiplatformV1GcsSource | The Cloud Storage location for the input instances. |
| `instancesFormat` | string | Required. The format in which instances are given, must be one of the Model's supported_input_storage_formats. |
| `vertexMultimodalDatasetSource` | GoogleCloudAiplatformV1VertexMultimodalDatasetSource | A Vertex Managed Dataset. Currently, only datasets of type Multimodal are supported. |

### `GoogleCloudAiplatformV1BatchPredictionJobInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludedFields` | `array<string>` | Fields that will be excluded in the prediction instance that is sent to the Model. Excluded will be attached to the batch prediction output if key_field is not specified. When excluded_fields is populated, included_fields must be empty. The input must be JSONL with objects at each line, BigQuery or TfRecord. |
| `includedFields` | `array<string>` | Fields that will be included in the prediction instance that is sent to the Model. If instance_type is `array`, the order of field names in included_fields also determines the order of the values in the array. When included_fields is populated, excluded_fields must be empty. The input must be JSONL with objects at each line, BigQuery or TfRecord. |
| `instanceType` | string | The format of the instance that the Model accepts. Vertex AI will convert compatible batch prediction input instance formats to the specified format. Supported values are: \* `object`: Each input is converted to JSON object format. \* For `bigquery`, each row is converted to an object. \* For `jsonl`, each line of the JSONL input must be an object. \* Does not apply to `csv`, `file-list`, `tf-record`, or `tf-record-gzip`. \* `array`: Each input is converted to JSON array format. \* For `bigquery`, each row is converted to an array. The order of columns is determined by the BigQuery column order, unless included_fields is populated. included_fields must be populated for specifying field orders. \* For `jsonl`, if each line of the JSONL input is an object, included_fields must be populated for specifying field orders. \* Does not apply to `csv`, `file-list`, `tf-record`, or `tf-record-gzip`. If not specified, Vertex AI converts the batch prediction input as follows: \* For `bigquery` and `csv`, the behavior is the same as `array`. The order of columns is the same as defined in the file or table, unless included_fields is populated. \* For `jsonl`, the prediction instance format is determined by each line of the input. \* For `tf-record`/`tf-record-gzip`, each record will be converted to an object in the format of `{"b64": }`, where \`\` is the Base64-encoded string of the content of the record. \* For `file-list`, each file in the list will be converted to an object in the format of `{"b64": }`, where \`\` is the Base64-encoded string of the content of the file. |
| `keyField` | string | The name of the field that is considered as a key. The values identified by the key field is not included in the transformed instances that is sent to the Model. This is similar to specifying this name of the field in excluded_fields. In addition, the batch prediction output will not include the instances. Instead the output will only include the value of the key field, in a field named `key` in the output: \* For `jsonl` output format, the output will have a `key` field instead of the `instance` field. \* For `csv`/`bigquery` output format, the output will have have a `key` column instead of the instance feature columns. The input must be JSONL with objects at each line, CSV, BigQuery or TfRecord. |

### `GoogleCloudAiplatformV1BatchPredictionJobOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1BigQueryDestination | The BigQuery project or dataset location where the output is to be written to. If project is provided, a new dataset is created with name `prediction__` where is made BigQuery-dataset-name compatible (for example, most special characters become underscores), and timestamp is in YYYY_MM_DDThh_mm_ss_sssZ "based on ISO-8601" format. In the dataset two tables will be created, `predictions`, and `errors`. If the Model has both instance and prediction schemata defined then the tables have columns as follows: The `predictions` table contains instances for which the prediction succeeded, it has columns as per a concatenation of the Model's instance and prediction schemata. The `errors` table contains rows for which the prediction has failed, it has instance columns, as per the instance schema, followed by a single "errors" column, which as values has google.rpc.Status represented as a STRUCT, and containing only `code` and `message`. |
| `gcsDestination` | GoogleCloudAiplatformV1GcsDestination | The Cloud Storage location of the directory where the output is to be written to. In the given directory a new directory is created. Its name is `prediction--`, where timestamp is in YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 format. Inside of it files `predictions_0001.`, `predictions_0002.`, ..., `predictions_N.` are created where \`\` depends on chosen predictions_format, and N may equal 0001 and depends on the total number of successfully predicted instances. If the Model has both instance and prediction schemata defined then each such file contains predictions as per the predictions_format. If prediction for any instance failed (partially or completely), then an additional `errors_0001.`, `errors_0002.`,..., `errors_N.` files are created (N depends on total number of failed predictions). These files contain the failed instances, as per their schema, followed by an additional `error` field which as value has google.rpc.Status containing only `code` and `message` fields. |
| `predictionsFormat` | string | Required. The format in which Vertex AI gives the predictions, must be one of the Model's supported_output_storage_formats. |
| `vertexMultimodalDatasetDestination` | GoogleCloudAiplatformV1VertexMultimodalDatasetDestination | The details for a Vertex Multimodal Dataset that will be created for the output. |

### `GoogleCloudAiplatformV1BatchPredictionJobOutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryOutputDataset` | string | Output only. The path of the BigQuery dataset created, in `bq://projectId.bqDatasetId` format, into which the prediction output is written. |
| `bigqueryOutputTable` | string | Output only. The name of the BigQuery table created, in `predictions_` format, into which the prediction output is written. Can be used by UI to generate the BigQuery output path, for example. |
| `gcsOutputDirectory` | string | Output only. The full path of the Cloud Storage directory created, into which the prediction output is written. |
| `vertexMultimodalDatasetName` | string | Output only. The resource name of the Vertex Managed Dataset created, into which the prediction output is written. Format: `projects/{project}/locations/{location}/datasets/{dataset}` |

### `GoogleCloudAiplatformV1BatchReadFeatureValuesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Featurestore batch read Features values. |

### `GoogleCloudAiplatformV1BatchReadFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryReadInstances` | GoogleCloudAiplatformV1BigQuerySource | Similar to csv_read_instances, but from BigQuery source. |
| `csvReadInstances` | GoogleCloudAiplatformV1CsvSource | Each read instance consists of exactly one read timestamp and one or more entity IDs identifying entities of the corresponding EntityTypes whose Features are requested. Each output instance contains Feature values of requested entities concatenated together as of the read time. An example read instance may be `foo_entity_id, bar_entity_id, 2020-01-01T10:00:00.123Z`. An example output instance may be `foo_entity_id, bar_entity_id, 2020-01-01T10:00:00.123Z, foo_entity_feature1_value, bar_entity_feature2_value`. Timestamp in each read instance must be millisecond-aligned. `csv_read_instances` are read instances stored in a plain-text CSV file. The header should be: \[ENTITY_TYPE_ID1\], \[ENTITY_TYPE_ID2\], ..., timestamp The columns can be in any order. Values in the timestamp column must use the RFC 3339 format, e.g. `2012-07-30T10:43:17.123Z`. |
| `destination` | GoogleCloudAiplatformV1FeatureValueDestination | Required. Specifies output location and format. |
| `entityTypeSpecs` | `array<GoogleCloudAiplatformV1BatchReadFeatureValuesRequestEntityTypeSpec>` | Required. Specifies EntityType grouping Features to read values of and settings. |
| `passThroughFields` | `array<GoogleCloudAiplatformV1BatchReadFeatureValuesRequestPassThroughField>` | When not empty, the specified fields in the \*\_read_instances source will be joined as-is in the output, in addition to those fields from the Featurestore Entity. For BigQuery source, the type of the pass-through values will be automatically inferred. For CSV source, the pass-through values will be passed as opaque bytes. |
| `startTime` | string (google-datetime) | Optional. Excludes Feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in Feature Store. Timestamp, if present, must not have higher than millisecond precision. |

### `GoogleCloudAiplatformV1BatchReadFeatureValuesRequestEntityTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `entityTypeId` | string | Required. ID of the EntityType to select Features. The EntityType id is the entity_type_id specified during EntityType creation. |
| `featureSelector` | GoogleCloudAiplatformV1FeatureSelector | Required. Selectors choosing which Feature values to read from the EntityType. |
| `settings` | `array<GoogleCloudAiplatformV1DestinationFeatureSetting>` | Per-Feature settings for the batch read. |

### `GoogleCloudAiplatformV1BatchReadFeatureValuesRequestPassThroughField` fields

| Field | Type | Description |
|---|---|---|
| `fieldName` | string | Required. The name of the field in the CSV header or the name of the column in BigQuery table. The naming restriction is the same as Feature.name. |

### `GoogleCloudAiplatformV1BatchReadTensorboardTimeSeriesDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `timeSeriesData` | `array<GoogleCloudAiplatformV1TimeSeriesData>` | The returned time series data. |

### `GoogleCloudAiplatformV1BigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | Required. BigQuery URI to a project or table, up to 2000 characters long. When only the project is specified, the Dataset and Table is created. When the full table reference is specified, the Dataset must exist and table must not exist. Accepted forms: \* BigQuery path. For example: `bq://projectId` or `bq://projectId.bqDatasetId` or `bq://projectId.bqDatasetId.bqTableId`. |

### `GoogleCloudAiplatformV1BigQueryRequestSet` fields

| Field | Type | Description |
|---|---|---|
| `candidateResponseColumns` | `map<string, string>` | Optional. Map of candidate name to candidate response column name. The column will be in evaluation_item.CandidateResponse format. |
| `promptColumn` | string | Optional. The name of the column that contains the requests to evaluate. This will be in evaluation_item.EvalPrompt format. |
| `rubricsColumn` | string | Optional. The name of the column that contains the rubrics. This is in evaluation_rubric.RubricGroup format. |
| `samplingConfig` | GoogleCloudAiplatformV1BigQueryRequestSetSamplingConfig | Optional. The sampling config for the bigquery resource. |
| `uri` | string | Required. The URI of a BigQuery table. e.g. bq://projectId.bqDatasetId.bqTableId |

### `GoogleCloudAiplatformV1BigQueryRequestSetSamplingConfig` fields

| Field | Type | Description |
|---|---|---|
| `samplingCount` | integer (int32) | Optional. The total number of logged data to import. If available data is less than the sampling count, all data will be imported. Default is 100. |
| `samplingDuration` | string (google-duration) | Optional. How long to wait before sampling data from the BigQuery table. If not specified, defaults to 0. |
| `samplingMethod` | string enum | Optional. The sampling method to use. Values: `SAMPLING_METHOD_UNSPECIFIED`, `RANDOM`. |

### `GoogleCloudAiplatformV1BigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `inputUri` | string | Required. BigQuery URI to a table, up to 2000 characters long. Accepted forms: \* BigQuery path. For example: `bq://projectId.bqDatasetId.bqTableId`. |

### `GoogleCloudAiplatformV1BleuInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1BleuInstance>` | Required. Repeated bleu instances. |
| `metricSpec` | GoogleCloudAiplatformV1BleuSpec | Required. Spec for bleu score metric. |

### `GoogleCloudAiplatformV1BleuInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1BleuMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Bleu score. |

### `GoogleCloudAiplatformV1BleuResults` fields

| Field | Type | Description |
|---|---|---|
| `bleuMetricValues` | `array<GoogleCloudAiplatformV1BleuMetricValue>` | Output only. Bleu metric values. |

### `GoogleCloudAiplatformV1BleuSpec` fields

| Field | Type | Description |
|---|---|---|
| `useEffectiveOrder` | boolean | Optional. Whether to use_effective_order to compute bleu score. |

### `GoogleCloudAiplatformV1Blob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. The raw bytes of the data. |
| `displayName` | string | Optional. The display name of the blob. Used to provide a label or filename to distinguish blobs. This field is only returned in `PromptMessage` for prompt management. It is used in the Gemini calls only when server-side tools (`code_execution`, `google_search`, and `url_context`) are enabled. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `GoogleCloudAiplatformV1BlurBaselineConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxBlurSigma` | number (float) | The standard deviation of the blur kernel for the blurred baseline. The same blurring parameter is used for both the height and the width dimension. If not set, the method defaults to the zero (i.e. black for images) baseline. |

### `GoogleCloudAiplatformV1BoolArray` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<boolean>` | A list of bool values. |

### `GoogleCloudAiplatformV1CacheConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableCache` | boolean | If set to true, disables GenAI caching. Otherwise caching is enabled. |
| `name` | string | Identifier. Name of the cache config. Format: - `projects/{project}/cacheConfig`. |
| `retentionConfig` | GoogleCloudAiplatformV1CacheConfigRetentionConfig | Optional. Project-level retention type for implicit caching. On `GetCacheConfig` this is populated with the retention the project gets: a project that has stated no preference reports `DURABLE`. On `UpdateCacheConfig`, leaving it unset means the project states no preference. Whether that clears an existing preference depends on `update_mask`; see that field. |

### `GoogleCloudAiplatformV1CacheConfigRetentionConfig` fields

| Field | Type | Description |
|---|---|---|
| `retentionType` | string enum | Optional. Retention type applied to implicit cache traffic for this project. Values: `RETENTION_TYPE_UNSPECIFIED`, `EPHEMERAL`, `DURABLE`. |

### `GoogleCloudAiplatformV1CachedContent` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1Content>` | Optional. Input only. Immutable. The content to cache |
| `createTime` | string (google-datetime) | Output only. Creation time of the cache entry. |
| `displayName` | string | Optional. Immutable. The user-generated meaningful display name of the cached content. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Input only. Immutable. Customer-managed encryption key spec for a `CachedContent`. If set, this `CachedContent` and all its sub-resources will be secured by this key. |
| `expireTime` | string (google-datetime) | Timestamp of when this resource is considered expired. This is \*always\* provided on output, regardless of what was sent on input. |
| `model` | string | Immutable. The name of the `Model` to use for cached content. Currently, only the published Gemini base models are supported, in form of projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL} |
| `name` | string | Immutable. Identifier. The server-generated resource name of the cached content Format: projects/{project}/locations/{location}/cachedContents/{cached_content} |
| `systemInstruction` | GoogleCloudAiplatformV1Content | Optional. Input only. Immutable. Developer set system instruction. Currently, text only |
| `toolConfig` | GoogleCloudAiplatformV1ToolConfig | Optional. Input only. Immutable. Tool config. This config is shared for all tools |
| `tools` | `array<GoogleCloudAiplatformV1Tool>` | Optional. Input only. Immutable. A list of `Tools` the model may use to generate the next response |
| `ttl` | string (google-duration) | Input only. The TTL for this resource. The expiration time is computed: now + TTL. |
| `updateTime` | string (google-datetime) | Output only. When the cache entry was last updated in UTC time. |
| `usageMetadata` | GoogleCloudAiplatformV1CachedContentUsageMetadata | Output only. Metadata on the usage of the cached content. |

### `GoogleCloudAiplatformV1CachedContentUsageMetadata` fields

| Field | Type | Description |
|---|---|---|
| `audioDurationSeconds` | integer (int32) | Duration of audio in seconds. |
| `imageCount` | integer (int32) | Number of images. |
| `textCount` | integer (int32) | Number of text characters. |
| `totalTokenCount` | integer (int32) | Total number of tokens that the cached content consumes. |
| `videoDurationSeconds` | integer (int32) | Duration of video in seconds. |

### `GoogleCloudAiplatformV1CancelAsyncQueryReasoningEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `operationName` | string | Required. The name of the longrunning operation returned from AsyncQueryReasoningEngine. Format: `projects/{project}/locations/{location}/operations/{operation}` |

### `GoogleCloudAiplatformV1Candidate` fields

| Field | Type | Description |
|---|---|---|
| `avgLogprobs` | number (double) | Output only. The average log probability of the tokens in this candidate. This is a length-normalized score that can be used to compare the quality of candidates of different lengths. A higher average log probability suggests a more confident and coherent response. |
| `citationMetadata` | GoogleCloudAiplatformV1CitationMetadata | Output only. A collection of citations that apply to the generated content. |
| `content` | GoogleCloudAiplatformV1Content | Output only. The content of the candidate. |
| `continuationToken` | string (byte) | Output only. An optional opaque continuation token returned when `finish_reason` is `CONTINUATION`. Clients can pass this token in a subsequent `GenerateContentRequest` to continue generation. |
| `finishMessage` | string | Output only. Describes the reason the model stopped generating tokens in more detail. This field is returned only when `finish_reason` is set. |
| `finishReason` | string enum | Output only. The reason why the model stopped generating tokens. If empty, the model has not stopped generating. Values: `FINISH_REASON_UNSPECIFIED`, `STOP`, `MAX_TOKENS`, `SAFETY`, `RECITATION`, `OTHER`, `BLOCKLIST`, `PROHIBITED_CONTENT`, `SPII`, `MALFORMED_FUNCTION_CALL`, `MODEL_ARMOR`, `IMAGE_SAFETY`, `IMAGE_PROHIBITED_CONTENT`, `IMAGE_RECITATION`, `IMAGE_OTHER`, `UNEXPECTED_TOOL_CALL`, `NO_IMAGE`, `MALFORMED_RESPONSE`, `CONTINUATION`, `TOO_MANY_TOOL_CALLS`. |
| `groundingMetadata` | GoogleCloudAiplatformV1GroundingMetadata | Output only. Metadata returned when grounding is enabled. It contains the sources used to ground the generated content. |
| `index` | integer (int32) | Output only. The 0-based index of this candidate in the list of generated responses. This is useful for distinguishing between multiple candidates when `candidate_count` > 1. |
| `logprobsResult` | GoogleCloudAiplatformV1LogprobsResult | Output only. The detailed log probability information for the tokens in this candidate. This is useful for debugging, understanding model uncertainty, and identifying potential "hallucinations". |
| `safetyRatings` | `array<GoogleCloudAiplatformV1SafetyRating>` | Output only. A list of ratings for the safety of a response candidate. There is at most one rating per category. |
| `urlContextMetadata` | GoogleCloudAiplatformV1UrlContextMetadata | Output only. Metadata returned when the model uses the `url_context` tool to get information from a user-provided URL. |

### `GoogleCloudAiplatformV1CandidateResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentData` | GoogleCloudAiplatformV1AgentData | Optional. Represents the complete execution trace of a multi-turn conversation, which can involve single or multiple agents. This field is used to provide the full output of an agent's run, including all turns and events, for direct evaluation. |
| `candidate` | string | Required. The name of the candidate that produced the response. |
| `error` | GoogleRpcStatus | Output only. Error while scraping model or agent. |
| `text` | string | Text response. |
| `value` | any | Fields and values that can be used to populate the response template. |

### `GoogleCloudAiplatformV1CandidateResult` fields

| Field | Type | Description |
|---|---|---|
| `additionalResults` | any | Optional. Additional results for the metric. |
| `candidate` | string | Required. The candidate that is being evaluated. The value is the same as the candidate name in the EvaluationRequest. |
| `error` | GoogleRpcStatus | Output only. Error while evaluating the candidate for the metric. |
| `explanation` | string | Optional. The explanation for the metric. |
| `metric` | string | Required. The metric that was evaluated. |
| `rubricVerdicts` | `array<GoogleCloudAiplatformV1RubricVerdict>` | Optional. The rubric verdicts for the metric. |
| `score` | number (float) | Optional. The score for the metric. |

### `GoogleCloudAiplatformV1CheckTrialEarlyStoppingStateMetatdata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for suggesting Trials. |
| `study` | string | The name of the Study that the Trial belongs to. |
| `trial` | string | The Trial name. |

### `GoogleCloudAiplatformV1CheckTrialEarlyStoppingStateResponse` fields

| Field | Type | Description |
|---|---|---|
| `shouldStop` | boolean | True if the Trial should stop. |

### `GoogleCloudAiplatformV1Checkpoint` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | The ID of the checkpoint. |
| `epoch` | string (int64) | The epoch of the checkpoint. |
| `step` | string (int64) | The step of the checkpoint. |

### `GoogleCloudAiplatformV1Chunk` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. The data in the chunk. |
| `metadata` | GoogleCloudAiplatformV1Metadata | Optional. Metadata that is associated with the data in the payload. |
| `mimeType` | string | Required. Mime type of the chunk data. See https://www.iana.org/assignments/media-types/media-types.xhtml for the full list. |

### `GoogleCloudAiplatformV1Citation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Output only. The end index of the citation in the content. |
| `license` | string | Output only. The license of the source of the citation. |
| `publicationDate` | GoogleTypeDate | Output only. The publication date of the source of the citation. |
| `startIndex` | integer (int32) | Output only. The start index of the citation in the content. |
| `title` | string | Output only. The title of the source of the citation. |
| `uri` | string | Output only. The URI of the source of the citation. |

### `GoogleCloudAiplatformV1CitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudAiplatformV1Citation>` | Output only. A list of citations for the content. |

### `GoogleCloudAiplatformV1Claim` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Index in the input text where the claim ends (exclusive). |
| `factIndexes` | `array<integer (int32)>` | Indexes of the facts supporting this claim. |
| `score` | number (float) | Confidence score of this corroboration. |
| `startIndex` | integer (int32) | Index in the input text where the claim starts (inclusive). |

### `GoogleCloudAiplatformV1ClaudeFile` fields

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

### `GoogleCloudAiplatformV1ClientConnectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `inferenceTimeout` | string (google-duration) | Customizable online prediction request timeout. |

### `GoogleCloudAiplatformV1CloudLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `project` | string | Optional. Google Cloud project to write logs to. Defaults to the request project. |
| `resourceLabels` | `map<string, string>` | Optional. MonitoredResource labels to associate the log with. The backend will automatically inject project and location. |
| `resourceType` | string | Optional. MonitoredResource type. Defaults to "global" if unspecified. |
| `tracingContext` | GoogleCloudAiplatformV1CloudLoggingConfigTracingContext | Optional. Tracing context for the evaluation run. |

### `GoogleCloudAiplatformV1CloudLoggingConfigTracingContext` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | Optional. Unique identifier for a conversation (session thread), used to store and correlate messages within a conversation. The value corresponds to the `gen_ai.conversation.id` field in the the OpenTelemetry GenAI attributes. |
| `spanId` | string | Optional. ID of the Cloud Trace span associated with the current operation in which the log is being written. e.g., `7a2190356c3fc94b`. If a span is being evaluated, this field should be populated. |
| `traceId` | string | Optional. Trace ID being written to Cloud Trace in association with this log entry. e.g., `12345`, the numeric ID from the resource name. If a trace or span is being evaluated, this field should be populated. |

### `GoogleCloudAiplatformV1CodeExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. |
| `outcome` | string enum | Required. Outcome of the code execution. Values: `OUTCOME_UNSPECIFIED`, `OUTCOME_OK`, `OUTCOME_FAILED`, `OUTCOME_DEADLINE_EXCEEDED`. |
| `output` | string | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |

### `GoogleCloudAiplatformV1CoherenceInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1CoherenceInstance | Required. Coherence instance. |
| `metricSpec` | GoogleCloudAiplatformV1CoherenceSpec | Required. Spec for coherence score metric. |

### `GoogleCloudAiplatformV1CoherenceInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |

### `GoogleCloudAiplatformV1CoherenceResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for coherence score. |
| `explanation` | string | Output only. Explanation for coherence score. |
| `score` | number (float) | Output only. Coherence score. |

### `GoogleCloudAiplatformV1CoherenceSpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1ColabImage` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. A human-readable description of the specified colab image release, populated by the system. Example: "Python 3.10", "Latest - current Python 3.11" |
| `releaseName` | string | Optional. The release name of the NotebookRuntime Colab image, e.g. "py310". If not specified, detault to the latest release. |

### `GoogleCloudAiplatformV1CometInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1CometInstance | Required. Comet instance. |
| `metricSpec` | GoogleCloudAiplatformV1CometSpec | Required. Spec for comet metric. |

### `GoogleCloudAiplatformV1CometInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |
| `source` | string | Optional. Source text in original language. |

### `GoogleCloudAiplatformV1CometResult` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Comet score. Range depends on version. |

### `GoogleCloudAiplatformV1CometSpec` fields

| Field | Type | Description |
|---|---|---|
| `sourceLanguage` | string | Optional. Source language in BCP-47 format. |
| `targetLanguage` | string | Optional. Target language in BCP-47 format. Covers both prediction and reference. |
| `version` | string enum | Required. Which version to use for evaluation. Values: `COMET_VERSION_UNSPECIFIED`, `COMET_22_SRC_REF`. |

### `GoogleCloudAiplatformV1CompactSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `compaction` | GoogleCloudAiplatformV1CompactionConfig | Required. The compaction configuration to apply. At least one compaction category (summarization or event editing) must be enabled within it. |

### `GoogleCloudAiplatformV1CompactionConfig` fields

| Field | Type | Description |
|---|---|---|
| `eventEditing` | GoogleCloudAiplatformV1CompactionConfigEventEditingConfig | Optional. Event-history editing compaction configuration. Set to enable deterministic event editing (e.g. masking oversized tool responses). Can be combined with `summarization`. |
| `summarization` | GoogleCloudAiplatformV1CompactionConfigLlmSummarizationConfig | Optional. LLM summarization compaction configuration. Set to enable summarization-based compaction. Can be combined with `event_editing`. |

### `GoogleCloudAiplatformV1CompactionConfigEventEditingConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Required. The event-editing mode. Only `AUTO` is supported for MVP. Values: `MODE_UNSPECIFIED`, `AUTO`. |

### `GoogleCloudAiplatformV1CompactionConfigLlmSummarizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Required. The summarization mode. Only `AUTO` is supported for MVP. Values: `MODE_UNSPECIFIED`, `AUTO`. |

### `GoogleCloudAiplatformV1CompleteTrialRequest` fields

| Field | Type | Description |
|---|---|---|
| `finalMeasurement` | GoogleCloudAiplatformV1Measurement | Optional. If provided, it will be used as the completed Trial's final_measurement; Otherwise, the service will auto-select a previously reported measurement as the final-measurement |
| `infeasibleReason` | string | Optional. A human readable reason why the trial was infeasible. This should only be provided if `trial_infeasible` is true. |
| `trialInfeasible` | boolean | Optional. True if the Trial cannot be run with the given Parameter, and final_measurement will be ignored. |

### `GoogleCloudAiplatformV1CompletionStats` fields

| Field | Type | Description |
|---|---|---|
| `failedCount` | string (int64) | Output only. The number of entities for which any error was encountered. |
| `incompleteCount` | string (int64) | Output only. In cases when enough errors are encountered a job, pipeline, or operation may be failed as a whole. Below is the number of entities for which the processing had not been finished (either in successful or failed state). Set to -1 if the number is unknown (for example, the operation failed before the total entity number could be collected). |
| `successfulCount` | string (int64) | Output only. The number of entities that had been processed successfully. |
| `successfulForecastPointCount` | string (int64) | Output only. The number of the successful forecast points that are generated by the forecasting model. This is ONLY used by the forecasting batch prediction. |

### `GoogleCloudAiplatformV1ComputationBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `map<string, any>` | Optional. A map of parameters for the metric, e.g. {"rouge_type": "rougeL"}. |
| `type` | string enum | Required. The type of the computation based metric. Values: `COMPUTATION_BASED_METRIC_TYPE_UNSPECIFIED`, `EXACT_MATCH`, `BLEU`, `ROUGE`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudAiplatformV1AggregateAnalyzedSessionsResponse` ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1AudioTranscriptionConfig.adaptationPhrases`, `GoogleCloudAiplatformV1AudioTranscriptionConfig.languageAuto` and `GoogleCloudAiplatformV1AudioTranscriptionConfig.languageHints` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudAiplatformV1BatchPredictionJobInstanceConfig.instanceType`, `GoogleCloudAiplatformV1BatchPredictionJobOutputConfig.bigqueryDestination`, `GoogleCloudAiplatformV1BatchPredictionJobOutputConfig.gcsDestination`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1ApiAuth` (v1) (the schema; its Discovery description). Replacement or status stated in the description: "Please use AuthConfig (google/cloud/aiplatform/master/auth.proto) instead." REST schema name: `GoogleCloudAiplatformV1AuthConfig`.
- Deprecated: `GoogleCloudAiplatformV1AudioTranscriptionConfig.adaptationPhrases` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `custom_vocabulary` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `customVocabulary` (`custom_vocabulary` in the description).
- Deprecated: `GoogleCloudAiplatformV1AudioTranscriptionConfig.languageAuto` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description).
- Deprecated: `GoogleCloudAiplatformV1AudioTranscriptionConfig.languageHints` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description).
- Deprecated: `GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageAuto` (v1) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead."
- Deprecated: `GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageHints` (v1) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead."
- Deprecated: `GoogleCloudAiplatformV1AudioTranscriptionConfigLanguageHints.languageCodes` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead."
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
