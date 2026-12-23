---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 21/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityResult`

- Spec for pairwise summarization quality result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualitySpec`

- Spec for pairwise summarization quality score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Part`

- A datatype containing media that is part of a multi-part Content message. A `Part` consists of data which has an associated datatype. A `Part` must contain one of the accepted types in `Part.data`. For media types that are not text, `Part` must have a fixed IANA MIME type identifying the type and subtype of the media if `inline_data` or `file_data` field is filled with raw bytes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PartMediaResolution`

- per part media resolution. Media resolution for the input media.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PartToolCall`

- A predicted server-side `ToolCall` returned from the model. This message contains information about a tool that the model wants to invoke. The client is NOT expected to execute this `ToolCall`. Instead, the client should pass this `ToolCall` back to the API in a subsequent turn within a `Content` message, along with the corresponding `ToolResponse`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PartToolResponse`

- The output from a server-side `ToolCall` execution. This message contains the results of a tool invocation that was initiated by a `ToolCall` from the model. The client should pass this `ToolResponse` back to the API in a subsequent turn within a `Content` message, along with the corresponding `ToolCall`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PartialArg`

- Partial argument value of the function call.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PartnerModelTuningSpec`

- Tuning spec for Partner models.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PauseModelDeploymentMonitoringJobRequest`

- Request message for JobService.PauseModelDeploymentMonitoringJob.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1PauseSandboxEnvironmentRequest`

- Request message for SandboxEnvironmentService.PauseSandboxEnvironment.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1PauseScheduleRequest`

- Request message for ScheduleService.PauseSchedule.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1PersistentDiskSpec`

- Represents the spec of persistent disk and hyperdisk options.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PersistentResource`

- Represents long-lasting resources that are dedicated to users to runs custom workloads. A PersistentResource can have multiple node pools and each node pool can have its own machine spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Persona`

- The persona (presentation) of an agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineJob`

- An instance of a machine learning PipelineJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineJobDetail`

- The runtime detail of PipelineJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfig`

- The runtime config of a PipelineJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigDefaultRuntime`

- The default runtime for the PipelineJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigInputArtifact`

- The type of an input artifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigPersistentResourceRuntimeDetail`

- Persistent resource based runtime detail. For more information about persistent resource, refer to https://cloud.google.com/vertex-ai/docs/training/persistent-resource-overview
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskDetail`

- The runtime detail of a task execution.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskDetailArtifactList`

- A list of artifact metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskDetailPipelineTaskStatus`

- A single record of the task status.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetail`

- The runtime detail of a pipeline executor.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetailContainerDetail`

- The detail of a container execution. It contains the job names of the lifecycle of a container execution.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetailCustomJobDetail`

- The detailed info for a custom job executor.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskRerunConfig`

- User provided rerun config to submit a rerun pipelinejob. This includes 1. Which task to rerun 2. User override input parameters and artifacts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskRerunConfigArtifactList`

- A list of artifact metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTaskRerunConfigInputs`

- Runtime inputs data of the task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PipelineTemplateMetadata`

- Pipeline template metadata if PipelineJob.template_uri is from supported template registry. Currently, the only supported registry is Artifact Registry.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PointwiseMetricInput`

- Input for pointwise metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PointwiseMetricInstance`

- Pointwise metric instance. Usually one instance corresponds to one row in an evaluation dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PointwiseMetricResult`

- Spec for pointwise metric result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PointwiseMetricSpec`

- Spec for pointwise metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Port`

- Represents a network port in a container.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PostStartupScriptConfig`

- Post startup script config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PreTunedModel`

- A pre-tuned model for continuous tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PrebuiltVoiceConfig`

- Configuration for a prebuilt voice.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredefinedMetricSpec`

- The spec for a pre-defined metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredefinedSplit`

- Assigns input data to training, validation, and test sets based on the value of a provided key. Supported only for tabular Datasets.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredictLongRunningMetadata`

- Metadata for PredictLongRunning long running operations.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1PredictLongRunningRequest`

- Request message for PredictionService.PredictLongRunning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredictLongRunningResponse`

- Response message for \[PredictionService.PredictLongRunning\]
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredictRequest`

- Request message for PredictionService.Predict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredictRequestResponseLoggingConfig`

- Configuration for logging request-response to a BigQuery table.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredictResponse`

- Response message for PredictionService.Predict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PredictSchemata`

- Contains the schemata used in Model's predictions and explanations via PredictionService.Predict, PredictionService.Explain and BatchPredictionJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PreferenceOptimizationDataStats`

- Statistics computed for datasets used for preference optimization.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PreferenceOptimizationHyperParameters`

- Hyperparameters for Preference Optimization.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PreferenceOptimizationSpec`

- Tuning Spec for Preference Optimization.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Presets`

- Preset configuration for example-based explanations
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Principal`

- Represents an identity principal (user or service).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PrivateEndpoints`

- PrivateEndpoints proto is used to provide paths for users to send requests privately. To send request via private service access, use predict_http_uri, explain_http_uri or health_http_uri. To send request via private service connect, use service_attachment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PrivateServiceConnectConfig`

- Represents configuration for private service connect.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Probe`

- Probe describes a health check to be performed against a container to determine whether it is alive or ready to receive traffic.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ProbeExecAction`

- ExecAction specifies a command to execute.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ProbeGrpcAction`

- GrpcAction checks the health of a container using a gRPC service.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ProbeHttpGetAction`

- HttpGetAction describes an action based on HTTP Get requests.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ProbeHttpHeader`

- HttpHeader describes a custom header to be used in HTTP probes
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ProbeTcpSocketAction`

- TcpSocketAction probes the health of a container by opening a TCP socket connection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ProcessDataRequest`

- Request message for GenAiTuningService.ProcessData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ProcessDataRequestVeoSpec`

- Spec for Veo data processing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PscAutomatedEndpoints`

- PscAutomatedEndpoints defines the output of the forwarding rule automatically created by each PscAutomationConfig.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PscInterfaceConfig`

- Configuration for PSC-I.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModel`

- A Model Garden Publisher Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToAction`

- Actions could take on this Publisher Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeploy`

- Model metadata that is needed for UploadModel or DeployModel/CreateEndpoint requests.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployDeployMetadata`

- Metadata information about the deployment for managing deployment config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployGke`

- Configurations for PublisherModel GKE deployment
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployVertex`

- Multiple setups to deploy the PublisherModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionOpenFineTuningPipelines`

- Open fine tuning pipelines.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionOpenNotebooks`

- Open notebooks.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences`

- The regional resource name or the URI. Key is region, e.g., us-central1, europe-west2, global, etc..
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionViewRestApi`

- Rest API docs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelConfig`

- This message contains configs of a publisher model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelConfigClaudeFeatureConfig`

- Config for Claude-specific features.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelDocumentation`

- A named piece of documentation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptance`

- Response message for ModelGardenService.UpdatePublisherModelEula.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelParent`

- The information about the parent of a model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PublisherModelResourceReference`

- Reference to a resource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeArtifactsMetadata`

- Details of operations that perform MetadataService.PurgeArtifacts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeArtifactsRequest`

- Request message for MetadataService.PurgeArtifacts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeArtifactsResponse`

- Response message for MetadataService.PurgeArtifacts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeContextsMetadata`

- Details of operations that perform MetadataService.PurgeContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeContextsRequest`

- Request message for MetadataService.PurgeContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeContextsResponse`

- Response message for MetadataService.PurgeContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeExecutionsMetadata`

- Details of operations that perform MetadataService.PurgeExecutions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeExecutionsRequest`

- Request message for MetadataService.PurgeExecutions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeExecutionsResponse`

- Response message for MetadataService.PurgeExecutions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PurgeMemoriesRequest`

- Request message for MemoryBankService.PurgeMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1PythonPackageSpec`

- The spec of a Python packaged code.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QueryDeployedModelsResponse`

- Response message for QueryDeployedModels method.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QueryExtensionRequest`

- Request message for ExtensionExecutionService.QueryExtension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QueryExtensionResponse`

- Response message for ExtensionExecutionService.QueryExtension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest`

- Request message for ReasoningEngineExecutionService.QueryReasoningEngine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QueryReasoningEngineResponse`

- Response message for ReasoningEngineExecutionService.QueryReasoningEngine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessInput`

- Input for question answering correctness metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessInstance`

- Spec for question answering correctness instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessResult`

- Spec for question answering correctness result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessSpec`

- Spec for question answering correctness metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessInput`

- Input for question answering helpfulness metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessInstance`

- Spec for question answering helpfulness instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessResult`

- Spec for question answering helpfulness result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessSpec`

- Spec for question answering helpfulness metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualityInput`

- Input for question answering quality metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualityInstance`

- Spec for question answering quality instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualityResult`

- Spec for question answering quality result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualitySpec`

- Spec for question answering quality score metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceInput`

- Input for question answering relevance metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceInstance`

- Spec for question answering relevance instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceResult`

- Spec for question answering relevance result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceSpec`

- Spec for question answering relevance metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagChunk`

- A RagChunk includes the content of a chunk of a RagFile, and associated metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagChunkPageSpan`

- Represents where the chunk starts and ends in the document.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagContexts`

- Relevant contexts for one query.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagContextsContext`

- A context of the query.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagCorpus`

- A RagCorpus is a RagFile container and a project can have multiple RagCorpora.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfig`

- The config for the corpus type of the RagCorpus.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfigDocumentCorpus`

- Config for the document corpus.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfigMemoryCorpus`

- Config for the memory corpus.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagDataSchema`

- The schema of the user specified metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfig`

- Config for the embedding model to use for RAG.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigHybridSearchConfig`

- Config for hybrid search.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigSparseEmbeddingConfig`

- Configuration for sparse emebdding generation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigSparseEmbeddingConfigBm25`

- Message for BM25 parameters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigVertexPredictionEndpoint`

- Config representing a model hosted on Vertex Prediction Endpoint.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagEngineConfig`

- Config for RagEngine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFile`

- A RagFile contains user data for chunking, embedding and indexing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileChunkingConfig`

- Specifies the size and overlap of chunks for RagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileChunkingConfigFixedLengthChunking`

- Specifies the fixed length chunking config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileMetadataConfig`

- Metadata config for RagFile.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileParsingConfig`

- Specifies the parsing config for RagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileParsingConfigAdvancedParser`

- Specifies the advanced parsing for RagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileParsingConfigLayoutParser`

- Document AI Layout Parser config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileParsingConfigLlmParser`

- Specifies the LLM parsing for RagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagFileTransformationConfig`

- Specifies the transformation config for RagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagManagedDbConfig`

- Configuration message for RagManagedDb used by RagEngine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagManagedDbConfigBasic`

- Basic tier is a cost-effective and low compute tier suitable for the following cases: \* Experimenting with RagManagedDb. \* Small data size. \* Latency insensitive workload. \* Only using RAG Engine with external vector DBs. NOTE: This is the default tier under Spanner mode if not explicitly chosen.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RagManagedDbConfigEnterprise`

- Enterprise tier offers production grade performance along with autoscaling functionality. It is suitable for customers with large amounts of data or performance sensitive workloads.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RagManagedDbConfigScaled`

- Scaled tier offers production grade performance along with autoscaling functionality. It is suitable for customers with large amounts of data or performance sensitive workloads.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RagManagedDbConfigServerless`

- Message to configure the serverless mode offered by RAG Engine.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RagManagedDbConfigSpanner`

- Message to configure the Spanner database used by RagManagedDb.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagManagedDbConfigUnprovisioned`

- Disables the RAG Engine service and deletes all your data held within this service. This will halt the billing of the service. NOTE: Once deleted the data cannot be recovered. To start using RAG Engine again, you will need to update the tier by calling the UpdateRagEngineConfig API.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RagMetadata`

