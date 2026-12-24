---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 14/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1A2aPart`

- A single part of a message or artifact. A part carries exactly one kind of content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTask`

- An A2aTask represents a unit of work.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskArtifact`

- Represents a single artifact produced by a task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskArtifactChange`

- An event payload describing a change to one of the task's artifacts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskEvent`

- An event that records a single change applied to a task's state.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskEventData`

- The data describing the change carried by an A2aTaskEvent. Exactly one of the following changes is set per event.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskHistoryAppend`

- An event payload that appends a new message to the task history.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskMessage`

- Represents a single message in a conversation, compliant with the A2A specification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskMetadataChange`

- An event payload describing a change to the task-level metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskStatus`

- Represents the status of an A2aTask.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1A2aTaskStatusUpdate`

- An event payload that updates the task's state and optional status message.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AcceptPublisherModelEulaRequest`

- Request message for ModelGardenService.AcceptPublisherModelEula.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AcquireEnvironmentControlRequest`

- Request for TaskService.AcquireEnvironmentControl.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ActivateOnlineEvaluatorOperationMetadata`

- Metadata for the ActivateOnlineEvaluator operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ActivateOnlineEvaluatorRequest`

- Request message for ActivateOnlineEvaluator.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ActiveLearningConfig`

- Parameters that configure the active learning pipeline. Active learning will label the data incrementally by several iterations. For every iteration, it will select a batch of data based on the sampling strategy.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AddArtifactRequest`

- Request for ArtifactService.AddArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AddArtifactResponse`

- Response for ArtifactService.AddArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AddContextArtifactsAndExecutionsRequest`

- Request message for MetadataService.AddContextArtifactsAndExecutions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AddContextArtifactsAndExecutionsResponse`

- Response message for MetadataService.AddContextArtifactsAndExecutions.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1AddContextChildrenRequest`

- Request message for MetadataService.AddContextChildren.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AddContextChildrenResponse`

- Response message for MetadataService.AddContextChildren.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1AddExecutionEventsRequest`

- Request message for MetadataService.AddExecutionEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AddExecutionEventsResponse`

- Response message for MetadataService.AddExecutionEvents.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1AddTrialMeasurementRequest`

- Request message for VizierService.AddTrialMeasurement.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Agent`

- A Vertex agent contains instructions and configurations for the LLM to execute a certain task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScope`

- Represents an Agent Anomaly Detection Scope.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentConfig`

- Represents configuration for an Agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentData`

- Represents data specific to multi-turn agent evaluations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentEvent`

- Represents a single event in the execution trace.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentIdentity`

- Identity configuration for an agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentMemoryConfig`

- Agent-level memory settings. These apply across every task the agent runs and every user of the agent: this is an agent-wide control, not a per-user one. To turn memory off for a single end user of a shared agent, the calling surface sets `TaskSpec.scope.memory_config.disable_memory` on that user's tasks.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentModelConfig`

- Selects the model configuration for an agent. Starts with just the model id/alias; extensible with further model parameters without a breaking change.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentResource`

- Defines the identity of an agent being monitored.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentResponseCustomization`

- Customizes the agent's response to the end user when a `SemanticGovernancePolicy` is evaluated (for example, with a custom message shown on denial).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentStatus`

- Operational state of the agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentStatusSuspensionReason`

- Details about the active suspension. This message is only populated if the state is SUSPENDED.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AgentTool`

- A tool provides a list of actions available to the Agent during the process of executing a task. Example JSON for an MCP server tool: { "type": "mcp_server", "name": "my-mcp-server", "url": "https://api.example.com/mcp", "headers": { "Authorization": "Bearer token123" } }
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponse`

- Contains aggregated AnalyzedSession statistics, grouped by MonitoredAgent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponseAgentAggregate`

- Contains aggregated statistics for one MonitoredAgent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AggregationOutput`

- The aggregation result for the entire dataset and all metrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AggregationResult`

- The aggregation result for a single metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AllowedTeammates`

- The set of identities an agent is allowed to contact outbound -- who the agent may talk to, not who may talk to the agent (that is IAM's job). The membership is stored on the agent, so the Agents API is authoritative for what this field reports.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AnalyzedInvocation`

- Represents an analyzed invocation for a monitored agent's session.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AnalyzedSession`

- Represents an analyzed session for a monitored agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AnalyzedSessionSeveritySummary`

- Breaks down anomalies by severity.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Annotation`

- Used to assign specific AnnotationSpec to a particular area of a DataItem or the whole part of the DataItem.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AnnotationSpec`

- Identifies a concept with which DataItems may be annotated with.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ApiAuth`

- The generic reusable api auth config. Deprecated. Please use AuthConfig (google/cloud/aiplatform/master/auth.proto) instead.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ApiAuthApiKeyConfig`

- The API secret.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsRequest`

- Request message for A2ATaskRecordService.AppendA2ATaskRecordEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsResponse`

- Response message for A2ATaskRecordService.AppendA2ATaskRecordEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AppendA2aTaskEventsRequest`

- Request message for AppendA2aTaskEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AppendA2aTaskEventsResponse`

- Response message for AppendA2aTaskEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AppendEventResponse`

- Response message for SessionService.AppendEvent.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1Artifact`

- Instance of a general artifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ArtifactTypeSchema`

- The definition of a artifact type in MLMD.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ArtifactsUpdateEvent`

- Files that changed in the task's workspace, each listed once, with what happened to it overall within this event: a file created and then modified is listed as created, and one created and then deleted is not listed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ArtifactsUpdateEventFileChange`

- One changed file.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AskContextsRequest`

- Agentic Retrieval Ask API for RAG. Request message for VertexRagService.AskContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AskContextsResponse`

- Response message for VertexRagService.AskContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssembleDataRequest`

- Request message for DatasetService.AssembleData. Used only for MULTIMODAL datasets.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssessDataRequest`

- Request message for DatasetService.AssessData. Used only for MULTIMODAL datasets.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssessDataRequestBatchPredictionResourceUsageAssessmentConfig`

- Configuration for the batch prediction resource usage assessment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssessDataRequestBatchPredictionValidationAssessmentConfig`

- Configuration for the batch prediction validation assessment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssessDataRequestTuningResourceUsageAssessmentConfig`

- Configuration for the tuning resource usage assessment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssessDataRequestTuningValidationAssessmentConfig`

- Configuration for the tuning validation assessment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Assessment`

- Contains the detailed assessment for an analyzed session.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssessmentDetectorFinding`

- The details of a detector's assessment within an analyzed session.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssignNotebookRuntimeOperationMetadata`

- Metadata information for NotebookService.AssignNotebookRuntime.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AssignNotebookRuntimeRequest`

- Request message for NotebookService.AssignNotebookRuntime.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AsyncQueryReasoningEngineRequest`

- Request message for ReasoningEngineExecutionService.AsyncQueryReasoningEngine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AsyncRetrieveContextsRequest`

- Request message for VertexRagService.AsyncRetrieveContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Attribution`

- Attribution that explains a particular prediction output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AudioMetadata`

- Metadata describes the input audio content. Set this in `Part.audio_metadata` or `FunctionResponsePart.audio_metadata` when `inline_data` or `file_data` contains audio to configure static audio preprocessing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AudioResponseFormat`

- Configuration for audio-specific output formatting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AudioTranscription`

- The transcription of an audio part. For multi-speaker audio, each speaker segment is a separate `Part` with its own `AudioTranscription` carrying the `speaker_label`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig`

- Configuration for speech recognition (transcription).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageAuto`

- Deprecated: Use top-level `language_codes` instead. Indicates the language of the audio should be automatically detected.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageHints`

- Deprecated: Use top-level `language_codes` instead. Provides hints to the model about possible languages present in the audio.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AudioTranscriptionWordInfo`

- Information about a single recognized word.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AugmentPromptRequest`

- Request message for AugmentPrompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AugmentPromptRequestModel`

- Metadata of the backend deployed model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AugmentPromptResponse`

- Response message for AugmentPrompt.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AuthConfig`

- Auth configuration to run the extension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AuthConfigApiKeyConfig`

- Config for authentication with API key.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AuthConfigGoogleServiceAccountConfig`

- Config for Google Service Account Authentication.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AuthConfigHttpBasicAuthConfig`

- Config for HTTP Basic Authentication.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AuthConfigOauthConfig`

- Config for user oauth.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AuthConfigOidcConfig`

- Config for user OIDC auth.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessRequest`

- Request message for SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessResponse`

- Response message for SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess. Intentionally empty: a successful response is the authorization result.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1AutoVerification`

- Judges the goal against its own `spec`, with no separate criterion to write. List it more than once to run that many independent judgements of the same objective; as with any verifier, every `required` one must pass for the goal to succeed.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1AutomaticResources`

- A description of resources that to large degree are decided by Agent Platform, and require only a modest additional configuration. Each Model supporting these resources documents its specific guidelines.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AutoraterConfig`

- The configs for autorater. This is applicable to both EvaluateInstances and EvaluateDataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AutoscalingMetricSpec`

- The metric specification that defines the target resource utilization (CPU utilization, accelerator's duty cycle, and so on) for calculating the desired replica count.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1AvroSource`

- The storage details for Avro input content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCancelPipelineJobsRequest`

- Request message for PipelineService.BatchCancelPipelineJobs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCancelPipelineJobsResponse`

- Response message for PipelineService.BatchCancelPipelineJobs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateCollaborativeProjectMemoriesRequest`

- Request message for CollaborativeProjectService.BatchCreateCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateCollaborativeProjectMemoriesResponse`

- Response message for CollaborativeProjectService.BatchCreateCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateFeaturesOperationMetadata`

- Details of operations that perform batch create Features.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateFeaturesRequest`

- Request message for FeaturestoreService.BatchCreateFeatures. Request message for FeatureRegistryService.BatchCreateFeatures.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateFeaturesResponse`

- Response message for FeaturestoreService.BatchCreateFeatures.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateRagDataSchemasRequest`

- Request message for VertexRagDataService.BatchCreateRagDataSchemas.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateRagMetadataRequest`

- Request message for VertexRagDataService.BatchCreateRagMetadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsRequest`

- Request message for TensorboardService.BatchCreateTensorboardRuns.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsResponse`

- Response message for TensorboardService.BatchCreateTensorboardRuns.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesRequest`

- Request message for TensorboardService.BatchCreateTensorboardTimeSeries.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesResponse`

- Response message for TensorboardService.BatchCreateTensorboardTimeSeries.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchDedicatedResources`

- A description of resources that are used for performing batch operations, are dedicated to a Model, and need manual configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchDeleteCollaborativeProjectMemoriesRequest`

- Request message for CollaborativeProjectService.BatchDeleteCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchDeleteCollaborativeProjectMemoriesResponse`

- Response message for CollaborativeProjectService.BatchDeleteCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchDeletePipelineJobsRequest`

- Request message for PipelineService.BatchDeletePipelineJobs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchDeletePipelineJobsResponse`

- Response message for PipelineService.BatchDeletePipelineJobs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchDeleteRagDataSchemasRequest`

- Request message for VertexRagDataService.BatchDeleteRagDataSchemas.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchDeleteRagMetadataRequest`

- Request message for VertexRagDataService.BatchDeleteRagMetadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchEmbedContentsRequest`

- Request message for PredictionService.BatchEmbedContents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchEmbedContentsResponse`

- Response message for PredictionService.BatchEmbedContents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchEmbedContentsResponseEmbedding`

- A list of floats representing an embedding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchGetCollaborativeProjectMemoriesResponse`

- Response message for CollaborativeProjectService.BatchGetCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsRequest`

- Request message for ModelService.BatchImportEvaluatedAnnotations
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsResponse`

- Response message for ModelService.BatchImportEvaluatedAnnotations
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchImportModelEvaluationSlicesRequest`

- Request message for ModelService.BatchImportModelEvaluationSlices
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchImportModelEvaluationSlicesResponse`

- Response message for ModelService.BatchImportModelEvaluationSlices
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesOperationMetadata`

- Runtime operation information for MigrationService.BatchMigrateResources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesOperationMetadataPartialResult`

- Represents a partial result in batch migration operation for one MigrateResourceRequest.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesRequest`

- Request message for MigrationService.BatchMigrateResources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesResponse`

- Response message for MigrationService.BatchMigrateResources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchPredictionJob`

- A job that uses a Model to produce predictions on multiple input instances. If predictions for significant portion of the instances fail, the job may finish without attempting predictions for all remaining instances.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchPredictionJobInputConfig`

- Configures the input to BatchPredictionJob. See Model.supported_input_storage_formats for Model's supported input formats, and how instances should be expressed via any of them.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchPredictionJobInstanceConfig`

- Configuration defining how to transform batch prediction input instances to the instances that the Model accepts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchPredictionJobOutputConfig`

- Configures the output of BatchPredictionJob. See Model.supported_output_storage_formats for supported output formats, and how predictions are expressed via any of them.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchPredictionJobOutputInfo`

- Further describes this job's output. Supplements output_config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesOperationMetadata`

- Details of operations that batch reads Feature values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequest`

- Request message for FeaturestoreService.BatchReadFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequestEntityTypeSpec`

- Selects Features of an EntityType to read values of and specifies read settings.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequestPassThroughField`

- Describe pass-through fields in read_instance source.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesResponse`

- Response message for FeaturestoreService.BatchReadFeatureValues.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1BatchReadTensorboardTimeSeriesDataResponse`

- Response message for TensorboardService.BatchReadTensorboardTimeSeriesData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchUpdateCollaborativeProjectMemoriesRequest`

- Request message for CollaborativeProjectService.BatchUpdateCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BatchUpdateCollaborativeProjectMemoriesResponse`

- Response message for CollaborativeProjectService.BatchUpdateCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentRequest`

- Request message for SandboxEnvironmentExecutionService.BidiExecuteSandboxEnvironment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponse`

- Response message for SandboxEnvironmentExecutionService.BidiExecuteSandboxEnvironment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BigQueryDestination`

- The BigQuery location for the output content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BigQueryRequestSet`

- The request set for the evaluation run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BigQueryRequestSetSamplingConfig`

- The sampling config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BigQuerySource`

- The BigQuery location for the input content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BleuInput`

- Input for bleu metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BleuInstance`

- Spec for bleu instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BleuMetricValue`

- Bleu metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BleuResults`

- Results for bleu metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BleuSpec`

- Spec for bleu score metric - calculates the precision of n-grams in the prediction as compared to reference - returns a score ranging between 0 to 1.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Blob`

- A content blob. A Blob contains data of a specific media type. It is used to represent images, audio, and video.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BlurBaselineConfig`

- Config for blur baseline. When enabled, a linear path from the maximally blurred image to the input image is created. Using a blurred baseline instead of zero (black image) is motivated by the BlurIG approach explained here: https://arxiv.org/abs/2004.03383
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BoolArray`

- A list of boolean values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BrowserUse`

- Configuration for browser use.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1Budget`

- Holistic resource caps metered across the entire task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetail`

- Observability snapshot of budget consumption for a Task .
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttribution`

- Per-consumer attribution: which unit of the Task tree incurred the spend.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionRoot`

- The root (owning) Task's own spend.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionSpend`

- A consumer's spend, per Budget dimension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionSubTask`

- A spawned sub-Task's spend.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailConsumption`

- Consumption for one budget dimension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1CacheConfig`

- Config of GenAI caching features. This is a singleton resource.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1A2aPart`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "data": "map<string, any>",
  "filename": "string",
  "mediaType": "string",
  "metadata": "map<string, any>",
  "raw": "string (byte)",
  "text": "string",
  "url": "string"
}
```

### Example `GoogleCloudAiplatformV1beta1A2aPart` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "data": {},
  "filename": "",
  "mediaType": "",
  "metadata": {},
  "raw": "",
  "text": "",
  "url": ""
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1A2aPart` fields

