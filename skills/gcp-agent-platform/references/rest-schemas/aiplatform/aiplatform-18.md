---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 18/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1GeminiPreferenceExample`

- Input example for preference optimization.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GeminiPreferenceExampleCompletion`

- Completion and its preference score.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GeminiRequestReadConfig`

- Configuration for how to read Gemini requests from a multimodal dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GeminiTemplateConfig`

- Template configuration to create Gemini examples from a multimodal dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenAiAdvancedFeaturesConfig`

- Configuration for GenAiAdvancedFeatures.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenAiAdvancedFeaturesConfigRagConfig`

- Configuration for Retrieval Augmented Generation feature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateAccessTokenRequest`

- Request message for NotebookInternalService.GenerateAccessToken.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateAccessTokenResponse`

- Response message for NotebookInternalService.GenerateToken.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateContentRequest`

- Request message for \[PredictionService.GenerateContent\].
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateContentRequestOutputConfig`

- Configuration for persisting output assets to external storage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateContentResponse`

- Response message for \[PredictionService.GenerateContent\].
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateContentResponsePromptFeedback`

- Content filter results for a prompt sent in the request. Note: This is sent only in the first stream chunk and only if no candidates were generated due to content violations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateContentResponseUsageMetadata`

- Usage metadata about the content generation request and response. This message provides a detailed breakdown of token usage and other relevant metrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateFetchAccessTokenRequest`

- Request message for FeatureOnlineStoreService.GenerateFetchAccessToken.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1GenerateFetchAccessTokenResponse`

- Response message for FeatureOnlineStoreService.GenerateFetchAccessToken.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateInstanceRubricsRequest`

- Request message for EvaluationService.GenerateInstanceRubrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponse`

- Response message for EvaluationService.GenerateInstanceRubrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateLossClustersOperationMetadata`

- Operation metadata for EvaluationAnalyticsService.GenerateLossClusters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateLossClustersRequest`

- Request message for EvaluationAnalyticsService.GenerateLossClusters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateLossClustersRequestEvaluationResultList`

- A wrapper to allow providing a list of items inline.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateLossClustersResponse`

- Response message for EvaluationAnalyticsService.GenerateLossClusters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequest`

- Request message for MemoryBankService.GenerateMemories. Maximum size is 8 MB.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectContentsSource`

- Defines a direct source of content from which to generate the memories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectContentsSourceEvent`

- A single piece of conversation from which to generate memories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectMemoriesSource`

- Defines a direct source of memories that should be uploaded to Memory Bank with consolidation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectMemoriesSourceDirectMemory`

- A direct memory to upload to Memory Bank.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestVertexSessionSource`

- Defines an Agent Engine Session from which to generate the memories. If `scope` is not provided, the scope will be extracted from the Session (i.e. {"user_id": sesison.user_id}).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateSyntheticDataRequest`

- Request message for DataFoundryService.GenerateSyntheticData. It contains the settings and information needed to generate synthetic data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateSyntheticDataResponse`

- The response message for the `GenerateSyntheticData` method, containing the synthetic examples generated by the Gen AI evaluation service.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateUserScenariosRequest`

- Request message for DataFoundryService.GenerateUserScenarios.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateUserScenariosResponse`

- Response message for DataFoundryService.GenerateUserScenarios.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateVideoResponse`

- Generate video response.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerateVideoResponseVideo`

- A generated video.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerationConfig`

- Configuration for content generation. This message contains all the parameters that control how the model generates content. It allows you to influence the randomness, length, and structure of the output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerationConfigModelConfig`

- Config for model selection.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfig`

- The configuration for routing the request to a specific model. This can be used to control which model is used for the generation, either automatically or by specifying a model name.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfigAutoRoutingMode`

- The configuration for automated routing. When automated routing is specified, the routing will be determined by the pretrained routing model and customer provided model routing preference.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfigManualRoutingMode`

- The configuration for manual routing. When manual routing is specified, the model will be selected based on the model name provided.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenerationConfigThinkingConfig`

- Configuration for the model's thinking features. "Thinking" is a process where the model breaks down a complex task into smaller, manageable steps. This allows the model to reason about the task, plan its approach, and execute the plan to generate a high-quality response.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenericOperationMetadata`

- Generic Metadata shared by all operations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GenieSource`

- Contains information about the source of the models generated from Generative AI Studio.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Goal`

- A goal is an objective a Task works toward. A Task may pursue several concurrent goals . A goal could have one or more Verifiers as independent judges to validate the completion of it.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GoogleDriveSource`

- The Google Drive location for the input content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GoogleDriveSourceResourceId`

- The type and ID of the Google Drive resource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GoogleMaps`

- Tool to retrieve public maps data for grounding, powered by Google.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GoogleMapsGroundingTypes`

- Defines the types of Google Maps grounding that can be enabled and their configurations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GoogleMapsPlaces`

- Grounding with Google Maps Places data (e.g. QueryPlaces). This is the default Google Maps grounding type when no other type is specified.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1GoogleMapsRouting`

- Grounding with Google Maps Routing APIs (ComputeRoutes and SearchAlongRoute). Also enabled by default for Gemini 4 and later models when no grounding type is specified.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1GoogleSearchRetrieval`

- Tool to retrieve public web data for grounding, powered by Google.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundednessInput`

- Input for groundedness metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundednessInstance`

- Spec for groundedness instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundednessResult`

- Spec for groundedness result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundednessSpec`

- Spec for groundedness metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunk`

- A piece of evidence that supports a claim made by the model. This is used to show a citation for a claim made by the model. When grounding is enabled, the model returns a `GroundingChunk` that contains a reference to the source of the information.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunkImage`

- An `Image` chunk is a piece of evidence that comes from an image search result. It contains the URI of the image search result and the URI of the image. This is used to provide the user with a link to the source of the information.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunkMaps`

- A `Maps` chunk is a piece of evidence that comes from Google Maps, containing information about places or routes. This is used to provide the user with rich, location-based information.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunkMapsPlaceAnswerSources`

- The sources that were used to generate the place answer. This includes review snippets and photos that were used to generate the answer, as well as URIs to flag content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunkMapsPlaceAnswerSourcesReviewSnippet`

- A review snippet that is used to generate the answer.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunkMapsRoute`

- Route information from Google Maps.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunkRetrievedContext`

- Context retrieved from a data source to ground the model's response. This is used when a retrieval tool fetches information from a user-provided corpus or a public dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingChunkWeb`

- A `Web` chunk is a piece of evidence that comes from a web page. It contains the URI of the web page, the title of the page, and the domain of the page. This is used to provide the user with a link to the source of the information.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingMetadata`

- Information about the sources that support the content of a response. When grounding is enabled, the model returns citations for claims in the response. This object contains the retrieved sources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingMetadataSourceFlaggingUri`

- A URI that can be used to flag a place or review for inappropriate content. This is populated only when the grounding source is Google Maps.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1GroundingSupport`

- A collection of supporting references for a segment or part of the model's response.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1HarborDataset`

- Metadata for a Harbor dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1HarborRunConfig`

- Config for running an agent (a coding or custom agent) on a dataset in Harbor format in a sandboxed batch environment. Run metrics (`evaluation_config.metrics`) are optional for runs over Harbor tasks. Each metric scores a task's agent trajectory; the prompt and the response are empty. Predefined metrics that build their rubrics from the trajectory, such as `multi_turn_task_success_v1`, `multi_turn_trajectory_quality_v1` and `multi_turn_tool_use_quality_v1`, are supported. `evaluation_config.rubric_configs`, rubric-based metrics, and LLM-based metrics with a rubrics source are rejected. Metrics that need a text response or a reference, such as computation-based metrics, are accepted but fail on each task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1HarborRunConfigBatchJobConfig`

- Configuration for the VM that runs the Harbor tasks.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1HarborRunConfigCodingAgent`

- A coding agent to run against the Harbor dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1HarborTask`

- Represents a Harbor task.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1HyperparameterTuningJob`

- Represents a HyperparameterTuningJob. A HyperparameterTuningJob has a Study specification and multiple CustomJobs with identical CustomJob specification.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IceCandidate`

- An ICE candidate: the W3C `RTCIceCandidateInit` dictionary.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IceServer`

- A STUN or TURN server: the W3C `RTCIceServer` dictionary.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IdMatcher`

- Matcher for Features of an EntityType by Feature ID.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImageConfig`

- Configuration for image generation. This message allows you to control various aspects of image generation, such as the output format, aspect ratio, and whether the model can generate images of people.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImageConfigImageOutputOptions`

- The image output format for generated images.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImageResponseFormat`

- Configuration for image-specific output formatting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportDataConfig`

- Describes the location from where we import data into a Dataset, together with the labels that will be applied to the DataItems and the Annotations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportDataOperationMetadata`

- Runtime operation information for DatasetService.ImportData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportDataRequest`

- Request message for DatasetService.ImportData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportDataResponse`

- Response message for DatasetService.ImportData.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequest`

- Request message for EvaluationManagementService.ImportEvaluationSet.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestAgentEngineSource`

- Source for loading Agent Engine sessions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestCloudTraceSource`

- Source for loading traces directly from Cloud Trace.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestGcsSource`

- Source for loading data from Cloud Storage.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestImportSchemaConfig`

- Configuration for the input data format.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestInlineSource`

- Wrapper for inline data.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestInteractionsSource`

- Source for importing interactions from the Interactions API into an EvaluationSet. The agent identity is specified once, with a list of interaction IDs to import.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportExtensionOperationMetadata`

- Details of ExtensionRegistryService.ImportExtension operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesOperationMetadata`

- Details of operations that perform import Feature values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesRequest`

- Request message for FeaturestoreService.ImportFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesRequestFeatureSpec`

- Defines the Feature value(s) to import.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesResponse`

- Response message for FeaturestoreService.ImportFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportIndexRequest`

- Request message for IndexService.ImportIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfig`

- Configuration for importing data from an external source.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigBigQuerySourceConfig`

- Configuration for importing data from a BigQuery table.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMapping`

- Mapping of datapoint fields to column names for columnar data sources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMappingNumericRestrict`

- Restrictions on numeric values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMappingRestrict`

- Restrictions on string values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportModelEvaluationRequest`

- Request message for ModelService.ImportModelEvaluation
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportRagFilesConfig`

- Config for importing RagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ImportRagFilesRequest`

- Request message for VertexRagDataService.ImportRagFiles.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Index`

- A representation of a collection of database items organized in a way that allows for approximate nearest neighbor (a.k.a ANN) algorithms search.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexDatapoint`

- A datapoint of Index.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexDatapointCrowdingTag`

- Crowding tag is a constraint on a neighbor list produced by nearest neighbor search requiring that no more than some value k' of the k neighbors returned have the same value of crowding_attribute.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexDatapointNumericRestriction`

- This field allows restricts to be based on numeric comparisons rather than categorical tokens.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexDatapointRestriction`

- Restriction of a datapoint which describe its attributes(tokens) from each of several attribute categories(namespaces).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexDatapointSparseEmbedding`

- Feature embedding vector for sparse index. An array of numbers whose values are located in the specified dimensions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexEndpoint`

- Indexes are deployed into it. An IndexEndpoint can have multiple DeployedIndexes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexPrivateEndpoints`

- IndexPrivateEndpoints proto is used to provide paths for users to send requests via private endpoints (e.g. private service access, private service connect). To send request via private service access, use match_grpc_address. To send request via private service connect, use service_attachment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IndexStats`

- Stats of the Index.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1InferenceEventLoggingConfig`

- Configures emission of the per-request `aiplatform.googleapis.com/inference_request` Cloud Logging log.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IngestEventsRequest`

- Request message for MemoryBankService.IngestEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IngestionDirectContentsSource`

- Ingest events directly from the request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IngestionDirectContentsSourceEvent`

- A single event to ingest.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1InputDataConfig`

- Specifies Vertex AI owned input data to be used for training, and possibly evaluating, the Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Int64Array`

- A list of int64 values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IntegratedGradientsAttribution`

- An attribution method that computes the Aumann-Shapley value taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1IntermediateExtractedMemory`

- An extracted memory that is the intermediate result before consolidation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1InternalOsServiceStateInstance`

- Request message for \[InternalOsServiceStateInstance\].
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1InvokeRequest`

- Request message for PredictionService.Invoke.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1JiraSource`

- The Jira source for the ImportRagFilesRequest.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1JiraSourceJiraQueries`

- JiraQueries contains the Jira queries and corresponding authentication.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1KeepAliveProbe`

- Represents the configuration for keep-alive probe. Contains configuration on a specified endpoint that a deployment host should use to keep the container alive based on the probe settings. For `ContainerSpec` or Dockerfile (`SourceCodeSpec.ImageSpec`) deployments, specify `http_get` (and optionally `max_seconds`, which defaults to 900 seconds). For managed `AdkApp` (`agent_framework = "google-adk"`) deployments (or `SourceCodeSpec.ImageSpec` deployments running `AdkApp`), pass an empty `KeepAliveProbe` (`{}`) to enable the default keep-alive probe with `max_seconds = 3600` (other managed frameworks do not support the default probe).
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1KeepAliveProbeHttpGet`

- Specifies the HTTP GET configuration for the probe.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1KnowledgeCatalogConfig`

- Configuration for enterprise Knowledge Catalog metadata discovery.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1LLMBasedMetricSpec`

- Specification for an LLM based metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1LargeModelReference`

- Contains information about the Large Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1LineageSubgraph`

- A subgraph of the overall lineage graph. Event edges connect Artifact and Execution nodes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1LinkJsonMetadata`

