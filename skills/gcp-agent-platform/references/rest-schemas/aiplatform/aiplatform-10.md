---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1
---

# Agent Platform API message schemas (aiplatform) (part 10/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1QueryDeployedModelsResponse`

- Response message for QueryDeployedModels method.
- Version: v1

### `GoogleCloudAiplatformV1QueryReasoningEngineRequest`

- Request message for ReasoningEngineExecutionService.QueryReasoningEngine.
- Version: v1

### `GoogleCloudAiplatformV1QueryReasoningEngineResponse`

- Response message for ReasoningEngineExecutionService.QueryReasoningEngine.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessInput`

- Input for question answering correctness metric.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessInstance`

- Spec for question answering correctness instance.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessResult`

- Spec for question answering correctness result.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessSpec`

- Spec for question answering correctness metric.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessInput`

- Input for question answering helpfulness metric.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessInstance`

- Spec for question answering helpfulness instance.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessResult`

- Spec for question answering helpfulness result.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessSpec`

- Spec for question answering helpfulness metric.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringQualityInput`

- Input for question answering quality metric.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringQualityInstance`

- Spec for question answering quality instance.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringQualityResult`

- Spec for question answering quality result.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringQualitySpec`

- Spec for question answering quality score metric.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceInput`

- Input for question answering relevance metric.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceInstance`

- Spec for question answering relevance instance.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceResult`

- Spec for question answering relevance result.
- Version: v1

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceSpec`

- Spec for question answering relevance metric.
- Version: v1

### `GoogleCloudAiplatformV1RagChunk`

- A RagChunk includes the content of a chunk of a RagFile, and associated metadata.
- Version: v1

### `GoogleCloudAiplatformV1RagChunkPageSpan`

- Represents where the chunk starts and ends in the document.
- Version: v1

### `GoogleCloudAiplatformV1RagContexts`

- Relevant contexts for one query.
- Version: v1

### `GoogleCloudAiplatformV1RagContextsContext`

- A context of the query.
- Version: v1

### `GoogleCloudAiplatformV1RagCorpus`

- A RagCorpus is a RagFile container and a project can have multiple RagCorpora.
- Version: v1

### `GoogleCloudAiplatformV1RagEmbeddingModelConfig`

- Config for the embedding model to use for RAG.
- Version: v1

### `GoogleCloudAiplatformV1RagEmbeddingModelConfigVertexPredictionEndpoint`

- Config representing a model hosted on Vertex Prediction Endpoint.
- Version: v1

### `GoogleCloudAiplatformV1RagEngineConfig`

- Config for RagEngine.
- Version: v1

### `GoogleCloudAiplatformV1RagFile`

- A RagFile contains user data for chunking, embedding and indexing.
- Version: v1

### `GoogleCloudAiplatformV1RagFileChunkingConfig`

- Specifies the size and overlap of chunks for RagFiles.
- Version: v1

### `GoogleCloudAiplatformV1RagFileChunkingConfigFixedLengthChunking`

- Specifies the fixed length chunking config.
- Version: v1

### `GoogleCloudAiplatformV1RagFileParsingConfig`

- Specifies the parsing config for RagFiles.
- Version: v1

### `GoogleCloudAiplatformV1RagFileParsingConfigLayoutParser`

- Document AI Layout Parser config.
- Version: v1

### `GoogleCloudAiplatformV1RagFileParsingConfigLlmParser`

- Specifies the LLM parsing for RagFiles.
- Version: v1

### `GoogleCloudAiplatformV1RagFileTransformationConfig`

- Specifies the transformation config for RagFiles.
- Version: v1

### `GoogleCloudAiplatformV1RagManagedDbConfig`

- Configuration message for RagManagedDb used by RagEngine.
- Version: v1

### `GoogleCloudAiplatformV1RagManagedDbConfigBasic`

- Basic tier is a cost-effective and low compute tier suitable for the following cases: \* Experimenting with RagManagedDb. \* Small data size. \* Latency insensitive workload. \* Only using RAG Engine with external vector DBs. NOTE: This is the default tier under Spanner mode if not explicitly chosen.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RagManagedDbConfigScaled`

- Scaled tier offers production grade performance along with autoscaling functionality. It is suitable for customers with large amounts of data or performance sensitive workloads.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RagManagedDbConfigServerless`

- Message to configure the serverless mode offered by RAG Engine.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RagManagedDbConfigSpanner`

- Message to configure the Spanner database used by RagManagedDb.
- Version: v1

### `GoogleCloudAiplatformV1RagManagedDbConfigUnprovisioned`

- Disables the RAG Engine service and deletes all your data held within this service. This will halt the billing of the service. NOTE: Once deleted the data cannot be recovered. To start using RAG Engine again, you will need to update the tier by calling the UpdateRagEngineConfig API.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RagQuery`

- A query to retrieve relevant contexts.
- Version: v1

### `GoogleCloudAiplatformV1RagRetrievalConfig`

- Specifies the context retrieval config.
- Version: v1

### `GoogleCloudAiplatformV1RagRetrievalConfigFilter`

- Config for filters.
- Version: v1

### `GoogleCloudAiplatformV1RagRetrievalConfigRanking`

- Config for ranking and reranking.
- Version: v1

### `GoogleCloudAiplatformV1RagRetrievalConfigRankingLlmRanker`

- Config for LlmRanker.
- Version: v1

### `GoogleCloudAiplatformV1RagRetrievalConfigRankingRankService`

- Config for Rank Service.
- Version: v1

### `GoogleCloudAiplatformV1RagVectorDbConfig`

- Config for the Vector DB to use for RAG.
- Version: v1

### `GoogleCloudAiplatformV1RagVectorDbConfigPinecone`

- The config for the Pinecone.
- Version: v1

### `GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDb`

- The config for the default RAG-managed Vector DB.
- Version: v1

### `GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDbANN`

- Config for ANN search. RagManagedDb uses a tree-based structure to partition data and facilitate faster searches. As a tradeoff, it requires longer indexing time and manual triggering of index rebuild via the ImportRagFiles and UpdateRagCorpus API.
- Version: v1

### `GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDbKNN`

- Config for KNN search.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RagVectorDbConfigVertexVectorSearch`

- The config for the Vertex Vector Search.
- Version: v1

### `GoogleCloudAiplatformV1RawOutput`

- Raw output.
- Version: v1

### `GoogleCloudAiplatformV1RawPredictRequest`

- Request message for PredictionService.RawPredict.
- Version: v1

### `GoogleCloudAiplatformV1RayClusterAutoscalingSpec`

- Ray cluster level autoscaling configuration.
- Version: v1

### `GoogleCloudAiplatformV1RayLogsSpec`

- Configuration for the Ray OSS Logs.
- Version: v1

### `GoogleCloudAiplatformV1RayMetricSpec`

- Configuration for the Ray metrics.
- Version: v1

### `GoogleCloudAiplatformV1RaySpec`

- Configuration information for the Ray cluster. For experimental launch, Ray cluster creation and Persistent cluster creation are 1:1 mapping: We will provision all the nodes within the Persistent cluster as Ray nodes.
- Version: v1

### `GoogleCloudAiplatformV1ReadFeatureValuesRequest`

- Request message for FeaturestoreOnlineServingService.ReadFeatureValues.
- Version: v1

### `GoogleCloudAiplatformV1ReadFeatureValuesResponse`

- Response message for FeaturestoreOnlineServingService.ReadFeatureValues.
- Version: v1

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseEntityView`

- Entity view with Feature values.
- Version: v1

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseEntityViewData`

- Container to hold value(s), successive in time, for one Feature from the request.
- Version: v1

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseFeatureDescriptor`

- Metadata for requested Features.
- Version: v1

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseHeader`

- Response header with metadata for the requested ReadFeatureValuesRequest.entity_type and Features.
- Version: v1

### `GoogleCloudAiplatformV1ReadIndexDatapointsRequest`

- The request message for MatchService.ReadIndexDatapoints.
- Version: v1

### `GoogleCloudAiplatformV1ReadIndexDatapointsResponse`

- The response message for MatchService.ReadIndexDatapoints.
- Version: v1

### `GoogleCloudAiplatformV1ReadTensorboardBlobDataResponse`

- Response message for TensorboardService.ReadTensorboardBlobData.
- Version: v1

### `GoogleCloudAiplatformV1ReadTensorboardSizeResponse`

- Response message for TensorboardService.ReadTensorboardSize.
- Version: v1

### `GoogleCloudAiplatformV1ReadTensorboardTimeSeriesDataResponse`

- Response message for TensorboardService.ReadTensorboardTimeSeriesData.
- Version: v1

### `GoogleCloudAiplatformV1ReadTensorboardUsageResponse`

- Response message for TensorboardService.ReadTensorboardUsage.
- Version: v1

### `GoogleCloudAiplatformV1ReadTensorboardUsageResponsePerMonthUsageData`

- Per month usage data
- Version: v1

### `GoogleCloudAiplatformV1ReadTensorboardUsageResponsePerUserUsageData`

- Per user usage data.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngine`

- ReasoningEngine provides a customizable runtime for models to determine which actions to take and in which order.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineContextSpec`

- Configuration for how Agent Engine sub-resources should manage context.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfig`

- Specification for a Memory Bank.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigGenerationConfig`

- Configuration for how to generate memories.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigSimilaritySearchConfig`

- Configuration for how to perform similarity search on memories.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigTtlConfig`

- Configuration for automatically setting the TTL ("time-to-live") of the memories in the Memory Bank.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigTtlConfigGranularTtlConfig`

- Configuration for TTL of the memories in the Memory Bank based on the action that created or updated the memory.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpec`

- ReasoningEngine configurations
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecBuildSpec`

- Specification for building container image.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecContainerSpec`

- Specification for deploying from a container image.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpec`

- The specification of a Reasoning Engine deployment.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfig`

- Agent Gateway configuration for a Reasoning Engine deployment.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigAgentToAnywhereConfig`

- Configuration for traffic originating from a Reasoning Engine.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigClientToAgentConfig`

- Configuration for traffic targeting a Reasoning Engine.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecPackageSpec`

- User-provided package specification, containing pickled object and package requirements.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpec`

- Specification for deploying from source code.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecAgentConfigSource`

- Specification for the deploying from agent config.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecAgentConfigSourceAdkConfig`

- Configuration for the Agent Development Kit (ADK).
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecDeveloperConnectConfig`

- Specifies the configuration for fetching source code from a Git repository that is managed by Developer Connect. This includes the repository, revision, and directory to use.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecDeveloperConnectSource`

- Specifies source code to be fetched from a Git repository managed through the Developer Connect service.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecGitSource`

- Specifies source code to be fetched from a public Git repository.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecImageSpec`

- The image spec for building an image (within a single build step), based on the config file (i.e. Dockerfile) in the source directory.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecInlineSource`

- Specifies source code provided as a byte stream.
- Version: v1

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecPythonSpec`

- Specification for running a Python application from source.
- Version: v1

### `GoogleCloudAiplatformV1RebaseTunedModelRequest`

- Request message for GenAiTuningService.RebaseTunedModel.
- Version: v1

### `GoogleCloudAiplatformV1RebootPersistentResourceOperationMetadata`

- Details of operations that perform reboot PersistentResource.
- Version: v1

### `GoogleCloudAiplatformV1RebootPersistentResourceRequest`

- Request message for PersistentResourceService.RebootPersistentResource.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RemoveContextChildrenRequest`