- Metadata for RagFile provided by users.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagMetadataSchemaDetails`

- Data schema details indicates the data type and the data struct corresponding to the key of user specified metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagMetadataSchemaDetailsListConfig`

- Config for List data type.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagMetadataSchemaDetailsSearchStrategy`

- The search strategy for the metadata value of the `key`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagQuery`

- A query to retrieve relevant contexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagQueryRanking`

- Configurations for hybrid search results ranking.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityResult`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "confidence": "number (float)",
  "explanation": "string",
  "pairwiseChoice": "string enum"
}
```

### Example `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityResult` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "confidence": 0,
  "explanation": "",
  "pairwiseChoice": "PAIRWISE_CHOICE_UNSPECIFIED"
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for summarization quality score. |
| `explanation` | string | Output only. Explanation for summarization quality score. |
| `pairwiseChoice` | string enum | Output only. Pairwise summarization prediction choice. Values: `PAIRWISE_CHOICE_UNSPECIFIED`, `BASELINE`, `CANDIDATE`, `TIE`. |

### `GoogleCloudAiplatformV1beta1PairwiseSummarizationQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute pairwise summarization quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1Part` fields

| Field | Type | Description |
|---|---|---|
| `audioMetadata` | GoogleCloudAiplatformV1beta1AudioMetadata | Optional. Audio metadata. The metadata should only be specified while the audio data is presented in inline_data or file_data. |
| `audioTranscription` | GoogleCloudAiplatformV1beta1AudioTranscription | Optional. Audio (input or output) transcription. This is only set when this `Part` contains audio data. |
| `codeExecutionResult` | GoogleCloudAiplatformV1beta1CodeExecutionResult | Optional. The result of executing the ExecutableCode. |
| `documentMetadata` | GoogleCloudAiplatformV1beta1DocumentMediaMetadata | Optional. Document metadata. The metadata should only be specified while the document data is presented in inline_data or file_data. |
| `executableCode` | GoogleCloudAiplatformV1beta1ExecutableCode | Optional. Code generated by the model that is intended to be executed. |
| `fileData` | GoogleCloudAiplatformV1beta1FileData | Optional. The URI-based data of the part. This can be used to include files from Google Cloud Storage. |
| `functionCall` | GoogleCloudAiplatformV1beta1FunctionCall | Optional. A predicted function call returned from the model. This contains the name of the function to call and the arguments to pass to the function. |
| `functionResponse` | GoogleCloudAiplatformV1beta1FunctionResponse | Optional. The result of a function call. This is used to provide the model with the result of a function call that it predicted. |
| `inlineData` | GoogleCloudAiplatformV1beta1Blob | Optional. The inline data content of the part. This can be used to include images, audio, or video in a request. |
| `mediaProcessing` | string enum | Optional. The strategy used by the model to process this part's media. This field is only meaningful for video parts (`inline_data` or `file_data` with a video MIME type). Non-video parts ignore this field. Values: `MEDIA_PROCESSING_UNSPECIFIED`, `STATIC`, `AGENTIC`. |
| `mediaResolution` | GoogleCloudAiplatformV1beta1PartMediaResolution | per part media resolution. Media resolution for the input media. |
| `speechMetadata` | GoogleCloudAiplatformV1beta1SpeechMetadata | Optional. Turn-level metadata for speech generation (e.g. Daikon speaker/style). May be set alongside `text` to attach speaker and style information to a text part. |
| `spreadsheetMetadata` | GoogleCloudAiplatformV1beta1SpreadsheetMetadata | Optional. Spreadsheet metadata. The metadata should only be specified while the spreadsheet data is presented in inline_data or file_data. |
| `text` | string | Optional. The text content of the part. When sent from the VSCode Gemini Code Assist extension, references to @mentioned items will be converted to markdown boldface text. For example `@my-repo` will be converted to and sent as `**my-repo**` by the IDE agent. |
| `thought` | boolean | Optional. Indicates whether the `part` represents the model's thought process or reasoning. |
| `thoughtSignature` | string (byte) | Optional. An opaque signature for the thought so it can be reused in subsequent requests. |
| `toolCall` | GoogleCloudAiplatformV1beta1PartToolCall | Optional. Server-side tool call. This field is populated when the model predicts a tool invocation that should be executed on the server. The client is expected to echo this message back to the API. |
| `toolResponse` | GoogleCloudAiplatformV1beta1PartToolResponse | Optional. The output from a server-side `ToolCall` execution. This field is populated by the client with the results of executing the corresponding `ToolCall`. |
| `videoMetadata` | GoogleCloudAiplatformV1beta1VideoMetadata | Optional. Video metadata. The metadata should only be specified while the video data is presented in inline_data or file_data. |

### `GoogleCloudAiplatformV1beta1PartMediaResolution` fields

| Field | Type | Description |
|---|---|---|
| `level` | string enum | The tokenization quality used for given media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `MEDIA_RESOLUTION_LOW`, `MEDIA_RESOLUTION_MEDIUM`, `MEDIA_RESOLUTION_HIGH`, `MEDIA_RESOLUTION_ULTRA_HIGH`. |

### `GoogleCloudAiplatformV1beta1PartToolCall` fields

| Field | Type | Description |
|---|---|---|
| `args` | `map<string, any>` | Optional. The tool call arguments. Example: {"arg1" : "value1", "arg2" : "value2" , ...} |
| `id` | string | Optional. Unique identifier of the tool call. The server returns the tool response with the matching `id`. |
| `toolType` | string enum | Optional. The type of tool that was called. Values: `TOOL_TYPE_UNSPECIFIED`, `GOOGLE_SEARCH_WEB`, `GOOGLE_SEARCH_IMAGE`, `URL_CONTEXT`, `GOOGLE_MAPS`, `MEDIA_PROCESSING`. |

### `GoogleCloudAiplatformV1beta1PartToolResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The identifier of the tool call this response is for. |
| `response` | `map<string, any>` | Optional. The tool response. |
| `toolType` | string enum | Optional. The type of tool that was called, matching the `tool_type` in the corresponding `ToolCall`. Values: `TOOL_TYPE_UNSPECIFIED`, `GOOGLE_SEARCH_WEB`, `GOOGLE_SEARCH_IMAGE`, `URL_CONTEXT`, `GOOGLE_MAPS`, `MEDIA_PROCESSING`. |

### `GoogleCloudAiplatformV1beta1PartialArg` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Optional. Represents a boolean value. |
| `jsonPath` | string | Required. A JSON Path (RFC 9535) to the argument being streamed. https://datatracker.ietf.org/doc/html/rfc9535. e.g. "$.foo.bar\[0\].data". |
| `nullValue` | string enum | Optional. Represents a null value. Values: `NULL_VALUE`. |
| `numberValue` | number (double) | Optional. Represents a double value. |
| `stringValue` | string | Optional. Represents a string value. |
| `willContinue` | boolean | Optional. Whether this is not the last part of the same json_path. If true, another PartialArg message for the current json_path is expected to follow. |

### `GoogleCloudAiplatformV1beta1PartnerModelTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `hyperParameters` | `map<string, any>` | Hyperparameters for tuning. The accepted hyper_parameters and their valid range of values will differ depending on the base model. |
| `trainingDatasetUri` | string | Required. Cloud Storage path to file containing training dataset for tuning. The dataset must be formatted as a JSONL file. |
| `validationDatasetUri` | string | Optional. Cloud Storage path to file containing validation dataset for tuning. The dataset must be formatted as a JSONL file. |

### `GoogleCloudAiplatformV1beta1PersistentDiskSpec` fields

| Field | Type | Description |
|---|---|---|
| `diskSizeGb` | string (int64) | Size in GB of the disk (default is 100GB). |
| `diskType` | string | Type of the disk (default is "pd-standard"). Valid values: "pd-ssd" (Persistent Disk Solid State Drive) "pd-standard" (Persistent Disk Hard Disk Drive) "pd-balanced" (Balanced Persistent Disk) "pd-extreme" (Extreme Persistent Disk) "hyperdisk-balanced" (Hyperdisk Balanced) "hyperdisk-extreme" (Hyperdisk Extreme) "hyperdisk-balanced-high-availability" (Hyperdisk Balanced High Availability) "hyperdisk-ml" (Hyperdisk ML) "hyperdisk-throughput" (Hyperdisk Throughput) |

### `GoogleCloudAiplatformV1beta1PersistentResource` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the PersistentResource was created. |
| `displayName` | string | Optional. The display name of the PersistentResource. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Customer-managed encryption key spec for a PersistentResource. If set, this PersistentResource and all sub-resources of this PersistentResource will be secured by this key. |
| `error` | GoogleRpcStatus | Output only. Only populated when persistent resource's state is `STOPPING` or `ERROR`. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize PersistentResource. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Immutable. Resource name of a PersistentResource. |
| `network` | string | Optional. The full name of the Compute Engine network to peered with Vertex AI to host the persistent resources. For example, `projects/12345/global/networks/myVPC`. Format is of the form `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in `12345`, and {network} is a network name. To specify this field, you must have already configured VPC Network Peering for Vertex AI (https://cloud.google.com/vertex-ai/docs/general/vpc-peering). If this field is left unspecified, the resources aren't peered with any network. |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1beta1PscInterfaceConfig | Optional. Configuration for PSC-I for PersistentResource. |
| `reservedIpRanges` | `array<string>` | Optional. A list of names for the reserved IP ranges under the VPC network that can be used for this persistent resource. If set, we will deploy the persistent resource within the provided IP ranges. Otherwise, the persistent resource is deployed to any IP ranges under the provided VPC network. Example: \['vertex-ai-ip-range'\]. |
| `resourcePools` | `array<GoogleCloudAiplatformV1beta1ResourcePool>` | Required. The spec of the pools of different resources. |
| `resourceRuntime` | GoogleCloudAiplatformV1beta1ResourceRuntime | Output only. Runtime information of the Persistent Resource. |
| `resourceRuntimeSpec` | GoogleCloudAiplatformV1beta1ResourceRuntimeSpec | Optional. Persistent Resource runtime spec. For example, used for Ray cluster configuration. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `startTime` | string (google-datetime) | Output only. Time when the PersistentResource for the first time entered the `RUNNING` state. |
| `state` | string enum | Output only. The detailed state of a Study. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `RUNNING`, `STOPPING`, `ERROR`, `REBOOTING`, `UPDATING`. |
| `updateTime` | string (google-datetime) | Output only. Time when the PersistentResource was most recently updated. |

### `GoogleCloudAiplatformV1beta1Persona` fields

| Field | Type | Description |
|---|---|---|
| `avatarUrl` | string | Optional. The URL of the agent's avatar. |
| `displayName` | string | Required. The display name of the agent. |
| `personality` | string | Optional. The personality style or behavioral trait of the agent. |
| `role` | string | Optional. The role of the agent (e.g., "Financial Analyst"). |

### `GoogleCloudAiplatformV1beta1PipelineJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Pipeline creation time. |
| `displayName` | string | The display name of the Pipeline. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a pipelineJob. If set, this PipelineJob and all of its sub-resources will be secured by this key. |
| `endTime` | string (google-datetime) | Output only. Pipeline end time. |
| `error` | GoogleRpcStatus | Output only. The error that occurred during pipeline execution. Only populated when the pipeline's state is FAILED or CANCELLED. |
| `jobDetail` | GoogleCloudAiplatformV1beta1PipelineJobDetail | Output only. The details of pipeline run. Not available in the list view. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize PipelineJob. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. Note there is some reserved label key for Vertex AI Pipelines. - `vertex-ai-pipelines-run-billing-id`, user set value will get overrided. |
| `name` | string | Output only. The resource name of the PipelineJob. |
| `network` | string | The full name of the Compute Engine network to which the Pipeline Job's workload should be peered. For example, `projects/12345/global/networks/myVPC`. Format is of the form `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in `12345`, and {network} is a network name. Private services access must already be configured for the network. Pipeline job will apply the network configuration to the Google Cloud resources being launched, if applied, such as Vertex AI Training or Dataflow job. If left unspecified, the workload is not peered with any network. |
| `originalPipelineJobId` | string (int64) | Optional. The original pipeline job id if this pipeline job is a rerun of a previous pipeline job. |
| `pipelineSpec` | `map<string, any>` | A compiled definition of a pipeline, represented as a `JSON` object. Defines the structure of the pipeline, including its components, tasks, and parameters. This specification is generated by compiling a pipeline function defined in `Python` using the `Kubeflow Pipelines SDK`. |
| `pipelineTaskRerunConfigs` | `array<GoogleCloudAiplatformV1beta1PipelineTaskRerunConfig>` | Optional. The rerun configs for each task in the pipeline job. By default, the rerun will: 1. Use the same input artifacts as the original run. 2. Use the same input parameters as the original run. 3. Skip all the tasks that are already succeeded in the original run. 4. Rerun all the tasks that are not succeeded in the original run. By providing this field, users can override the default behavior and specify the rerun config for each task. |
| `preflightValidations` | boolean | Optional. Whether to do component level validations before job creation. |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1beta1PscInterfaceConfig | Optional. Configuration for PSC-I for PipelineJob. |
| `reservedIpRanges` | `array<string>` | A list of names for the reserved ip ranges under the VPC network that can be used for this Pipeline Job's workload. If set, we will deploy the Pipeline Job's workload within the provided ip ranges. Otherwise, the job will be deployed to any ip ranges under the provided VPC network. Example: \['vertex-ai-ip-range'\]. |
| `runtimeConfig` | GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfig | Runtime config of the pipeline. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `scheduleName` | string | Output only. The schedule resource name. Only returned if the Pipeline is created by Schedule API. |
| `serviceAccount` | string | The service account that the pipeline workload runs as. If not specified, the Compute Engine default service account in the project will be used. See https://cloud.google.com/compute/docs/access/service-accounts#default_service_account Users starting the pipeline must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `startTime` | string (google-datetime) | Output only. Pipeline start time. |
| `state` | string enum | Output only. The detailed state of the job. Values: `PIPELINE_STATE_UNSPECIFIED`, `PIPELINE_STATE_QUEUED`, `PIPELINE_STATE_PENDING`, `PIPELINE_STATE_RUNNING`, `PIPELINE_STATE_SUCCEEDED`, `PIPELINE_STATE_FAILED`, `PIPELINE_STATE_CANCELLING`, `PIPELINE_STATE_CANCELLED`, `PIPELINE_STATE_PAUSED`. |
| `templateMetadata` | GoogleCloudAiplatformV1beta1PipelineTemplateMetadata | Output only. Pipeline template metadata. Will fill up fields if PipelineJob.template_uri is from supported template registry. |
| `templateUri` | string | A template uri from where the PipelineJob.pipeline_spec, if empty, will be downloaded. Currently, only uri from Vertex Template Registry & Gallery is supported. Reference to https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this PipelineJob was most recently updated. |