| Field | Type | Description |
|---|---|---|
| `data` | `map<string, any>` | Optional. Structured data content. |
| `filename` | string | Optional. The name of the file, when the part represents a file. |
| `mediaType` | string | Optional. The IANA media type of the content, e.g. "text/plain" or "image/png". |
| `metadata` | `map<string, any>` | Optional. Additional context or parameters related to the part. Extensions can be used to strongly type metadata values for specific use cases. |
| `raw` | string (byte) | Optional. Raw binary content. |
| `text` | string | Optional. Textual content. |
| `url` | string | Optional. A URL pointing to the content. |

### `GoogleCloudAiplatformV1beta1A2aTask` fields

| Field | Type | Description |
|---|---|---|
| `appId` | string | Optional. Agent application which created the task. |
| `artifacts` | `array<GoogleCloudAiplatformV1beta1A2aTaskArtifact>` | Output only. The artifacts produced by the task. |
| `contextId` | string | Optional. A generic identifier for grouping related tasks (e.g., session_id, workflow_id). |
| `createTime` | string (google-datetime) | Output only. The creation timestamp of the task. |
| `expireTime` | string (google-datetime) | Optional. Timestamp of when this task is considered expired. This is \*always\* provided on output, and is calculated based on the `ttl` if set on the request |
| `generation` | string (int64) | Output only. The task generation number. |
| `history` | `array<GoogleCloudAiplatformV1beta1A2aTaskMessage>` | Output only. The history of the task messages. |
| `metadata` | `map<string, any>` | Optional. Arbitrary, user-defined metadata. |
| `name` | string | Identifier. The resource name of the task. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/a2aTasks/{a2a_task}` or `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}` |
| `nextEventSequenceNumber` | string (int64) | Output only. The next event sequence number to be appended to the task. This value starts at 1 and is guaranteed to be monotonically increasing. |
| `output` | GoogleCloudAiplatformV1beta1TaskOutput | Optional. The final output of the task. |
| `state` | string enum | Output only. The state of the task. The state of a new task is SUBMITTED by default. The state of a task can only be updated via AppendA2aTaskEvents API. Values: `STATE_UNSPECIFIED`, `SUBMITTED`, `WORKING`, `COMPLETED`, `CANCELLED`, `FAILED`, `REJECTED`, `INPUT_REQUIRED`, `AUTH_REQUIRED`, `PAUSED`. |
| `status` | GoogleCloudAiplatformV1beta1A2aTaskStatus | Output only. The status of the task, including the state, status message, and timestamp. |
| `statusDetails` | GoogleCloudAiplatformV1beta1TaskStatusDetails | Optional. The status details of the task. |
| `ttl` | string (google-duration) | Optional. Input only. The TTL (Time To Live) for the task. If not set, the task will expire in 24 hours by default. Valid range: (0 seconds, 1000 days\] |
| `updateTime` | string (google-datetime) | Output only. The last update timestamp of the task. |
| `userId` | string | Optional. Task owner user ID. |

### `GoogleCloudAiplatformV1beta1A2aTaskArtifact` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | Required. The unique identifier of the artifact within the task. |
| `description` | string | Optional. A human-readable description of the artifact. |
| `displayName` | string | Optional. The human-readable name of the artifact. |
| `extensions` | `array<string>` | Optional. A2A protocol extensions associated with the artifact. |
| `metadata` | `map<string, any>` | Optional. Additional context or parameters related to the artifact. Extensions can be used to strongly type metadata values for specific use cases. |
| `parts` | `array<GoogleCloudAiplatformV1beta1A2aPart>` | Required. The content parts that make up the artifact. |

### `GoogleCloudAiplatformV1beta1A2aTaskArtifactChange` fields

| Field | Type | Description |
|---|---|---|
| `append` | boolean | Optional. Whether the artifact parts should be appended to an existing artifact rather than replacing it. |
| `artifact` | GoogleCloudAiplatformV1beta1A2aTaskArtifact | Required. The artifact that was added or updated. |
| `lastChunk` | boolean | Optional. Whether this is the last chunk of a streamed artifact. |

### `GoogleCloudAiplatformV1beta1A2aTaskEvent` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the event was created. |
| `eventData` | GoogleCloudAiplatformV1beta1A2aTaskEventData | Required. The data describing the change carried by this event. |
| `generation` | string (int64) | Output only. The generation number of the task after this event is applied. |
| `metadata` | `map<string, any>` | Optional. Additional context or parameters related to the event. Extensions can be used to strongly type metadata values for specific use cases. |

### `GoogleCloudAiplatformV1beta1A2aTaskEventData` fields

| Field | Type | Description |
|---|---|---|
| `artifactChange` | GoogleCloudAiplatformV1beta1A2aTaskArtifactChange | Optional. A change to one of the task's artifacts. |
| `historyAppend` | GoogleCloudAiplatformV1beta1A2aTaskHistoryAppend | Optional. A new message appended to the task history. |
| `metadataChange` | GoogleCloudAiplatformV1beta1A2aTaskMetadataChange | Optional. A change to the task-level metadata. |
| `statusUpdate` | GoogleCloudAiplatformV1beta1A2aTaskStatusUpdate | Optional. An update to the task's state and status message. |

### `GoogleCloudAiplatformV1beta1A2aTaskHistoryAppend` fields

| Field | Type | Description |
|---|---|---|
| `message` | GoogleCloudAiplatformV1beta1A2aTaskMessage | Required. The message to append to the task history. |

### `GoogleCloudAiplatformV1beta1A2aTaskMessage` fields

| Field | Type | Description |
|---|---|---|
| `extensions` | `array<string>` | Optional. A2A protocol extensions associated with the message. |
| `messageId` | string | Required. The unique identifier of the message. |
| `metadata` | `map<string, any>` | Optional. Additional context or parameters related to the message. Extensions can be used to strongly type metadata values for specific use cases. |
| `parts` | `array<GoogleCloudAiplatformV1beta1A2aPart>` | Required. The content parts that make up the message. |
| `referenceTaskIds` | `array<string>` | Optional. The IDs of other tasks referenced by this message. |
| `role` | string enum | Required. The role of the sender of the message. Values: `ROLE_UNSPECIFIED`, `ROLE_USER`, `ROLE_AGENT`. |

### `GoogleCloudAiplatformV1beta1A2aTaskMetadataChange` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | `map<string, any>` | Required. The complete task metadata after the change. |
| `updateMask` | string (google-fieldmask) | Optional. A field mask indicating which metadata paths changed. If unset, all fields are updated. |

### `GoogleCloudAiplatformV1beta1A2aTaskStatus` fields

| Field | Type | Description |
|---|---|---|
| `message` | GoogleCloudAiplatformV1beta1A2aTaskMessage | Output only. The status message associated with the state. |
| `state` | string enum | Output only. The current state of the task. Values: `STATE_UNSPECIFIED`, `TASK_STATE_SUBMITTED`, `TASK_STATE_WORKING`, `TASK_STATE_COMPLETED`, `TASK_STATE_FAILED`, `TASK_STATE_CANCELED`, `TASK_STATE_INPUT_REQUIRED`, `TASK_STATE_REJECTED`, `TASK_STATE_AUTH_REQUIRED`. |
| `timestamp` | string (google-datetime) | Output only. The time at which the state was set. |

### `GoogleCloudAiplatformV1beta1A2aTaskStatusUpdate` fields

| Field | Type | Description |
|---|---|---|
| `message` | GoogleCloudAiplatformV1beta1A2aTaskMessage | Optional. The status message associated with the state change. |
| `state` | string enum | Required. The new state of the task. Values: `STATE_UNSPECIFIED`, `TASK_STATE_SUBMITTED`, `TASK_STATE_WORKING`, `TASK_STATE_COMPLETED`, `TASK_STATE_FAILED`, `TASK_STATE_CANCELED`, `TASK_STATE_INPUT_REQUIRED`, `TASK_STATE_REJECTED`, `TASK_STATE_AUTH_REQUIRED`. |
| `timestamp` | string (google-datetime) | Optional. The time at which the status change occurred. |

### `GoogleCloudAiplatformV1beta1AcceptPublisherModelEulaRequest` fields

| Field | Type | Description |
|---|---|---|
| `publisherModel` | string | Required. The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisher_model}`, or `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}` |

### `GoogleCloudAiplatformV1beta1AcquireEnvironmentControlRequest` fields

| Field | Type | Description |
|---|---|---|
| `connectionId` | string | Required. The live view connection that takes the browser, from SendEnvironmentSdpOfferResponse.connection_id. |

### `GoogleCloudAiplatformV1beta1ActivateOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Common part of operation metadata. |

### `GoogleCloudAiplatformV1beta1ActiveLearningConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxDataItemCount` | string (int64) | Max number of human labeled DataItems. |
| `maxDataItemPercentage` | integer (int32) | Max percent of total DataItems for human labeling. |
| `sampleConfig` | GoogleCloudAiplatformV1beta1SampleConfig | Active learning data sampling config. For every active learning labeling iteration, it will select a batch of data based on the sampling strategy. |
| `trainingConfig` | GoogleCloudAiplatformV1beta1TrainingConfig | CMLE training config. For every active learning labeling iteration, system will train a machine learning model on CMLE. The trained model will be used by data sampling algorithm to select DataItems. |

### `GoogleCloudAiplatformV1beta1AddArtifactRequest` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProject` | string | Optional. The collaborative project to link the file to. Format: projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Exactly one of `task` and `collaborative_project` must be set. |
| `linkJsonMetadata` | GoogleCloudAiplatformV1beta1LinkJsonMetadata | Required. The linked entity, stored as its `.link.json` file. |
| `task` | string | Optional. The task to link the file to. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} Exactly one of `task` and `collaborative_project` must be set. |

### `GoogleCloudAiplatformV1beta1AddArtifactResponse` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | The ID of the added artifact. |