- Request message for MetadataService.DeleteContextChildrenRequest.
- Version: v1

### `GoogleCloudAiplatformV1RemoveContextChildrenResponse`

- Response message for MetadataService.RemoveContextChildren.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RemoveDatapointsRequest`

- Request message for IndexService.RemoveDatapoints
- Version: v1

### `GoogleCloudAiplatformV1RemoveDatapointsResponse`

- Response message for IndexService.RemoveDatapoints
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1ReplicatedVoiceConfig`

- The configuration for the replicated voice to use.
- Version: v1

### `GoogleCloudAiplatformV1ReservationAffinity`

- A ReservationAffinity can be used to configure a Vertex AI resource (e.g., a DeployedModel) to draw its Compute Engine resources from a Shared Reservation, or exclusively from on-demand capacity.
- Version: v1

### `GoogleCloudAiplatformV1ResourcePool`

- Represents the spec of a group of resources of the same type, for example machine type, disk, and accelerators, in a PersistentResource.
- Version: v1

### `GoogleCloudAiplatformV1ResourcePoolAutoscalingSpec`

- The min/max number of replicas allowed if enabling autoscaling
- Version: v1

### `GoogleCloudAiplatformV1ResourceRuntime`

- Persistent Cluster runtime information as output
- Version: v1

### `GoogleCloudAiplatformV1ResourceRuntimeSpec`

- Configuration for the runtime on a PersistentResource instance, including but not limited to: \* Service accounts used to run the workloads. \* Whether to make it a dedicated Ray Cluster.
- Version: v1

### `GoogleCloudAiplatformV1ResourcesConsumed`

- Statistics information about resource consumption.
- Version: v1

### `GoogleCloudAiplatformV1ResponseFormat`

- Configuration for the model to configure output formatting and delivery.
- Version: v1

### `GoogleCloudAiplatformV1RestoreDatasetVersionOperationMetadata`

- Runtime operation information for DatasetService.RestoreDatasetVersion.
- Version: v1

### `GoogleCloudAiplatformV1ResumeModelDeploymentMonitoringJobRequest`

- Request message for JobService.ResumeModelDeploymentMonitoringJob.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1ResumeSandboxEnvironmentRequest`

- Request message for SandboxEnvironmentService.ResumeSandboxEnvironment.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1ResumeScheduleRequest`

- Request message for ScheduleService.ResumeSchedule.
- Version: v1

### `GoogleCloudAiplatformV1Retrieval`

- Defines a retrieval tool that model can call to access external knowledge.
- Version: v1

### `GoogleCloudAiplatformV1RetrievalConfig`

- Retrieval config.
- Version: v1

### `GoogleCloudAiplatformV1RetrievalMetadata`

- Metadata related to the retrieval grounding source. This is part of the `GroundingMetadata` returned when grounding is enabled.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveContextsRequest`

- Request message for VertexRagService.RetrieveContexts.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveContextsRequestVertexRagStore`

- The data source for Vertex RagStore.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveContextsRequestVertexRagStoreRagResource`

- The definition of the Rag resource.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveContextsResponse`

- Response message for VertexRagService.RetrieveContexts.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveMemoriesRequest`

- Request message for MemoryBankService.RetrieveMemories.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveMemoriesRequestSimilaritySearchParams`

- Parameters for semantic similarity search based retrieval.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveMemoriesRequestSimpleRetrievalParams`

- Parameters for simple (non-similarity search) retrieval.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveMemoriesResponse`

- Response message for MemoryBankService.RetrieveMemories.
- Version: v1

### `GoogleCloudAiplatformV1RetrieveMemoriesResponseRetrievedMemory`

- A retrieved memory.
- Version: v1

### `GoogleCloudAiplatformV1RollbackMemoryRequest`

- Request message for MemoryBankService.RollbackMemory.
- Version: v1

### `GoogleCloudAiplatformV1RougeInput`

- Input for rouge metric.
- Version: v1

### `GoogleCloudAiplatformV1RougeInstance`

- Spec for rouge instance.
- Version: v1

### `GoogleCloudAiplatformV1RougeMetricValue`

- Rouge metric value for an instance.
- Version: v1

### `GoogleCloudAiplatformV1RougeResults`

- Results for rouge metric.
- Version: v1

### `GoogleCloudAiplatformV1RougeSpec`

- Spec for rouge score metric - calculates the recall of n-grams in prediction as compared to reference - returns a score ranging between 0 and 1.
- Version: v1

### `GoogleCloudAiplatformV1Rubric`

- Message representing a single testable criterion for evaluation. One input prompt could have multiple rubrics.
- Version: v1

### `GoogleCloudAiplatformV1RubricBasedInstructionFollowingInput`

- Instance and metric spec for RubricBasedInstructionFollowing metric.
- Version: v1

### `GoogleCloudAiplatformV1RubricBasedInstructionFollowingInstance`

- Instance for RubricBasedInstructionFollowing metric - one instance corresponds to one row in an evaluation dataset.
- Version: v1

### `GoogleCloudAiplatformV1RubricBasedInstructionFollowingResult`

- Result for RubricBasedInstructionFollowing metric.
- Version: v1

### `GoogleCloudAiplatformV1RubricBasedInstructionFollowingSpec`

- Spec for RubricBasedInstructionFollowing metric - returns rubrics and verdicts corresponding to rubrics along with overall score.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1RubricContent`

- Content of the rubric, defining the testable criteria.
- Version: v1

### `GoogleCloudAiplatformV1RubricContentProperty`

- Defines criteria based on a specific property.
- Version: v1

### `GoogleCloudAiplatformV1RubricCritiqueResult`

- Rubric critique result.
- Version: v1

### `GoogleCloudAiplatformV1RubricGenerationSpec`

- Specification for how rubrics should be generated.
- Version: v1

### `GoogleCloudAiplatformV1RubricGroup`

- A group of rubrics, used for grouping rubrics based on a metric or a version.
- Version: v1

### `GoogleCloudAiplatformV1RubricVerdict`

- Represents the verdict of an evaluation against a single rubric.
- Version: v1

### `GoogleCloudAiplatformV1SafetyInput`

- Input for safety metric.
- Version: v1

### `GoogleCloudAiplatformV1SafetyInstance`

- Spec for safety instance.
- Version: v1

### `GoogleCloudAiplatformV1SafetyRating`

- A safety rating for a piece of content. The safety rating contains the harm category and the harm probability level.
- Version: v1

### `GoogleCloudAiplatformV1SafetyResult`

- Spec for safety result.
- Version: v1

### `GoogleCloudAiplatformV1SafetySetting`

- A safety setting that affects the safety-blocking behavior. A SafetySetting consists of a harm category and a threshold for that category.
- Version: v1

### `GoogleCloudAiplatformV1SafetySpec`

- Spec for safety metric.
- Version: v1

### `GoogleCloudAiplatformV1SampleConfig`

- Active learning data sampling config. For every active learning labeling iteration, it will select a batch of data based on the sampling strategy.
- Version: v1

### `GoogleCloudAiplatformV1SampledShapleyAttribution`

- An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features.
- Version: v1

### `GoogleCloudAiplatformV1SamplingStrategy`

- Sampling Strategy for logging, can be for both training and prediction dataset.
- Version: v1

### `GoogleCloudAiplatformV1SamplingStrategyRandomSampleConfig`

- Requests are randomly selected.
- Version: v1

### `GoogleCloudAiplatformV1SandboxEnvironment`

- SandboxEnvironment is a containerized environment that provides a customizable secure execution runtime for AI agents.
- Version: v1

### `GoogleCloudAiplatformV1SandboxEnvironmentConnectionInfo`

- The connection information of the SandboxEnvironment.
- Version: v1

### `GoogleCloudAiplatformV1SandboxEnvironmentSnapshot`

- SandboxEnvironmentSnapshot is a snapshot of the SandboxEnvironment.
- Version: v1

### `GoogleCloudAiplatformV1SandboxEnvironmentSpec`

- The specification of a SandboxEnvironment.
- Version: v1

### `GoogleCloudAiplatformV1SandboxEnvironmentSpecCodeExecutionEnvironment`

- The code execution environment with customized settings.
- Version: v1

### `GoogleCloudAiplatformV1SandboxEnvironmentSpecShellEnvironment`

- The shell environment.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### Shape of `GoogleCloudAiplatformV1QueryDeployedModelsResponse`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "deployedModelRefs": "array<GoogleCloudAiplatformV1DeployedModelRef>",
  "deployedModels": "array<GoogleCloudAiplatformV1DeployedModel>",
  "nextPageToken": "string",
  "totalDeployedModelCount": "integer (int32)",
  "totalEndpointCount": "integer (int32)"
}
```

### Example `GoogleCloudAiplatformV1QueryDeployedModelsResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`deployedModels`; see the table and Notes).

```json
{
  "deployedModelRefs": [],
  "nextPageToken": "",
  "totalDeployedModelCount": 0,
  "totalEndpointCount": 0
}
```

## Options / Props

### `GoogleCloudAiplatformV1QueryDeployedModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelRefs` | `array<GoogleCloudAiplatformV1DeployedModelRef>` | References to the DeployedModels that share the specified deploymentResourcePool. |
| `deployedModels` | `array<GoogleCloudAiplatformV1DeployedModel>` | DEPRECATED Use deployed_model_refs instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `deployedModelRefs` (`deployed_model_refs` in the description). |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `totalDeployedModelCount` | integer (int32) | The total number of DeployedModels on this DeploymentResourcePool. |
| `totalEndpointCount` | integer (int32) | The total number of Endpoints that have DeployedModels on this DeploymentResourcePool. |

### `GoogleCloudAiplatformV1QueryReasoningEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `classMethod` | string | Optional. Class method to be used for the query. It is optional and defaults to "query" if unspecified. |
| `input` | `map<string, any>` | Optional. Input content provided by users in JSON object format. Examples include text query, function calling parameters, media bytes, etc. |

### `GoogleCloudAiplatformV1QueryReasoningEngineResponse` fields

| Field | Type | Description |
|---|---|---|
| `output` | any | Response provided by users in JSON object format. |

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1QuestionAnsweringCorrectnessInstance | Required. Question answering correctness instance. |
| `metricSpec` | GoogleCloudAiplatformV1QuestionAnsweringCorrectnessSpec | Required. Spec for question answering correctness score metric. |

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. Text provided as context to answer the question. |
| `instruction` | string | Required. The question asked and other instruction in the inference prompt. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering correctness score. |
| `explanation` | string | Output only. Explanation for question answering correctness score. |
| `score` | number (float) | Output only. Question Answering Correctness score. |

### `GoogleCloudAiplatformV1QuestionAnsweringCorrectnessSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering correctness. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessInstance | Required. Question answering helpfulness instance. |
| `metricSpec` | GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessSpec | Required. Spec for question answering helpfulness score metric. |

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. Text provided as context to answer the question. |
| `instruction` | string | Required. The question asked and other instruction in the inference prompt. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering helpfulness score. |
| `explanation` | string | Output only. Explanation for question answering helpfulness score. |
| `score` | number (float) | Output only. Question Answering Helpfulness score. |