### `GoogleCloudAiplatformV1beta1PipelineJobDetail` fields

| Field | Type | Description |
|---|---|---|
| `pipelineContext` | GoogleCloudAiplatformV1beta1Context | Output only. The context of the pipeline. |
| `pipelineRunContext` | GoogleCloudAiplatformV1beta1Context | Output only. The context of the current pipeline run. |
| `taskDetails` | `array<GoogleCloudAiplatformV1beta1PipelineTaskDetail>` | Output only. The runtime details of the tasks under the pipeline. |

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfig` fields

| Field | Type | Description |
|---|---|---|
| `defaultRuntime` | GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigDefaultRuntime | Optional. The default runtime for the PipelineJob. If not set, Standard Vertex Custom Job(https://cloud.google.com/vertex-ai/docs/training/overview) is used as the runtime. If set, all pipeline tasks will run on the default runtime unless a task is a GCPC custom job component (https://cloud.google.com/vertex-ai/docs/pipelines/customjob-component) based task. If the task is based on a GCPC custom job component, it runs solely according to the component's configuration. |
| `failurePolicy` | string enum | Represents the failure policy of a pipeline. Currently, the default of a pipeline is that the pipeline will continue to run until no more tasks can be executed, also known as PIPELINE_FAILURE_POLICY_FAIL_SLOW. However, if a pipeline is set to PIPELINE_FAILURE_POLICY_FAIL_FAST, it will stop scheduling any new tasks when a task has failed. Any scheduled tasks will continue to completion. Values: `PIPELINE_FAILURE_POLICY_UNSPECIFIED`, `PIPELINE_FAILURE_POLICY_FAIL_SLOW`, `PIPELINE_FAILURE_POLICY_FAIL_FAST`. |
| `gcsOutputDirectory` | string | Required. A path in a Cloud Storage bucket, which will be treated as the root output directory of the pipeline. It is used by the system to generate the paths of output artifacts. The artifact paths are generated with a sub-path pattern `{job_id}/{task_id}/{output_key}` under the specified output directory. The service account specified in this pipeline must have the `storage.objects.get` and `storage.objects.create` permissions for this bucket. |
| `inputArtifacts` | `map<string, GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigInputArtifact>` | The runtime artifacts of the PipelineJob. The key will be the input artifact name and the value would be one of the InputArtifact. |
| `parameterValues` | `map<string, any>` | The runtime parameters of the PipelineJob. The parameters will be passed into PipelineJob.pipeline_spec to replace the placeholders at runtime. This field is used by pipelines built using `PipelineJob.pipeline_spec.schema_version` 2.1.0, such as pipelines built using Kubeflow Pipelines SDK 1.9 or higher and the v2 DSL. |
| `parameters` | `map<string, GoogleCloudAiplatformV1beta1Value>` | Deprecated. Use RuntimeConfig.parameter_values instead. The runtime parameters of the PipelineJob. The parameters will be passed into PipelineJob.pipeline_spec to replace the placeholders at runtime. This field is used by pipelines built using `PipelineJob.pipeline_spec.schema_version` 2.0.0 or lower, such as pipelines built using Kubeflow Pipelines SDK 1.8 or lower. REST JSON field name of the replacement (a separate field with its own type; see its row): `parameterValues` (`parameter_values` in the description). |

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigDefaultRuntime` fields

| Field | Type | Description |
|---|---|---|
| `persistentResourceRuntimeDetail` | GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigPersistentResourceRuntimeDetail | Persistent resource based runtime detail. |

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigInputArtifact` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | Artifact resource id from MLMD. Which is the last portion of an artifact resource name: `projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifact_id}`. The artifact must stay within the same project, location and default metadatastore as the pipeline. |

### `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfigPersistentResourceRuntimeDetail` fields

| Field | Type | Description |
|---|---|---|
| `persistentResourceName` | string | Persistent resource name. Format: `projects/{project}/locations/{location}/persistentResources/{persistent_resource}` |
| `taskResourceUnavailableTimeoutBehavior` | string enum | Specifies the behavior to take if the timeout is reached. Values: `TASK_RESOURCE_UNAVAILABLE_TIMEOUT_BEHAVIOR_UNSPECIFIED`, `FAIL`, `FALL_BACK_TO_ON_DEMAND`. |
| `taskResourceUnavailableWaitTimeMs` | string (int64) | The max time a pipeline task waits for the required CPU, memory, or accelerator resource to become available from the specified persistent resource. Default wait time is 0. |

### `GoogleCloudAiplatformV1beta1PipelineTaskDetail` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Task create time. |
| `endTime` | string (google-datetime) | Output only. Task end time. |
| `error` | GoogleRpcStatus | Output only. The error that occurred during task execution. Only populated when the task's state is FAILED or CANCELLED. |
| `execution` | GoogleCloudAiplatformV1beta1Execution | Output only. The execution metadata of the task. |
| `executorDetail` | GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetail | Output only. The detailed execution info. |
| `inputs` | `map<string, GoogleCloudAiplatformV1beta1PipelineTaskDetailArtifactList>` | Output only. The runtime input artifacts of the task. |
| `outputs` | `map<string, GoogleCloudAiplatformV1beta1PipelineTaskDetailArtifactList>` | Output only. The runtime output artifacts of the task. |
| `parentTaskId` | string (int64) | Output only. The id of the parent task if the task is within a component scope. Empty if the task is at the root level. |
| `pipelineTaskStatus` | `array<GoogleCloudAiplatformV1beta1PipelineTaskDetailPipelineTaskStatus>` | Output only. A list of task status. This field keeps a record of task status evolving over time. |
| `startTime` | string (google-datetime) | Output only. Task start time. |
| `state` | string enum | Output only. State of the task. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `CANCEL_PENDING`, `CANCELLING`, `CANCELLED`, `FAILED`, `SKIPPED`, `NOT_TRIGGERED`. |
| `taskId` | string (int64) | Output only. The system generated ID of the task. |
| `taskName` | string | Output only. The user specified name of the task that is defined in pipeline_spec. |
| `taskUniqueName` | string | Output only. The unique name of a task. This field is used by rerun pipeline job. Console UI and Vertex AI SDK will support triggering pipeline job reruns. The name is constructed by concatenating all the parent tasks name with the task name. For example, if a task named "child_task" has a parent task named "parent_task_1" and parent task 1 has a parent task named "parent_task_2", the task unique name will be "parent_task_2.parent_task_1.child_task". |

### `GoogleCloudAiplatformV1beta1PipelineTaskDetailArtifactList` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<GoogleCloudAiplatformV1beta1Artifact>` | Output only. A list of artifact metadata. |

### `GoogleCloudAiplatformV1beta1PipelineTaskDetailPipelineTaskStatus` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Output only. The error that occurred during the state. May be set when the state is any of the non-final state (PENDING/RUNNING/CANCELLING) or FAILED state. If the state is FAILED, the error here is final and not going to be retried. If the state is a non-final state, the error indicates a system-error being retried. |
| `state` | string enum | Output only. The state of the task. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `CANCEL_PENDING`, `CANCELLING`, `CANCELLED`, `FAILED`, `SKIPPED`, `NOT_TRIGGERED`. |
| `updateTime` | string (google-datetime) | Output only. Update time of this status. |

### `GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetail` fields

| Field | Type | Description |
|---|---|---|
| `containerDetail` | GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetailContainerDetail | Output only. The detailed info for a container executor. |
| `customJobDetail` | GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetailCustomJobDetail | Output only. The detailed info for a custom job executor. |

### `GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetailContainerDetail` fields

| Field | Type | Description |
|---|---|---|
| `failedMainJobs` | `array<string>` | Output only. The names of the previously failed CustomJob for the main container executions. The list includes the all attempts in chronological order. |
| `failedPreCachingCheckJobs` | `array<string>` | Output only. The names of the previously failed CustomJob for the pre-caching-check container executions. This job will be available if the PipelineJob.pipeline_spec specifies the `pre_caching_check` hook in the lifecycle events. The list includes the all attempts in chronological order. |
| `mainJob` | string | Output only. The name of the CustomJob for the main container execution. |
| `preCachingCheckJob` | string | Output only. The name of the CustomJob for the pre-caching-check container execution. This job will be available if the PipelineJob.pipeline_spec specifies the `pre_caching_check` hook in the lifecycle events. |

### `GoogleCloudAiplatformV1beta1PipelineTaskExecutorDetailCustomJobDetail` fields

| Field | Type | Description |
|---|---|---|
| `failedJobs` | `array<string>` | Output only. The names of the previously failed CustomJob. The list includes the all attempts in chronological order. |
| `job` | string | Output only. The name of the CustomJob. |