### `GoogleCloudAiplatformV1beta1AddContextArtifactsAndExecutionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<string>` | The resource names of the Artifacts to attribute to the Context. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` |
| `executions` | `array<string>` | The resource names of the Executions to associate with the Context. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |

### `GoogleCloudAiplatformV1beta1AddContextChildrenRequest` fields

| Field | Type | Description |
|---|---|---|
| `childContexts` | `array<string>` | The resource names of the child Contexts. |

### `GoogleCloudAiplatformV1beta1AddExecutionEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1Event>` | The Events to create and add. |

### `GoogleCloudAiplatformV1beta1AddTrialMeasurementRequest` fields

| Field | Type | Description |
|---|---|---|
| `measurement` | GoogleCloudAiplatformV1beta1Measurement | Required. The measurement to be added to a Trial. |

### `GoogleCloudAiplatformV1beta1Agent` fields

| Field | Type | Description |
|---|---|---|
| `agentIdentity` | GoogleCloudAiplatformV1beta1AgentIdentity | Optional. Immutable. The identity configuration of the agent. Immutable: the agent's own identity determines the A2 (CoWorker) archetype and the minted SPIFFE, so it cannot change after creation (no A1<->A2 transition). |
| `aiApplication` | string | Output only. The resource name of the AI Application provisioned for this agent. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}`. |
| `allowedTeammates` | GoogleCloudAiplatformV1beta1AllowedTeammates | Optional. The identities this agent is allowed to contact outbound (for example over Gmail or Chat). Stored on the agent and always returned by `GetAgent`; see the field comments on `AllowedTeammates`. |
| `base_agent` | string | Required. Immutable. The base agent for the agent. Supported values: \* `antigravity-preview-05-2026` Immutable: `UpdateAgent` rejects a change, including clearing it. The kind of agent this is gets derived from this field when the agent is created and is recorded then; nothing recomputes it afterwards, so a later change would leave the agent described as one kind and behaving as another. Create a new agent instead. |
| `base_environment` | any | Optional. The base environment configuration for the agent. Valid types: \* A string value for the environment ID, or `remote` for the default. \* A struct value for the `environment_config`. |
| `created` | string (google-datetime) | Output only. The time the agent was created. |
| `description` | string | Optional. The description of the agent. |
| `effectiveIdentity` | string | Output only. The resolved Agent Identity (SPIFFE principal) of the agent. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Immutable. Customer-managed encryption key spec for an Agent. If set, this agent's user data will be secured by this key; if not set, it is secured by a Google-managed key. Cannot be changed after the agent is created. |
| `id` | string | Immutable. The user-specified ID for the agent. This ID becomes the final component of the agent resource name. If not provided, Vertex AI will generate a value for this ID. The ID can be up to 63 characters and must match the regular expression `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |
| `memoryConfig` | GoogleCloudAiplatformV1beta1AgentMemoryConfig | Optional. Memory settings for the agent. |
| `metadata` | `map<string, string>` | Optional. The metadata for the agent. |
| `modelConfig` | GoogleCloudAiplatformV1beta1AgentModelConfig | Optional. Model configuration for the agent. When set, tasks running under this agent default to this model configuration if they do not specify their own. |
| `name` | string | Identifier. The resource name of the agent. Format: `projects/{project}/locations/{location}/agents/{agent}`. |
| `object` | string | Output only. The object type of the resource. For agents, the value is `agent`. |
| `observabilityConfig` | GoogleCloudAiplatformV1beta1ObservabilityConfig | Optional. Observability settings for this agent's sessions. |
| `owner` | GoogleCloudAiplatformV1beta1Principal | Optional. The human owner (principal) the agent acts on behalf of (A1 Personal). Mutable by design: ownership is meant to be reassignable (e.g. by an admin). On create an A1 (Personal) agent may omit it and the control plane defaults it to the caller; an A2 (CoWorker) agent must set it explicitly. `owner.id` must be an \*obfuscated\* Gaia id. A raw Gaia id is rejected with INVALID_ARGUMENT naming the rule -- both forms are strings of decimal digits, so the surface would otherwise have two indistinguishable spellings of one identity. Not yet: `UpdateAgent` currently rejects a change to this field. The control plane authorizes every agent method against the owner Gaia id it persists internally at create time, and the update path does not maintain that copy — so a field write here would move the reported owner without moving the one access control uses. The guard comes out once reassignment moves both, along with the Workspace identity provisioned under the owner. |
| `persona` | GoogleCloudAiplatformV1beta1Persona | Optional. The persona (presentation) of the agent. Mutable: presentation only, not an archetype-derivation signal. |
| `status` | GoogleCloudAiplatformV1beta1AgentStatus | Optional. The current operational state of the agent. |
| `system_instruction` | string | Optional. The instructions for the agent to follow. These instructions are passed to the LLM as a system instruction. |
| `tools` | `array<GoogleCloudAiplatformV1beta1AgentTool>` | Optional. The tools available to the agent. |
| `updated` | string (google-datetime) | Output only. The time the agent was last updated. |

### `GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScope` fields

| Field | Type | Description |
|---|---|---|
| `autoEnroll` | boolean | Optional. When `true`, newly discovered agents that share log and observability buckets with this scope are automatically enrolled as `ACTIVE` MonitoredAgents, up to the project's monitored agent quota. When `false`, newly discovered agents are added as `DISABLED` MonitoredAgents, and you must enable them explicitly through MonitoredAgent operations. |
| `displayName` | string | Optional. User-provided display name of the AgentAnomalyDetectionScope. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Immutable. Specifies the customer-managed encryption key spec for a Scope. If set, this Scope and all sub-resources will be secured by this key. The key is immutable after the Scope is created and must be a multi-region (`us` or `eu`) key in the same region as the Scope. |
| `logBuckets` | `array<string>` | Required. Customer-owned Cloud Logging bucket resource names attached to this scope. Specify exactly one bucket, in the same project as this scope. Format: `projects/{project}/locations/{location}/buckets/{bucket}`. |
| `name` | string | Identifier. The resource name of the AgentAnomalyDetectionScope. Format: `projects/{project}/locations/{location}/agentAnomalyDetectionScopes/{agent_anomaly_detection_scope}` |
| `observabilityBuckets` | `array<string>` | Required. Customer-owned Cloud Observability datasets attached to this scope. Each value is the resource name of a dataset in an Observability bucket, such as the `Spans` dataset in the `_Trace` bucket. Specify exactly one dataset, in the same project as this scope. Format: `projects/{project}/locations/{location}/buckets/{bucket}/datasets/{dataset}`. |
| `state` | string enum | Output only. The lifecycle state of the scope. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `FAILED`, `UPDATING`. |

### `GoogleCloudAiplatformV1beta1AgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Required. Unique identifier of the agent. This ID is used to refer to this agent, e.g., in AgentEvent.author, or in the `sub_agents` field. It must be unique within the `agents` map. |
| `agentType` | string | Optional. The type or class of the agent (e.g., "LlmAgent", "RouterAgent", "ToolUseAgent"). Useful for the autorater to understand the expected behavior of the agent. |
| `description` | string | Optional. A high-level description of the agent's role and responsibilities. Critical for evaluating if the agent is routing tasks correctly. |
| `instruction` | string | Optional. Provides instructions for the LLM model, guiding the agent's behavior. Can be static or dynamic. Dynamic instructions can contain placeholders like {variable_name} that will be resolved at runtime using the `AgentEvent.state_delta` field. |
| `subAgents` | `array<string>` | Optional. The list of valid agent IDs that this agent can delegate to. This defines the directed edges in the multi-agent system graph topology. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. The list of tools available to this agent. |

### `GoogleCloudAiplatformV1beta1AgentData` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `map<string, GoogleCloudAiplatformV1beta1AgentConfig>` | Optional. A map containing the static configurations for each agent in the system. Key: agent_id (matches the `author` field in events). Value: The static configuration of the agent. |
| `turns` | `array<GoogleCloudAiplatformV1beta1ConversationTurn>` | Optional. A chronological list of conversation turns. Each turn represents a logical execution cycle (e.g., User Input -> Agent Response). |

### `GoogleCloudAiplatformV1beta1AgentEvent` fields

| Field | Type | Description |
|---|---|---|
| `activeTools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. The list of tools that were active/available to the agent at the time of this event. This overrides the `AgentConfig.tools` if set. |
| `author` | string | Required. The ID of the agent or entity that generated this event. Use "user" to denote events generated by the end-user. |
| `content` | GoogleCloudAiplatformV1beta1Content | Required. The content of the event (e.g., text response, tool call, tool response). |
| `eventTime` | string (google-datetime) | Optional. The timestamp when the event occurred. |
| `stateDelta` | `map<string, any>` | Optional. The change in the session state caused by this event. This is a key-value map of fields that were modified or added by the event. |

### `GoogleCloudAiplatformV1beta1AgentIdentity` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. The email address representing the agent's principal identity. For Google Workspace agents, the email should be on a verified customer domain. |
| `gaiaId` | string | Output only. The agent's own obfuscated Gaia id. Set only for an A2 (CoWorker) agent, which is the only kind that has a first-class Gaia account of its own. An A1 (Personal) agent has no `AgentIdentity` at all: it acts on behalf of its owner, so the identity it runs as is `Agent.owner`, and there is no separate Gaia account to name. Populated asynchronously once the agent identity is provisioned, so it may be absent from the `CreateAgent` LRO response and present on `GetAgent`/`ListAgents`. |
| `tenant` | GoogleCloudAiplatformV1beta1Tenant | Optional. The tenant / customer context under which this agent runs. For Google Workspace , this is the obfuscated Customer ID (e.g. "C0123abcd"). |

### `GoogleCloudAiplatformV1beta1AgentMemoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableMemory` | boolean | Optional. If true, memory is disabled for the agent as a whole: across every task it runs, the agent neither reads existing memories into the prompt nor forms new ones. Memory is on by default, and this is the setting that wins. A task may turn memory off for itself alone with `TaskSpec.scope.memory_config.disable_memory`, but cannot turn it back on while this is true; the two are OR'ed. This level wins because it is the mutable one. Turning it on has to cover the tasks that already exist, whose stored specs still say whatever they were created with, so the agent's current value is re-applied every time a session opens, including on a resume. Memories already stored are retained and stay readable by the agent's users; this governs only whether the agent can access and modify them. |

### `GoogleCloudAiplatformV1beta1AgentModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Optional. Publisher model resource name (an `aiplatform.googleapis.com/PublisherModel`) of the form "publishers/{publisher}/models/{model}", e.g. "publishers/anthropic/models/claude-opus-4-8" or "publishers/google/models/gemini-3-flash". Empty means the agent's default gemini model. |
| `temperature` | number (float) | Optional. Sampling temperature for the model's generation config (valid range (0.0, 2.0\]); a value outside that range leaves the backend default standing. |

### `GoogleCloudAiplatformV1beta1AgentResource` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Required. The resource name or identifier of the agent to monitor. The format depends on `agent_type`: \* `REASONING_ENGINE`: `//aiplatform.googleapis.com/projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` \* `CLOUD_RUN_SERVICE`: the full resource name of the Cloud Run service, `//run.googleapis.com/projects/{project}/locations/{location}/services/{service}` \* `GKE_WORKLOAD`: the full resource name of the Google Kubernetes Engine cluster followed by the agent's OpenTelemetry `service.name`, `//container.googleapis.com/projects/{project}/locations/{location}/clusters/{cluster}/{service}`. For a zonal cluster, `zones/{zone}` replaces `locations/{location}`. Some names end in `k8s/namespaces/{namespace}/apps/deployments/{deployment}` instead of `{service}`. \* `GCE_INSTANCE`: the full resource name of the Compute Engine instance followed by the agent's OpenTelemetry `service.name`, `//compute.googleapis.com/projects/{project}/zones/{zone}/instances/{instance}/{service}`, where `{instance}` is the numeric instance ID. \* `AWS` and `AZURE`: an identifier built from the agent's OpenTelemetry resource attributes, usually `{platform}:{account}:{region}:{name}`. `{platform}` is the `cloud.platform` value. `{account}` is `cloud.account.id`, or the ID of the Google Cloud project that receives the telemetry if `cloud.account.id` isn't set. `{region}` is `cloud.region`. `{name}` is `faas.name`, or the Kubernetes cluster name followed by `/k8s/namespaces/{namespace}/apps/deployments/{deployment}` or `/{service}`. For example, `aws_lambda:123456789012:us-east-2:inventory-agent`. \* `AGENT_TYPE_OTHER`: a stable identifier for the agent, such as the full resource name of its runtime or its OpenTelemetry `service.name`. |
| `agentFramework` | string enum | Optional. The framework used to build the agent, orthogonal to the runtime `agent_type`. Values: `AGENT_FRAMEWORK_UNSPECIFIED`, `ADK`. |
| `agentType` | string enum | Required. The runtime type of the agent. Values: `AGENT_TYPE_UNSPECIFIED`, `REASONING_ENGINE`, `CLOUD_RUN_SERVICE`, `GKE_WORKLOAD`, `GCE_INSTANCE`, `AGENT_TYPE_OTHER`, `AWS`, `AZURE`. |
| `location` | string | Output only. The region of the agent resource: a Google Cloud location (for example, `us-central1`), or for an `AWS` or `AZURE` agent, the region in that cloud (for example, `us-east-2`). |