### `GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering helpfulness. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1QuestionAnsweringQualityInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1QuestionAnsweringQualityInstance | Required. Question answering quality instance. |
| `metricSpec` | GoogleCloudAiplatformV1QuestionAnsweringQualitySpec | Required. Spec for question answering quality score metric. |

### `GoogleCloudAiplatformV1QuestionAnsweringQualityInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Text to answer the question. |
| `instruction` | string | Required. Question Answering prompt for LLM. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1QuestionAnsweringQualityResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering quality score. |
| `explanation` | string | Output only. Explanation for question answering quality score. |
| `score` | number (float) | Output only. Question Answering Quality score. |

### `GoogleCloudAiplatformV1QuestionAnsweringQualitySpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering quality. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1QuestionAnsweringRelevanceInstance | Required. Question answering relevance instance. |
| `metricSpec` | GoogleCloudAiplatformV1QuestionAnsweringRelevanceSpec | Required. Spec for question answering relevance score metric. |

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. Text provided as context to answer the question. |
| `instruction` | string | Required. The question asked and other instruction in the inference prompt. |
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Optional. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for question answering relevance score. |
| `explanation` | string | Output only. Explanation for question answering relevance score. |
| `score` | number (float) | Output only. Question Answering Relevance score. |

### `GoogleCloudAiplatformV1QuestionAnsweringRelevanceSpec` fields

| Field | Type | Description |
|---|---|---|
| `useReference` | boolean | Optional. Whether to use instance.reference to compute question answering relevance. |
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1RagChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkId` | string | The ID of the chunk. |
| `fileId` | string | The ID of the file that the chunk belongs to. |
| `pageSpan` | GoogleCloudAiplatformV1RagChunkPageSpan | If populated, represents where the chunk starts and ends in the document. |
| `text` | string | The content of the chunk. |

### `GoogleCloudAiplatformV1RagChunkPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `firstPage` | integer (int32) | Page where chunk starts in the document. Inclusive. 1-indexed. |
| `lastPage` | integer (int32) | Page where chunk ends in the document. Inclusive. 1-indexed. |

### `GoogleCloudAiplatformV1RagContexts` fields

| Field | Type | Description |
|---|---|---|
| `contexts` | `array<GoogleCloudAiplatformV1RagContextsContext>` | All its contexts. |

### `GoogleCloudAiplatformV1RagContextsContext` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | GoogleCloudAiplatformV1RagChunk | Context of the retrieved chunk. |
| `score` | number (double) | According to the underlying Vector DB and the selected metric type, the score can be either the distance or the similarity between the query and the context and its range depends on the metric type. For example, if the metric type is COSINE_DISTANCE, it represents the distance between the query and the context. The larger the distance, the less relevant the context is to the query. The range is \[0, 2\], while 0 means the most relevant and 2 means the least relevant. |
| `sourceDisplayName` | string | The file display name. |
| `sourceUri` | string | If the file is imported from Cloud Storage or Google Drive, source_uri will be original file URI in Cloud Storage or Google Drive; if file is uploaded, source_uri will be file display name. |
| `text` | string | The text chunk. |

### `GoogleCloudAiplatformV1RagCorpus` fields

| Field | Type | Description |
|---|---|---|
| `corpusStatus` | GoogleCloudAiplatformV1CorpusStatus | Output only. RagCorpus state. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this RagCorpus was created. |
| `description` | string | Optional. The description of the RagCorpus. |
| `displayName` | string | Required. The display name of the RagCorpus. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Optional. Immutable. The CMEK key name used to encrypt at-rest data related to this Corpus. Only applicable to RagManagedDb option for Vector DB. This field can only be set at corpus creation time, and cannot be updated or deleted. |
| `name` | string | Output only. The resource name of the RagCorpus. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this RagCorpus was last updated. |
| `vectorDbConfig` | GoogleCloudAiplatformV1RagVectorDbConfig | Optional. Immutable. The config for the Vector DBs. |
| `vertexAiSearchConfig` | GoogleCloudAiplatformV1VertexAiSearchConfig | Optional. Immutable. The config for the Vertex AI Search. |

### `GoogleCloudAiplatformV1RagEmbeddingModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `vertexPredictionEndpoint` | GoogleCloudAiplatformV1RagEmbeddingModelConfigVertexPredictionEndpoint | The Vertex AI Prediction Endpoint that either refers to a publisher model or an endpoint that is hosting a 1P fine-tuned text embedding model. Endpoints hosting non-1P fine-tuned text embedding models are currently not supported. This is used for dense vector search. |

### `GoogleCloudAiplatformV1RagEmbeddingModelConfigVertexPredictionEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `endpoint` | string | Required. The endpoint resource name. Format: `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | string | Output only. The resource name of the model that is deployed on the endpoint. Present only when the endpoint is not a publisher model. Pattern: `projects/{project}/locations/{location}/models/{model}` |
| `modelVersionId` | string | Output only. Version ID of the model that is deployed on the endpoint. Present only when the endpoint is not a publisher model. |

### `GoogleCloudAiplatformV1RagEngineConfig` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Identifier. The name of the RagEngineConfig. Format: `projects/{project}/locations/{location}/ragEngineConfig` |
| `ragManagedDbConfig` | GoogleCloudAiplatformV1RagManagedDbConfig | The config of the RagManagedDb used by RagEngine. |

### `GoogleCloudAiplatformV1RagFile` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this RagFile was created. |
| `description` | string | Optional. The description of the RagFile. |
| `directUploadSource` | GoogleCloudAiplatformV1DirectUploadSource | Output only. The RagFile is encapsulated and uploaded in the UploadRagFile request. |
| `displayName` | string | Required. The display name of the RagFile. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `fileStatus` | GoogleCloudAiplatformV1FileStatus | Output only. State of the RagFile. |
| `gcsSource` | GoogleCloudAiplatformV1GcsSource | Output only. Google Cloud Storage location of the RagFile. It does not support wildcards in the Cloud Storage uri for now. |
| `googleDriveSource` | GoogleCloudAiplatformV1GoogleDriveSource | Output only. Google Drive location. Supports importing individual files as well as Google Drive folders. |
| `jiraSource` | GoogleCloudAiplatformV1JiraSource | The RagFile is imported from a Jira query. |
| `name` | string | Output only. The resource name of the RagFile. |
| `sharePointSources` | GoogleCloudAiplatformV1SharePointSources | The RagFile is imported from a SharePoint source. |
| `slackSource` | GoogleCloudAiplatformV1SlackSource | The RagFile is imported from a Slack channel. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this RagFile was last updated. |
| `userMetadata` | string | Output only. The metadata for metadata search. The user_metadata Needs to be in JSON format. |

### `GoogleCloudAiplatformV1RagFileChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `fixedLengthChunking` | GoogleCloudAiplatformV1RagFileChunkingConfigFixedLengthChunking | Specifies the fixed length chunking config. |

### `GoogleCloudAiplatformV1RagFileChunkingConfigFixedLengthChunking` fields

| Field | Type | Description |
|---|---|---|
| `chunkOverlap` | integer (int32) | The overlap between chunks. |
| `chunkSize` | integer (int32) | The size of the chunks. |

### `GoogleCloudAiplatformV1RagFileParsingConfig` fields

| Field | Type | Description |
|---|---|---|
| `layoutParser` | GoogleCloudAiplatformV1RagFileParsingConfigLayoutParser | The Layout Parser to use for RagFiles. |
| `llmParser` | GoogleCloudAiplatformV1RagFileParsingConfigLlmParser | The LLM Parser to use for RagFiles. |

### `GoogleCloudAiplatformV1RagFileParsingConfigLayoutParser` fields

| Field | Type | Description |
|---|---|---|
| `maxParsingRequestsPerMin` | integer (int32) | The maximum number of requests the job is allowed to make to the Document AI processor per minute. Consult https://cloud.google.com/document-ai/quotas and the Quota page for your project to set an appropriate value here. If unspecified, a default value of 120 QPM would be used. |
| `processorName` | string | The full resource name of a Document AI processor or processor version. The processor must have type `LAYOUT_PARSER_PROCESSOR`. If specified, the `additional_config.parse_as_scanned_pdf` field must be false. Format: \* `projects/{project_id}/locations/{location}/processors/{processor_id}` \* `projects/{project_id}/locations/{location}/processors/{processor_id}/processorVersions/{processor_version_id}` |

### `GoogleCloudAiplatformV1RagFileParsingConfigLlmParser` fields

| Field | Type | Description |
|---|---|---|
| `customParsingPrompt` | string | The prompt to use for parsing. If not specified, a default prompt will be used. |
| `maxParsingRequestsPerMin` | integer (int32) | The maximum number of requests the job is allowed to make to the LLM model per minute. Consult https://cloud.google.com/vertex-ai/generative-ai/docs/quotas and your document size to set an appropriate value here. If unspecified, a default value of 5000 QPM would be used. |
| `modelName` | string | The name of a LLM model used for parsing. Format: \* `projects/{project_id}/locations/{location}/publishers/{publisher}/models/{model}` |

### `GoogleCloudAiplatformV1RagFileTransformationConfig` fields

| Field | Type | Description |
|---|---|---|
| `ragFileChunkingConfig` | GoogleCloudAiplatformV1RagFileChunkingConfig | Specifies the chunking config for RagFiles. |

### `GoogleCloudAiplatformV1RagManagedDbConfig` fields

| Field | Type | Description |
|---|---|---|
| `basic` | GoogleCloudAiplatformV1RagManagedDbConfigBasic | Deprecated: Use `mode` instead to set the tier under Spanner. Sets the RagManagedDb to the Basic tier. |
| `scaled` | GoogleCloudAiplatformV1RagManagedDbConfigScaled | Deprecated: Use `mode` instead to set the tier under Spanner. Sets the RagManagedDb to the Scaled tier. |
| `serverless` | GoogleCloudAiplatformV1RagManagedDbConfigServerless | Sets the backend to be the serverless mode offered by RAG Engine. |
| `spanner` | GoogleCloudAiplatformV1RagManagedDbConfigSpanner | Sets the RAG Engine backend to be RagManagedDb, built on top of Spanner. NOTE: This is the default mode (w/ Basic Tier) if not explicitly chosen. |
| `unprovisioned` | GoogleCloudAiplatformV1RagManagedDbConfigUnprovisioned | Deprecated: Use `mode` instead to set the tier under Spanner. Sets the RagManagedDb to the Unprovisioned tier. |

### `GoogleCloudAiplatformV1RagManagedDbConfigSpanner` fields

| Field | Type | Description |
|---|---|---|
| `basic` | GoogleCloudAiplatformV1RagManagedDbConfigBasic | Sets the RagManagedDb to the Basic tier. This is the default tier for Spanner mode if not explicitly chosen. |
| `scaled` | GoogleCloudAiplatformV1RagManagedDbConfigScaled | Sets the RagManagedDb to the Scaled tier. |
| `unprovisioned` | GoogleCloudAiplatformV1RagManagedDbConfigUnprovisioned | Sets the RagManagedDb to the Unprovisioned tier. |