- A file, folder, site or other item in a first-party or third-party store, as its `.link.json` file in the workspace records it. A link file is this message as proto JSON with the field names below, e.g. `{"source_artifact_id":"1AbC","provider":"GOOGLE_DRIVE","artifact_type": "GOOGLE_DRIVE_FILE","uri":"https://drive.google.com/file/d/1AbC/view"}`. A link file may hold fields this message does not have; they are ignored. `path` and `update_time` are not part of a link file: the service sets both on a link it lists, from the link file it read the link from, and `AddArtifact` clears both from a request.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponse`

- Response message for A2ATaskRecordService.ListA2ATaskRecordEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponse`

- Response message for A2ATaskRecordService.ListA2ATaskRecords.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponse`

- Response message for ListA2aTaskEvents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListA2aTasksResponse`

- Response message for ListA2aTasks.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponse`

- Response message for AgentAnomalyDetectionService.ListAgentAnomalyDetectionScopes.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListAgentsResponse`

- Response message for AgentService.ListAgents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponse`

- Response to list analyzed invocations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponse`

- Response to list analyzed sessions.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseViewSummary`

- The view summary.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListAnnotationsResponse`

- Response message for DatasetService.ListAnnotations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListArtifactsResponse`

- Response message for MetadataService.ListArtifacts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponse`

- Response message for JobService.ListBatchPredictionJobs
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListCachedContentsResponse`

- Response with a list of CachedContents.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListCollaborativeProjectMemoriesResponse`

- Response message for CollaborativeProjectService.ListCollaborativeProjectMemories.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponse`

- Response message for CollaborativeProjectService.ListCollaborativeProjects.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListContextsResponse`

- Response message for MetadataService.ListContexts.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListCustomJobsResponse`

- Response message for JobService.ListCustomJobs
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ListDataItemsResponse`

- Response message for DatasetService.ListDataItems.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1GeminiPreferenceExample`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "completions": "array<GoogleCloudAiplatformV1beta1GeminiPreferenceExampleCompletion>",
  "contents": "array<GoogleCloudAiplatformV1beta1Content>"
}
```

### Example `GoogleCloudAiplatformV1beta1GeminiPreferenceExample` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "completions": [],
  "contents": []
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1GeminiPreferenceExample` fields

| Field | Type | Description |
|---|---|---|
| `completions` | `array<GoogleCloudAiplatformV1beta1GeminiPreferenceExampleCompletion>` | List of completions for a given prompt. |
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Multi-turn contents that represents the Prompt. |

### `GoogleCloudAiplatformV1beta1GeminiPreferenceExampleCompletion` fields

| Field | Type | Description |
|---|---|---|
| `completion` | GoogleCloudAiplatformV1beta1Content | Single turn completion for the given prompt. |
| `score` | number (float) | The score for the given completion. |

### `GoogleCloudAiplatformV1beta1GeminiRequestReadConfig` fields

| Field | Type | Description |
|---|---|---|
| `assembledRequestColumnName` | string | Optional. Column name in the dataset table that contains already fully assembled Gemini requests. |
| `templateConfig` | GoogleCloudAiplatformV1beta1GeminiTemplateConfig | Gemini request template with placeholders. |

### `GoogleCloudAiplatformV1beta1GeminiTemplateConfig` fields

| Field | Type | Description |
|---|---|---|
| `fieldMapping` | `map<string, string>` | Required. Map of template parameters to the columns in the dataset table. |
| `geminiExample` | GoogleCloudAiplatformV1beta1GeminiExample | Required. The template that will be used for assembling the request to use for downstream applications. |

### `GoogleCloudAiplatformV1beta1GenAiAdvancedFeaturesConfig` fields

| Field | Type | Description |
|---|---|---|
| `ragConfig` | GoogleCloudAiplatformV1beta1GenAiAdvancedFeaturesConfigRagConfig | Configuration for Retrieval Augmented Generation feature. |

### `GoogleCloudAiplatformV1beta1GenAiAdvancedFeaturesConfigRagConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableRag` | boolean | If true, enable Retrieval Augmented Generation in ChatCompletion request. Once enabled, the endpoint will be identified as GenAI endpoint and Arthedain router will be used. |

### `GoogleCloudAiplatformV1beta1GenerateAccessTokenRequest` fields

| Field | Type | Description |
|---|---|---|
| `vmToken` | string | Required. The VM identity token (a JWT) for authenticating the VM. https://cloud.google.com/compute/docs/instances/verifying-instance-identity |

### `GoogleCloudAiplatformV1beta1GenerateAccessTokenResponse` fields

| Field | Type | Description |
|---|---|---|
| `accessToken` | string | Short-lived access token string which may be used to access Google APIs. |
| `expiresIn` | integer (int32) | The time in seconds when the access token expires. Typically that's 3600. |
| `scope` | string | Space-separated list of scopes contained in the returned token. https://cloud.google.com/docs/authentication/token-types#access-contents |
| `tokenType` | string | Type of the returned access token (e.g. "Bearer"). It specifies how the token must be used. Bearer tokens may be used by any entity without proof of identity. |

### `GoogleCloudAiplatformV1beta1GenerateContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `cachedContent` | string | Optional. The name of the cached content used as context to serve the prediction. Note: only used in explicit caching, where users can have control over caching (e.g. what content to cache) and enjoy guaranteed cost savings. Format: `projects/{project}/locations/{location}/cachedContents/{cachedContent}` |
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Required. The content of the current conversation with the model. For single-turn queries, this is a single instance. For multi-turn queries, this is a repeated field that contains conversation history + latest request. |
| `continuationToken` | string (byte) | Optional. An opaque continuation token used to resume generation from a previous `GenerateContent` or `StreamGenerateContent` response that stopped with `finish_reason` set to `CONTINUATION`. |
| `generationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Optional. Generation config. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. It is used for billing and reporting only. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `modelArmorConfig` | GoogleCloudAiplatformV1beta1ModelArmorConfig | Optional. Settings for prompt and response sanitization using the Model Armor service. If supplied, safety_settings must not be supplied. |
| `outputConfig` | GoogleCloudAiplatformV1beta1GenerateContentRequestOutputConfig | Optional. Configuration for persisting output assets to external storage. |
| `safetySettings` | `array<GoogleCloudAiplatformV1beta1SafetySetting>` | Optional. Per request settings for blocking unsafe content. Enforced on GenerateContentResponse.candidates. |
| `systemInstruction` | GoogleCloudAiplatformV1beta1Content | Optional. The user provided system instructions for the model. Note: only text should be used in parts and content in each part will be in a separate paragraph. |
| `toolConfig` | GoogleCloudAiplatformV1beta1ToolConfig | Optional. Tool config. This config is shared for all tools provided in the request. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. A list of `Tools` the model may use to generate the next response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. |

### `GoogleCloudAiplatformV1beta1GenerateContentRequestOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `outputUriPrefix` | string | Optional. The Cloud Storage URI prefix or directory where generated media assets should be written (e.g. `gs://my-bucket/prefix/`). Supported URI schemes: `gs://`. When set, media bytes are written directly to this location and returned as `FileData` with a `file_uri` instead of raw inline bytes. |

### `GoogleCloudAiplatformV1beta1GenerateContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `candidates` | `array<GoogleCloudAiplatformV1beta1Candidate>` | Output only. Generated candidates. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the request is made to the server. |
| `modelVersion` | string | Output only. The model version used to generate the response. |
| `promptFeedback` | GoogleCloudAiplatformV1beta1GenerateContentResponsePromptFeedback | Output only. Content filter results for a prompt sent in the request. Note: Sent only in the first stream chunk. Only happens when no candidates were generated due to content violations. |
| `responseId` | string | Output only. response_id is used to identify each response. It is the encoding of the event_id. |
| `usageMetadata` | GoogleCloudAiplatformV1beta1GenerateContentResponseUsageMetadata | Usage metadata about the response(s). |

### `GoogleCloudAiplatformV1beta1GenerateContentResponsePromptFeedback` fields

| Field | Type | Description |
|---|---|---|
| `blockReason` | string enum | Output only. The reason why the prompt was blocked. Values: `BLOCKED_REASON_UNSPECIFIED`, `SAFETY`, `OTHER`, `BLOCKLIST`, `PROHIBITED_CONTENT`, `MODEL_ARMOR`, `IMAGE_SAFETY`, `JAILBREAK`. |
| `blockReasonMessage` | string | Output only. A readable message that explains the reason why the prompt was blocked. |
| `safetyRatings` | `array<GoogleCloudAiplatformV1beta1SafetyRating>` | Output only. A list of safety ratings for the prompt. There is one rating per category. |

### `GoogleCloudAiplatformV1beta1GenerateContentResponseUsageMetadata` fields

| Field | Type | Description |
|---|---|---|
| `cacheTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown of the token count for each modality in the cached content. |
| `cachedContentTokenCount` | integer (int32) | Output only. The number of tokens in the cached content that was used for this request. |
| `candidatesTokenCount` | integer (int32) | The total number of tokens in the generated candidates. |
| `candidatesTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown of the token count for each modality in the generated candidates. |
| `promptTokenCount` | integer (int32) | The total number of tokens in the prompt. This includes any text, images, or other media provided in the request. When `cached_content` is set, this also includes the number of tokens in the cached content. |
| `promptTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown of the token count for each modality in the prompt. |
| `thoughtsTokenCount` | integer (int32) | Output only. The number of tokens that were part of the model's generated "thoughts" output, if applicable. |
| `toolUsePromptTokenCount` | integer (int32) | Output only. The number of tokens in the results from tool executions, which are provided back to the model as input, if applicable. |
| `toolUsePromptTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown by modality of the token counts from the results of tool executions, which are provided back to the model as input. |
| `totalTokenCount` | integer (int32) | The total number of tokens for the entire request. This is the sum of `prompt_token_count`, `candidates_token_count`, `tool_use_prompt_token_count`, and `thoughts_token_count`. |
| `trafficType` | string enum | Output only. The traffic type for this request. Values: `TRAFFIC_TYPE_UNSPECIFIED`, `ON_DEMAND`, `ON_DEMAND_PRIORITY`, `ON_DEMAND_FLEX`, `ON_DEMAND_OFFPEAK`, `PROVISIONED_THROUGHPUT`. |

### `GoogleCloudAiplatformV1beta1GenerateFetchAccessTokenResponse` fields

| Field | Type | Description |
|---|---|---|
| `accessToken` | string | The OAuth 2.0 access token. |
| `expireTime` | string (google-datetime) | Token expiration time. This is always set |

### `GoogleCloudAiplatformV1beta1GenerateInstanceRubricsRequest` fields

| Field | Type | Description |
|---|---|---|
| `agentConfig` | GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfig | Optional. Agent configuration, required for agent-based rubric generation. |
| `allowCrossRegionModel` | boolean | Optional. Allows judge models to be called outside the data residency jurisdiction of the request location (for example, on the `global` endpoint). A jurisdiction is the boundary ML processing is guaranteed to stay in, such as the US for `us-central1`. The service picks where to call each judge model as follows: 1. Fully-qualified model name (`projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}`): called in `{location}`. If `{location}` is outside the request location's jurisdiction, this flag must be true or the request fails. 2. Gemini model given by ID, or chosen by the service (for example, for predefined metrics): called in the request location. If the model isn't served there, it's called on the jurisdiction's multi-region endpoint (`us` for `us-*` regions). If it isn't served in the jurisdiction either, it's called on the `global` endpoint when this flag is true; otherwise the request fails. 3. Partner model given by ID: called in the model's default region. If that region is outside the request location's jurisdiction, this flag must be true or the request fails. |
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Required. The prompt to generate rubrics from. For single-turn queries, this is a single instance. For multi-turn queries, this is a repeated field that contains conversation history + latest request. |
| `location` | string | Required. The resource name of the Location to generate rubrics from. Format: `projects/{project}/locations/{location}` |
| `metricResourceName` | string | Optional. The resource name of a registered metric. Rubric generation using predefined metric spec or LLMBasedMetricSpec is supported. If this field is set, the configuration provided in this field is used for rubric generation. The `predefined_rubric_generation_spec` and `rubric_generation_spec` fields will be ignored. |
| `predefinedRubricGenerationSpec` | GoogleCloudAiplatformV1beta1PredefinedMetricSpec | Optional. Specification for using the rubric generation configs of a pre-defined metric, e.g. "generic_quality_v1" and "instruction_following_v1". Some of the configs may be only used in rubric generation and not supporting evaluation, e.g. "fully_customized_generic_quality_v1". If this field is set, the `rubric_generation_spec` field will be ignored. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1beta1RubricGenerationSpec | Optional. Specification for how the rubrics should be generated. |

### `GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generatedRubrics` | `array<GoogleCloudAiplatformV1beta1Rubric>` | Output only. A list of generated rubrics. |

### `GoogleCloudAiplatformV1beta1GenerateLossClustersOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Generic operation metadata. |

### `GoogleCloudAiplatformV1beta1GenerateLossClustersRequest` fields

| Field | Type | Description |
|---|---|---|
| `configs` | `array<GoogleCloudAiplatformV1beta1LossAnalysisConfig>` | Required. Configuration for the analysis algorithm. Analysis for multiple metrics and multiple candidates could be specified. |
| `evaluationSet` | string | Reference to a persisted EvaluationSet. The service will read items from this set. |
| `inlineResults` | GoogleCloudAiplatformV1beta1GenerateLossClustersRequestEvaluationResultList | Inline evaluation results. Useful for ephemeral analysis in notebooks/SDKs where data isn't persisted. |

### `GoogleCloudAiplatformV1beta1GenerateLossClustersRequestEvaluationResultList` fields

| Field | Type | Description |
|---|---|---|
| `evaluationResults` | `array<GoogleCloudAiplatformV1beta1EvaluationResult>` | Required. The list of evaluation results to analyze. |

### `GoogleCloudAiplatformV1beta1GenerateLossClustersResponse` fields