### `GoogleCloudAiplatformV1beta1AgentResponseCustomization` fields

| Field | Type | Description |
|---|---|---|
| `denialMessage` | string | Optional. Custom message shown to the end user when the policy check results in a denial. Use this to explain the rationale to the user. Max 1000 characters. |

### `GoogleCloudAiplatformV1beta1AgentStatus` fields

| Field | Type | Description |
|---|---|---|
| `deleteTime` | string (google-datetime) | Output only. The time at which the agent was soft-deleted. |
| `state` | string enum | Optional. The current state of the agent. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `SUSPENDED`, `ARCHIVED`, `DELETED`, `PROVISIONING`. |
| `suspensionReason` | GoogleCloudAiplatformV1beta1AgentStatusSuspensionReason | Output only. Context about the current active suspension. |

### `GoogleCloudAiplatformV1beta1AgentStatusSuspensionReason` fields

| Field | Type | Description |
|---|---|---|
| `reason` | string enum | Output only. The reason for the current suspension. Values: `REASON_UNSPECIFIED`, `ABUSE`, `ADMIN`, `USER_INITIATED`. |
| `suspensionTime` | string (google-datetime) | Output only. The time when the current suspension was applied. |

### `GoogleCloudAiplatformV1beta1AgentTool` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `map<string, string>` | Optional. Not used; the tool is resolved from `name` via Agent Registry. |
| `name` | string | Optional. The tool's Google Cloud resource name, used to resolve the tool. Applicable when `type` is `mcp_server` or `endpoint` (a tool registered in Agent Registry), for example `projects/{project}/locations/{location}/.../mcpServers/{id}` or `projects/{project}/locations/{location}/.../endpoints/{id}`. |
| `type` | string | Required. The type of the tool. Supported types: \* `audio_generation` \* `endpoint` \* `google_search` \* `image_generation` \* `mcp_server` \* `speech_generation` \* `url_context` \* `video_generation` |
| `url` | string | Optional. The runtime reference is resolved from `name` via Agent Registry (`GetMcpServer` / `GetEndpoint`), so this is not required. |

### `GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentAggregates` | `array<GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponseAgentAggregate>` | Aggregated statistics — exactly one entry per unique MonitoredAgent matched by the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `summary` | GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseViewSummary | Overall summary across every MonitoredAgent included in the response. |

### `GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponseAgentAggregate` fields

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
| `severities` | `map<string, GoogleCloudAiplatformV1beta1AnalyzedSessionSeveritySummary>` | Map of severity level (string representation of Severity) to detector summaries aggregated across all sessions for this agent. The key is the string representation of Severity enum: "SEVERITY_UNSPECIFIED", "SEVERITY_CRITICAL", "SEVERITY_HIGH", "SEVERITY_MEDIUM", "SEVERITY_LOW". |
| `totalSessionsCount` | integer (int32) | The number of analyzed sessions for this agent matched by the request. |

### `GoogleCloudAiplatformV1beta1AggregationOutput` fields

| Field | Type | Description |
|---|---|---|
| `aggregationResults` | `array<GoogleCloudAiplatformV1beta1AggregationResult>` | One AggregationResult per metric. |
| `dataset` | GoogleCloudAiplatformV1beta1EvaluationDataset | The dataset used for evaluation & aggregation. |

### `GoogleCloudAiplatformV1beta1AggregationResult` fields

| Field | Type | Description |
|---|---|---|
| `aggregationMetric` | string enum | Aggregation metric. Values: `AGGREGATION_METRIC_UNSPECIFIED`, `AVERAGE`, `MODE`, `STANDARD_DEVIATION`, `VARIANCE`, `MINIMUM`, `MAXIMUM`, `MEDIAN`, `PERCENTILE_P90`, `PERCENTILE_P95`, `PERCENTILE_P99`. |
| `bleuMetricValue` | GoogleCloudAiplatformV1beta1BleuMetricValue | Results for bleu metric. |
| `customCodeExecutionResult` | GoogleCloudAiplatformV1beta1CustomCodeExecutionResult | Result for code execution metric. |
| `exactMatchMetricValue` | GoogleCloudAiplatformV1beta1ExactMatchMetricValue | Results for exact match metric. |
| `pairwiseMetricResult` | GoogleCloudAiplatformV1beta1PairwiseMetricResult | Result for pairwise metric. |
| `pointwiseMetricResult` | GoogleCloudAiplatformV1beta1PointwiseMetricResult | Result for pointwise metric. |
| `rougeMetricValue` | GoogleCloudAiplatformV1beta1RougeMetricValue | Results for rouge metric. |

### `GoogleCloudAiplatformV1beta1AllowedTeammates` fields

| Field | Type | Description |
|---|---|---|
| `teammates` | `array<GoogleCloudAiplatformV1beta1Teammate>` | Optional. The teammates the agent is permitted to contact. At most 500. OUTPUT: always returned. An empty list means the agent has no teammates, not that the field went unread. INPUT: the complete desired set, not a delta -- teammates absent from it are removed. The backing roster is updated asynchronously and best-effort after the write returns, so it may briefly lag what `GetAgent` reports. What the agent is actually able to reach follows the roster, not this field, until the two converge. |

### `GoogleCloudAiplatformV1beta1AnalyzedInvocation` fields

| Field | Type | Description |
|---|---|---|
| `assessment` | GoogleCloudAiplatformV1beta1Assessment | Output only. The assessment of the invocation. |
| `invocationId` | string | Output only. The invocation ID. |
| `invocationState` | string enum | Output only. The state of the invocation. Values: `INVOCATION_STATE_UNSPECIFIED`, `INVOCATION_STATE_ANOMALOUS`, `INVOCATION_STATE_NOT_ANOMALOUS`. |
| `name` | string | Identifier. The resource name of the AnalyzedInvocation. |

### `GoogleCloudAiplatformV1beta1AnalyzedSession` fields

| Field | Type | Description |
|---|---|---|
| `agentDisplayName` | string | Output only. The human-readable display name of the MonitoredAgent that owns this session. May be empty when the session's agent is not enrolled as a MonitoredAgent; the `agent_resource_name` is always present and can be used as a fallback identifier. |
| `agentResourceName` | string | Output only. The resource name or identifier of the agent that ran this session. Matches `AgentResource.agent` on the corresponding `MonitoredAgent`, so the format depends on that agent's `AgentResource.agent_type`. For the format of each agent type, see AgentResource.agent. |
| `agentState` | string enum | Output only. The current enablement state of the MonitoredAgent that owns this session (for example, ACTIVE, DISABLED, or ENABLING). Defaults to ENABLEMENT_STATE_UNSPECIFIED when the agent is not enrolled or its state is unknown. Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ACTIVE`, `ENABLING`, `DISABLED`. |
| `agentType` | string enum | Output only. The runtime that the agent which ran this session is hosted on (for example, `CLOUD_RUN_SERVICE`). `AGENT_TYPE_UNSPECIFIED` means the runtime is unknown to this service -- the agent is not enrolled as a `MonitoredAgent`, or was enrolled before its runtime was recorded. That is distinct from `AGENT_TYPE_OTHER`, which means the runtime is known and is not one of the other enumerated runtimes. Values: `AGENT_TYPE_UNSPECIFIED`, `REASONING_ENGINE`, `CLOUD_RUN_SERVICE`, `GKE_WORKLOAD`, `GCE_INSTANCE`, `AGENT_TYPE_OTHER`, `AWS`, `AZURE`. |
| `assessment` | GoogleCloudAiplatformV1beta1Assessment | Output only. Overall security assessment. Populated only in FULL view. |
| `createTime` | string (google-datetime) | Output only. The creation time of the session. |
| `latestAnalyzedTime` | string (google-datetime) | Output only. The latest analyzed time of the session. |
| `location` | string | Output only. The region of the agent that ran this session, in the same form as `AgentResource.location` (for example, `us-central1`). Empty when the agent is not enrolled or its location is unknown. |
| `name` | string | Identifier. The resource name of the AnalyzedSession. |
| `sessionId` | string | Output only. The session ID. |
| `sessionState` | string enum | Output only. The state of the session. Values: `SESSION_STATE_UNSPECIFIED`, `SESSION_STATE_UNANALYZED`, `SESSION_STATE_NOT_FLAGGED`, `SESSION_STATE_FLAGGED`, `SESSION_STATE_LLM_UNFLAGGED`. |
| `severities` | `map<string, GoogleCloudAiplatformV1beta1AnalyzedSessionSeveritySummary>` | Output only. Map of the detectors that flagged this session, grouped by severity. The key is the string representation of `Severity`. Populated only for flagged sessions, in both views. In AgentAnomalyDetectionService.ListAnalyzedSessions responses, the map holds only the session's highest severity. |
| `userId` | string | Output only. The user ID. |

### `GoogleCloudAiplatformV1beta1AnalyzedSessionSeveritySummary` fields

| Field | Type | Description |
|---|---|---|
| `detectorDisplayNames` | `map<string, string>` | Output only. The display names of the customer-defined detectors in `detector_ids`, keyed by detector ID. A detector ID with no entry -- a Google-managed detector, or a customer-defined detector that has since been deleted -- has no display name. |
| `detectorIds` | `array<string>` | The list of detectors summaries for this severity level. |
| `sessionsCount` | integer (int32) | Output only. The number of distinct sessions whose maximum severity equals `severity_level`. Each session is counted in exactly one bucket (its highest severity). Scope depends on where this appears: a global count on `AggregateAnalyzedSessionsResponse.summary`, per-agent on `agent_aggregates` entries, and page-scoped on `ListAnalyzedSessionsResponse`. |
| `severityLevel` | string enum | The severity level of the detector. Values: `SEVERITY_UNSPECIFIED`, `SEVERITY_LOW`, `SEVERITY_MEDIUM`, `SEVERITY_HIGH`, `SEVERITY_CRITICAL`. |

### `GoogleCloudAiplatformV1beta1Annotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationSource` | GoogleCloudAiplatformV1beta1UserActionReference | Output only. The source of the Annotation. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Annotation was created. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Annotations. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Annotation(System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. Following system labels exist for each Annotation: \* "aiplatform.googleapis.com/annotation_set_name": optional, name of the UI's annotation set this Annotation belongs to. If not set, the Annotation is not visible in the UI. \* "aiplatform.googleapis.com/payload_schema": output only, its value is the payload_schema's title. |
| `name` | string | Output only. Resource name of the Annotation. |
| `payload` | any | Required. The schema of the payload can be found in payload_schema. |
| `payloadSchemaUri` | string | Required. Google Cloud Storage URI points to a YAML file describing payload. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). The schema files that can be used here are found in gs://google-cloud-aiplatform/schema/dataset/annotation/, note that the chosen schema must be consistent with the parent Dataset's metadata. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Annotation was last updated. |

### `GoogleCloudAiplatformV1beta1AnnotationSpec` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this AnnotationSpec was created. |
| `displayName` | string | Required. The user-defined name of the AnnotationSpec. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `name` | string | Output only. Resource name of the AnnotationSpec. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when AnnotationSpec was last updated. |

### `GoogleCloudAiplatformV1beta1ApiAuth` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudAiplatformV1beta1ApiAuthApiKeyConfig | The API secret. |

### `GoogleCloudAiplatformV1beta1ApiAuthApiKeyConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecretVersion` | string | Required. The SecretManager secret version resource name storing API key. e.g. projects/{project}/secrets/{secret}/versions/{version} |
| `apiKeyString` | string | The API key string. Either this or `api_key_secret_version` must be set. |

### `GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1A2ATaskRecordEvent>` | Required. The events to append to the task. |
| `generation` | string (int64) | Optional. The current task generation. At least one of `sequence_number` or `generation` must be positive. |
| `sequenceNumber` | string (int64) | Optional. The current task sequence number. At least one of `sequence_number` or `generation` must be positive. |

### `GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generation` | string (int64) | Task generation matching the last event |
| `sequenceNumber` | string (int64) | Task sequence number matching the last event. |

### `GoogleCloudAiplatformV1beta1AppendA2aTaskEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1A2aTaskEvent>` | Optional. The events to append. Used only if the parent is a TaskStore. |
| `generation` | string (int64) | Optional. The current task generation. |
| `taskEvents` | `array<GoogleCloudAiplatformV1beta1TaskEvent>` | Required. The events to append. The number of events to append must be less than or equal to 100. Otherwise, an exception will be thrown. Used only if the parent is a ReasoningEngine. |

### `GoogleCloudAiplatformV1beta1AppendA2aTaskEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generation` | string (int64) | Task generation matching the last event |

### `GoogleCloudAiplatformV1beta1Artifact` fields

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

### `GoogleCloudAiplatformV1beta1ArtifactTypeSchema` fields

| Field | Type | Description |
|---|---|---|
| `instanceSchema` | string | Contains a raw YAML string, describing the format of the properties of the type. |
| `schemaTitle` | string | The name of the type. The format of the title must be: `.`. Examples: - `aiplatform.Model` - `acme.CustomModel` When this field is set, the type must be pre-registered in the MLMD store. |
| `schemaUri` | string | Points to a YAML file stored on Cloud Storage describing the format. Deprecated. Use PipelineArtifactTypeSchema.schema_title or PipelineArtifactTypeSchema.instance_schema instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `schemaTitle` (`schema_title` in the description), `instanceSchema` (`instance_schema` in the description). |
| `schemaVersion` | string | The schema version of the artifact. If the value is not set, it defaults to the latest version in the system. |

### `GoogleCloudAiplatformV1beta1ArtifactsUpdateEvent` fields

| Field | Type | Description |
|---|---|---|
| `callId` | string | The ID of the tool call whose result reported the changes: its `tool_call` step's `id`, and its `tool_result` step's `call_id` when the tool has one. Empty for changes no tool call reported: those of a step that is not a tool call or did not finish, those a background process made after the turn's last tool call, and those of a subagent's steps. |
| `changes` | `array<GoogleCloudAiplatformV1beta1ArtifactsUpdateEventFileChange>` | The changed files, in the order each was first changed. Lists at most a fixed number of files; `omitted_count` counts the rest. |
| `omittedCount` | integer (int32) | How many more files changed than `changes` lists. |

### `GoogleCloudAiplatformV1beta1ArtifactsUpdateEventFileChange` fields

| Field | Type | Description |
|---|---|---|
| `oldPath` | string | For `RENAMED`, the absolute path the file had before. Unset otherwise. |
| `operation` | string enum | What happened to the file. Values: `OPERATION_UNSPECIFIED`, `CREATED`, `MODIFIED`, `DELETED`, `RENAMED`. |
| `path` | string | The file's absolute path, as in `TaskArtifactFile.path`, e.g. "/workspace/report.md". Always under "/workspace", and can be passed as-is to `ArtifactService.DownloadArtifact`. For `RENAMED`, its new path. |
| `sizeBytes` | string (int64) | The file's size in bytes when the change was reported. Unset for `DELETED`, and when the size is not known. |

### `GoogleCloudAiplatformV1beta1AskContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1beta1RagQuery | Required. Single RAG retrieve query. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. The tools to use for AskContexts. |

