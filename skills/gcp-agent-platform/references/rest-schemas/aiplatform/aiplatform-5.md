---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1
---

# Agent Platform API message schemas (aiplatform) (part 5/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1ComputeTokensRequest`

- Request message for ComputeTokens RPC call.
- Version: v1

### `GoogleCloudAiplatformV1ComputeTokensResponse`

- Response message for ComputeTokens RPC call.
- Version: v1

### `GoogleCloudAiplatformV1ContainerRegistryDestination`

- The Container Registry location for the container image.
- Version: v1

### `GoogleCloudAiplatformV1ContainerSpec`

- The spec of a Container.
- Version: v1

### `GoogleCloudAiplatformV1Content`

- The structured data content of a message. A Content message contains a `role` field, which indicates the producer of the content, and a `parts` field, which contains the multi-part data of the message.
- Version: v1

### `GoogleCloudAiplatformV1ContentMap`

- Map of placeholder in metric prompt template to contents of model input.
- Version: v1

### `GoogleCloudAiplatformV1ContentMapContents`

- Repeated Content type.
- Version: v1

### `GoogleCloudAiplatformV1Context`

- Instance of a general context.
- Version: v1

### `GoogleCloudAiplatformV1ConversationTurn`

- Represents a single turn/invocation in the conversation.
- Version: v1

### `GoogleCloudAiplatformV1CopyModelOperationMetadata`

- Details of ModelService.CopyModel operation.
- Version: v1

### `GoogleCloudAiplatformV1CopyModelRequest`

- Request message for ModelService.CopyModel.
- Version: v1

### `GoogleCloudAiplatformV1CopyModelResponse`

- Response message of ModelService.CopyModel operation.
- Version: v1

### `GoogleCloudAiplatformV1CorpusStatus`

- RagCorpus status.
- Version: v1

### `GoogleCloudAiplatformV1CorroborateContentRequest`

- Request message for CorroborateContent.
- Version: v1

### `GoogleCloudAiplatformV1CorroborateContentRequestParameters`

- Parameters that can be overrided per request.
- Version: v1

### `GoogleCloudAiplatformV1CorroborateContentResponse`

- Response message for CorroborateContent.
- Version: v1

### `GoogleCloudAiplatformV1CountTokensRequest`

- Request message for PredictionService.CountTokens.
- Version: v1

### `GoogleCloudAiplatformV1CountTokensResponse`

- Response message for PredictionService.CountTokens.
- Version: v1

### `GoogleCloudAiplatformV1CreateDatasetOperationMetadata`

- Runtime operation information for DatasetService.CreateDataset.
- Version: v1

### `GoogleCloudAiplatformV1CreateDatasetVersionOperationMetadata`

- Runtime operation information for DatasetService.CreateDatasetVersion.
- Version: v1

### `GoogleCloudAiplatformV1CreateDeploymentResourcePoolOperationMetadata`

- Runtime operation information for CreateDeploymentResourcePool method.
- Version: v1

### `GoogleCloudAiplatformV1CreateDeploymentResourcePoolRequest`

- Request message for CreateDeploymentResourcePool method.
- Version: v1

### `GoogleCloudAiplatformV1CreateEndpointOperationMetadata`

- Runtime operation information for EndpointService.CreateEndpoint.
- Version: v1

### `GoogleCloudAiplatformV1CreateEntityTypeOperationMetadata`

- Details of operations that perform create EntityType.
- Version: v1

### `GoogleCloudAiplatformV1CreateFeatureGroupOperationMetadata`

- Details of operations that perform create FeatureGroup.
- Version: v1

### `GoogleCloudAiplatformV1CreateFeatureOnlineStoreOperationMetadata`

- Details of operations that perform create FeatureOnlineStore.
- Version: v1

### `GoogleCloudAiplatformV1CreateFeatureOperationMetadata`

- Details of operations that perform create Feature.
- Version: v1

### `GoogleCloudAiplatformV1CreateFeatureRequest`

- Request message for FeaturestoreService.CreateFeature. Request message for FeatureRegistryService.CreateFeature.
- Version: v1

### `GoogleCloudAiplatformV1CreateFeatureViewOperationMetadata`

- Details of operations that perform create FeatureView.
- Version: v1

### `GoogleCloudAiplatformV1CreateFeaturestoreOperationMetadata`

- Details of operations that perform create Featurestore.
- Version: v1

### `GoogleCloudAiplatformV1CreateFileRequest`

- Request message for ClaudeFileService.CreateFile.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1CreateIndexEndpointOperationMetadata`

- Runtime operation information for IndexEndpointService.CreateIndexEndpoint.
- Version: v1

### `GoogleCloudAiplatformV1CreateIndexOperationMetadata`

- Runtime operation information for IndexService.CreateIndex.
- Version: v1

### `GoogleCloudAiplatformV1CreateMetadataStoreOperationMetadata`

- Details of operations that perform MetadataService.CreateMetadataStore.
- Version: v1

### `GoogleCloudAiplatformV1CreateNotebookExecutionJobOperationMetadata`

- Metadata information for NotebookService.CreateNotebookExecutionJob.
- Version: v1

### `GoogleCloudAiplatformV1CreateNotebookExecutionJobRequest`

- Request message for \[NotebookService.CreateNotebookExecutionJob\]
- Version: v1

### `GoogleCloudAiplatformV1CreateNotebookRuntimeTemplateOperationMetadata`

- Metadata information for NotebookService.CreateNotebookRuntimeTemplate.
- Version: v1

### `GoogleCloudAiplatformV1CreateOnlineEvaluatorOperationMetadata`

- Metadata for the CreateOnlineEvaluator operation.
- Version: v1

### `GoogleCloudAiplatformV1CreatePersistentResourceOperationMetadata`

- Details of operations that perform create PersistentResource.
- Version: v1

### `GoogleCloudAiplatformV1CreatePipelineJobRequest`

- Request message for PipelineService.CreatePipelineJob.
- Version: v1

### `GoogleCloudAiplatformV1CreateRegistryFeatureOperationMetadata`

- Details of operations that perform create FeatureGroup.
- Version: v1

### `GoogleCloudAiplatformV1CreateServingProfileOperationMetadata`

- Runtime operation metadata for ServingProfileService.CreateServingProfile.
- Version: v1

### `GoogleCloudAiplatformV1CreateSpecialistPoolOperationMetadata`

- Runtime operation information for SpecialistPoolService.CreateSpecialistPool.
- Version: v1

### `GoogleCloudAiplatformV1CreateTensorboardOperationMetadata`

- Details of operations that perform create Tensorboard.
- Version: v1

### `GoogleCloudAiplatformV1CreateTensorboardRunRequest`

- Request message for TensorboardService.CreateTensorboardRun.
- Version: v1

### `GoogleCloudAiplatformV1CreateTensorboardTimeSeriesRequest`

- Request message for TensorboardService.CreateTensorboardTimeSeries.
- Version: v1

### `GoogleCloudAiplatformV1CsvDestination`

- The storage details for CSV output content.
- Version: v1

### `GoogleCloudAiplatformV1CsvSource`

- The storage details for CSV input content.
- Version: v1

### `GoogleCloudAiplatformV1CustomCodeExecutionResult`

- Result for custom code execution metric.
- Version: v1

### `GoogleCloudAiplatformV1CustomCodeExecutionSpec`

- Specificies a metric that is populated by evaluating user-defined Python code.
- Version: v1

### `GoogleCloudAiplatformV1CustomJob`

- Represents a job that runs custom workloads such as a Docker container or a Python package. A CustomJob can have multiple worker pools and each worker pool can have its own machine and input spec. A CustomJob will be cleaned up once the job enters terminal state (failed or succeeded).
- Version: v1

### `GoogleCloudAiplatformV1CustomJobSpec`

- Represents the spec of a CustomJob.
- Version: v1

### `GoogleCloudAiplatformV1CustomOutput`

- Spec for custom output.
- Version: v1

### `GoogleCloudAiplatformV1CustomOutputFormatConfig`

- Spec for custom output format configuration.
- Version: v1

### `GoogleCloudAiplatformV1DataAgentConfig`

- Config for scraping a Gemini Data Analytics data agent.
- Version: v1

### `GoogleCloudAiplatformV1DataItem`

- A piece of data in a Dataset. Could be an image, a video, a document or plain text.
- Version: v1

### `GoogleCloudAiplatformV1DataItemView`

- A container for a single DataItem and Annotations on it.
- Version: v1

### `GoogleCloudAiplatformV1DataLabelingJob`

- DataLabelingJob is used to trigger a human labeling job on unlabeled data from the following Dataset:
- Version: v1

### `GoogleCloudAiplatformV1Dataset`

- A collection of DataItems and Annotations on them.
- Version: v1

### `GoogleCloudAiplatformV1DatasetCustomMetric`

- Defines a custom dataset-level aggregation.
- Version: v1

### `GoogleCloudAiplatformV1DatasetDistribution`

- Distribution computed over a tuning dataset.
- Version: v1

### `GoogleCloudAiplatformV1DatasetDistributionDistributionBucket`

- Dataset bucket used to create a histogram for the distribution given a population of values.
- Version: v1

### `GoogleCloudAiplatformV1DatasetVersion`

- Describes the dataset version.
- Version: v1

### `GoogleCloudAiplatformV1DedicatedResources`

- A description of resources that are dedicated to a DeployedModel or DeployedIndex, and that need a higher degree of manual configuration.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFeatureValuesOperationMetadata`

- Details of operations that delete Feature values.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFeatureValuesRequest`

- Request message for FeaturestoreService.DeleteFeatureValues.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFeatureValuesRequestSelectEntity`

- Message to select entity. If an entity id is selected, all the feature values corresponding to the entity id will be deleted, including the entityId.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFeatureValuesRequestSelectTimeRangeAndFeature`

- Message to select time range and feature. Values of the selected feature generated within an inclusive time range will be deleted. Using this option permanently deletes the feature values from the specified feature IDs within the specified time range. This might include data from the online storage. If you want to retain any deleted historical data in the online storage, you must re-ingest it.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFeatureValuesResponse`

- Response message for FeaturestoreService.DeleteFeatureValues.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFeatureValuesResponseSelectEntity`

- Response message if the request uses the SelectEntity option.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFeatureValuesResponseSelectTimeRangeAndFeature`

- Response message if the request uses the SelectTimeRangeAndFeature option.
- Version: v1

### `GoogleCloudAiplatformV1DeleteFileResponse`

- Response message for ClaudeFileService.DeleteFile. Returns `{id, type: "file_deleted"}` rather than an empty body, matching the Claude Files API.
- Version: v1

### `GoogleCloudAiplatformV1DeleteMetadataStoreOperationMetadata`

- Details of operations that perform MetadataService.DeleteMetadataStore.
- Version: v1

### `GoogleCloudAiplatformV1DeleteOnlineEvaluatorOperationMetadata`

- Metadata for the DeleteOnlineEvaluator operation.
- Version: v1

### `GoogleCloudAiplatformV1DeleteOperationMetadata`

- Details of operations that perform deletes of any entities.
- Version: v1

### `GoogleCloudAiplatformV1DeployIndexOperationMetadata`

- Runtime operation information for IndexEndpointService.DeployIndex.
- Version: v1

### `GoogleCloudAiplatformV1DeployIndexRequest`

- Request message for IndexEndpointService.DeployIndex.
- Version: v1

### `GoogleCloudAiplatformV1DeployIndexResponse`

- Response message for IndexEndpointService.DeployIndex.
- Version: v1

### `GoogleCloudAiplatformV1DeployModelOperationMetadata`

- Runtime operation information for EndpointService.DeployModel.
- Version: v1

### `GoogleCloudAiplatformV1DeployModelRequest`

- Request message for EndpointService.DeployModel.
- Version: v1

### `GoogleCloudAiplatformV1DeployModelResponse`

- Response message for EndpointService.DeployModel.
- Version: v1

### `GoogleCloudAiplatformV1DeployOperationMetadata`

- Runtime operation information for ModelGardenService.Deploy.
- Version: v1

### `GoogleCloudAiplatformV1DeployRequest`

- Request message for ModelGardenService.Deploy.
- Version: v1

### `GoogleCloudAiplatformV1DeployRequestDeployConfig`

- The deploy config to use for the deployment.
- Version: v1

### `GoogleCloudAiplatformV1DeployRequestEndpointConfig`

- The endpoint config to use for the deployment.
- Version: v1

### `GoogleCloudAiplatformV1DeployRequestModelConfig`

- The model config to use for the deployment.
- Version: v1

### `GoogleCloudAiplatformV1DeployResponse`

- Response message for ModelGardenService.Deploy.
- Version: v1

### `GoogleCloudAiplatformV1DeployedIndex`

- A deployment of an Index. IndexEndpoints contain one or more DeployedIndexes.
- Version: v1

### `GoogleCloudAiplatformV1DeployedIndexAuthConfig`

- Used to set up the auth on the DeployedIndex's private endpoint.
- Version: v1

### `GoogleCloudAiplatformV1DeployedIndexAuthConfigAuthProvider`

- Configuration for an authentication provider, including support for JSON Web Token (JWT) (https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32).
- Version: v1

### `GoogleCloudAiplatformV1DeployedIndexRef`

- Points to a DeployedIndex.
- Version: v1

### `GoogleCloudAiplatformV1DeployedModel`

- A deployment of a Model. Endpoints contain one or more DeployedModels.
- Version: v1

### `GoogleCloudAiplatformV1DeployedModelRef`

- Points to a DeployedModel.
- Version: v1

### `GoogleCloudAiplatformV1DeployedModelStatus`

- Runtime status of the deployed model.
- Version: v1

### `GoogleCloudAiplatformV1DeploymentResourcePool`

- A description of resources that can be shared by multiple DeployedModels, whose underlying specification consists of a DedicatedResources.
- Version: v1