| Field | Type | Description |
|---|---|---|
| `analysisTime` | string (google-datetime) | The timestamp when this analysis was completed. |
| `results` | `array<GoogleCloudAiplatformV1beta1LossAnalysisResult>` | The analysis results, one per config provided in the request. |

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowedTopics` | `array<GoogleCloudAiplatformV1beta1MemoryTopicId>` | Optional. Restricts memory generation to a subset of memory topics. |
| `directContentsSource` | GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectContentsSource | Defines a direct source of content as the source content from which to generate memories. |
| `directMemoriesSource` | GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectMemoriesSource | Defines a direct source of memories that should be uploaded to Memory Bank. This is similar to `CreateMemory`, but it allows for consolidation between these new memories and existing memories for the same scope. |
| `disableConsolidation` | boolean | Optional. If true, generated memories will not be consolidated with existing memories; all generated memories will be added as new memories regardless of whether they are duplicates of or contradictory to existing memories. By default, memory consolidation is enabled. |
| `disableMemoryRevisions` | boolean | Optional. If true, no revisions will be created for this request. |
| `metadata` | `map<string, GoogleCloudAiplatformV1beta1MemoryMetadataValue>` | Optional. User-provided metadata for the generated memories. This is not generated by Memory Bank. |
| `metadataMergeStrategy` | string enum | Optional. The strategy to use when applying metadata to existing memories. Values: `METADATA_MERGE_STRATEGY_UNSPECIFIED`, `OVERWRITE`, `MERGE`, `REQUIRE_EXACT_MATCH`. |
| `revisionExpireTime` | string (google-datetime) | Optional. Timestamp of when the revision is considered expired. If not set, the memory revision will be kept until manually deleted. |
| `revisionLabels` | `map<string, string>` | Optional. Labels to be applied to the generated memory revisions. For example, you can use this to label a revision with its data source. |
| `revisionTtl` | string (google-duration) | Optional. The TTL for the revision. The expiration time is computed: now + TTL. |
| `scope` | `map<string, string>` | Optional. The scope of the memories that should be generated. Memories will be consolidated across memories with the same scope. Must be provided unless the scope is defined in the source content. If `scope` is provided, it will override the scope defined in the source content. Scope values cannot contain the wildcard character '\*'. |
| `timeZone` | string | Optional. The time zone of the conversation or caller, used as the baseline for resolving relative time expressions (e.g., "yesterday") and formatting timestamps. If not set, "UTC" is used. Must be a valid IANA Time Zone Database name, e.g. "America/New_York". |
| `vertexSessionSource` | GoogleCloudAiplatformV1beta1GenerateMemoriesRequestVertexSessionSource | Defines a Vertex Session as the source content from which to generate memories. |

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectContentsSource` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectContentsSourceEvent>` | Required. The source content (i.e. chat history) to generate memories from. |

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectContentsSourceEvent` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1Content | Required. A single piece of content from which to generate memories. |

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectMemoriesSource` fields

| Field | Type | Description |
|---|---|---|
| `directMemories` | `array<GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectMemoriesSourceDirectMemory>` | Required. The direct memories to upload to Memory Bank. At most 5 direct memories are allowed per request. |

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestDirectMemoriesSourceDirectMemory` fields

| Field | Type | Description |
|---|---|---|
| `fact` | string | Required. The fact to consolidate with existing memories. |
| `topics` | `array<GoogleCloudAiplatformV1beta1MemoryTopicId>` | Optional. The topics that the consolidated memories should be associated with. |

### `GoogleCloudAiplatformV1beta1GenerateMemoriesRequestVertexSessionSource` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Optional. End time (exclusive) of the time range. If not set, the end time is unbounded. |
| `session` | string | Required. The resource name of the Session to generate memories for. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |
| `startTime` | string (google-datetime) | Optional. Time range to define which session events should be used to generate memories. Start time (inclusive) of the time range. If not set, the start time is unbounded. |

### `GoogleCloudAiplatformV1beta1GenerateSyntheticDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Required. The number of synthetic examples to generate. For this stateless API, you can generate up to 50 examples in a single request. |
| `examples` | `array<GoogleCloudAiplatformV1beta1SyntheticExample>` | Optional. A list of few-shot examples that help the model understand the desired style, tone, and format of the generated synthetic data. Providing these few-shot examples can significantly improve the quality and relevance of the output. |
| `outputFieldSpecs` | `array<GoogleCloudAiplatformV1beta1OutputFieldSpec>` | Required. Defines the schema of each synthetic example to be generated, defined by a list of fields. |
| `taskDescription` | GoogleCloudAiplatformV1beta1TaskDescriptionStrategy | Generates synthetic data based on a high-level description of the task or data you want. |

### `GoogleCloudAiplatformV1beta1GenerateSyntheticDataResponse` fields

| Field | Type | Description |
|---|---|---|
| `syntheticExamples` | `array<GoogleCloudAiplatformV1beta1SyntheticExample>` | A list of generated synthetic examples, each containing a complete synthetic data instance generated based on your request. |

### `GoogleCloudAiplatformV1beta1GenerateUserScenariosRequest` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `map<string, GoogleCloudAiplatformV1beta1AgentConfig>` | Optional. A map containing the static configurations for each agent in the system. Key: agent_id (matches the `author` field in events). Value: The static configuration of the agent. Required unless `gemini_agent_config` is set, in which case the agents map and `root_agent_id` are derived from the referenced Gemini Agent. |
| `allowCrossRegionModel` | boolean | Optional. Allows the scenario generation to use cross region models. When this flag is set, the service may route traffic to other regions if a model is unavailable in the current region (e.g., to a `global` endpoint). If a fully-qualified model endpoint resource name with a different region than the request location is provided elsewhere in the request, this flag must be set to true or the request will fail. |
| `geminiAgentConfig` | GoogleCloudAiplatformV1beta1GeminiAgentConfig | Optional. Config for a Gemini Agent to generate user scenarios for. |
| `rootAgentId` | string | Optional. The agent id to identify the root agent. Required unless `gemini_agent_config` is set, in which case it is derived from the referenced Gemini Agent. |
| `userScenarioGenerationConfig` | GoogleCloudAiplatformV1beta1UserScenarioGenerationConfig | Required. Configuration for generating user scenarios. |

### `GoogleCloudAiplatformV1beta1GenerateUserScenariosResponse` fields

| Field | Type | Description |
|---|---|---|
| `userScenarios` | `array<GoogleCloudAiplatformV1beta1UserScenario>` | The generated user scenarios used to simulate multi-turn agent running results and agent evaluation. |

### `GoogleCloudAiplatformV1beta1GenerateVideoResponse` fields

| Field | Type | Description |
|---|---|---|
| `generatedSamples` | `array<string>` | The cloud storage uris of the generated videos. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `raiMediaFilteredCount` | integer (int32) | Returns if any videos were filtered due to RAI policies. |
| `raiMediaFilteredReasons` | `array<string>` | Returns rai failure reasons if any. |
| `videos` | `array<GoogleCloudAiplatformV1beta1GenerateVideoResponseVideo>` | List of video bytes or Cloud Storage URIs of the generated videos. |

### `GoogleCloudAiplatformV1beta1GenerateVideoResponseVideo` fields

| Field | Type | Description |
|---|---|---|
| `bytesBase64Encoded` | string | Base64 encoded bytes string representing the video. |
| `gcsUri` | string | Cloud Storage URI where the generated video is written. |
| `mimeType` | string | The MIME type of the content of the video. - video/mp4 |

### `GoogleCloudAiplatformV1beta1GenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioTimestamp` | boolean | Optional. If enabled, audio timestamps will be included in the request to the model. This can be useful for synchronizing audio with other modalities in the response. |
| `audioTranscriptionConfig` | GoogleCloudAiplatformV1beta1AudioTranscriptionConfig | Optional. Configuration for audio transcription (speech recognition). |
| `candidateCount` | integer (int32) | Optional. The number of candidate responses to generate. A higher `candidate_count` can provide more options to choose from, but it also consumes more resources. This can be useful for generating a variety of responses and selecting the best one. |
| `enableAffectiveDialog` | boolean | Optional. If enabled, the model will detect emotions and adapt its responses accordingly. For example, if the model detects that the user is frustrated, it may provide a more empathetic response. |
| `frequencyPenalty` | number (float) | Optional. Penalizes tokens based on their frequency in the generated text. A positive value helps to reduce the repetition of words and phrases. Valid values can range from \[-2.0, 2.0\]. |
| `imageConfig` | GoogleCloudAiplatformV1beta1ImageConfig | Optional. Config for image generation features. Deprecated: Use `response_format.image` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description). |
| `logprobs` | integer (int32) | Optional. The number of top log probabilities to return for each token. This can be used to see which other tokens were considered likely candidates for a given position. A higher value will return more options, but it will also increase the size of the response. |
| `maxOutputTokens` | integer (int32) | Optional. The maximum number of tokens to generate in the response. A token is approximately four characters. The default value varies by model. This parameter can be used to control the length of the generated text and prevent overly long responses. |
| `mediaResolution` | string enum | Optional. The token resolution at which input media content is sampled. This is used to control the trade-off between the quality of the response and the number of tokens used to represent the media. A higher resolution allows the model to perceive more detail, which can lead to a more nuanced response, but it will also use more tokens. This does not affect the image dimensions sent to the model. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `MEDIA_RESOLUTION_LOW`, `MEDIA_RESOLUTION_MEDIUM`, `MEDIA_RESOLUTION_HIGH`. |
| `modelConfig` | GoogleCloudAiplatformV1beta1GenerationConfigModelConfig | Optional. Config for model selection. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `presencePenalty` | number (float) | Optional. Penalizes tokens that have already appeared in the generated text. A positive value encourages the model to generate more diverse and less repetitive text. Valid values can range from \[-2.0, 2.0\]. |
| `responseFormat` | `array<GoogleCloudAiplatformV1beta1ResponseFormat>` | Optional. New response format field for the model to configure output formatting and delivery. |
| `responseJsonSchema` | any | Optional. When this field is set, response_schema must be omitted and response_mime_type must be set to `application/json`. Deprecated: Use `response_format` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description). |
| `responseLogprobs` | boolean | Optional. If set to true, the log probabilities of the output tokens are returned. Log probabilities are the logarithm of the probability of a token appearing in the output. A higher log probability means the token is more likely to be generated. This can be useful for analyzing the model's confidence in its own output and for debugging. |
| `responseMimeType` | string | Optional. The IANA standard MIME type of the response. The model will generate output that conforms to this MIME type. Supported values include 'text/plain' (default) and 'application/json'. The model needs to be prompted to output the appropriate response type, otherwise the behavior is undefined. Deprecated: Use `response_format` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description). |
| `responseModalities` | `array<string enum>` | Optional. The modalities of the response. The model will generate a response that includes all the specified modalities. For example, if this is set to `[TEXT, IMAGE]`, the response will include both text and an image. Values: `MODALITY_UNSPECIFIED`, `TEXT`, `IMAGE`, `AUDIO`, `VIDEO`. |
| `responseSchema` | GoogleCloudAiplatformV1beta1Schema | Optional. Lets you to specify a schema for the model's response, ensuring that the output conforms to a particular structure. This is useful for generating structured data such as JSON. The schema is a subset of the OpenAPI 3.0 schema object (https://spec.openapis.org/oas/v3.0.3#schema) object. When this field is set, you must also set the `response_mime_type` to `application/json`. Deprecated: Use `response_format` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description). |
| `routingConfig` | GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfig | Optional. Routing configuration. |
| `seed` | integer (int32) | Optional. A seed for the random number generator. By setting a seed, you can make the model's output mostly deterministic. For a given prompt and parameters (like temperature, top_p, etc.), the model will produce the same response every time. However, it's not a guaranteed absolute deterministic behavior. This is different from parameters like `temperature`, which control the \*level\* of randomness. `seed` ensures that the "random" choices the model makes are the same on every run, making it essential for testing and ensuring reproducible results. |
| `speechConfig` | GoogleCloudAiplatformV1beta1SpeechConfig | Optional. The speech generation config. |
| `stopSequences` | `array<string>` | Optional. A list of character sequences that will stop the model from generating further tokens. If a stop sequence is generated, the output will end at that point. This is useful for controlling the length and structure of the output. For example, you can use \["\n", "###"\] to stop generation at a new line or a specific marker. |
| `temperature` | number (float) | Optional. Controls the randomness of the output. A higher temperature results in more creative and diverse responses, while a lower temperature makes the output more predictable and focused. The valid range is (0.0, 2.0\]. |
| `thinkingConfig` | GoogleCloudAiplatformV1beta1GenerationConfigThinkingConfig | Optional. Configuration for thinking features. An error will be returned if this field is set for models that don't support thinking. |
| `topK` | number (float) | Optional. Specifies the top-k sampling threshold. The model considers only the top k most probable tokens for the next token. This can be useful for generating more coherent and less random text. For example, a `top_k` of 40 means the model will choose the next word from the 40 most likely words. |
| `topP` | number (float) | Optional. Specifies the nucleus sampling threshold. The model considers only the smallest set of tokens whose cumulative probability is at least `top_p`. This helps generate more diverse and less repetitive responses. For example, a `top_p` of 0.9 means the model considers tokens until the cumulative probability of the tokens to select from reaches 0.9. It's recommended to adjust either temperature or `top_p`, but not both. |
| `translationConfig` | GoogleCloudAiplatformV1beta1TranslationConfig | Optional. Config for translation. |

### `GoogleCloudAiplatformV1beta1GenerationConfigModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `featureSelectionPreference` | string enum | Required. Feature selection preference. Values: `FEATURE_SELECTION_PREFERENCE_UNSPECIFIED`, `PRIORITIZE_QUALITY`, `BALANCED`, `PRIORITIZE_COST`. |

### `GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoMode` | GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfigAutoRoutingMode | In this mode, the model is selected automatically based on the content of the request. |
| `manualMode` | GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfigManualRoutingMode | In this mode, the model is specified manually. |