### `GoogleCloudAiplatformV1RagQuery` fields

| Field | Type | Description |
|---|---|---|
| `ragRetrievalConfig` | GoogleCloudAiplatformV1RagRetrievalConfig | Optional. The retrieval config for the query. |
| `text` | string | Optional. The query in text format to get relevant contexts. |

### `GoogleCloudAiplatformV1RagRetrievalConfig` fields

| Field | Type | Description |
|---|---|---|
| `filter` | GoogleCloudAiplatformV1RagRetrievalConfigFilter | Optional. Config for filters. |
| `ranking` | GoogleCloudAiplatformV1RagRetrievalConfigRanking | Optional. Config for ranking and reranking. |
| `topK` | integer (int32) | Optional. The number of contexts to retrieve. |

### `GoogleCloudAiplatformV1RagRetrievalConfigFilter` fields

| Field | Type | Description |
|---|---|---|
| `metadataFilter` | string | Optional. String for metadata filtering. |
| `vectorDistanceThreshold` | number (double) | Optional. Only returns contexts with vector distance smaller than the threshold. |
| `vectorSimilarityThreshold` | number (double) | Optional. Only returns contexts with vector similarity larger than the threshold. |

### `GoogleCloudAiplatformV1RagRetrievalConfigRanking` fields

| Field | Type | Description |
|---|---|---|
| `llmRanker` | GoogleCloudAiplatformV1RagRetrievalConfigRankingLlmRanker | Optional. Config for LlmRanker. |
| `rankService` | GoogleCloudAiplatformV1RagRetrievalConfigRankingRankService | Optional. Config for Rank Service. |

### `GoogleCloudAiplatformV1RagRetrievalConfigRankingLlmRanker` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Optional. The model name used for ranking. See Supported models (https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models). |

### `GoogleCloudAiplatformV1RagRetrievalConfigRankingRankService` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Optional. The model name of the rank service. Format: `semantic-ranker-512@latest` |

### `GoogleCloudAiplatformV1RagVectorDbConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiAuth` | GoogleCloudAiplatformV1ApiAuth | Authentication config for the chosen Vector DB. |
| `pinecone` | GoogleCloudAiplatformV1RagVectorDbConfigPinecone | The config for the Pinecone. |
| `ragEmbeddingModelConfig` | GoogleCloudAiplatformV1RagEmbeddingModelConfig | Optional. Immutable. The embedding model config of the Vector DB. |
| `ragManagedDb` | GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDb | The config for the RAG-managed Vector DB. |
| `vertexVectorSearch` | GoogleCloudAiplatformV1RagVectorDbConfigVertexVectorSearch | The config for the Vertex Vector Search. |

### `GoogleCloudAiplatformV1RagVectorDbConfigPinecone` fields

| Field | Type | Description |
|---|---|---|
| `indexName` | string | Pinecone index name. This value cannot be changed after it's set. |

### `GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDb` fields

| Field | Type | Description |
|---|---|---|
| `ann` | GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDbANN | Performs an ANN search on RagCorpus. Use this if you have a lot of files (> 10K) in your RagCorpus and want to reduce the search latency. |
| `knn` | GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDbKNN | Performs a KNN search on RagCorpus. Default choice if not specified. |

### `GoogleCloudAiplatformV1RagVectorDbConfigRagManagedDbANN` fields

| Field | Type | Description |
|---|---|---|
| `leafCount` | integer (int32) | Number of leaf nodes in the tree-based structure. Each leaf node contains groups of closely related vectors along with their corresponding centroid. Recommended value is 10 \* sqrt(num of RagFiles in your RagCorpus). Default value is 500. |
| `treeDepth` | integer (int32) | The depth of the tree-based structure. Only depth values of 2 and 3 are supported. Recommended value is 2 if you have if you have O(10K) files in the RagCorpus and set this to 3 if more than that. Default value is 2. |

### `GoogleCloudAiplatformV1RagVectorDbConfigVertexVectorSearch` fields

| Field | Type | Description |
|---|---|---|
| `index` | string | The resource name of the Index. Format: `projects/{project}/locations/{location}/indexes/{index}` |
| `indexEndpoint` | string | The resource name of the Index Endpoint. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

### `GoogleCloudAiplatformV1RawOutput` fields

| Field | Type | Description |
|---|---|---|
| `rawOutput` | `array<string>` | Output only. Raw output string. |

### `GoogleCloudAiplatformV1RawPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApiHttpBody | The prediction input. Supports HTTP headers and arbitrary data payload. A DeployedModel may have an upper limit on the number of instances it supports per request. When this limit it is exceeded for an AutoML model, the RawPredict method returns an error. When this limit is exceeded for a custom-trained model, the behavior varies depending on the model. You can specify the schema for each instance in the predict_schemata.instance_schema_uri field when you create a Model. This schema applies when you deploy the `Model` as a `DeployedModel` to an Endpoint and use the `RawPredict` method. |

### `GoogleCloudAiplatformV1RayClusterAutoscalingSpec` fields