### `GoogleCloudAiplatformV1DeprovisionSemanticGovernancePolicyEngineRequest`

- Request message for SemanticGovernancePolicyEngineService.DeprovisionSemanticGovernancePolicyEngine.
- Version: v1

### `GoogleCloudAiplatformV1DestinationFeatureSetting`

- Version: v1

### `GoogleCloudAiplatformV1DirectPredictRequest`

- Request message for PredictionService.DirectPredict.
- Version: v1

### `GoogleCloudAiplatformV1DirectPredictResponse`

- Response message for PredictionService.DirectPredict.
- Version: v1

### `GoogleCloudAiplatformV1DirectRawPredictRequest`

- Request message for PredictionService.DirectRawPredict.
- Version: v1

### `GoogleCloudAiplatformV1DirectRawPredictResponse`

- Response message for PredictionService.DirectRawPredict.
- Version: v1

### `GoogleCloudAiplatformV1DirectUploadSource`

- The input content is encapsulated and uploaded in the request.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1DisableMonitoredAgentRequest`

- Request message for AgentAnomalyDetectionService.DisableMonitoredAgent.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1DiskSpec`

- Represents the spec of disk options.
- Version: v1

### `GoogleCloudAiplatformV1DnsPeeringConfig`

- DNS peering configuration. These configurations are used to create DNS peering zones in the Vertex tenant project VPC, enabling resolution of records within the specified domain hosted in the target network's Cloud DNS.
- Version: v1

### `GoogleCloudAiplatformV1DocumentMediaMetadata`

- Metadata describes the input document content. Set this in `Part.document_metadata` or `FunctionResponsePart.document_metadata` when `inline_data` or `file_data` contains a document to configure static document preprocessing.
- Version: v1

### `GoogleCloudAiplatformV1DoubleArray`

- A list of double values.
- Version: v1

### `GoogleCloudAiplatformV1DownloadFileResponse`

- Response message for ClaudeFileService.DownloadFile.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1DynamicRetrievalConfig`

- Describes the options to customize dynamic retrieval.
- Version: v1

### `GoogleCloudAiplatformV1EmbedContentRequest`

- Request message for PredictionService.EmbedContent.
- Version: v1

### `GoogleCloudAiplatformV1EmbedContentRequestEmbedContentConfig`

- Configurations for the EmbedContent API.
- Version: v1

### `GoogleCloudAiplatformV1EmbedContentResponse`

- Response message for PredictionService.EmbedContent.
- Version: v1

### `GoogleCloudAiplatformV1EmbedContentResponseEmbedding`

- A list of floats representing an embedding.
- Version: v1

### `GoogleCloudAiplatformV1EnableMonitoredAgentRequest`

- Request message for AgentAnomalyDetectionService.EnableMonitoredAgent.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1EncryptionSpec`

- Represents a customer-managed encryption key specification that can be applied to a Vertex AI resource.
- Version: v1

### `GoogleCloudAiplatformV1Endpoint`

- Models are deployed into it, and afterwards Endpoint is called to obtain predictions and explanations.
- Version: v1

### `GoogleCloudAiplatformV1EnterpriseWebSearch`

- Tool to search public web data, powered by Vertex AI Search and Sec4 compliance.
- Version: v1

### `GoogleCloudAiplatformV1EntityIdSelector`

- Selector for entityId. Getting ids from the given source.
- Version: v1

### `GoogleCloudAiplatformV1EntityType`

- An entity type is a type of object in a system that needs to be modeled and have stored information about. For example, driver is an entity type, and driver0 is an instance of an entity type driver.
- Version: v1

### `GoogleCloudAiplatformV1EnvVar`

- Represents an environment variable present in a Container or Python Module.
- Version: v1

### `GoogleCloudAiplatformV1ErrorAnalysisAnnotation`

- Model error analysis for each annotation.
- Version: v1

### `GoogleCloudAiplatformV1ErrorAnalysisAnnotationAttributedItem`

- Attributed items for a given annotation, typically representing neighbors from the training sets constrained by the query type.
- Version: v1

### `GoogleCloudAiplatformV1EvaluateDatasetRequest`

- Request message for EvaluationService.EvaluateDataset.
- Version: v1

### `GoogleCloudAiplatformV1EvaluateDatasetResponse`

- The results from an evaluation run performed by the EvaluationService.
- Version: v1

### `GoogleCloudAiplatformV1EvaluateDatasetRun`

- Evaluate Dataset Run Result for Tuning Job.
- Version: v1

### `GoogleCloudAiplatformV1EvaluateInstancesRequest`

- Request message for EvaluationService.EvaluateInstances.
- Version: v1

### `GoogleCloudAiplatformV1EvaluateInstancesResponse`

- Response message for EvaluationService.EvaluateInstances.
- Version: v1

### `GoogleCloudAiplatformV1EvaluatedAnnotation`

- True positive, false positive, or false negative. EvaluatedAnnotation is only available under ModelEvaluationSlice with slice of `annotationSpec` dimension.
- Version: v1

### `GoogleCloudAiplatformV1EvaluatedAnnotationExplanation`

- Explanation result of the prediction produced by the Model.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationConfig`

- Evaluation Config for Tuning Job.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationDataset`

- The dataset used for evaluation.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstance`

- A single instance to be evaluated. Instances are used to specify the input data for evaluation, from simple string comparisons to complex, multi-turn model evaluations
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfig`

- Deprecated: Use `google.cloud.aiplatform.master.AgentConfig` in `agent_eval_data` instead. Configuration for an Agent.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfigTools`

- Represents a list of tools for an agent.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData`

- Deprecated: Use `agent_eval_data` instead. Contains data specific to agent evaluations.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataAgentEvent`

- A single event in the execution trace.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataConversationTurn`

- Represents a single turn/invocation in the conversation.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataEvents`

- Represents a list of events for an agent.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataTools`

- Deprecated: Use `agent_eval_data` instead. Represents a list of tools for an agent.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceInstanceData`

- Instance data used to populate placeholders in a metric prompt template.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceInstanceDataContents`

- List of standard Content messages from Gemini API.
- Version: v1

### `GoogleCloudAiplatformV1EvaluationInstanceInteractionsDataSource`

- Source for populating `AgentData` from an Interactions API interaction.
- Version: v1

### Shape of `GoogleCloudAiplatformV1ComputeTokensRequest`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "contents": "array<GoogleCloudAiplatformV1Content>",
  "instances": "array<any>",
  "model": "string"
}
```

### Example `GoogleCloudAiplatformV1ComputeTokensRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "contents": [],
  "instances": [],
  "model": ""
}
```

## Options / Props

### `GoogleCloudAiplatformV1ComputeTokensRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1Content>` | Optional. Input content. |
| `instances` | `array<any>` | Optional. The instances that are the input to token computing API call. Schema is identical to the prediction schema of the text model, even for the non-text models, like chat models, or Codey models. |
| `model` | string | Optional. The name of the publisher model requested to serve the prediction. Format: projects/{project}/locations/{location}/publishers/\*/models/\* |

### `GoogleCloudAiplatformV1ComputeTokensResponse` fields

| Field | Type | Description |
|---|---|---|
| `tokensInfo` | `array<GoogleCloudAiplatformV1TokensInfo>` | Lists of tokens info from the input. A ComputeTokensRequest could have multiple instances with a prompt in each instance. We also need to return lists of tokens info for the request with multiple instances. |

### `GoogleCloudAiplatformV1ContainerRegistryDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | Required. Container Registry URI of a container image. Only Google Container Registry and Artifact Registry are supported now. Accepted forms: \* Google Container Registry path. For example: `gcr.io/projectId/imageName:tag`. \* Artifact Registry path. For example: `us-central1-docker.pkg.dev/projectId/repoName/imageName:tag`. If a tag is not specified, "latest" will be used as the default tag. |

### `GoogleCloudAiplatformV1ContainerSpec` fields

| Field | Type | Description |
|---|---|---|
| `args` | `array<string>` | The arguments to be passed when starting the container. |
| `command` | `array<string>` | The command to be invoked when the container is started. It overrides the entrypoint instruction in Dockerfile when provided. |
| `env` | `array<GoogleCloudAiplatformV1EnvVar>` | Environment variables to be passed to the container. Maximum limit is 100. |
| `imageUri` | string | Required. The URI of a container image in the Container Registry that is to be run on each worker replica. |

### `GoogleCloudAiplatformV1Content` fields

| Field | Type | Description |
|---|---|---|
| `parts` | `array<GoogleCloudAiplatformV1Part>` | Required. A list of Part objects that make up a single message. Parts of a message can have different MIME types. A Content message must have at least one Part. |
| `role` | string | Optional. The producer of the content. Must be either 'user' or 'model'. If not set, the service will default to 'user'. |

### `GoogleCloudAiplatformV1ContentMap` fields

| Field | Type | Description |
|---|---|---|
| `values` | `map<string, GoogleCloudAiplatformV1ContentMapContents>` | Optional. Map of placeholder to contents. |

### `GoogleCloudAiplatformV1ContentMapContents` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1Content>` | Optional. Repeated contents. |

### `GoogleCloudAiplatformV1Context` fields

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

### `GoogleCloudAiplatformV1ConversationTurn` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1AgentEvent>` | Optional. The list of events that occurred during this turn. |
| `turnId` | string | Optional. A unique identifier for the turn. Useful for referencing specific turns across systems. |
| `turnIndex` | integer (int32) | Required. The 0-based index of the turn in the conversation sequence. |

### `GoogleCloudAiplatformV1CopyModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1CopyModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `customServiceAccount` | string | Optional. The user-provided custom service account to use to do the copy model. If empty, Vertex AI Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) will be used to access resources needed to upload the model. This account must belong to the destination project where the model is copied to, i.e., the project specified in the `parent` field of this request and have the Vertex AI Service Agent role in the source project. Requires the user copying the Model to have the `iam.serviceAccounts.actAs` permission on this service account. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key options. If this is set, then the Model copy will be encrypted with the provided encryption key. |
| `modelId` | string | Optional. Copy source_model into a new Model with this ID. The ID will become the final component of the model resource name. This value may be up to 63 characters, and valid characters are `[a-z0-9_-]`. The first character cannot be a number or hyphen. |
| `parentModel` | string | Optional. Specify this field to copy source_model into this existing Model as a new version. Format: `projects/{project}/locations/{location}/models/{model}` |
| `sourceModel` | string | Required. The resource name of the Model to copy. That Model must be in the same Project. Format: `projects/{project}/locations/{location}/models/{model}` |

### `GoogleCloudAiplatformV1CopyModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | The name of the copied Model resource. Format: `projects/{project}/locations/{location}/models/{model}` |
| `modelVersionId` | string | Output only. The version ID of the model that is copied. |

### `GoogleCloudAiplatformV1CorpusStatus` fields

| Field | Type | Description |
|---|---|---|
| `errorStatus` | string | Output only. Only when the `state` field is ERROR. |
| `state` | string enum | Output only. RagCorpus life state. Values: `UNKNOWN`, `INITIALIZED`, `ACTIVE`, `ERROR`. |

### `GoogleCloudAiplatformV1CorroborateContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudAiplatformV1Content | Optional. Input content to corroborate, only text format is supported for now. |
| `facts` | `array<GoogleCloudAiplatformV1Fact>` | Optional. Facts used to generate the text can also be used to corroborate the text. |
| `parameters` | GoogleCloudAiplatformV1CorroborateContentRequestParameters | Optional. Parameters that can be set to override default settings per request. |

### `GoogleCloudAiplatformV1CorroborateContentRequestParameters` fields

| Field | Type | Description |
|---|---|---|
| `citationThreshold` | number (double) | Optional. Only return claims with citation score larger than the threshold. |

### `GoogleCloudAiplatformV1CorroborateContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `claims` | `array<GoogleCloudAiplatformV1Claim>` | Claims that are extracted from the input content and facts that support the claims. |
| `corroborationScore` | number (float) | Confidence score of corroborating content. Value is \[0,1\] with 1 is the most confidence. |

### `GoogleCloudAiplatformV1CountTokensRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1Content>` | Optional. Input content. |
| `generationConfig` | GoogleCloudAiplatformV1GenerationConfig | Optional. Generation config that the model will use to generate the response. |
| `instances` | `array<any>` | Optional. The instances that are the input to token counting call. Schema is identical to the prediction schema of the underlying model. |
| `model` | string | Optional. The name of the publisher model requested to serve the prediction. Format: `projects/{project}/locations/{location}/publishers/*/models/*` |
| `systemInstruction` | GoogleCloudAiplatformV1Content | Optional. The user provided system instructions for the model. Note: only text should be used in parts and content in each part will be in a separate paragraph. |
| `tools` | `array<GoogleCloudAiplatformV1Tool>` | Optional. A list of `Tools` the model may use to generate the next response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. |

### `GoogleCloudAiplatformV1CountTokensResponse` fields

| Field | Type | Description |
|---|---|---|
| `promptTokensDetails` | `array<GoogleCloudAiplatformV1ModalityTokenCount>` | Output only. List of modalities that were processed in the request input. |
| `totalBillableCharacters` | integer (int32) | The total number of billable characters counted across all instances from the request. |
| `totalTokens` | integer (int32) | The total number of tokens counted across all instances from the request. |

### `GoogleCloudAiplatformV1CreateDatasetOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1CreateDatasetVersionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1CreateDeploymentResourcePoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1CreateDeploymentResourcePoolRequest` fields

| Field | Type | Description |
|---|---|---|
| `deploymentResourcePool` | GoogleCloudAiplatformV1DeploymentResourcePool | Required. The DeploymentResourcePool to create. |
| `deploymentResourcePoolId` | string | Required. The ID to use for the DeploymentResourcePool, which will become the final component of the DeploymentResourcePool's resource name. The maximum length is 63 characters, and valid characters are `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`. |