### `GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfigAutoRoutingMode` fields

| Field | Type | Description |
|---|---|---|
| `modelRoutingPreference` | string enum | The model routing preference. Values: `UNKNOWN`, `PRIORITIZE_QUALITY`, `BALANCED`, `PRIORITIZE_COST`. |

### `GoogleCloudAiplatformV1beta1GenerationConfigRoutingConfigManualRoutingMode` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | The name of the model to use. Only public LLM models are accepted. |

### `GoogleCloudAiplatformV1beta1GenerationConfigThinkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeThoughts` | boolean | Optional. If true, the model will include its thoughts in the response. "Thoughts" are the intermediate steps the model takes to arrive at the final response. They can provide insights into the model's reasoning process and help with debugging. If this is true, thoughts are returned only when available. |
| `thinkingBudget` | integer (int32) | Optional. The token budget for the model's thinking process. The model will make a best effort to stay within this budget. This can be used to control the trade-off between response quality and latency. |
| `thinkingLevel` | string enum | Optional. The number of thoughts tokens that the model should generate. Values: `THINKING_LEVEL_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `MINIMAL`, `XHIGH`. |

### `GoogleCloudAiplatformV1beta1GenericOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the operation was created. |
| `partialFailures` | `array<GoogleRpcStatus>` | Output only. Partial failures encountered. E.g. single files that couldn't be read. This field should never exceed 20 entries. Status details field will contain standard Google Cloud error details. |
| `updateTime` | string (google-datetime) | Output only. Time when the operation was updated for the last time. If the operation has finished (successfully or not), this is the finish time. |

### `GoogleCloudAiplatformV1beta1GenieSource` fields

| Field | Type | Description |
|---|---|---|
| `baseModelUri` | string | Required. The public base model URI. |

### `GoogleCloudAiplatformV1beta1Goal` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. A human-readable title specifiable to the goal. |
| `id` | string | Output only. Server-assigned identifier, stable across the goal's lifetime. |
| `spec` | string | Required. The goal's objective. This is the "goal" and what the agent should pursue. |
| `state` | string enum | Output only. The goal's state. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `SUCCEEDED`, `FAILED`, `DROPPED`. |
| `verifiers` | `array<GoogleCloudAiplatformV1beta1Verifier>` | Optional. The verifier(s) that judge whether this goal is achieved. When all `required` verifiers pass, the goal will be marked `SUCCEEDED` in its `state`. If empty, the work is still checked against criteria written from the goal's `spec`, but the goal stays `ACTIVE`; add a required `auto_verification` to have it complete. |

### `GoogleCloudAiplatformV1beta1GoogleDriveSource` fields

| Field | Type | Description |
|---|---|---|
| `resourceIds` | `array<GoogleCloudAiplatformV1beta1GoogleDriveSourceResourceId>` | Required. Google Drive resource IDs. |

### `GoogleCloudAiplatformV1beta1GoogleDriveSourceResourceId` fields

| Field | Type | Description |
|---|---|---|
| `resourceId` | string | Required. The ID of the Google Drive resource. |
| `resourceType` | string enum | Required. The type of the Google Drive resource. Values: `RESOURCE_TYPE_UNSPECIFIED`, `RESOURCE_TYPE_FILE`, `RESOURCE_TYPE_FOLDER`. |

### `GoogleCloudAiplatformV1beta1GoogleMaps` fields

| Field | Type | Description |
|---|---|---|
| `enableWidget` | boolean | Optional. Deprecated: The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and no longer has any effect once removed. If true, include the widget context token in the response. |
| `groundingTypes` | GoogleCloudAiplatformV1beta1GoogleMapsGroundingTypes | Optional. Specifies the types of Google Maps grounding to enable. Defaults to `places` when unset, and to `places` and `routing` for Gemini 4 and later models. When set, only the listed types are enabled; for example, setting only `places` disables routing. |

### `GoogleCloudAiplatformV1beta1GoogleMapsGroundingTypes` fields

| Field | Type | Description |
|---|---|---|
| `places` | GoogleCloudAiplatformV1beta1GoogleMapsPlaces | Optional. Enables grounding with Google Maps Places. This is the default grounding type when no `GroundingTypes` are specified. |
| `routing` | GoogleCloudAiplatformV1beta1GoogleMapsRouting | Optional. Enables grounding with Google Maps Routing APIs (ComputeRoutes and SearchAlongRoute). Also enabled by default for Gemini 4 and later models when no `GroundingTypes` are specified. |

### `GoogleCloudAiplatformV1beta1GoogleSearchRetrieval` fields

| Field | Type | Description |
|---|---|---|
| `dynamicRetrievalConfig` | GoogleCloudAiplatformV1beta1DynamicRetrievalConfig | Specifies the dynamic retrieval configuration for the given source. |

### `GoogleCloudAiplatformV1beta1GroundednessInput` fields

| Field | Type | Description |
|---|---|---|
| `instance` | GoogleCloudAiplatformV1beta1GroundednessInstance | Required. Groundedness instance. |
| `metricSpec` | GoogleCloudAiplatformV1beta1GroundednessSpec | Required. Spec for groundedness metric. |

### `GoogleCloudAiplatformV1beta1GroundednessInstance` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Required. Background information provided in context used to compare against the prediction. |
| `prediction` | string | Required. Output of the evaluated model. |

### `GoogleCloudAiplatformV1beta1GroundednessResult` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. Confidence for groundedness score. |
| `explanation` | string | Output only. Explanation for groundedness score. |
| `score` | number (float) | Output only. Groundedness score. |

### `GoogleCloudAiplatformV1beta1GroundednessSpec` fields

| Field | Type | Description |
|---|---|---|
| `version` | integer (int32) | Optional. Which version to use for evaluation. |

### `GoogleCloudAiplatformV1beta1GroundingChunk` fields

| Field | Type | Description |
|---|---|---|
| `image` | GoogleCloudAiplatformV1beta1GroundingChunkImage | A grounding chunk from an image search result. See the `Image` message for details. |
| `maps` | GoogleCloudAiplatformV1beta1GroundingChunkMaps | A grounding chunk from Google Maps. See the `Maps` message for details. |
| `retrievedContext` | GoogleCloudAiplatformV1beta1GroundingChunkRetrievedContext | A grounding chunk from a data source retrieved by a retrieval tool, such as Vertex AI Search. See the `RetrievedContext` message for details |
| `web` | GoogleCloudAiplatformV1beta1GroundingChunkWeb | A grounding chunk from a web page, typically from Google Search. See the `Web` message for details. |

### `GoogleCloudAiplatformV1beta1GroundingChunkImage` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | The domain of the image search result page. |
| `imageUri` | string | The URI of the image. |
| `sourceUri` | string | The URI of the image search result page. |
| `title` | string | The title of the image search result page. |

### `GoogleCloudAiplatformV1beta1GroundingChunkMaps` fields

| Field | Type | Description |
|---|---|---|
| `placeAnswerSources` | GoogleCloudAiplatformV1beta1GroundingChunkMapsPlaceAnswerSources | The sources that were used to generate the place answer. This includes review snippets and photos that were used to generate the answer, as well as URIs to flag content. |
| `placeId` | string | This Place's resource name, in `places/{place_id}` format. This can be used to look up the place in the Google Maps API. |
| `route` | GoogleCloudAiplatformV1beta1GroundingChunkMapsRoute | Output only. Route information. |
| `text` | string | The text of the place answer. |
| `title` | string | The title of the place. |
| `uri` | string | The URI of the place. |

### `GoogleCloudAiplatformV1beta1GroundingChunkMapsPlaceAnswerSources` fields

| Field | Type | Description |
|---|---|---|
| `reviewSnippets` | `array<GoogleCloudAiplatformV1beta1GroundingChunkMapsPlaceAnswerSourcesReviewSnippet>` | Snippets of reviews that were used to generate the answer. |

### `GoogleCloudAiplatformV1beta1GroundingChunkMapsPlaceAnswerSourcesReviewSnippet` fields

| Field | Type | Description |
|---|---|---|
| `googleMapsUri` | string | A link to show the review on Google Maps. |
| `reviewId` | string | The ID of the review that is being referenced. |
| `title` | string | The title of the review. |

### `GoogleCloudAiplatformV1beta1GroundingChunkMapsRoute` fields

| Field | Type | Description |
|---|---|---|
| `distanceMeters` | integer (int32) | The total distance of the route, in meters. |
| `duration` | string (google-duration) | The total duration of the route. |
| `encodedPolyline` | string | An encoded polyline of the route. See https://developers.google.com/maps/documentation/utilities/polylinealgorithm |

### `GoogleCloudAiplatformV1beta1GroundingChunkRetrievedContext` fields

| Field | Type | Description |
|---|---|---|
| `documentName` | string | Output only. The full resource name of the referenced Vertex AI Search document. This is used to identify the specific document that was retrieved. The format is `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. |
| `ragChunk` | GoogleCloudAiplatformV1beta1RagChunk | Additional context for a Retrieval-Augmented Generation (RAG) retrieval result. This is populated only when the RAG retrieval tool is used. |
| `text` | string | The content of the retrieved data source. |
| `title` | string | The title of the retrieved data source. |
| `uri` | string | The URI of the retrieved data source. |

### `GoogleCloudAiplatformV1beta1GroundingChunkWeb` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | The domain of the web page that contains the evidence. This can be used to filter out low-quality sources. |
| `title` | string | The title of the web page that contains the evidence. |
| `uri` | string | The URI of the web page that contains the evidence. |

### `GoogleCloudAiplatformV1beta1GroundingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `googleMapsWidgetContextToken` | string | Optional. Output only. Deprecated: The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and will no longer be populated once removed. A token that can be used to render a Google Maps widget with the contextual data. This field is populated only when the grounding source is Google Maps. |
| `groundingChunks` | `array<GoogleCloudAiplatformV1beta1GroundingChunk>` | A list of supporting references retrieved from the grounding source. This field is populated when the grounding source is Google Search, Vertex AI Search, or Google Maps. |
| `groundingSupports` | `array<GoogleCloudAiplatformV1beta1GroundingSupport>` | Optional. A list of grounding supports that connect the generated content to the grounding chunks. This field is populated when the grounding source is Google Search or Vertex AI Search. |
| `imageSearchQueries` | `array<string>` | Optional. The image search queries that were used to generate the content. This field is populated only when the grounding source is Google Search with the Image Search search_type enabled. |
| `retrievalMetadata` | GoogleCloudAiplatformV1beta1RetrievalMetadata | Optional. Output only. Metadata related to the retrieval grounding source. |
| `retrievalQueries` | `array<string>` | Optional. The queries that were executed by the retrieval tools. This field is populated only when the grounding source is a retrieval tool, such as Vertex AI Search. |
| `searchEntryPoint` | GoogleCloudAiplatformV1beta1SearchEntryPoint | Optional. A web search entry point that can be used to display search results. This field is populated only when the grounding source is Google Search. |
| `sourceFlaggingUris` | `array<GoogleCloudAiplatformV1beta1GroundingMetadataSourceFlaggingUri>` | Optional. Output only. A list of URIs that can be used to flag a place or review for inappropriate content. This field is populated only when the grounding source is Google Maps. |
| `webSearchQueries` | `array<string>` | Optional. The web search queries that were used to generate the content. This field is populated only when the grounding source is Google Search. |

### `GoogleCloudAiplatformV1beta1GroundingMetadataSourceFlaggingUri` fields

| Field | Type | Description |
|---|---|---|
| `flagContentUri` | string | The URI that can be used to flag the content. |
| `sourceId` | string | The ID of the place or review. |

### `GoogleCloudAiplatformV1beta1GroundingSupport` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScores` | `array<number (float)>` | The confidence scores for the support references. This list is parallel to the `grounding_chunk_indices` list. A score is a value between 0.0 and 1.0, with a higher score indicating a higher confidence that the reference supports the claim. For Gemini 2.0 and before, this list has the same size as `grounding_chunk_indices`. For Gemini 2.5 and later, this list is empty and should be ignored. |
| `groundingChunkIndices` | `array<integer (int32)>` | A list of indices into the `grounding_chunks` field of the `GroundingMetadata` message. These indices specify which grounding chunks support the claim made in the content segment. For example, if this field has the values `[1, 3]`, it means that `grounding_chunks[1]` and `grounding_chunks[3]` are the sources for the claim in the content segment. |
| `renderedParts` | `array<integer (int32)>` | Indices into the `rendered_parts` field of the `GroundingMetadata` message. These indices specify which rendered parts are associated with this support message. |
| `segment` | GoogleCloudAiplatformV1beta1Segment | The content segment that this support message applies to. |

### `GoogleCloudAiplatformV1beta1HarborDataset` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Optional. The GCS folder containing the Harbor dataset, e.g. "gs://BUCKET/PATH". |

### `GoogleCloudAiplatformV1beta1HarborRunConfig` fields

| Field | Type | Description |
|---|---|---|
| `batchJobConfig` | GoogleCloudAiplatformV1beta1HarborRunConfigBatchJobConfig | Optional. Configuration for the VM. |
| `codingAgent` | GoogleCloudAiplatformV1beta1HarborRunConfigCodingAgent | The coding agent to run. |

### `GoogleCloudAiplatformV1beta1HarborRunConfigBatchJobConfig` fields

| Field | Type | Description |
|---|---|---|
| `networkSpec` | GoogleCloudAiplatformV1beta1NetworkSpec | Optional. Network settings for the VM. If unset, the VM uses the project's default network with an external IP address, so it can reach Google APIs and the internet. To turn off internet access, set a network and a subnetwork that has Private Google Access, so that the VM can still reach Cloud Storage, Artifact Registry, and Vertex AI. |