### `GoogleCloudAiplatformV1beta1PipelineTaskRerunConfig` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | GoogleCloudAiplatformV1beta1PipelineTaskRerunConfigInputs | Optional. The runtime input of the task overridden by the user. |
| `skipDownstreamTasks` | boolean | Optional. Whether to skip downstream tasks. Default value is False. |
| `skipTask` | boolean | Optional. Whether to skip this task. Default value is False. |
| `taskId` | string (int64) | Optional. The system generated ID of the task. Retrieved from original run. |
| `taskName` | string | Optional. The name of the task. |

### `GoogleCloudAiplatformV1beta1PipelineTaskRerunConfigArtifactList` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<GoogleCloudAiplatformV1beta1RuntimeArtifact>` | Optional. A list of artifact metadata. |

### `GoogleCloudAiplatformV1beta1PipelineTaskRerunConfigInputs` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `map<string, GoogleCloudAiplatformV1beta1PipelineTaskRerunConfigArtifactList>` | Optional. Input artifacts. |
| `parameterValues` | `map<string, any>` | Optional. Input parameters. |

### `GoogleCloudAiplatformV1beta1PipelineTemplateMetadata` fields

| Field | Type | Description |
|---|---|---|
| `version` | string | The version_name in artifact registry. Will always be presented in output if the PipelineJob.template_uri is from supported template registry. Format is "sha256:abcdef123456...". |

### `GoogleCloudAiplatformV1beta1PointwiseMetricInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1PointwiseMetricInstance | Required. Pointwise metric instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1PointwiseMetricSpec | Required. Spec for pointwise metric. |

### `GoogleCloudAiplatformV1beta1PointwiseMetricInstance` fields

| Field | Type | Description |
|---|---|---|
| `contentMapInstance` | GoogleCloudAiplatformV1beta1ContentMap | Key-value contents for the mutlimodality input, including text, image, video, audio, and pdf, etc. The key is placeholder in metric prompt template, and the value is the multimodal content. |
| `jsonInstance` | string | Instance specified as a json string. String key-value pairs are expected in the json_instance to render PointwiseMetricSpec.instance_prompt_template. |

### `GoogleCloudAiplatformV1beta1PointwiseMetricResult` fields

| Field | Type | Description |
|---|---|---|
| `customOutput` | GoogleCloudAiplatformV1beta1CustomOutput | Output only. Spec for custom output. |
| `explanation` | string | Output only. Explanation for pointwise metric score. |
| `score` | number (float) | Output only. Pointwise metric score. |

### `GoogleCloudAiplatformV1beta1PointwiseMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `customOutputFormatConfig` | GoogleCloudAiplatformV1beta1CustomOutputFormatConfig | Optional. CustomOutputFormatConfig allows customization of metric output. By default, metrics return a score and explanation. When this config is set, the default output is replaced with either: - The raw output string. - A parsed output based on a user-defined schema. If a custom format is chosen, the `score` and `explanation` fields in the corresponding metric result will be empty. |
| `metricPromptTemplate` | string | Required. Metric prompt template for pointwise metric. |
| `systemInstruction` | string | Optional. System instructions for pointwise metric. |

### `GoogleCloudAiplatformV1beta1Port` fields

| Field | Type | Description |
|---|---|---|
| `containerPort` | integer (int32) | The number of the port to expose on the pod's IP address. Must be a valid port number, between 1 and 65535 inclusive. |

### `GoogleCloudAiplatformV1beta1PostStartupScriptConfig` fields

| Field | Type | Description |
|---|---|---|
| `postStartupScript` | string | Optional. Post startup script to run after runtime is started. |
| `postStartupScriptBehavior` | string enum | Optional. Post startup script behavior that defines download and execution behavior. Values: `POST_STARTUP_SCRIPT_BEHAVIOR_UNSPECIFIED`, `RUN_ONCE`, `RUN_EVERY_START`, `DOWNLOAD_AND_RUN_EVERY_START`. |
| `postStartupScriptUrl` | string | Optional. Post startup script url to download. Example: `gs://bucket/script.sh` |

### `GoogleCloudAiplatformV1beta1PreTunedModel` fields

| Field | Type | Description |
|---|---|---|
| `baseModel` | string | Output only. The name of the base model this PreTunedModel was tuned from. |
| `checkpointId` | string | Optional. The source checkpoint id. If not specified, the default checkpoint will be used. |
| `tunedModelName` | string | The resource name of the Model. E.g., a model resource name with a specified version id or alias: `projects/{project}/locations/{location}/models/{model}@{version_id}` `projects/{project}/locations/{location}/models/{model}@{alias}` Or, omit the version id to use the default version: `projects/{project}/locations/{location}/models/{model}` |

### `GoogleCloudAiplatformV1beta1PrebuiltVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `voiceName` | string | The name of the prebuilt voice to use. |

### `GoogleCloudAiplatformV1beta1PredefinedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricSpecName` | string | Required. The name of a pre-defined metric, such as "instruction_following_v1" or "text_quality_v1". |
| `metricSpecParameters` | `map<string, any>` | Optional. The parameters needed to run the pre-defined metric. |
| `stepAutoraterConfigs` | `map<string, GoogleCloudAiplatformV1beta1AutoraterConfig>` | Optional. Per-step autorater overrides for this predefined metric. Keys are evaluation stage names (snake_case). Valid keys: "intent_extraction", "rubric_generation", "rubric_validation". Unknown keys return INVALID_ARGUMENT. |

### `GoogleCloudAiplatformV1beta1PredefinedSplit` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The key is a name of one of the Dataset's data columns. The value of the key (either the label's value or value in the column) must be one of {`training`, `validation`, `test`}, and it defines to which set the given piece of data is assigned. If for a piece of data the key is not present or has an invalid value, that piece is ignored by the pipeline. |

### `GoogleCloudAiplatformV1beta1PredictLongRunningRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<any>` | Required. The instances that are the input to the prediction call. A DeployedModel may have an upper limit on the number of instances it supports per request, and when it is exceeded the prediction call errors in case of AutoML Models, or, in case of customer created Models, the behaviour is as documented by that Model. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. It is used for billing and reporting only. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `parameters` | any | Optional. The parameters that govern the prediction. The schema of the parameters may be specified via Endpoint's DeployedModels' Model's PredictSchemata's parameters_schema_uri. |

### `GoogleCloudAiplatformV1beta1PredictLongRunningResponse` fields

| Field | Type | Description |
|---|---|---|
| `generateVideoResponse` | GoogleCloudAiplatformV1beta1GenerateVideoResponse | The response of the video generation prediction. |

### `GoogleCloudAiplatformV1beta1PredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<any>` | Required. The instances that are the input to the prediction call. A DeployedModel may have an upper limit on the number of instances it supports per request, and when it is exceeded the prediction call errors in case of AutoML Models, or, in case of customer created Models, the behaviour is as documented by that Model. The schema of any single instance may be specified via Endpoint's DeployedModels' Model's PredictSchemata's instance_schema_uri. |
| `labels` | `map<string, string>` | Optional. The user labels for Imagen billing usage only. Only Imagen supports labels. For other use cases, it will be ignored. |
| `parameters` | any | The parameters that govern the prediction. The schema of the parameters may be specified via Endpoint's DeployedModels' Model's PredictSchemata's parameters_schema_uri. |

### `GoogleCloudAiplatformV1beta1PredictRequestResponseLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1beta1BigQueryDestination | BigQuery table for logging. If only given a project, a new dataset will be created with name `logging__` where will be made BigQuery-dataset-name compatible (e.g. most special characters will become underscores). If no table name is given, a new table will be created with name `request_response_logging` |
| `enableOtelLogging` | boolean | This field is used for large models. If true, in addition to the original large model logs, logs will be converted in OTel schema format, and saved in otel_log column. Default value is false. |
| `enabled` | boolean | If logging is enabled or not. |
| `errorSamplingRate` | number (double) | Optional. Percentage of failed requests to be logged, expressed as a fraction in range \[0,1\]. Only non-transient errors will be logged (currently `500/Internal` errors). |
| `requestResponseLoggingSchemaVersion` | string | Output only. The schema version used in creating the BigQuery table for the request response logging. The versions are "v1" and "v2". The current default version is "v1". |
| `samplingRate` | number (double) | Percentage of requests to be logged, expressed as a fraction in range(0,1\]. |

### `GoogleCloudAiplatformV1beta1PredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | ID of the Endpoint's DeployedModel that served this prediction. |
| `metadata` | any | Output only. Request-level metadata returned by the model. The metadata type will be dependent upon the model implementation. |
| `model` | string | Output only. The resource name of the Model which is deployed as the DeployedModel that this prediction hits. |
| `modelDisplayName` | string | Output only. The display name of the Model which is deployed as the DeployedModel that this prediction hits. |
| `modelVersionId` | string | Output only. The version ID of the Model which is deployed as the DeployedModel that this prediction hits. |
| `predictions` | `array<any>` | The predictions that are the output of the predictions call. The schema of any single prediction may be specified via Endpoint's DeployedModels' Model's PredictSchemata's prediction_schema_uri. |

### `GoogleCloudAiplatformV1beta1PredictSchemata` fields

| Field | Type | Description |
|---|---|---|
| `instanceSchemaUri` | string | Immutable. Points to a YAML file stored on Google Cloud Storage describing the format of a single instance, which are used in PredictRequest.instances, ExplainRequest.instances and BatchPredictionJob.input_config. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models always have this field populated by Vertex AI. Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `parametersSchemaUri` | string | Immutable. Points to a YAML file stored on Google Cloud Storage describing the parameters of prediction and explanation via PredictRequest.parameters, ExplainRequest.parameters and BatchPredictionJob.model_parameters. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models always have this field populated by Vertex AI, if no parameters are supported, then it is set to an empty string. Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `predictionSchemaUri` | string | Immutable. Points to a YAML file stored on Google Cloud Storage describing the format of a single prediction produced by this Model, which are returned via PredictResponse.predictions, ExplainResponse.explanations, and BatchPredictionJob.output_config. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models always have this field populated by Vertex AI. Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |

### `GoogleCloudAiplatformV1beta1PreferenceOptimizationDataStats` fields