### `GoogleCloudAiplatformV1beta1AskContextsResponse` fields

| Field | Type | Description |
|---|---|---|
| `contexts` | GoogleCloudAiplatformV1beta1RagContexts | The contexts of the query. |
| `response` | string | The Retrieval Response. |

### `GoogleCloudAiplatformV1beta1AssembleDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `geminiRequestReadConfig` | GoogleCloudAiplatformV1beta1GeminiRequestReadConfig | Optional. The read config for the dataset. |

### `GoogleCloudAiplatformV1beta1AssessDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `batchPredictionResourceUsageAssessmentConfig` | GoogleCloudAiplatformV1beta1AssessDataRequestBatchPredictionResourceUsageAssessmentConfig | Optional. Configuration for the batch prediction resource usage assessment. |
| `batchPredictionValidationAssessmentConfig` | GoogleCloudAiplatformV1beta1AssessDataRequestBatchPredictionValidationAssessmentConfig | Optional. Configuration for the batch prediction validation assessment. |
| `geminiRequestReadConfig` | GoogleCloudAiplatformV1beta1GeminiRequestReadConfig | Optional. The Gemini request read config for the dataset. |
| `tuningResourceUsageAssessmentConfig` | GoogleCloudAiplatformV1beta1AssessDataRequestTuningResourceUsageAssessmentConfig | Optional. Configuration for the tuning resource usage assessment. |
| `tuningValidationAssessmentConfig` | GoogleCloudAiplatformV1beta1AssessDataRequestTuningValidationAssessmentConfig | Optional. Configuration for the tuning validation assessment. |

### `GoogleCloudAiplatformV1beta1AssessDataRequestBatchPredictionResourceUsageAssessmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Required. The name of the model used for batch prediction. |

### `GoogleCloudAiplatformV1beta1AssessDataRequestBatchPredictionValidationAssessmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Required. The name of the model used for batch prediction. |

### `GoogleCloudAiplatformV1beta1AssessDataRequestTuningResourceUsageAssessmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Required. The name of the model used for tuning. |

### `GoogleCloudAiplatformV1beta1AssessDataRequestTuningValidationAssessmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `datasetUsage` | string enum | Required. The dataset usage (e.g. training/validation). Values: `DATASET_USAGE_UNSPECIFIED`, `SFT_TRAINING`, `SFT_VALIDATION`. |
| `modelName` | string | Required. The name of the model used for tuning. |

### `GoogleCloudAiplatformV1beta1Assessment` fields

| Field | Type | Description |
|---|---|---|
| `detectorFindings` | `array<GoogleCloudAiplatformV1beta1AssessmentDetectorFinding>` | The list of detector findings. |

### `GoogleCloudAiplatformV1beta1AssessmentDetectorFinding` fields

| Field | Type | Description |
|---|---|---|
| `detectorId` | string | The detector ID. |
| `displayName` | string | The detector display name. |
| `explanation` | string | The explanation of the finding. |
| `probability` | number (double) | The probability that this finding is an anomaly, in the range \[0.0, 1.0\]. |
| `recommendations` | `array<string>` | The list of recommendations for this detector finding. |
| `severity` | string enum | The severity of the finding. Values: `SEVERITY_UNSPECIFIED`, `SEVERITY_LOW`, `SEVERITY_MEDIUM`, `SEVERITY_HIGH`, `SEVERITY_CRITICAL`. |

### `GoogleCloudAiplatformV1beta1AssignNotebookRuntimeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |
| `progressMessage` | string | A human-readable message that shows the intermediate progress details of NotebookRuntime. |

### `GoogleCloudAiplatformV1beta1AssignNotebookRuntimeRequest` fields

| Field | Type | Description |
|---|---|---|
| `notebookRuntime` | GoogleCloudAiplatformV1beta1NotebookRuntime | Required. Provide runtime specific information (e.g. runtime owner, notebook id) used for NotebookRuntime assignment. |
| `notebookRuntimeId` | string | Optional. User specified ID for the notebook runtime. |
| `notebookRuntimeTemplate` | string | Required. The resource name of the NotebookRuntimeTemplate based on which a NotebookRuntime will be assigned (reuse or create a new one). |

### `GoogleCloudAiplatformV1beta1AsyncQueryReasoningEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputGcsUri` | string | Optional. Input Cloud Storage URI for the Async query. If you are not bringing your own container (BYOC), the content of the file should be a JSON object with an `input` field matching the `input` field of `QueryReasoningEngineRequest` (e.g. `{ "input": { "user_id": "hello", "message":"$QUERY"} }`). For BYOC, the content of the file depends on the the agent application. |
| `outputGcsUri` | string | Optional. Output Cloud Storage URI for the Async query. This contains the final response of the query. |

### `GoogleCloudAiplatformV1beta1AsyncRetrieveContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1beta1RagQuery | Required. Single RAG retrieve query. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. The tools to use for AskContexts. |

### `GoogleCloudAiplatformV1beta1Attribution` fields

| Field | Type | Description |
|---|---|---|
| `approximationError` | number (double) | Output only. Error of feature_attributions caused by approximation used in the explanation method. Lower value means more precise attributions. \* For Sampled Shapley attribution, increasing path_count might reduce the error. \* For Integrated Gradients attribution, increasing step_count might reduce the error. \* For XRAI attribution, increasing step_count might reduce the error. See this introduction for more information. |
| `baselineOutputValue` | number (double) | Output only. Model predicted output if the input instance is constructed from the baselines of all the features defined in ExplanationMetadata.inputs. The field name of the output is determined by the key in ExplanationMetadata.outputs. If the Model's predicted output has multiple dimensions (rank > 1), this is the value in the output located by output_index. If there are multiple baselines, their output values are averaged. |
| `featureAttributions` | any | Output only. Attributions of each explained feature. Features are extracted from the prediction instances according to explanation metadata for inputs. The value is a struct, whose keys are the name of the feature. The values are how much the feature in the instance contributed to the predicted result. The format of the value is determined by the feature's input format: \* If the feature is a scalar value, the attribution value is a floating number. \* If the feature is an array of scalar values, the attribution value is an array. \* If the feature is a struct, the attribution value is a struct. The keys in the attribution value struct are the same as the keys in the feature struct. The formats of the values in the attribution struct are determined by the formats of the values in the feature struct. The ExplanationMetadata.feature_attributions_schema_uri field, pointed to by the ExplanationSpec field of the Endpoint.deployed_models object, points to the schema file that describes the features and their attribution values (if it is populated). |
| `instanceOutputValue` | number (double) | Output only. Model predicted output on the corresponding explanation instance. The field name of the output is determined by the key in ExplanationMetadata.outputs. If the Model predicted output has multiple dimensions, this is the value in the output located by output_index. |
| `outputDisplayName` | string | Output only. The display name of the output identified by output_index. For example, the predicted class name by a multi-classification Model. This field is only populated iff the Model predicts display names as a separate field along with the explained output. The predicted display name must has the same shape of the explained output, and can be located using output_index. |
| `outputIndex` | `array<integer (int32)>` | Output only. The index that locates the explained prediction output. If the prediction output is a scalar value, output_index is not populated. If the prediction output has multiple dimensions, the length of the output_index list is the same as the number of dimensions of the output. The i-th element in output_index is the element index of the i-th dimension of the output vector. Indices start from 0. |
| `outputName` | string | Output only. Name of the explain output. Specified as the key in ExplanationMetadata.outputs. |

### `GoogleCloudAiplatformV1beta1AudioMetadata` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | Optional. The end offset of the audio, relative to the start of the audio stream. |
| `startOffset` | string (google-duration) | Optional. The start offset of the audio, relative to the start of the audio stream. |

### `GoogleCloudAiplatformV1beta1AudioResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `bitRate` | integer (int32) | Optional. Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `delivery` | string enum | Optional. Delivery mode for the generated content. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `mimeType` | string enum | Optional. The MIME type of the audio output. Values: `MIME_TYPE_UNSPECIFIED`, `AUDIO_MP3`, `AUDIO_OGG_OPUS`, `AUDIO_L16`, `AUDIO_WAV`, `AUDIO_ALAW`, `AUDIO_MULAW`. |
| `sampleRate` | integer (int32) | Optional. Sample rate for the generated audio in Hertz. |

### `GoogleCloudAiplatformV1beta1AudioTranscription` fields

| Field | Type | Description |
|---|---|---|
| `speakerLabel` | string | Optional. A label identifying the speaker of this audio segment (e.g. `spk_1`, `spk_2`). Present when `diarization` is set. |
| `text` | string | Required. The transcription text of this audio segment. |
| `words` | `array<GoogleCloudAiplatformV1beta1AudioTranscriptionWordInfo>` | Optional. Detailed word-level transcriptions and timing details. Present when `word_timestamp` is set. |

### `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `adaptationPhrases` | `array<string>` | Optional. Deprecated: Use `custom_vocabulary` instead. A list of phrases to bias the speech recognition model towards. REST JSON field name of the replacement (a separate field with its own type; see its row): `customVocabulary` (`custom_vocabulary` in the description). |
| `customVocabulary` | `array<string>` | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms. |
| `diarization` | boolean | Optional. Configures speaker diarization. |
| `languageAuto` | GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageAuto | Optional. Deprecated: Use top-level `language_codes` instead. The model will detect the language automatically. REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description). |
| `languageCodes` | `array<string>` | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `languageHints` | GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageHints | Optional. Deprecated: Use top-level `language_codes` instead. Specifies one or more languages in the audio. REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description). |
| `mode` | string enum | Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. Values: `MODE_UNSPECIFIED`, `VERBATIM`, `SMART`. |
| `sourceText` | string | Optional. The source text to be edited or rewritten via voice instructions. When provided in `SMART` mode, the model evaluates the audio input against this text and emits the complete replacement text in the candidate response rather than appending to it. |
| `wordTimestamp` | boolean | Optional. Configures word-level timestamp generation. |

### `GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageHints` fields

| Field | Type | Description |
|---|---|---|
| `languageCodes` | `array<string>` | Required. Deprecated: Use top-level `language_codes` instead. BCP-47 language codes. At least one must be specified. |