### `GoogleCloudAiplatformV1beta1HarborRunConfigCodingAgent` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | The coding agent to run, e.g. "antigravity-cli". |
| `agentModel` | string | Required. The Vertex AI model the coding agent calls. Accepts the full Vertex AI model resource name of the form projects/{project}/locations/{location}/publishers/{publisher}/models/{model} The supported models include: \* Publisher `google`: `gemini-4-hydrogen`, `gemini-4-carbon`, `gemini-4-argon`, and `gemini-3.8-flash`, etc. \* Publisher `anthropic`: `claude-opus-5-5` and `claude-sonnet-5-5`. To use a Claude model, enable it in Model Garden for the project of the evaluation run. If the model is not supported, the evaluation run is not created. The error lists the supported models. |
| `agentModelConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Required. Generation settings of the model that the coding agent calls. For a model that does not accept a thinking level, set an empty `agent_model_config`. Only `thinking_config.thinking_level` is supported. The models `gemini-4-carbon`, `gemini-4-argon`, `gemini-3.8-flash`, `claude-opus-5-5`, and `claude-sonnet-5-5` accept `LOW`, `MEDIUM`, and `HIGH`. The model `gemini-4-hydrogen` accepts `LOW`, `MEDIUM`, `HIGH`, and `XHIGH`. Set a level that the model accepts, or no level for a model that does not accept a level. Otherwise, the evaluation run is not created. The error lists the levels that the model accepts. |

### `GoogleCloudAiplatformV1beta1HarborTask` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Required. Harbor dataset name this task belongs to, in `org/name` format without a version, e.g. "my-org/swebench-verified". |
| `gcsUri` | string | The GCS folder containing the Harbor task, e.g. "gs://BUCKET/PATH". |
| `task` | string | Required. The Harbor task name, e.g. "django__django-15098". |

### `GoogleCloudAiplatformV1beta1HyperparameterTuningJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the HyperparameterTuningJob was created. |
| `displayName` | string | Required. The display name of the HyperparameterTuningJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key options for a HyperparameterTuningJob. If this is set, then all resources created by the HyperparameterTuningJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the HyperparameterTuningJob entered any of the following states: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when job's state is JOB_STATE_FAILED or JOB_STATE_CANCELLED. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize HyperparameterTuningJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `maxFailedTrialCount` | integer (int32) | The number of failed Trials that need to be seen before failing the HyperparameterTuningJob. If set to 0, Vertex AI decides how many Trials must fail before the whole job fails. |
| `maxTrialCount` | integer (int32) | Required. The desired total number of Trials. |
| `name` | string | Output only. Resource name of the HyperparameterTuningJob. |
| `parallelTrialCount` | integer (int32) | Required. The desired number of Trials to run in parallel. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `startTime` | string (google-datetime) | Output only. Time when the HyperparameterTuningJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `studySpec` | GoogleCloudAiplatformV1beta1StudySpec | Required. Study configuration of the HyperparameterTuningJob. |
| `trialJobSpec` | GoogleCloudAiplatformV1beta1CustomJobSpec | Required. The spec of a trial job. The same spec applies to the CustomJobs created in all the trials. |
| `trials` | `array<GoogleCloudAiplatformV1beta1Trial>` | Output only. Trials of the HyperparameterTuningJob. |
| `updateTime` | string (google-datetime) | Output only. Time when the HyperparameterTuningJob was most recently updated. |

### `GoogleCloudAiplatformV1beta1IceCandidate` fields

| Field | Type | Description |
|---|---|---|
| `candidate` | string | Required. The candidate attribute, e.g. "candidate:1 1 udp 41885439 203.0.113.7 3478 typ relay raddr 0.0.0.0 ...". |
| `sdpMLineIndex` | integer (int32) | Optional. The index of the media description the candidate belongs to. |
| `sdpMid` | string | Optional. The identification tag (`a=mid`) of the media description the candidate belongs to. |

### `GoogleCloudAiplatformV1beta1IceServer` fields

| Field | Type | Description |
|---|---|---|
| `credential` | string | A short-lived TURN credential. Empty for a STUN server. |
| `uris` | `array<string>` | The server's URIs, e.g. "turn:turn.example.com:3478?transport=udp". The client passes them to its RTCPeerConnection as `urls`. |
| `username` | string | A short-lived TURN username. Empty for a STUN server. |

### `GoogleCloudAiplatformV1beta1IdMatcher` fields

| Field | Type | Description |
|---|---|---|
| `ids` | `array<string>` | Required. The following are accepted as `ids`: \* A single-element list containing only `*`, which selects all Features in the target EntityType, or \* A list containing only Feature IDs, which selects only Features with those IDs in the target EntityType. |

### `GoogleCloudAiplatformV1beta1ImageConfig` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string | Optional. The desired aspect ratio for the generated images. The following aspect ratios are supported: "1:1" "2:3", "3:2" "3:4", "4:3" "4:5", "5:4" "9:16", "16:9" "21:9" |
| `imageOutputOptions` | GoogleCloudAiplatformV1beta1ImageConfigImageOutputOptions | Optional. The image output format for generated images. |
| `imageSize` | string | Optional. Specifies the size of generated images. Supported values are `1K`, `2K`, `4K`. If not specified, the model will use default value `1K`. |
| `personGeneration` | string enum | Optional. Controls whether the model can generate people. Values: `PERSON_GENERATION_UNSPECIFIED`, `ALLOW_ALL`, `ALLOW_ADULT`, `ALLOW_NONE`. |
| `prominentPeople` | string enum | Optional. Controls whether prominent people (celebrities) generation is allowed. If used with personGeneration, personGeneration enum would take precedence. For instance, if ALLOW_NONE is set, all person generation would be blocked. If this field is unspecified, the default behavior is to allow prominent people. Values: `PROMINENT_PEOPLE_UNSPECIFIED`, `ALLOW_PROMINENT_PEOPLE`, `BLOCK_PROMINENT_PEOPLE`. |

### `GoogleCloudAiplatformV1beta1ImageConfigImageOutputOptions` fields

| Field | Type | Description |
|---|---|---|
| `compressionQuality` | integer (int32) | Optional. The compression quality of the output image. |
| `mimeType` | string | Optional. The image format that the output should be saved as. |

### `GoogleCloudAiplatformV1beta1ImageResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string enum | Optional. The aspect ratio for the image output. Values: `ASPECT_RATIO_UNSPECIFIED`, `ASPECT_RATIO_ONE_BY_ONE`, `ASPECT_RATIO_TWO_BY_THREE`, `ASPECT_RATIO_THREE_BY_TWO`, `ASPECT_RATIO_THREE_BY_FOUR`, `ASPECT_RATIO_FOUR_BY_THREE`, `ASPECT_RATIO_FOUR_BY_FIVE`, `ASPECT_RATIO_FIVE_BY_FOUR`, `ASPECT_RATIO_NINE_BY_SIXTEEN`, `ASPECT_RATIO_SIXTEEN_BY_NINE`, `ASPECT_RATIO_TWENTY_ONE_BY_NINE`, `ASPECT_RATIO_ONE_BY_EIGHT`, `ASPECT_RATIO_EIGHT_BY_ONE`, `ASPECT_RATIO_ONE_BY_FOUR`, `ASPECT_RATIO_FOUR_BY_ONE`. |
| `delivery` | string enum | Optional. Delivery mode for the generated content. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `imageSize` | string enum | Optional. The size of the image output. Values: `IMAGE_SIZE_UNSPECIFIED`, `IMAGE_SIZE_FIVE_TWELVE`, `IMAGE_SIZE_ONE_K`, `IMAGE_SIZE_TWO_K`, `IMAGE_SIZE_FOUR_K`. |
| `mimeType` | string enum | Optional. The MIME type of the image output. Values: `MIME_TYPE_UNSPECIFIED`, `IMAGE_JPEG`. |

### `GoogleCloudAiplatformV1beta1ImportDataConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationLabels` | `map<string, string>` | Labels that will be applied to newly imported Annotations. If two Annotations are identical, one of them will be deduped. Two Annotations are considered identical if their payload, payload_schema_uri and all of their labels are the same. These labels will be overridden by Annotation labels specified inside index file referenced by import_schema_uri, e.g. jsonl file. |
| `dataItemLabels` | `map<string, string>` | Labels that will be applied to newly imported DataItems. If an identical DataItem as one being imported already exists in the Dataset, then these labels will be appended to these of the already existing one, and if labels with identical key is imported before, the old label value will be overwritten. If two DataItems are identical in the same import data operation, the labels will be combined and if key collision happens in this case, one of the values will be picked randomly. Two DataItems are considered identical if their content bytes are identical (e.g. image bytes or pdf bytes). These labels will be overridden by Annotation labels specified inside index file referenced by import_schema_uri, e.g. jsonl file. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | The Google Cloud Storage location for the input content. |
| `importSchemaUri` | string | Required. Points to a YAML file stored on Google Cloud Storage describing the import format. Validation will be done against the schema. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). |

### `GoogleCloudAiplatformV1beta1ImportDataOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1ImportDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `importConfigs` | `array<GoogleCloudAiplatformV1beta1ImportDataConfig>` | Required. The desired input locations. The contents of all input locations will be imported in one batch. |

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequest` fields

| Field | Type | Description |
|---|---|---|
| `agentEngineSource` | GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestAgentEngineSource | Source for loading Agent Engine sessions. |
| `bigquerySource` | GoogleCloudAiplatformV1beta1BigQueryRequestSet | BigQuery source with column mappings. |
| `cloudTraceSource` | GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestCloudTraceSource | Source for loading data directly from Cloud Trace. |
| `evaluationSet` | GoogleCloudAiplatformV1beta1EvaluationSet | Required. The EvaluationSet to create. Used to specify 'display_name' and 'metadata'. The 'evaluation_items' field is ignored and populated by the import process. |
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Optional. The Cloud Storage location where the resulting EvaluationItem payloads will be stored. Required for every source except `harbor_dataset`, which must not set it. |
| `gcsSource` | GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestGcsSource | Google Cloud Storage location. |
| `harborDataset` | GoogleCloudAiplatformV1beta1HarborDataset | A Harbor dataset source. `gcs_destination` must not be set. |
| `importMode` | string enum | Optional. If set, `evaluation_set.name` selects an existing EvaluationSet to import into, and its other fields are ignored. Values: `IMPORT_MODE_UNSPECIFIED`, `OVERWRITE`. |
| `inlineSource` | GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestInlineSource | Inline source for small payloads (< 4MB). |
| `interactionsSource` | GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestInteractionsSource | Optional. Source for importing Interactions API interactions. |

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestAgentEngineSource` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Required. Location for the Agent Engine sessions. |
| `projectId` | string | Required. Project ID for the Agent Engine sessions. |
| `reasoningEngineId` | string | Required. Reasoning Engine ID for the Agent Engine sessions. |
| `sessionIds` | `array<string>` | Required. Session IDs for the Agent Engine sessions to retrieve. |

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestCloudTraceSource` fields

| Field | Type | Description |
|---|---|---|
| `agentResource` | string | Optional. Restricts the imported spans to a single agent. Accepts either of two forms, matching `OnlineEvaluator.agent_resource`: \* a project-scoped resource name, matched against the `cloud.resource_id` resource attribute that Vertex AI Agent Engine agents are stamped with; \* an Agent Registry agent URN, matched against the `gen_ai.main_agent.id` resource attribute that agents on GKE, and any other runtime that stamps it, are identified by. Scopes `session_ids` selection only. Traces named explicitly in `trace_ids` are imported as given and are NOT filtered by this field, because the caller has already identified them. Setting this field with only `trace_ids` therefore has no effect. When unset, spans are selected by session or trace ID alone. That is the pre-existing behavior and it remains the correct one for a session whose agents run in several deployments, because each deployment stamps its own `gen_ai.main_agent.id` and filtering on one of them would silently truncate the trajectory. |
| `projectId` | string | Required. Project ID for the Cloud Trace. |
| `sessionIds` | `array<string>` | Optional. Session IDs to import traces for. If both trace_ids and session_ids are specified, the union of the two will be imported. |
| `traceIds` | `array<string>` | Optional. Trace IDs to import. |

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Required. The Cloud Storage location of the input data. |
| `importSchemaConfig` | GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestImportSchemaConfig | Required. Schema configuration for the input data. |

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestImportSchemaConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataFormat` | string enum | Required. The format of the input data. Values: `DATA_FORMAT_UNSPECIFIED`, `OTEL_PROTO`, `OTEL_JSON`, `JSONL`. |
| `dataFormatVersion` | string | Optional. Version of the data format. |

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Required. The content of the inline data. |
| `importSchemaConfig` | GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestImportSchemaConfig | Required. Schema configuration for the inline data. |

### `GoogleCloudAiplatformV1beta1ImportEvaluationSetRequestInteractionsSource` fields

| Field | Type | Description |
|---|---|---|
| `geminiAgentConfig` | GoogleCloudAiplatformV1beta1GeminiAgentConfig | Optional. Gemini Agent (Vertex AI Agent resource). |
| `interactions` | `array<string>` | Required. The interactions to import. Format: `projects/{project}/locations/{location}/interactions/{interaction}`. |