### `GoogleCloudAiplatformV1CreateEndpointOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deploymentStage` | string enum | Output only. The deployment stage of the model. Only populated if this CreateEndpoint request deploys a model at the same time. Values: `DEPLOYMENT_STAGE_UNSPECIFIED`, `STARTING_DEPLOYMENT`, `PREPARING_MODEL`, `CREATING_SERVING_CLUSTER`, `ADDING_NODES_TO_CLUSTER`, `GETTING_CONTAINER_IMAGE`, `STARTING_MODEL_SERVER`, `FINISHING_UP`, `DEPLOYMENT_TERMINATED`, `SUCCESSFULLY_DEPLOYED`, `FAILED_TO_DEPLOY`. |
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1CreateEntityTypeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for EntityType. |

### `GoogleCloudAiplatformV1CreateFeatureGroupOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for FeatureGroup. |

### `GoogleCloudAiplatformV1CreateFeatureOnlineStoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for FeatureOnlineStore. |

### `GoogleCloudAiplatformV1CreateFeatureOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Feature. |

### `GoogleCloudAiplatformV1CreateFeatureRequest` fields

| Field | Type | Description |
|---|---|---|
| `feature` | GoogleCloudAiplatformV1Feature | Required. The Feature to create. |
| `featureId` | string | Required. The ID to use for the Feature, which will become the final component of the Feature's resource name. This value may be up to 128 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number. The value must be unique within an EntityType/FeatureGroup. |
| `parent` | string | Required. The resource name of the EntityType or FeatureGroup to create a Feature. Format for entity_type as parent: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` Format for feature_group as parent: `projects/{project}/locations/{location}/featureGroups/{feature_group}` |

### `GoogleCloudAiplatformV1CreateFeatureViewOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for FeatureView Create. |

### `GoogleCloudAiplatformV1CreateFeaturestoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Featurestore. |

### `GoogleCloudAiplatformV1CreateIndexEndpointOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1CreateIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |
| `nearestNeighborSearchOperationMetadata` | GoogleCloudAiplatformV1NearestNeighborSearchOperationMetadata | The operation metadata with regard to Matching Engine Index operation. |

### `GoogleCloudAiplatformV1CreateMetadataStoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for creating a MetadataStore. |

### `GoogleCloudAiplatformV1CreateNotebookExecutionJobOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |
| `progressMessage` | string | A human-readable message that shows the intermediate progress details of NotebookRuntime. |

### `GoogleCloudAiplatformV1CreateNotebookExecutionJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `notebookExecutionJob` | GoogleCloudAiplatformV1NotebookExecutionJob | Required. The NotebookExecutionJob to create. |
| `notebookExecutionJobId` | string | Optional. User specified ID for the NotebookExecutionJob. |
| `parent` | string | Required. The resource name of the Location to create the NotebookExecutionJob. Format: `projects/{project}/locations/{location}` |

### `GoogleCloudAiplatformV1CreateNotebookRuntimeTemplateOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1CreateOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Common part of operation metadata. |

### `GoogleCloudAiplatformV1CreatePersistentResourceOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for PersistentResource. |
| `progressMessage` | string | Progress Message for Create LRO |

### `GoogleCloudAiplatformV1CreatePipelineJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The resource name of the Location to create the PipelineJob in. Format: `projects/{project}/locations/{location}` |
| `pipelineJob` | GoogleCloudAiplatformV1PipelineJob | Required. The PipelineJob to create. |
| `pipelineJobId` | string | The ID to use for the PipelineJob, which will become the final component of the PipelineJob name. If not provided, an ID will be automatically generated. This value should be less than 128 characters, and valid characters are `/a-z-/`. |

### `GoogleCloudAiplatformV1CreateRegistryFeatureOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Feature. |

### `GoogleCloudAiplatformV1CreateServingProfileOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Output only. The standard operation metadata for Vertex AI. |

### `GoogleCloudAiplatformV1CreateSpecialistPoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1CreateTensorboardOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Tensorboard. |

### `GoogleCloudAiplatformV1CreateTensorboardRunRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The resource name of the TensorboardExperiment to create the TensorboardRun in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `tensorboardRun` | GoogleCloudAiplatformV1TensorboardRun | Required. The TensorboardRun to create. |
| `tensorboardRunId` | string | Required. The ID to use for the Tensorboard run, which becomes the final component of the Tensorboard run's resource name. This value should be 1-128 characters, and valid characters are `/a-z-/`. |

### `GoogleCloudAiplatformV1CreateTensorboardTimeSeriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. The resource name of the TensorboardRun to create the TensorboardTimeSeries in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `tensorboardTimeSeries` | GoogleCloudAiplatformV1TensorboardTimeSeries | Required. The TensorboardTimeSeries to create. |
| `tensorboardTimeSeriesId` | string | Optional. The user specified unique ID to use for the TensorboardTimeSeries, which becomes the final component of the TensorboardTimeSeries's resource name. This value should match "a-z0-9{0, 127}" |

### `GoogleCloudAiplatformV1CsvDestination` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudAiplatformV1GcsDestination | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1CsvSource` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudAiplatformV1GcsSource | Required. Google Cloud Storage location. |

### `GoogleCloudAiplatformV1CustomCodeExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Custom code execution score. |

### `GoogleCloudAiplatformV1CustomCodeExecutionSpec` fields

| Field | Type | Description |
|---|---|---|
| `evaluationFunction` | string | Required. Python function. Expected user to define the following function, e.g.: def evaluate(instance: dict\[str, Any\]) -> float: Please include this function signature in the code snippet. Instance is the evaluation instance, any fields populated in the instance are available to the function as instance\[field_name\]. Example: Example input: instance= EvaluationInstance( response=EvaluationInstance.InstanceData(text="The answer is 4."), reference=EvaluationInstance.InstanceData(text="4") ) Example converted input: { 'response': {'text': 'The answer is 4.'}, 'reference': {'text': '4'} } Example python function: def evaluate(instance: dict\[str, Any\]) -> float: if instance'response' == instance'reference': return 1.0 return 0.0 CustomCodeExecutionSpec is also supported in Batch Evaluation (EvalDataset RPC) and Tuning Evaluation. Each line in the input jsonl file will be converted to dict\[str, Any\] and passed to the evaluation function. |

### `GoogleCloudAiplatformV1CustomJob` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time when the CustomJob was created. |
| `displayName` | string | Required. The display name of the CustomJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key options for a CustomJob. If this is set, then all resources created by the CustomJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the CustomJob entered any of the following states: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when job's state is `JOB_STATE_FAILED` or `JOB_STATE_CANCELLED`. |
| `jobSpec` | GoogleCloudAiplatformV1CustomJobSpec | Required. Job spec. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize CustomJobs. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Output only. Resource name of a CustomJob. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `startTime` | string (google-datetime) | Output only. Time when the CustomJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `updateTime` | string (google-datetime) | Output only. Time when the CustomJob was most recently updated. |
| `webAccessUris` | `map<string, string>` | Output only. URIs for accessing interactive shells (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) (one URI for each training node). Only available if job_spec.enable_web_access is `true`. The keys are names of each node in the training job; for example, `workerpool0-0` for the primary node, `workerpool1-0` for the first node in the second worker pool, and `workerpool1-1` for the second node in the second worker pool. The values are the URIs for each node's interactive shell. |

### `GoogleCloudAiplatformV1CustomJobSpec` fields

| Field | Type | Description |
|---|---|---|
| `baseOutputDirectory` | GoogleCloudAiplatformV1GcsDestination | The Cloud Storage location to store the output of this CustomJob or HyperparameterTuningJob. For HyperparameterTuningJob, the baseOutputDirectory of each child CustomJob backing a Trial is set to a subdirectory of name id under its parent HyperparameterTuningJob's baseOutputDirectory. The following Vertex AI environment variables will be passed to containers or python modules when this field is set: For CustomJob: \* AIP_MODEL_DIR = `/model/` \* AIP_CHECKPOINT_DIR = `/checkpoints/` \* AIP_TENSORBOARD_LOG_DIR = `/logs/` For CustomJob backing a Trial of HyperparameterTuningJob: \* AIP_MODEL_DIR = `//model/` \* AIP_CHECKPOINT_DIR = `//checkpoints/` \* AIP_TENSORBOARD_LOG_DIR = `//logs/` |
| `enableDashboardAccess` | boolean | Optional. Whether you want Vertex AI to enable access to the customized dashboard in training chief container. If set to `true`, you can access the dashboard at the URIs given by CustomJob.web_access_uris or Trial.web_access_uris (within HyperparameterTuningJob.trials). |
| `enableWebAccess` | boolean | Optional. Whether you want Vertex AI to enable interactive shell access (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) to training containers. If set to `true`, you can access interactive shells at the URIs given by CustomJob.web_access_uris or Trial.web_access_uris (within HyperparameterTuningJob.trials). |
| `experiment` | string | Optional. The Experiment associated with this job. Format: `projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}` |
| `experimentRun` | string | Optional. The Experiment Run associated with this job. Format: `projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}-{experiment-run-name}` |
| `models` | `array<string>` | Optional. The name of the Model resources for which to generate a mapping to artifact URIs. Applicable only to some of the Google-provided custom jobs. Format: `projects/{project}/locations/{location}/models/{model}` In order to retrieve a specific version of the model, also provide the version ID or version alias. Example: `projects/{project}/locations/{location}/models/{model}@2` or `projects/{project}/locations/{location}/models/{model}@golden` If no version ID or alias is specified, the "default" version will be returned. The "default" version alias is created for the first version of the model, and can be moved to other versions later on. There will be exactly one default version. |
| `network` | string | Optional. The full name of the Compute Engine network to which the Job should be peered. For example, `projects/12345/global/networks/myVPC`. Format is of the form `projects/{project}/global/networks/{network}`. Where {project} is a project number, as in `12345`, and {network} is a network name. To specify this field, you must have already configured VPC Network Peering for Vertex AI (https://cloud.google.com/vertex-ai/docs/general/vpc-peering). If this field is left unspecified, the job is not peered with any network. |
| `persistentResourceId` | string | Optional. The ID of the PersistentResource in the same Project and Location which to run If this is specified, the job will be run on existing machines held by the PersistentResource instead of on-demand short-live machines. The network and CMEK configs on the job should be consistent with those on the PersistentResource, otherwise, the job will be rejected. |
| `protectedArtifactLocationId` | string | The ID of the location to store protected artifacts. e.g. us-central1. Populate only when the location is different than CustomJob location. List of supported locations: https://cloud.google.com/vertex-ai/docs/general/locations |
| `pscInterfaceConfig` | GoogleCloudAiplatformV1PscInterfaceConfig | Optional. Configuration for PSC-I for CustomJob. |
| `reservedIpRanges` | `array<string>` | Optional. A list of names for the reserved ip ranges under the VPC network that can be used for this job. If set, we will deploy the job within the provided ip ranges. Otherwise, the job will be deployed to any ip ranges under the provided VPC network. Example: \['vertex-ai-ip-range'\]. |
| `scheduling` | GoogleCloudAiplatformV1Scheduling | Scheduling options for a CustomJob. |
| `serviceAccount` | string | Specifies the service account for workload run-as account. Users submitting jobs must have act-as permission on this run-as account. If unspecified, the Vertex AI Custom Code Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) for the CustomJob's project is used. |
| `tensorboard` | string | Optional. The name of a Vertex AI Tensorboard resource to which this CustomJob will upload Tensorboard logs. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `workerPoolSpecs` | `array<GoogleCloudAiplatformV1WorkerPoolSpec>` | Required. The spec of the worker pools including machine type and Docker image. All worker pools except the first one are optional and can be skipped by providing an empty value. |

### `GoogleCloudAiplatformV1CustomOutput` fields

| Field | Type | Description |
|---|---|---|
| `rawOutputs` | GoogleCloudAiplatformV1RawOutput | Output only. List of raw output strings. |

### `GoogleCloudAiplatformV1CustomOutputFormatConfig` fields

| Field | Type | Description |
|---|---|---|
| `returnRawOutput` | boolean | Optional. Whether to return raw output. |

### `GoogleCloudAiplatformV1DataAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataAgent` | string | Required. The resource name of the Gemini Data Analytics data agent. Format: `projects/{project}/locations/{location}/dataAgents/{data_agent}`. For example: `projects/123/locations/us-central1/dataAgents/my-agent`. |

### `GoogleCloudAiplatformV1DataItem` fields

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

### `GoogleCloudAiplatformV1DataItemView` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GoogleCloudAiplatformV1Annotation>` | The Annotations on the DataItem. If too many Annotations should be returned for the DataItem, this field will be truncated per annotations_limit in request. If it was, then the has_truncated_annotations will be set to true. |
| `dataItem` | GoogleCloudAiplatformV1DataItem | The DataItem. |
| `hasTruncatedAnnotations` | boolean | True if and only if the Annotations field has been truncated. It happens if more Annotations for this DataItem met the request's annotation_filter than are allowed to be returned by annotations_limit. Note that if Annotations field is not being returned due to field mask, then this field will not be set to true no matter how many Annotations are there. |

### `GoogleCloudAiplatformV1DataLabelingJob` fields

