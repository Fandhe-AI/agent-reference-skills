---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 22/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1RagRetrievalConfig`

- Specifies the context retrieval config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigFilter`

- Config for filters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigHybridSearch`

- Config for Hybrid Search.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigRanking`

- Config for ranking and reranking.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigRankingLlmRanker`

- Config for LlmRanker.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigRankingRankService`

- Config for Rank Service.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfig`

- Config for the Vector DB to use for RAG.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigPinecone`

- The config for the Pinecone.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDb`

- The config for the default RAG-managed Vector DB.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDbANN`

- Config for ANN search. RagManagedDb uses a tree-based structure to partition data and facilitate faster searches. As a tradeoff, it requires longer indexing time and manual triggering of index rebuild via the ImportRagFiles and UpdateRagCorpus API.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDbKNN`

- Config for KNN search.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedVertexVectorSearch`

- The config for the RAG-managed Vertex Vector Search 2.0.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigVertexFeatureStore`

- The config for the Vertex Feature Store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigVertexVectorSearch`

- The config for the Vertex Vector Search.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigWeaviate`

- The config for the Weaviate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RawOutput`

- Raw output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RawPredictRequest`

- Request message for PredictionService.RawPredict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RayClusterAutoscalingSpec`

- Ray cluster level autoscaling configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RayLogsSpec`

- Configuration for the Ray OSS Logs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RayMetricSpec`

- Configuration for the Ray metrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RaySpec`

- Configuration information for the Ray cluster. For experimental launch, Ray cluster creation and Persistent cluster creation are 1:1 mapping: We will provision all the nodes within the Persistent cluster as Ray nodes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesRequest`

- Request message for FeaturestoreOnlineServingService.ReadFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponse`

- Response message for FeaturestoreOnlineServingService.ReadFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseEntityView`

- Entity view with Feature values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseEntityViewData`

- Container to hold value(s), successive in time, for one Feature from the request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseFeatureDescriptor`

- Metadata for requested Features.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseHeader`

- Response header with metadata for the requested ReadFeatureValuesRequest.entity_type and Features.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadIndexDatapointsRequest`

- The request message for MatchService.ReadIndexDatapoints.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadIndexDatapointsResponse`

- The response message for MatchService.ReadIndexDatapoints.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadMcpAppResourceRequest`

- Request for TaskService.ReadMcpAppResource. The bounds in the field comments are the server's. Clients should check the same bounds before they send a request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadMcpAppResourceResponse`

- Response for TaskService.ReadMcpAppResource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadMcpAppResourceResponseHostPolicy`

- What the host lets the app's view do.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadTensorboardBlobDataResponse`

- Response message for TensorboardService.ReadTensorboardBlobData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadTensorboardSizeResponse`

- Response message for TensorboardService.ReadTensorboardSize.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadTensorboardTimeSeriesDataResponse`

- Response message for TensorboardService.ReadTensorboardTimeSeriesData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponse`

- Response message for TensorboardService.ReadTensorboardUsage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponsePerMonthUsageData`

- Per month usage data
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponsePerUserUsageData`

- Per user usage data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngine`

- ReasoningEngine provides a customizable runtime for models to determine which actions to take and in which order.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpec`

- Configuration for how Agent Engine sub-resources should manage context.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfig`

- Specification for a Memory Bank.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigGenerationConfig`

- Configuration for how to generate memories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigSimilaritySearchConfig`

- Configuration for how to perform similarity search on memories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigTtlConfig`

- Configuration for automatically setting the TTL ("time-to-live") of the memories in the Memory Bank.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigTtlConfigGranularTtlConfig`

- Configuration for TTL of the memories in the Memory Bank based on the action that created or updated the memory.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineRevisionGarbageCollectionStrategy`

- Configures garbage collection of Runtime Revisions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineRevisionGarbageCollectionStrategyKeepNLatest`

- Keeps only the latest N Runtime Revisions active.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineRuntimeRevision`

- ReasoningEngineRuntimeRevision is a specific version of the runtime related part of ReasoningEngine. Contains only the fields that are revision specific.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpec`

- ReasoningEngine configurations
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecBuildSpec`

- Specification for building container image.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecContainerSpec`

- Specification for deploying from a container image.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpec`

- The specification of a Reasoning Engine deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfig`

- Agent Gateway configuration for a Reasoning Engine deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigAgentToAnywhereConfig`

- Configuration for traffic originating from a Reasoning Engine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigClientToAgentConfig`

- Configuration for traffic targeting a Reasoning Engine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecPackageSpec`

- User-provided package specification, containing pickled object and package requirements.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpec`

- Specification for deploying from source code.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecAgentConfigSource`

- Specification for the deploying from agent config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecAgentConfigSourceAdkConfig`

- Configuration for the Agent Development Kit (ADK).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecDeveloperConnectConfig`

- Specifies the configuration for fetching source code from a Git repository that is managed by Developer Connect. This includes the repository, revision, and directory to use.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecDeveloperConnectSource`

- Specifies source code to be fetched from a Git repository managed through the Developer Connect service.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecGitSource`

- Specifies source code to be fetched from a public Git repository.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecImageSpec`

- The image spec for building an image (within a single build step), based on the config file (i.e. Dockerfile) in the source directory.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecInlineSource`

- Specifies source code provided as a byte stream.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecPythonSpec`

- Specification for running a Python application from source.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfig`

- Traffic distribution configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitAlwaysLatest`

- Traffic distribution configuration, where all traffic is sent to the latest Runtime Revision.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitManual`

- Manual traffic distribution configuration, where the user specifies the Runtime Revision IDs and the percentage of traffic to send to each.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitManualTarget`

- A single target for the traffic split, specifying a Runtime Revision and the percentage of traffic to send to it.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RebaseTunedModelRequest`

- Request message for GenAiTuningService.RebaseTunedModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RebootPersistentResourceOperationMetadata`

- Details of operations that perform reboot PersistentResource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RebootPersistentResourceRequest`

- Request message for PersistentResourceService.RebootPersistentResource.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RecommendSpecRequest`

- Request message for ModelService.RecommendSpec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RecommendSpecResponse`

- Response message for ModelService.RecommendSpec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RecommendSpecResponseMachineAndModelContainerSpec`

- A machine and model container spec.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RecommendSpecResponseRecommendation`

- Recommendation of one deployment option for the given custom weights model in one region. Contains the machine and container spec, and user accelerator quota state.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RecurringSchedule`

- Defines a recurring schedule logic for repeated task executions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RegionalEnableModelResponse`

- Per-sub region responses (if the publisher model delegated enablement to various sub-regions).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorer`

- ReinforcementTuningAutoraterScorer is used to score parsed responses for classification based autorater use cases. For example, for math problems, users can use classification based autorater to calculate rewards based on the autorater parsed response against a reference answer.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorerExactMatchScorer`

- Scores autorater responses by using exact string match reward scorer.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorerParsedResponseConversionScorer`

- Scores responses by directly converting the parsed autorater response to a float reward. Note: Reward is clipped to be within `[-1, 1]`, i.e., `reward = max(min(reward, 1.0), -1.0)`.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ReinforcementTuningCloudRunRewardScorer`

- ReinforcementTuningCloudRunRewardScorer allows users to implement a reward function through GCP Cloud Run. Comparing with ReinforcementTuningCodeExecutionRewardScorer that runs in a Sandbox and has no internet access, Cloud Run reward scorer is fully controlled by users. The Cloud Run service should implement the following HTTP API: HTTP method: `POST` HTTP request body: { "example": ReinforcementTuningExample, "response": Content, "metadata": { "step": int "tuning_job_id": int64 } } \* `example` is a ReinforcementTuningExample in ProtoJSON format, (i.e., the format is the same as as one line in the training/validation dataset except that the keys must be in camel case). System instructions (i.e., `example.get("systemInstruction")`) and references (i.e., `example.get("references")`) are also included in the `example` provided that they are set in the training/validation dataset. \* `response` is a Content in ProtoJSON format (i.e., keys must be in camel case), which is the same as the Online Prediction response for Gemini models. HTTP response body: { "reward": float, "user_requested_aux_info": str // Optional } where the field "user_requested_aux_info" is any (optional) string provided by users for assisting debugging. It's in snake case. This field is mostly useful when calling the GenAiTuningService.ValidateReinforcementTuningReward API, where the proto field (not Cloud Run HTTP response body) userRequestedAuxInfo will be populated if the Cloud Run reward function sets this field in the HTTP response. The following are examples for the HTTP request and response body. Example HTTP request body: { "example": { "contents": \[ { "role": "user", "parts": \[ { "text": "What is the capital of France?" } \] } \], "references": { "answer": "Paris" } }, "response": { "parts": \[ { "text": "London" } \] }, "metadata": { "step": 1, "tuning_job_id": 123456789 } } Example HTTP response body: { "reward": -1.0 } Note: Reward output by Cloud Run reward function is clipped to be within `[-1, 1]`, i.e., `reward = max(min(reward, 1.0), -1.0)`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningCodeExecutionRewardScorer`

- ReinforcementTuningCodeExecutionRewardScorer allows users to implement a function to evaluate rewards for the sample response. The function signature is as follows: def evaluate(example: dict\[str, Any\], response: dict\[str, Any\]) -> float: ... `example` is a ReinforcementTuningExample in ProtoJSON format, (i.e., the format is the same as as one line in the training/validation dataset except that the keys must be in camel case). System instructions (i.e., `example.get("systemInstruction")`) and references (i.e., `example.get("references")`) are also included in the `example` provided that they are set in the training/validation dataset. `response` is a Content in ProtoJSON format (i.e., keys must be in camel case), which is the same as the Online Prediction response for Gemini models. Note: Reward output by the `evaluate` function is clipped to be within `[-1, 1]`, i.e., `reward = max(min(reward, 1.0), -1.0)`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningExample`

- User-facing format for Gemini Reinforcement Tuning examples on Vertex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningHyperParameters`

- Hyperparameters for Reinforcement Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningParseResponseConfig`

- Defines how to parse sample response config for reinforcement tuning. The parsed response (i.e., substring) will be passed to the reward functions. For example, the input prompt might be: > "Perform step-by-step thoughts first to problem A, finally output answer in the <ans> </ans> block." The sample response from the model under tuning might look like: > "<ans>Yes</ans>" Here, users can define the following parse config: { "parseType": "REGEX_EXTRACT", "regexExtractExpression": ".\*(.\*?)" } The resulting parsed response would be `"Yes"` and will be passed to the reward functions for evaluating rewards.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningRewardInfo`

- The reward info for a reward function.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningSpec`

- Tuning spec for Reinforcement Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorer`

- ReinforcementTuningStringMatchRewardScorer is used to score parsed responses for string matching use cases. For example, for math problems, users can use string match scorer to check if the correct exact answer is generated. Note: Reward returned by the string match reward function is clipped to be within `[-1, 1]` if wrongAnswerReward or correctAnswerReward are beyond the range, i.e., `reward = max(min(reward, 1.0), -1.0)`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorerJsonMatchExpression`

- JsonMatchExpression supports converting the parsed responses to JSON format, finding the value in the JSON response that matches the key_name in the first level, and performing StringMatchExpression operation on the matched JSON value.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorerStringMatchExpression`

- Evaluates parsed response using match type against the expression. Returns `true` if `MatchOperation(target, expression)` evaluates to `true`, and `false` otherwise.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReinforcementTuningUserDatasetExamples`

- Sample reinforcement tuning user data in the training dataset. The contents are truncated for better UI showing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReleaseEnvironmentControlRequest`

- Request for TaskService.ReleaseEnvironmentControl.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RemoveContextChildrenRequest`

- Request message for MetadataService.DeleteContextChildrenRequest.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RemoveContextChildrenResponse`

- Response message for MetadataService.RemoveContextChildren.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RemoveDatapointsRequest`

- Request message for IndexService.RemoveDatapoints
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RemoveDatapointsResponse`

- Response message for IndexService.RemoveDatapoints
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RemoveExamplesRequest`

- Request message for ExampleStoreService.RemoveExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RemoveExamplesResponse`

- Response message for ExampleStoreService.RemoveExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactRequest`

- Request for ArtifactService.RemoveWorkspaceArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactResponse`