### `GoogleCloudAiplatformV1beta1ImportExtensionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `blockingOperationIds` | `array<string (int64)>` | List of ImportFeatureValues operations running under a single EntityType that are blocking this operation. |
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Featurestore import Feature values. |
| `importedEntityCount` | string (int64) | Number of entities that have been imported by the operation. |
| `importedFeatureValueCount` | string (int64) | Number of Feature values that have been imported by the operation. |
| `invalidRowCount` | string (int64) | The number of rows in input source that weren't imported due to either \* Not having any featureValues. \* Having a null entityId. \* Having a null timestamp. \* Not being parsable (applicable for CSV sources). |
| `sourceUris` | `array<string>` | The source URI from where Feature values are imported. |
| `timestampOutsideRetentionRowsCount` | string (int64) | The number rows that weren't ingested due to having timestamps outside the retention boundary. |

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `avroSource` | GoogleCloudAiplatformV1beta1AvroSource | — |
| `bigquerySource` | GoogleCloudAiplatformV1beta1BigQuerySource | — |
| `csvSource` | GoogleCloudAiplatformV1beta1CsvSource | — |
| `disableIngestionAnalysis` | boolean | If true, API doesn't start ingestion analysis pipeline. |
| `disableOnlineServing` | boolean | If set, data will not be imported for online serving. This is typically used for backfilling, where Feature generation timestamps are not in the timestamp range needed for online serving. |
| `entityIdField` | string | Source column that holds entity IDs. If not provided, entity IDs are extracted from the column named entity_id. |
| `featureSpecs` | `array<GoogleCloudAiplatformV1beta1ImportFeatureValuesRequestFeatureSpec>` | Required. Specifications defining which Feature values to import from the entity. The request fails if no feature_specs are provided, and having multiple feature_specs for one Feature is not allowed. |
| `featureTime` | string (google-datetime) | Single Feature timestamp for all entities being imported. The timestamp must not have higher than millisecond precision. |
| `featureTimeField` | string | Source column that holds the Feature timestamp for all Feature values in each entity. |
| `workerCount` | integer (int32) | Specifies the number of workers that are used to write data to the Featurestore. Consider the online serving capacity that you require to achieve the desired import throughput without interfering with online serving. The value must be positive, and less than or equal to 100. If not set, defaults to using 1 worker. The low count ensures minimal impact on online serving performance. |

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesRequestFeatureSpec` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. ID of the Feature to import values of. This Feature must exist in the target EntityType, or the request will fail. |
| `sourceField` | string | Source column to get the Feature values from. If not set, uses the column with the same name as the Feature ID. |

### `GoogleCloudAiplatformV1beta1ImportFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `importedEntityCount` | string (int64) | Number of entities that have been imported by the operation. |
| `importedFeatureValueCount` | string (int64) | Number of Feature values that have been imported by the operation. |
| `invalidRowCount` | string (int64) | The number of rows in input source that weren't imported due to either \* Not having any featureValues. \* Having a null entityId. \* Having a null timestamp. \* Not being parsable (applicable for CSV sources). |
| `timestampOutsideRetentionRowsCount` | string (int64) | The number rows that weren't ingested due to having feature timestamps outside the retention boundary. |

### `GoogleCloudAiplatformV1beta1ImportIndexRequest` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfig | Required. Configuration for importing data from an external source. |
| `isCompleteOverwrite` | boolean | Optional. If true, completely replace existing index data. Must be true for streaming update indexes. |

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigQuerySourceConfig` | GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigBigQuerySourceConfig | Configuration for importing data from a BigQuery table. |

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigBigQuerySourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `datapointFieldMapping` | GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMapping | Required. Mapping of datapoint fields to BigQuery column names. |
| `tablePath` | string | Required. The path to the BigQuery table containing the index data, in the format of `bq://..`. |

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMapping` fields

| Field | Type | Description |
|---|---|---|
| `embeddingColumn` | string | Required. The column with the vector embeddings for each data point. |
| `idColumn` | string | Required. The column with unique identifiers for each data point. |
| `metadataColumns` | `array<string>` | Optional. List of columns containing metadata to be included in the index. |
| `numericRestricts` | `array<GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMappingNumericRestrict>` | Optional. List of restricts for numeric values. |
| `restricts` | `array<GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMappingRestrict>` | Optional. List of restricts for string values. |

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMappingNumericRestrict` fields

| Field | Type | Description |
|---|---|---|
| `namespace` | string | Required. The namespace of the restrict. |
| `valueColumn` | string | Optional. The column containing the numeric value. |
| `valueType` | string enum | Required. Numeric type of the restrict. Must be consistent for all datapoints within the namespace. Values: `VALUE_TYPE_UNSPECIFIED`, `INT`, `FLOAT`, `DOUBLE`. |

### `GoogleCloudAiplatformV1beta1ImportIndexRequestConnectorConfigDatapointFieldMappingRestrict` fields

| Field | Type | Description |
|---|---|---|
| `allowColumn` | `array<string>` | Optional. The columns containing the allow values. |
| `denyColumn` | `array<string>` | Optional. The columns containing the deny values. |
| `namespace` | string | Required. The namespace of the restrict in the index. |

### `GoogleCloudAiplatformV1beta1ImportModelEvaluationRequest` fields

| Field | Type | Description |
|---|---|---|
| `modelEvaluation` | GoogleCloudAiplatformV1beta1ModelEvaluation | Required. Model evaluation resource to be imported. |

### `GoogleCloudAiplatformV1beta1ImportRagFilesConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | Google Cloud Storage location. Supports importing individual files as well as entire Google Cloud Storage directories. Sample formats: - `gs://bucket_name/my_directory/object_name/my_file.txt` - `gs://bucket_name/my_directory` |
| `globalMaxEmbeddingRequestsPerMin` | integer (int32) | Optional. The max number of queries per minute that the indexing pipeline job is allowed to make to the embedding model specified in the project. Please follow the quota usage guideline of the embedding model you use to set the value properly.If this value is not specified, max_embedding_requests_per_min will be used by indexing pipeline job as the global limit. |
| `googleDriveSource` | GoogleCloudAiplatformV1beta1GoogleDriveSource | Google Drive location. Supports importing individual files as well as Google Drive folders. |
| `importResultBigquerySink` | GoogleCloudAiplatformV1beta1BigQueryDestination | The BigQuery destination to write import result to. It should be a bigquery table resource name (e.g. "bq://projectId.bqDatasetId.bqTableId"). The dataset must exist. If the table does not exist, it will be created with the expected schema. If the table exists, the schema will be validated and data will be added to this existing table. |
| `importResultGcsSink` | GoogleCloudAiplatformV1beta1GcsDestination | The Cloud Storage path to write import result to. |
| `jiraSource` | GoogleCloudAiplatformV1beta1JiraSource | Jira queries with their corresponding authentication. |
| `maxEmbeddingRequestsPerMin` | integer (int32) | Optional. The max number of queries per minute that this job is allowed to make to the embedding model specified on the corpus. This value is specific to this job and not shared across other import jobs. Consult the Quotas page on the project to set an appropriate value here. If unspecified, a default value of 1,000 QPM would be used. |
| `partialFailureBigquerySink` | GoogleCloudAiplatformV1beta1BigQueryDestination | The BigQuery destination to write partial failures to. It should be a bigquery table resource name (e.g. "bq://projectId.bqDatasetId.bqTableId"). The dataset must exist. If the table does not exist, it will be created with the expected schema. If the table exists, the schema will be validated and data will be added to this existing table. Deprecated. Prefer to use `import_result_bq_sink`. |
| `partialFailureGcsSink` | GoogleCloudAiplatformV1beta1GcsDestination | The Cloud Storage path to write partial failures to. Deprecated. Prefer to use `import_result_gcs_sink`. REST JSON field name of the replacement (a separate field with its own type; see its row): `importResultGcsSink` (`import_result_gcs_sink` in the description). |
| `ragFileChunkingConfig` | GoogleCloudAiplatformV1beta1RagFileChunkingConfig | Specifies the size and overlap of chunks after importing RagFiles. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `ragFileMetadataConfig` | GoogleCloudAiplatformV1beta1RagFileMetadataConfig | Specifies the metadata config for RagFiles. Including paths for metadata schema and metadata. Deprecated: Not in use. |
| `ragFileParsingConfig` | GoogleCloudAiplatformV1beta1RagFileParsingConfig | Optional. Specifies the parsing config for RagFiles. RAG will use the default parser if this field is not set. |
| `ragFileTransformationConfig` | GoogleCloudAiplatformV1beta1RagFileTransformationConfig | Specifies the transformation config for RagFiles. |
| `rebuildAnnIndex` | boolean | Rebuilds the ANN index to optimize for recall on the imported data. Only applicable for RagCorpora running on RagManagedDb with `retrieval_strategy` set to `ANN`. The rebuild will be performed using the existing ANN config set on the RagCorpus. To change the ANN config, please use the UpdateRagCorpus API. Default is false, i.e., index is not rebuilt. |
| `sharePointSources` | GoogleCloudAiplatformV1beta1SharePointSources | SharePoint sources. |
| `slackSource` | GoogleCloudAiplatformV1beta1SlackSource | Slack channels with their corresponding access tokens. |

### `GoogleCloudAiplatformV1beta1ImportRagFilesRequest` fields

| Field | Type | Description |
|---|---|---|
| `importRagFilesConfig` | GoogleCloudAiplatformV1beta1ImportRagFilesConfig | Required. The config for the RagFiles to be synced and imported into the RagCorpus. VertexRagDataService.ImportRagFiles. |

### `GoogleCloudAiplatformV1beta1Index` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Index was created. |
| `deployedIndexes` | `array<GoogleCloudAiplatformV1beta1DeployedIndexRef>` | Output only. The pointers to DeployedIndexes created from this Index. An Index can be only deleted if all its DeployedIndexes had been undeployed first. |
| `description` | string | The description of the Index. |
| `displayName` | string | Required. The display name of the Index. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Immutable. Customer-managed encryption key spec for an Index. If set, this Index and all sub-resources of this Index will be secured by this key. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `indexStats` | GoogleCloudAiplatformV1beta1IndexStats | Output only. Stats of the index resource. |
| `indexUpdateMethod` | string enum | Immutable. The update method to use with this Index. If not set, BATCH_UPDATE will be used by default. Values: `INDEX_UPDATE_METHOD_UNSPECIFIED`, `BATCH_UPDATE`, `STREAM_UPDATE`. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Indexes. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `metadata` | any | An additional information about the Index; the schema of the metadata can be found in metadata_schema. |
| `metadataSchemaUri` | string | Immutable. Points to a YAML file stored on Google Cloud Storage describing additional information about the Index, that is specific to it. Unset if the Index does not have any additional information. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). Note: The URI given on output will be immutable and probably different, including the URI scheme, than the one given on input. The output URI will point to a location where the user only has a read access. |
| `name` | string | Output only. The resource name of the Index. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Index was most recently updated. This also includes any update to the contents of the Index. Note that Operations working on this Index may have their Operations.metadata.generic_metadata.update_time a little after the value of this timestamp, yet that does not mean their results are not already reflected in the Index. Result of any successfully completed Operation on the Index is reflected in it. |

### `GoogleCloudAiplatformV1beta1IndexDatapoint` fields

| Field | Type | Description |
|---|---|---|
| `crowdingTag` | GoogleCloudAiplatformV1beta1IndexDatapointCrowdingTag | Optional. CrowdingTag of the datapoint, the number of neighbors to return in each crowding can be configured during query. |
| `datapointId` | string | Required. Unique identifier of the datapoint. |
| `embeddingMetadata` | `map<string, any>` | Optional. The key-value map of additional metadata for the datapoint. |
| `featureVector` | `array<number (float)>` | Required. Feature embedding vector for dense index. An array of numbers with the length of \[NearestNeighborSearchConfig.dimensions\]. |
| `numericRestricts` | `array<GoogleCloudAiplatformV1beta1IndexDatapointNumericRestriction>` | Optional. List of Restrict of the datapoint, used to perform "restricted searches" where boolean rule are used to filter the subset of the database eligible for matching. This uses numeric comparisons. |
| `restricts` | `array<GoogleCloudAiplatformV1beta1IndexDatapointRestriction>` | Optional. List of Restrict of the datapoint, used to perform "restricted searches" where boolean rule are used to filter the subset of the database eligible for matching. This uses categorical tokens. See: https://cloud.google.com/vertex-ai/docs/matching-engine/filtering |
| `sparseEmbedding` | GoogleCloudAiplatformV1beta1IndexDatapointSparseEmbedding | Optional. Feature embedding vector for sparse index. |

### `GoogleCloudAiplatformV1beta1IndexDatapointCrowdingTag` fields

| Field | Type | Description |
|---|---|---|
| `crowdingAttribute` | string | The attribute value used for crowding. The maximum number of neighbors to return per crowding attribute value (per_crowding_attribute_num_neighbors) is configured per-query. This field is ignored if per_crowding_attribute_num_neighbors is larger than the total number of neighbors to return for a given query. |

### `GoogleCloudAiplatformV1beta1IndexDatapointNumericRestriction` fields

| Field | Type | Description |
|---|---|---|
| `namespace` | string | The namespace of this restriction. e.g.: cost. |
| `op` | string enum | This MUST be specified for queries and must NOT be specified for datapoints. Values: `OPERATOR_UNSPECIFIED`, `LESS`, `LESS_EQUAL`, `EQUAL`, `GREATER_EQUAL`, `GREATER`, `NOT_EQUAL`. |
| `valueDouble` | number (double) | Represents 64 bit float. |
| `valueFloat` | number (float) | Represents 32 bit float. |
| `valueInt` | string (int64) | Represents 64 bit integer. |

### `GoogleCloudAiplatformV1beta1IndexDatapointRestriction` fields

| Field | Type | Description |
|---|---|---|
| `allowList` | `array<string>` | The attributes to allow in this namespace. e.g.: 'red' |
| `denyList` | `array<string>` | The attributes to deny in this namespace. e.g.: 'blue' |
| `namespace` | string | The namespace of this restriction. e.g.: color. |

### `GoogleCloudAiplatformV1beta1IndexDatapointSparseEmbedding` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<string (int64)>` | Required. The list of indexes for the embedding values of the sparse vector. |
| `values` | `array<number (float)>` | Required. The list of embedding values of the sparse vector. |