| Field | Type | Description |
|---|---|---|
| `droppedExampleIndices` | `array<string (int64)>` | Output only. A partial sample of the indices (starting from 1) of the dropped examples. |
| `droppedExampleReasons` | `array<string>` | Output only. For each index in `dropped_example_indices`, the user-facing reason why the example was dropped. |
| `scoreVariancePerExampleDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for scores variance per example. |
| `scoresDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for scores. |
| `totalBillableTokenCount` | string (int64) | Output only. Number of billable tokens in the tuning dataset. |
| `tuningDatasetExampleCount` | string (int64) | Output only. Number of examples in the tuning dataset. |
| `tuningStepCount` | string (int64) | Output only. Number of tuning steps for this Tuning Job. |
| `userDatasetExamples` | `array<GoogleCloudAiplatformV1beta1GeminiPreferenceExample>` | Output only. Sample user examples in the training dataset. |
| `userInputTokenDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for the user input tokens. |
| `userOutputTokenDistribution` | GoogleCloudAiplatformV1beta1DatasetDistribution | Output only. Dataset distributions for the user output tokens. |

### `GoogleCloudAiplatformV1beta1PreferenceOptimizationHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. Adapter size for preference optimization. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_ONE`, `ADAPTER_SIZE_TWO`, `ADAPTER_SIZE_FOUR`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `beta` | number (double) | Optional. Weight for KL Divergence regularization. |
| `epochCount` | string (int64) | Optional. Number of complete passes the model makes over the entire training dataset during training. |
| `learningRateMultiplier` | number (double) | Optional. Multiplier for adjusting the default learning rate. |

### `GoogleCloudAiplatformV1beta1PreferenceOptimizationSpec` fields

| Field | Type | Description |
|---|---|---|
| `exportLastCheckpointOnly` | boolean | Optional. If set to true, disable intermediate checkpoints for Preference Optimization and only the last checkpoint will be exported. Otherwise, enable intermediate checkpoints for Preference Optimization. Default is false. |
| `hyperParameters` | GoogleCloudAiplatformV1beta1PreferenceOptimizationHyperParameters | Optional. Hyperparameters for Preference Optimization. |
| `trainingDatasetUri` | string | Required. Cloud Storage path to file containing training dataset for preference optimization tuning. The dataset must be formatted as a JSONL file. |
| `validationDatasetUri` | string | Optional. Cloud Storage path to file containing validation dataset for preference optimization tuning. The dataset must be formatted as a JSONL file. |

### `GoogleCloudAiplatformV1beta1Presets` fields

| Field | Type | Description |
|---|---|---|
| `modality` | string enum | The modality of the uploaded model, which automatically configures the distance measurement and feature normalization for the underlying example index and queries. If your model does not precisely fit one of these types, it is okay to choose the closest type. Values: `MODALITY_UNSPECIFIED`, `IMAGE`, `TEXT`, `TABULAR`. |
| `query` | string enum | Preset option controlling parameters for speed-precision trade-off when querying for examples. If omitted, defaults to `PRECISE`. Values: `PRECISE`, `FAST`. |

### `GoogleCloudAiplatformV1beta1Principal` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Optional. The system unique identifier of the principal. |
| `type` | string enum | Optional. The type of the principal. Values: `TYPE_UNSPECIFIED`, `USER`. |

### `GoogleCloudAiplatformV1beta1PrivateEndpoints` fields

| Field | Type | Description |
|---|---|---|
| `explainHttpUri` | string | Output only. Http(s) path to send explain requests. |
| `healthHttpUri` | string | Output only. Http(s) path to send health check requests. |
| `predictHttpUri` | string | Output only. Http(s) path to send prediction requests. |
| `serviceAttachment` | string | Output only. The name of the service attachment resource. Populated if private service connect is enabled. |

### `GoogleCloudAiplatformV1beta1PrivateServiceConnectConfig` fields

| Field | Type | Description |
|---|---|---|
| `enablePrivateServiceConnect` | boolean | Required. If true, expose the IndexEndpoint via private service connect. |
| `enableSecurePrivateServiceConnect` | boolean | Optional. If set to true, enable secure private service connect with IAM authorization. Otherwise, private service connect will be done without authorization. Note latency will be slightly increased if authorization is enabled. |
| `projectAllowlist` | `array<string>` | A list of Projects from which the forwarding rule will target the service attachment. |
| `pscAutomationConfigs` | `array<GoogleCloudAiplatformV1beta1PSCAutomationConfig>` | Optional. List of projects and networks where the PSC endpoints will be created. This field is used by Online Inference(Prediction) only. |
| `serviceAttachment` | string | Output only. The name of the generated service attachment resource. This is only populated if the endpoint is deployed with PrivateServiceConnect. |

### `GoogleCloudAiplatformV1beta1Probe` fields

| Field | Type | Description |
|---|---|---|
| `exec` | GoogleCloudAiplatformV1beta1ProbeExecAction | ExecAction probes the health of a container by executing a command. |
| `failureThreshold` | integer (int32) | Number of consecutive failures before the probe is considered failed. Defaults to 3. Minimum value is 1. Maps to Kubernetes probe argument 'failureThreshold'. |
| `grpc` | GoogleCloudAiplatformV1beta1ProbeGrpcAction | GrpcAction probes the health of a container by sending a gRPC request. |
| `httpGet` | GoogleCloudAiplatformV1beta1ProbeHttpGetAction | HttpGetAction probes the health of a container by sending an HTTP GET request. |
| `initialDelaySeconds` | integer (int32) | Number of seconds to wait before starting the probe. Defaults to 0. Minimum value is 0. Maps to Kubernetes probe argument 'initialDelaySeconds'. |
| `periodSeconds` | integer (int32) | How often (in seconds) to perform the probe. Default to 10 seconds. Minimum value is 1. Must be less than timeout_seconds. Maps to Kubernetes probe argument 'periodSeconds'. |
| `successThreshold` | integer (int32) | Number of consecutive successes before the probe is considered successful. Defaults to 1. Minimum value is 1. Maps to Kubernetes probe argument 'successThreshold'. |
| `tcpSocket` | GoogleCloudAiplatformV1beta1ProbeTcpSocketAction | TcpSocketAction probes the health of a container by opening a TCP socket connection. |
| `timeoutSeconds` | integer (int32) | Number of seconds after which the probe times out. Defaults to 1 second. Minimum value is 1. Must be greater or equal to period_seconds. Maps to Kubernetes probe argument 'timeoutSeconds'. |

### `GoogleCloudAiplatformV1beta1ProbeExecAction` fields

| Field | Type | Description |
|---|---|---|
| `command` | `array<string>` | Command is the command line to execute inside the container, the working directory for the command is root ('/') in the container's filesystem. The command is simply exec'd, it is not run inside a shell, so traditional shell instructions ('\|', etc) won't work. To use a shell, you need to explicitly call out to that shell. Exit status of 0 is treated as live/healthy and non-zero is unhealthy. |

### `GoogleCloudAiplatformV1beta1ProbeGrpcAction` fields

| Field | Type | Description |
|---|---|---|
| `port` | integer (int32) | Port number of the gRPC service. Number must be in the range 1 to 65535. |
| `service` | string | Service is the name of the service to place in the gRPC HealthCheckRequest. See https://github.com/grpc/grpc/blob/master/doc/health-checking.md. If this is not specified, the default behavior is defined by gRPC. |

### `GoogleCloudAiplatformV1beta1ProbeHttpGetAction` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Host name to connect to, defaults to the model serving container's IP. You probably want to set "Host" in httpHeaders instead. |
| `httpHeaders` | `array<GoogleCloudAiplatformV1beta1ProbeHttpHeader>` | Custom headers to set in the request. HTTP allows repeated headers. |
| `path` | string | Path to access on the HTTP server. |
| `port` | integer (int32) | Number of the port to access on the container. Number must be in the range 1 to 65535. |
| `scheme` | string | Scheme to use for connecting to the host. Defaults to HTTP. Acceptable values are "HTTP" or "HTTPS". |

### `GoogleCloudAiplatformV1beta1ProbeHttpHeader` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The header field name. This will be canonicalized upon output, so case-variant names will be understood as the same header. |
| `value` | string | The header field value |

### `GoogleCloudAiplatformV1beta1ProbeTcpSocketAction` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Optional: Host name to connect to, defaults to the model serving container's IP. |
| `port` | integer (int32) | Number of the port to access on the container. Number must be in the range 1 to 65535. |

### `GoogleCloudAiplatformV1beta1ProcessDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Optional. The GCS bucket to store the processed videos and captions data. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | Optional. A JSONL file containing a list of files to process stored in the user's GCS bucket. |
| `inputBucketProjectNumber` | string (int64) | Optional. The project number of the project that the user expects to own the input Cloud Storage bucket referenced by gcs_source. The service verifies that the bucket is actually owned by this project before reading from it, in order to prevent bucket squatting. If unset, the bucket is verified to be owned by the project the request is made for (parent). |
| `outputBucketProjectNumber` | string (int64) | Optional. The project number of the project that the user expects to own the output Cloud Storage bucket referenced by gcs_destination. The service verifies that the bucket is actually owned by this project before writing to it, in order to prevent bucket squatting. If unset, the bucket is verified to be owned by the project the request is made for (parent). |
| `veoSpec` | GoogleCloudAiplatformV1beta1ProcessDataRequestVeoSpec | Optional. Spec for Veo data processing. |

### `GoogleCloudAiplatformV1beta1ProcessDataRequestVeoSpec` fields

| Field | Type | Description |
|---|---|---|
| `outpaintingMode` | string enum | Optional. The mode of Veo Outpainting data processing to perform. Required (`DATA_PREPARATION` or `OUTPAINTING`) when `process_type` is `VEO_OUTPAINTING` (`OUTPAINTING_MODE_UNSPECIFIED` is rejected with `INVALID_ARGUMENT`). Must not be set when `process_type` is not `VEO_OUTPAINTING` (rejected with `INVALID_ARGUMENT`). Values: `OUTPAINTING_MODE_UNSPECIFIED`, `DATA_PREPARATION`, `OUTPAINTING`. |
| `processType` | string enum | Optional. The type of data processing to perform. Values: `VEO_V1_AND_V2_DEFAULT`, `VEO_V3`, `VEO_OUTPAINTING`. |

### `GoogleCloudAiplatformV1beta1PscAutomatedEndpoints` fields

| Field | Type | Description |
|---|---|---|
| `matchAddress` | string | Ip Address created by the automated forwarding rule. |
| `network` | string | Corresponding network in pscAutomationConfigs. |
| `projectId` | string | Corresponding project_id in pscAutomationConfigs |

### `GoogleCloudAiplatformV1beta1PscInterfaceConfig` fields