- Response for ArtifactService.RemoveWorkspaceArtifact.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ReplicatedVoiceConfig`

- The configuration for the replicated voice to use.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReportExecutionEventRequest`

- Request message for NotebookInternalService.ReportExecutionEvent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReportExecutionEventResponse`

- Response message for NotebookInternalService.ReportExecutionEvent.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ReportRuntimeEventRequest`

- Request message for NotebookInternalService.ReportRuntimeEvent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReportRuntimeEventResponse`

- Response message for NotebookInternalService.ReportRuntimeEvent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ReservationAffinity`

- A ReservationAffinity can be used to configure a Vertex AI resource (e.g., a DeployedModel) to draw its Compute Engine resources from a Shared Reservation, or exclusively from on-demand capacity.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResourcePool`

- Represents the spec of a group of resources of the same type, for example machine type, disk, and accelerators, in a PersistentResource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResourcePoolAutoscalingSpec`

- The min/max number of replicas allowed if enabling autoscaling
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResourceRef`

- A specific resource boundary restricting an agent's access to designated entities.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResourceRuntime`

- Persistent Cluster runtime information as output
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResourceRuntimeSpec`

- Configuration for the runtime on a PersistentResource instance, including but not limited to: \* Service accounts used to run the workloads. \* Whether to make it a dedicated Ray Cluster.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResourcesConsumed`

- Statistics information about resource consumption.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResponseFormat`

- Configuration for the model to configure output formatting and delivery.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RestoreDatasetVersionOperationMetadata`

- Runtime operation information for DatasetService.RestoreDatasetVersion.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResumeModelDeploymentMonitoringJobRequest`

- Request message for JobService.ResumeModelDeploymentMonitoringJob.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ResumeSandboxEnvironmentRequest`

- Request message for SandboxEnvironmentService.ResumeSandboxEnvironment.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ResumeScheduleRequest`

- Request message for ScheduleService.ResumeSchedule.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ResumeTaskRequest`

- Request for TaskService.ResumeTask.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Retrieval`

- Defines a retrieval tool that model can call to access external knowledge.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrievalConfig`

- Retrieval config.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrievalMetadata`

- Metadata related to the retrieval grounding source. This is part of the `GroundingMetadata` returned when grounding is enabled.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveContextsRequest`

- Request message for VertexRagService.RetrieveContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStore`

- The data source for Vertex RagStore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStoreRagResource`

- The definition of the Rag resource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveContextsResponse`

- Response message for VertexRagService.RetrieveContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveExpressProjectResponse`

- Response message for ExpressModeService.RetrieveExpressProject.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest`

- Request message for MemoryBankService.RetrieveMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesRequestSimilaritySearchParams`

- Parameters for semantic similarity search based retrieval.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesRequestSimpleRetrievalParams`

- Parameters for simple (non-similarity search) retrieval.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesResponse`

- Response message for MemoryBankService.RetrieveMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseRetrievedMemory`

- A retrieved memory.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponse`

- Response message for MemoryBankAdminService.RetrieveMemoryBankScopes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveProfilesRequest`

- Request message for MemoryBankService.RetrieveProfiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveProfilesResponse`

- Response message for MemoryBankService.RetrieveProfiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveSkillsResponse`

- Response message for SkillRegistryService.RetrieveSkills.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RetrieveSkillsResponseRetrievedSkill`

- A retrieved skill.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RollbackMemoryRequest`

- Request message for MemoryBankService.RollbackMemory.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RolloutOptions`

- Configuration for rolling deployments.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RougeInput`

- Input for rouge metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RougeInstance`

- Spec for rouge instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RougeMetricValue`

- Rouge metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RougeResults`

- Results for rouge metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RougeSpec`

- Spec for rouge score metric - calculates the recall of n-grams in prediction as compared to reference - returns a score ranging between 0 and 1.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Rubric`

- Message representing a single testable criterion for evaluation. One input prompt could have multiple rubrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingInput`

- Instance and metric spec for RubricBasedInstructionFollowing metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingInstance`

- Instance for RubricBasedInstructionFollowing metric - one instance corresponds to one row in an evaluation dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingResult`

- Result for RubricBasedInstructionFollowing metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingSpec`

- Spec for RubricBasedInstructionFollowing metric - returns rubrics and verdicts corresponding to rubrics along with overall score.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1RubricContent`

- Content of the rubric, defining the testable criteria.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricContentProperty`

- Defines criteria based on a specific property.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricCritiqueResult`

- Rubric critique result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricGenerationSpec`

- Specification for how rubrics should be generated.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricGroup`

- A group of rubrics, used for grouping rubrics based on a metric or a version.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RubricVerdict`

- Represents the verdict of an evaluation against a single rubric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RuntimeArtifact`

- The definition of a runtime artifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RuntimeConfig`

- Runtime configuration to run the extension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RuntimeConfigCodeInterpreterRuntimeConfig`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1RuntimeConfigVertexAISearchRuntimeConfig`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SafetyInput`

- Input for safety metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SafetyInstance`

- Spec for safety instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SafetyRating`

- A safety rating for a piece of content. The safety rating contains the harm category and the harm probability level.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SafetyResult`

- Spec for safety result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SafetySetting`

- A safety setting that affects the safety-blocking behavior. A SafetySetting consists of a harm category and a threshold for that category.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SafetySpec`

- Spec for safety metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SampleConfig`

- Active learning data sampling config. For every active learning labeling iteration, it will select a batch of data based on the sampling strategy.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SampledShapleyAttribution`

- An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SamplingStrategy`

- Sampling Strategy for logging, can be for both training and prediction dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1SamplingStrategyRandomSampleConfig`

- Requests are randomly selected.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1RagRetrievalConfig`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "filter": "GoogleCloudAiplatformV1beta1RagRetrievalConfigFilter",
  "hybridSearch": "GoogleCloudAiplatformV1beta1RagRetrievalConfigHybridSearch",
  "ranking": "GoogleCloudAiplatformV1beta1RagRetrievalConfigRanking",
  "topK": "integer (int32)"
}
```

### Example `GoogleCloudAiplatformV1beta1RagRetrievalConfig` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "filter": {},
  "hybridSearch": {},
  "ranking": {},
  "topK": 0
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1RagRetrievalConfig` fields

| Field | Type | Description |
|---|---|---|
| `filter` | GoogleCloudAiplatformV1beta1RagRetrievalConfigFilter | Optional. Config for filters. |
| `hybridSearch` | GoogleCloudAiplatformV1beta1RagRetrievalConfigHybridSearch | Optional. Config for Hybrid Search. |
| `ranking` | GoogleCloudAiplatformV1beta1RagRetrievalConfigRanking | Optional. Config for ranking and reranking. |
| `topK` | integer (int32) | Optional. The number of contexts to retrieve. |

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigFilter` fields

| Field | Type | Description |
|---|---|---|
| `metadataFilter` | string | Optional. String for metadata filtering. |
| `vectorDistanceThreshold` | number (double) | Optional. Only returns contexts with vector distance smaller than the threshold. |
| `vectorSimilarityThreshold` | number (double) | Optional. Only returns contexts with vector similarity larger than the threshold. |

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigHybridSearch` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | Optional. Alpha value controls the weight between dense and sparse vector search results. The range is \[0, 1\], while 0 means sparse vector search only and 1 means dense vector search only. The default value is 0.5 which balances sparse and dense vector search equally. |

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigRanking` fields

| Field | Type | Description |
|---|---|---|
| `llmRanker` | GoogleCloudAiplatformV1beta1RagRetrievalConfigRankingLlmRanker | Optional. Config for LlmRanker. |
| `rankService` | GoogleCloudAiplatformV1beta1RagRetrievalConfigRankingRankService | Optional. Config for Rank Service. |

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigRankingLlmRanker` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Optional. The model name used for ranking. See Supported models (https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models). |

### `GoogleCloudAiplatformV1beta1RagRetrievalConfigRankingRankService` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Optional. The model name of the rank service. Format: `semantic-ranker-512@latest` |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiAuth` | GoogleCloudAiplatformV1beta1ApiAuth | Authentication config for the chosen Vector DB. |
| `pinecone` | GoogleCloudAiplatformV1beta1RagVectorDbConfigPinecone | The config for the Pinecone. |
| `ragEmbeddingModelConfig` | GoogleCloudAiplatformV1beta1RagEmbeddingModelConfig | Optional. Immutable. The embedding model config of the Vector DB. |
| `ragManagedDb` | GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDb | The config for the RAG-managed Vector DB. |
| `ragManagedVertexVectorSearch` | GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedVertexVectorSearch | The config for the RAG-managed Vertex Vector Search 2.0. |
| `vertexFeatureStore` | GoogleCloudAiplatformV1beta1RagVectorDbConfigVertexFeatureStore | The config for the Vertex Feature Store. |
| `vertexVectorSearch` | GoogleCloudAiplatformV1beta1RagVectorDbConfigVertexVectorSearch | The config for the Vertex Vector Search. |
| `weaviate` | GoogleCloudAiplatformV1beta1RagVectorDbConfigWeaviate | The config for the Weaviate. |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigPinecone` fields

| Field | Type | Description |
|---|---|---|
| `indexName` | string | Pinecone index name. This value cannot be changed after it's set. |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDb` fields

| Field | Type | Description |
|---|---|---|
| `ann` | GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDbANN | Performs an ANN search on RagCorpus. Use this if you have a lot of files (> 10K) in your RagCorpus and want to reduce the search latency. |
| `knn` | GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDbKNN | Performs a KNN search on RagCorpus. Default choice if not specified. |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedDbANN` fields

| Field | Type | Description |
|---|---|---|
| `leafCount` | integer (int32) | Number of leaf nodes in the tree-based structure. Each leaf node contains groups of closely related vectors along with their corresponding centroid. Recommended value is 10 \* sqrt(num of RagFiles in your RagCorpus). Default value is 500. |
| `treeDepth` | integer (int32) | The depth of the tree-based structure. Only depth values of 2 and 3 are supported. Recommended value is 2 if you have if you have O(10K) files in the RagCorpus and set this to 3 if more than that. Default value is 2. |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigRagManagedVertexVectorSearch` fields

| Field | Type | Description |
|---|---|---|
| `collectionName` | string | Output only. The resource name of the Vector Search 2.0 Collection that RAG Created for the corpus. Only populated after the corpus is successfully created. Format: `projects/{project}/locations/{location}/collections/{collection_id}` |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigVertexFeatureStore` fields

| Field | Type | Description |
|---|---|---|
| `featureViewResourceName` | string | The resource name of the FeatureView. Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigVertexVectorSearch` fields

| Field | Type | Description |
|---|---|---|
| `index` | string | The resource name of the Index. Format: `projects/{project}/locations/{location}/indexes/{index}` |
| `indexEndpoint` | string | The resource name of the Index Endpoint. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

### `GoogleCloudAiplatformV1beta1RagVectorDbConfigWeaviate` fields

| Field | Type | Description |
|---|---|---|
| `collectionName` | string | The corresponding collection this corpus maps to. This value cannot be changed after it's set. |
| `httpEndpoint` | string | Weaviate DB instance HTTP endpoint. e.g. 34.56.78.90:8080 Vertex RAG only supports HTTP connection to Weaviate. This value cannot be changed after it's set. |

### `GoogleCloudAiplatformV1beta1RawOutput` fields

| Field | Type | Description |
|---|---|---|
| `rawOutput` | `array<string>` | Output only. Raw output string. |

### `GoogleCloudAiplatformV1beta1RawPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApiHttpBody | The prediction input. Supports HTTP headers and arbitrary data payload. A DeployedModel may have an upper limit on the number of instances it supports per request. When this limit it is exceeded for an AutoML model, the RawPredict method returns an error. When this limit is exceeded for a custom-trained model, the behavior varies depending on the model. You can specify the schema for each instance in the predict_schemata.instance_schema_uri field when you create a Model. This schema applies when you deploy the `Model` as a `DeployedModel` to an Endpoint and use the `RawPredict` method. |

### `GoogleCloudAiplatformV1beta1RayClusterAutoscalingSpec` fields