### `GoogleCloudAiplatformV1beta1IndexEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this IndexEndpoint was created. |
| `deployedIndexes` | `array<GoogleCloudAiplatformV1beta1DeployedIndex>` | Output only. The indexes deployed in this endpoint. |
| `description` | string | The description of the IndexEndpoint. |
| `displayName` | string | Required. The display name of the IndexEndpoint. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `enablePrivateServiceConnect` | boolean | Optional. Deprecated: If true, expose the IndexEndpoint via private service connect. Only one of the fields, network or enable_private_service_connect, can be set. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Immutable. Customer-managed encryption key spec for an IndexEndpoint. If set, this IndexEndpoint and all sub-resources of this IndexEndpoint will be secured by this key. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your IndexEndpoints. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Output only. The resource name of the IndexEndpoint. |
| `network` | string | Optional. The full name of the Google Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks) to which the IndexEndpoint should be peered. Private services access must already be configured for the network. If left unspecified, the Endpoint is not peered with any network. network and private_service_connect_config are mutually exclusive. Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in '12345', and {network} is network name. |
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1beta1PrivateServiceConnectConfig | Optional. Configuration for private service connect. network and private_service_connect_config are mutually exclusive. |
| `publicEndpointDomainName` | string | Output only. If public_endpoint_enabled is true, this field will be populated with the domain name to use for this index endpoint. |
| `publicEndpointEnabled` | boolean | Optional. If true, the deployed index will be accessible through public endpoint. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this IndexEndpoint was last updated. This timestamp is not updated when the endpoint's DeployedIndexes are updated, e.g. due to updates of the original Indexes they are the deployments of. |

### `GoogleCloudAiplatformV1beta1IndexPrivateEndpoints` fields

| Field | Type | Description |
|---|---|---|
| `matchGrpcAddress` | string | Output only. The ip address used to send match gRPC requests. |
| `pscAutomatedEndpoints` | `array<GoogleCloudAiplatformV1beta1PscAutomatedEndpoints>` | Output only. PscAutomatedEndpoints is populated if private service connect is enabled if PscAutomatedConfig is set. |
| `serviceAttachment` | string | Output only. The name of the service attachment resource. Populated if private service connect is enabled. |

### `GoogleCloudAiplatformV1beta1IndexStats` fields

| Field | Type | Description |
|---|---|---|
| `shardsCount` | integer (int32) | Output only. The number of shards in the Index. |
| `sparseVectorsCount` | string (int64) | Output only. The number of sparse vectors in the Index. |
| `vectorsCount` | string (int64) | Output only. The number of dense vectors in the Index. |

### `GoogleCloudAiplatformV1beta1InferenceEventLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Optional. Whether the `aiplatform.googleapis.com/inference_request` log is enabled. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`. |

### `GoogleCloudAiplatformV1beta1IngestEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `directContentsSource` | GoogleCloudAiplatformV1beta1IngestionDirectContentsSource | Ingest events directly from the request. |
| `disableMemoryRevisions` | boolean | Optional. If true, no revisions will be created for this request. |
| `forceFlush` | boolean | Optional. Forces a flush of all pending events in the stream and triggers memory generation immediately bypassing any conditions configured in the `generation_trigger_config`. |
| `generationTriggerConfig` | GoogleCloudAiplatformV1beta1MemoryGenerationTriggerConfig | Optional. Configuration for triggering memory generation from this ingestion. If not set, then the stream will be force flushed immediately. |
| `metadata` | `map<string, GoogleCloudAiplatformV1beta1MemoryMetadataValue>` | Optional. User-provided metadata for the generated memories. This is not generated by Memory Bank. |
| `metadataMergeStrategy` | string enum | Optional. The strategy to use when applying metadata to existing memories. Values: `METADATA_MERGE_STRATEGY_UNSPECIFIED`, `OVERWRITE`, `MERGE`, `REQUIRE_EXACT_MATCH`. |
| `revisionExpireTime` | string (google-datetime) | Optional. Timestamp of when the revision is considered expired. If not set, the memory revision will be kept until manually deleted. |
| `revisionLabels` | `map<string, string>` | Optional. Labels to be applied to the generated memory revisions. For example, you can use this to label a revision with its data source. |
| `revisionTtl` | string (google-duration) | Optional. The TTL for the revision. The expiration time is computed: now + TTL. |
| `scope` | `map<string, string>` | Required. The scope of the memories that should be generated from the stream. Memories will be consolidated across memories with the same scope. Scope values cannot contain the wildcard character '\*'. |
| `streamId` | string | Optional. The ID of the stream to ingest events into. If not provided, a new one will be created. |

### `GoogleCloudAiplatformV1beta1IngestionDirectContentsSource` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1IngestionDirectContentsSourceEvent>` | Required. The events to ingest. |

### `GoogleCloudAiplatformV1beta1IngestionDirectContentsSourceEvent` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1beta1Content | Required. The content of the event. |
| `eventId` | string | Optional. A unique identifier for the event. If an event with the same event_id is ingested multiple times, it will be de-duplicated. |
| `eventTime` | string (google-datetime) | Optional. The time at which the event occurred. If provided, this timestamp will be used for ordering events within a stream. If not provided, the server-side ingestion time will be used. |

### `GoogleCloudAiplatformV1beta1InputDataConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotationSchemaUri` | string | Applicable only to custom training with Datasets that have DataItems and Annotations. Cloud Storage URI that points to a YAML file describing the annotation schema. The schema is defined as an OpenAPI 3.0.2 Schema Object (https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). The schema files that can be used here are found in gs://google-cloud-aiplatform/schema/dataset/annotation/ , note that the chosen schema must be consistent with metadata of the Dataset specified by dataset_id. Only Annotations that both match this schema and belong to DataItems not ignored by the split method are used in respectively training, validation or test role, depending on the role of the DataItem they are on. When used in conjunction with annotations_filter, the Annotations used for training are filtered by both annotations_filter and annotation_schema_uri. |
| `annotationsFilter` | string | Applicable only to Datasets that have DataItems and Annotations. A filter on Annotations of the Dataset. Only Annotations that both match this filter and belong to DataItems not ignored by the split method are used in respectively training, validation or test role, depending on the role of the DataItem they are on (for the auto-assigned that role is decided by Vertex AI). A filter with same syntax as the one used in ListAnnotations may be used, but note here it filters across all Annotations of the Dataset, and not just within a single DataItem. |
| `bigqueryDestination` | GoogleCloudAiplatformV1beta1BigQueryDestination | Only applicable to custom training with tabular Dataset with BigQuery source. The BigQuery project location where the training data is to be written to. In the given project a new dataset is created with name `dataset___` where timestamp is in YYYY_MM_DDThh_mm_ss_sssZ format. All training input data is written into that dataset. In the dataset three tables are created, `training`, `validation` and `test`. \* AIP_DATA_FORMAT = "bigquery". \* AIP_TRAINING_DATA_URI = "bigquery_destination.dataset__\_.training" \* AIP_VALIDATION_DATA_URI = "bigquery_destination.dataset__\_.validation" \* AIP_TEST_DATA_URI = "bigquery_destination.dataset__\_.test" |
| `datasetId` | string | Required. The ID of the Dataset in the same Project and Location which data will be used to train the Model. The Dataset must use schema compatible with Model being trained, and what is compatible should be described in the used TrainingPipeline's training_task_definition. For tabular Datasets, all their data is exported to training, to pick and choose from. |
| `filterSplit` | GoogleCloudAiplatformV1beta1FilterSplit | Split based on the provided filters for each set. |
| `fractionSplit` | GoogleCloudAiplatformV1beta1FractionSplit | Split based on fractions defining the size of each set. |
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | The Cloud Storage location where the training data is to be written to. In the given directory a new directory is created with name: `dataset---` where timestamp is in YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 format. All training input data is written into that directory. The Vertex AI environment variables representing Cloud Storage data URIs are represented in the Cloud Storage wildcard format to support sharded data. e.g.: "gs://.../training-\*.jsonl" \* AIP_DATA_FORMAT = "jsonl" for non-tabular data, "csv" for tabular data \* AIP_TRAINING_DATA_URI = "gcs_destination/dataset---/training-\*.${AIP_DATA_FORMAT}" \* AIP_VALIDATION_DATA_URI = "gcs_destination/dataset---/validation-\*.${AIP_DATA_FORMAT}" \* AIP_TEST_DATA_URI = "gcs_destination/dataset---/test-\*.${AIP_DATA_FORMAT}" |
| `persistMlUseAssignment` | boolean | Whether to persist the ML use assignment to data item system labels. |
| `predefinedSplit` | GoogleCloudAiplatformV1beta1PredefinedSplit | Supported only for tabular Datasets. Split based on a predefined key. |
| `savedQueryId` | string | Only applicable to Datasets that have SavedQueries. The ID of a SavedQuery (annotation set) under the Dataset specified by dataset_id used for filtering Annotations for training. Only Annotations that are associated with this SavedQuery are used in respectively training. When used in conjunction with annotations_filter, the Annotations used for training are filtered by both saved_query_id and annotations_filter. Only one of saved_query_id and annotation_schema_uri should be specified as both of them represent the same thing: problem type. |
| `stratifiedSplit` | GoogleCloudAiplatformV1beta1StratifiedSplit | Supported only for tabular Datasets. Split based on the distribution of the specified column. |
| `timestampSplit` | GoogleCloudAiplatformV1beta1TimestampSplit | Supported only for tabular Datasets. Split based on the timestamp of the input data pieces. |

### `GoogleCloudAiplatformV1beta1Int64Array` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string (int64)>` | A list of int64 values. |

### `GoogleCloudAiplatformV1beta1IntegratedGradientsAttribution` fields

| Field | Type | Description |
|---|---|---|
| `blurBaselineConfig` | GoogleCloudAiplatformV1beta1BlurBaselineConfig | Config for IG with blur baseline. When enabled, a linear path from the maximally blurred image to the input image is created. Using a blurred baseline instead of zero (black image) is motivated by the BlurIG approach explained here: https://arxiv.org/abs/2004.03383 |
| `smoothGradConfig` | GoogleCloudAiplatformV1beta1SmoothGradConfig | Config for SmoothGrad approximation of gradients. When enabled, the gradients are approximated by averaging the gradients from noisy samples in the vicinity of the inputs. Adding noise can help improve the computed gradients. Refer to this paper for more details: https://arxiv.org/pdf/1706.03825.pdf |
| `stepCount` | integer (int32) | Required. The number of steps for approximating the path integral. A good value to start is 50 and gradually increase until the sum to diff property is within the desired error range. Valid range of its value is \[1, 100\], inclusively. |

### `GoogleCloudAiplatformV1beta1IntermediateExtractedMemory` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Output only. Represents the explanation of why the information was extracted from the source content. |
| `fact` | string | Output only. Represents the fact of the extracted memory. |
| `structuredData` | `map<string, any>` | Output only. Represents the structured value of the extracted memory. |

### `GoogleCloudAiplatformV1beta1InternalOsServiceStateInstance` fields

| Field | Type | Description |
|---|---|---|
| `serviceName` | string enum | Required. internal service name. Values: `INTERNAL_OS_SERVICE_ENUM_UNSPECIFIED`, `DOCKER_SERVICE_STATE`, `CONTROL_PLANE_API_DNS_STATE`, `PROXY_REGISTRATION_DNS_STATE`, `JUPYTER_STATE`, `JUPYTER_API_STATE`, `EUC_METADATA_API_STATE`, `EUC_AGENT_API_STATE`, `IDLE_SHUTDOWN_AGENT_STATE`, `PROXY_AGENT_STATE`, `GCR_DNS_STATE`, `GUEST_ATTRIBUTE_STATE`. |
| `serviceState` | string enum | Required. internal service state. Values: `UNKNOWN`, `HEALTHY`, `UNHEALTHY`. |

### `GoogleCloudAiplatformV1beta1InvokeRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | ID of the DeployedModel that serves the invoke request. |
| `httpBody` | GoogleApiHttpBody | The invoke method input. Supports HTTP headers and arbitrary data payload. |

### `GoogleCloudAiplatformV1beta1JiraSource` fields

| Field | Type | Description |
|---|---|---|
| `jiraQueries` | `array<GoogleCloudAiplatformV1beta1JiraSourceJiraQueries>` | Required. The Jira queries. |

### `GoogleCloudAiplatformV1beta1JiraSourceJiraQueries` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | GoogleCloudAiplatformV1beta1ApiAuthApiKeyConfig | Required. The SecretManager secret version resource name (e.g. projects/{project}/secrets/{secret}/versions/{version}) storing the Jira API key. See Manage API tokens for your Atlassian account (https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/). |
| `customQueries` | `array<string>` | A list of custom Jira queries to import. For information about JQL (Jira Query Language), see https://support.atlassian.com/jira-service-management-cloud/docs/use-advanced-search-with-jira-query-language-jql/ |
| `email` | string | Required. The Jira email address. |
| `projects` | `array<string>` | A list of Jira projects to import in their entirety. |
| `serverUri` | string | Required. The Jira server URI. |

### `GoogleCloudAiplatformV1beta1KeepAliveProbe` fields

| Field | Type | Description |
|---|---|---|
| `httpGet` | GoogleCloudAiplatformV1beta1KeepAliveProbeHttpGet | Optional. Specifies the HTTP GET configuration for the probe. |
| `maxSeconds` | integer (int32) | Optional. Specifies the maximum duration (in seconds) to keep the instance alive via this probe after the last request completes. Can be between 900 and 3600 seconds (15 minutes to 1 hour). Defaults to 900 seconds when `http_get` is specified, or 3600 seconds when an empty `KeepAliveProbe` (`{}`) is used. |

### `GoogleCloudAiplatformV1beta1KeepAliveProbeHttpGet` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | Required. Specifies the path of the HTTP GET request (e.g., `"/is_busy"`). |
| `port` | integer (int32) | Optional. Specifies the port number on the container to which the request is sent. |