### `GoogleCloudAiplatformV1beta1AudioTranscriptionWordInfo` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | Optional. End offset in time of the word relative to the start of the audio. |
| `startOffset` | string (google-duration) | Optional. Start offset in time of the word relative to the start of the audio. |
| `word` | string | Required. Transcript of the word. |

### `GoogleCloudAiplatformV1beta1AugmentPromptRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Optional. Input content to augment, only text format is supported for now. |
| `model` | GoogleCloudAiplatformV1beta1AugmentPromptRequestModel | Optional. Metadata of the backend deployed model. |
| `vertexRagStore` | GoogleCloudAiplatformV1beta1VertexRagStore | Optional. Retrieves contexts from the Vertex RagStore. |

### `GoogleCloudAiplatformV1beta1AugmentPromptRequestModel` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Optional. The model that the user will send the augmented prompt for content generation. |
| `modelVersion` | string | Optional. The model version of the backend deployed model. |

### `GoogleCloudAiplatformV1beta1AugmentPromptResponse` fields

| Field | Type | Description |
|---|---|---|
| `augmentedPrompt` | `array<GoogleCloudAiplatformV1beta1Content>` | Augmented prompt, only text format is supported for now. |
| `facts` | `array<GoogleCloudAiplatformV1beta1Fact>` | Retrieved facts from RAG data sources. |

### `GoogleCloudAiplatformV1beta1AuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudAiplatformV1beta1AuthConfigApiKeyConfig | Config for API key auth. |
| `authType` | string enum | Type of auth scheme. Values: `AUTH_TYPE_UNSPECIFIED`, `NO_AUTH`, `API_KEY_AUTH`, `HTTP_BASIC_AUTH`, `GOOGLE_SERVICE_ACCOUNT_AUTH`, `OAUTH`, `OIDC_AUTH`. |
| `googleServiceAccountConfig` | GoogleCloudAiplatformV1beta1AuthConfigGoogleServiceAccountConfig | Config for Google Service Account auth. |
| `httpBasicAuthConfig` | GoogleCloudAiplatformV1beta1AuthConfigHttpBasicAuthConfig | Config for HTTP Basic auth. |
| `oauthConfig` | GoogleCloudAiplatformV1beta1AuthConfigOauthConfig | Config for user oauth. |
| `oidcConfig` | GoogleCloudAiplatformV1beta1AuthConfigOidcConfig | Config for user OIDC auth. |

### `GoogleCloudAiplatformV1beta1AuthConfigApiKeyConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecret` | string | Optional. The name of the SecretManager secret version resource storing the API key. Format: `projects/{project}/secrets/{secrete}/versions/{version}` - If both `api_key_secret` and `api_key_string` are specified, this field takes precedence over `api_key_string`. - If specified, the `secretmanager.versions.access` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified resource. |
| `apiKeyString` | string | Optional. The API key to be used in the request directly. |
| `httpElementLocation` | string enum | Optional. The location of the API key. Values: `HTTP_IN_UNSPECIFIED`, `HTTP_IN_QUERY`, `HTTP_IN_HEADER`, `HTTP_IN_PATH`, `HTTP_IN_BODY`, `HTTP_IN_COOKIE`. |
| `name` | string | Optional. The parameter name of the API key. E.g. If the API request is "https://example.com/act?api_key=", "api_key" would be the parameter name. |

### `GoogleCloudAiplatformV1beta1AuthConfigGoogleServiceAccountConfig` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | string | Optional. The service account that the extension execution service runs as. - If the service account is specified, the `iam.serviceAccounts.getAccessToken` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified service account. - If not specified, the Vertex AI Extension Service Agent will be used to execute the Extension. |

### `GoogleCloudAiplatformV1beta1AuthConfigHttpBasicAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `credentialSecret` | string | Required. The name of the SecretManager secret version resource storing the base64 encoded credentials. Format: `projects/{project}/secrets/{secrete}/versions/{version}` - If specified, the `secretmanager.versions.access` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified resource. |

### `GoogleCloudAiplatformV1beta1AuthConfigOauthConfig` fields

| Field | Type | Description |
|---|---|---|
| `accessToken` | string | Access token for extension endpoint. Only used to propagate token from \[\[ExecuteExtensionRequest.runtime_auth_config\]\] at request time. |
| `serviceAccount` | string | The service account used to generate access tokens for executing the Extension. - If the service account is specified, the `iam.serviceAccounts.getAccessToken` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the provided service account. |

### `GoogleCloudAiplatformV1beta1AuthConfigOidcConfig` fields

| Field | Type | Description |
|---|---|---|
| `idToken` | string | OpenID Connect formatted ID token for extension endpoint. Only used to propagate token from \[\[ExecuteExtensionRequest.runtime_auth_config\]\] at request time. |
| `serviceAccount` | string | The service account used to generate an OpenID Connect (OIDC)-compatible JWT token signed by the Google OIDC Provider (accounts.google.com) for extension endpoint (https://cloud.google.com/iam/docs/create-short-lived-credentials-direct#sa-credentials-oidc). - The audience for the token will be set to the URL in the server url defined in the OpenApi spec. - If the service account is provided, the service account should grant `iam.serviceAccounts.getOpenIdToken` permission to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents). |

### `GoogleCloudAiplatformV1beta1AutomaticResources` fields

| Field | Type | Description |
|---|---|---|
| `maxReplicaCount` | integer (int32) | Immutable. The maximum number of replicas that may be deployed on when the traffic against it increases. If the requested value is too large, the deployment will error, but if deployment succeeds then the ability to scale to that many replicas is guaranteed (barring service outages). If traffic increases beyond what its replicas at maximum may handle, a portion of the traffic will be dropped. If this value is not provided, a no upper bound for scaling under heavy traffic will be assume, though Agent Platform may be unable to scale beyond certain replica number. |
| `minReplicaCount` | integer (int32) | Immutable. The minimum number of replicas that will be always deployed on. If traffic against it increases, it may dynamically be deployed onto more replicas up to max_replica_count, and as traffic decreases, some of these extra replicas may be freed. If the requested value is too large, the deployment will error. |

### `GoogleCloudAiplatformV1beta1AutoraterConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoraterModel` | string | Optional. The fully qualified name of the publisher model or tuned autorater endpoint to use. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Tuned model endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `flipEnabled` | boolean | Optional. Default is true. Whether to flip the candidate and baseline responses. This is only applicable to the pairwise metric. If enabled, also provide PairwiseMetricSpec.candidate_response_field_name and PairwiseMetricSpec.baseline_response_field_name. When rendering PairwiseMetricSpec.metric_prompt_template, the candidate and baseline fields will be flipped for half of the samples to reduce bias. |
| `generationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Optional. Configuration options for model generation and outputs. |
| `samplingCount` | integer (int32) | Optional. Number of samples for each instance in the dataset. If not specified, the default is 4. Minimum value is 1, maximum value is 32. |

### `GoogleCloudAiplatformV1beta1AutoscalingMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricName` | string | Required. The resource metric name. Supported metrics: \* For Online Prediction: \* `aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle` \* `aiplatform.googleapis.com/prediction/online/cpu/utilization` \* `aiplatform.googleapis.com/prediction/online/request_count` \* `pubsub.googleapis.com/subscription/num_undelivered_messages` \* `prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util` \* `prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc` \* `prometheus.googleapis.com/vertex_vllm_num_requests_waiting` |
| `monitoredResourceLabels` | `map<string, string>` | Optional. The Cloud Monitoring monitored resource labels as key value pairs used for metrics filtering. See Cloud Monitoring Labels https://cloud.google.com/monitoring/api/v3/metric-model#generic-label-info |
| `target` | integer (int32) | The target resource utilization in percentage (1% - 100%) for the given metric; once the real usage deviates from the target by a certain percentage, the machine replicas change. The default value is 60 (representing 60%) if not provided. |

### `GoogleCloudAiplatformV1beta1AvroSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1beta1BatchCancelPipelineJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. The names of the PipelineJobs to cancel. A maximum of 32 PipelineJobs can be cancelled in a batch. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}` |

### `GoogleCloudAiplatformV1beta1BatchCancelPipelineJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `pipelineJobs` | `array<GoogleCloudAiplatformV1beta1PipelineJob>` | PipelineJobs cancelled. |

### `GoogleCloudAiplatformV1beta1BatchCreateCollaborativeProjectMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1CreateCollaborativeProjectMemoryRequest>` | Required. The memories to create, 1 to 100, with distinct `collaborative_project_memory.path` values. |

### `GoogleCloudAiplatformV1beta1BatchCreateCollaborativeProjectMemoriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProjectMemories` | `array<GoogleCloudAiplatformV1beta1CollaborativeProjectMemory>` | The created memories, in the order of the requests. |

### `GoogleCloudAiplatformV1beta1BatchCreateFeaturesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Feature. |

### `GoogleCloudAiplatformV1beta1BatchCreateFeaturesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1CreateFeatureRequest>` | Required. The request message specifying the Features to create. All Features must be created under the same parent EntityType / FeatureGroup. The `parent` field in each child request message can be omitted. If `parent` is set in a child request, then the value must match the `parent` value in this request message. |

### `GoogleCloudAiplatformV1beta1BatchCreateFeaturesResponse` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<GoogleCloudAiplatformV1beta1Feature>` | The Features created. |

### `GoogleCloudAiplatformV1beta1BatchCreateRagDataSchemasRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1CreateRagDataSchemaRequest>` | Required. The request messages for VertexRagDataService.CreateRagDataSchema. A maximum of 500 schemas can be created in a batch. |

### `GoogleCloudAiplatformV1beta1BatchCreateRagMetadataRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1CreateRagMetadataRequest>` | Required. The request messages for VertexRagDataService.CreateRagMetadata. A maximum of 500 rag file metadata can be created in a batch. |

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1CreateTensorboardRunRequest>` | Required. The request message specifying the TensorboardRuns to create. A maximum of 1000 TensorboardRuns can be created in a batch. |

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `tensorboardRuns` | `array<GoogleCloudAiplatformV1beta1TensorboardRun>` | The created TensorboardRuns. |

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1CreateTensorboardTimeSeriesRequest>` | Required. The request message specifying the TensorboardTimeSeries to create. A maximum of 1000 TensorboardTimeSeries can be created in a batch. |

### `GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `tensorboardTimeSeries` | `array<GoogleCloudAiplatformV1beta1TensorboardTimeSeries>` | The created TensorboardTimeSeries. |

### `GoogleCloudAiplatformV1beta1BatchDedicatedResources` fields

| Field | Type | Description |
|---|---|---|
| `flexStart` | GoogleCloudAiplatformV1beta1FlexStart | Optional. Immutable. If set, use DWS resource to schedule the deployment workload. reference: (https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler) |
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | Required. Immutable. The specification of a single machine. |
| `maxReplicaCount` | integer (int32) | Immutable. The maximum number of machine replicas the batch operation may be scaled to. The default value is 10. |
| `spot` | boolean | Optional. If true, schedule the deployment workload on spot VMs (https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms). |
| `startingReplicaCount` | integer (int32) | Immutable. The number of machine replicas used at the start of the batch operation. If not set, Agent Platform decides starting number, not greater than max_replica_count |

### `GoogleCloudAiplatformV1beta1BatchDeleteCollaborativeProjectMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1DeleteCollaborativeProjectMemoryRequest>` | Required. The deletions, 1 to 100, each naming a distinct memory that belongs to `parent`. Nested requests rather than `names` so each deletion can carry its own `etag` (AIP-235). |

### `GoogleCloudAiplatformV1beta1BatchDeleteCollaborativeProjectMemoriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProjectMemories` | `array<GoogleCloudAiplatformV1beta1CollaborativeProjectMemory>` | The deleted memories, in the order of the requests. |

### `GoogleCloudAiplatformV1beta1BatchDeletePipelineJobsRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. The names of the PipelineJobs to delete. A maximum of 32 PipelineJobs can be deleted in a batch. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}` |

### `GoogleCloudAiplatformV1beta1BatchDeletePipelineJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `pipelineJobs` | `array<GoogleCloudAiplatformV1beta1PipelineJob>` | PipelineJobs deleted. |

### `GoogleCloudAiplatformV1beta1BatchDeleteRagDataSchemasRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. The RagDataSchemas to delete. A maximum of 500 schemas can be deleted in a batch. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragDataSchemas/{rag_data_schema}` |

### `GoogleCloudAiplatformV1beta1BatchDeleteRagMetadataRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. The RagMetadata to delete. A maximum of 500 rag metadata can be deleted in a batch. |

### `GoogleCloudAiplatformV1beta1BatchEmbedContentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1EmbedContentRequest>` | Required. Embed requests for the batch. The model in each of these requests must either be empty or match the model specified in `BatchEmbedContentsRequest.model`. All the requests in a batch must have the same output dimensionality and auto truncation parameters. |