| Field | Type | Description |
|---|---|---|
| `idleTimeoutMinutes` | string (int64) | Optional. The number of minutes that need to pass before an idle worker node is removed by the autoscaler. Default is 5 mins. |
| `upscalingSpeed` | string (int64) | Optional. The number of nodes allowed to be pending as a multiple of the current number of nodes. OSS Ray reference (https://docs.ray.io/en/latest/cluster/vms/user-guides/configuring-autoscaling.html#upscaling-and-downscaling-speed) |

### `GoogleCloudAiplatformV1beta1RayLogsSpec` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Flag to disable the export of Ray OSS logs to Cloud Logging. |

### `GoogleCloudAiplatformV1beta1RayMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Flag to disable the Ray metrics collection. |
| `enableUsageStatsCollection` | boolean | Optional. Flag to enable the Ray usage stats collection by Anyscale. https://docs.ray.io/en/latest/cluster/usage-stats.html#usage-stats-collection Disable by default. |

### `GoogleCloudAiplatformV1beta1RaySpec` fields

| Field | Type | Description |
|---|---|---|
| `headNodeResourcePoolId` | string | Optional. This will be used to indicate which resource pool will serve as the Ray head node(the first node within that pool). Will use the machine from the first workerpool as the head node by default if this field isn't set. |
| `imageUri` | string | Optional. Default image for user to choose a preferred ML framework (for example, TensorFlow or Pytorch) by choosing from Vertex prebuilt images (https://cloud.google.com/vertex-ai/docs/training/pre-built-containers). Either this or the resource_pool_images is required. Use this field if you need all the resource pools to have the same Ray image. Otherwise, use the {@code resource_pool_images} field. |
| `nfsMounts` | `array<GoogleCloudAiplatformV1beta1NfsMount>` | Optional. Use if you want to mount to any NFS storages. |
| `rayClusterAutoscalingSpec` | GoogleCloudAiplatformV1beta1RayClusterAutoscalingSpec | Optional. Optional Ray autoscaling configurations. |
| `rayLogsSpec` | GoogleCloudAiplatformV1beta1RayLogsSpec | Optional. OSS Ray logging configurations. |
| `rayMetricSpec` | GoogleCloudAiplatformV1beta1RayMetricSpec | Optional. Ray metrics configurations. |
| `resourcePoolImages` | `map<string, string>` | Optional. Required if image_uri isn't set. A map of resource_pool_id to prebuild Ray image if user need to use different images for different head/worker pools. This map needs to cover all the resource pool ids. Example: { "ray_head_node_pool": "head image" "ray_worker_node_pool1": "worker image" "ray_worker_node_pool2": "another worker image" } |

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `entityId` | string | Required. ID for a specific entity. For example, for a machine learning model predicting user clicks on a website, an entity ID could be `user_123`. |
| `featureSelector` | GoogleCloudAiplatformV1beta1FeatureSelector | Required. Selector choosing Features of the target EntityType. |

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `entityView` | GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseEntityView | Entity view with Feature values. This may be the entity in the Featurestore if values for all Features were requested, or a projection of the entity in the Featurestore if values for only some Features were requested. |
| `header` | GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseHeader | Response header. |

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseEntityView` fields

| Field | Type | Description |
|---|---|---|
| `data` | `array<GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseEntityViewData>` | Each piece of data holds the k requested values for one requested Feature. If no values for the requested Feature exist, the corresponding cell will be empty. This has the same size and is in the same order as the features from the header ReadFeatureValuesResponse.header. |
| `entityId` | string | ID of the requested entity. |

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseEntityViewData` fields

| Field | Type | Description |
|---|---|---|
| `value` | GoogleCloudAiplatformV1beta1FeatureValue | Feature value if a single value is requested. |
| `values` | GoogleCloudAiplatformV1beta1FeatureValueList | Feature values list if values, successive in time, are requested. If the requested number of values is greater than the number of existing Feature values, nonexistent values are omitted instead of being returned as empty. |

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseFeatureDescriptor` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Feature ID. |

### `GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseHeader` fields

| Field | Type | Description |
|---|---|---|
| `entityType` | string | The resource name of the EntityType from the ReadFeatureValuesRequest. Value format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`. |
| `featureDescriptors` | `array<GoogleCloudAiplatformV1beta1ReadFeatureValuesResponseFeatureDescriptor>` | List of Feature metadata corresponding to each piece of ReadFeatureValuesResponse.EntityView.data. |

### `GoogleCloudAiplatformV1beta1ReadIndexDatapointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | The ID of the DeployedIndex that will serve the request. |
| `ids` | `array<string>` | IDs of the datapoints to be searched for. |

### `GoogleCloudAiplatformV1beta1ReadIndexDatapointsResponse` fields

| Field | Type | Description |
|---|---|---|
| `datapoints` | `array<GoogleCloudAiplatformV1beta1IndexDatapoint>` | The result list of datapoints. |

### `GoogleCloudAiplatformV1beta1ReadMcpAppResourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `callId` | string | Required. The id of the tool call that launched the MCP App, as the app's launch record `.mcp_apps/calls/{call_id}.json` in the task workspace names it: exactly 32 lowercase hexadecimal characters. Identifies the launch for rate limiting and audit logging. |
| `mcpServer` | string | Required. The MCP server of the app: an Agent Registry `projects/{project}/locations/{location}/mcpServers/{mcp_server}` resource name, as the app's launch record names it. Treated as an untrusted selector: the server admits it only when it names an MCP server registered for the agent and in the task's tool scope. Raw URLs are rejected. 1 to 512 bytes long, with no whitespace or control characters and no `://`. |
| `uri` | string | Required. The `ui://` URI to read, 6 to 2048 bytes long. Verified against the MCP server's live `tools/list` `_meta.ui.resourceUri` (`_meta["ui/resourceUri"]`) declarations. |

### `GoogleCloudAiplatformV1beta1ReadMcpAppResourceResponse` fields

| Field | Type | Description |
|---|---|---|
| `hostPolicy` | GoogleCloudAiplatformV1beta1ReadMcpAppResourceResponseHostPolicy | The policy the host applies to the view. When unset, the host treats it as `{tool_calls_allowed: false}`. |
| `resultJson` | string | The MCP JSON-RPC `result` object of `resources/read` (`ReadResourceResult`, which has a `contents` array) as the text of a JSON object. Always set on success. |

### `GoogleCloudAiplatformV1beta1ReadMcpAppResourceResponseHostPolicy` fields

| Field | Type | Description |
|---|---|---|
| `toolCallsAllowed` | boolean | Whether the view may call tools through `CallMcpTool`. When false, the host treats the view as read-only and does not forward its tool calls. |

### `GoogleCloudAiplatformV1beta1ReadTensorboardBlobDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `blobs` | `array<GoogleCloudAiplatformV1beta1TensorboardBlob>` | Blob messages containing blob bytes. |

### `GoogleCloudAiplatformV1beta1ReadTensorboardSizeResponse` fields

| Field | Type | Description |
|---|---|---|
| `storageSizeByte` | string (int64) | Payload storage size for the TensorBoard |

### `GoogleCloudAiplatformV1beta1ReadTensorboardTimeSeriesDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `timeSeriesData` | GoogleCloudAiplatformV1beta1TimeSeriesData | The returned time series data. |

### `GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponse` fields

| Field | Type | Description |
|---|---|---|
| `monthlyUsageData` | `map<string, GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponsePerMonthUsageData>` | Maps year-month (YYYYMM) string to per month usage data. |

### `GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponsePerMonthUsageData` fields

| Field | Type | Description |
|---|---|---|
| `userUsageData` | `array<GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponsePerUserUsageData>` | Usage data for each user in the given month. |

### `GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponsePerUserUsageData` fields

| Field | Type | Description |
|---|---|---|
| `username` | string | User's username |
| `viewCount` | string (int64) | Number of times the user has read data within the Tensorboard. |

### `GoogleCloudAiplatformV1beta1ReasoningEngine` fields

| Field | Type | Description |
|---|---|---|
| `contextSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineContextSpec | Optional. Configuration for how Agent Engine sub-resources should manage context. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this ReasoningEngine was created. |
| `description` | string | Optional. The description of the ReasoningEngine. |
| `displayName` | string | Required. The display name of the ReasoningEngine. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a ReasoningEngine. If set, this ReasoningEngine and all sub-resources of this ReasoningEngine will be secured by this key. |
| `etag` | string | Optional. Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Labels for the ReasoningEngine. |
| `name` | string | Identifier. The resource name of the ReasoningEngine. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `revisionGarbageCollectionStrategy` | GoogleCloudAiplatformV1beta1ReasoningEngineRevisionGarbageCollectionStrategy | Optional. Configures garbage collection of Runtime Revisions. |
| `spec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpec | Optional. Configurations of the ReasoningEngine |
| `trafficConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfig | Optional. Traffic distribution configuration for the Reasoning Engine. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this ReasoningEngine was most recently updated. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpec` fields

| Field | Type | Description |
|---|---|---|
| `memoryBankConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfig | Optional. Specification for a Memory Bank, which manages memories for the Agent Engine. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfig` fields

| Field | Type | Description |
|---|---|---|
| `customizationConfigs` | `array<GoogleCloudAiplatformV1beta1MemoryBankCustomizationConfig>` | Optional. Configuration for how to customize Memory Bank behavior for a particular scope. |
| `disableMemoryRevisions` | boolean | If true, no memory revisions will be created for any requests to the Memory Bank. |
| `generationConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigGenerationConfig | Optional. Configuration for how to generate memories for the Memory Bank. |
| `similaritySearchConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigSimilaritySearchConfig | Optional. Configuration for how to perform similarity search on memories. If not set, the Memory Bank will use the default embedding model `text-embedding-005`. |
| `structuredMemoryConfigs` | `array<GoogleCloudAiplatformV1beta1StructuredMemoryConfig>` | Optional. Configuration for organizing structured memories for a particular scope. |
| `ttlConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigTtlConfig | Optional. Configuration for automatic TTL ("time-to-live") of the memories in the Memory Bank. If not set, TTL will not be applied automatically. The TTL can be explicitly set by modifying the `expire_time` of each Memory resource. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `generationTriggerConfig` | GoogleCloudAiplatformV1beta1MemoryGenerationTriggerConfig | Optional. Specifies the default trigger configuration for generating memories using `IngestEvents`. |
| `model` | string | Optional. The model used to generate memories. Format: `projects/{project}/locations/{location}/publishers/google/models/{model}`. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigSimilaritySearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `embeddingModel` | string | Required. The model used to generate embeddings to lookup similar memories. Format: `projects/{project}/locations/{location}/publishers/google/models/{model}`. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigTtlConfig` fields

| Field | Type | Description |
|---|---|---|
| `defaultTtl` | string (google-duration) | Optional. The default TTL duration of the memories in the Memory Bank. This applies to all operations that create or update a memory. |
| `granularTtlConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigTtlConfigGranularTtlConfig | Optional. The granular TTL configuration of the memories in the Memory Bank. |
| `memoryRevisionDefaultTtl` | string (google-duration) | Optional. The default TTL duration of the memory revisions in the Memory Bank. This applies to all operations that create a memory revision. If not set, a default TTL of 365 days will be used. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineContextSpecMemoryBankConfigTtlConfigGranularTtlConfig` fields

| Field | Type | Description |
|---|---|---|
| `createTtl` | string (google-duration) | Optional. The TTL duration for memories uploaded via CreateMemory. |
| `generateCreatedTtl` | string (google-duration) | Optional. The TTL duration for memories newly generated via GenerateMemories (GenerateMemoriesResponse.GeneratedMemory.Action.CREATED). |
| `generateUpdatedTtl` | string (google-duration) | Optional. The TTL duration for memories updated via GenerateMemories (GenerateMemoriesResponse.GeneratedMemory.Action.UPDATED). In the case of an UPDATE action, the `expire_time` of the existing memory will be updated to the new value (now + TTL). |

### `GoogleCloudAiplatformV1beta1ReasoningEngineRevisionGarbageCollectionStrategy` fields

| Field | Type | Description |
|---|---|---|
| `keepNLatest` | GoogleCloudAiplatformV1beta1ReasoningEngineRevisionGarbageCollectionStrategyKeepNLatest | Optional. Keeps only the latest N Runtime Revisions active. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineRevisionGarbageCollectionStrategyKeepNLatest` fields

| Field | Type | Description |
|---|---|---|
| `maxRevisions` | integer (int32) | Required. Specifies the maximum number of Runtime Revisions to keep active. If an update to Reasoning Engine would result in exceeding this number of active Runtime Revisions, a new Runtime Revision will be created, while the oldest Runtime Revision will be automatically deleted, providing it's not configured to serve traffic via `traffic_config`. If the oldest Runtime Revision is configured to serve traffic, the update will fail validation. No changes will be made to the Reasoning Engine, existing Runtime Revisions, and no new Runtime Revision will be created. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineRuntimeRevision` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this ReasoningEngineRuntimeRevision was created. |
| `name` | string | Identifier. The resource name of the ReasoningEngineRuntimeRevision. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/runtimeRevisions/{runtime_revision}` |
| `spec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpec | Immutable. Configurations of the ReasoningEngineRuntimeRevision. Contains only revision specific fields. |
| `state` | string enum | Output only. The state of the revision. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `ARCHIVED`. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentCard` | `map<string, any>` | Optional. The A2A Agent Card for the agent (if available). It follows the specification at https://a2a-protocol.org/latest/specification/#5-agent-discovery-the-agent-card. |
| `agentFramework` | string | Optional. The OSS agent framework used to develop the agent. Currently supported values: "google-adk", "langchain", "langgraph", "ag2", "llama-index", "custom", "claude-sdk", "openai-sdk". |
| `buildSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecBuildSpec | Optional. Configuration for building container image. |
| `classMethods` | `array<map<string, any>>` | Optional. Declarations for object class methods in OpenAPI specification format. |
| `containerSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecContainerSpec | Deploy from a container image with a defined entrypoint and commands. |
| `deploymentSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpec | Optional. The specification of a Reasoning Engine deployment. |
| `effectiveIdentity` | string | Output only. The identity to use for the Reasoning Engine. It can contain one of the following values: \* service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com (for the default service agent when `identity_type` is `IDENTITY_TYPE_UNSPECIFIED` or `SERVICE_ACCOUNT` and `service_account` is not set) \* {name}@{project}.iam.gserviceaccount.com (for a custom `service_account` when `identity_type` is `IDENTITY_TYPE_UNSPECIFIED` or `SERVICE_ACCOUNT`) \* agents.global.org-{org}.system.id.goog/resources/aiplatform/projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine} (or `agents.global.proj-{project_number}.system.id.goog/...` for org-less projects; for `AGENT_IDENTITY` identity type — prepend `principal://` when used in IAM policy bindings) |
| `identityType` | string enum | Optional. The identity type to use for the Reasoning Engine. If not specified, the `service_account` field will be used if set, otherwise the default Vertex AI Reasoning Engine Service Agent in the project will be used. WARNING: The default Vertex AI Reasoning Engine Service Agent (`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`) is shared across all Reasoning Engines in the project that do not specify an isolated identity or custom service account. Any permissions or secrets granted to it can be accessed by any principal permitted to deploy or update agents in the project (even without using `secret_env`, by calling APIs directly from agent code). Prefer `AGENT_IDENTITY` (and restrict `aiplatform.reasoningEngines.update` permissions on the engine) or a dedicated custom `service_account` when granting access to sensitive resources such as Secret Manager secrets. Values: `IDENTITY_TYPE_UNSPECIFIED`, `SERVICE_ACCOUNT`, `AGENT_IDENTITY`. |
| `packageSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecPackageSpec | Optional. User provided package spec of the ReasoningEngine. Ignored when users directly specify a deployment image through `deployment_spec.first_party_image_override`, but keeping the field_behavior to avoid introducing breaking changes. The `deployment_source` field should not be set if `package_spec` is specified. |
| `serviceAccount` | string | Optional. The service account that the Reasoning Engine artifact runs as. It should have "roles/storage.objectViewer" for reading the user project's Cloud Storage and "roles/aiplatform.user" for using Vertex extensions. If not specified and `identity_type` is not `AGENT_IDENTITY`, the default Vertex AI Reasoning Engine Service Agent in the project will be used. WARNING: The default Vertex AI Reasoning Engine Service Agent (`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`) is shared across all Reasoning Engines in the project that do not specify an isolated identity or custom service account. Any permissions or secrets granted to it can be accessed by any principal permitted to deploy or update agents in the project (even without using `secret_env`, by calling APIs directly from agent code). For sensitive resources such as Secret Manager secrets, use `identity_type = AGENT_IDENTITY` (restricting `aiplatform.reasoningEngines.update` access to that engine) or a dedicated custom `service_account`. |
| `sourceCodeSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpec | Deploy from source code files with a defined entrypoint. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecBuildSpec` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | string | Optional. The service account that Cloud Build uses to run the build. This field is only applicable when `worker_pool` is specified (i.e., for private pools). If `worker_pool` is not specified, this field is ignored and the build runs using the Google-managed service agent. Format: `projects/{project}/serviceAccounts/{service_account}` or `{service_account}@{project}.iam.gserviceaccount.com` |
| `workerPool` | string | Optional. Identifier. The resource name of the Cloud Build WorkerPool to use for the build. Format: `projects/{project}/locations/{location}/workerPools/{worker_pool}` |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecContainerSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageUri` | string | Required. The Artifact Registry Docker image URI (e.g., us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag) of the container image that is to be run on each worker replica. |
| `port` | integer (int32) | Optional. The port the container listens on. Defaults to 8080 if unset. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentGatewayConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfig | Optional. Agent Gateway configuration for the Reasoning Engine deployment. |
| `agentServerMode` | string enum | The agent server mode. Values: `AGENT_SERVER_MODE_UNSPECIFIED`, `STABLE`, `EXPERIMENTAL`. |
| `containerConcurrency` | integer (int32) | Optional. Concurrency for each container and agent server. Recommended value: 2 \* cpu + 1. Defaults to 9. |
| `env` | `array<GoogleCloudAiplatformV1beta1EnvVar>` | Optional. Environment variables to be set with the Reasoning Engine deployment. The environment variables can be updated through the UpdateReasoningEngine API. |
| `keepAliveProbe` | GoogleCloudAiplatformV1beta1KeepAliveProbe | Optional. Specifies the configuration for keep-alive probe. Contains configuration on a specified endpoint that a deployment host should use to keep the container alive based on the probe settings. Pass an empty message (`{}`) to use the default keep-alive probe (`max_seconds = 3600`), which is supported for `AdkApp` (`agent_framework = "google-adk"`) deployments. Custom `http_get` and `max_seconds` settings are only supported when deploying via `ContainerSpec` or `SourceCodeSpec.ImageSpec`. |
| `maxInstances` | integer (int32) | Optional. The maximum number of application instances that can be launched to handle increased traffic. Defaults to 100. Range: \[1, 1000\]. If VPC-SC or PSC-I is enabled, the acceptable range is \[1, 100\]. |
| `minInstances` | integer (int32) | Optional. The minimum number of application instances that will be kept running at all times. Defaults to 1. Range: \[0, 75\]. |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1beta1PscInterfaceConfig | Optional. Configuration for PSC-I. |
| `resourceLimits` | `map<string, string>` | Optional. Resource limits for each container. Only 'cpu' and 'memory' keys are supported. Defaults to {"cpu": "4", "memory": "4Gi"}. \* The only supported values for CPU are '1', '2', '4', '6' and '8'. For more information, go to https://cloud.google.com/run/docs/configuring/cpu. \* The only supported values for memory are '1Gi', '2Gi', ... '32 Gi'. \* For required cpu on different memory values, go to https://cloud.google.com/run/docs/configuring/memory-limits |
| `secretEnv` | `array<GoogleCloudAiplatformV1beta1SecretEnvVar>` | Optional. Environment variables where the value is a secret in Secret Manager. Secrets must be global secrets in the same project as the Reasoning Engine. At startup (and during deployment validation for service-account-based deployments), the Reasoning Engine accesses the referenced secrets using its configured runtime identity. Grant the Secret Manager Secret Accessor role (`roles/secretmanager.secretAccessor`) on the specific secret to an isolated per-agent identity (`identity_type = AGENT_IDENTITY`) or a dedicated custom `service_account`. When using `AGENT_IDENTITY`, create the Reasoning Engine first without `secret_env`, grant access to its provisioned agent identity (prepend `principal://` to the `effective_identity` value returned by the SDK/CLI, e.g., `principal://agents.global...`), and then update the Reasoning Engine to add `secret_env`. WARNING: Avoid granting secret access to the default Vertex AI Reasoning Engine Service Agent (`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`). That service agent is shared across all Reasoning Engines in the project that do not specify an isolated identity or custom service account, so any principal with permission to deploy or update agents in the project can access secrets granted to it (including without `secret_env`, by calling Secret Manager directly from agent code). Note also that any principal with `aiplatform.reasoningEngines.update` permission on an `AGENT_IDENTITY` engine can run code as that agent's identity; restrict update permissions accordingly. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentToAnywhereConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigAgentToAnywhereConfig | Optional. Configuration for traffic originating from the Reasoning Engine. When unset, outgoing traffic is not routed through an Agent Gateway. |
| `clientToAgentConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigClientToAgentConfig | Optional. Configuration for traffic targeting the Reasoning Engine. When unset, incoming traffic is not routed through an Agent Gateway. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigAgentToAnywhereConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentGateway` | string | Required. The resource name of the Agent Gateway for outbound traffic. It must be set to a Google-managed gateway whose `governed_access_path` is `AGENT_TO_ANYWHERE`. Format: `projects/{project}/locations/{location}/agentGateways/{agent_gateway}` |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecDeploymentSpecAgentGatewayConfigClientToAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentGateway` | string | Required. The resource name of the Agent Gateway to use for inbound traffic. It must be set to a Google-managed gateway whose `governed_access_path` is `CLIENT_TO_AGENT`. Format: `projects/{project}/locations/{location}/agentGateways/{agent_gateway}` |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecPackageSpec` fields

| Field | Type | Description |
|---|---|---|
| `dependencyFilesGcsUri` | string | Optional. The Cloud Storage URI of the dependency files in tar.gz format. |
| `pickleObjectGcsUri` | string | Optional. The Cloud Storage URI of the pickled python object. |
| `pythonVersion` | string | Optional. The Python version. Supported values are 3.10, 3.11, 3.12, 3.13, 3.14. If not specified, the default value is 3.10. |
| `requirementsGcsUri` | string | Optional. The Cloud Storage URI of the `requirements.txt` file |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentConfigSource` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecAgentConfigSource | Source code is generated from the agent config. |
| `developerConnectSource` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecDeveloperConnectSource | Source code is in a Git repository managed by Developer Connect. |
| `gitSource` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecGitSource | Source code is in a public Git repository. |
| `imageSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecImageSpec | Optional. Configuration for building an image with custom config file. |
| `inlineSource` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecInlineSource | Source code is provided directly in the request. |
| `pythonSpec` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecPythonSpec | Configuration for a Python application. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecAgentConfigSource` fields

| Field | Type | Description |
|---|---|---|
| `adkConfig` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecAgentConfigSourceAdkConfig | Required. The ADK configuration. |
| `inlineSource` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecInlineSource | Optional. Any additional files needed to interpret the config. If a `requirements.txt` file is present in the `inline_source`, the corresponding packages will be installed. If no `requirements.txt` file is present in `inline_source`, then the latest version of `google-adk` will be installed for interpreting the ADK config. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecAgentConfigSourceAdkConfig` fields

| Field | Type | Description |
|---|---|---|
| `jsonConfig` | `map<string, any>` | Required. The value of the ADK config in JSON format. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecDeveloperConnectConfig` fields

| Field | Type | Description |
|---|---|---|
| `dir` | string | Required. Directory, relative to the source root, in which to run the build. |
| `gitRepositoryLink` | string | Required. The Developer Connect Git repository link, formatted as `projects/*/locations/*/connections/*/gitRepositoryLink/*`. |
| `revision` | string | Required. The revision to fetch from the Git repository such as a branch, a tag, a commit SHA, or any Git ref. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecDeveloperConnectSource` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecDeveloperConnectConfig | Required. The Developer Connect configuration that defines the specific repository, revision, and directory to use as the source code root. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecGitSource` fields

| Field | Type | Description |
|---|---|---|
| `dir` | string | Optional. Directory, relative to the source root, in which to run the build. |
| `revision` | string | Required. The revision to fetch from the Git repository: a branch, a tag, or a full commit SHA. Abbreviated commit SHAs are not supported. |
| `url` | string | Required. The HTTPS URL of the public Git repository to clone. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecImageSpec` fields

| Field | Type | Description |
|---|---|---|
| `buildArgs` | `map<string, string>` | Optional. Build arguments to be used. They will be passed through --build-arg flags. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `sourceArchive` | string (byte) | Required. Input only. The application source code archive. It must be a compressed tarball (.tar.gz) file. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineSpecSourceCodeSpecPythonSpec` fields

| Field | Type | Description |
|---|---|---|
| `entrypointModule` | string | Optional. The Python module to load as the entrypoint, specified as a fully qualified module name. For example: path.to.agent. If not specified, defaults to "agent". The project root will be added to Python sys.path, allowing imports to be specified relative to the root. This field should not be set if the source is `agent_config_source`. |
| `entrypointObject` | string | Optional. The name of the callable object within the `entrypoint_module` to use as the application If not specified, defaults to "root_agent". This field should not be set if the source is `agent_config_source`. |
| `requirementsFile` | string | Optional. The path to the requirements file, relative to the source root. If not specified, defaults to "requirements.txt". |
| `version` | string | Optional. The version of Python to use. Supported versions include 3.10, 3.11, 3.12, 3.13, 3.14. If not specified, default value is 3.10. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfig` fields

| Field | Type | Description |
|---|---|---|
| `trafficSplitAlwaysLatest` | GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitAlwaysLatest | Optional. Traffic distribution configuration, where all traffic is sent to the latest Runtime Revision. |
| `trafficSplitManual` | GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitManual | Optional. Manual traffic distribution configuration, where the user specifies the Runtime Revision IDs and the percentage of traffic to send to each. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitManual` fields

| Field | Type | Description |
|---|---|---|
| `targets` | `array<GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitManualTarget>` | A list of traffic targets for the Runtimes Revisions. The sum of percentages must equal to 100. |

### `GoogleCloudAiplatformV1beta1ReasoningEngineTrafficConfigTrafficSplitManualTarget` fields

| Field | Type | Description |
|---|---|---|
| `percent` | integer (int32) | Required. Specifies percent of the traffic to this Runtime Revision. |
| `runtimeRevisionName` | string | Required. The Runtime Revision name to which to send this portion of traffic, if traffic allocation is by Runtime Revision. |

### `GoogleCloudAiplatformV1beta1RebaseTunedModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `artifactDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Optional. The Google Cloud Storage location to write the artifacts to. |
| `deployToSameEndpoint` | boolean | Optional. By default, rebasing a model creates a new endpoint for the new model. If this flag is set to true, the new model will be deployed to the same endpoint as the original model. WARNING: If you deploy to the same endpoint, the original model will be un-deployed and replaced by the new model. |
| `tunedModelRef` | GoogleCloudAiplatformV1beta1TunedModelRef | Required. A reference to the tuned model to rebase. |
| `tuningJob` | GoogleCloudAiplatformV1beta1TuningJob | Optional. The tuning job to be updated. Users can use this field to overwrite tuning configs. |

### `GoogleCloudAiplatformV1beta1RebootPersistentResourceOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for PersistentResource. |
| `progressMessage` | string | Progress Message for Reboot LRO |

### `GoogleCloudAiplatformV1beta1RecommendSpecRequest` fields

| Field | Type | Description |
|---|---|---|
| `checkMachineAvailability` | boolean | Optional. If true, check machine availability for the recommended regions. Only return the machine spec in regions where the machine is available. |
| `checkUserQuota` | boolean | Optional. If true, check user quota for the recommended regions. Returns all the machine spec in regions they are available, and also the user quota state for each machine type in each region. |
| `gcsUri` | string | Required. The Google Cloud Storage URI of the custom model, storing weights and config files (which can be used to infer the base model). |

### `GoogleCloudAiplatformV1beta1RecommendSpecResponse` fields

| Field | Type | Description |
|---|---|---|
| `baseModel` | string | Output only. The base model used to finetune the custom model. |
| `recommendations` | `array<GoogleCloudAiplatformV1beta1RecommendSpecResponseRecommendation>` | Output only. Recommendations of deployment options for the given custom weights model. |
| `specs` | `array<GoogleCloudAiplatformV1beta1RecommendSpecResponseMachineAndModelContainerSpec>` | Output only. The machine and model container specs. |

### `GoogleCloudAiplatformV1beta1RecommendSpecResponseMachineAndModelContainerSpec` fields

| Field | Type | Description |
|---|---|---|
| `containerSpec` | GoogleCloudAiplatformV1beta1ModelContainerSpec | Output only. The model container spec. |
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | Output only. The machine spec. |

### `GoogleCloudAiplatformV1beta1RecommendSpecResponseRecommendation` fields

| Field | Type | Description |
|---|---|---|
| `region` | string | The region for the deployment spec (machine). |
| `spec` | GoogleCloudAiplatformV1beta1RecommendSpecResponseMachineAndModelContainerSpec | Output only. The machine and model container specs. |
| `userQuotaState` | string enum | Output only. The user accelerator quota state. Values: `QUOTA_STATE_UNSPECIFIED`, `QUOTA_STATE_USER_HAS_QUOTA`, `QUOTA_STATE_NO_USER_QUOTA`. |

### `GoogleCloudAiplatformV1beta1RecurringSchedule` fields

| Field | Type | Description |
|---|---|---|
| `cron` | GoogleCloudAiplatformV1beta1CronSchedule | The cron expression, e.g. "0 8 \* \* MON-FRI". |
| `endTime` | string (google-datetime) | Optional. Do not fire after this time. |
| `eventSource` | GoogleCloudAiplatformV1beta1EventSchedule | Identifier of a registered event source / webhook subscription whose events fire the task. |
| `maxRunCount` | string (int64) | Optional. Max total number of firings. Unset means unbounded. |
| `overlapPolicy` | string enum | Optional. What to do when a firing is due while a prior run is still active. Values: `OVERLAP_POLICY_UNSPECIFIED`, `SKIP`, `ALLOW_CONCURRENT`, `QUEUE`. |
| `startTime` | string (google-datetime) | Optional. Do not fire before this time. |

### `GoogleCloudAiplatformV1beta1RegionalEnableModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `enablementState` | string enum | Output only. The result of the model enablement. Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ENABLEMENT_STATE_SUCCEEDED`, `ENABLEMENT_STATE_FAILED`. |
| `publisherEndpoint` | string | Output only. The regional publisher endpoint that the project is enabled for. Format: `projects/{project}/locations/{location}/publishers/{publisher}/models/{publisher_model}` |
| `region` | string | The sub-region for which this enablement tried to delegate to. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorer` fields

| Field | Type | Description |
|---|---|---|
| `autoraterConfig` | GoogleCloudAiplatformV1beta1AutoraterConfig | Autorater config for classification based autorater |
| `autoraterPrompt` | string | The prompt for an autorater to scorer the parsed sample response. This field supports the following placeholders that will be replaced before scoring: - {{prompt}} - {{response}} - {{system_instruction}} - {{references.key}} |
| `autoraterResponseParseConfig` | GoogleCloudAiplatformV1beta1ReinforcementTuningParseResponseConfig | Parses autorater returned response for scoring. For example, if the autorater response has reward stored in the `2.0` block, defining a parsing response config using regex `".*(.*?)"` will return a score `"2.0"`. |
| `exactMatchScorer` | GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorerExactMatchScorer | Scores autorater responses by using string match reward scorer. |
| `parsedResponseConversionScorer` | GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorerParsedResponseConversionScorer | Scores autorater responses by directly converting parsed autorater response to a float reward. Note: Reward is clipped to be within `[-1, 1]`, i.e., `reward = max(min(reward, 1.0), -1.0)`. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningAutoraterScorerExactMatchScorer` fields

| Field | Type | Description |
|---|---|---|
| `correctAnswerReward` | number (float) | Assigns this reward score if the parsed response string equals the expression. |
| `expression` | string | The string expression to match against for scoring. This field supports placeholders in the format of {{references.key}} that will be replaced before matching. Regex is not supported for this expression. For example, users can define an ExactMatchScorer as follows: { "correctAnswerReward": 1.0, "wrongAnswerReward": -1.0, "expression": "{{references.concise_answer}}" } When evaluating the reward for each parsed autorater response, if the prompt references in the training/validation dataset has the following fields: { "example": ..., "references": { "concise_ansser": "Yes", "verbose_answer": "The answer is Yes" } } The above ExactMatchScorer will be replaced as follows for scoring: { "correctAnswerReward": 1.0, "wrongAnswerReward": -1.0, "expression": "Yes" } If the \*parsed\* autorater response is equal to the string `"Yes"`, then the reward is `1.0`, otherwise the reward is `-1.0`. |
| `wrongAnswerReward` | number (float) | Assigns this reward score if the parsed reward value does not equal the expression. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningCloudRunRewardScorer` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunUri` | string | URI of the Cloud Run service that will be used to compute the reward. The Vertex AI Secure Fine Tuning Service Agent (https://docs.cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent) (`service-@gcp-sa-vertex-tune.iam.gserviceaccount.com`) must be granted the permission (e.g. by granting `roles/run.invoker` in IAM) to invoke the Cloud Run service. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningCodeExecutionRewardScorer` fields

| Field | Type | Description |
|---|---|---|
| `pythonCodeSnippet` | string | The python code snippet as a string for evaluating rewards. The following is an example python code snippet that returns a reward `1.0` for a parsed response matching the user-provided reference answer in per prompt references map. def evaluate(example, response) -> float: response_str = response.get("parts", \[\])0 references = example.get("references", {}) if response_str == references.get("concise_answer"): return 1.0 return -1.0 Note: Reward output by the evaluate function is clipped to be within `[-1, 1]`, i.e., `reward = max(min(reward, 1.0), -1.0)`. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningExample` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Multi-turn contents that represents the Prompt. |
| `references` | `map<string, string>` | References for the given prompt. The key is the name of the reference, and the value is the reference itself. Users can use this field together with the reward configurations to calculate rewards for reinforcement tuning. For example, users can set the following references: { "concise_answer": "Yes", "verbose_answer": "The answer is Yes" } Then in a ReinforcementTuningCodeExecutionRewardScorer reward function config, for example, they can define a python code snippet as follows: def evaluate(example, response) -> float: response_str = response.get("parts", \[\])0 references = example.get("references", {}) if response_str == references.get("concise_answer"): return 1.0 return -1.0 In this case, references can serve the purpose of holding the ground truth of this example in the training/validation dataset. |
| `systemInstruction` | GoogleCloudAiplatformV1beta1Content | Corresponds to system_instruction in user-facing GenerateContentRequest. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. Corresponds to tools in user-facing GenerateContentRequest. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. Adapter size for Reinforcement Tuning. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_ONE`, `ADAPTER_SIZE_TWO`, `ADAPTER_SIZE_FOUR`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `batchSize` | integer (int32) | Optional. Batch size for the tuning job. How many prompts to process at a train step. If not set, the batch size will be determined automatically. |
| `checkpointInterval` | integer (int32) | Optional. How often at steps to save checkpoints during training. If not set, one checkpoint per epoch will be set. `total_steps = epoch_count * samples_per_prompt / total_prompts_in_dataset` |
| `epochCount` | string (int64) | Optional. Number of training epoches for the tuning job. |
| `evaluateInterval` | integer (int32) | Optional. How often at steps to evaluate the tuning job during training. If not set, evel will be run per epoch. `total_steps = epoch_count * samples_per_prompt / total_prompts_in_dataset` |
| `learningRateMultiplier` | number (double) | Optional. Learning rate multiplier for Reinforcement Tuning. |
| `maxOutputTokens` | integer (int32) | Optional. The maximum number of tokens to generate per prompt. Default to 32768. |
| `samplesPerPrompt` | integer (int32) | Optional. Number of different responses to generate per prompt during tuning. |
| `stepCount` | string (int64) | Optional. Number of steps for the tuning job (mutually exclusive with epoch_count). |
| `thinkingBudget` | integer (int32) | Optional. The thinking budget for the tuning job to optimize for (Gemini 2.5 only). \* -1 means dynamic thinking \* 0 means no thinking \* > 0 means thinking budget in tokens If not set, default to -1 (dynamic thinking). |
| `thinkingLevel` | string enum | Indicates the maximum thinking depth during tuning. Starting from Gemini 3.5 models, the old thinking_budget will no longer be supported and will result in a user error if set. Instead, users should use the thinking_level parameter to control the maximum thinking depth. Values: `REINFORCEMENT_TUNING_THINKING_LEVEL_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningParseResponseConfig` fields

| Field | Type | Description |
|---|---|---|
| `parseType` | string enum | Defines the type for parsing sample response. Values: `RESPONSE_PARSE_TYPE_UNSPECIFIED`, `IDENTITY`, `REGEX_EXTRACT`. |
| `regexExtractExpression` | string | Defines the regex for extracting the important part of sample response. This field is only used when parse_type is ResponseParseType.REGEX_EXTRACT. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningRewardInfo` fields

| Field | Type | Description |
|---|---|---|
| `errorStatus` | GoogleRpcStatus | Output only. In case of an error for this reward, this field will be populated with a detailed error status. |
| `reward` | number (float) | Output only. The calculated reward for the reward function. |
| `userRequestedAuxInfo` | string | Output only. The user-requested auxiliary info for the reward function. This field is set only if the Cloud Run reward function configured by user returns a "user_requested_aux_info". Refer to ReinforcementTuningCloudRunRewardScorer for more details. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `compositeRewardConfig` | GoogleCloudAiplatformV1beta1CompositeReinforcementTuningRewardConfig | Composite reward function configuration for reinforcement tuning. |
| `hyperParameters` | GoogleCloudAiplatformV1beta1ReinforcementTuningHyperParameters | Optional. Hyper-parameters for reinforcement tuning. |
| `singleRewardConfig` | GoogleCloudAiplatformV1beta1SingleReinforcementTuningRewardConfig | Single Reward function configuration for reinforcement tuning. |
| `trainingDatasetUri` | string | Cloud Storage path to the file containing training dataset for tuning. The dataset must be formatted as a JSONL file. |
| `validationDatasetUri` | string | Cloud Storage path to the file containing validation dataset for tuning. The dataset must be formatted as a JSONL file. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorer` fields

| Field | Type | Description |
|---|---|---|
| `correctAnswerReward` | number (float) | Correct answer rewawrd is returned if the parsed response is evaluated as `true`. All correct answers get the same reward. |
| `jsonMatchExpression` | GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorerJsonMatchExpression | Uses json match expression to evaluate parsed response. |
| `stringMatchExpression` | GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorerStringMatchExpression | Uses string match expression to evaluate parsed response. |
| `wrongAnswerReward` | number (float) | Wrong answer reward is returned if the parsed response is evaluated as `false`. All wrong answers get the same reward. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorerJsonMatchExpression` fields

| Field | Type | Description |
|---|---|---|
| `keyName` | string | The key name to find the value in the parsed response that's in JSON format. Only first-level key matching is supported. |
| `valueStringMatchExpression` | GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorerStringMatchExpression | String match expression to match against the extracted value from the JSON representation of the parsed response. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningStringMatchRewardScorerStringMatchExpression` fields

| Field | Type | Description |
|---|---|---|
| `expression` | string | A string or a regular expression to match against for evaluating rewards. Users can also provide a references map of `{key: value}` whose `value` will be used to replace the placeholder {{references.key}} in the expression. For example, if the following `references` are defined in the training / validation dataset: { "systemInstruction": ..., "contents": ..., "references": { "concise_answer": "Yes", "verbose_answer": "The answer is Yes" } } and if users define the following StringMatchExpression: { "matchOperation": "REGEX_CONTAINS", "expression": ".\*{{references.concise_answer}}.\*" } On evaluating the reward for each sample response, this StringMatchExpression will be substituted as: { "matchOperation": "REGEX_CONTAINS", "expression": ".\*Yes.\*" } |
| `matchOperation` | string enum | Match operation to use for evaluating rewards. Values: `MATCH_OPERATION_UNSPECIFIED`, `REGEX_CONTAINS`, `PARTIAL_MATCH`, `EXACT_MATCH`. |

### `GoogleCloudAiplatformV1beta1ReinforcementTuningUserDatasetExamples` fields

| Field | Type | Description |
|---|---|---|
| `userDatasetExamples` | `array<GoogleCloudAiplatformV1beta1ReinforcementTuningExample>` | List of user datasset examples showing to user. |

### `GoogleCloudAiplatformV1beta1ReleaseEnvironmentControlRequest` fields

| Field | Type | Description |
|---|---|---|
| `connectionId` | string | Required. The connection that holds the browser, as passed to AcquireEnvironmentControl. |

### `GoogleCloudAiplatformV1beta1RemoveContextChildrenRequest` fields

| Field | Type | Description |
|---|---|---|
| `childContexts` | `array<string>` | The resource names of the child Contexts. |

### `GoogleCloudAiplatformV1beta1RemoveDatapointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `datapointIds` | `array<string>` | A list of datapoint ids to be deleted. |

### `GoogleCloudAiplatformV1beta1RemoveExamplesRequest` fields

| Field | Type | Description |
|---|---|---|
| `exampleIds` | `array<string>` | Optional. Example IDs to remove. If both metadata filters and Example IDs are specified, the metadata filters will be applied to the specified examples in order to identify which should be removed. |
| `storedContentsExampleFilter` | GoogleCloudAiplatformV1beta1StoredContentsExampleFilter | The metadata filters for StoredContentsExamples. |

### `GoogleCloudAiplatformV1beta1RemoveExamplesResponse` fields

| Field | Type | Description |
|---|---|---|
| `exampleIds` | `array<string>` | The IDs for the removed examples. |

### `GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowMissing` | boolean | Optional. If `true`, deleting a file that does not exist succeeds and changes nothing. |
| `path` | string | Required. Absolute path of the file to delete, e.g. `/workspace/userdata/input.csv`, or, for a collaborative project, under `/workspace/project`, e.g. `/workspace/project/report.md`. Must be under `/workspace/`, at most 1024 characters, and not contain a `..` segment. |

### `GoogleCloudAiplatformV1beta1ReplicatedVoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | Optional. The mimetype of the voice sample. The only currently supported value is `audio/wav`. This represents 16-bit signed little-endian wav data, with a 24kHz sampling rate. `mime_type` will default to `audio/wav` if not set. |
| `voiceSampleAudio` | string (byte) | Optional. The sample of the custom voice. |

### `GoogleCloudAiplatformV1beta1ReportExecutionEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `eventType` | string enum | Required. The type of the event. Values: `EVENT_TYPE_UNSPECIFIED`, `ACTIVE`, `DONE`, `FAILED`. |
| `status` | GoogleRpcStatus | Optional. The error details of the event. |
| `vmToken` | string | Required. The VM identity token (a JWT) for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `GoogleCloudAiplatformV1beta1ReportRuntimeEventRequest` fields

| Field | Type | Description |
|---|---|---|
| `eventDetails` | `map<string, string>` | Optional. The details of the request for debug. |
| `eventType` | string enum | Required. The type of the event. Values: `EVENT_TYPE_UNSPECIFIED`, `HEARTBEAT`, `IDLE`. |
| `internalOsServiceStateInstance` | `array<GoogleCloudAiplatformV1beta1InternalOsServiceStateInstance>` | The details of the internal os service states. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `internalOsServiceStateInstances` | `array<GoogleCloudAiplatformV1beta1InternalOsServiceStateInstance>` | Optional. The details of the internal os service states. |
| `vmToken` | string | Required. The VM identity token (a JWT) for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `GoogleCloudAiplatformV1beta1ReportRuntimeEventResponse` fields

| Field | Type | Description |
|---|---|---|
| `idleShutdownMessage` | string | If the idle shutdown is blocked by CP, CP will send the block message. Otherwise, this field is not set. |

### `GoogleCloudAiplatformV1beta1ReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Optional. Corresponds to the label key of a reservation resource. To target a SPECIFIC_RESERVATION by name, use `compute.googleapis.com/reservation-name` as the key and specify the name of your reservation as its value. |
| `reservationAffinityType` | string enum | Required. Specifies the reservation affinity type. Values: `TYPE_UNSPECIFIED`, `NO_RESERVATION`, `ANY_RESERVATION`, `SPECIFIC_RESERVATION`. |
| `values` | `array<string>` | Optional. Corresponds to the label values of a reservation resource. This must be the resource name of the reservation, reservation block, or reservation sub- block. |

### `GoogleCloudAiplatformV1beta1ResourcePool` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingSpec` | GoogleCloudAiplatformV1beta1ResourcePoolAutoscalingSpec | Optional. Optional spec to configure GKE or Ray-on-Vertex autoscaling |
| `diskSpec` | GoogleCloudAiplatformV1beta1DiskSpec | Optional. Disk spec for the machine in this node pool. |
| `id` | string | Immutable. The unique ID in a PersistentResource for referring to this resource pool. User can specify it if necessary. Otherwise, it's generated automatically. |
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | Required. Immutable. The specification of a single machine. |
| `replicaCount` | string (int64) | Optional. The total number of machines to use for this resource pool. |
| `usedReplicaCount` | string (int64) | Output only. The number of machines currently in use by training jobs for this resource pool. Will replace idle_replica_count. |

### `GoogleCloudAiplatformV1beta1ResourcePoolAutoscalingSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxReplicaCount` | string (int64) | Optional. max replicas in the node pool, must be ≥ replica_count and > min_replica_count or will throw error |
| `minReplicaCount` | string (int64) | Optional. min replicas in the node pool, must be ≤ replica_count and < max_replica_count or will throw error. For autoscaling enabled Ray-on-Vertex, we allow min_replica_count of a resource_pool to be 0 to match the OSS Ray behavior(https://docs.ray.io/en/latest/cluster/vms/user-guides/configuring-autoscaling.html#cluster-config-parameters). As for Persistent Resource, the min_replica_count must be > 0, we added a corresponding validation inside CreatePersistentResourceRequestValidator.java. |

### `GoogleCloudAiplatformV1beta1ResourceRef` fields

| Field | Type | Description |
|---|---|---|
| `recipients` | `array<string>` | Optional. Optional recipients email boundaries for communication tools. Example: \["alice@gmail.com", "bob@google.com"\]. |
| `resource` | string | Optional. The specific resource identifier (e.g. thread_id, doc_id, repo name). Examples: \* GMAIL_THREAD: "18df123456789abc" \* GOOGLE_CHAT_THREAD: "spaces/AAA/threads/BBB" \* GITHUB_REPOSITORY: "GoogleCloudPlatform/kubectl" |
| `resourceType` | string | Required. The type of resource being scoped. |
| `selfCreated` | boolean | Optional. For cold outreach / outbound threads when resource_id doesn't exist. Grants access ONLY to resources created by this task instance. |

### `GoogleCloudAiplatformV1beta1ResourceRuntime` fields

| Field | Type | Description |
|---|---|---|
| `accessUris` | `map<string, string>` | Output only. URIs for user to connect to the Cluster. Example: { "RAY_HEAD_NODE_INTERNAL_IP": "head-node-IP:10001" "RAY_DASHBOARD_URI": "ray-dashboard-address:8888" } |
| `notebookRuntimeTemplate` | string | Output only. The resource name of NotebookRuntimeTemplate for the RoV Persistent Cluster The NotebokRuntimeTemplate is created in the same VPC (if set), and with the same Ray and Python version as the Persistent Cluster. Example: "projects/1000/locations/us-central1/notebookRuntimeTemplates/abc123" Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1ResourceRuntimeSpec` fields

| Field | Type | Description |
|---|---|---|
| `raySpec` | GoogleCloudAiplatformV1beta1RaySpec | Optional. Ray cluster configuration. Required when creating a dedicated RayCluster on the PersistentResource. |
| `serviceAccountSpec` | GoogleCloudAiplatformV1beta1ServiceAccountSpec | Optional. Configure the use of workload identity on the PersistentResource |

### `GoogleCloudAiplatformV1beta1ResourcesConsumed` fields

| Field | Type | Description |
|---|---|---|
| `replicaHours` | number (double) | Output only. The number of replica hours used. Note that many replicas may run in parallel, and additionally any given work may be queued for some time. Therefore this value is not strictly related to wall time. |

### `GoogleCloudAiplatformV1beta1ResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `audio` | GoogleCloudAiplatformV1beta1AudioResponseFormat | Audio output format. |
| `image` | GoogleCloudAiplatformV1beta1ImageResponseFormat | Image output format. |
| `text` | GoogleCloudAiplatformV1beta1TextResponseFormat | Text output format. |
| `video` | GoogleCloudAiplatformV1beta1VideoResponseFormat | Video output format. |

### `GoogleCloudAiplatformV1beta1RestoreDatasetVersionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1ResumeScheduleRequest` fields

| Field | Type | Description |
|---|---|---|
| `catchUp` | boolean | Optional. Whether to backfill missed runs when the schedule is resumed from PAUSED state. If set to true, all missed runs will be scheduled. New runs will be scheduled after the backfill is complete. This will also update Schedule.catch_up field. Default to false. |

### `GoogleCloudAiplatformV1beta1ResumeTaskRequest` fields

| Field | Type | Description |
|---|---|---|
| `additionalBudget` | GoogleCloudAiplatformV1beta1Budget | Optional. Additional budget to append to the task upon resumption. Used when resuming a task that was `SUSPENDED` due to reaching its budget limits. Not required (or desired) when resuming tasks suspended for other reasons (e.g., via an explicit `SuspendTask` call). |

### `GoogleCloudAiplatformV1beta1Retrieval` fields

| Field | Type | Description |
|---|---|---|
| `disableAttribution` | boolean | Optional. Deprecated. This option is no longer supported. |
| `externalApi` | GoogleCloudAiplatformV1beta1ExternalApi | Use data source powered by external API for grounding. |
| `vertexAiSearch` | GoogleCloudAiplatformV1beta1VertexAISearch | Set to use data source powered by Vertex AI Search. |
| `vertexRagStore` | GoogleCloudAiplatformV1beta1VertexRagStore | Set to use data source powered by Vertex RAG store. User data is uploaded via the VertexRagDataService. |

### `GoogleCloudAiplatformV1beta1RetrievalConfig` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The language code of the user. |
| `latLng` | GoogleTypeLatLng | The location of the user. |

### `GoogleCloudAiplatformV1beta1RetrievalMetadata` fields

| Field | Type | Description |
|---|---|---|
| `googleSearchDynamicRetrievalScore` | number (float) | Optional. A score indicating how likely it is that a Google Search query could help answer the prompt. The score is in the range of `[0, 1]`. A score of 1 means the model is confident that a search will be helpful, and 0 means it is not. This score is populated only when Google Search grounding and dynamic retrieval are enabled. The score is used to determine whether to trigger a search. |

### `GoogleCloudAiplatformV1beta1RetrieveContextsRequest` fields

| Field | Type | Description |
|---|---|---|
| `query` | GoogleCloudAiplatformV1beta1RagQuery | Required. Single RAG retrieve query. |
| `vertexRagStore` | GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStore | The data source for Vertex RagStore. |

### `GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStore` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpora` | `array<string>` | Optional. Deprecated. Please use rag_resources to specify the data source. REST JSON field name of the replacement (a separate field with its own type; see its row): `ragResources` (`rag_resources` in the description). |
| `ragResources` | `array<GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStoreRagResource>` | Optional. The representation of the rag source. It can be used to specify corpus only or ragfiles. Currently only support one corpus or multiple files from one corpus. In the future we may open up multiple corpora support. |
| `vectorDistanceThreshold` | number (double) | Optional. Only return contexts with vector distance smaller than the threshold. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStoreRagResource` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpus` | string | Optional. RagCorpora resource name. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds` | `array<string>` | Optional. rag_file_id. The files should be in the same rag_corpus set in rag_corpus field. |

### `GoogleCloudAiplatformV1beta1RetrieveContextsResponse` fields

| Field | Type | Description |
|---|---|---|
| `contexts` | GoogleCloudAiplatformV1beta1RagContexts | The contexts of the query. |

### `GoogleCloudAiplatformV1beta1RetrieveExpressProjectResponse` fields

| Field | Type | Description |
|---|---|---|
| `expressProject` | GoogleCloudAiplatformV1beta1ExpressProject | The project for Vertex AI Express Mode. |

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. The standard list filter that will be applied to the retrieved memories. More detail in AIP-160 (https://google.aip.dev/160). Supported fields: \* `fact` \* `create_time` \* `update_time` \* `topics` (i.e. `topics.custom_memory_topic_label: "example topic" OR topics.managed_memory_topic: USER_PREFERENCES`) |
| `filterGroups` | `array<GoogleCloudAiplatformV1beta1MemoryConjunctionFilter>` | Optional. Metadata filters that will be applied to the retrieved memories' `metadata` using OR logic. Filters are defined using disjunctive normal form (OR of ANDs). For example: `filter_groups: [{filters: [{key: "author", value: {string_value: "agent 123"}, op: EQUAL}]}, {filters: [{key: "label", value: {string_value: "travel"}, op: EQUAL}, {key: "author", value: {string_value: "agent 321"}, op: EQUAL}]}]` would be equivalent to the logical expression: `(metadata.author = "agent 123" OR (metadata.label = "travel" AND metadata.author = "agent 321"))`. |
| `memoryTypes` | `array<string enum>` | Optional. Specifies the types of memories to retrieve. If this field is empty or not provided, the request will default to retrieving only memories of type `NATURAL_LANGUAGE_COLLECTION`. If populated, the request will retrieve memories matching any of the specified `MemoryType` values. Values: `MEMORY_TYPE_UNSPECIFIED`, `NATURAL_LANGUAGE_COLLECTION`, `STRUCTURED_PROFILE`. |
| `scope` | `map<string, string>` | Required. The scope of the memories to retrieve. A memory must have exactly the same scope (`Memory.scope`) as the scope provided here to be retrieved (same keys and values). Order does not matter, but it is case-sensitive. |
| `similaritySearchParams` | GoogleCloudAiplatformV1beta1RetrieveMemoriesRequestSimilaritySearchParams | Parameters for semantic similarity search based retrieval. |
| `simpleRetrievalParams` | GoogleCloudAiplatformV1beta1RetrieveMemoriesRequestSimpleRetrievalParams | Parameters for simple (non-similarity search) retrieval. |

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesRequestSimilaritySearchParams` fields

| Field | Type | Description |
|---|---|---|
| `searchQuery` | string | Required. Query to use for similarity search retrieval. If provided, then the parent ReasoningEngine must have ReasoningEngineContextSpec.MemoryBankConfig.SimilaritySearchConfig set. |
| `topK` | integer (int32) | Optional. The maximum number of memories to return. The service may return fewer than this value. If unspecified, at most 3 memories will be returned. The maximum value is 100; values above 100 will be coerced to 100. |

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesRequestSimpleRetrievalParams` fields

| Field | Type | Description |
|---|---|---|
| `pageSize` | integer (int32) | Optional. The maximum number of memories to return. The service may return fewer than this value. If unspecified, at most 3 memories will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | string | Optional. A page token, received from a previous `RetrieveMemories` call. Provide this to retrieve the subsequent page. |

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. This token is not set if similarity search was used for retrieval. |
| `retrievedMemories` | `array<GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseRetrievedMemory>` | The retrieved memories. |

### `GoogleCloudAiplatformV1beta1RetrieveMemoriesResponseRetrievedMemory` fields

| Field | Type | Description |
|---|---|---|
| `distance` | number (double) | The distance between the query and the retrieved Memory. Smaller values indicate more similar memories. This is only set if similarity search was used for retrieval. |
| `memory` | GoogleCloudAiplatformV1beta1Memory | The retrieved Memory. |

### `GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `scopes` | `array<GoogleCloudAiplatformV1beta1MemoryBankScope>` | The scopes stored in the Memory Bank. |

### `GoogleCloudAiplatformV1beta1RetrieveProfilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `scope` | `map<string, string>` | Required. The scope of the profiles to retrieve. |

### `GoogleCloudAiplatformV1beta1RetrieveProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `profiles` | `map<string, GoogleCloudAiplatformV1beta1MemoryProfile>` | The retrieved structured profiles, which match the schemas under the requested scope. The key is the ID of the schema that the profile is linked with, which corresponds to the `schema_id` defined inside the `SchemaConfig`, under `StructuredMemoryCustomizationConfig`. |

### `GoogleCloudAiplatformV1beta1RetrieveSkillsResponse` fields

| Field | Type | Description |
|---|---|---|
| `retrievedSkills` | `array<GoogleCloudAiplatformV1beta1RetrieveSkillsResponseRetrievedSkill>` | Skills ranked by similarity if applicable; otherwise, the order is undefined. |

### `GoogleCloudAiplatformV1beta1RetrieveSkillsResponseRetrievedSkill` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | The skill description. |
| `skillName` | string | The skill resource name. Format: projects/{project}/locations/{location}/skills/{skill} |

### `GoogleCloudAiplatformV1beta1RollbackMemoryRequest` fields

| Field | Type | Description |
|---|---|---|
| `targetRevisionId` | string (int64) | Required. The ID of the revision to rollback to. |

### `GoogleCloudAiplatformV1beta1RolloutOptions` fields

| Field | Type | Description |
|---|---|---|
| `maxSurgePercentage` | integer (int32) | Percentage of allowed additional replicas. For autoscaling deployments, this refers to the target replica count. |
| `maxSurgeReplicas` | integer (int32) | Absolute count of allowed additional replicas. |
| `maxUnavailablePercentage` | integer (int32) | Percentage of replicas allowed to be unavailable. For autoscaling deployments, this refers to the target replica count. |
| `maxUnavailableReplicas` | integer (int32) | Absolute count of replicas allowed to be unavailable. |
| `previousDeployedModel` | string | ID of the DeployedModel that this deployment should replace. |
| `revisionNumber` | integer (int32) | Output only. Read-only. Revision number determines the relative priority of DeployedModels in the same rollout. The DeployedModel with the largest revision number specifies the intended state of the deployment. |

### `GoogleCloudAiplatformV1beta1RougeInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1RougeInstance>` | Required. Repeated rouge instances. |
| `metricSpec` | GoogleCloudAiplatformV1beta1RougeSpec | Required. Spec for rouge score metric. |

### `GoogleCloudAiplatformV1beta1RougeInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1RougeMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Rouge score. |

### `GoogleCloudAiplatformV1beta1RougeResults` fields

| Field | Type | Description |
|---|---|---|
| `rougeMetricValues` | `array<GoogleCloudAiplatformV1beta1RougeMetricValue>` | Output only. Rouge metric values. |

### `GoogleCloudAiplatformV1beta1RougeSpec` fields

| Field | Type | Description |
|---|---|---|
| `rougeType` | string | Optional. Supported rouge types are rougen\[1-9\], rougeL, and rougeLsum. |
| `splitSummaries` | boolean | Optional. Whether to split summaries while using rougeLsum. |
| `useStemmer` | boolean | Optional. Whether to use stemmer to compute rouge score. |

### `GoogleCloudAiplatformV1beta1Rubric` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1RubricContent | Required. The actual testable criteria for the rubric. |
| `importance` | string enum | Optional. The relative importance of this rubric. Values: `IMPORTANCE_UNSPECIFIED`, `HIGH`, `MEDIUM`, `LOW`. |
| `rubricId` | string | Unique identifier for the rubric. This ID is used to refer to this rubric, e.g., in RubricVerdict. |
| `type` | string | Optional. A type designator for the rubric, which can inform how it's evaluated or interpreted by systems or users. It's recommended to use consistent, well-defined, upper snake_case strings. Examples: "SUMMARIZATION_QUALITY", "SAFETY_HARMFUL_CONTENT", "INSTRUCTION_ADHERENCE". |

### `GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingInstance | Required. Instance for RubricBasedInstructionFollowing metric. |
| `metricSpec` | GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingSpec | Required. Spec for RubricBasedInstructionFollowing metric. |

### `GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingInstance` fields

| Field | Type | Description |
|---|---|---|
| `jsonInstance` | string | Required. Instance specified as a json string. String key-value pairs are expected in the json_instance to render RubricBasedInstructionFollowing prompt templates. |

### `GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingResult` fields

| Field | Type | Description |
|---|---|---|
| `rubricCritiqueResults` | `array<GoogleCloudAiplatformV1beta1RubricCritiqueResult>` | Output only. List of per rubric critique results. |
| `score` | number (float) | Output only. Overall score for the instruction following. |

### `GoogleCloudAiplatformV1beta1RubricContent` fields

| Field | Type | Description |
|---|---|---|
| `property` | GoogleCloudAiplatformV1beta1RubricContentProperty | Evaluation criteria based on a specific property. |

### `GoogleCloudAiplatformV1beta1RubricContentProperty` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the property being evaluated. Example: "The model's response is grammatically correct." |

### `GoogleCloudAiplatformV1beta1RubricCritiqueResult` fields

| Field | Type | Description |
|---|---|---|
| `rubric` | string | Output only. Rubric to be evaluated. |
| `verdict` | boolean | Output only. Verdict for the rubric - true if the rubric is met, false otherwise. |

### `GoogleCloudAiplatformV1beta1RubricGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelConfig` | GoogleCloudAiplatformV1beta1AutoraterConfig | Configuration for the model used in rubric generation. Configs including sampling count and base model can be specified here. Flipping is not supported for rubric generation. |
| `promptTemplate` | string | Template for the prompt used to generate rubrics. The details should be updated based on the most-recent recipe requirements. |
| `rubricContentType` | string enum | The type of rubric content to be generated. Values: `RUBRIC_CONTENT_TYPE_UNSPECIFIED`, `PROPERTY`, `NL_QUESTION_ANSWER`, `PYTHON_CODE_ASSERTION`. |
| `rubricTypeOntology` | `array<string>` | Optional. An optional, pre-defined list of allowed types for generated rubrics. If this field is provided, it implies `include_rubric_type` should be true, and the generated rubric types should be chosen from this ontology. |

### `GoogleCloudAiplatformV1beta1RubricGroup` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Human-readable name for the group. This should be unique within a given context if used for display or selection. Example: "Instruction Following V1", "Content Quality - Summarization Task". |
| `groupId` | string | Unique identifier for the group. |
| `rubrics` | `array<GoogleCloudAiplatformV1beta1Rubric>` | Rubrics that are part of this group. |

### `GoogleCloudAiplatformV1beta1RubricVerdict` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedRubric` | GoogleCloudAiplatformV1beta1Rubric | Required. The full rubric definition that was evaluated. Storing this ensures the verdict is self-contained and understandable, especially if the original rubric definition changes or was dynamically generated. |
| `reasoning` | string | Optional. Human-readable reasoning or explanation for the verdict. This can include specific examples or details from the evaluated content that justify the given verdict. |
| `verdict` | boolean | Required. Outcome of the evaluation against the rubric, represented as a boolean. `true` indicates a "Pass", `false` indicates a "Fail". |

### `GoogleCloudAiplatformV1beta1RuntimeArtifact` fields

| Field | Type | Description |
|---|---|---|
| `customProperties` | `map<string, GoogleCloudAiplatformV1beta1Value>` | The custom properties of the artifact. Deprecated. Use RuntimeArtifact.metadata instead. |
| `metadata` | `map<string, any>` | Properties of the Artifact. |
| `name` | string | The name of an artifact. |
| `properties` | `map<string, GoogleCloudAiplatformV1beta1Value>` | The properties of the artifact. Deprecated. Use RuntimeArtifact.metadata instead. |
| `type` | GoogleCloudAiplatformV1beta1ArtifactTypeSchema | The type of the artifact. |
| `uri` | string | The URI of the artifact. |

### `GoogleCloudAiplatformV1beta1RuntimeConfig` fields

| Field | Type | Description |
|---|---|---|
| `codeInterpreterRuntimeConfig` | GoogleCloudAiplatformV1beta1RuntimeConfigCodeInterpreterRuntimeConfig | Code execution runtime configurations for code interpreter extension. |
| `defaultParams` | `map<string, any>` | Optional. Default parameters that will be set for all the execution of this extension. If specified, the parameter values can be overridden by values in \[\[ExecuteExtensionRequest.operation_params\]\] at request time. The struct should be in a form of map with param name as the key and actual param value as the value. E.g. If this operation requires a param "name" to be set to "abc". you can set this to something like {"name": "abc"}. |
| `vertexAiSearchRuntimeConfig` | GoogleCloudAiplatformV1beta1RuntimeConfigVertexAISearchRuntimeConfig | Runtime configuration for Vertex AI Search extension. |

### `GoogleCloudAiplatformV1beta1RuntimeConfigCodeInterpreterRuntimeConfig` fields

| Field | Type | Description |
|---|---|---|
| `fileInputGcsBucket` | string | Optional. The Cloud Storage bucket for file input of this Extension. If specified, support input from the Cloud Storage bucket. Vertex Extension Custom Code Service Agent should be granted file reader to this bucket. If not specified, the extension will only accept file contents from request body and reject Cloud Storage file inputs. |
| `fileOutputGcsBucket` | string | Optional. The Cloud Storage bucket for file output of this Extension. If specified, write all output files to the Cloud Storage bucket. Vertex Extension Custom Code Service Agent should be granted file writer to this bucket. If not specified, the file content will be output in response body. |

### `GoogleCloudAiplatformV1beta1RuntimeConfigVertexAISearchRuntimeConfig` fields

| Field | Type | Description |
|---|---|---|
| `engineId` | string | Optional. Vertex AI Search engine ID. This is used to construct the search request. By setting this engine_id, API will construct the serving config using the default value to call search API for the user. The engine_id and serving_config_name cannot both be empty at the same time. |
| `servingConfigName` | string | Optional. Vertex AI Search serving config name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config}` |

### `GoogleCloudAiplatformV1beta1SafetyInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1SafetyInstance | Required. Safety instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1SafetySpec | Required. Spec for safety metric. |

### `GoogleCloudAiplatformV1beta1SafetyInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |

### `GoogleCloudAiplatformV1beta1SafetyRating` fields

| Field | Type | Description |
|---|---|---|
| `blocked` | boolean | Output only. Indicates whether the content was blocked because of this rating. |
| `category` | string enum | Output only. The harm category of this rating. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY` (deprecated, see Notes), `HARM_CATEGORY_IMAGE_HATE`, `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT`, `HARM_CATEGORY_IMAGE_HARASSMENT`, `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_JAILBREAK`. |
| `overwrittenThreshold` | string enum | Output only. The overwritten threshold for the safety category of Gemini 2.0 image out. If minors are detected in the output image, the threshold of each safety category will be overwritten if user sets a lower threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |
| `probability` | string enum | Output only. The probability of harm for this category. Values: `HARM_PROBABILITY_UNSPECIFIED`, `NEGLIGIBLE`, `LOW`, `MEDIUM`, `HIGH`. |
| `probabilityScore` | number (float) | Output only. The probability score of harm for this category. |
| `severity` | string enum | Output only. The severity of harm for this category. Values: `HARM_SEVERITY_UNSPECIFIED`, `HARM_SEVERITY_NEGLIGIBLE`, `HARM_SEVERITY_LOW`, `HARM_SEVERITY_MEDIUM`, `HARM_SEVERITY_HIGH`. |
| `severityScore` | number (float) | Output only. The severity score of harm for this category. |

### `GoogleCloudAiplatformV1beta1SafetyResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for safety score. |
| `explanation` | string | Output only. Explanation for safety score. |
| `score` | number (float) | Output only. Safety score. |

### `GoogleCloudAiplatformV1beta1SafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Required. The harm category to be blocked. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY` (deprecated, see Notes), `HARM_CATEGORY_IMAGE_HATE`, `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT`, `HARM_CATEGORY_IMAGE_HARASSMENT`, `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_JAILBREAK`. |
| `method` | string enum | Optional. The method for blocking content. If not specified, the default behavior is to use the probability score. Values: `HARM_BLOCK_METHOD_UNSPECIFIED`, `SEVERITY`, `PROBABILITY`. |
| `threshold` | string enum | Required. The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GoogleCloudAiplatformV1beta1SafetySpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1SampleConfig` fields

| Field | Type | Description |
|---|---|---|
| `followingBatchSamplePercentage` | integer (int32) | The percentage of data needed to be labeled in each following batch (except the first batch). |
| `initialBatchSamplePercentage` | integer (int32) | The percentage of data needed to be labeled in the first batch. |
| `sampleStrategy` | string enum | Field to choose sampling strategy. Sampling strategy will decide which data should be selected for human labeling in every batch. Values: `SAMPLE_STRATEGY_UNSPECIFIED`, `UNCERTAINTY`. |

### `GoogleCloudAiplatformV1beta1SampledShapleyAttribution` fields

| Field | Type | Description |
|---|---|---|
| `pathCount` | integer (int32) | Required. The number of feature permutations to consider when approximating the Shapley values. Valid range of its value is \[1, 50\], inclusively. |

### `GoogleCloudAiplatformV1beta1SamplingStrategy` fields

| Field | Type | Description |
|---|---|---|
| `randomSampleConfig` | GoogleCloudAiplatformV1beta1SamplingStrategyRandomSampleConfig | Random sample config. Will support more sampling strategies later. |

### `GoogleCloudAiplatformV1beta1SamplingStrategyRandomSampleConfig` fields

| Field | Type | Description |
|---|---|---|
| `sampleRate` | number (double) | Sample rate (0, 1\] |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudAiplatformV1beta1RetrieveMemoryBankScopesResponse` ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStore.ragCorpora` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Source inconsistency: the `ReinforcementTuningParseResponseConfig` description says that, for the sample response "<ans>Yes</ans>", the parse config `{ "parseType": "REGEX_EXTRACT", "regexExtractExpression": ".*(.*?)" }` gives `"Yes"`, but the expression has no tag parts: in Python, `re.search(r'.*(.*?)', '<ans>Yes</ans>').group(1)` is the empty string (measured), not `Yes`. The same expression `".*(.*?)"` is in the `autoraterResponseParseConfig` description of `ReinforcementTuningAutoraterScorer` (a score "stored in the `2.0` block") and in the `parseResponseConfig` description of `SingleReinforcementTuningRewardConfig` ("the text only between `` and ``"), where the tag names are dropped as well. The public googleapis protos have no reinforcement tuning messages (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1; the descriptions of `ReinforcementTuningParseResponseConfig` and `ReinforcementTuningCodeExecutionRewardScorer` in the java-genai SDK, commit f0114a755612c2f92a0cc351ad7fa15ca32d0e91, have the same text), so the full original form is not confirmed here; write an expression that matches the tags of your responses, and do not copy the example. The descriptions are verbatim.
- Source inconsistency: the example python code snippet in the `pythonCodeSnippet` description of `ReinforcementTuningCodeExecutionRewardScorer` and in the `references` description of `ReinforcementTuningExample` reads `response_str = response.get("parts", [])0 references = example.get("references", {})`, with the line breaks and indentation of the code lost and an index or call after `response.get("parts", [])` missing (`[])0`); as given, the snippet is not valid Python (`compile()` raises SyntaxError, measured). The public googleapis protos have no reinforcement tuning messages (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1; the descriptions of `ReinforcementTuningParseResponseConfig` and `ReinforcementTuningCodeExecutionRewardScorer` in the java-genai SDK, commit f0114a755612c2f92a0cc351ad7fa15ca32d0e91, have the same text), so the full original form is not confirmed here; do not copy the snippet as it is. The descriptions are verbatim.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudAiplatformV1beta1ReinforcementTuningCloudRunRewardScorer.cloudRunUri`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1ReportRuntimeEventRequest.internalOsServiceStateInstance` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1ResourceRuntime.notebookRuntimeTemplate` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1Retrieval.disableAttribution` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "This option is no longer supported."
- Deprecated: `GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStore.ragCorpora` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Please use rag_resources to specify the data source." REST JSON field name of the replacement (a separate field with its own type; see its row): `ragResources` (`rag_resources` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1RetrieveContextsRequestVertexRagStore.vectorDistanceThreshold` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1RuntimeArtifact.customProperties` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use RuntimeArtifact.metadata instead."
- Deprecated: `GoogleCloudAiplatformV1beta1RuntimeArtifact.properties` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use RuntimeArtifact.metadata instead."
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)
- Formula in the table: the Discovery description of `GoogleCloudAiplatformV1beta1ReinforcementTuningHyperParameters.checkpointInterval` ends with "total_steps = epoch_count * samples_per_prompt / total_prompts_in_dataset" in triple backticks; this page writes it as inline code, with the same text.

## Related

- [README.md](./README.md)