### `GoogleCloudAiplatformV1beta1KnowledgeCatalogConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabledConnectors` | `array<string>` | Optional. Filter list of system/connector technology names (e.g., "bigquery", "looker", "spanner"). If empty, all indexed catalog connectors are searched. |
| `knowledgeCatalogEnabled` | boolean | Optional. If true, enables searching enterprise metadata in Google Cloud Knowledge Catalog. |
| `projectId` | string | Optional. GCP project ID to scope Knowledge Catalog searches. |

### `GoogleCloudAiplatformV1beta1LLMBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `additionalConfig` | `map<string, any>` | Optional. Optional additional configuration for the metric. |
| `judgeAutoraterConfig` | GoogleCloudAiplatformV1beta1AutoraterConfig | Optional. Optional configuration for the judge LLM (Autorater). |
| `metricPromptTemplate` | string | Required. Template for the prompt sent to the judge model. |
| `predefinedRubricGenerationSpec` | GoogleCloudAiplatformV1beta1PredefinedMetricSpec | Dynamically generate rubrics using a predefined spec. |
| `resultParserConfig` | GoogleCloudAiplatformV1beta1EvaluationParserConfig | Optional. The parser config for the metric result. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1beta1RubricGenerationSpec | Dynamically generate rubrics using this specification. |
| `rubricGroupKey` | string | Use a pre-defined group of rubrics associated with the input. Refers to a key in the rubric_groups map of EvaluationInstance. |
| `systemInstruction` | string | Optional. System instructions for the judge model. |

### `GoogleCloudAiplatformV1beta1LargeModelReference` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The unique name of the large Foundation or pre-built model. Like "chat-bison", "text-bison". Or model name with version ID, like "chat-bison@001", "text-bison@005", etc. |

### `GoogleCloudAiplatformV1beta1LineageSubgraph` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<GoogleCloudAiplatformV1beta1Artifact>` | The Artifact nodes in the subgraph. |
| `events` | `array<GoogleCloudAiplatformV1beta1Event>` | The Event edges between Artifacts and Executions in the subgraph. |
| `executions` | `array<GoogleCloudAiplatformV1beta1Execution>` | The Execution nodes in the subgraph. |

### `GoogleCloudAiplatformV1beta1LinkJsonMetadata` fields

| Field | Type | Description |
|---|---|---|
| `artifactType` | string | Optional. The provider-specific kind of entity, in upper snake case. Known values are GOOGLE_DRIVE_DOC, GOOGLE_DRIVE_SHEET, GOOGLE_DRIVE_SLIDES, GOOGLE_DRIVE_FILE, GOOGLE_DRIVE_FOLDER, ONE_DRIVE_FILE, ONE_DRIVE_FOLDER, SHAREPOINT_FILE, SHAREPOINT_FOLDER and SHAREPOINT_SITE; a connector may use others. Must match `A-Z*`. At most 64 characters. |
| `mimeType` | string | Optional. The entity's media type, e.g. "application/vnd.ms-excel". Empty for an entity that has none, such as a SharePoint site. |
| `path` | string | Output only. Absolute path of the link file in the workspace, e.g. `/workspace/userdata/{artifact_id}.link.json` in a task or `/workspace/project/{artifact_id}.link.json` in a collaborative project. Always under `/workspace` and never contains `..`. Set by `ArtifactService.ListWorkspaceArtifacts`. `ArtifactService.AddArtifact` clears it from a request, so it is never written to the link file. |
| `provider` | string enum | Required. The store that holds the entity. Values: `PROVIDER_UNSPECIFIED`, `GOOGLE_DRIVE`, `ONEDRIVE`, `SHAREPOINT`, `OUTLOOK`, `TEAMS`, `GMAIL`, `GOOGLE_CALENDAR`, `GOOGLE_CHAT`, `CONFLUENCE`, `JIRA`, `GITHUB`, `SALESFORCE`, `SERVICENOW`, `SLACK`. |
| `sourceArtifactId` | string | Optional. The entity's ID in its store, unique within `provider`: a Drive file ID, a Jira issue ID, or, for OneDrive and SharePoint, whose item IDs are unique only within a drive, the drive ID and the drive item ID, e.g. "{drive-id}/{item-id}". At most 1024 characters. With `provider`, it identifies the entity: it names the link file and is the idempotency key for `AddArtifact`. When it is unset, `uri` takes its place, so two URIs of one entity, such as a Drive file's /view and /edit URIs, are two entities. |
| `title` | string | Optional. The entity's title in its store, e.g. a GitHub issue's title, an email's subject or a file's name. At most 1024 characters. |
| `updateTime` | string (google-datetime) | Output only. Last modification time of the link file at `path`, as `ArtifactService.ListWorkspaceArtifacts` read it. Not part of a link file. It is what tells two listings of one entity apart after the entity was updated in place. Such an update leaves every other field alone -- the entity keeps its `uri` and its `source_artifact_id`, so the link file keeps its name -- and it leaves the link file's bytes alone too, because a link file records WHICH entity is linked and not what state that entity is in. The time the file was rewritten is the only thing that moves. |
| `uri` | string | Required. URI of the entity, e.g. "https://drive.google.com/file/d/FILE_ID/view". At most 2048 characters. |

### `GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1A2ATaskRecordEvent>` | List of A2ATaskRecordEvents in the requested page. |
| `nextPageToken` | string | A token to retrieve the next page of results. |

### `GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponse` fields

| Field | Type | Description |
|---|---|---|
| `a2aTaskRecords` | `array<GoogleCloudAiplatformV1beta1A2ATaskRecord>` | List of A2ATaskRecords in the requested page. |
| `nextPageToken` | string | A token, which can be sent as A2ATaskRecordService.ListA2ATaskRecordsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1A2aTaskEvent>` | List of A2aTaskEvents in the requested page. Populated only by the TaskStoreService. |
| `nextPageToken` | string | A token to retrieve the next page of results. |
| `taskEvents` | `array<GoogleCloudAiplatformV1beta1TaskEvent>` | List of TaskEvents in the requested page. Populated only by the AgentEngineTaskStoreService. |

### `GoogleCloudAiplatformV1beta1ListA2aTasksResponse` fields

| Field | Type | Description |
|---|---|---|
| `a2aTasks` | `array<GoogleCloudAiplatformV1beta1A2aTask>` | List of A2aTasks in the requested page. |
| `nextPageToken` | string | A token, which can be sent as ListA2aTasksRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentAnomalyDetectionScopes` | `array<GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScope>` | A list of AgentAnomalyDetectionScopes that matches the specified filter in the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<GoogleCloudAiplatformV1beta1Agent>` | The agents matching the request. |
| `nextPageToken` | string | A token to retrieve the next page of results. Pass this value as ListAgentsRequest.page_token in a subsequent call. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListAnalyzedInvocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `analyzedInvocations` | `array<GoogleCloudAiplatformV1beta1AnalyzedInvocation>` | The list of analyzed invocations. |
| `nextPageToken` | string | A token to retrieve the next page of results. |

### `GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `analyzedSessions` | `array<GoogleCloudAiplatformV1beta1AnalyzedSession>` | The list of analyzed sessions. |
| `nextPageToken` | string | A token to retrieve the next page of results. |
| `summary` | GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseViewSummary | Summary statistics computed across the sessions on the current page only. For statistics across the entire result set, use AggregateAnalyzedSessions. |

### `GoogleCloudAiplatformV1beta1ListAnalyzedSessionsResponseViewSummary` fields

| Field | Type | Description |
|---|---|---|
| `anomalousAgentsCount` | integer (int32) | Output only. The number of distinct agents in the request scope with at least one anomalous session in the time window. On `AggregateAnalyzedSessionsResponse.summary` this is a global count; it is not populated on `ListAnalyzedSessionsResponse.summary`. |
| `anomalousSessionsCount` | integer (int32) | Number of anomalous sessions. |
| `llmScannedSessionsCount` | integer (int32) | Output only. The number of distinct sessions in the time window that were scanned by the LLM judge. |
| `severities` | `map<string, GoogleCloudAiplatformV1beta1AnalyzedSessionSeveritySummary>` | The list of severity summaries for the analyzed sessions. The key is the string representation of Severity enum: "SEVERITY_UNSPECIFIED", "SEVERITY_CRITICAL", "SEVERITY_HIGH", "SEVERITY_MEDIUM", "SEVERITY_LOW". |
| `totalSessionsCount` | integer (int32) | Total number of sessions. |

### `GoogleCloudAiplatformV1beta1ListAnnotationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GoogleCloudAiplatformV1beta1Annotation>` | A list of Annotations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `GoogleCloudAiplatformV1beta1ListArtifactsResponse` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<GoogleCloudAiplatformV1beta1Artifact>` | The Artifacts retrieved from the MetadataStore. |
| `nextPageToken` | string | A token, which can be sent as ListArtifactsRequest.page_token to retrieve the next page. If this field is not populated, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `batchPredictionJobs` | `array<GoogleCloudAiplatformV1beta1BatchPredictionJob>` | List of BatchPredictionJobs in the requested page. |
| `nextPageToken` | string | A token to retrieve the next page of results. Pass to ListBatchPredictionJobsRequest.page_token to obtain that page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListCachedContentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cachedContents` | `array<GoogleCloudAiplatformV1beta1CachedContent>` | List of cached contents. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListCollaborativeProjectMemoriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProjectMemories` | `array<GoogleCloudAiplatformV1beta1CollaborativeProjectMemory>` | The memories matching the request. |
| `nextPageToken` | string | A token for the next page. Empty if there are no more pages. |

### `GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponse` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProjects` | `array<GoogleCloudAiplatformV1beta1CollaborativeProject>` | The caller's projects, most recently created first. |
| `nextPageToken` | string | A token for the next page. Empty if there are no more pages. |

### `GoogleCloudAiplatformV1beta1ListContextsResponse` fields

| Field | Type | Description |
|---|---|---|
| `contexts` | `array<GoogleCloudAiplatformV1beta1Context>` | The Contexts retrieved from the MetadataStore. |
| `nextPageToken` | string | A token, which can be sent as ListContextsRequest.page_token to retrieve the next page. If this field is not populated, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListCustomJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `customJobs` | `array<GoogleCloudAiplatformV1beta1CustomJob>` | List of CustomJobs in the requested page. |
| `nextPageToken` | string | A token to retrieve the next page of results. Pass to ListCustomJobsRequest.page_token to obtain that page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudAiplatformV1beta1ListDataItemsResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataItems` | `array<GoogleCloudAiplatformV1beta1DataItem>` | A list of DataItems that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of 9 types (`GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponse` … `GoogleCloudAiplatformV1beta1ListCustomJobsResponse`) end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1GenerationConfig.imageConfig`, `GoogleCloudAiplatformV1beta1GenerationConfig.responseJsonSchema`, `GoogleCloudAiplatformV1beta1GenerationConfig.responseMimeType`, `GoogleCloudAiplatformV1beta1GenerationConfig.responseSchema` and `GoogleCloudAiplatformV1beta1ImportRagFilesConfig.partialFailureGcsSink` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Corrected from the Discovery document: the `tablePath` description of `ImportIndexRequest.ConnectorConfig.BigQuerySourceConfig` gives the format `bq://..`, with the placeholders dropped; the proto comment (`BigQuerySourceConfig.table_path` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/index_service.proto) gives `bq://<project_id>.<dataset_id>.<table>`.
- Corrected from the Discovery document: the `bigqueryDestination` description of `InputDataConfig` gives the dataset name as `dataset___` and the environment variables as "bigquery_destination.dataset___.training", "...validation" and "...test", with the placeholders dropped; the proto comment (`InputDataConfig.bigquery_destination` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/training_pipeline.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/training_pipeline.proto) gives the name `dataset_<dataset-id>_<annotation-type>_<timestamp-of-training-call>` and AIP_TRAINING_DATA_URI = "bigquery_destination.dataset_<dataset-id>_<annotation-type>_<time>.training" (`.validation` and `.test` for the other two).
- Corrected from the Discovery document: the `gcsDestination` description of `InputDataConfig` gives the directory name as `dataset---` and the environment variables as "gcs_destination/dataset---/training-*.${AIP_DATA_FORMAT}" and so on, with the placeholders dropped; the proto comment (`InputDataConfig.gcs_destination` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/training_pipeline.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/training_pipeline.proto) gives the name `dataset-<dataset-id>-<annotation-type>-<timestamp-of-training-call>` and AIP_TRAINING_DATA_URI = "gcs_destination/dataset-<dataset-id>-<annotation-type>-<time>/training-*.${AIP_DATA_FORMAT}" (`validation-*` and `test-*` for the other two).
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1GenerateVideoResponse.generatedSamples` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1GenerationConfig.imageConfig` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `response_format.image` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1GenerationConfig.modelConfig` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1GenerationConfig.responseJsonSchema` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `response_format` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1GenerationConfig.responseMimeType` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `response_format` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1GenerationConfig.responseSchema` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `response_format` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `responseFormat` (`response_format` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1GoogleMaps.enableWidget` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and no longer has any effect once removed."
- Deprecated: `GoogleCloudAiplatformV1beta1GroundingMetadata.googleMapsWidgetContextToken` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and will no longer be populated once removed."
- Deprecated: `GoogleCloudAiplatformV1beta1ImportRagFilesConfig.partialFailureBigquerySink` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Prefer to use `import_result_bq_sink`."
- Deprecated: `GoogleCloudAiplatformV1beta1ImportRagFilesConfig.partialFailureGcsSink` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Prefer to use `import_result_gcs_sink`." REST JSON field name of the replacement (a separate field with its own type; see its row): `importResultGcsSink` (`import_result_gcs_sink` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1ImportRagFilesConfig.ragFileChunkingConfig` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1ImportRagFilesConfig.ragFileMetadataConfig` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Not in use."
- Deprecated: `GoogleCloudAiplatformV1beta1IndexEndpoint.enablePrivateServiceConnect` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