### `GoogleCloudAiplatformV1beta1BatchEmbedContentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `embeddings` | `array<GoogleCloudAiplatformV1beta1BatchEmbedContentsResponseEmbedding>` | The embeddings for each request, in the same order as provided in the batch request. |
| `usageMetadata` | GoogleCloudAiplatformV1beta1UsageMetadata | Usage metadata about the response(s). |

### `GoogleCloudAiplatformV1beta1BatchEmbedContentsResponseEmbedding` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (float)>` | Embedding vector values. |

### `GoogleCloudAiplatformV1beta1BatchGetCollaborativeProjectMemoriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProjectMemories` | `array<GoogleCloudAiplatformV1beta1CollaborativeProjectMemory>` | The memories, in the order of `names`. |

### `GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedAnnotations` | `array<GoogleCloudAiplatformV1beta1EvaluatedAnnotation>` | Required. Evaluated annotations resource to be imported. |

### `GoogleCloudAiplatformV1beta1BatchImportEvaluatedAnnotationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `importedEvaluatedAnnotationsCount` | integer (int32) | Output only. Number of EvaluatedAnnotations imported. |

### `GoogleCloudAiplatformV1beta1BatchImportModelEvaluationSlicesRequest` fields

| Field | Type | Description |
|---|---|---|
| `modelEvaluationSlices` | `array<GoogleCloudAiplatformV1beta1ModelEvaluationSlice>` | Required. Model evaluation slice resource to be imported. |

### `GoogleCloudAiplatformV1beta1BatchImportModelEvaluationSlicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `importedModelEvaluationSlices` | `array<string>` | Output only. List of imported ModelEvaluationSlice.name. |

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |
| `partialResults` | `array<GoogleCloudAiplatformV1beta1BatchMigrateResourcesOperationMetadataPartialResult>` | Partial results that reflect the latest migration operation progress. |

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesOperationMetadataPartialResult` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Migrated dataset resource name. |
| `error` | GoogleRpcStatus | The error result of the migration request in case of failure. |
| `model` | string | Migrated model resource name. |
| `request` | GoogleCloudAiplatformV1beta1MigrateResourceRequest | It's the same as the value in BatchMigrateResourcesRequest.migrate_resource_requests. |

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `migrateResourceRequests` | `array<GoogleCloudAiplatformV1beta1MigrateResourceRequest>` | Required. The request messages specifying the resources to migrate. They must be in the same location as the destination. Up to 50 resources can be migrated in one batch. |

### `GoogleCloudAiplatformV1beta1BatchMigrateResourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `migrateResourceResponses` | `array<GoogleCloudAiplatformV1beta1MigrateResourceResponse>` | Successfully migrated resources. |

### `GoogleCloudAiplatformV1beta1BatchPredictionJob` fields

| Field | Type | Description |
|---|---|---|
| `completionStats` | GoogleCloudAiplatformV1beta1CompletionStats | Output only. Statistics on completed and failed prediction instances. |
| `createTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1beta1BatchDedicatedResources | The config of resources used by the Model during the batch prediction. If the Model supports DEDICATED_RESOURCES this config may be provided (and the job will use these resources), if the Model doesn't support AUTOMATIC_RESOURCES, this config must be provided. |
| `disableContainerLogging` | boolean | For custom-trained Models and AutoML Tabular Models, the container of the DeployedModel instances will send `stderr` and `stdout` streams to Cloud Logging by default. Please note that the logs incur cost, which are subject to Cloud Logging pricing (https://cloud.google.com/logging/pricing). User can disable container logging by setting this flag to true. |
| `displayName` | string | Required. The user-defined name of this BatchPredictionJob. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key options for a BatchPredictionJob. If this is set, then all resources created by the BatchPredictionJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob entered any of the following states: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`. |
| `endpoint` | string | For Bring-Your-Own-Endpoint (BYOE), the name of the Endpoint resource that produces the predictions via this job, must share the same ancestor Location. Exactly one of model, unmanaged_container_model, or endpoint must be set. Example: `projects/193595526740/locations/us-central1/endpoints/4203439000301600768` |
| `error` | GoogleRpcStatus | Output only. Only populated when the job's state is JOB_STATE_FAILED or JOB_STATE_CANCELLED. |
| `explanationSpec` | GoogleCloudAiplatformV1beta1ExplanationSpec | Explanation configuration for this BatchPredictionJob. Can be specified only if generate_explanation is set to `true`. This value overrides the value of Model.explanation_spec. All fields of explanation_spec are optional in the request. If a field of the explanation_spec object is not populated, the corresponding field of the Model.explanation_spec object is inherited. |
| `generateExplanation` | boolean | Generate explanation with the batch prediction results. When set to `true`, the batch prediction output changes based on the `predictions_format` field of the BatchPredictionJob.output_config object: \* `bigquery`: output includes a column named `explanation`. The value is a struct that conforms to the Explanation object. \* `jsonl`: The JSON objects on each line include an additional entry keyed `explanation`. The value of the entry is a JSON object that conforms to the Explanation object. \* `csv`: Generating explanations for CSV format is not supported. If this field is set to true, either the Model.explanation_spec or explanation_spec must be populated. |
| `inputConfig` | GoogleCloudAiplatformV1beta1BatchPredictionJobInputConfig | Required. Input configuration of the instances on which predictions are performed. The schema of any single instance may be specified via the Model's PredictSchemata's instance_schema_uri. |
| `instanceConfig` | GoogleCloudAiplatformV1beta1BatchPredictionJobInstanceConfig | Configuration for how to convert batch prediction input instances to the prediction instances that are sent to the Model. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize BatchPredictionJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `manualBatchTuningParameters` | GoogleCloudAiplatformV1beta1ManualBatchTuningParameters | Immutable. Parameters configuring the batch behavior. Currently only applicable when dedicated_resources are used (in other cases Vertex AI does the tuning itself). |
| `model` | string | The name of the Model resource that produces the predictions via this job, must share the same ancestor Location. Starting this job has no impact on any existing deployments of the Model and their resources. Exactly one of model, unmanaged_container_model, or endpoint must be set. The model resource name may contain version id or version alias to specify the version. Example: `projects/{project}/locations/{location}/models/{model}@2` or `projects/{project}/locations/{location}/models/{model}@golden` if no version is specified, the default version will be deployed. The model resource could also be a publisher model. Example: `publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` |
| `modelMonitoringConfig` | GoogleCloudAiplatformV1beta1ModelMonitoringConfig | Model monitoring config will be used for analysis model behaviors, based on the input and output to the batch prediction job, as well as the provided training dataset. |
| `modelMonitoringStatsAnomalies` | `array<GoogleCloudAiplatformV1beta1ModelMonitoringStatsAnomalies>` | Get batch prediction job monitoring statistics. |
| `modelMonitoringStatus` | GoogleRpcStatus | Output only. The running status of the model monitoring pipeline. |
| `modelParameters` | any | The parameters that govern the predictions. The schema of the parameters may be specified via the Model's PredictSchemata's parameters_schema_uri. |
| `modelVersionId` | string | Output only. The version ID of the Model that produces the predictions via this job. |
| `name` | string | Output only. Resource name of the BatchPredictionJob. |
| `outputConfig` | GoogleCloudAiplatformV1beta1BatchPredictionJobOutputConfig | Required. The Configuration specifying where output predictions should be written. The schema of any single prediction may be specified as a concatenation of Model's PredictSchemata's instance_schema_uri and prediction_schema_uri. |
| `outputInfo` | GoogleCloudAiplatformV1beta1BatchPredictionJobOutputInfo | Output only. Information further describing the output of this job. |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. For example, single files that can't be read. This field never exceeds 20 entries. Status details fields contain standard Google Cloud error details. |
| `resourcesConsumed` | GoogleCloudAiplatformV1beta1ResourcesConsumed | Output only. Information about resources that had been consumed by this job. Provided in real time at best effort basis, as well as a final value once the job completes. Note: This field currently may be not populated for batch predictions that use AutoML Models. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | The service account that the DeployedModel's container runs as. If not specified, a system generated one will be used, which has minimal permissions and the custom container, if used, may not have enough permission to access other Google Cloud resources. Users deploying the Model must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `startTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `unmanagedContainerModel` | GoogleCloudAiplatformV1beta1UnmanagedContainerModel | Contains model information necessary to perform batch prediction without requiring uploading to model registry. Exactly one of model, unmanaged_container_model, or endpoint must be set. |
| `updateTime` | string (google-datetime) | Output only. Time when the BatchPredictionJob was most recently updated. |

### `GoogleCloudAiplatformV1beta1BatchPredictionJobInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1beta1BigQuerySource | The BigQuery location of the input table. The schema of the table should be in the format described by the given context OpenAPI Schema, if one is provided. The table may contain additional columns that are not described by the schema, and they will be ignored. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | The Cloud Storage location for the input instances. |
| `instancesFormat` | string | Required. The format in which instances are given, must be one of the Model's supported_input_storage_formats. |
| `vertexMultimodalDatasetSource` | GoogleCloudAiplatformV1beta1VertexMultimodalDatasetSource | A Vertex Managed Dataset. Currently, only datasets of type Multimodal are supported. |