| Field | Type | Description |
|---|---|---|
| `idleTimeoutMinutes` | string (int64) | Optional. The number of minutes that need to pass before an idle worker node is removed by the autoscaler. Default is 5 mins. |
| `upscalingSpeed` | string (int64) | Optional. The number of nodes allowed to be pending as a multiple of the current number of nodes. OSS Ray reference (https://docs.ray.io/en/latest/cluster/vms/user-guides/configuring-autoscaling.html#upscaling-and-downscaling-speed) |

### `GoogleCloudAiplatformV1RayLogsSpec` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Flag to disable the export of Ray OSS logs to Cloud Logging. |

### `GoogleCloudAiplatformV1RayMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Flag to disable the Ray metrics collection. |
| `enableUsageStatsCollection` | boolean | Optional. Flag to enable the Ray usage stats collection by Anyscale. https://docs.ray.io/en/latest/cluster/usage-stats.html#usage-stats-collection Disable by default. |

### `GoogleCloudAiplatformV1RaySpec` fields

| Field | Type | Description |
|---|---|---|
| `headNodeResourcePoolId` | string | Optional. This will be used to indicate which resource pool will serve as the Ray head node(the first node within that pool). Will use the machine from the first workerpool as the head node by default if this field isn't set. |
| `imageUri` | string | Optional. Default image for user to choose a preferred ML framework (for example, TensorFlow or Pytorch) by choosing from Vertex prebuilt images (https://cloud.google.com/vertex-ai/docs/training/pre-built-containers). Either this or the resource_pool_images is required. Use this field if you need all the resource pools to have the same Ray image. Otherwise, use the {@code resource_pool_images} field. |
| `rayClusterAutoscalingSpec` | GoogleCloudAiplatformV1RayClusterAutoscalingSpec | Optional. Optional Ray autoscaling configurations. |
| `rayLogsSpec` | GoogleCloudAiplatformV1RayLogsSpec | Optional. OSS Ray logging configurations. |
| `rayMetricSpec` | GoogleCloudAiplatformV1RayMetricSpec | Optional. Ray metrics configurations. |
| `resourcePoolImages` | `map<string, string>` | Optional. Required if image_uri isn't set. A map of resource_pool_id to prebuild Ray image if user need to use different images for different head/worker pools. This map needs to cover all the resource pool ids. Example: { "ray_head_node_pool": "head image" "ray_worker_node_pool1": "worker image" "ray_worker_node_pool2": "another worker image" } |

### `GoogleCloudAiplatformV1ReadFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `entityId` | string | Required. ID for a specific entity. For example, for a machine learning model predicting user clicks on a website, an entity ID could be `user_123`. |
| `featureSelector` | GoogleCloudAiplatformV1FeatureSelector | Required. Selector choosing Features of the target EntityType. |

### `GoogleCloudAiplatformV1ReadFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `entityView` | GoogleCloudAiplatformV1ReadFeatureValuesResponseEntityView | Entity view with Feature values. This may be the entity in the Featurestore if values for all Features were requested, or a projection of the entity in the Featurestore if values for only some Features were requested. |
| `header` | GoogleCloudAiplatformV1ReadFeatureValuesResponseHeader | Response header. |

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseEntityView` fields

| Field | Type | Description |
|---|---|---|
| `data` | `array<GoogleCloudAiplatformV1ReadFeatureValuesResponseEntityViewData>` | Each piece of data holds the k requested values for one requested Feature. If no values for the requested Feature exist, the corresponding cell will be empty. This has the same size and is in the same order as the features from the header ReadFeatureValuesResponse.header. |
| `entityId` | string | ID of the requested entity. |

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseEntityViewData` fields

| Field | Type | Description |
|---|---|---|
| `value` | GoogleCloudAiplatformV1FeatureValue | Feature value if a single value is requested. |
| `values` | GoogleCloudAiplatformV1FeatureValueList | Feature values list if values, successive in time, are requested. If the requested number of values is greater than the number of existing Feature values, nonexistent values are omitted instead of being returned as empty. |

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseFeatureDescriptor` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Feature ID. |

### `GoogleCloudAiplatformV1ReadFeatureValuesResponseHeader` fields

| Field | Type | Description |
|---|---|---|
| `entityType` | string | The resource name of the EntityType from the ReadFeatureValuesRequest. Value format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`. |
| `featureDescriptors` | `array<GoogleCloudAiplatformV1ReadFeatureValuesResponseFeatureDescriptor>` | List of Feature metadata corresponding to each piece of ReadFeatureValuesResponse.EntityView.data. |

### `GoogleCloudAiplatformV1ReadIndexDatapointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | The ID of the DeployedIndex that will serve the request. |
| `ids` | `array<string>` | IDs of the datapoints to be searched for. |

### `GoogleCloudAiplatformV1ReadIndexDatapointsResponse` fields

| Field | Type | Description |
|---|---|---|
| `datapoints` | `array<GoogleCloudAiplatformV1IndexDatapoint>` | The result list of datapoints. |

### `GoogleCloudAiplatformV1ReadTensorboardBlobDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `blobs` | `array<GoogleCloudAiplatformV1TensorboardBlob>` | Blob messages containing blob bytes. |

### `GoogleCloudAiplatformV1ReadTensorboardSizeResponse` fields

| Field | Type | Description |
|---|---|---|
| `storageSizeByte` | string (int64) | Payload storage size for the TensorBoard |

### `GoogleCloudAiplatformV1ReadTensorboardTimeSeriesDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `timeSeriesData` | GoogleCloudAiplatformV1TimeSeriesData | The returned time series data. |

### `GoogleCloudAiplatformV1ReadTensorboardUsageResponse` fields

| Field | Type | Description |
|---|---|---|
| `monthlyUsageData` | `map<string, GoogleCloudAiplatformV1ReadTensorboardUsageResponsePerMonthUsageData>` | Maps year-month (YYYYMM) string to per month usage data. |

### `GoogleCloudAiplatformV1ReadTensorboardUsageResponsePerMonthUsageData` fields

| Field | Type | Description |
|---|---|---|
| `userUsageData` | `array<GoogleCloudAiplatformV1ReadTensorboardUsageResponsePerUserUsageData>` | Usage data for each user in the given month. |

### `GoogleCloudAiplatformV1ReadTensorboardUsageResponsePerUserUsageData` fields

| Field | Type | Description |
|---|---|---|
| `username` | string | User's username |
| `viewCount` | string (int64) | Number of times the user has read data within the Tensorboard. |

### `GoogleCloudAiplatformV1ReasoningEngine` fields

| Field | Type | Description |
|---|---|---|
| `contextSpec` | GoogleCloudAiplatformV1ReasoningEngineContextSpec | Optional. Configuration for how Agent Engine sub-resources should manage context. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this ReasoningEngine was created. |
| `description` | string | Optional. The description of the ReasoningEngine. |
| `displayName` | string | Required. The display name of the ReasoningEngine. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for a ReasoningEngine. If set, this ReasoningEngine and all sub-resources of this ReasoningEngine will be secured by this key. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Labels for the ReasoningEngine. |
| `name` | string | Identifier. The resource name of the ReasoningEngine. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `spec` | GoogleCloudAiplatformV1ReasoningEngineSpec | Optional. Configurations of the ReasoningEngine |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this ReasoningEngine was most recently updated. |

### `GoogleCloudAiplatformV1ReasoningEngineContextSpec` fields

| Field | Type | Description |
|---|---|---|
| `memoryBankConfig` | GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfig | Optional. Specification for a Memory Bank, which manages memories for the Agent Engine. |

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfig` fields

| Field | Type | Description |
|---|---|---|
| `customizationConfigs` | `array<GoogleCloudAiplatformV1MemoryBankCustomizationConfig>` | Optional. Configuration for how to customize Memory Bank behavior for a particular scope. |
| `disableMemoryRevisions` | boolean | If true, no memory revisions will be created for any requests to the Memory Bank. |
| `generationConfig` | GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigGenerationConfig | Optional. Configuration for how to generate memories for the Memory Bank. |
| `similaritySearchConfig` | GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigSimilaritySearchConfig | Optional. Configuration for how to perform similarity search on memories. If not set, the Memory Bank will use the default embedding model `text-embedding-005`. |
| `ttlConfig` | GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigTtlConfig | Optional. Configuration for automatic TTL ("time-to-live") of the memories in the Memory Bank. If not set, TTL will not be applied automatically. The TTL can be explicitly set by modifying the `expire_time` of each Memory resource. |

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `generationTriggerConfig` | GoogleCloudAiplatformV1MemoryGenerationTriggerConfig | Optional. Specifies the default trigger configuration for generating memories using `IngestEvents`. |
| `model` | string | Optional. The model used to generate memories. Format: `projects/{project}/locations/{location}/publishers/google/models/{model}`. |

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigSimilaritySearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `embeddingModel` | string | Required. The model used to generate embeddings to lookup similar memories. Format: `projects/{project}/locations/{location}/publishers/google/models/{model}`. |

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigTtlConfig` fields

| Field | Type | Description |
|---|---|---|
| `defaultTtl` | string (google-duration) | Optional. The default TTL duration of the memories in the Memory Bank. This applies to all operations that create or update a memory. |
| `granularTtlConfig` | GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigTtlConfigGranularTtlConfig | Optional. The granular TTL configuration of the memories in the Memory Bank. |
| `memoryRevisionDefaultTtl` | string (google-duration) | Optional. The default TTL duration of the memory revisions in the Memory Bank. This applies to all operations that create a memory revision. If not set, a default TTL of 365 days will be used. |

### `GoogleCloudAiplatformV1ReasoningEngineContextSpecMemoryBankConfigTtlConfigGranularTtlConfig` fields

| Field | Type | Description |
|---|---|---|
| `createTtl` | string (google-duration) | Optional. The TTL duration for memories uploaded via CreateMemory. |
| `generateCreatedTtl` | string (google-duration) | Optional. The TTL duration for memories newly generated via GenerateMemories (GenerateMemoriesResponse.GeneratedMemory.Action.CREATED). |
| `generateUpdatedTtl` | string (google-duration) | Optional. The TTL duration for memories updated via GenerateMemories (GenerateMemoriesResponse.GeneratedMemory.Action.UPDATED). In the case of an UPDATE action, the `expire_time` of the existing memory will be updated to the new value (now + TTL). |

### `GoogleCloudAiplatformV1ReasoningEngineSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentFramework` | string | Optional. The OSS agent framework used to develop the agent. Currently supported values: "google-adk", "langchain", "langgraph", "ag2", "llama-index", "custom", "claude-sdk", "openai-sdk". |
| `buildSpec` | GoogleCloudAiplatformV1ReasoningEngineSpecBuildSpec | Optional. Configuration for building container image. |
| `classMethods` | `array<map<string, any>>` | Optional. Declarations for object class methods in OpenAPI specification format. |
| `containerSpec` | GoogleCloudAiplatformV1ReasoningEngineSpecContainerSpec | Deploy from a container image with a defined entrypoint and commands. |
| `deploymentSpec` | GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpec | Optional. The specification of a Reasoning Engine deployment. |
| `effectiveIdentity` | string | Output only. The identity to use for the Reasoning Engine. It can contain one of the following values: \* service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com (for the default service agent when `identity_type` is `IDENTITY_TYPE_UNSPECIFIED` or `SERVICE_ACCOUNT` and `service_account` is not set) \* {name}@{project}.iam.gserviceaccount.com (for a custom `service_account` when `identity_type` is `IDENTITY_TYPE_UNSPECIFIED` or `SERVICE_ACCOUNT`) \* agents.global.org-{org}.system.id.goog/resources/aiplatform/projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine} (or `agents.global.proj-{project_number}.system.id.goog/...` for org-less projects; for `AGENT_IDENTITY` identity type — prepend `principal://` when used in IAM policy bindings) |
| `identityType` | string enum | Optional. The identity type to use for the Reasoning Engine. If not specified, the `service_account` field will be used if set, otherwise the default Vertex AI Reasoning Engine Service Agent in the project will be used. WARNING: The default Vertex AI Reasoning Engine Service Agent (`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`) is shared across all Reasoning Engines in the project that do not specify an isolated identity or custom service account. Any permissions or secrets granted to it can be accessed by any principal permitted to deploy or update agents in the project (even without using `secret_env`, by calling APIs directly from agent code). Prefer `AGENT_IDENTITY` (and restrict `aiplatform.reasoningEngines.update` permissions on the engine) or a dedicated custom `service_account` when granting access to sensitive resources such as Secret Manager secrets. Values: `IDENTITY_TYPE_UNSPECIFIED`, `SERVICE_ACCOUNT`, `AGENT_IDENTITY`. |
| `packageSpec` | GoogleCloudAiplatformV1ReasoningEngineSpecPackageSpec | Optional. User provided package spec of the ReasoningEngine. Ignored when users directly specify a deployment image through `deployment_spec.first_party_image_override`, but keeping the field_behavior to avoid introducing breaking changes. The `deployment_source` field should not be set if `package_spec` is specified. |
| `serviceAccount` | string | Optional. The service account that the Reasoning Engine artifact runs as. It should have "roles/storage.objectViewer" for reading the user project's Cloud Storage and "roles/aiplatform.user" for using Vertex extensions. If not specified and `identity_type` is not `AGENT_IDENTITY`, the default Vertex AI Reasoning Engine Service Agent in the project will be used. WARNING: The default Vertex AI Reasoning Engine Service Agent (`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`) is shared across all Reasoning Engines in the project that do not specify an isolated identity or custom service account. Any permissions or secrets granted to it can be accessed by any principal permitted to deploy or update agents in the project (even without using `secret_env`, by calling APIs directly from agent code). For sensitive resources such as Secret Manager secrets, use `identity_type = AGENT_IDENTITY` (restricting `aiplatform.reasoningEngines.update` access to that engine) or a dedicated custom `service_account`. |
| `sourceCodeSpec` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpec | Deploy from source code files with a defined entrypoint. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecBuildSpec` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | string | Optional. The service account that Cloud Build uses to run the build. This field is only applicable when `worker_pool` is specified (i.e., for private pools). If `worker_pool` is not specified, this field is ignored and the build runs using the Google-managed service agent. Format: `projects/{project}/serviceAccounts/{service_account}` or `{service_account}@{project}.iam.gserviceaccount.com` |
| `workerPool` | string | Optional. Identifier. The resource name of the Cloud Build WorkerPool to use for the build. Format: `projects/{project}/locations/{location}/workerPools/{worker_pool}` |

### `GoogleCloudAiplatformV1ReasoningEngineSpecContainerSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageUri` | string | Required. The Artifact Registry Docker image URI (e.g., us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag) of the container image that is to be run on each worker replica. |
| `port` | integer (int32) | Optional. The port the container listens on. Defaults to 8080 if unset. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentGatewayConfig` | GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfig | Optional. Agent Gateway configuration for the Reasoning Engine deployment. |
| `containerConcurrency` | integer (int32) | Optional. Concurrency for each container and agent server. Recommended value: 2 \* cpu + 1. Defaults to 9. |
| `env` | `array<GoogleCloudAiplatformV1EnvVar>` | Optional. Environment variables to be set with the Reasoning Engine deployment. The environment variables can be updated through the UpdateReasoningEngine API. |
| `keepAliveProbe` | GoogleCloudAiplatformV1KeepAliveProbe | Optional. Specifies the configuration for keep-alive probe. Contains configuration on a specified endpoint that a deployment host should use to keep the container alive based on the probe settings. Pass an empty message (`{}`) to use the default keep-alive probe (`max_seconds = 3600`), which is supported for `AdkApp` (`agent_framework = "google-adk"`) deployments. Custom `http_get` and `max_seconds` settings are only supported when deploying via `ContainerSpec` or `SourceCodeSpec.ImageSpec`. |
| `maxInstances` | integer (int32) | Optional. The maximum number of application instances that can be launched to handle increased traffic. Defaults to 100. Range: \[1, 1000\]. If VPC-SC or PSC-I is enabled, the acceptable range is \[1, 100\]. |
| `minInstances` | integer (int32) | Optional. The minimum number of application instances that will be kept running at all times. Defaults to 1. Range: \[0, 75\]. |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1PscInterfaceConfig | Optional. Configuration for PSC-I. |
| `resourceLimits` | `map<string, string>` | Optional. Resource limits for each container. Only 'cpu' and 'memory' keys are supported. Defaults to {"cpu": "4", "memory": "4Gi"}. \* The only supported values for CPU are '1', '2', '4', '6' and '8'. For more information, go to https://cloud.google.com/run/docs/configuring/cpu. \* The only supported values for memory are '1Gi', '2Gi', ... '32 Gi'. \* For required cpu on different memory values, go to https://cloud.google.com/run/docs/configuring/memory-limits |
| `secretEnv` | `array<GoogleCloudAiplatformV1SecretEnvVar>` | Optional. Environment variables where the value is a secret in Secret Manager. Secrets must be global secrets in the same project as the Reasoning Engine. At startup (and during deployment validation for service-account-based deployments), the Reasoning Engine accesses the referenced secrets using its configured runtime identity. Grant the Secret Manager Secret Accessor role (`roles/secretmanager.secretAccessor`) on the specific secret to an isolated per-agent identity (`identity_type = AGENT_IDENTITY`) or a dedicated custom `service_account`. When using `AGENT_IDENTITY`, create the Reasoning Engine first without `secret_env`, grant access to its provisioned agent identity (prepend `principal://` to the `effective_identity` value returned by the SDK/CLI, e.g., `principal://agents.global...`), and then update the Reasoning Engine to add `secret_env`. WARNING: Avoid granting secret access to the default Vertex AI Reasoning Engine Service Agent (`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`). That service agent is shared across all Reasoning Engines in the project that do not specify an isolated identity or custom service account, so any principal with permission to deploy or update agents in the project can access secrets granted to it (including without `secret_env`, by calling Secret Manager directly from agent code). Note also that any principal with `aiplatform.reasoningEngines.update` permission on an `AGENT_IDENTITY` engine can run code as that agent's identity; restrict update permissions accordingly. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentToAnywhereConfig` | GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigAgentToAnywhereConfig | Optional. Configuration for traffic originating from the Reasoning Engine. When unset, outgoing traffic is not routed through an Agent Gateway. |
| `clientToAgentConfig` | GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigClientToAgentConfig | Optional. Configuration for traffic targeting the Reasoning Engine. When unset, incoming traffic is not routed through an Agent Gateway. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigAgentToAnywhereConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentGateway` | string | Required. The resource name of the Agent Gateway for outbound traffic. It must be set to a Google-managed gateway whose `governed_access_path` is `AGENT_TO_ANYWHERE`. Format: `projects/{project}/locations/{location}/agentGateways/{agent_gateway}` |

### `GoogleCloudAiplatformV1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigClientToAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentGateway` | string | Required. The resource name of the Agent Gateway to use for inbound traffic. It must be set to a Google-managed gateway whose `governed_access_path` is `CLIENT_TO_AGENT`. Format: `projects/{project}/locations/{location}/agentGateways/{agent_gateway}` |

### `GoogleCloudAiplatformV1ReasoningEngineSpecPackageSpec` fields

| Field | Type | Description |
|---|---|---|
| `dependencyFilesGcsUri` | string | Optional. The Cloud Storage URI of the dependency files in tar.gz format. |
| `pickleObjectGcsUri` | string | Optional. The Cloud Storage URI of the pickled python object. |
| `pythonVersion` | string | Optional. The Python version. Supported values are 3.10, 3.11, 3.12, 3.13, 3.14. If not specified, the default value is 3.10. |
| `requirementsGcsUri` | string | Optional. The Cloud Storage URI of the `requirements.txt` file |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentConfigSource` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecAgentConfigSource | Source code is generated from the agent config. |
| `developerConnectSource` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecDeveloperConnectSource | Source code is in a Git repository managed by Developer Connect. |
| `gitSource` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecGitSource | Source code is in a public Git repository. |
| `imageSpec` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecImageSpec | Optional. Configuration for building an image with custom config file. |
| `inlineSource` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecInlineSource | Source code is provided directly in the request. |
| `pythonSpec` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecPythonSpec | Configuration for a Python application. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecAgentConfigSource` fields

| Field | Type | Description |
|---|---|---|
| `adkConfig` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecAgentConfigSourceAdkConfig | Required. The ADK configuration. |
| `inlineSource` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecInlineSource | Optional. Any additional files needed to interpret the config. If a `requirements.txt` file is present in the `inline_source`, the corresponding packages will be installed. If no `requirements.txt` file is present in `inline_source`, then the latest version of `google-adk` will be installed for interpreting the ADK config. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecAgentConfigSourceAdkConfig` fields

| Field | Type | Description |
|---|---|---|
| `jsonConfig` | `map<string, any>` | Required. The value of the ADK config in JSON format. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecDeveloperConnectConfig` fields

| Field | Type | Description |
|---|---|---|
| `dir` | string | Required. Directory, relative to the source root, in which to run the build. |
| `gitRepositoryLink` | string | Required. The Developer Connect Git repository link, formatted as `projects/*/locations/*/connections/*/gitRepositoryLink/*`. |
| `revision` | string | Required. The revision to fetch from the Git repository such as a branch, a tag, a commit SHA, or any Git ref. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecDeveloperConnectSource` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecDeveloperConnectConfig | Required. The Developer Connect configuration that defines the specific repository, revision, and directory to use as the source code root. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecGitSource` fields

| Field | Type | Description |
|---|---|---|
| `dir` | string | Optional. Directory, relative to the source root, in which to run the build. |
| `revision` | string | Required. The revision to fetch from the Git repository: a branch, a tag, or a full commit SHA. Abbreviated commit SHAs are not supported. |
| `url` | string | Required. The HTTPS URL of the public Git repository to clone. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecImageSpec` fields

| Field | Type | Description |
|---|---|---|
| `buildArgs` | `map<string, string>` | Optional. Build arguments to be used. They will be passed through --build-arg flags. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `sourceArchive` | string (byte) | Required. Input only. The application source code archive. It must be a compressed tarball (.tar.gz) file. |

### `GoogleCloudAiplatformV1ReasoningEngineSpecSourceCodeSpecPythonSpec` fields

| Field | Type | Description |
|---|---|---|
| `entrypointModule` | string | Optional. The Python module to load as the entrypoint, specified as a fully qualified module name. For example: path.to.agent. If not specified, defaults to "agent". The project root will be added to Python sys.path, allowing imports to be specified relative to the root. This field should not be set if the source is `agent_config_source`. |
| `entrypointObject` | string | Optional. The name of the callable object within the `entrypoint_module` to use as the application If not specified, defaults to "root_agent". This field should not be set if the source is `agent_config_source`. |
| `requirementsFile` | string | Optional. The path to the requirements file, relative to the source root. If not specified, defaults to "requirements.txt". |
| `version` | string | Optional. The version of Python to use. Supported versions include 3.10, 3.11, 3.12, 3.13, 3.14. If not specified, default value is 3.10. |

### `GoogleCloudAiplatformV1RebaseTunedModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `artifactDestination` | GoogleCloudAiplatformV1GcsDestination | Optional. The Google Cloud Storage location to write the artifacts to. |
| `deployToSameEndpoint` | boolean | Optional. By default, rebasing a model creates a new endpoint for the new model. If this flag is set to true, the new model will be deployed to the same endpoint as the original model. WARNING: If you deploy to the same endpoint, the original model will be un-deployed and replaced by the new model. |
| `tunedModelRef` | GoogleCloudAiplatformV1TunedModelRef | Required. A reference to the tuned model to rebase. |
| `tuningJob` | GoogleCloudAiplatformV1TuningJob | Optional. The tuning job to be updated. Users can use this field to overwrite tuning configs. |

### `GoogleCloudAiplatformV1RebootPersistentResourceOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for PersistentResource. |
| `progressMessage` | string | Progress Message for Reboot LRO |

### `GoogleCloudAiplatformV1RemoveContextChildrenRequest` fields

| Field | Type | Description |
|---|---|---|
| `childContexts` | `array<string>` | The resource names of the child Contexts. |

### `GoogleCloudAiplatformV1RemoveDatapointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `datapointIds` | `array<string>` | A list of datapoint ids to be deleted. |

### `GoogleCloudAiplatformV1ReplicatedVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | Optional. The mimetype of the voice sample. The only currently supported value is `audio/wav`. This represents 16-bit signed little-endian wav data, with a 24kHz sampling rate. `mime_type` will default to `audio/wav` if not set. |
| `voiceSampleAudio` | string (byte) | Optional. The sample of the custom voice. |

### `GoogleCloudAiplatformV1ReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Optional. Corresponds to the label key of a reservation resource. To target a SPECIFIC_RESERVATION by name, use `compute.googleapis.com/reservation-name` as the key and specify the name of your reservation as its value. |
| `reservationAffinityType` | string enum | Required. Specifies the reservation affinity type. Values: `TYPE_UNSPECIFIED`, `NO_RESERVATION`, `ANY_RESERVATION`, `SPECIFIC_RESERVATION`. |
| `values` | `array<string>` | Optional. Corresponds to the label values of a reservation resource. This must be the resource name of the reservation, reservation block, or reservation sub- block. |

### `GoogleCloudAiplatformV1ResourcePool` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingSpec` | GoogleCloudAiplatformV1ResourcePoolAutoscalingSpec | Optional. Optional spec to configure GKE or Ray-on-Vertex autoscaling |
| `diskSpec` | GoogleCloudAiplatformV1DiskSpec | Optional. Disk spec for the machine in this node pool. |
| `id` | string | Immutable. The unique ID in a PersistentResource for referring to this resource pool. User can specify it if necessary. Otherwise, it's generated automatically. |
| `machineSpec` | GoogleCloudAiplatformV1MachineSpec | Required. Immutable. The specification of a single machine. |
| `replicaCount` | string (int64) | Optional. The total number of machines to use for this resource pool. |
| `usedReplicaCount` | string (int64) | Output only. The number of machines currently in use by training jobs for this resource pool. Will replace idle_replica_count. |

### `GoogleCloudAiplatformV1ResourcePoolAutoscalingSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxReplicaCount` | string (int64) | Optional. max replicas in the node pool, must be ≥ replica_count and > min_replica_count or will throw error |
| `minReplicaCount` | string (int64) | Optional. min replicas in the node pool, must be ≤ replica_count and < max_replica_count or will throw error. For autoscaling enabled Ray-on-Vertex, we allow min_replica_count of a resource_pool to be 0 to match the OSS Ray behavior(https://docs.ray.io/en/latest/cluster/vms/user-guides/configuring-autoscaling.html#cluster-config-parameters). As for Persistent Resource, the min_replica_count must be > 0, we added a corresponding validation inside CreatePersistentResourceRequestValidator.java. |

### `GoogleCloudAiplatformV1ResourceRuntime` fields

| Field | Type | Description |
|---|---|---|
| `accessUris` | `map<string, string>` | Output only. URIs for user to connect to the Cluster. Example: { "RAY_HEAD_NODE_INTERNAL_IP": "head-node-IP:10001" "RAY_DASHBOARD_URI": "ray-dashboard-address:8888" } |

### `GoogleCloudAiplatformV1ResourceRuntimeSpec` fields

| Field | Type | Description |
|---|---|---|
| `raySpec` | GoogleCloudAiplatformV1RaySpec | Optional. Ray cluster configuration. Required when creating a dedicated RayCluster on the PersistentResource. |
| `serviceAccountSpec` | GoogleCloudAiplatformV1ServiceAccountSpec | Optional. Configure the use of workload identity on the PersistentResource |

### `GoogleCloudAiplatformV1ResourcesConsumed` fields

| Field | Type | Description |
|---|---|---|
| `replicaHours` | number (double) | Output only. The number of replica hours used. Note that many replicas may run in parallel, and additionally any given work may be queued for some time. Therefore this value is not strictly related to wall time. |

### `GoogleCloudAiplatformV1ResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `audio` | GoogleCloudAiplatformV1AudioResponseFormat | Audio output format. |
| `image` | GoogleCloudAiplatformV1ImageResponseFormat | Image output format. |
| `text` | GoogleCloudAiplatformV1TextResponseFormat | Text output format. |
| `video` | GoogleCloudAiplatformV1VideoResponseFormat | Video output format. |

### `GoogleCloudAiplatformV1RestoreDatasetVersionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1ResumeScheduleRequest` fields

| Field | Type | Description |
|---|---|---|
| `catchUp` | boolean | Optional. Whether to backfill missed runs when the schedule is resumed from PAUSED state. If set to true, all missed runs will be scheduled. New runs will be scheduled after the backfill is complete. This will also update Schedule.catch_up field. Default to false. |

### `GoogleCloudAiplatformV1Retrieval` fields

| Field | Type | Description |
|---|---|---|
| `disableAttribution` | boolean | Optional. Deprecated. This option is no longer supported. |
| `externalApi` | GoogleCloudAiplatformV1ExternalApi | Use data source powered by external API for grounding. |
| `vertexAiSearch` | GoogleCloudAiplatformV1VertexAISearch | Set to use data source powered by Vertex AI Search. |
| `vertexRagStore` | GoogleCloudAiplatformV1VertexRagStore | Set to use data source powered by Vertex RAG store. User data is uploaded via the VertexRagDataService. |

### `GoogleCloudAiplatformV1RetrievalConfig` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The language code of the user. |
| `latLng` | GoogleTypeLatLng | The location of the user. |

### `GoogleCloudAiplatformV1RetrievalMetadata` fields

| Field | Type | Description |
|---|---|---|
| `googleSearchDynamicRetrievalScore` | number (float) | Optional. A score indicating how likely it is that a Google Search query could help answer the prompt. The score is in the range of `[0, 1]`. A score of 1 means the model is confident that a search will be helpful, and 0 means it is not. This score is populated only when Google Search grounding and dynamic retrieval are enabled. The score is used to determine whether to trigger a search. |

### `GoogleCloudAiplatformV1RetrieveContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1RagQuery | Required. Single RAG retrieve query. |
| `vertexRagStore` | GoogleCloudAiplatformV1RetrieveContextsRequestVertexRagStore | The data source for Vertex RagStore. |

### `GoogleCloudAiplatformV1RetrieveContextsRequestVertexRagStore` fields

| Field | Type | Description |
|---|---|---|
| `ragResources` | `array<GoogleCloudAiplatformV1RetrieveContextsRequestVertexRagStoreRagResource>` | Optional. The representation of the rag source. It can be used to specify corpus only or ragfiles. Currently only support one corpus or multiple files from one corpus. In the future we may open up multiple corpora support. |
| `vectorDistanceThreshold` | number (double) | Optional. Only return contexts with vector distance smaller than the threshold. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1RetrieveContextsRequestVertexRagStoreRagResource` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpus` | string | Optional. RagCorpora resource name. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds` | `array<string>` | Optional. rag_file_id. The files should be in the same rag_corpus set in rag_corpus field. |

### `GoogleCloudAiplatformV1RetrieveContextsResponse` fields

| Field | Type | Description |
|---|---|---|
| `contexts` | GoogleCloudAiplatformV1RagContexts | The contexts of the query. |

### `GoogleCloudAiplatformV1RetrieveMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. The standard list filter that will be applied to the retrieved memories. More detail in AIP-160 (https://google.aip.dev/160). Supported fields: \* `fact` \* `create_time` \* `update_time` \* `topics` (i.e. `topics.custom_memory_topic_label: "example topic" OR topics.managed_memory_topic: USER_PREFERENCES`) |
| `filterGroups` | `array<GoogleCloudAiplatformV1MemoryConjunctionFilter>` | Optional. Metadata filters that will be applied to the retrieved memories' `metadata` using OR logic. Filters are defined using disjunctive normal form (OR of ANDs). For example: `filter_groups: [{filters: [{key: "author", value: {string_value: "agent 123"}, op: EQUAL}]}, {filters: [{key: "label", value: {string_value: "travel"}, op: EQUAL}, {key: "author", value: {string_value: "agent 321"}, op: EQUAL}]}]` would be equivalent to the logical expression: `(metadata.author = "agent 123" OR (metadata.label = "travel" AND metadata.author = "agent 321"))`. |
| `memoryTypes` | `array<string enum>` | Optional. Specifies the types of memories to retrieve. If this field is empty or not provided, the request will default to retrieving only memories of type `NATURAL_LANGUAGE_COLLECTION`. If populated, the request will retrieve memories matching any of the specified `MemoryType` values. Values: `MEMORY_TYPE_UNSPECIFIED`, `NATURAL_LANGUAGE_COLLECTION`, `STRUCTURED_PROFILE`. |
| `scope` | `map<string, string>` | Required. The scope of the memories to retrieve. A memory must have exactly the same scope (`Memory.scope`) as the scope provided here to be retrieved (same keys and values). Order does not matter, but it is case-sensitive. |
| `similaritySearchParams` | GoogleCloudAiplatformV1RetrieveMemoriesRequestSimilaritySearchParams | Parameters for semantic similarity search based retrieval. |
| `simpleRetrievalParams` | GoogleCloudAiplatformV1RetrieveMemoriesRequestSimpleRetrievalParams | Parameters for simple (non-similarity search) retrieval. |

### `GoogleCloudAiplatformV1RetrieveMemoriesRequestSimilaritySearchParams` fields

| Field | Type | Description |
|---|---|---|
| `searchQuery` | string | Required. Query to use for similarity search retrieval. If provided, then the parent ReasoningEngine must have ReasoningEngineContextSpec.MemoryBankConfig.SimilaritySearchConfig set. |
| `topK` | integer (int32) | Optional. The maximum number of memories to return. The service may return fewer than this value. If unspecified, at most 3 memories will be returned. The maximum value is 100; values above 100 will be coerced to 100. |

### `GoogleCloudAiplatformV1RetrieveMemoriesRequestSimpleRetrievalParams` fields

| Field | Type | Description |
|---|---|---|
| `pageSize` | integer (int32) | Optional. The maximum number of memories to return. The service may return fewer than this value. If unspecified, at most 3 memories will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | string | Optional. A page token, received from a previous `RetrieveMemories` call. Provide this to retrieve the subsequent page. |

### `GoogleCloudAiplatformV1RetrieveMemoriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. This token is not set if similarity search was used for retrieval. |
| `retrievedMemories` | `array<GoogleCloudAiplatformV1RetrieveMemoriesResponseRetrievedMemory>` | The retrieved memories. |

### `GoogleCloudAiplatformV1RetrieveMemoriesResponseRetrievedMemory` fields

| Field | Type | Description |
|---|---|---|
| `distance` | number (double) | The distance between the query and the retrieved Memory. Smaller values indicate more similar memories. This is only set if similarity search was used for retrieval. |
| `memory` | GoogleCloudAiplatformV1Memory | The retrieved Memory. |

### `GoogleCloudAiplatformV1RollbackMemoryRequest` fields

| Field | Type | Description |
|---|---|---|
| `targetRevisionId` | string (int64) | Required. The ID of the revision to rollback to. |

### `GoogleCloudAiplatformV1RougeInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1RougeInstance>` | Required. Repeated rouge instances. |
| `metricSpec` | GoogleCloudAiplatformV1RougeSpec | Required. Spec for rouge score metric. |

### `GoogleCloudAiplatformV1RougeInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1RougeMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Rouge score. |

### `GoogleCloudAiplatformV1RougeResults` fields

| Field | Type | Description |
|---|---|---|
| `rougeMetricValues` | `array<GoogleCloudAiplatformV1RougeMetricValue>` | Output only. Rouge metric values. |

### `GoogleCloudAiplatformV1RougeSpec` fields

| Field | Type | Description |
|---|---|---|
| `rougeType` | string | Optional. Supported rouge types are rougen\[1-9\], rougeL, and rougeLsum. |
| `splitSummaries` | boolean | Optional. Whether to split summaries while using rougeLsum. |
| `useStemmer` | boolean | Optional. Whether to use stemmer to compute rouge score. |

### `GoogleCloudAiplatformV1Rubric` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1RubricContent | Required. The actual testable criteria for the rubric. |
| `importance` | string enum | Optional. The relative importance of this rubric. Values: `IMPORTANCE_UNSPECIFIED`, `HIGH`, `MEDIUM`, `LOW`. |
| `rubricId` | string | Unique identifier for the rubric. This ID is used to refer to this rubric, e.g., in RubricVerdict. |
| `type` | string | Optional. A type designator for the rubric, which can inform how it's evaluated or interpreted by systems or users. It's recommended to use consistent, well-defined, upper snake_case strings. Examples: "SUMMARIZATION_QUALITY", "SAFETY_HARMFUL_CONTENT", "INSTRUCTION_ADHERENCE". |

### `GoogleCloudAiplatformV1RubricBasedInstructionFollowingInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1RubricBasedInstructionFollowingInstance | Required. Instance for RubricBasedInstructionFollowing metric. |
| `metricSpec` | GoogleCloudAiplatformV1RubricBasedInstructionFollowingSpec | Required. Spec for RubricBasedInstructionFollowing metric. |

### `GoogleCloudAiplatformV1RubricBasedInstructionFollowingInstance` fields

| Field | Type | Description |
|---|---|---|
| `jsonInstance` | string | Required. Instance specified as a json string. String key-value pairs are expected in the json_instance to render RubricBasedInstructionFollowing prompt templates. |

### `GoogleCloudAiplatformV1RubricBasedInstructionFollowingResult` fields

| Field | Type | Description |
|---|---|---|
| `rubricCritiqueResults` | `array<GoogleCloudAiplatformV1RubricCritiqueResult>` | Output only. List of per rubric critique results. |
| `score` | number (float) | Output only. Overall score for the instruction following. |

### `GoogleCloudAiplatformV1RubricContent` fields

| Field | Type | Description |
|---|---|---|
| `property` | GoogleCloudAiplatformV1RubricContentProperty | Evaluation criteria based on a specific property. |

### `GoogleCloudAiplatformV1RubricContentProperty` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the property being evaluated. Example: "The model's response is grammatically correct." |

### `GoogleCloudAiplatformV1RubricCritiqueResult` fields

| Field | Type | Description |
|---|---|---|
| `rubric` | string | Output only. Rubric to be evaluated. |
| `verdict` | boolean | Output only. Verdict for the rubric - true if the rubric is met, false otherwise. |

### `GoogleCloudAiplatformV1RubricGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelConfig` | GoogleCloudAiplatformV1AutoraterConfig | Configuration for the model used in rubric generation. Configs including sampling count and base model can be specified here. Flipping is not supported for rubric generation. |
| `promptTemplate` | string | Template for the prompt used to generate rubrics. The details should be updated based on the most-recent recipe requirements. |
| `rubricContentType` | string enum | The type of rubric content to be generated. Values: `RUBRIC_CONTENT_TYPE_UNSPECIFIED`, `PROPERTY`, `NL_QUESTION_ANSWER`, `PYTHON_CODE_ASSERTION`. |
| `rubricTypeOntology` | `array<string>` | Optional. An optional, pre-defined list of allowed types for generated rubrics. If this field is provided, it implies `include_rubric_type` should be true, and the generated rubric types should be chosen from this ontology. |

### `GoogleCloudAiplatformV1RubricGroup` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Human-readable name for the group. This should be unique within a given context if used for display or selection. Example: "Instruction Following V1", "Content Quality - Summarization Task". |
| `groupId` | string | Unique identifier for the group. |
| `rubrics` | `array<GoogleCloudAiplatformV1Rubric>` | Rubrics that are part of this group. |

### `GoogleCloudAiplatformV1RubricVerdict` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedRubric` | GoogleCloudAiplatformV1Rubric | Required. The full rubric definition that was evaluated. Storing this ensures the verdict is self-contained and understandable, especially if the original rubric definition changes or was dynamically generated. |
| `reasoning` | string | Optional. Human-readable reasoning or explanation for the verdict. This can include specific examples or details from the evaluated content that justify the given verdict. |
| `verdict` | boolean | Required. Outcome of the evaluation against the rubric, represented as a boolean. `true` indicates a "Pass", `false` indicates a "Fail". |

### `GoogleCloudAiplatformV1SafetyInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1SafetyInstance | Required. Safety instance. |
| `metricSpec` | GoogleCloudAiplatformV1SafetySpec | Required. Spec for safety metric. |

### `GoogleCloudAiplatformV1SafetyInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |

### `GoogleCloudAiplatformV1SafetyRating` fields

| Field | Type | Description |
|---|---|---|
| `blocked` | boolean | Output only. Indicates whether the content was blocked because of this rating. |
| `category` | string enum | Output only. The harm category of this rating. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY` (deprecated, see Notes), `HARM_CATEGORY_IMAGE_HATE`, `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT`, `HARM_CATEGORY_IMAGE_HARASSMENT`, `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_JAILBREAK`. |
| `overwrittenThreshold` | string enum | Output only. The overwritten threshold for the safety category of Gemini 2.0 image out. If minors are detected in the output image, the threshold of each safety category will be overwritten if user sets a lower threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |
| `probability` | string enum | Output only. The probability of harm for this category. Values: `HARM_PROBABILITY_UNSPECIFIED`, `NEGLIGIBLE`, `LOW`, `MEDIUM`, `HIGH`. |
| `probabilityScore` | number (float) | Output only. The probability score of harm for this category. |
| `severity` | string enum | Output only. The severity of harm for this category. Values: `HARM_SEVERITY_UNSPECIFIED`, `HARM_SEVERITY_NEGLIGIBLE`, `HARM_SEVERITY_LOW`, `HARM_SEVERITY_MEDIUM`, `HARM_SEVERITY_HIGH`. |
| `severityScore` | number (float) | Output only. The severity score of harm for this category. |

### `GoogleCloudAiplatformV1SafetyResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for safety score. |
| `explanation` | string | Output only. Explanation for safety score. |
| `score` | number (float) | Output only. Safety score. |

### `GoogleCloudAiplatformV1SafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Required. The harm category to be blocked. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY` (deprecated, see Notes), `HARM_CATEGORY_IMAGE_HATE`, `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT`, `HARM_CATEGORY_IMAGE_HARASSMENT`, `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_JAILBREAK`. |
| `method` | string enum | Optional. The method for blocking content. If not specified, the default behavior is to use the probability score. Values: `HARM_BLOCK_METHOD_UNSPECIFIED`, `SEVERITY`, `PROBABILITY`. |
| `threshold` | string enum | Required. The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GoogleCloudAiplatformV1SafetySpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1SampleConfig` fields

| Field | Type | Description |
|---|---|---|
| `followingBatchSamplePercentage` | integer (int32) | The percentage of data needed to be labeled in each following batch (except the first batch). |
| `initialBatchSamplePercentage` | integer (int32) | The percentage of data needed to be labeled in the first batch. |
| `sampleStrategy` | string enum | Field to choose sampling strategy. Sampling strategy will decide which data should be selected for human labeling in every batch. Values: `SAMPLE_STRATEGY_UNSPECIFIED`, `UNCERTAINTY`. |

### `GoogleCloudAiplatformV1SampledShapleyAttribution` fields

| Field | Type | Description |
|---|---|---|
| `pathCount` | integer (int32) | Required. The number of feature permutations to consider when approximating the Shapley values. Valid range of its value is \[1, 50\], inclusively. |

### `GoogleCloudAiplatformV1SamplingStrategy` fields

| Field | Type | Description |
|---|---|---|
| `randomSampleConfig` | GoogleCloudAiplatformV1SamplingStrategyRandomSampleConfig | Random sample config. Will support more sampling strategies later. |

### `GoogleCloudAiplatformV1SamplingStrategyRandomSampleConfig` fields

| Field | Type | Description |
|---|---|---|
| `sampleRate` | number (double) | Sample rate (0, 1\] |

### `GoogleCloudAiplatformV1SandboxEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `connectionInfo` | GoogleCloudAiplatformV1SandboxEnvironmentConnectionInfo | Output only. The connection information of the SandboxEnvironment. |
| `createTime` | string (google-datetime) | Output only. The timestamp when this SandboxEnvironment was created. |
| `displayName` | string | Required. The display name of the SandboxEnvironment. |
| `expireTime` | string (google-datetime) | Optional. Timestamp in UTC of when this SandboxEnvironment is considered expired. This is \*always\* provided on output, regardless of what `expiration` was sent on input. |
| `latestSandboxEnvironmentSnapshot` | string | Output only. The resource name of the latest snapshot taken for this SandboxEnvironment. |
| `name` | string | Identifier. The name of the SandboxEnvironment. |
| `owner` | string | Optional. Owner information for this sandbox environment. A Sandbox can only be restored from a snapshot that belongs to the same owner. If not set, sandbox will be created as the default owner. |
| `sandboxEnvironmentSnapshot` | string | Optional. The resource name of the SandboxEnvironmentSnapshot to use for creating this SandboxEnvironment. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` |
| `sandboxEnvironmentTemplate` | string | Optional. The name of the SandboxEnvironmentTemplate specified in the parent Agent Engine resource that this SandboxEnvironment is created from. |
| `spec` | GoogleCloudAiplatformV1SandboxEnvironmentSpec | Optional. The configuration of the SandboxEnvironment. |
| `state` | string enum | Output only. The runtime state of the SandboxEnvironment. Values: `STATE_UNSPECIFIED`, `STATE_PROVISIONING`, `STATE_RUNNING`, `STATE_DEPROVISIONING`, `STATE_TERMINATED`, `STATE_DELETED`, `STATE_PAUSED`, `STATE_PAUSING`, `STATE_RESUMING`, `STATE_STOPPING`. |
| `ttl` | string (google-duration) | Optional. Input only. The TTL for the sandbox environment. The expiration time is computed: now + TTL. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when this SandboxEnvironment was most recently updated. |

### `GoogleCloudAiplatformV1SandboxEnvironmentConnectionInfo` fields

| Field | Type | Description |
|---|---|---|
| `loadBalancerHostname` | string | Output only. The hostname of the load balancer. |
| `loadBalancerIp` | string | Output only. The IP address of the load balancer. |
| `routingToken` | string | Output only. The routing token for the SandboxEnvironment. |
| `sandboxInternalIp` | string | Output only. The internal IP address of the SandboxEnvironment. |
| `serviceAttachment` | string | Output only. The name of the PSC-E service attachment created for private ingress to this SandboxEnvironment. Only populated when the template enables private ingress (see SandboxEnvironmentTemplate.ingress_control_config). VPC-SC customers use this to create a PSC endpoint in their VPC. |

### `GoogleCloudAiplatformV1SandboxEnvironmentSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The timestamp when this SandboxEnvironmentSnapshot was created. |
| `displayName` | string | Required. The display name of the SandboxEnvironmentSnapshot. |
| `expireTime` | string (google-datetime) | Optional. Timestamp in UTC of when this SandboxEnvironmentSnapshot is considered expired. This is \*always\* provided on output, regardless of what `expiration` was sent on input. |
| `name` | string | Identifier. The resource name of the SandboxEnvironmentSnapshot. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` |
| `owner` | string | Optional. Owner information for this sandbox snapshot. Different owners will have isolations on snapshot storage and identity. If not set, snapshot will be created as the default owner. |
| `parentSnapshot` | string | Output only. The resource name of the parent SandboxEnvironmentSnapshot. Empty if this is a root Snapshot (the first snapshot from a newly created sandbox). Can be used to reconstruct the whole ancestry tree of snapshots. |
| `postSnapshotAction` | string enum | Optional. Input only. Action to take on the source SandboxEnvironment after the snapshot is taken. This field is only used in CreateSandboxEnvironmentSnapshotRequest and it is not stored in the resource. Values: `POST_SNAPSHOT_ACTION_UNSPECIFIED`, `RUNNING`, `PAUSE`. |
| `sizeBytes` | string (int64) | Optional. Output only. Size of the snapshot data in bytes. |
| `sourceSandboxEnvironment` | string | Required. The resource name of the source SandboxEnvironment this snapshot was taken from. |
| `ttl` | string (google-duration) | Optional. Input only. The TTL for the sandbox environment snapshot. The expiration time is computed: now + TTL. |
| `updateTime` | string (google-datetime) | Output only. The timestamp when this SandboxEnvironment was most recently updated. |

### `GoogleCloudAiplatformV1SandboxEnvironmentSpec` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionEnvironment` | GoogleCloudAiplatformV1SandboxEnvironmentSpecCodeExecutionEnvironment | Optional. The code execution environment. |
| `shellEnvironment` | GoogleCloudAiplatformV1SandboxEnvironmentSpecShellEnvironment | Optional. The shell environment for executing shell commands and scripts. |

### `GoogleCloudAiplatformV1SandboxEnvironmentSpecCodeExecutionEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `codeLanguage` | string enum | The coding language supported in this environment. Values: `LANGUAGE_UNSPECIFIED`, `LANGUAGE_PYTHON`, `LANGUAGE_JAVASCRIPT`. |
| `machineConfig` | string enum | The machine config of the code execution environment. Values: `MACHINE_CONFIG_UNSPECIFIED`, `MACHINE_CONFIG_VCPU4_RAM4GIB`. |

## Notes

- Generated from the Discovery document(s) v1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudAiplatformV1QueryDeployedModelsResponse` ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1QueryDeployedModelsResponse.deployedModels` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1QueryDeployedModelsResponse.deployedModels` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED Use deployed_model_refs instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `deployedModelRefs` (`deployed_model_refs` in the description).
- Deprecated: `GoogleCloudAiplatformV1RagManagedDbConfig.basic` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `mode` instead to set the tier under Spanner."
- Deprecated: `GoogleCloudAiplatformV1RagManagedDbConfig.scaled` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `mode` instead to set the tier under Spanner."
- Deprecated: `GoogleCloudAiplatformV1RagManagedDbConfig.unprovisioned` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `mode` instead to set the tier under Spanner."
- Deprecated: `GoogleCloudAiplatformV1Retrieval.disableAttribution` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "This option is no longer supported."
- Deprecated: `GoogleCloudAiplatformV1RetrieveContextsRequestVertexRagStore.vectorDistanceThreshold` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