| Field | Type | Description |
|---|---|---|
| `dnsPeeringConfigs` | `array<GoogleCloudAiplatformV1beta1DnsPeeringConfig>` | Optional. DNS peering configurations. When specified, Vertex AI will attempt to configure DNS peering zones in the tenant project VPC to resolve the specified domains using the target network's Cloud DNS. The user must grant the dns.peer role to the Vertex AI Service Agent on the target project. |
| `networkAttachment` | string | Optional. The name of the Compute Engine network attachment (https://cloud.google.com/vpc/docs/about-network-attachments) to attach to the resource within the region and user project. To specify this field, you must have already created a network attachment (https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments). This field is only used for resources using PSC-I. |

### `GoogleCloudAiplatformV1beta1PublisherModel` fields

| Field | Type | Description |
|---|---|---|
| `frameworks` | `array<string>` | Optional. Additional information about the model's Frameworks. |
| `launchStage` | string enum | Optional. Indicates the launch stage of the model. Values: `LAUNCH_STAGE_UNSPECIFIED`, `EXPERIMENTAL`, `PRIVATE_PREVIEW`, `PUBLIC_PREVIEW`, `GA`. |
| `name` | string | Output only. Identifier. The resource name of the PublisherModel. |
| `openSourceCategory` | string enum | Required. Indicates the open source category of the publisher model. Values: `OPEN_SOURCE_CATEGORY_UNSPECIFIED`, `PROPRIETARY`, `GOOGLE_OWNED_OSS_WITH_GOOGLE_CHECKPOINT`, `THIRD_PARTY_OWNED_OSS_WITH_GOOGLE_CHECKPOINT`, `GOOGLE_OWNED_OSS`, `THIRD_PARTY_OWNED_OSS`. |
| `parent` | GoogleCloudAiplatformV1beta1PublisherModelParent | Optional. The parent that this model was customized from. E.g., Vision API, Natural Language API, LaMDA, T5, etc. Foundation models don't have parents. |
| `predictSchemata` | GoogleCloudAiplatformV1beta1PredictSchemata | Optional. The schemata that describes formats of the PublisherModel's predictions and explanations as given and returned via PredictionService.Predict. |
| `publisherModelTemplate` | string | Optional. Output only. Immutable. Used to indicate this model has a publisher model and provide the template of the publisher model resource name. |
| `supportedActions` | GoogleCloudAiplatformV1beta1PublisherModelCallToAction | Optional. Supported call-to-action options. |
| `versionId` | string | Output only. Immutable. The version ID of the PublisherModel. A new version is committed when a new model version is uploaded under an existing model id. It is an auto-incrementing decimal number in string representation. |
| `versionState` | string enum | Optional. Indicates the state of the model version. Values: `VERSION_STATE_UNSPECIFIED`, `VERSION_STATE_STABLE`, `VERSION_STATE_UNSTABLE`. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToAction` fields

| Field | Type | Description |
|---|---|---|
| `createApplication` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Create application using the PublisherModel. |
| `deploy` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeploy | Optional. Deploy the PublisherModel to Vertex Endpoint. |
| `deployGke` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployGke | Optional. Deploy PublisherModel to Google Kubernetes Engine. |
| `multiDeployVertex` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployVertex | Optional. Multiple setups to deploy the PublisherModel to Vertex Endpoint. |
| `openEvaluationPipeline` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Open evaluation pipeline of the PublisherModel. |
| `openFineTuningPipeline` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Open fine-tuning pipeline of the PublisherModel. |
| `openFineTuningPipelines` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionOpenFineTuningPipelines | Optional. Open fine-tuning pipelines of the PublisherModel. |
| `openGenerationAiStudio` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Open in Generation AI Studio. |
| `openGenie` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Open Genie / Playground. |
| `openNotebook` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Open notebook of the PublisherModel. |
| `openNotebooks` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionOpenNotebooks | Optional. Open notebooks of the PublisherModel. |
| `openPromptTuningPipeline` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Open prompt-tuning pipeline of the PublisherModel. |
| `requestAccess` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences | Optional. Request for access. |
| `viewRestApi` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionViewRestApi | Optional. To view Rest API docs. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeploy` fields

| Field | Type | Description |
|---|---|---|
| `artifactUri` | string | Optional. The path to the directory containing the Model artifact and any of its supporting files. |
| `automaticResources` | GoogleCloudAiplatformV1beta1AutomaticResources | A description of resources that to large degree are decided by Vertex AI, and require only a modest additional configuration. |
| `containerSpec` | GoogleCloudAiplatformV1beta1ModelContainerSpec | Optional. The specification of the container that is to be used when deploying this Model in Vertex AI. Not present for Large Models. |
| `dedicatedResources` | GoogleCloudAiplatformV1beta1DedicatedResources | A description of resources that are dedicated to the DeployedModel, and that need a higher degree of manual configuration. |
| `deployMetadata` | GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployDeployMetadata | Optional. Metadata information about this deployment config. |
| `deployTaskName` | string | Optional. The name of the deploy task (e.g., "text to image generation"). |
| `largeModelReference` | GoogleCloudAiplatformV1beta1LargeModelReference | Optional. Large model reference. When this is set, model_artifact_spec is not needed. |
| `modelDisplayName` | string | Optional. Default model display name. |
| `publicArtifactUri` | string | Optional. The signed URI for ephemeral Cloud Storage access to model artifact. |
| `sharedResources` | string | The resource name of the shared DeploymentResourcePool to deploy on. Format: `projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `title` | string | Required. The title of the regional resource reference. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployDeployMetadata` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. Labels for the deployment config. For managing deployment config like verifying, source of deployment config, etc. |
| `sampleRequest` | string | Optional. Sample request for deployed endpoint. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployGke` fields

| Field | Type | Description |
|---|---|---|
| `gkeYamlConfigs` | `array<string>` | Optional. GKE deployment configuration in yaml format. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeployVertex` fields

| Field | Type | Description |
|---|---|---|
| `multiDeployVertex` | `array<GoogleCloudAiplatformV1beta1PublisherModelCallToActionDeploy>` | Optional. One click deployment configurations. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionOpenFineTuningPipelines` fields

| Field | Type | Description |
|---|---|---|
| `fineTuningPipelines` | `array<GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences>` | Required. Regional resource references to fine tuning pipelines. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionOpenNotebooks` fields

| Field | Type | Description |
|---|---|---|
| `notebooks` | `array<GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences>` | Required. Regional resource references to notebooks. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionRegionalResourceReferences` fields

| Field | Type | Description |
|---|---|---|
| `colabNotebookDisabled` | boolean | Optional. For notebook resource. When set to true, the Colab Enterprise link will be disabled in the "open notebook" dialog in UI. |
| `references` | `map<string, GoogleCloudAiplatformV1beta1PublisherModelResourceReference>` | Required. |
| `resourceDescription` | string | Optional. Description of the resource. |
| `resourceTitle` | string | Optional. Title of the resource. |
| `resourceUseCase` | string | Optional. Use case (CUJ) of the resource. |
| `supportsWorkbench` | boolean | Optional. For notebook resource, whether the notebook supports Workbench. |
| `title` | string | Required. |

### `GoogleCloudAiplatformV1beta1PublisherModelCallToActionViewRestApi` fields

| Field | Type | Description |
|---|---|---|
| `documentations` | `array<GoogleCloudAiplatformV1beta1PublisherModelDocumentation>` | Required. |
| `title` | string | Required. The title of the view rest API. |

### `GoogleCloudAiplatformV1beta1PublisherModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `claudeFeatureConfig` | GoogleCloudAiplatformV1beta1PublisherModelConfigClaudeFeatureConfig | Optional. Config for Claude-specific features. |
| `dataSharingEnabledProvider` | string enum | Optional. The model provider (publisher) for which the customer has enabled data sharing. For publisher models that are configured to require data sharing, a prediction request is only allowed when the model's publisher matches this provider. Otherwise, the request is rejected. Values: `MODEL_PROVIDER_UNSPECIFIED`, `ANTHROPIC`. |
| `inferenceEventLoggingConfig` | GoogleCloudAiplatformV1beta1InferenceEventLoggingConfig | Optional. Turns the per-request `aiplatform.googleapis.com/inference_request` Cloud Logging log on or off. The log records structured per-request metadata (such as principal, traffic type, and token usage). When enabled, logs are emitted for all publisher-model traffic on the model -- Provisioned Throughput and on-demand alike. This is distinct from `logging_config` above: that one logs raw request/response payloads to a BigQuery table, while this one controls structured per-request metadata in Cloud Logging. |
| `loggingConfig` | GoogleCloudAiplatformV1beta1PredictRequestResponseLoggingConfig | Optional. The prediction request/response logging config. |

### `GoogleCloudAiplatformV1beta1PublisherModelConfigClaudeFeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `advancedAiEnabled` | boolean | Optional. Indicates whether the customer has enabled advanced AI features for this publisher model (data retention opt-in). See (internal link). This is the source of truth; the deprecated `cyber_verification_program_enabled` is no longer consulted on read. |
| `cyberVerificationProgramEnabled` | boolean | Optional. Deprecated: use `advanced_ai_enabled` instead. Indicates whether the customer has enabled the Cyber Verification Program (CVP) for this publisher model (data retention opt-in). See (internal link). REST JSON field name of the replacement (a separate field with its own type; see its row): `advancedAiEnabled` (`advanced_ai_enabled` in the description). |

### `GoogleCloudAiplatformV1beta1PublisherModelDocumentation` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Required. Content of this piece of document (in Markdown format). |
| `title` | string | Required. E.g., OVERVIEW, USE CASES, DOCUMENTATION, SDK & SAMPLES, JAVA, NODE.JS, etc.. |

### `GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptance` fields

| Field | Type | Description |
|---|---|---|
| `projectNumber` | string (int64) | The project number requesting access for named model. |
| `publisherModel` | string | The publisher model resource name. |
| `publisherModelEulaAcked` | boolean | The EULA content acceptance status. |

### `GoogleCloudAiplatformV1beta1PublisherModelParent` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. The display name of the parent. E.g., LaMDA, T5, Vision API, Natural Language API. |
| `reference` | GoogleCloudAiplatformV1beta1PublisherModelResourceReference | Optional. The Google Cloud resource name or the URI reference. |

### `GoogleCloudAiplatformV1beta1PublisherModelResourceReference` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the resource. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `resourceName` | string | The resource name of the Google Cloud resource. |
| `uri` | string | The URI of the resource. |
| `useCase` | string | Use case (CUJ) of the resource. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1PurgeArtifactsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for purging Artifacts. |

### `GoogleCloudAiplatformV1beta1PurgeArtifactsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. A required filter matching the Artifacts to be purged. E.g., `update_time <= 2020-11-19T11:30:00-04:00`. |
| `force` | boolean | Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Artifact names that would be deleted. |

### `GoogleCloudAiplatformV1beta1PurgeArtifactsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The number of Artifacts that this request deleted (or, if `force` is false, the number of Artifacts that will be deleted). This can be an estimate. |
| `purgeSample` | `array<string>` | A sample of the Artifact names that will be deleted. Only populated if `force` is set to false. The maximum number of samples is 100 (it is possible to return fewer). |

### `GoogleCloudAiplatformV1beta1PurgeContextsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for purging Contexts. |

### `GoogleCloudAiplatformV1beta1PurgeContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. A required filter matching the Contexts to be purged. E.g., `update_time <= 2020-11-19T11:30:00-04:00`. |
| `force` | boolean | Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Context names that would be deleted. |

### `GoogleCloudAiplatformV1beta1PurgeContextsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The number of Contexts that this request deleted (or, if `force` is false, the number of Contexts that will be deleted). This can be an estimate. |
| `purgeSample` | `array<string>` | A sample of the Context names that will be deleted. Only populated if `force` is set to false. The maximum number of samples is 100 (it is possible to return fewer). |

### `GoogleCloudAiplatformV1beta1PurgeExecutionsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for purging Executions. |

### `GoogleCloudAiplatformV1beta1PurgeExecutionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. A required filter matching the Executions to be purged. E.g., `update_time <= 2020-11-19T11:30:00-04:00`. |
| `force` | boolean | Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Execution names that would be deleted. |

### `GoogleCloudAiplatformV1beta1PurgeExecutionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The number of Executions that this request deleted (or, if `force` is false, the number of Executions that will be deleted). This can be an estimate. |
| `purgeSample` | `array<string>` | A sample of the Execution names that will be deleted. Only populated if `force` is set to false. The maximum number of samples is 100 (it is possible to return fewer). |

### `GoogleCloudAiplatformV1beta1PurgeMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The standard list filter to determine which memories to purge. More detail in AIP-160 (https://google.aip.dev/160). |
| `filterGroups` | `array<GoogleCloudAiplatformV1beta1MemoryConjunctionFilter>` | Optional. Metadata filters that will be applied to the memories to be purged. Filters are defined using disjunctive normal form (OR of ANDs). For example: `filter_groups: [{filters: [{key: "author", value: {string_value: "agent 123"}, op: EQUAL}]}, {filters: [{key: "label", value: {string_value: "travel"}, op: EQUAL}, {key: "author", value: {string_value: "agent 321"}, op: EQUAL}]}]` would be equivalent to the logical expression: `(metadata.author = "agent 123" OR (metadata.label = "travel" AND metadata.author = "agent 321"))`. |
| `force` | boolean | Optional. If true, the memories will actually be purged. If false, the purge request will be validated but not executed. |

### `GoogleCloudAiplatformV1beta1PythonPackageSpec` fields

| Field | Type | Description |
|---|---|---|
| `args` | `array<string>` | Command line arguments to be passed to the Python task. |
| `env` | `array<GoogleCloudAiplatformV1beta1EnvVar>` | Environment variables to be passed to the python module. Maximum limit is 100. |
| `executorImageUri` | string | Required. The URI of a container image in Artifact Registry that will run the provided Python package. Vertex AI provides a wide range of executor images with pre-installed packages to meet users' various use cases. See the list of pre-built containers for training (https://cloud.google.com/vertex-ai/docs/training/pre-built-containers). You must use an image from this list. |
| `packageUris` | `array<string>` | Required. The Google Cloud Storage location of the Python package files which are the training program and its dependent packages. The maximum number of package URIs is 100. |
| `pythonModule` | string | Required. The Python module name to run after installing the packages. |

### `GoogleCloudAiplatformV1beta1QueryDeployedModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelRefs` | `array<GoogleCloudAiplatformV1beta1DeployedModelRef>` | References to the DeployedModels that share the specified deploymentResourcePool. |
| `deployedModels` | `array<GoogleCloudAiplatformV1beta1DeployedModel>` | DEPRECATED Use deployed_model_refs instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `deployedModelRefs` (`deployed_model_refs` in the description). |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `totalDeployedModelCount` | integer (int32) | The total number of DeployedModels on this DeploymentResourcePool. |
| `totalEndpointCount` | integer (int32) | The total number of Endpoints that have DeployedModels on this DeploymentResourcePool. |

### `GoogleCloudAiplatformV1beta1QueryExtensionRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Required. The content of the current conversation with the model. For single-turn queries, this is a single instance. For multi-turn queries, this is a repeated field that contains conversation history + latest request. |

### `GoogleCloudAiplatformV1beta1QueryExtensionResponse` fields

| Field | Type | Description |
|---|---|---|
| `failureMessage` | string | Failure message if any. |
| `steps` | `array<GoogleCloudAiplatformV1beta1Content>` | Steps of extension or LLM interaction, can contain function call, function response, or text response. The last step contains the final response to the query. |

### `GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `classMethod` | string | Optional. Class method to be used for the query. It is optional and defaults to "query" if unspecified. |
| `input` | `map<string, any>` | Optional. Input content provided by users in JSON object format. Examples include text query, function calling parameters, media bytes, etc. |

### `GoogleCloudAiplatformV1beta1QueryReasoningEngineResponse` fields

| Field | Type | Description |
|---|---|---|
| `output` | any | Response provided by users in JSON object format. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessInstance | Required. Question answering correctness instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessSpec | Required. Spec for question answering correctness score metric. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. Text provided as context to answer the question. |
| `instruction` | string | Required. The question asked and other instruction in the inference prompt. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering correctness score. |
| `explanation` | string | Output only. Explanation for question answering correctness score. |
| `score` | number (float) | Output only. Question Answering Correctness score. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering correctness. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessInstance | Required. Question answering helpfulness instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessSpec | Required. Spec for question answering helpfulness score metric. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. Text provided as context to answer the question. |
| `instruction` | string | Required. The question asked and other instruction in the inference prompt. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering helpfulness score. |
| `explanation` | string | Output only. Explanation for question answering helpfulness score. |
| `score` | number (float) | Output only. Question Answering Helpfulness score. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering helpfulness. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1QuestionAnsweringQualityInstance | Required. Question answering quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1QuestionAnsweringQualitySpec | Required. Spec for question answering quality score metric. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to answer the question. |
| `instruction` | string | Required. Question Answering prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering quality score. |
| `explanation` | string | Output only. Explanation for question answering quality score. |
| `score` | number (float) | Output only. Question Answering Quality score. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceInstance | Required. Question answering relevance instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceSpec | Required. Spec for question answering relevance score metric. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. Text provided as context to answer the question. |
| `instruction` | string | Required. The question asked and other instruction in the inference prompt. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering relevance score. |
| `explanation` | string | Output only. Explanation for question answering relevance score. |
| `score` | number (float) | Output only. Question Answering Relevance score. |

### `GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering relevance. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1RagChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkId` | string | The ID of the chunk. |
| `fileId` | string | The ID of the file that the chunk belongs to. |
| `pageSpan` | GoogleCloudAiplatformV1beta1RagChunkPageSpan | If populated, represents where the chunk starts and ends in the document. |
| `text` | string | The content of the chunk. |

### `GoogleCloudAiplatformV1beta1RagChunkPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `firstPage` | integer (int32) | Page where chunk starts in the document. Inclusive. 1-indexed. |
| `lastPage` | integer (int32) | Page where chunk ends in the document. Inclusive. 1-indexed. |

### `GoogleCloudAiplatformV1beta1RagContexts` fields

| Field | Type | Description |
|---|---|---|
| `contexts` | `array<GoogleCloudAiplatformV1beta1RagContextsContext>` | All its contexts. |

### `GoogleCloudAiplatformV1beta1RagContextsContext` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | GoogleCloudAiplatformV1beta1RagChunk | Context of the retrieved chunk. |
| `distance` | number (double) | The distance between the query dense embedding vector and the context text vector. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `score` | number (double) | According to the underlying Vector DB and the selected metric type, the score can be either the distance or the similarity between the query and the context and its range depends on the metric type. For example, if the metric type is COSINE_DISTANCE, it represents the distance between the query and the context. The larger the distance, the less relevant the context is to the query. The range is \[0, 2\], while 0 means the most relevant and 2 means the least relevant. |
| `sourceDisplayName` | string | The file display name. |
| `sourceUri` | string | If the file is imported from Cloud Storage or Google Drive, source_uri will be original file URI in Cloud Storage or Google Drive; if file is uploaded, source_uri will be file display name. |
| `sparseDistance` | number (double) | The distance between the query sparse embedding vector and the context text vector. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `text` | string | The text chunk. |

### `GoogleCloudAiplatformV1beta1RagCorpus` fields

| Field | Type | Description |
|---|---|---|
| `corpusStatus` | GoogleCloudAiplatformV1beta1CorpusStatus | Output only. RagCorpus state. |
| `corpusTypeConfig` | GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfig | Optional. The corpus type config of the RagCorpus. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this RagCorpus was created. |
| `description` | string | Optional. The description of the RagCorpus. |
| `displayName` | string | Required. The display name of the RagCorpus. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Immutable. The CMEK key name used to encrypt at-rest data related to this Corpus. Only applicable to RagManagedDb option for Vector DB. This field can only be set at corpus creation time, and cannot be updated or deleted. |
| `name` | string | Output only. The resource name of the RagCorpus. |
| `ragEmbeddingModelConfig` | GoogleCloudAiplatformV1beta1RagEmbeddingModelConfig | Optional. Immutable. The embedding model config of the RagCorpus. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `ragFilesCount` | integer (int32) | Output only. Number of RagFiles in the RagCorpus. NOTE: This field is not populated in the response of VertexRagDataService.ListRagCorpora. |
| `ragVectorDbConfig` | GoogleCloudAiplatformV1beta1RagVectorDbConfig | Optional. Immutable. The Vector DB config of the RagCorpus. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this RagCorpus was last updated. |
| `vectorDbConfig` | GoogleCloudAiplatformV1beta1RagVectorDbConfig | Optional. Immutable. The config for the Vector DBs. |
| `vertexAiSearchConfig` | GoogleCloudAiplatformV1beta1VertexAiSearchConfig | Optional. Immutable. The config for the Vertex AI Search. |

### `GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfig` fields

| Field | Type | Description |
|---|---|---|
| `documentCorpus` | GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfigDocumentCorpus | Optional. Config for the document corpus. |
| `memoryCorpus` | GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfigMemoryCorpus | Optional. Config for the memory corpus. |

### `GoogleCloudAiplatformV1beta1RagCorpusCorpusTypeConfigMemoryCorpus` fields

| Field | Type | Description |
|---|---|---|
| `llmParser` | GoogleCloudAiplatformV1beta1RagFileParsingConfigLlmParser | The LLM parser to use for the memory corpus. |

### `GoogleCloudAiplatformV1beta1RagDataSchema` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. The key of this data schema. This key should be matching the key of user specified metadata and unique inside corpus. This value can be up to 63 characters, and valid characters are /a-z-/. The first character must be a letter, the last could be a letter or a number. |
| `name` | string | Identifier. Resource name of the data schema in the form of: `projects/{project_number}/locations/{location}/ragCorpora/{rag_corpus}/ragDataSchemas/{rag_data_schema}` where the {rag_data_schema} part should be the same as the `key` field below. |
| `schemaDetails` | GoogleCloudAiplatformV1beta1RagMetadataSchemaDetails | The schema details mapping to the key. |

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `hybridSearchConfig` | GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigHybridSearchConfig | Configuration for hybrid search. |
| `vertexPredictionEndpoint` | GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigVertexPredictionEndpoint | The Vertex AI Prediction Endpoint that either refers to a publisher model or an endpoint that is hosting a 1P fine-tuned text embedding model. Endpoints hosting non-1P fine-tuned text embedding models are currently not supported. This is used for dense vector search. |

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigHybridSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `denseEmbeddingModelPredictionEndpoint` | GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigVertexPredictionEndpoint | Required. The Vertex AI Prediction Endpoint that hosts the embedding model for dense embedding generations. |
| `sparseEmbeddingConfig` | GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigSparseEmbeddingConfig | Optional. The configuration for sparse embedding generation. This field is optional the default behavior depends on the vector database choice on the RagCorpus. |

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigSparseEmbeddingConfig` fields

| Field | Type | Description |
|---|---|---|
| `bm25` | GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigSparseEmbeddingConfigBm25 | Use BM25 scoring algorithm. |

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigSparseEmbeddingConfigBm25` fields

| Field | Type | Description |
|---|---|---|
| `b` | number (float) | Optional. The parameter to control document length normalization. It determines how much the document length affects the final score. b is in the range of \[0, 1\]. The default value is 0.75. |
| `k1` | number (float) | Optional. The parameter to control term frequency saturation. It determines the scaling between the matching term frequency and final score. k1 is in the range of \[1.2, 3\]. The default value is 1.2. |
| `multilingual` | boolean | Optional. Use multilingual tokenizer if set to true. |

### `GoogleCloudAiplatformV1beta1RagEmbeddingModelConfigVertexPredictionEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `endpoint` | string | Required. The endpoint resource name. Format: `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | string | Output only. The resource name of the model that is deployed on the endpoint. Present only when the endpoint is not a publisher model. Pattern: `projects/{project}/locations/{location}/models/{model}` |
| `modelVersionId` | string | Output only. Version ID of the model that is deployed on the endpoint. Present only when the endpoint is not a publisher model. |

### `GoogleCloudAiplatformV1beta1RagEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Identifier. The name of the RagEngineConfig. Format: `projects/{project}/locations/{location}/ragEngineConfig` |
| `ragManagedDbConfig` | GoogleCloudAiplatformV1beta1RagManagedDbConfig | The config of the RagManagedDb used by RagEngine. |

### `GoogleCloudAiplatformV1beta1RagFile` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this RagFile was created. |
| `description` | string | Optional. The description of the RagFile. |
| `directUploadSource` | GoogleCloudAiplatformV1beta1DirectUploadSource | Output only. The RagFile is encapsulated and uploaded in the UploadRagFile request. |
| `displayName` | string | Required. The display name of the RagFile. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `fileStatus` | GoogleCloudAiplatformV1beta1FileStatus | Output only. State of the RagFile. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | Output only. Google Cloud Storage location of the RagFile. It does not support wildcards in the Cloud Storage uri for now. |
| `googleDriveSource` | GoogleCloudAiplatformV1beta1GoogleDriveSource | Output only. Google Drive location. Supports importing individual files as well as Google Drive folders. |
| `jiraSource` | GoogleCloudAiplatformV1beta1JiraSource | The RagFile is imported from a Jira query. |
| `name` | string | Output only. The resource name of the RagFile. |
| `ragFileType` | string enum | Output only. The type of the RagFile. Values: `RAG_FILE_TYPE_UNSPECIFIED`, `RAG_FILE_TYPE_TXT`, `RAG_FILE_TYPE_PDF`. |
| `sharePointSources` | GoogleCloudAiplatformV1beta1SharePointSources | The RagFile is imported from a SharePoint source. |
| `sizeBytes` | string (int64) | Output only. The size of the RagFile in bytes. |
| `slackSource` | GoogleCloudAiplatformV1beta1SlackSource | The RagFile is imported from a Slack channel. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this RagFile was last updated. |
| `userMetadata` | string | Output only. The metadata for metadata search. The user_metadata Needs to be in JSON format. |

### `GoogleCloudAiplatformV1beta1RagFileChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkOverlap` | integer (int32) | The overlap between chunks. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `chunkSize` | integer (int32) | The size of the chunks. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `fixedLengthChunking` | GoogleCloudAiplatformV1beta1RagFileChunkingConfigFixedLengthChunking | Specifies the fixed length chunking config. |

### `GoogleCloudAiplatformV1beta1RagFileChunkingConfigFixedLengthChunking` fields

| Field | Type | Description |
|---|---|---|
| `chunkOverlap` | integer (int32) | The overlap between chunks. |
| `chunkSize` | integer (int32) | The size of the chunks. |

### `GoogleCloudAiplatformV1beta1RagFileMetadataConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsMetadataSchemaSource` | GoogleCloudAiplatformV1beta1GcsSource | Google Cloud Storage location. Supports importing individual files as well as entire Google Cloud Storage directories. Sample formats: - `gs://bucket_name/my_directory/object_name/metadata_schema.json` - `gs://bucket_name/my_directory` If the user provides a directory, the metadata schema will be read from the files that ends with "metadata_schema.json" in the directory. |
| `gcsMetadataSource` | GoogleCloudAiplatformV1beta1GcsSource | Google Cloud Storage location. Supports importing individual files as well as entire Google Cloud Storage directories. Sample formats: - `gs://bucket_name/my_directory/object_name/metadata.json` - `gs://bucket_name/my_directory` If the user provides a directory, the metadata will be read from the files that ends with "metadata.json" in the directory. |
| `googleDriveMetadataSchemaSource` | GoogleCloudAiplatformV1beta1GoogleDriveSource | Google Drive location. Supports importing individual files as well as Google Drive folders. If the user provides a folder, the metadata schema will be read from the files that ends with "metadata_schema.json" in the directory. |
| `googleDriveMetadataSource` | GoogleCloudAiplatformV1beta1GoogleDriveSource | Google Drive location. Supports importing individual files as well as Google Drive folders. If the user provides a directory, the metadata will be read from the files that ends with "metadata.json" in the directory. |
| `inlineMetadataSchemaSource` | string | Inline metadata schema source. Must be a JSON string. |
| `inlineMetadataSource` | string | Inline metadata source. Must be a JSON string. |

### `GoogleCloudAiplatformV1beta1RagFileParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `advancedParser` | GoogleCloudAiplatformV1beta1RagFileParsingConfigAdvancedParser | The Advanced Parser to use for RagFiles. |
| `layoutParser` | GoogleCloudAiplatformV1beta1RagFileParsingConfigLayoutParser | The Layout Parser to use for RagFiles. |
| `llmParser` | GoogleCloudAiplatformV1beta1RagFileParsingConfigLlmParser | The LLM Parser to use for RagFiles. |
| `useAdvancedPdfParsing` | boolean | Whether to use advanced PDF parsing. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1RagFileParsingConfigAdvancedParser` fields

| Field | Type | Description |
|---|---|---|
| `useAdvancedPdfParsing` | boolean | Whether to use advanced PDF parsing. |

### `GoogleCloudAiplatformV1beta1RagFileParsingConfigLayoutParser` fields

| Field | Type | Description |
|---|---|---|
| `globalMaxParsingRequestsPerMin` | integer (int32) | The maximum number of requests the job is allowed to make to the Document AI processor per minute in this project. Consult https://cloud.google.com/document-ai/quotas and the Quota page for your project to set an appropriate value here. If this value is not specified, max_parsing_requests_per_min will be used by indexing pipeline as the global limit. |
| `maxParsingRequestsPerMin` | integer (int32) | The maximum number of requests the job is allowed to make to the Document AI processor per minute. Consult https://cloud.google.com/document-ai/quotas and the Quota page for your project to set an appropriate value here. If unspecified, a default value of 120 QPM would be used. |
| `processorName` | string | The full resource name of a Document AI processor or processor version. The processor must have type `LAYOUT_PARSER_PROCESSOR`. If specified, the `additional_config.parse_as_scanned_pdf` field must be false. Format: \* `projects/{project_id}/locations/{location}/processors/{processor_id}` \* `projects/{project_id}/locations/{location}/processors/{processor_id}/processorVersions/{processor_version_id}` |

### `GoogleCloudAiplatformV1beta1RagFileParsingConfigLlmParser` fields

| Field | Type | Description |
|---|---|---|
| `customParsingPrompt` | string | The prompt to use for parsing. If not specified, a default prompt will be used. |
| `globalMaxParsingRequestsPerMin` | integer (int32) | The maximum number of requests the job is allowed to make to the LLM model per minute in this project. Consult https://cloud.google.com/vertex-ai/generative-ai/docs/quotas and your document size to set an appropriate value here. If this value is not specified, max_parsing_requests_per_min will be used by indexing pipeline job as the global limit. |
| `maxParsingRequestsPerMin` | integer (int32) | The maximum number of requests the job is allowed to make to the LLM model per minute. Consult https://cloud.google.com/vertex-ai/generative-ai/docs/quotas and your document size to set an appropriate value here. If unspecified, a default value of 5000 QPM would be used. |
| `modelName` | string | The name of a LLM model used for parsing. Format: \* `projects/{project_id}/locations/{location}/publishers/{publisher}/models/{model}` |

### `GoogleCloudAiplatformV1beta1RagFileTransformationConfig` fields

| Field | Type | Description |
|---|---|---|
| `ragFileChunkingConfig` | GoogleCloudAiplatformV1beta1RagFileChunkingConfig | Specifies the chunking config for RagFiles. |

### `GoogleCloudAiplatformV1beta1RagManagedDbConfig` fields

| Field | Type | Description |
|---|---|---|
| `basic` | GoogleCloudAiplatformV1beta1RagManagedDbConfigBasic | Deprecated: Use `mode` instead to set the tier under Spanner. Sets the RagManagedDb to the Basic tier. |
| `enterprise` | GoogleCloudAiplatformV1beta1RagManagedDbConfigEnterprise | Sets the RagManagedDb to the Enterprise tier. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `scaled` | GoogleCloudAiplatformV1beta1RagManagedDbConfigScaled | Deprecated: Use `mode` instead to set the tier under Spanner. Sets the RagManagedDb to the Scaled tier. |
| `serverless` | GoogleCloudAiplatformV1beta1RagManagedDbConfigServerless | Sets the backend to be the serverless mode offered by RAG Engine. |
| `spanner` | GoogleCloudAiplatformV1beta1RagManagedDbConfigSpanner | Sets the RAG Engine backend to be RagManagedDb, built on top of Spanner. NOTE: This is the default mode (w/ Basic Tier) if not explicitly chosen. |
| `unprovisioned` | GoogleCloudAiplatformV1beta1RagManagedDbConfigUnprovisioned | Deprecated: Use `mode` instead to set the tier under Spanner. Sets the RagManagedDb to the Unprovisioned tier. |

### `GoogleCloudAiplatformV1beta1RagManagedDbConfigSpanner` fields

| Field | Type | Description |
|---|---|---|
| `basic` | GoogleCloudAiplatformV1beta1RagManagedDbConfigBasic | Sets the RagManagedDb to the Basic tier. This is the default tier for Spanner mode if not explicitly chosen. |
| `scaled` | GoogleCloudAiplatformV1beta1RagManagedDbConfigScaled | Sets the RagManagedDb to the Scaled tier. |
| `unprovisioned` | GoogleCloudAiplatformV1beta1RagManagedDbConfigUnprovisioned | Sets the RagManagedDb to the Unprovisioned tier. |

### `GoogleCloudAiplatformV1beta1RagMetadata` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Identifier. Resource name of the RagMetadata. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}/ragMetadata/{rag_metadata}` |
| `userSpecifiedMetadata` | GoogleCloudAiplatformV1beta1UserSpecifiedMetadata | User provided metadata. |

### `GoogleCloudAiplatformV1beta1RagMetadataSchemaDetails` fields

| Field | Type | Description |
|---|---|---|
| `granularity` | string enum | The granularity associated with this RagMetadataSchema. Values: `GRANULARITY_UNSPECIFIED`, `GRANULARITY_FILE_LEVEL`. |
| `listConfig` | GoogleCloudAiplatformV1beta1RagMetadataSchemaDetailsListConfig | Config for List data type. |
| `searchStrategy` | GoogleCloudAiplatformV1beta1RagMetadataSchemaDetailsSearchStrategy | The search strategy for the metadata value of the `key`. |
| `type` | string enum | Type of the metadata. Values: `DATA_TYPE_UNSPECIFIED`, `INTEGER`, `FLOAT`, `STRING`, `DATETIME`, `BOOLEAN`, `LIST`. |

### `GoogleCloudAiplatformV1beta1RagMetadataSchemaDetailsListConfig` fields

| Field | Type | Description |
|---|---|---|
| `valueSchema` | GoogleCloudAiplatformV1beta1RagMetadataSchemaDetails | The value's data type in the list. |

### `GoogleCloudAiplatformV1beta1RagMetadataSchemaDetailsSearchStrategy` fields

| Field | Type | Description |
|---|---|---|
| `searchStrategyType` | string enum | The search strategy type to be applied on the metadata key. Values: `SEARCH_STRATEGY_TYPE_UNSPECIFIED`, `NO_SEARCH`, `EXACT_SEARCH`. |

### `GoogleCloudAiplatformV1beta1RagQuery` fields

| Field | Type | Description |
|---|---|---|
| `ragRetrievalConfig` | GoogleCloudAiplatformV1beta1RagRetrievalConfig | Optional. The retrieval config for the query. |
| `ranking` | GoogleCloudAiplatformV1beta1RagQueryRanking | Optional. Configurations for hybrid search results ranking. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `similarityTopK` | integer (int32) | Optional. The number of contexts to retrieve. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `text` | string | Optional. The query in text format to get relevant contexts. |

### `GoogleCloudAiplatformV1beta1RagQueryRanking` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | Optional. Alpha value controls the weight between dense and sparse vector search results. The range is \[0, 1\], while 0 means sparse vector search only and 1 means dense vector search only. The default value is 0.5 which balances sparse and dense vector search equally. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudAiplatformV1beta1QueryDeployedModelsResponse` ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfig.parameters`, `GoogleCloudAiplatformV1beta1PublisherModelConfigClaudeFeatureConfig.cyberVerificationProgramEnabled` and `GoogleCloudAiplatformV1beta1QueryDeployedModelsResponse.deployedModels` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1PipelineJobRuntimeConfig.parameters` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use RuntimeConfig.parameter_values instead." "The parameters will be passed into PipelineJob.pipeline_spec to replace the placeholders at runtime." REST JSON field name of the replacement (a separate field with its own type; see its row): `parameterValues` (`parameter_values` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1PublisherModelConfigClaudeFeatureConfig.cyberVerificationProgramEnabled` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use `advanced_ai_enabled` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `advancedAiEnabled` (`advanced_ai_enabled` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1PublisherModelResourceReference.description` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1PublisherModelResourceReference.useCase` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use case (CUJ) of the resource."
- Deprecated: `GoogleCloudAiplatformV1beta1QueryDeployedModelsResponse.deployedModels` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED Use deployed_model_refs instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `deployedModelRefs` (`deployed_model_refs` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1RagContextsContext.distance` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagContextsContext.sparseDistance` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagCorpus.ragEmbeddingModelConfig` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagCorpus.ragVectorDbConfig` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagFileChunkingConfig.chunkOverlap` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagFileChunkingConfig.chunkSize` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagFileParsingConfig.useAdvancedPdfParsing` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Whether to use advanced PDF parsing."
- Deprecated: `GoogleCloudAiplatformV1beta1RagManagedDbConfig.basic` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `mode` instead to set the tier under Spanner."
- Deprecated: `GoogleCloudAiplatformV1beta1RagManagedDbConfig.enterprise` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagManagedDbConfig.scaled` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `mode` instead to set the tier under Spanner."
- Deprecated: `GoogleCloudAiplatformV1beta1RagManagedDbConfig.unprovisioned` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `mode` instead to set the tier under Spanner."
- Deprecated: `GoogleCloudAiplatformV1beta1RagManagedDbConfigEnterprise` (the schema; `deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagQuery.ranking` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RagQuery.similarityTopK` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