### `GoogleCloudAiplatformV1beta1BatchPredictionJobInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `excludedFields` | `array<string>` | Fields that will be excluded in the prediction instance that is sent to the Model. Excluded will be attached to the batch prediction output if key_field is not specified. When excluded_fields is populated, included_fields must be empty. The input must be JSONL with objects at each line, BigQuery or TfRecord. |
| `includedFields` | `array<string>` | Fields that will be included in the prediction instance that is sent to the Model. If instance_type is `array`, the order of field names in included_fields also determines the order of the values in the array. When included_fields is populated, excluded_fields must be empty. The input must be JSONL with objects at each line, BigQuery or TfRecord. |
| `instanceType` | string | The format of the instance that the Model accepts. Vertex AI will convert compatible batch prediction input instance formats to the specified format. Supported values are: \* `object`: Each input is converted to JSON object format. \* For `bigquery`, each row is converted to an object. \* For `jsonl`, each line of the JSONL input must be an object. \* Does not apply to `csv`, `file-list`, `tf-record`, or `tf-record-gzip`. \* `array`: Each input is converted to JSON array format. \* For `bigquery`, each row is converted to an array. The order of columns is determined by the BigQuery column order, unless included_fields is populated. included_fields must be populated for specifying field orders. \* For `jsonl`, if each line of the JSONL input is an object, included_fields must be populated for specifying field orders. \* Does not apply to `csv`, `file-list`, `tf-record`, or `tf-record-gzip`. If not specified, Vertex AI converts the batch prediction input as follows: \* For `bigquery` and `csv`, the behavior is the same as `array`. The order of columns is the same as defined in the file or table, unless included_fields is populated. \* For `jsonl`, the prediction instance format is determined by each line of the input. \* For `tf-record`/`tf-record-gzip`, each record will be converted to an object in the format of `{"b64": }`, where \`\` is the Base64-encoded string of the content of the record. \* For `file-list`, each file in the list will be converted to an object in the format of `{"b64": }`, where \`\` is the Base64-encoded string of the content of the file. |
| `keyField` | string | The name of the field that is considered as a key. The values identified by the key field is not included in the transformed instances that is sent to the Model. This is similar to specifying this name of the field in excluded_fields. In addition, the batch prediction output will not include the instances. Instead the output will only include the value of the key field, in a field named `key` in the output: \* For `jsonl` output format, the output will have a `key` field instead of the `instance` field. \* For `csv`/`bigquery` output format, the output will have have a `key` column instead of the instance feature columns. The input must be JSONL with objects at each line, CSV, BigQuery or TfRecord. |

### `GoogleCloudAiplatformV1beta1BatchPredictionJobOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1beta1BigQueryDestination | The BigQuery project or dataset location where the output is to be written to. If project is provided, a new dataset is created with name `prediction__` where is made BigQuery-dataset-name compatible (for example, most special characters become underscores), and timestamp is in YYYY_MM_DDThh_mm_ss_sssZ "based on ISO-8601" format. In the dataset two tables will be created, `predictions`, and `errors`. If the Model has both instance and prediction schemata defined then the tables have columns as follows: The `predictions` table contains instances for which the prediction succeeded, it has columns as per a concatenation of the Model's instance and prediction schemata. The `errors` table contains rows for which the prediction has failed, it has instance columns, as per the instance schema, followed by a single "errors" column, which as values has google.rpc.Status represented as a STRUCT, and containing only `code` and `message`. |
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | The Cloud Storage location of the directory where the output is to be written to. In the given directory a new directory is created. Its name is `prediction--`, where timestamp is in YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 format. Inside of it files `predictions_0001.`, `predictions_0002.`, ..., `predictions_N.` are created where \`\` depends on chosen predictions_format, and N may equal 0001 and depends on the total number of successfully predicted instances. If the Model has both instance and prediction schemata defined then each such file contains predictions as per the predictions_format. If prediction for any instance failed (partially or completely), then an additional `errors_0001.`, `errors_0002.`,..., `errors_N.` files are created (N depends on total number of failed predictions). These files contain the failed instances, as per their schema, followed by an additional `error` field which as value has google.rpc.Status containing only `code` and `message` fields. |
| `predictionsFormat` | string | Required. The format in which Vertex AI gives the predictions, must be one of the Model's supported_output_storage_formats. |
| `vertexMultimodalDatasetDestination` | GoogleCloudAiplatformV1beta1VertexMultimodalDatasetDestination | The details for a Vertex Multimodal Dataset that will be created for the output. |

### `GoogleCloudAiplatformV1beta1BatchPredictionJobOutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryOutputDataset` | string | Output only. The path of the BigQuery dataset created, in `bq://projectId.bqDatasetId` format, into which the prediction output is written. |
| `bigqueryOutputTable` | string | Output only. The name of the BigQuery table created, in `predictions_` format, into which the prediction output is written. Can be used by UI to generate the BigQuery output path, for example. |
| `gcsOutputDirectory` | string | Output only. The full path of the Cloud Storage directory created, into which the prediction output is written. |
| `vertexMultimodalDatasetName` | string | Output only. The resource name of the Vertex Managed Dataset created, into which the prediction output is written. Format: `projects/{project}/locations/{location}/datasets/{dataset}` |

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Featurestore batch read Features values. |

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryReadInstances` | GoogleCloudAiplatformV1beta1BigQuerySource | Similar to csv_read_instances, but from BigQuery source. |
| `csvReadInstances` | GoogleCloudAiplatformV1beta1CsvSource | Each read instance consists of exactly one read timestamp and one or more entity IDs identifying entities of the corresponding EntityTypes whose Features are requested. Each output instance contains Feature values of requested entities concatenated together as of the read time. An example read instance may be `foo_entity_id, bar_entity_id, 2020-01-01T10:00:00.123Z`. An example output instance may be `foo_entity_id, bar_entity_id, 2020-01-01T10:00:00.123Z, foo_entity_feature1_value, bar_entity_feature2_value`. Timestamp in each read instance must be millisecond-aligned. `csv_read_instances` are read instances stored in a plain-text CSV file. The header should be: \[ENTITY_TYPE_ID1\], \[ENTITY_TYPE_ID2\], ..., timestamp The columns can be in any order. Values in the timestamp column must use the RFC 3339 format, e.g. `2012-07-30T10:43:17.123Z`. |
| `destination` | GoogleCloudAiplatformV1beta1FeatureValueDestination | Required. Specifies output location and format. |
| `entityTypeSpecs` | `array<GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequestEntityTypeSpec>` | Required. Specifies EntityType grouping Features to read values of and settings. |
| `passThroughFields` | `array<GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequestPassThroughField>` | When not empty, the specified fields in the \*\_read_instances source will be joined as-is in the output, in addition to those fields from the Featurestore Entity. For BigQuery source, the type of the pass-through values will be automatically inferred. For CSV source, the pass-through values will be passed as opaque bytes. |
| `startTime` | string (google-datetime) | Optional. Excludes Feature values with feature generation timestamp before this timestamp. If not set, retrieve oldest values kept in Feature Store. Timestamp, if present, must not have higher than millisecond precision. |

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequestEntityTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `entityTypeId` | string | Required. ID of the EntityType to select Features. The EntityType id is the entity_type_id specified during EntityType creation. |
| `featureSelector` | GoogleCloudAiplatformV1beta1FeatureSelector | Required. Selectors choosing which Feature values to read from the EntityType. |
| `settings` | `array<GoogleCloudAiplatformV1beta1DestinationFeatureSetting>` | Per-Feature settings for the batch read. |

### `GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequestPassThroughField` fields

| Field | Type | Description |
|---|---|---|
| `fieldName` | string | Required. The name of the field in the CSV header or the name of the column in BigQuery table. The naming restriction is the same as Feature.name. |

### `GoogleCloudAiplatformV1beta1BatchReadTensorboardTimeSeriesDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `timeSeriesData` | `array<GoogleCloudAiplatformV1beta1TimeSeriesData>` | The returned time series data. |

### `GoogleCloudAiplatformV1beta1BatchUpdateCollaborativeProjectMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudAiplatformV1beta1UpdateCollaborativeProjectMemoryRequest>` | Required. The updates, 1 to 100, each naming a distinct memory that belongs to `parent`. |

### `GoogleCloudAiplatformV1beta1BatchUpdateCollaborativeProjectMemoriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProjectMemories` | `array<GoogleCloudAiplatformV1beta1CollaborativeProjectMemory>` | The updated memories, in the order of the requests. |

### `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1beta1Chunk>` | Required. The inputs to the sandbox environment. |

### `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1beta1Chunk>` | The outputs from the sandbox environment. |

### `GoogleCloudAiplatformV1beta1BigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | Required. BigQuery URI to a project or table, up to 2000 characters long. When only the project is specified, the Dataset and Table is created. When the full table reference is specified, the Dataset must exist and table must not exist. Accepted forms: \* BigQuery path. For example: `bq://projectId` or `bq://projectId.bqDatasetId` or `bq://projectId.bqDatasetId.bqTableId`. |

### `GoogleCloudAiplatformV1beta1BigQueryRequestSet` fields

| Field | Type | Description |
|---|---|---|
| `candidateResponseColumns` | `map<string, string>` | Optional. Map of candidate name to candidate response column name. The column will be in evaluation_item.CandidateResponse format. |
| `promptColumn` | string | Optional. The name of the column that contains the requests to evaluate. This will be in evaluation_item.EvalPrompt format. |
| `rubricsColumn` | string | Optional. The name of the column that contains the rubrics. This is in evaluation_rubric.RubricGroup format. |
| `samplingConfig` | GoogleCloudAiplatformV1beta1BigQueryRequestSetSamplingConfig | Optional. The sampling config for the bigquery resource. |
| `uri` | string | Required. The URI of a BigQuery table. e.g. bq://projectId.bqDatasetId.bqTableId |

### `GoogleCloudAiplatformV1beta1BigQueryRequestSetSamplingConfig` fields

| Field | Type | Description |
|---|---|---|
| `samplingCount` | integer (int32) | Optional. The total number of logged data to import. If available data is less than the sampling count, all data will be imported. Default is 100. |
| `samplingDuration` | string (google-duration) | Optional. How long to wait before sampling data from the BigQuery table. If not specified, defaults to 0. |
| `samplingMethod` | string enum | Optional. The sampling method to use. Values: `SAMPLING_METHOD_UNSPECIFIED`, `RANDOM`. |

### `GoogleCloudAiplatformV1beta1BigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `inputUri` | string | Required. BigQuery URI to a table, up to 2000 characters long. Accepted forms: \* BigQuery path. For example: `bq://projectId.bqDatasetId.bqTableId`. |

### `GoogleCloudAiplatformV1beta1BleuInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1BleuInstance>` | Required. Repeated bleu instances. |
| `metricSpec` | GoogleCloudAiplatformV1beta1BleuSpec | Required. Spec for bleu score metric. |

### `GoogleCloudAiplatformV1beta1BleuInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1BleuMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Bleu score. |

### `GoogleCloudAiplatformV1beta1BleuResults` fields

| Field | Type | Description |
|---|---|---|
| `bleuMetricValues` | `array<GoogleCloudAiplatformV1beta1BleuMetricValue>` | Output only. Bleu metric values. |

### `GoogleCloudAiplatformV1beta1BleuSpec` fields

| Field | Type | Description |
|---|---|---|
| `useEffectiveOrder` | boolean | Optional. Whether to use_effective_order to compute bleu score. |

### `GoogleCloudAiplatformV1beta1Blob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. The raw bytes of the data. |
| `displayName` | string | Optional. The display name of the blob. Used to provide a label or filename to distinguish blobs. This field is only returned in `PromptMessage` for prompt management. It is used in the Gemini calls only when server-side tools (`code_execution`, `google_search`, and `url_context`) are enabled. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `GoogleCloudAiplatformV1beta1BlurBaselineConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxBlurSigma` | number (float) | The standard deviation of the blur kernel for the blurred baseline. The same blurring parameter is used for both the height and the width dimension. If not set, the method defaults to the zero (i.e. black for images) baseline. |

### `GoogleCloudAiplatformV1beta1BoolArray` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<boolean>` | A list of bool values. |

### `GoogleCloudAiplatformV1beta1Budget` fields

| Field | Type | Description |
|---|---|---|
| `maxToolCalls` | string (int64) | Optional. Maximum total tool calls across the whole task. |
| `maxTotalTokens` | string (int64) | Optional. Maximum total model tokens across the whole task: the sum, over the model steps of the task's agent and its subagents and over its goal checks, in the task and the tasks below it, of the uncached prompt tokens (cache writes included) and the output tokens (thinking included). Supporting model calls the platform makes around a turn, such as titles, summaries, memory and safety checks, are not counted. Prompt tokens served from the model's cache are not counted. A cache miss, such as after the cache expires while the task is idle or after the prompt is compacted, counts the whole prompt again. |
| `maxWallclock` | string (google-duration) | Optional. Maximum wall-clock duration for the task. Counts only time spent in `WORKING` or `REQUIRES_ACTION`; `IDLE`, `QUEUED`, and `SUSPENDED` do not accrue. |

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetail` fields

| Field | Type | Description |
|---|---|---|
| `attributions` | `array<GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttribution>` | Output only. Spend broken down by consumer. |
| `tokenConsumption` | GoogleCloudAiplatformV1beta1BudgetConsumptionDetailConsumption | Output only. Token budget status, counted as `Budget.max_total_tokens` describes. This is only populated if the Task has a token limit Budget set. |
| `toolCallConsumption` | GoogleCloudAiplatformV1beta1BudgetConsumptionDetailConsumption | Output only. Tool-call budget status. This is only populated if the Task has a tool call Budget limit set. |

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttribution` fields

| Field | Type | Description |
|---|---|---|
| `root` | GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionRoot | Output only. The root Task's own spend. |
| `spent` | GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionSpend | Output only. This consumer's spend, per dimension. |
| `subTask` | GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionSubTask | Output only. A spawned sub-Task's spend. |

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionSpend` fields

| Field | Type | Description |
|---|---|---|
| `tokenCount` | string (int64) | Output only. Tokens spent by this consumer. |
| `toolCallCount` | string (int64) | Output only. Tool calls spent by this consumer. |

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailAttributionSubTask` fields

| Field | Type | Description |
|---|---|---|
| `task` | string | Output only. Resource name of the sub-Task that incurred the spend. |

### `GoogleCloudAiplatformV1beta1BudgetConsumptionDetailConsumption` fields

| Field | Type | Description |
|---|---|---|
| `limit` | string (int64) | Output only. The cap from `TaskSpec.budget` for this dimension's consumption. |
| `spent` | string (int64) | Output only. Amount consumed so far. |

### `GoogleCloudAiplatformV1beta1CacheConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableCache` | boolean | If set to true, disables GenAI caching. Otherwise caching is enabled. |
| `name` | string | Identifier. Name of the cache config. Format: - `projects/{project}/cacheConfig`. |
| `retentionConfig` | GoogleCloudAiplatformV1beta1CacheConfigRetentionConfig | Optional. Project-level retention type for implicit caching. On `GetCacheConfig` this is populated with the retention the project gets: a project that has stated no preference reports `DURABLE`. On `UpdateCacheConfig`, leaving it unset means the project states no preference. Whether that clears an existing preference depends on `update_mask`; see that field. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudAiplatformV1beta1AggregateAnalyzedSessionsResponse` ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1ArtifactTypeSchema.schemaUri`, `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig.adaptationPhrases`, `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig.languageAuto` and `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig.languageHints` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudAiplatformV1beta1BatchPredictionJobInstanceConfig.instanceType`, `GoogleCloudAiplatformV1beta1BatchPredictionJobOutputConfig.bigqueryDestination`, `GoogleCloudAiplatformV1beta1BatchPredictionJobOutputConfig.gcsDestination`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1ApiAuth` (the schema; its Discovery description). Replacement or status stated in the description: "Please use AuthConfig (google/cloud/aiplatform/master/auth.proto) instead." REST schema name: `GoogleCloudAiplatformV1beta1AuthConfig`.
- Deprecated: `GoogleCloudAiplatformV1beta1ArtifactTypeSchema.schemaUri` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use PipelineArtifactTypeSchema.schema_title or PipelineArtifactTypeSchema.instance_schema instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `schemaTitle` (`schema_title` in the description), `instanceSchema` (`instance_schema` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig.adaptationPhrases` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `custom_vocabulary` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `customVocabulary` (`custom_vocabulary` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig.languageAuto` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1AudioTranscriptionConfig.languageHints` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `languageCodes` (`language_codes` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageAuto` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageHints` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1AudioTranscriptionConfigLanguageHints.languageCodes` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use top-level `language_codes` instead."
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