| Field | Type | Description |
|---|---|---|
| `activeLearningConfig` | GoogleCloudAiplatformV1ActiveLearningConfig | Parameters that configure the active learning pipeline. Active learning will label the data incrementally via several iterations. For every iteration, it will select a batch of data based on the sampling strategy. |
| `annotationLabels` | `map<string, string>` | Labels to assign to annotations generated by this DataLabelingJob. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this DataLabelingJob was created. |
| `currentSpend` | GoogleTypeMoney | Output only. Estimated cost(in US dollars) that the DataLabelingJob has incurred to date. |
| `datasets` | `array<string>` | Required. Dataset resource names. Right now we only support labeling from a single Dataset. Format: `projects/{project}/locations/{location}/datasets/{dataset}` |
| `displayName` | string | Required. The user-defined name of the DataLabelingJob. The name can be up to 128 characters long and can consist of any UTF-8 characters. Display name of a DataLabelingJob. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for a DataLabelingJob. If set, this DataLabelingJob will be secured by this key. Note: Annotations created in the DataLabelingJob are associated with the EncryptionSpec of the Dataset they are exported to. |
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

### `GoogleCloudAiplatformV1Dataset` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Dataset was created. |
| `dataItemCount` | string (int64) | Output only. The number of DataItems in this Dataset. Only apply for non-structured Dataset. |
| `description` | string | The description of the Dataset. |
| `displayName` | string | Required. The user-defined name of the Dataset. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for a Dataset. If set, this Dataset and all sub-resources of this Dataset will be secured by this key. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Datasets. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Dataset (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. Following system labels exist for each Dataset: \* "aiplatform.googleapis.com/dataset_metadata_schema": output only, its value is the metadata_schema's title. |
| `metadata` | any | Required. Additional information about the Dataset. |
| `metadataArtifact` | string | Output only. The resource name of the Artifact that was created in MetadataStore when creating the Dataset. The Artifact resource name pattern is `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`. |
| `metadataSchemaUri` | string | Required. Points to a YAML file stored on Google Cloud Storage describing additional information about the Dataset. The schema is defined as an OpenAPI 3.0.2 Schema Object. The schema files that can be used here are found in gs://google-cloud-aiplatform/schema/dataset/metadata/. |
| `modelReference` | string | Optional. Reference to the public base model last used by the dataset. Only set for prompt datasets. |
| `name` | string | Output only. Identifier. The resource name of the Dataset. Format: `projects/{project}/locations/{location}/datasets/{dataset}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `savedQueries` | `array<GoogleCloudAiplatformV1SavedQuery>` | All SavedQueries belong to the Dataset will be returned in List/Get Dataset response. The annotation_specs field will not be populated except for UI cases which will only use annotation_spec_count. In CreateDataset request, a SavedQuery is created together if this field is set, up to one SavedQuery can be set in CreateDatasetRequest. The SavedQuery should not contain any AnnotationSpec. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Dataset was last updated. |

### `GoogleCloudAiplatformV1DatasetCustomMetric` fields

| Field | Type | Description |
|---|---|---|
| `aggregationFunction` | string | Required. The Python code string containing the aggregation function. Expected function signature: `def aggregate(instances: list[dict[str, Any]]) -> dict[str, float]:` The `instances` argument is a list of dictionaries, where each dictionary represents a single evaluation result item. The structure of each dictionary corresponds to the fields in the `EvaluationResult` message. This includes: - `"request"`: Contains the original input data and model inputs (from `EvaluationResult.EvaluationRequest`). - `"candidate_results"`: Contains the results of any instance-level metrics (from `EvaluationResult.CandidateResults`). Example of a single item in the `instances` list: { "request": { "prompt": {"text": "What is the capital of France?"}, "golden_response": {"text": "Paris"}, "candidate_responses": \[{"candidate": "model-v1", "text": "Paris"}\] }, "candidate_results": \[ {"metric": "exact_match", "score": 1.0}, {"metric": "bleu", "score": 0.9} \] } |
| `displayName` | string | Optional. A display name for this custom summary metric. Used to prefix keys in the output summaryMetrics map. If not provided, a default name like "dataset_custom_metric_1", "dataset_custom_metric_2", etc., will be generated based on the order in the repeated field. |

### `GoogleCloudAiplatformV1DatasetDistribution` fields

| Field | Type | Description |
|---|---|---|
| `buckets` | `array<GoogleCloudAiplatformV1DatasetDistributionDistributionBucket>` | Output only. Defines the histogram bucket. |
| `max` | number (double) | Output only. The maximum of the population values. |
| `mean` | number (double) | Output only. The arithmetic mean of the values in the population. |
| `median` | number (double) | Output only. The median of the values in the population. |
| `min` | number (double) | Output only. The minimum of the population values. |
| `p5` | number (double) | Output only. The 5th percentile of the values in the population. |
| `p95` | number (double) | Output only. The 95th percentile of the values in the population. |
| `sum` | number (double) | Output only. Sum of a given population of values. |

### `GoogleCloudAiplatformV1DatasetDistributionDistributionBucket` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | Output only. Number of values in the bucket. |
| `left` | number (double) | Output only. Left bound of the bucket. |
| `right` | number (double) | Output only. Right bound of the bucket. |

### `GoogleCloudAiplatformV1DatasetVersion` fields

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

### `GoogleCloudAiplatformV1DedicatedResources` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingMetricSpecs` | `array<GoogleCloudAiplatformV1AutoscalingMetricSpec>` | Immutable. The metric specifications that overrides a resource utilization metric (CPU utilization, accelerator's duty cycle, and so on) target value (default to 60 if not set). At most one entry is allowed per metric. If machine_spec.accelerator_count is above 0, the autoscaling will be based on both CPU utilization and accelerator's duty cycle metrics and scale up when either metrics exceeds its target value while scale down if both metrics are under their target value. The default target value is 60 for both metrics. If machine_spec.accelerator_count is 0, the autoscaling will be based on CPU utilization metric only with default target value 60 if not explicitly set. For example, in the case of Online Prediction, if you want to override target CPU utilization to 80, you should set autoscaling_metric_specs.metric_name to `aiplatform.googleapis.com/prediction/online/cpu/utilization` and autoscaling_metric_specs.target to `80`. |
| `machineSpec` | GoogleCloudAiplatformV1MachineSpec | Required. Immutable. The specification of a single machine being used. |
| `maxReplicaCount` | integer (int32) | Immutable. The maximum number of replicas that may be deployed on when the traffic against it increases. If the requested value is too large, the deployment will error, but if deployment succeeds then the ability to scale to that many replicas is guaranteed (barring service outages). If traffic increases beyond what its replicas at maximum may handle, a portion of the traffic will be dropped. If this value is not provided, will use min_replica_count as the default value. The value of this field impacts the charge against Agent Platform CPU and GPU quotas. Specifically, you will be charged for (max_replica_count \* number of cores in the selected machine type) and (max_replica_count \* number of GPUs per replica in the selected machine type). |
| `minReplicaCount` | integer (int32) | Required. Immutable. The minimum number of machine replicas that will be always deployed on. This value must be greater than or equal to 1. If traffic increases, it may dynamically be deployed onto more replicas, and as traffic decreases, some of these extra replicas may be freed. |
| `requiredReplicaCount` | integer (int32) | Optional. Number of required available replicas for the deployment to succeed. This field is only needed when partial deployment/mutation is desired. If set, the deploy/mutate operation will succeed once available_replica_count reaches required_replica_count, and the rest of the replicas will be retried. If not set, the default required_replica_count will be min_replica_count. |
| `spot` | boolean | Optional. If true, schedule the deployment workload on spot VMs (https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms). |

### `GoogleCloudAiplatformV1DeleteFeatureValuesOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for Featurestore delete Features values. |

### `GoogleCloudAiplatformV1DeleteFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `selectEntity` | GoogleCloudAiplatformV1DeleteFeatureValuesRequestSelectEntity | Select feature values to be deleted by specifying entities. |
| `selectTimeRangeAndFeature` | GoogleCloudAiplatformV1DeleteFeatureValuesRequestSelectTimeRangeAndFeature | Select feature values to be deleted by specifying time range and features. |

### `GoogleCloudAiplatformV1DeleteFeatureValuesRequestSelectEntity` fields

| Field | Type | Description |
|---|---|---|
| `entityIdSelector` | GoogleCloudAiplatformV1EntityIdSelector | Required. Selectors choosing feature values of which entity id to be deleted from the EntityType. |

### `GoogleCloudAiplatformV1DeleteFeatureValuesRequestSelectTimeRangeAndFeature` fields

| Field | Type | Description |
|---|---|---|
| `featureSelector` | GoogleCloudAiplatformV1FeatureSelector | Required. Selectors choosing which feature values to be deleted from the EntityType. |
| `skipOnlineStorageDelete` | boolean | If set, data will not be deleted from online storage. When time range is older than the data in online storage, setting this to be true will make the deletion have no impact on online serving. |
| `timeRange` | GoogleTypeInterval | Required. Select feature generated within a half-inclusive time range. The time range is lower inclusive and upper exclusive. |

### `GoogleCloudAiplatformV1DeleteFeatureValuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `selectEntity` | GoogleCloudAiplatformV1DeleteFeatureValuesResponseSelectEntity | Response for request specifying the entities to delete |
| `selectTimeRangeAndFeature` | GoogleCloudAiplatformV1DeleteFeatureValuesResponseSelectTimeRangeAndFeature | Response for request specifying time range and feature |

### `GoogleCloudAiplatformV1DeleteFeatureValuesResponseSelectEntity` fields

| Field | Type | Description |
|---|---|---|
| `offlineStorageDeletedEntityRowCount` | string (int64) | The count of deleted entity rows in the offline storage. Each row corresponds to the combination of an entity ID and a timestamp. One entity ID can have multiple rows in the offline storage. |
| `onlineStorageDeletedEntityCount` | string (int64) | The count of deleted entities in the online storage. Each entity ID corresponds to one entity. |

### `GoogleCloudAiplatformV1DeleteFeatureValuesResponseSelectTimeRangeAndFeature` fields

| Field | Type | Description |
|---|---|---|
| `impactedFeatureCount` | string (int64) | The count of the features or columns impacted. This is the same as the feature count in the request. |
| `offlineStorageModifiedEntityRowCount` | string (int64) | The count of modified entity rows in the offline storage. Each row corresponds to the combination of an entity ID and a timestamp. One entity ID can have multiple rows in the offline storage. Within each row, only the features specified in the request are deleted. |
| `onlineStorageModifiedEntityCount` | string (int64) | The count of modified entities in the online storage. Each entity ID corresponds to one entity. Within each entity, only the features specified in the request are deleted. |

### `GoogleCloudAiplatformV1DeleteFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The ID of the deleted file. |
| `type` | string | The object type. Always `file_deleted`. |

### `GoogleCloudAiplatformV1DeleteMetadataStoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Operation metadata for deleting a MetadataStore. |

### `GoogleCloudAiplatformV1DeleteOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | Generic operation metadata. |

### `GoogleCloudAiplatformV1DeleteOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1DeployIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | The unique index id specified by user |
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1DeployIndexRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndex` | GoogleCloudAiplatformV1DeployedIndex | Required. The DeployedIndex to be created within the IndexEndpoint. |

### `GoogleCloudAiplatformV1DeployIndexResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndex` | GoogleCloudAiplatformV1DeployedIndex | The DeployedIndex that had been deployed in the IndexEndpoint. |

### `GoogleCloudAiplatformV1DeployModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deploymentStage` | string enum | Output only. The deployment stage of the model. Values: `DEPLOYMENT_STAGE_UNSPECIFIED`, `STARTING_DEPLOYMENT`, `PREPARING_MODEL`, `CREATING_SERVING_CLUSTER`, `ADDING_NODES_TO_CLUSTER`, `GETTING_CONTAINER_IMAGE`, `STARTING_MODEL_SERVER`, `FINISHING_UP`, `DEPLOYMENT_TERMINATED`, `SUCCESSFULLY_DEPLOYED`, `FAILED_TO_DEPLOY`. |
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1DeployModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModel` | GoogleCloudAiplatformV1DeployedModel | Required. The DeployedModel to be created within the Endpoint. Note that Endpoint.traffic_split must be updated for the DeployedModel to start receiving traffic, either as part of this call, or via EndpointService.UpdateEndpoint. |
| `trafficSplit` | `map<string, integer (int32)>` | A map from a DeployedModel's ID to the percentage of this Endpoint's traffic that should be forwarded to that DeployedModel. If this field is non-empty, then the Endpoint's traffic_split will be overwritten with it. To refer to the ID of the just being deployed Model, a "0" should be used, and the actual ID of the new DeployedModel will be filled in its place by this method. The traffic percentage values must add up to 100. If this field is empty, then the Endpoint's traffic_split is not updated. |

### `GoogleCloudAiplatformV1DeployModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployedModel` | GoogleCloudAiplatformV1DeployedModel | The DeployedModel that had been deployed in the Endpoint. |

### `GoogleCloudAiplatformV1DeployOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `destination` | string | Output only. The resource name of the Location to deploy the model in. Format: `projects/{project}/locations/{location}` |
| `genericMetadata` | GoogleCloudAiplatformV1GenericOperationMetadata | The operation generic information. |
| `modelId` | string | Output only. The model id to be used at query time. |
| `projectNumber` | string (int64) | Output only. The project number where the deploy model request is sent. |
| `publisherModel` | string | Output only. The name of the model resource. |

### `GoogleCloudAiplatformV1DeployRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployConfig` | GoogleCloudAiplatformV1DeployRequestDeployConfig | Optional. The deploy config to use for the deployment. If not specified, the default deploy config will be used. |
| `endpointConfig` | GoogleCloudAiplatformV1DeployRequestEndpointConfig | Optional. The endpoint config to use for the deployment. If not specified, the default endpoint config will be used. |
| `huggingFaceModelId` | string | The Hugging Face model to deploy. Format: Hugging Face model ID like `google/gemma-2-2b-it`. |
| `modelConfig` | GoogleCloudAiplatformV1DeployRequestModelConfig | Optional. The model config to use for the deployment. If not specified, the default model config will be used. |
| `publisherModelName` | string | The Model Garden model to deploy. Format: `publishers/{publisher}/models/{publisher_model}@{version_id}`, or `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`. |

### `GoogleCloudAiplatformV1DeployRequestDeployConfig` fields

| Field | Type | Description |
|---|---|---|
| `dedicatedResources` | GoogleCloudAiplatformV1DedicatedResources | Optional. The dedicated resources to use for the endpoint. If not set, the default resources will be used. |
| `fastTryoutEnabled` | boolean | Optional. If true, enable the QMT fast tryout feature for this model if possible. |
| `systemLabels` | `map<string, string>` | Optional. System labels for Model Garden deployments. These labels are managed by Google and for tracking purposes only. |

### `GoogleCloudAiplatformV1DeployRequestEndpointConfig` fields

| Field | Type | Description |
|---|---|---|
| `dedicatedEndpointDisabled` | boolean | Optional. By default, if dedicated endpoint is enabled and private service connect config is not set, the endpoint will be exposed through a dedicated DNS \[Endpoint.dedicated_endpoint_dns\]. If private service connect config is set, the endpoint will be exposed through private service connect. Your request to the dedicated DNS will be isolated from other users' traffic and will have better performance and reliability. Note: Once you enabled dedicated endpoint, you won't be able to send request to the shared DNS {region}-aiplatform.googleapis.com. The limitations will be removed soon. If this field is set to true, the dedicated endpoint will be disabled and the deployed model will be exposed through the shared DNS {region}-aiplatform.googleapis.com. |
| `dedicatedEndpointEnabled` | boolean | Optional. Deprecated. Use dedicated_endpoint_disabled instead. If true, the endpoint will be exposed through a dedicated DNS \[Endpoint.dedicated_endpoint_dns\]. Your request to the dedicated DNS will be isolated from other users' traffic and will have better performance and reliability. Note: Once you enabled dedicated endpoint, you won't be able to send request to the shared DNS {region}-aiplatform.googleapis.com. The limitations will be removed soon. REST JSON field name of the replacement (a separate field with its own type; see its row): `dedicatedEndpointDisabled` (`dedicated_endpoint_disabled` in the description). |
| `endpointDisplayName` | string | Optional. The user-specified display name of the endpoint. If not set, a default name will be used. |
| `endpointUserId` | string | Optional. Immutable. The ID to use for endpoint, which will become the final component of the endpoint resource name. If not provided, Vertex AI will generate a value for this ID. If the first character is a letter, this value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The last character must be a letter or number. If the first character is a number, this value may be up to 9 characters, and valid characters are `[0-9]` with no leading zeros. When using HTTP/JSON, this field is populated based on a query string argument, such as `?endpoint_id=12345`. This is the fallback for fields that are not included in either the URI or the body. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your Endpoints. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1PrivateServiceConnectConfig | Optional. Configuration for private service connect. If set, the endpoint will be exposed through private service connect. |

### `GoogleCloudAiplatformV1DeployRequestModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `acceptEula` | boolean | Optional. Whether the user accepts the End User License Agreement (EULA) for the model. |
| `containerSpec` | GoogleCloudAiplatformV1ModelContainerSpec | Optional. The specification of the container that is to be used when deploying. If not set, the default container spec will be used. |
| `huggingFaceAccessToken` | string | Optional. The Hugging Face read access token used to access the model artifacts of gated models. |
| `huggingFaceCacheEnabled` | boolean | Optional. If true, the model will deploy with a cached version instead of directly downloading the model artifacts from Hugging Face. This is suitable for VPC-SC users with limited internet access. |
| `modelDisplayName` | string | Optional. The user-specified display name of the uploaded model. If not set, a default name will be used. |
| `modelUserId` | string | Optional. The ID to use for the uploaded Model, which will become the final component of the model resource name. When not provided, Vertex AI will generate a value for this ID. When Model Registry model is provided, this field will be ignored. This value may be up to 63 characters, and valid characters are `[a-z0-9_-]`. The first character cannot be a number or hyphen. |

### `GoogleCloudAiplatformV1DeployResponse` fields

| Field | Type | Description |
|---|---|---|
| `endpoint` | string | Output only. The name of the Endpoint created. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | string | Output only. The name of the Model created. Format: `projects/{project}/locations/{location}/models/{model}` |
| `publisherModel` | string | Output only. The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisher_model}@{version_id}`, or `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001` |

### `GoogleCloudAiplatformV1DeployedIndex` fields

| Field | Type | Description |
|---|---|---|
| `automaticResources` | GoogleCloudAiplatformV1AutomaticResources | Optional. A description of resources that the DeployedIndex uses, which to large degree are decided by Vertex AI, and optionally allows only a modest additional configuration. If min_replica_count is not set, the default value is 2 (we don't provide SLA when min_replica_count=1). If max_replica_count is not set, the default value is min_replica_count. The max allowed replica count is 1000. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the DeployedIndex was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1DedicatedResources | Optional. A description of resources that are dedicated to the DeployedIndex, and that need a higher degree of manual configuration. The field min_replica_count must be set to a value strictly greater than 0, or else validation will fail. We don't provide SLA when min_replica_count=1. If max_replica_count is not set, the default value is min_replica_count. The max allowed replica count is 1000. Available machine types for SMALL shard: e2-standard-2 and all machine types available for MEDIUM and LARGE shard. Available machine types for MEDIUM shard: e2-standard-16 and all machine types available for LARGE shard. Available machine types for LARGE shard: e2-highmem-16, n2d-standard-32. n1-standard-16 and n1-standard-32 are still available, but we recommend e2-standard-16 and e2-highmem-16 for cost efficiency. |
| `deployedIndexAuthConfig` | GoogleCloudAiplatformV1DeployedIndexAuthConfig | Optional. If set, the authentication is enabled for the private endpoint. |
| `deploymentGroup` | string | Optional. The deployment group can be no longer than 64 characters (eg: 'test', 'prod'). If not set, we will use the 'default' deployment group. Creating `deployment_groups` with `reserved_ip_ranges` is a recommended practice when the peered network has multiple peering ranges. This creates your deployments from predictable IP spaces for easier traffic administration. Also, one deployment_group (except 'default') can only be used with the same reserved_ip_ranges which means if the deployment_group has been used with reserved_ip_ranges: \[a, b, c\], using it with \[a, b\] or \[d, e\] is disallowed. Note: we only support up to 5 deployment groups(not including 'default'). |
| `deploymentTier` | string enum | Optional. The deployment tier that the index is deployed to. DEPLOYMENT_TIER_UNSPECIFIED will use a system-chosen default tier. Values: `DEPLOYMENT_TIER_UNSPECIFIED`, `STORAGE`. |
| `displayName` | string | The display name of the DeployedIndex. If not provided upon creation, the Index's display_name is used. |
| `enableAccessLogging` | boolean | Optional. If true, private endpoint's access logs are sent to Cloud Logging. These logs are like standard server access logs, containing information like timestamp and latency for each MatchRequest. Note that logs may incur a cost, especially if the deployed index receives a high queries per second rate (QPS). Estimate your costs before enabling this option. |
| `enableDatapointUpsertLogging` | boolean | Optional. If true, logs to Cloud Logging errors relating to datapoint upserts. Under normal operation conditions, these log entries should be very rare. However, if incompatible datapoint updates are being uploaded to an index, a high volume of log entries may be generated in a short period of time. Note that logs may incur a cost, especially if the deployed index receives a high volume of datapoint upserts. Estimate your costs before enabling this option. |
| `id` | string | Required. The user specified ID of the DeployedIndex. The ID can be up to 128 characters long and must start with a letter and only contain letters, numbers, and underscores. The ID must be unique within the project it is created in. |
| `index` | string | Required. The name of the Index this is the deployment of. We may refer to this Index as the DeployedIndex's "original" Index. |
| `indexSyncTime` | string (google-datetime) | Output only. The DeployedIndex may depend on various data on its original Index. Additionally when certain changes to the original Index are being done (e.g. when what the Index contains is being changed) the DeployedIndex may be asynchronously updated in the background to reflect these changes. If this timestamp's value is at least the Index.update_time of the original Index, it means that this DeployedIndex and the original Index are in sync. If this timestamp is older, then to see which updates this DeployedIndex already contains (and which it does not), one must list the operations that are running on the original Index. Only the successfully completed Operations with update_time equal or before this sync time are contained in this DeployedIndex. |
| `privateEndpoints` | GoogleCloudAiplatformV1IndexPrivateEndpoints | Output only. Provides paths for users to send requests directly to the deployed index services running on Cloud via private services access. This field is populated if network is configured. |
| `pscAutomationConfigs` | `array<GoogleCloudAiplatformV1PSCAutomationConfig>` | Optional. If set for PSC deployed index, PSC connection will be automatically created after deployment is done and the endpoint information is populated in private_endpoints.psc_automated_endpoints. |
| `reservedIpRanges` | `array<string>` | Optional. A list of reserved ip ranges under the VPC network that can be used for this DeployedIndex. If set, we will deploy the index within the provided ip ranges. Otherwise, the index might be deployed to any ip ranges under the provided VPC network. The value should be the name of the address (https://cloud.google.com/compute/docs/reference/rest/v1/addresses) Example: \['vertex-ai-ip-range'\]. For more information about subnets and network IP ranges, please see https://cloud.google.com/vpc/docs/subnets#manually_created_subnet_ip_ranges. |

### `GoogleCloudAiplatformV1DeployedIndexAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `authProvider` | GoogleCloudAiplatformV1DeployedIndexAuthConfigAuthProvider | Defines the authentication provider that the DeployedIndex uses. |

### `GoogleCloudAiplatformV1DeployedIndexAuthConfigAuthProvider` fields

| Field | Type | Description |
|---|---|---|
| `allowedIssuers` | `array<string>` | A list of allowed JWT issuers. Each entry must be a valid Google service account, in the following format: `service-account-name@project-id.iam.gserviceaccount.com` |
| `audiences` | `array<string>` | The list of JWT audiences (https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32#section-4.1.3). that are allowed to access. A JWT containing any of these audiences will be accepted. |

### `GoogleCloudAiplatformV1DeployedIndexRef` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | Immutable. The ID of the DeployedIndex in the above IndexEndpoint. |
| `displayName` | string | Output only. The display name of the DeployedIndex. |
| `indexEndpoint` | string | Immutable. A resource name of the IndexEndpoint. |

### `GoogleCloudAiplatformV1DeployedModel` fields

| Field | Type | Description |
|---|---|---|
| `automaticResources` | GoogleCloudAiplatformV1AutomaticResources | A description of resources that to large degree are decided by Vertex AI, and require only a modest additional configuration. |
| `checkpointId` | string | The checkpoint id of the model. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the DeployedModel was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1DedicatedResources | A description of resources that are dedicated to the DeployedModel, and that need a higher degree of manual configuration. |
| `disableContainerLogging` | boolean | For custom-trained Models and AutoML Tabular Models, the container of the DeployedModel instances will send `stderr` and `stdout` streams to Cloud Logging by default. Please note that the logs incur cost, which are subject to Cloud Logging pricing (https://cloud.google.com/logging/pricing). User can disable container logging by setting this flag to true. |
| `disableExplanations` | boolean | If true, deploy the model without explainable feature, regardless the existence of Model.explanation_spec or explanation_spec. |
| `displayName` | string | The display name of the DeployedModel. If not provided upon creation, the Model's display_name is used. |
| `enableAccessLogging` | boolean | If true, online prediction access logs are sent to Cloud Logging. These logs are like standard server access logs, containing information like timestamp and latency for each prediction request. Note that logs may incur a cost, especially if your project receives prediction requests at a high queries per second rate (QPS). Estimate your costs before enabling this option. |
| `explanationSpec` | GoogleCloudAiplatformV1ExplanationSpec | Explanation configuration for this DeployedModel. When deploying a Model using EndpointService.DeployModel, this value overrides the value of Model.explanation_spec. All fields of explanation_spec are optional in the request. If a field of explanation_spec is not populated, the value of the same field of Model.explanation_spec is inherited. If the corresponding Model.explanation_spec is not populated, all fields of the explanation_spec will be used for the explanation configuration. |
| `fasterDeploymentConfig` | GoogleCloudAiplatformV1FasterDeploymentConfig | Configuration for faster model deployment. |
| `gdcConnectedModel` | string | GDC pretrained / Gemini model name. The model name is a plain model name, e.g. gemini-1.5-flash-002. |
| `id` | string | Immutable. The ID of the DeployedModel. If not provided upon deployment, Vertex AI will generate a value for this ID. This value should be 1-10 characters, and valid characters are `/[0-9]/`. |
| `model` | string | The resource name of the Model that this is the deployment of. Note that the Model may be in a different location than the DeployedModel's Endpoint. The resource name may contain version id or version alias to specify the version. Example: `projects/{project}/locations/{location}/models/{model}@2` or `projects/{project}/locations/{location}/models/{model}@golden` if no version is specified, the default version will be deployed. |
| `modelVersionId` | string | Output only. The version ID of the model that is deployed. |
| `privateEndpoints` | GoogleCloudAiplatformV1PrivateEndpoints | Output only. Provide paths for users to send predict/explain/health requests directly to the deployed model services running on Cloud via private services access. This field is populated if network is configured. |
| `serviceAccount` | string | The service account that the DeployedModel's container runs as. Specify the email address of the service account. If this service account is not specified, the container runs as a service account that doesn't have access to the resource project. Users deploying the Model must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `sharedResources` | string | The resource name of the shared DeploymentResourcePool to deploy on. Format: `projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `speculativeDecodingSpec` | GoogleCloudAiplatformV1SpeculativeDecodingSpec | Optional. Spec for configuring speculative decoding. |
| `status` | GoogleCloudAiplatformV1DeployedModelStatus | Output only. Runtime status of the deployed model. |
| `systemLabels` | `map<string, string>` | System labels to apply to Model Garden deployments. System labels are managed by Google for internal use only. |

### `GoogleCloudAiplatformV1DeployedModelRef` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | Immutable. The ID of the Checkpoint deployed in the DeployedModel. |
| `deployedModelId` | string | Immutable. An ID of a DeployedModel in the above Endpoint. |
| `endpoint` | string | Immutable. A resource name of an Endpoint. |

### `GoogleCloudAiplatformV1DeployedModelStatus` fields

| Field | Type | Description |
|---|---|---|
| `availableReplicaCount` | integer (int32) | Output only. The number of available replicas of the deployed model. |
| `lastUpdateTime` | string (google-datetime) | Output only. The time at which the status was last updated. |
| `message` | string | Output only. The latest deployed model's status message (if any). |

### `GoogleCloudAiplatformV1DeploymentResourcePool` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this DeploymentResourcePool was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1DedicatedResources | Required. The underlying DedicatedResources that the DeploymentResourcePool uses. |
| `disableContainerLogging` | boolean | If the DeploymentResourcePool is deployed with custom-trained Models or AutoML Tabular Models, the container(s) of the DeploymentResourcePool will send `stderr` and `stdout` streams to Cloud Logging by default. Please note that the logs incur cost, which are subject to Cloud Logging pricing (https://cloud.google.com/logging/pricing). User can disable container logging by setting this flag to true. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for a DeploymentResourcePool. If set, this DeploymentResourcePool will be secured by this key. Endpoints and the DeploymentResourcePool they deploy in need to have the same EncryptionSpec. |
| `name` | string | Immutable. The resource name of the DeploymentResourcePool. Format: `projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | The service account that the DeploymentResourcePool's container(s) run as. Specify the email address of the service account. If this service account is not specified, the container(s) run as a service account that doesn't have access to the resource project. Users deploying the Models to this DeploymentResourcePool must have the `iam.serviceAccounts.actAs` permission on this service account. |

### `GoogleCloudAiplatformV1DeprovisionSemanticGovernancePolicyEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `force` | boolean | Optional. If true, the operation bypass checks on current state and force the deprovisioning operation. |

### `GoogleCloudAiplatformV1DestinationFeatureSetting` fields

| Field | Type | Description |
|---|---|---|
| `destinationField` | string | Specify the field name in the export destination. If not specified, Feature ID is used. |
| `featureId` | string | Required. The ID of the Feature to apply the setting to. |

### `GoogleCloudAiplatformV1DirectPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1Tensor>` | The prediction input. |
| `parameters` | GoogleCloudAiplatformV1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1DirectPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1Tensor>` | The prediction output. |
| `parameters` | GoogleCloudAiplatformV1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1DirectRawPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `input` | string (byte) | The prediction input. |
| `methodName` | string | Fully qualified name of the API method being invoked to perform predictions. Format: `/namespace.Service/Method/` Example: `/tensorflow.serving.PredictionService/Predict` |

### `GoogleCloudAiplatformV1DirectRawPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `output` | string (byte) | The prediction output. |

### `GoogleCloudAiplatformV1DiskSpec` fields

| Field | Type | Description |
|---|---|---|
| `bootDiskSizeGb` | integer (int32) | Size in GB of the boot disk (default is 100GB). |
| `bootDiskType` | string | Type of the boot disk. For non-A3U machines, the default value is "pd-ssd", for A3U machines, the default value is "hyperdisk-balanced". Valid values: "pd-ssd" (Persistent Disk Solid State Drive), "pd-standard" (Persistent Disk Hard Disk Drive) or "hyperdisk-balanced". |

### `GoogleCloudAiplatformV1DnsPeeringConfig` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Required. The DNS name suffix of the zone being peered to, e.g., "my-internal-domain.corp.". Must end with a dot. |
| `targetNetwork` | string | Required. The VPC network name in the target_project where the DNS zone specified by 'domain' is visible. |
| `targetProject` | string | Required. The project ID hosting the Cloud DNS managed zone that contains the 'domain'. The Vertex AI Service Agent requires the dns.peer role on this project. |

### `GoogleCloudAiplatformV1DocumentMediaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to return. If empty, defaults to \[PAGE_IMAGE\] when DocumentMediaMetadata is set. When DocumentMediaMetadata is not set, default document processing is used (for example, page images for PDFs). Values: `CONTENT_LAYER_UNSPECIFIED`, `PAGE_IMAGE`, `PAGE_TEXT`. |
| `endPage` | integer (int32) | Optional. 1-indexed inclusive end page. |
| `startPage` | integer (int32) | Optional. 1-indexed inclusive start page. |

### `GoogleCloudAiplatformV1DoubleArray` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | A list of double values. |

### `GoogleCloudAiplatformV1DynamicRetrievalConfig` fields

| Field | Type | Description |
|---|---|---|
| `dynamicThreshold` | number (float) | Optional. The threshold to be used in dynamic retrieval. If not set, a system default value is used. |
| `mode` | string enum | The mode of the predictor to be used in dynamic retrieval. Values: `MODE_UNSPECIFIED`, `MODE_DYNAMIC`. |

### `GoogleCloudAiplatformV1EmbedContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoTruncate` | boolean | Optional. Deprecated: Please use EmbedContentConfig.auto_truncate instead. Whether to silently truncate the input content if it's longer than the maximum sequence length. |
| `content` | GoogleCloudAiplatformV1Content | Required. The content to be embedded. |
| `embedContentConfig` | GoogleCloudAiplatformV1EmbedContentRequestEmbedContentConfig | Optional. Configuration for the EmbedContent request. |
| `model` | string | Required. The name of the publisher model requested to serve the prediction. Format: `projects/{project}/locations/{location}/publishers/*/models/*` |
| `outputDimensionality` | integer (int32) | Optional. Deprecated: Please use EmbedContentConfig.output_dimensionality instead. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end. |
| `taskType` | string enum | Optional. Deprecated: Please use EmbedContentConfig.task_type instead. The task type of the embedding. Values: `UNSPECIFIED`, `RETRIEVAL_QUERY`, `RETRIEVAL_DOCUMENT`, `SEMANTIC_SIMILARITY`, `CLASSIFICATION`, `CLUSTERING`, `QUESTION_ANSWERING`, `FACT_VERIFICATION`, `CODE_RETRIEVAL_QUERY`. |
| `title` | string | Optional. Deprecated: Please use EmbedContentConfig.title instead. The title for the text. |

### `GoogleCloudAiplatformV1EmbedContentRequestEmbedContentConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioTrackExtraction` | boolean | Optional. Whether to extract audio from video content. |
| `autoTruncate` | boolean | Optional. Whether to silently truncate the input content if it's longer than the maximum sequence length. Only applicable to text-only embedding models. |
| `documentOcr` | boolean | Optional. Whether to enable OCR for document content. |
| `outputDimensionality` | integer (int32) | Optional. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end. |
| `taskType` | string enum | Optional. The task type of the embedding. Only applicable to text-only embedding models. Values: `UNSPECIFIED`, `RETRIEVAL_QUERY`, `RETRIEVAL_DOCUMENT`, `SEMANTIC_SIMILARITY`, `CLASSIFICATION`, `CLUSTERING`, `QUESTION_ANSWERING`, `FACT_VERIFICATION`, `CODE_RETRIEVAL_QUERY`. |
| `title` | string | Optional. The title for the text. Only applicable to text-only embedding models. |

### `GoogleCloudAiplatformV1EmbedContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `embedding` | GoogleCloudAiplatformV1EmbedContentResponseEmbedding | The embedding generated from the input content. |
| `truncated` | boolean | Whether the input content was truncated before generating the embedding. |
| `usageMetadata` | GoogleCloudAiplatformV1UsageMetadata | Usage metadata about the response(s). |

### `GoogleCloudAiplatformV1EmbedContentResponseEmbedding` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (float)>` | Embedding vector values. |

### `GoogleCloudAiplatformV1EncryptionSpec` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | Required. Resource name of the Cloud KMS key used to protect the resource. The Cloud KMS key must be in the same region as the resource. It must have the format `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. |

### `GoogleCloudAiplatformV1Endpoint` fields

| Field | Type | Description |
|---|---|---|
| `clientConnectionConfig` | GoogleCloudAiplatformV1ClientConnectionConfig | Configurations that are applied to the endpoint for online prediction. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Endpoint was created. |
| `dedicatedEndpointDns` | string | Output only. DNS of the dedicated endpoint. Will only be populated if dedicated_endpoint_enabled is true. Depending on the features enabled, uid might be a random number or a string. For example, if fast_tryout is enabled, uid will be fasttryout. Format: `https://{endpoint_id}.{region}-{uid}.prediction.vertexai.goog`. |
| `dedicatedEndpointEnabled` | boolean | If true, the endpoint will be exposed through a dedicated DNS \[Endpoint.dedicated_endpoint_dns\]. Your request to the dedicated DNS will be isolated from other users' traffic and will have better performance and reliability. Note: Once you enabled dedicated endpoint, you won't be able to send request to the shared DNS {region}-aiplatform.googleapis.com. The limitation will be removed soon. |
| `deployedModels` | `array<GoogleCloudAiplatformV1DeployedModel>` | Output only. The models deployed in this Endpoint. To add or remove DeployedModels use EndpointService.DeployModel and EndpointService.UndeployModel respectively. |
| `description` | string | The description of the Endpoint. |
| `displayName` | string | Required. The display name of the Endpoint. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `enablePrivateServiceConnect` | boolean | Deprecated: If true, expose the Endpoint via private service connect. Only one of the fields, network or enable_private_service_connect, can be set. |
| `encryptionSpec` | GoogleCloudAiplatformV1EncryptionSpec | Customer-managed encryption key spec for an Endpoint. If set, this Endpoint and all sub-resources of this Endpoint will be secured by this key. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `gdcConfig` | GoogleCloudAiplatformV1GdcConfig | Configures the Google Distributed Cloud (GDC) environment for online prediction. Only set this field when the Endpoint is to be deployed in a GDC environment. |
| `genAiAdvancedFeaturesConfig` | GoogleCloudAiplatformV1GenAiAdvancedFeaturesConfig | Optional. Configuration for GenAiAdvancedFeatures. If the endpoint is serving GenAI models, advanced features like native RAG integration can be configured. Currently, only Model Garden models are supported. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Endpoints. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `modelDeploymentMonitoringJob` | string | Output only. Resource name of the Model Monitoring job associated with this Endpoint if monitoring is enabled by JobService.CreateModelDeploymentMonitoringJob. Format: `projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |
| `name` | string | Identifier. The resource name of the Endpoint. |
| `network` | string | Optional. The full name of the Google Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks) to which the Endpoint should be peered. Private services access must already be configured for the network. If left unspecified, the Endpoint is not peered with any network. Only one of the fields, network or enable_private_service_connect, can be set. Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`. Where `{project}` is a project number, as in `12345`, and `{network}` is network name. |
| `predictRequestResponseLoggingConfig` | GoogleCloudAiplatformV1PredictRequestResponseLoggingConfig | Configures the request-response logging for online prediction. |
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1PrivateServiceConnectConfig | Optional. Configuration for private service connect. network and private_service_connect_config are mutually exclusive. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `trafficSplit` | `map<string, integer (int32)>` | A map from a DeployedModel's ID to the percentage of this Endpoint's traffic that should be forwarded to that DeployedModel. If a DeployedModel's ID is not listed in this map, then it receives no traffic. The traffic percentage values must add up to 100, or map must be empty if the Endpoint is to not accept any traffic at a moment. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Endpoint was last updated. |

### `GoogleCloudAiplatformV1EnterpriseWebSearch` fields

| Field | Type | Description |
|---|---|---|
| `blockingConfidence` | string enum | Optional. Sites with confidence level chosen & above this value will be blocked from the search results. Values: `PHISH_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_HIGH_AND_ABOVE`, `BLOCK_HIGHER_AND_ABOVE`, `BLOCK_VERY_HIGH_AND_ABOVE`, `BLOCK_ONLY_EXTREMELY_HIGH`. |
| `excludeDomains` | `array<string>` | Optional. List of domains to be excluded from the search results. The default limit is 2000 domains. |

### `GoogleCloudAiplatformV1EntityIdSelector` fields

| Field | Type | Description |
|---|---|---|
| `csvSource` | GoogleCloudAiplatformV1CsvSource | Source of Csv |
| `entityIdField` | string | Source column that holds entity IDs. If not provided, entity IDs are extracted from the column named entity_id. |

### `GoogleCloudAiplatformV1EntityType` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this EntityType was created. |
| `description` | string | Optional. Description of the EntityType. |
| `etag` | string | Optional. Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your EntityTypes. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one EntityType (System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `monitoringConfig` | GoogleCloudAiplatformV1FeaturestoreMonitoringConfig | Optional. The default monitoring configuration for all Features with value type (Feature.ValueType) BOOL, STRING, DOUBLE or INT64 under this EntityType. If this is populated with \[FeaturestoreMonitoringConfig.monitoring_interval\] specified, snapshot analysis monitoring is enabled. Otherwise, snapshot analysis monitoring is disabled. |
| `name` | string | Immutable. Name of the EntityType. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` The last part entity_type is assigned by the client. The entity_type can be up to 64 characters long and can consist only of ASCII Latin letters A-Z and a-z and underscore(\_), and ASCII digits 0-9 starting with a letter. The value will be unique given a featurestore. |
| `offlineStorageTtlDays` | integer (int32) | Optional. Config for data retention policy in offline storage. TTL in days for feature values that will be stored in offline storage. The Feature Store offline storage periodically removes obsolete feature values older than `offline_storage_ttl_days` since the feature generation time. If unset (or explicitly set to 0), default to 4000 days TTL. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this EntityType was most recently updated. |

### `GoogleCloudAiplatformV1EnvVar` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Name of the environment variable. Must be a valid C identifier. |
| `value` | string | Required. Variables that reference a $(VAR_NAME) are expanded using the previous defined environment variables in the container and any service environment variables. If a variable cannot be resolved, the reference in the input string will be unchanged. The $(VAR_NAME) syntax can be escaped with a double $$, ie: $$(VAR_NAME). Escaped references will never be expanded, regardless of whether the variable exists or not. |

### `GoogleCloudAiplatformV1ErrorAnalysisAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `attributedItems` | `array<GoogleCloudAiplatformV1ErrorAnalysisAnnotationAttributedItem>` | Attributed items for a given annotation, typically representing neighbors from the training sets constrained by the query type. |
| `outlierScore` | number (double) | The outlier score of this annotated item. Usually defined as the min of all distances from attributed items. |
| `outlierThreshold` | number (double) | The threshold used to determine if this annotation is an outlier or not. |
| `queryType` | string enum | The query type used for finding the attributed items. Values: `QUERY_TYPE_UNSPECIFIED`, `ALL_SIMILAR`, `SAME_CLASS_SIMILAR`, `SAME_CLASS_DISSIMILAR`. |

### `GoogleCloudAiplatformV1ErrorAnalysisAnnotationAttributedItem` fields

| Field | Type | Description |
|---|---|---|
| `annotationResourceName` | string | The unique ID for each annotation. Used by FE to allocate the annotation in DB. |
| `distance` | number (double) | The distance of this item to the annotation. |

### `GoogleCloudAiplatformV1EvaluateDatasetRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoraterConfig` | GoogleCloudAiplatformV1AutoraterConfig | Optional. Autorater config used for evaluation. Currently only publisher Gemini models are supported. Format: `projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL}.` |
| `dataset` | GoogleCloudAiplatformV1EvaluationDataset | Required. The dataset used for evaluation. |
| `location` | string | Required. The resource name of the Location to evaluate the dataset. Format: `projects/{project}/locations/{location}` |
| `metrics` | `array<GoogleCloudAiplatformV1Metric>` | Required. The metrics used for evaluation. |
| `outputConfig` | GoogleCloudAiplatformV1OutputConfig | Required. Config for evaluation output. |

### `GoogleCloudAiplatformV1EvaluateDatasetResponse` fields

| Field | Type | Description |
|---|---|---|
| `aggregationOutput` | GoogleCloudAiplatformV1AggregationOutput | Output only. Aggregation statistics derived from results of EvaluationService. |
| `outputInfo` | GoogleCloudAiplatformV1OutputInfo | Output only. Output info for EvaluationService. |

### `GoogleCloudAiplatformV1EvaluateDatasetRun` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | Output only. The checkpoint id used in the evaluation run. Only populated when evaluating checkpoints. |
| `error` | GoogleRpcStatus | Output only. The error of the evaluation run if any. |
| `evaluateDatasetResponse` | GoogleCloudAiplatformV1EvaluateDatasetResponse | Output only. Results for EvaluationService. |
| `evaluationRun` | string | Output only. The resource name of the evaluation run. Format: `projects/{project}/locations/{location}/evaluationRuns/{evaluation_run_id}`. |
| `operationName` | string | Output only. Deprecated: The updated architecture uses evaluation_run instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `evaluationRun` (`evaluation_run` in the description). |

### `GoogleCloudAiplatformV1EvaluateInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowCrossRegionModel` | boolean | Optional. Allows judge models to be called outside the data residency jurisdiction of the request location (for example, on the `global` endpoint). A jurisdiction is the boundary ML processing is guaranteed to stay in, such as the US for `us-central1`. The service picks where to call each judge model as follows: 1. Fully-qualified model name (`projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}`): called in `{location}`. If `{location}` is outside the request location's jurisdiction, this flag must be true or the request fails. 2. Gemini model given by ID, or chosen by the service (for example, for predefined metrics): called in the request location. If the model isn't served there, it's called on the jurisdiction's multi-region endpoint (`us` for `us-*` regions). If it isn't served in the jurisdiction either, it's called on the `global` endpoint when this flag is true; otherwise the request fails. 3. Partner model given by ID: called in the model's default region. If that region is outside the request location's jurisdiction, this flag must be true or the request fails. |
| `autoraterConfig` | GoogleCloudAiplatformV1AutoraterConfig | Optional. Autorater config used for evaluation. Not applicable for predefined metrics (PredefinedMetricSpec); the server uses its own model configuration for predefined metrics and this field is ignored. |
| `bleuInput` | GoogleCloudAiplatformV1BleuInput | Instances and metric spec for bleu metric. |
| `coherenceInput` | GoogleCloudAiplatformV1CoherenceInput | Input for coherence metric. |
| `cometInput` | GoogleCloudAiplatformV1CometInput | Translation metrics. Input for Comet metric. |
| `exactMatchInput` | GoogleCloudAiplatformV1ExactMatchInput | Auto metric instances. Instances and metric spec for exact match metric. |
| `fluencyInput` | GoogleCloudAiplatformV1FluencyInput | LLM-based metric instance. General text generation metrics, applicable to other categories. Input for fluency metric. |
| `fulfillmentInput` | GoogleCloudAiplatformV1FulfillmentInput | Input for fulfillment metric. |
| `groundednessInput` | GoogleCloudAiplatformV1GroundednessInput | Input for groundedness metric. |
| `instance` | GoogleCloudAiplatformV1EvaluationInstance | The instance to be evaluated. |
| `location` | string | Required. The resource name of the Location to evaluate the instances. Format: `projects/{project}/locations/{location}` |
| `metricSources` | `array<GoogleCloudAiplatformV1MetricSource>` | Optional. The metrics (either inline or registered) used for evaluation. Currently, we only support evaluating a single metric. If multiple metrics are provided, only the first one will be evaluated. |
| `metrics` | `array<GoogleCloudAiplatformV1Metric>` | The metrics used for evaluation. Currently, we only support evaluating a single metric. If multiple metrics are provided, only the first one will be evaluated. |
| `metricxInput` | GoogleCloudAiplatformV1MetricxInput | Input for Metricx metric. |
| `pairwiseMetricInput` | GoogleCloudAiplatformV1PairwiseMetricInput | Input for pairwise metric. |
| `pairwiseQuestionAnsweringQualityInput` | GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityInput | Input for pairwise question answering quality metric. |
| `pairwiseSummarizationQualityInput` | GoogleCloudAiplatformV1PairwiseSummarizationQualityInput | Input for pairwise summarization quality metric. |
| `pointwiseMetricInput` | GoogleCloudAiplatformV1PointwiseMetricInput | Input for pointwise metric. |
| `questionAnsweringCorrectnessInput` | GoogleCloudAiplatformV1QuestionAnsweringCorrectnessInput | Input for question answering correctness metric. |
| `questionAnsweringHelpfulnessInput` | GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessInput | Input for question answering helpfulness metric. |
| `questionAnsweringQualityInput` | GoogleCloudAiplatformV1QuestionAnsweringQualityInput | Input for question answering quality metric. |
| `questionAnsweringRelevanceInput` | GoogleCloudAiplatformV1QuestionAnsweringRelevanceInput | Input for question answering relevance metric. |
| `rougeInput` | GoogleCloudAiplatformV1RougeInput | Instances and metric spec for rouge metric. |
| `rubricBasedInstructionFollowingInput` | GoogleCloudAiplatformV1RubricBasedInstructionFollowingInput | Rubric Based Instruction Following metric. |
| `safetyInput` | GoogleCloudAiplatformV1SafetyInput | Input for safety metric. |
| `summarizationHelpfulnessInput` | GoogleCloudAiplatformV1SummarizationHelpfulnessInput | Input for summarization helpfulness metric. |
| `summarizationQualityInput` | GoogleCloudAiplatformV1SummarizationQualityInput | Input for summarization quality metric. |
| `summarizationVerbosityInput` | GoogleCloudAiplatformV1SummarizationVerbosityInput | Input for summarization verbosity metric. |
| `toolCallValidInput` | GoogleCloudAiplatformV1ToolCallValidInput | Tool call metric instances. Input for tool call valid metric. |
| `toolNameMatchInput` | GoogleCloudAiplatformV1ToolNameMatchInput | Input for tool name match metric. |
| `toolParameterKeyMatchInput` | GoogleCloudAiplatformV1ToolParameterKeyMatchInput | Input for tool parameter key match metric. |
| `toolParameterKvMatchInput` | GoogleCloudAiplatformV1ToolParameterKVMatchInput | Input for tool parameter key value match metric. |
| `trajectoryAnyOrderMatchInput` | GoogleCloudAiplatformV1TrajectoryAnyOrderMatchInput | Input for trajectory match any order metric. |
| `trajectoryExactMatchInput` | GoogleCloudAiplatformV1TrajectoryExactMatchInput | Input for trajectory exact match metric. |
| `trajectoryInOrderMatchInput` | GoogleCloudAiplatformV1TrajectoryInOrderMatchInput | Input for trajectory in order match metric. |
| `trajectoryPrecisionInput` | GoogleCloudAiplatformV1TrajectoryPrecisionInput | Input for trajectory precision metric. |
| `trajectoryRecallInput` | GoogleCloudAiplatformV1TrajectoryRecallInput | Input for trajectory recall metric. |
| `trajectorySingleToolUseInput` | GoogleCloudAiplatformV1TrajectorySingleToolUseInput | Input for trajectory single tool use metric. |

### `GoogleCloudAiplatformV1EvaluateInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `bleuResults` | GoogleCloudAiplatformV1BleuResults | Results for bleu metric. |
| `coherenceResult` | GoogleCloudAiplatformV1CoherenceResult | Result for coherence metric. |
| `cometResult` | GoogleCloudAiplatformV1CometResult | Translation metrics. Result for Comet metric. |
| `exactMatchResults` | GoogleCloudAiplatformV1ExactMatchResults | Auto metric evaluation results. Results for exact match metric. |
| `fluencyResult` | GoogleCloudAiplatformV1FluencyResult | LLM-based metric evaluation result. General text generation metrics, applicable to other categories. Result for fluency metric. |
| `fulfillmentResult` | GoogleCloudAiplatformV1FulfillmentResult | Result for fulfillment metric. |
| `groundednessResult` | GoogleCloudAiplatformV1GroundednessResult | Result for groundedness metric. |
| `metricResults` | `array<GoogleCloudAiplatformV1MetricResult>` | Metric results for each instance. The order of the metric results is guaranteed to be the same as the order of the instances in the request. |
| `metricxResult` | GoogleCloudAiplatformV1MetricxResult | Result for Metricx metric. |
| `pairwiseMetricResult` | GoogleCloudAiplatformV1PairwiseMetricResult | Result for pairwise metric. |
| `pairwiseQuestionAnsweringQualityResult` | GoogleCloudAiplatformV1PairwiseQuestionAnsweringQualityResult | Result for pairwise question answering quality metric. |
| `pairwiseSummarizationQualityResult` | GoogleCloudAiplatformV1PairwiseSummarizationQualityResult | Result for pairwise summarization quality metric. |
| `pointwiseMetricResult` | GoogleCloudAiplatformV1PointwiseMetricResult | Generic metrics. Result for pointwise metric. |
| `questionAnsweringCorrectnessResult` | GoogleCloudAiplatformV1QuestionAnsweringCorrectnessResult | Result for question answering correctness metric. |
| `questionAnsweringHelpfulnessResult` | GoogleCloudAiplatformV1QuestionAnsweringHelpfulnessResult | Result for question answering helpfulness metric. |
| `questionAnsweringQualityResult` | GoogleCloudAiplatformV1QuestionAnsweringQualityResult | Question answering only metrics. Result for question answering quality metric. |
| `questionAnsweringRelevanceResult` | GoogleCloudAiplatformV1QuestionAnsweringRelevanceResult | Result for question answering relevance metric. |
| `rougeResults` | GoogleCloudAiplatformV1RougeResults | Results for rouge metric. |
| `rubricBasedInstructionFollowingResult` | GoogleCloudAiplatformV1RubricBasedInstructionFollowingResult | Result for rubric based instruction following metric. |
| `safetyResult` | GoogleCloudAiplatformV1SafetyResult | Result for safety metric. |
| `summarizationHelpfulnessResult` | GoogleCloudAiplatformV1SummarizationHelpfulnessResult | Result for summarization helpfulness metric. |
| `summarizationQualityResult` | GoogleCloudAiplatformV1SummarizationQualityResult | Summarization only metrics. Result for summarization quality metric. |
| `summarizationVerbosityResult` | GoogleCloudAiplatformV1SummarizationVerbosityResult | Result for summarization verbosity metric. |
| `toolCallValidResults` | GoogleCloudAiplatformV1ToolCallValidResults | Tool call metrics. Results for tool call valid metric. |
| `toolNameMatchResults` | GoogleCloudAiplatformV1ToolNameMatchResults | Results for tool name match metric. |
| `toolParameterKeyMatchResults` | GoogleCloudAiplatformV1ToolParameterKeyMatchResults | Results for tool parameter key match metric. |
| `toolParameterKvMatchResults` | GoogleCloudAiplatformV1ToolParameterKVMatchResults | Results for tool parameter key value match metric. |
| `trajectoryAnyOrderMatchResults` | GoogleCloudAiplatformV1TrajectoryAnyOrderMatchResults | Result for trajectory any order match metric. |
| `trajectoryExactMatchResults` | GoogleCloudAiplatformV1TrajectoryExactMatchResults | Result for trajectory exact match metric. |
| `trajectoryInOrderMatchResults` | GoogleCloudAiplatformV1TrajectoryInOrderMatchResults | Result for trajectory in order match metric. |
| `trajectoryPrecisionResults` | GoogleCloudAiplatformV1TrajectoryPrecisionResults | Result for trajectory precision metric. |
| `trajectoryRecallResults` | GoogleCloudAiplatformV1TrajectoryRecallResults | Results for trajectory recall metric. |
| `trajectorySingleToolUseResults` | GoogleCloudAiplatformV1TrajectorySingleToolUseResults | Results for trajectory single tool use metric. |

### `GoogleCloudAiplatformV1EvaluatedAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `dataItemPayload` | any | Output only. The data item payload that the Model predicted this EvaluatedAnnotation on. |
| `errorAnalysisAnnotations` | `array<GoogleCloudAiplatformV1ErrorAnalysisAnnotation>` | Annotations of model error analysis results. |
| `evaluatedDataItemViewId` | string | Output only. ID of the EvaluatedDataItemView under the same ancestor ModelEvaluation. The EvaluatedDataItemView consists of all ground truths and predictions on data_item_payload. |
| `explanations` | `array<GoogleCloudAiplatformV1EvaluatedAnnotationExplanation>` | Explanations of predictions. Each element of the explanations indicates the explanation for one explanation Method. The attributions list in the EvaluatedAnnotationExplanation.explanation object corresponds to the predictions list. For example, the second element in the attributions list explains the second element in the predictions list. |
| `groundTruths` | `array<any>` | Output only. The ground truth Annotations, i.e. the Annotations that exist in the test data the Model is evaluated on. For true positive, there is one and only one ground truth annotation, which matches the only prediction in predictions. For false positive, there are zero or more ground truth annotations that are similar to the only prediction in predictions, but not enough for a match. For false negative, there is one and only one ground truth annotation, which doesn't match any predictions created by the model. The schema of the ground truth is stored in ModelEvaluation.annotation_schema_uri |
| `predictions` | `array<any>` | Output only. The model predicted annotations. For true positive, there is one and only one prediction, which matches the only one ground truth annotation in ground_truths. For false positive, there is one and only one prediction, which doesn't match any ground truth annotation of the corresponding data_item_view_id. For false negative, there are zero or more predictions which are similar to the only ground truth annotation in ground_truths but not enough for a match. The schema of the prediction is stored in ModelEvaluation.annotation_schema_uri |
| `type` | string enum | Output only. Type of the EvaluatedAnnotation. Values: `EVALUATED_ANNOTATION_TYPE_UNSPECIFIED`, `TRUE_POSITIVE`, `FALSE_POSITIVE`, `FALSE_NEGATIVE`. |

### `GoogleCloudAiplatformV1EvaluatedAnnotationExplanation` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | GoogleCloudAiplatformV1Explanation | Explanation attribution response details. |
| `explanationType` | string | Explanation type. For AutoML Image Classification models, possible values are: \* `image-integrated-gradients` \* `image-xrai` |

### `GoogleCloudAiplatformV1EvaluationConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoraterConfig` | GoogleCloudAiplatformV1AutoraterConfig | Optional. Autorater config for evaluation. |
| `datasetCustomMetrics` | `array<GoogleCloudAiplatformV1DatasetCustomMetric>` | Optional. Specifications for custom dataset-level aggregations. |
| `inferenceGenerationConfig` | GoogleCloudAiplatformV1GenerationConfig | Optional. Configuration options for inference generation and outputs. If not set, default generation parameters are used. |
| `metrics` | `array<GoogleCloudAiplatformV1Metric>` | Required. The metrics used for evaluation. |
| `outputConfig` | GoogleCloudAiplatformV1OutputConfig | Required. Config for evaluation output. |

### `GoogleCloudAiplatformV1EvaluationDataset` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1BigQuerySource | BigQuery source holds the dataset. |
| `gcsSource` | GoogleCloudAiplatformV1GcsSource | Cloud storage source holds the dataset. Currently only one Cloud Storage file path is supported. |

### `GoogleCloudAiplatformV1EvaluationInstance` fields

| Field | Type | Description |
|---|---|---|
| `agentData` | GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData | Optional. Deprecated: Use `agent_eval_data` instead. Data used for agent evaluation. REST JSON field name of the replacement (a separate field with its own type; see its row): `agentEvalData` (`agent_eval_data` in the description). |
| `agentEvalData` | GoogleCloudAiplatformV1AgentData | Optional. Data used for agent evaluation. |
| `interactionsDataSource` | GoogleCloudAiplatformV1EvaluationInstanceInteractionsDataSource | Optional. Source for populating `AgentData` from an Interactions API interaction. If set, no other agent data source fields (`cloud_trace_agent_data_source`, `agent_eval_data`, `agent_data`) may be set. The request will be rejected with INVALID_ARGUMENT if multiple agent data sources are provided. |
| `otherData` | GoogleCloudAiplatformV1EvaluationInstanceMapInstance | Optional. Other data used to populate placeholders based on their key. If a key conflicts with a field in the EvaluationInstance (e.g. `prompt`), the value of the field will take precedence over the value in other_data. |
| `prompt` | GoogleCloudAiplatformV1EvaluationInstanceInstanceData | Optional. Data used to populate placeholder `prompt` in a metric prompt template. |
| `reference` | GoogleCloudAiplatformV1EvaluationInstanceInstanceData | Optional. Data used to populate placeholder `reference` in a metric prompt template. |
| `response` | GoogleCloudAiplatformV1EvaluationInstanceInstanceData | Optional. Data used to populate placeholder `response` in a metric prompt template. |
| `rubricGroups` | `map<string, GoogleCloudAiplatformV1RubricGroup>` | Optional. Named groups of rubrics associated with the prompt. This is used for rubric-based evaluations where rubrics can be referenced by a key. The key could represent versions, associated metrics, etc. |

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Optional. Unique identifier of the agent. This ID is used to refer to this agent, e.g., in AgentEvent.author, or in the `sub_agents` field. It must be unique within the `agents` map. |
| `agentType` | string | Optional. The type or class of the agent (e.g., "LlmAgent", "RouterAgent", "ToolUseAgent"). Useful for the autorater to understand the expected behavior of the agent. |
| `description` | string | Optional. A high-level description of the agent's role and responsibilities. Critical for evaluating if the agent is routing tasks correctly. |
| `developerInstruction` | GoogleCloudAiplatformV1EvaluationInstanceInstanceData | Optional. Contains instructions from the developer for the agent. Can be static or a dynamic prompt template used with the `AgentEvent.state_delta` field. |
| `subAgents` | `array<string>` | Optional. The list of valid agent IDs (names) that this agent can delegate to. This defines the directed edges in the agent system graph topology. |
| `tools` | GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfigTools | List of tools. |
| `toolsText` | string | A JSON string containing a list of tools available to an agent with info such as name, description, parameters and required parameters. |

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfigTools` fields

| Field | Type | Description |
|---|---|---|
| `tool` | `array<GoogleCloudAiplatformV1Tool>` | Optional. List of tools: each tool can have multiple function declarations. |

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData` fields

| Field | Type | Description |
|---|---|---|
| `agentConfig` | GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfig | Optional. Deprecated: Use `agent_eval_data` instead. Agent configuration. |
| `agents` | `map<string, GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfig>` | Optional. The static Agent Configuration. This map defines the graph structure of the agent system. Key: agent_id (matches the `author` field in events). Value: The static configuration of the agent (tools, instructions, sub-agents). |
| `developerInstruction` | GoogleCloudAiplatformV1EvaluationInstanceInstanceData | Optional. Deprecated: Use `agents.developer_instruction` or `turns.events.active_instruction` instead. A field containing instructions from the developer for the agent. |
| `events` | GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataEvents | A list of events. |
| `tools` | GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataTools | List of tools. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `toolsText` | string | A JSON string containing a list of tools available to an agent with info such as name, description, parameters and required parameters. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `turns` | `array<GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataConversationTurn>` | Optional. The chronological list of conversation turns. Each turn represents a logical execution cycle (e.g., User Input -> Agent Response). |

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataAgentEvent` fields

| Field | Type | Description |
|---|---|---|
| `activeTools` | `array<GoogleCloudAiplatformV1Tool>` | Optional. The list of tools that were active/available to the agent at the time of this event. This overrides the `AgentConfig.tools` if set. |
| `author` | string | Required. The ID of the agent or entity that generated this event. |
| `content` | GoogleCloudAiplatformV1Content | Required. The content of the event (e.g., text response, tool call, tool response). |
| `eventTime` | string (google-datetime) | Optional. The timestamp when the event occurred. |
| `stateDelta` | `map<string, any>` | Optional. The change in the session state caused by this event. This is a key-value map of fields that were modified or added by the event. |

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataConversationTurn` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataAgentEvent>` | Optional. The list of events that occurred during this turn. |
| `turnId` | string | Optional. A unique identifier for the turn. Useful for referencing specific turns across systems. |
| `turnIndex` | integer (int32) | Required. The 0-based index of the turn in the conversation sequence. |

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataEvents` fields

| Field | Type | Description |
|---|---|---|
| `event` | `array<GoogleCloudAiplatformV1Content>` | Optional. A list of events. |

### `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataTools` fields

| Field | Type | Description |
|---|---|---|
| `tool` | `array<GoogleCloudAiplatformV1Tool>` | Optional. List of tools: each tool can have multiple function declarations. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1EvaluationInstanceInstanceData` fields

| Field | Type | Description |
|---|---|---|
| `contents` | GoogleCloudAiplatformV1EvaluationInstanceInstanceDataContents | List of Gemini content data. |
| `text` | string | Text data. |

### `GoogleCloudAiplatformV1EvaluationInstanceInstanceDataContents` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1Content>` | Optional. Repeated contents. |

### `GoogleCloudAiplatformV1EvaluationInstanceInteractionsDataSource` fields

| Field | Type | Description |
|---|---|---|
| `geminiAgentConfig` | GoogleCloudAiplatformV1GeminiAgentConfig | Optional. Gemini Agent (Vertex AI Agent resource). |
| `interaction` | string | Required. The interaction to evaluate. Format: `projects/{project}/locations/{location}/interactions/{interaction}`. |

## Notes

- Generated from the Discovery document(s) v1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `GoogleCloudAiplatformV1DeployRequestEndpointConfig.dedicatedEndpointEnabled`, `GoogleCloudAiplatformV1EvaluateDatasetRun.operationName` and `GoogleCloudAiplatformV1EvaluationInstance.agentData` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Corrected from the Discovery document: the `evaluationFunction` description of `CustomCodeExecutionSpec` gives the example function line as "if instance'response' == instance'reference':", with the square brackets dropped. The v1beta1 proto (the `evaluation_function` comment of `CustomCodeExecutionSpec` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/evaluation_service.proto) writes it as `if instance['response']['text'] == instance['reference']['text']:`, which compares the `text` values of the converted input (`{'response': {'text': 'The answer is 4.'}, 'reference': {'text': '4'}}` in the same comment). The public googleapis protos have no v1 `CustomCodeExecutionSpec` (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1); the v1 Discovery description is the same text. The description in the table is verbatim.
- Corrected from the Discovery document: the `baseOutputDirectory` description of `CustomJobSpec` gives the environment variables as "AIP_MODEL_DIR = `/model/`", "AIP_CHECKPOINT_DIR = `/checkpoints/`" and "AIP_TENSORBOARD_LOG_DIR = `/logs/`" (and `//model/`, `//checkpoints/` and `//logs/` for a Trial), with the placeholders dropped. The proto comment (`CustomJobSpec.base_output_directory` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/custom_job.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/custom_job.proto) gives "AIP_MODEL_DIR = `<base_output_directory>/model/`", "AIP_CHECKPOINT_DIR = `<base_output_directory>/checkpoints/`" and "AIP_TENSORBOARD_LOG_DIR = `<base_output_directory>/logs/`" for a CustomJob, and `<base_output_directory>/<trial_id>/model/`, `<base_output_directory>/<trial_id>/checkpoints/` and `<base_output_directory>/<trial_id>/logs/` for a CustomJob backing a Trial of HyperparameterTuningJob. "a subdirectory of name id" in the same description is "a subdirectory of name `[id][google.cloud.aiplatform.v1.Trial.id]`" in the v1 proto (`v1beta1.Trial.id` in the v1beta1 proto), the ID of the Trial. The description in the table is verbatim.
- Corrected from the Discovery document: the link https://cloud.google.com//compute/docs/networks-and-firewalls#networks has a double slash after the host name; this page shows it as https://cloud.google.com/compute/docs/networks-and-firewalls#networks.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1DeployRequestEndpointConfig.dedicatedEndpointEnabled` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use dedicated_endpoint_disabled instead." "The limitations will be removed soon." REST JSON field name of the replacement (a separate field with its own type; see its row): `dedicatedEndpointDisabled` (`dedicated_endpoint_disabled` in the description).
- Deprecated: `GoogleCloudAiplatformV1EmbedContentRequest.autoTruncate` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.auto_truncate instead."
- Deprecated: `GoogleCloudAiplatformV1EmbedContentRequest.outputDimensionality` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.output_dimensionality instead."
- Deprecated: `GoogleCloudAiplatformV1EmbedContentRequest.taskType` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.task_type instead."
- Deprecated: `GoogleCloudAiplatformV1EmbedContentRequest.title` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.title instead."
- Deprecated: `GoogleCloudAiplatformV1Endpoint.enablePrivateServiceConnect` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1EvaluateDatasetRun.operationName` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: The updated architecture uses evaluation_run instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `evaluationRun` (`evaluation_run` in the description).
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstance.agentData` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `agentEvalData` (`agent_eval_data` in the description).
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentConfig` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use `google.cloud.aiplatform.master.AgentConfig` in `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData.agentConfig` (its Discovery description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData.developerInstruction` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `agents.developer_instruction` or `turns.events.active_instruction` instead."
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData.tools` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentData.toolsText` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataTools` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1EvaluationInstanceDeprecatedAgentDataTools.tool` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
