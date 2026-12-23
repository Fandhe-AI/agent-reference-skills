---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 16/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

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

### `GoogleCloudAiplatformV1beta1DeployedModel`

- A deployment of a Model. Endpoints contain one or more DeployedModels.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployedModelRef`

- Points to a DeployedModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeployedModelStatus`

- Runtime status of the deployed model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeploymentResourcePool`

- A description of resources that can be shared by multiple DeployedModels, whose underlying specification consists of a DedicatedResources.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DeprovisionSemanticGovernancePolicyEngineRequest`

- Request message for SemanticGovernancePolicyEngineService.DeprovisionSemanticGovernancePolicyEngine.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DestinationFeatureSetting`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Detector`

- Represents a security rule or LLM-as-a-judge entity that scans agent interactions for anomalies.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DirectPredictRequest`

- Request message for PredictionService.DirectPredict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DirectPredictResponse`

- Response message for PredictionService.DirectPredict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DirectRawPredictRequest`

- Request message for PredictionService.DirectRawPredict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DirectRawPredictResponse`

- Response message for PredictionService.DirectRawPredict.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DirectUploadSource`

- The input content is encapsulated and uploaded in the request.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1DisableDetectorRequest`

- Request message for AgentAnomalyDetectionService.DisableDetector.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1DisableMonitoredAgentRequest`

- Request message for AgentAnomalyDetectionService.DisableMonitoredAgent.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1DisableXmanagerOperationMetadata`

- Metadata message for DisableXmanager RPC.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DiscoveryEngineAssistantConfig`

- Config for scraping a Discovery Engine Assistant.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DiskSpec`

- Represents the spec of disk options.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DistillationDataStats`

- Statistics for distillation prompt dataset. These statistics do not include the responses sampled from the teacher model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DistillationHyperParameters`

- Hyperparameters for Distillation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DistillationSpec`

- Tuning Spec for Distillation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DnsPeeringConfig`

- DNS peering configuration. These configurations are used to create DNS peering zones in the Vertex tenant project VPC, enabling resolution of records within the specified domain hosted in the target network's Cloud DNS.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DocumentMediaMetadata`

- Metadata describes the input document content. Set this in `Part.document_metadata` or `FunctionResponsePart.document_metadata` when `inline_data` or `file_data` contains a document to configure static document preprocessing.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DoubleArray`

- A list of double values.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1DownloadFileResponse`

- Response message for ClaudeFileService.DownloadFile.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1DynamicRetrievalConfig`

- Describes the options to customize dynamic retrieval.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EmbedContentRequest`

- Request message for PredictionService.EmbedContent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EmbedContentRequestEmbedContentConfig`

- Configurations for the EmbedContent API.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EmbedContentResponse`

- Response message for PredictionService.EmbedContent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EmbedContentResponseEmbedding`

- A list of floats representing an embedding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EnableDetectorRequest`

- Request message for AgentAnomalyDetectionService.EnableDetector.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EnableModelRequest`

- Request message for ModelGardenService.EnableModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EnableModelResponse`

- Response message for ModelGardenService.EnableModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EnableMonitoredAgentRequest`

- Request message for AgentAnomalyDetectionService.EnableMonitoredAgent.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1EnableXmanagerOperationMetadata`

- Metadata message for EnableXmanager RPC.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EncryptionSpec`

- Represents a customer-managed encryption key specification that can be applied to a Vertex AI resource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Endpoint`

- Models are deployed into it, and afterwards Endpoint is called to obtain predictions and explanations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EnterpriseWebSearch`

- Tool to search public web data, powered by Vertex AI Search and Sec4 compliance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EntityIdSelector`

- Selector for entityId. Getting ids from the given source.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EntityType`

- An entity type is a type of object in a system that needs to be modeled and have stored information about. For example, driver is an entity type, and driver0 is an instance of an entity type driver.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EnvVar`

- Represents an environment variable present in a Container or Python Module.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EnvironmentControl`

- Who controls the browser in a task's computer-use environment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ErrorAnalysisAnnotation`

- Model error analysis for each annotation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ErrorAnalysisAnnotationAttributedItem`

- Attributed items for a given annotation, typically representing neighbors from the training sets constrained by the query type.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluateDatasetRequest`

- Request message for EvaluationService.EvaluateDataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluateDatasetResponse`

- The results from an evaluation run performed by the EvaluationService.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluateDatasetRun`

- Evaluate Dataset Run Result for Tuning Job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluateInstancesRequest`

- Request message for EvaluationService.EvaluateInstances.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluateInstancesResponse`

- Response message for EvaluationService.EvaluateInstances.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluatedAnnotation`

- True positive, false positive, or false negative. EvaluatedAnnotation is only available under ModelEvaluationSlice with slice of `annotationSpec` dimension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluatedAnnotationExplanation`

- Explanation result of the prediction produced by the Model.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationConfig`

- Evaluation Config for Tuning Job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationDataset`

- The dataset used for evaluation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationExperiment`

- EvaluationExperiment is a resource that represents an experiment for iterating on and visualizing evaluation runs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstance`

- A single instance to be evaluated. Instances are used to specify the input data for evaluation, from simple string comparisons to complex, multi-turn model evaluations
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfig`

- Deprecated: Use `google.cloud.aiplatform.master.AgentConfig` in `agent_eval_data` instead. Configuration for an Agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfigTools`

- Represents a list of tools for an agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData`

- Deprecated: Use `agent_eval_data` instead. Contains data specific to agent evaluations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataAgentEvent`

- A single event in the execution trace.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataConversationTurn`

- Represents a single turn/invocation in the conversation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataEvents`

- Represents a list of events for an agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataTools`

- Deprecated: Use `agent_eval_data` instead. Represents a list of tools for an agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData`

- Instance data used to populate placeholders in a metric prompt template.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceDataContents`

- List of standard Content messages from Gemini API.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceInteractionsDataSource`

- Source for populating `AgentData` from an Interactions API interaction.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationInstanceMapInstance`

- Instance data specified as a map.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationItem`

- EvaluationItem is a single evaluation request or result. The content of an EvaluationItem is immutable - it cannot be updated once created. EvaluationItems can be deleted when no longer needed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationItemRevision`

- An immutable snapshot of an EvaluationItem. Item revisions are created by CreateEvaluationSetRevision and cannot be updated. An item revision is deleted when no EvaluationSetRevision references it anymore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationMetric`

- EvaluationMetric is a resource that represents a reusable metric configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationParserConfig`

- Config for parsing LLM responses. It can be used to parse the LLM response to be evaluated, or the LLM response from LLM-based metrics/Autoraters.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationParserConfigCustomCodeParserConfig`

- Configuration for parsing the LLM response using custom code.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationPrompt`

- Prompt to be evaluated. This can represent a single-turn prompt or a multi-turn conversation for agent evaluations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationPromptPromptTemplateData`

- Message to hold a prompt template and the values to populate the template.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationPromptUserScenario`

- User scenario to help simulate multi-turn agent running results.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRequest`

- A single evaluation request supporting input for both single-turn model generation and multi-turn agent execution traces. Valid input modes: 1. Inference Mode: `prompt` is set (containing text or AgentData context). 2. Offline Eval Mode: `prompt` is unset, and `candidate_responses` contains `agent_data` (the completed execution trace). Validation Rule: Either `prompt` must be set, OR at least one of the `candidate_responses` must contain `agent_data`. Metrics receive each candidate as an `EvaluationInstance`, whose fields are the names metrics can reference: `prompt` -> `prompt`, the candidate -> `response` (or `agent_eval_data` for `agent_data`), `golden_response` -> `reference`, `rubrics` -> `rubric_groups`, and `prompt.prompt_template_data.values` and `extra_context` -> `other_data`.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationResult`

- Evaluation result.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationResults`

- The results of the evaluation run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRubricConfig`

- Configuration for a rubric group to be generated/saved for evaluation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRun`

- EvaluationRun is a resource that represents a single evaluation run, which includes a set of prompts, model responses, evaluation configuration and the resulting metrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunDataSource`

- The data source for the evaluation run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfig`

- The Evalution configuration used for the evaluation run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigAutoraterConfig`

- The autorater config used for the evaluation run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigOutputConfig`

- The output config for the evaluation run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigPromptTemplate`

- Prompt template used for inference.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfig`

- Defines the configuration for a candidate model or agent being evaluated. `InferenceConfig` encapsulates all the necessary information to invoke or scrape the candidate during the evaluation run. This includes direct model inference parameters, agent execution settings, and multi-turn scraping configurations (such as user simulators). It serves as the primary representation of the candidate across different stages of the evaluation process.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigAgentRunConfig`

- Configuration for Agent Run.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigAgentRunConfigUserSimulatorConfig`

- Used for multi-turn agent scraping. Contains configuration for a user simulator that uses an LLM to generate messages on behalf of the user.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigInferenceAgentConfig`

- Configuration that describes an agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigRawAgentTrajectoryDestination`

- The destination for the raw, unconverted agent trace data the run produces.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigSessionInput`

- Session input to run an Agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunMetric`

- The metric used for evaluation runs.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricComputationBasedMetricSpec`

- Specification for a computation based metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricLLMBasedMetricSpec`

- Specification for an LLM based metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricPredefinedMetricSpec`

- Specification for a pre-defined metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricBasedMetricSpec`

- Specification for a metric that is based on rubrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricBasedMetricSpecRepeatedRubrics`

- Defines a list of rubrics, used when providing rubrics inline.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricGenerationSpec`

- Specification for how rubrics should be generated.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationSet`

- EvaluationSet is a collection of related EvaluationItems that are evaluated together.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EvaluationSetRevision`

- An immutable snapshot of an EvaluationSet and its EvaluationItems. Evaluation runs on a revision are reproducible because the revision and its item revisions cannot change.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Event`

- An edge describing the relationship between an Artifact and an Execution in a lineage graph.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EventActions`

- Actions are parts of events that are executed by the agent.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EventMetadata`

- Metadata relating to a LLM response event.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1EventSchedule`

- An event-driven trigger.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExactMatchInput`

- Input for exact match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExactMatchInstance`

- Spec for exact match instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExactMatchMetricValue`

- Exact match metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExactMatchResults`

- Results for exact match metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExactMatchSpec`

- Spec for exact match metric - returns 1 if prediction and reference exactly matches, otherwise 0.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1Example`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExampleStore`

- Represents an executable service to manage and retrieve examples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExampleStoreConfig`

- Configuration for the Example Store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Examples`

- Example-based explainability that returns the nearest neighbors from the provided dataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExamplesArrayFilter`

- Filters for examples' array metadata fields. An array field is example metadata where multiple values are attributed to a single example.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExamplesExampleGcsSource`

- The Cloud Storage input instances.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExamplesOverride`

- Overrides for example-based explanations.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExamplesRestrictionsNamespace`

- Restrictions namespace for example-based explanations overrides.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExecutableCode`

- Code generated by the model that is meant to be executed, and the result returned to the model. Generated when using the `CodeExecution` tool, in which the code will be automatically executed, and a corresponding CodeExecutionResult will also be generated.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExecuteCodeRequest`

- Request message for SandboxEnvironmentExecutionService.ExecuteCode.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExecuteCodeResponse`

- Response message for SandboxEnvironmentExecutionService.ExecuteCode.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExecuteExtensionRequest`

- Request message for ExtensionExecutionService.ExecuteExtension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExecuteExtensionResponse`

- Response message for ExtensionExecutionService.ExecuteExtension.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentRequest`

- Request message for SandboxEnvironmentExecutionService.Execute.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponse`

- Response message for SandboxEnvironmentExecutionService.Execute.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Execution`

- Instance of a general execution.
- Version: v1beta1

### Shape of `GoogleCloudAiplatformV1beta1DeployModelResponse`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "deployedModel": "GoogleCloudAiplatformV1beta1DeployedModel"
}
```

### Example `GoogleCloudAiplatformV1beta1DeployModelResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "deployedModel": {}
}
```

## Options / Props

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
| `dedicatedEndpointEnabled` | boolean | Optional. Deprecated. Use dedicated_endpoint_disabled instead. If true, the endpoint will be exposed through a dedicated DNS \[Endpoint.dedicated_endpoint_dns\]. Your request to the dedicated DNS will be isolated from other users' traffic and will have better performance and reliability. Note: Once you enabled dedicated endpoint, you won't be able to send request to the shared DNS {region}-aiplatform.googleapis.com. The limitations will be removed soon. REST JSON field name of the replacement (a separate field with its own type; see its row): `dedicatedEndpointDisabled` (`dedicated_endpoint_disabled` in the description). |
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

### `GoogleCloudAiplatformV1beta1DeployedModel` fields

| Field | Type | Description |
|---|---|---|
| `automaticResources` | GoogleCloudAiplatformV1beta1AutomaticResources | A description of resources that to large degree are decided by Vertex AI, and require only a modest additional configuration. |
| `checkpointId` | string | The checkpoint id of the model. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the DeployedModel was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1beta1DedicatedResources | A description of resources that are dedicated to the DeployedModel, and that need a higher degree of manual configuration. |
| `disableContainerLogging` | boolean | For custom-trained Models and AutoML Tabular Models, the container of the DeployedModel instances will send `stderr` and `stdout` streams to Cloud Logging by default. Please note that the logs incur cost, which are subject to Cloud Logging pricing (https://cloud.google.com/logging/pricing). User can disable container logging by setting this flag to true. |
| `disableExplanations` | boolean | If true, deploy the model without explainable feature, regardless the existence of Model.explanation_spec or explanation_spec. |
| `displayName` | string | The display name of the DeployedModel. If not provided upon creation, the Model's display_name is used. |
| `enableAccessLogging` | boolean | If true, online prediction access logs are sent to Cloud Logging. These logs are like standard server access logs, containing information like timestamp and latency for each prediction request. Note that logs may incur a cost, especially if your project receives prediction requests at a high queries per second rate (QPS). Estimate your costs before enabling this option. |
| `enableContainerLogging` | boolean | If true, the container of the DeployedModel instances will send `stderr` and `stdout` streams to Cloud Logging. Only supported for custom-trained Models and AutoML Tabular Models. |
| `explanationSpec` | GoogleCloudAiplatformV1beta1ExplanationSpec | Explanation configuration for this DeployedModel. When deploying a Model using EndpointService.DeployModel, this value overrides the value of Model.explanation_spec. All fields of explanation_spec are optional in the request. If a field of explanation_spec is not populated, the value of the same field of Model.explanation_spec is inherited. If the corresponding Model.explanation_spec is not populated, all fields of the explanation_spec will be used for the explanation configuration. |
| `fasterDeploymentConfig` | GoogleCloudAiplatformV1beta1FasterDeploymentConfig | Configuration for faster model deployment. |
| `fullFineTunedResources` | GoogleCloudAiplatformV1beta1FullFineTunedResources | Optional. Resources for a full fine tuned model. |
| `gdcConnectedModel` | string | GDC pretrained / Gemini model name. The model name is a plain model name, e.g. gemini-1.5-flash-002. |
| `id` | string | Immutable. The ID of the DeployedModel. If not provided upon deployment, Vertex AI will generate a value for this ID. This value should be 1-10 characters, and valid characters are `/[0-9]/`. |
| `model` | string | The resource name of the Model that this is the deployment of. Note that the Model may be in a different location than the DeployedModel's Endpoint. The resource name may contain version id or version alias to specify the version. Example: `projects/{project}/locations/{location}/models/{model}@2` or `projects/{project}/locations/{location}/models/{model}@golden` if no version is specified, the default version will be deployed. |
| `modelVersionId` | string | Output only. The version ID of the model that is deployed. |
| `privateEndpoints` | GoogleCloudAiplatformV1beta1PrivateEndpoints | Output only. Provide paths for users to send predict/explain/health requests directly to the deployed model services running on Cloud via private services access. This field is populated if network is configured. |
| `rolloutOptions` | GoogleCloudAiplatformV1beta1RolloutOptions | Options for configuring rolling deployments. |
| `serviceAccount` | string | The service account that the DeployedModel's container runs as. Specify the email address of the service account. If this service account is not specified, the container runs as a service account that doesn't have access to the resource project. Users deploying the Model must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `sharedResources` | string | The resource name of the shared DeploymentResourcePool to deploy on. Format: `projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `speculativeDecodingSpec` | GoogleCloudAiplatformV1beta1SpeculativeDecodingSpec | Optional. Spec for configuring speculative decoding. |
| `status` | GoogleCloudAiplatformV1beta1DeployedModelStatus | Output only. Runtime status of the deployed model. |
| `systemLabels` | `map<string, string>` | System labels to apply to Model Garden deployments. System labels are managed by Google for internal use only. |

### `GoogleCloudAiplatformV1beta1DeployedModelRef` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | Immutable. The ID of the Checkpoint deployed in the DeployedModel. |
| `deployedModelId` | string | Immutable. An ID of a DeployedModel in the above Endpoint. |
| `endpoint` | string | Immutable. A resource name of an Endpoint. |

### `GoogleCloudAiplatformV1beta1DeployedModelStatus` fields

| Field | Type | Description |
|---|---|---|
| `availableReplicaCount` | integer (int32) | Output only. The number of available replicas of the deployed model. |
| `lastUpdateTime` | string (google-datetime) | Output only. The time at which the status was last updated. |
| `message` | string | Output only. The latest deployed model's status message (if any). |

### `GoogleCloudAiplatformV1beta1DeploymentResourcePool` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this DeploymentResourcePool was created. |
| `dedicatedResources` | GoogleCloudAiplatformV1beta1DedicatedResources | Required. The underlying DedicatedResources that the DeploymentResourcePool uses. |
| `disableContainerLogging` | boolean | If the DeploymentResourcePool is deployed with custom-trained Models or AutoML Tabular Models, the container(s) of the DeploymentResourcePool will send `stderr` and `stdout` streams to Cloud Logging by default. Please note that the logs incur cost, which are subject to Cloud Logging pricing (https://cloud.google.com/logging/pricing). User can disable container logging by setting this flag to true. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for a DeploymentResourcePool. If set, this DeploymentResourcePool will be secured by this key. Endpoints and the DeploymentResourcePool they deploy in need to have the same EncryptionSpec. |
| `name` | string | Immutable. The resource name of the DeploymentResourcePool. Format: `projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | The service account that the DeploymentResourcePool's container(s) run as. Specify the email address of the service account. If this service account is not specified, the container(s) run as a service account that doesn't have access to the resource project. Users deploying the Models to this DeploymentResourcePool must have the `iam.serviceAccounts.actAs` permission on this service account. |

### `GoogleCloudAiplatformV1beta1DeprovisionSemanticGovernancePolicyEngineRequest` fields

| Field | Type | Description |
|---|---|---|
| `force` | boolean | Optional. If true, the operation bypass checks on current state and force the deprovisioning operation. |

### `GoogleCloudAiplatformV1beta1DestinationFeatureSetting` fields

| Field | Type | Description |
|---|---|---|
| `destinationField` | string | Specify the field name in the export destination. If not specified, Feature ID is used. |
| `featureId` | string | Required. The ID of the Feature to apply the setting to. |

### `GoogleCloudAiplatformV1beta1Detector` fields

| Field | Type | Description |
|---|---|---|
| `customDetectorConfig` | GoogleCloudAiplatformV1beta1CustomDetectorConfig | Optional. The detection logic for a customer-defined detector. Unset on Google-managed detectors, whose logic is not customer visible. |
| `description` | string | Optional. A description of what the detector scans for. |
| `displayName` | string | Optional. The human-readable name of the detector. Example: "Large refund issued". |
| `name` | string | Identifier. The resource name of the detector. Format: `projects/{project}/locations/{location}/detectors/{detector}` |
| `revisionCreateTime` | string (google-datetime) | Output only. When this revision was created. |
| `revisionId` | string | Output only. The revision id of the configuration in this response. |
| `selectedRevisionId` | string | Output only. The revision that runs when this detector is ACTIVE. Set whatever the state, because the selected revision is kept through a disable. May differ from `revision_id`: an edit does not change the selected revision, so `revision_id != selected_revision_id` means this detector is holding an edit that enabling it would not apply. |
| `state` | string enum | Output only. The state of the detector. Only an ACTIVE detector scans. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `DISABLED`. |

### `GoogleCloudAiplatformV1beta1DirectPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1beta1Tensor>` | The prediction input. |
| `parameters` | GoogleCloudAiplatformV1beta1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1beta1DirectPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1beta1Tensor>` | The prediction output. |
| `parameters` | GoogleCloudAiplatformV1beta1Tensor | The parameters that govern the prediction. |

### `GoogleCloudAiplatformV1beta1DirectRawPredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `input` | string (byte) | The prediction input. |
| `methodName` | string | Fully qualified name of the API method being invoked to perform predictions. Format: `/namespace.Service/Method/` Example: `/tensorflow.serving.PredictionService/Predict` |

### `GoogleCloudAiplatformV1beta1DirectRawPredictResponse` fields

| Field | Type | Description |
|---|---|---|
| `output` | string (byte) | The prediction output. |

### `GoogleCloudAiplatformV1beta1DisableXmanagerOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Output only. Operation metadata for DisableXmanager. |
| `progress` | string | Output only. Progress Message for DisableXmanager LRO |

### `GoogleCloudAiplatformV1beta1DiscoveryEngineAssistantConfig` fields

| Field | Type | Description |
|---|---|---|
| `assistant` | string | Required. The resource name of the Discovery Engine Assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}`. For example: `projects/123/locations/global/collections/default_collection/engines/my-engine/assistants/default_assistant`. |

### `GoogleCloudAiplatformV1beta1DiskSpec` fields

| Field | Type | Description |
|---|---|---|
| `bootDiskSizeGb` | integer (int32) | Size in GB of the boot disk (default is 100GB). |
| `bootDiskType` | string | Type of the boot disk. For non-A3U machines, the default value is "pd-ssd", for A3U machines, the default value is "hyperdisk-balanced". Valid values: "pd-ssd" (Persistent Disk Solid State Drive), "pd-standard" (Persistent Disk Hard Disk Drive) or "hyperdisk-balanced". |

### `GoogleCloudAiplatformV1beta1DistillationDataStats` fields

| Field | Type | Description |
|---|---|---|
| `trainingDatasetStats` | GoogleCloudAiplatformV1beta1DatasetStats | Output only. Statistics computed for the training dataset. |

### `GoogleCloudAiplatformV1beta1DistillationHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. Adapter size for distillation. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_ONE`, `ADAPTER_SIZE_TWO`, `ADAPTER_SIZE_FOUR`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `batchSize` | string (int64) | Optional. Batch size for tuning. This feature is only available for open source models. |
| `epochCount` | string (int64) | Optional. Number of complete passes the model makes over the entire training dataset during training. |
| `learningRate` | number (double) | Optional. Specifies the learning rate for tuning. Mutually exclusive with `learning_rate_multiplier`. This feature is only available for open source models. |
| `learningRateMultiplier` | number (double) | Optional. Multiplier for adjusting the default learning rate. |

### `GoogleCloudAiplatformV1beta1DistillationSpec` fields

| Field | Type | Description |
|---|---|---|
| `baseTeacherModel` | string | The base teacher model that is being distilled. See Supported models (https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models). |
| `hyperParameters` | GoogleCloudAiplatformV1beta1DistillationHyperParameters | Optional. Hyperparameters for Distillation. |
| `pipelineRootDirectory` | string | Deprecated. A path in a Cloud Storage bucket, which will be treated as the root output directory of the distillation pipeline. It is used by the system to generate the paths of output artifacts. |
| `promptDatasetUri` | string | Optional. Cloud Storage path to file containing prompt dataset for distillation. The dataset must be formatted as a JSONL file. |
| `studentModel` | string | The student model that is being tuned, e.g., "google/gemma-2b-1.1-it". Deprecated. Use base_model instead. |
| `trainingDatasetUri` | string | Deprecated. Cloud Storage path to file containing training dataset for tuning. The dataset must be formatted as a JSONL file. |
| `tunedTeacherModelSource` | string | The resource name of the Tuned teacher model. Format: `projects/{project}/locations/{location}/models/{model}`. |
| `tuningMode` | string enum | Optional. Specifies the tuning mode for distillation (sft part). This feature is only available for open source models. Values: `TUNING_MODE_UNSPECIFIED`, `TUNING_MODE_FULL`, `TUNING_MODE_PEFT_ADAPTER`. |
| `validationDatasetUri` | string | Optional. Cloud Storage path to file containing validation dataset for tuning. The dataset must be formatted as a JSONL file. |

### `GoogleCloudAiplatformV1beta1DnsPeeringConfig` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Required. The DNS name suffix of the zone being peered to, e.g., "my-internal-domain.corp.". Must end with a dot. |
| `targetNetwork` | string | Required. The VPC network name in the target_project where the DNS zone specified by 'domain' is visible. |
| `targetProject` | string | Required. The project ID hosting the Cloud DNS managed zone that contains the 'domain'. The Vertex AI Service Agent requires the dns.peer role on this project. |

### `GoogleCloudAiplatformV1beta1DocumentMediaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to return. If empty, defaults to \[PAGE_IMAGE\] when DocumentMediaMetadata is set. When DocumentMediaMetadata is not set, default document processing is used (for example, page images for PDFs). Values: `CONTENT_LAYER_UNSPECIFIED`, `PAGE_IMAGE`, `PAGE_TEXT`. |
| `endPage` | integer (int32) | Optional. 1-indexed inclusive end page. |
| `startPage` | integer (int32) | Optional. 1-indexed inclusive start page. |

### `GoogleCloudAiplatformV1beta1DoubleArray` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | A list of double values. |

### `GoogleCloudAiplatformV1beta1DynamicRetrievalConfig` fields

| Field | Type | Description |
|---|---|---|
| `dynamicThreshold` | number (float) | Optional. The threshold to be used in dynamic retrieval. If not set, a system default value is used. |
| `mode` | string enum | The mode of the predictor to be used in dynamic retrieval. Values: `MODE_UNSPECIFIED`, `MODE_DYNAMIC`. |

### `GoogleCloudAiplatformV1beta1EmbedContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoTruncate` | boolean | Optional. Deprecated: Please use EmbedContentConfig.auto_truncate instead. Whether to silently truncate the input content if it's longer than the maximum sequence length. |
| `content` | GoogleCloudAiplatformV1beta1Content | Required. The content to be embedded. |
| `embedContentConfig` | GoogleCloudAiplatformV1beta1EmbedContentRequestEmbedContentConfig | Optional. Configuration for the EmbedContent request. |
| `model` | string | Required. The name of the publisher model requested to serve the prediction. Format: `projects/{project}/locations/{location}/publishers/*/models/*` |
| `outputDimensionality` | integer (int32) | Optional. Deprecated: Please use EmbedContentConfig.output_dimensionality instead. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end. |
| `taskType` | string enum | Optional. Deprecated: Please use EmbedContentConfig.task_type instead. The task type of the embedding. Values: `UNSPECIFIED`, `RETRIEVAL_QUERY`, `RETRIEVAL_DOCUMENT`, `SEMANTIC_SIMILARITY`, `CLASSIFICATION`, `CLUSTERING`, `QUESTION_ANSWERING`, `FACT_VERIFICATION`, `CODE_RETRIEVAL_QUERY`. |
| `title` | string | Optional. Deprecated: Please use EmbedContentConfig.title instead. The title for the text. |

### `GoogleCloudAiplatformV1beta1EmbedContentRequestEmbedContentConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioTrackExtraction` | boolean | Optional. Whether to extract audio from video content. |
| `autoTruncate` | boolean | Optional. Whether to silently truncate the input content if it's longer than the maximum sequence length. Only applicable to text-only embedding models. |
| `documentOcr` | boolean | Optional. Whether to enable OCR for document content. |
| `outputDimensionality` | integer (int32) | Optional. Reduced dimension for the output embedding. If set, excessive values in the output embedding are truncated from the end. |
| `taskType` | string enum | Optional. The task type of the embedding. Only applicable to text-only embedding models. Values: `UNSPECIFIED`, `RETRIEVAL_QUERY`, `RETRIEVAL_DOCUMENT`, `SEMANTIC_SIMILARITY`, `CLASSIFICATION`, `CLUSTERING`, `QUESTION_ANSWERING`, `FACT_VERIFICATION`, `CODE_RETRIEVAL_QUERY`. |
| `title` | string | Optional. The title for the text. Only applicable to text-only embedding models. |

### `GoogleCloudAiplatformV1beta1EmbedContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `embedding` | GoogleCloudAiplatformV1beta1EmbedContentResponseEmbedding | The embedding generated from the input content. |
| `truncated` | boolean | Whether the input content was truncated before generating the embedding. |
| `usageMetadata` | GoogleCloudAiplatformV1beta1UsageMetadata | Usage metadata about the response(s). |

### `GoogleCloudAiplatformV1beta1EmbedContentResponseEmbedding` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (float)>` | Embedding vector values. |

### `GoogleCloudAiplatformV1beta1EnableDetectorRequest` fields

| Field | Type | Description |
|---|---|---|
| `revisionId` | string | Optional. The revision to run. Unset enables the detector's latest revision, which is the common case: publish what I just wrote. |

### `GoogleCloudAiplatformV1beta1EnableModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | Optional. The ID links the Marketplace listing to the underlying Vertex AI model endpoint. Format: `services/{service_id}` Format: `services/{service_id}` Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1EnableModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `enablementState` | string enum | Output only. The result of the model enablement. Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ENABLEMENT_STATE_SUCCEEDED`, `ENABLEMENT_STATE_FAILED`. |
| `publisherEndpoint` | string | Output only. The publisher endpoint that the project is enabled for. Format: `projects/{project}/locations/{location}/publishers/{publisher}/models/{publisher_model}` |
| `regionalEnableModelResponses` | `array<GoogleCloudAiplatformV1beta1RegionalEnableModelResponse>` | Output only. List of all per- sub region responses for enable model. If non-empty: - The publisher model is the multi-regional/global publisher model resource. - The enablement state is successful if all sub-regions succeeded; failure otherwise. This list is only populated for publisher models where enablement was delegated to sub-regions. |

### `GoogleCloudAiplatformV1beta1EnableXmanagerOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Output only. Operation metadata for EnableXmanager. |
| `progress` | string | Output only. Progress Message for EnableXmanager LRO |

### `GoogleCloudAiplatformV1beta1EncryptionSpec` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | Required. Resource name of the Cloud KMS key used to protect the resource. The Cloud KMS key must be in the same region as the resource. It must have the format `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. |

### `GoogleCloudAiplatformV1beta1Endpoint` fields

| Field | Type | Description |
|---|---|---|
| `clientConnectionConfig` | GoogleCloudAiplatformV1beta1ClientConnectionConfig | Configurations that are applied to the endpoint for online prediction. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Endpoint was created. |
| `dedicatedEndpointDns` | string | Output only. DNS of the dedicated endpoint. Will only be populated if dedicated_endpoint_enabled is true. Depending on the features enabled, uid might be a random number or a string. For example, if fast_tryout is enabled, uid will be fasttryout. Format: `https://{endpoint_id}.{region}-{uid}.prediction.vertexai.goog`. |
| `dedicatedEndpointEnabled` | boolean | If true, the endpoint will be exposed through a dedicated DNS \[Endpoint.dedicated_endpoint_dns\]. Your request to the dedicated DNS will be isolated from other users' traffic and will have better performance and reliability. Note: Once you enabled dedicated endpoint, you won't be able to send request to the shared DNS {region}-aiplatform.googleapis.com. The limitation will be removed soon. |
| `deployedModels` | `array<GoogleCloudAiplatformV1beta1DeployedModel>` | Output only. The models deployed in this Endpoint. To add or remove DeployedModels use EndpointService.DeployModel and EndpointService.UndeployModel respectively. |
| `description` | string | The description of the Endpoint. |
| `displayName` | string | Required. The display name of the Endpoint. The name can be up to 128 characters long and can consist of any UTF-8 characters. |
| `enablePrivateServiceConnect` | boolean | Deprecated: If true, expose the Endpoint via private service connect. Only one of the fields, network or enable_private_service_connect, can be set. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key spec for an Endpoint. If set, this Endpoint and all sub-resources of this Endpoint will be secured by this key. |
| `etag` | string | Used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `gdcConfig` | GoogleCloudAiplatformV1beta1GdcConfig | Configures the Google Distributed Cloud (GDC) environment for online prediction. Only set this field when the Endpoint is to be deployed in a GDC environment. |
| `genAiAdvancedFeaturesConfig` | GoogleCloudAiplatformV1beta1GenAiAdvancedFeaturesConfig | Optional. Configuration for GenAiAdvancedFeatures. If the endpoint is serving GenAI models, advanced features like native RAG integration can be configured. Currently, only Model Garden models are supported. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Endpoints. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `modelDeploymentMonitoringJob` | string | Output only. Resource name of the Model Monitoring job associated with this Endpoint if monitoring is enabled by JobService.CreateModelDeploymentMonitoringJob. Format: `projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |
| `name` | string | Identifier. The resource name of the Endpoint. |
| `network` | string | Optional. The full name of the Google Compute Engine network (https://cloud.google.com/compute/docs/networks-and-firewalls#networks) to which the Endpoint should be peered. Private services access must already be configured for the network. If left unspecified, the Endpoint is not peered with any network. Only one of the fields, network or enable_private_service_connect, can be set. Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`. Where `{project}` is a project number, as in `12345`, and `{network}` is network name. |
| `predictRequestResponseLoggingConfig` | GoogleCloudAiplatformV1beta1PredictRequestResponseLoggingConfig | Configures the request-response logging for online prediction. |
| `privateServiceConnectConfig` | GoogleCloudAiplatformV1beta1PrivateServiceConnectConfig | Optional. Configuration for private service connect. network and private_service_connect_config are mutually exclusive. |
| `publisherModelConfig` | GoogleCloudAiplatformV1beta1PublisherModelConfig | Optional. Configuration for a Publisher Model. This message contains details about a publisher model used with this Endpoint, such as logging config or data sharing settings. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `trafficSplit` | `map<string, integer (int32)>` | A map from a DeployedModel's ID to the percentage of this Endpoint's traffic that should be forwarded to that DeployedModel. If a DeployedModel's ID is not listed in this map, then it receives no traffic. The traffic percentage values must add up to 100, or map must be empty if the Endpoint is to not accept any traffic at a moment. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Endpoint was last updated. |

### `GoogleCloudAiplatformV1beta1EnterpriseWebSearch` fields

| Field | Type | Description |
|---|---|---|
| `blockingConfidence` | string enum | Optional. Sites with confidence level chosen & above this value will be blocked from the search results. Values: `PHISH_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_HIGH_AND_ABOVE`, `BLOCK_HIGHER_AND_ABOVE`, `BLOCK_VERY_HIGH_AND_ABOVE`, `BLOCK_ONLY_EXTREMELY_HIGH`. |
| `excludeDomains` | `array<string>` | Optional. List of domains to be excluded from the search results. The default limit is 2000 domains. |

### `GoogleCloudAiplatformV1beta1EntityIdSelector` fields

| Field | Type | Description |
|---|---|---|
| `csvSource` | GoogleCloudAiplatformV1beta1CsvSource | Source of Csv |
| `entityIdField` | string | Source column that holds entity IDs. If not provided, entity IDs are extracted from the column named entity_id. |

### `GoogleCloudAiplatformV1beta1EntityType` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this EntityType was created. |
| `description` | string | Optional. Description of the EntityType. |
| `etag` | string | Optional. Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your EntityTypes. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information on and examples of labels. No more than 64 user labels can be associated with one EntityType (System labels are excluded)." System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `monitoringConfig` | GoogleCloudAiplatformV1beta1FeaturestoreMonitoringConfig | Optional. The default monitoring configuration for all Features with value type (Feature.ValueType) BOOL, STRING, DOUBLE or INT64 under this EntityType. If this is populated with \[FeaturestoreMonitoringConfig.monitoring_interval\] specified, snapshot analysis monitoring is enabled. Otherwise, snapshot analysis monitoring is disabled. |
| `name` | string | Immutable. Name of the EntityType. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` The last part entity_type is assigned by the client. The entity_type can be up to 64 characters long and can consist only of ASCII Latin letters A-Z and a-z and underscore(\_), and ASCII digits 0-9 starting with a letter. The value will be unique given a featurestore. |
| `offlineStorageTtlDays` | integer (int32) | Optional. Config for data retention policy in offline storage. TTL in days for feature values that will be stored in offline storage. The Feature Store offline storage periodically removes obsolete feature values older than `offline_storage_ttl_days` since the feature generation time. If unset (or explicitly set to 0), default to 4000 days TTL. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this EntityType was most recently updated. |

### `GoogleCloudAiplatformV1beta1EnvVar` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Name of the environment variable. Must be a valid C identifier. |
| `value` | string | Required. Variables that reference a $(VAR_NAME) are expanded using the previous defined environment variables in the container and any service environment variables. If a variable cannot be resolved, the reference in the input string will be unchanged. The $(VAR_NAME) syntax can be escaped with a double $$, ie: $$(VAR_NAME). Escaped references will never be expanded, regardless of whether the variable exists or not. |

### `GoogleCloudAiplatformV1beta1EnvironmentControl` fields

| Field | Type | Description |
|---|---|---|
| `holder` | string enum | Output only. Who controls the browser now. Values: `HOLDER_UNSPECIFIED`, `AGENT`, `USER`. |

### `GoogleCloudAiplatformV1beta1ErrorAnalysisAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `attributedItems` | `array<GoogleCloudAiplatformV1beta1ErrorAnalysisAnnotationAttributedItem>` | Attributed items for a given annotation, typically representing neighbors from the training sets constrained by the query type. |
| `outlierScore` | number (double) | The outlier score of this annotated item. Usually defined as the min of all distances from attributed items. |
| `outlierThreshold` | number (double) | The threshold used to determine if this annotation is an outlier or not. |
| `queryType` | string enum | The query type used for finding the attributed items. Values: `QUERY_TYPE_UNSPECIFIED`, `ALL_SIMILAR`, `SAME_CLASS_SIMILAR`, `SAME_CLASS_DISSIMILAR`. |

### `GoogleCloudAiplatformV1beta1ErrorAnalysisAnnotationAttributedItem` fields

| Field | Type | Description |
|---|---|---|
| `annotationResourceName` | string | The unique ID for each annotation. Used by FE to allocate the annotation in DB. |
| `distance` | number (double) | The distance of this item to the annotation. |

### `GoogleCloudAiplatformV1beta1EvaluateDatasetRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoraterConfig` | GoogleCloudAiplatformV1beta1AutoraterConfig | Optional. Autorater config used for evaluation. Currently only publisher Gemini models are supported. Format: `projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL}.` |
| `dataset` | GoogleCloudAiplatformV1beta1EvaluationDataset | Required. The dataset used for evaluation. |
| `location` | string | Required. The resource name of the Location to evaluate the dataset. Format: `projects/{project}/locations/{location}` |
| `metrics` | `array<GoogleCloudAiplatformV1beta1Metric>` | Required. The metrics used for evaluation. |
| `outputConfig` | GoogleCloudAiplatformV1beta1OutputConfig | Required. Config for evaluation output. |

### `GoogleCloudAiplatformV1beta1EvaluateDatasetResponse` fields

| Field | Type | Description |
|---|---|---|
| `aggregationOutput` | GoogleCloudAiplatformV1beta1AggregationOutput | Output only. Aggregation statistics derived from results of EvaluationService. |
| `outputInfo` | GoogleCloudAiplatformV1beta1OutputInfo | Output only. Output info for EvaluationService. |

### `GoogleCloudAiplatformV1beta1EvaluateDatasetRun` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | Output only. The checkpoint id used in the evaluation run. Only populated when evaluating checkpoints. |
| `error` | GoogleRpcStatus | Output only. The error of the evaluation run if any. |
| `evaluateDatasetResponse` | GoogleCloudAiplatformV1beta1EvaluateDatasetResponse | Output only. Results for EvaluationService. |
| `evaluationRun` | string | Output only. The resource name of the evaluation run. Format: `projects/{project}/locations/{location}/evaluationRuns/{evaluation_run_id}`. |
| `operationName` | string | Output only. Deprecated: The updated architecture uses evaluation_run instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `evaluationRun` (`evaluation_run` in the description). |

### `GoogleCloudAiplatformV1beta1EvaluateInstancesRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowCrossRegionModel` | boolean | Optional. Allows judge models to be called outside the data residency jurisdiction of the request location (for example, on the `global` endpoint). A jurisdiction is the boundary ML processing is guaranteed to stay in, such as the US for `us-central1`. The service picks where to call each judge model as follows: 1. Fully-qualified model name (`projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}`): called in `{location}`. If `{location}` is outside the request location's jurisdiction, this flag must be true or the request fails. 2. Gemini model given by ID, or chosen by the service (for example, for predefined metrics): called in the request location. If the model isn't served there, it's called on the jurisdiction's multi-region endpoint (`us` for `us-*` regions). If it isn't served in the jurisdiction either, it's called on the `global` endpoint when this flag is true; otherwise the request fails. 3. Partner model given by ID: called in the model's default region. If that region is outside the request location's jurisdiction, this flag must be true or the request fails. |
| `autoraterConfig` | GoogleCloudAiplatformV1beta1AutoraterConfig | Optional. Autorater config used for evaluation. Not applicable for predefined metrics (PredefinedMetricSpec); the server uses its own model configuration for predefined metrics and this field is ignored. |
| `bleuInput` | GoogleCloudAiplatformV1beta1BleuInput | Instances and metric spec for bleu metric. |
| `coherenceInput` | GoogleCloudAiplatformV1beta1CoherenceInput | Input for coherence metric. |
| `cometInput` | GoogleCloudAiplatformV1beta1CometInput | Translation metrics. Input for Comet metric. |
| `exactMatchInput` | GoogleCloudAiplatformV1beta1ExactMatchInput | Auto metric instances. Instances and metric spec for exact match metric. |
| `fluencyInput` | GoogleCloudAiplatformV1beta1FluencyInput | LLM-based metric instance. General text generation metrics, applicable to other categories. Input for fluency metric. |
| `fulfillmentInput` | GoogleCloudAiplatformV1beta1FulfillmentInput | Input for fulfillment metric. |
| `groundednessInput` | GoogleCloudAiplatformV1beta1GroundednessInput | Input for groundedness metric. |
| `instance` | GoogleCloudAiplatformV1beta1EvaluationInstance | The instance to be evaluated. |
| `location` | string | Required. The resource name of the Location to evaluate the instances. Format: `projects/{project}/locations/{location}` |
| `metricSources` | `array<GoogleCloudAiplatformV1beta1MetricSource>` | Optional. The metrics (either inline or registered) used for evaluation. Currently, we only support evaluating a single metric. If multiple metrics are provided, only the first one will be evaluated. |
| `metrics` | `array<GoogleCloudAiplatformV1beta1Metric>` | The metrics used for evaluation. Currently, we only support evaluating a single metric. If multiple metrics are provided, only the first one will be evaluated. |
| `metricxInput` | GoogleCloudAiplatformV1beta1MetricxInput | Input for Metricx metric. |
| `pairwiseMetricInput` | GoogleCloudAiplatformV1beta1PairwiseMetricInput | Input for pairwise metric. |
| `pairwiseQuestionAnsweringQualityInput` | GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityInput | Input for pairwise question answering quality metric. |
| `pairwiseSummarizationQualityInput` | GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityInput | Input for pairwise summarization quality metric. |
| `pointwiseMetricInput` | GoogleCloudAiplatformV1beta1PointwiseMetricInput | Input for pointwise metric. |
| `questionAnsweringCorrectnessInput` | GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessInput | Input for question answering correctness metric. |
| `questionAnsweringHelpfulnessInput` | GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessInput | Input for question answering helpfulness metric. |
| `questionAnsweringQualityInput` | GoogleCloudAiplatformV1beta1QuestionAnsweringQualityInput | Input for question answering quality metric. |
| `questionAnsweringRelevanceInput` | GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceInput | Input for question answering relevance metric. |
| `rougeInput` | GoogleCloudAiplatformV1beta1RougeInput | Instances and metric spec for rouge metric. |
| `rubricBasedInstructionFollowingInput` | GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingInput | Rubric Based Instruction Following metric. |
| `safetyInput` | GoogleCloudAiplatformV1beta1SafetyInput | Input for safety metric. |
| `summarizationHelpfulnessInput` | GoogleCloudAiplatformV1beta1SummarizationHelpfulnessInput | Input for summarization helpfulness metric. |
| `summarizationQualityInput` | GoogleCloudAiplatformV1beta1SummarizationQualityInput | Input for summarization quality metric. |
| `summarizationVerbosityInput` | GoogleCloudAiplatformV1beta1SummarizationVerbosityInput | Input for summarization verbosity metric. |
| `toolCallValidInput` | GoogleCloudAiplatformV1beta1ToolCallValidInput | Tool call metric instances. Input for tool call valid metric. |
| `toolNameMatchInput` | GoogleCloudAiplatformV1beta1ToolNameMatchInput | Input for tool name match metric. |
| `toolParameterKeyMatchInput` | GoogleCloudAiplatformV1beta1ToolParameterKeyMatchInput | Input for tool parameter key match metric. |
| `toolParameterKvMatchInput` | GoogleCloudAiplatformV1beta1ToolParameterKVMatchInput | Input for tool parameter key value match metric. |
| `trajectoryAnyOrderMatchInput` | GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchInput | Input for trajectory match any order metric. |
| `trajectoryExactMatchInput` | GoogleCloudAiplatformV1beta1TrajectoryExactMatchInput | Input for trajectory exact match metric. |
| `trajectoryInOrderMatchInput` | GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchInput | Input for trajectory in order match metric. |
| `trajectoryPrecisionInput` | GoogleCloudAiplatformV1beta1TrajectoryPrecisionInput | Input for trajectory precision metric. |
| `trajectoryRecallInput` | GoogleCloudAiplatformV1beta1TrajectoryRecallInput | Input for trajectory recall metric. |
| `trajectorySingleToolUseInput` | GoogleCloudAiplatformV1beta1TrajectorySingleToolUseInput | Input for trajectory single tool use metric. |

### `GoogleCloudAiplatformV1beta1EvaluateInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `bleuResults` | GoogleCloudAiplatformV1beta1BleuResults | Results for bleu metric. |
| `coherenceResult` | GoogleCloudAiplatformV1beta1CoherenceResult | Result for coherence metric. |
| `cometResult` | GoogleCloudAiplatformV1beta1CometResult | Translation metrics. Result for Comet metric. |
| `exactMatchResults` | GoogleCloudAiplatformV1beta1ExactMatchResults | Auto metric evaluation results. Results for exact match metric. |
| `fluencyResult` | GoogleCloudAiplatformV1beta1FluencyResult | LLM-based metric evaluation result. General text generation metrics, applicable to other categories. Result for fluency metric. |
| `fulfillmentResult` | GoogleCloudAiplatformV1beta1FulfillmentResult | Result for fulfillment metric. |
| `groundednessResult` | GoogleCloudAiplatformV1beta1GroundednessResult | Result for groundedness metric. |
| `metricResults` | `array<GoogleCloudAiplatformV1beta1MetricResult>` | Metric results for each instance. The order of the metric results is guaranteed to be the same as the order of the instances in the request. |
| `metricxResult` | GoogleCloudAiplatformV1beta1MetricxResult | Result for Metricx metric. |
| `pairwiseMetricResult` | GoogleCloudAiplatformV1beta1PairwiseMetricResult | Result for pairwise metric. |
| `pairwiseQuestionAnsweringQualityResult` | GoogleCloudAiplatformV1beta1PairwiseQuestionAnsweringQualityResult | Result for pairwise question answering quality metric. |
| `pairwiseSummarizationQualityResult` | GoogleCloudAiplatformV1beta1PairwiseSummarizationQualityResult | Result for pairwise summarization quality metric. |
| `pointwiseMetricResult` | GoogleCloudAiplatformV1beta1PointwiseMetricResult | Generic metrics. Result for pointwise metric. |
| `questionAnsweringCorrectnessResult` | GoogleCloudAiplatformV1beta1QuestionAnsweringCorrectnessResult | Result for question answering correctness metric. |
| `questionAnsweringHelpfulnessResult` | GoogleCloudAiplatformV1beta1QuestionAnsweringHelpfulnessResult | Result for question answering helpfulness metric. |
| `questionAnsweringQualityResult` | GoogleCloudAiplatformV1beta1QuestionAnsweringQualityResult | Question answering only metrics. Result for question answering quality metric. |
| `questionAnsweringRelevanceResult` | GoogleCloudAiplatformV1beta1QuestionAnsweringRelevanceResult | Result for question answering relevance metric. |
| `rougeResults` | GoogleCloudAiplatformV1beta1RougeResults | Results for rouge metric. |
| `rubricBasedInstructionFollowingResult` | GoogleCloudAiplatformV1beta1RubricBasedInstructionFollowingResult | Result for rubric based instruction following metric. |
| `safetyResult` | GoogleCloudAiplatformV1beta1SafetyResult | Result for safety metric. |
| `summarizationHelpfulnessResult` | GoogleCloudAiplatformV1beta1SummarizationHelpfulnessResult | Result for summarization helpfulness metric. |
| `summarizationQualityResult` | GoogleCloudAiplatformV1beta1SummarizationQualityResult | Summarization only metrics. Result for summarization quality metric. |
| `summarizationVerbosityResult` | GoogleCloudAiplatformV1beta1SummarizationVerbosityResult | Result for summarization verbosity metric. |
| `toolCallValidResults` | GoogleCloudAiplatformV1beta1ToolCallValidResults | Tool call metrics. Results for tool call valid metric. |
| `toolNameMatchResults` | GoogleCloudAiplatformV1beta1ToolNameMatchResults | Results for tool name match metric. |
| `toolParameterKeyMatchResults` | GoogleCloudAiplatformV1beta1ToolParameterKeyMatchResults | Results for tool parameter key match metric. |
| `toolParameterKvMatchResults` | GoogleCloudAiplatformV1beta1ToolParameterKVMatchResults | Results for tool parameter key value match metric. |
| `trajectoryAnyOrderMatchResults` | GoogleCloudAiplatformV1beta1TrajectoryAnyOrderMatchResults | Result for trajectory any order match metric. |
| `trajectoryExactMatchResults` | GoogleCloudAiplatformV1beta1TrajectoryExactMatchResults | Result for trajectory exact match metric. |
| `trajectoryInOrderMatchResults` | GoogleCloudAiplatformV1beta1TrajectoryInOrderMatchResults | Result for trajectory in order match metric. |
| `trajectoryPrecisionResults` | GoogleCloudAiplatformV1beta1TrajectoryPrecisionResults | Result for trajectory precision metric. |
| `trajectoryRecallResults` | GoogleCloudAiplatformV1beta1TrajectoryRecallResults | Results for trajectory recall metric. |
| `trajectorySingleToolUseResults` | GoogleCloudAiplatformV1beta1TrajectorySingleToolUseResults | Results for trajectory single tool use metric. |

### `GoogleCloudAiplatformV1beta1EvaluatedAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `dataItemPayload` | any | Output only. The data item payload that the Model predicted this EvaluatedAnnotation on. |
| `errorAnalysisAnnotations` | `array<GoogleCloudAiplatformV1beta1ErrorAnalysisAnnotation>` | Annotations of model error analysis results. |
| `evaluatedDataItemViewId` | string | Output only. ID of the EvaluatedDataItemView under the same ancestor ModelEvaluation. The EvaluatedDataItemView consists of all ground truths and predictions on data_item_payload. |
| `explanations` | `array<GoogleCloudAiplatformV1beta1EvaluatedAnnotationExplanation>` | Explanations of predictions. Each element of the explanations indicates the explanation for one explanation Method. The attributions list in the EvaluatedAnnotationExplanation.explanation object corresponds to the predictions list. For example, the second element in the attributions list explains the second element in the predictions list. |
| `groundTruths` | `array<any>` | Output only. The ground truth Annotations, i.e. the Annotations that exist in the test data the Model is evaluated on. For true positive, there is one and only one ground truth annotation, which matches the only prediction in predictions. For false positive, there are zero or more ground truth annotations that are similar to the only prediction in predictions, but not enough for a match. For false negative, there is one and only one ground truth annotation, which doesn't match any predictions created by the model. The schema of the ground truth is stored in ModelEvaluation.annotation_schema_uri |
| `predictions` | `array<any>` | Output only. The model predicted annotations. For true positive, there is one and only one prediction, which matches the only one ground truth annotation in ground_truths. For false positive, there is one and only one prediction, which doesn't match any ground truth annotation of the corresponding data_item_view_id. For false negative, there are zero or more predictions which are similar to the only ground truth annotation in ground_truths but not enough for a match. The schema of the prediction is stored in ModelEvaluation.annotation_schema_uri |
| `type` | string enum | Output only. Type of the EvaluatedAnnotation. Values: `EVALUATED_ANNOTATION_TYPE_UNSPECIFIED`, `TRUE_POSITIVE`, `FALSE_POSITIVE`, `FALSE_NEGATIVE`. |

### `GoogleCloudAiplatformV1beta1EvaluatedAnnotationExplanation` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | GoogleCloudAiplatformV1beta1Explanation | Explanation attribution response details. |
| `explanationType` | string | Explanation type. For AutoML Image Classification models, possible values are: \* `image-integrated-gradients` \* `image-xrai` |

### `GoogleCloudAiplatformV1beta1EvaluationConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoraterConfig` | GoogleCloudAiplatformV1beta1AutoraterConfig | Optional. Autorater config for evaluation. |
| `datasetCustomMetrics` | `array<GoogleCloudAiplatformV1beta1DatasetCustomMetric>` | Optional. Specifications for custom dataset-level aggregations. |
| `inferenceGenerationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Optional. Configuration options for inference generation and outputs. If not set, default generation parameters are used. |
| `metrics` | `array<GoogleCloudAiplatformV1beta1Metric>` | Required. The metrics used for evaluation. |
| `outputConfig` | GoogleCloudAiplatformV1beta1OutputConfig | Required. Config for evaluation output. |

### `GoogleCloudAiplatformV1beta1EvaluationDataset` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudAiplatformV1beta1BigQuerySource | BigQuery source holds the dataset. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | Cloud storage source holds the dataset. Currently only one Cloud Storage file path is supported. |

### `GoogleCloudAiplatformV1beta1EvaluationExperiment` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this experiment was created. |
| `displayName` | string | Required. The display name of the evaluation experiment. |
| `evaluationRuns` | `array<string>` | Required. The EvaluationRuns that are part of this experiment. |
| `labels` | `map<string, string>` | Optional. Labels for the evaluation experiment. |
| `metadata` | `map<string, any>` | Optional. Metadata about the evaluation experiment, can be used by the caller to store additional tracking information about the experiment. |
| `name` | string | Identifier. The resource name of the EvaluationExperiment. This is a unique identifier. Format: `projects/{project}/locations/{location}/evaluationExperiments/{evaluation_experiment}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this experiment was last updated. |

### `GoogleCloudAiplatformV1beta1EvaluationInstance` fields

| Field | Type | Description |
|---|---|---|
| `agentData` | GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData | Optional. Deprecated: Use `agent_eval_data` instead. Data used for agent evaluation. REST JSON field name of the replacement (a separate field with its own type; see its row): `agentEvalData` (`agent_eval_data` in the description). |
| `agentEvalData` | GoogleCloudAiplatformV1beta1AgentData | Optional. Data used for agent evaluation. |
| `interactionsDataSource` | GoogleCloudAiplatformV1beta1EvaluationInstanceInteractionsDataSource | Optional. Source for populating `AgentData` from an Interactions API interaction. If set, no other agent data source fields (`cloud_trace_agent_data_source`, `agent_eval_data`, `agent_data`) may be set. The request will be rejected with INVALID_ARGUMENT if multiple agent data sources are provided. |
| `otherData` | GoogleCloudAiplatformV1beta1EvaluationInstanceMapInstance | Optional. Other data used to populate placeholders based on their key. If a key conflicts with a field in the EvaluationInstance (e.g. `prompt`), the value of the field will take precedence over the value in other_data. |
| `prompt` | GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData | Optional. Data used to populate placeholder `prompt` in a metric prompt template. |
| `reference` | GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData | Optional. Data used to populate placeholder `reference` in a metric prompt template. |
| `response` | GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData | Optional. Data used to populate placeholder `response` in a metric prompt template. |
| `rubricGroups` | `map<string, GoogleCloudAiplatformV1beta1RubricGroup>` | Optional. Named groups of rubrics associated with the prompt. This is used for rubric-based evaluations where rubrics can be referenced by a key. The key could represent versions, associated metrics, etc. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Optional. Unique identifier of the agent. This ID is used to refer to this agent, e.g., in AgentEvent.author, or in the `sub_agents` field. It must be unique within the `agents` map. |
| `agentType` | string | Optional. The type or class of the agent (e.g., "LlmAgent", "RouterAgent", "ToolUseAgent"). Useful for the autorater to understand the expected behavior of the agent. |
| `description` | string | Optional. A high-level description of the agent's role and responsibilities. Critical for evaluating if the agent is routing tasks correctly. |
| `developerInstruction` | GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData | Optional. Contains instructions from the developer for the agent. Can be static or a dynamic prompt template used with the `AgentEvent.state_delta` field. |
| `subAgents` | `array<string>` | Optional. The list of valid agent IDs (names) that this agent can delegate to. This defines the directed edges in the agent system graph topology. |
| `tools` | GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfigTools | List of tools. |
| `toolsText` | string | A JSON string containing a list of tools available to an agent with info such as name, description, parameters and required parameters. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfigTools` fields

| Field | Type | Description |
|---|---|---|
| `tool` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. List of tools: each tool can have multiple function declarations. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData` fields

| Field | Type | Description |
|---|---|---|
| `agentConfig` | GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfig | Optional. Deprecated: Use `agent_eval_data` instead. Agent configuration. |
| `agents` | `map<string, GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfig>` | Optional. The static Agent Configuration. This map defines the graph structure of the agent system. Key: agent_id (matches the `author` field in events). Value: The static configuration of the agent (tools, instructions, sub-agents). |
| `developerInstruction` | GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData | Optional. Deprecated: Use `agents.developer_instruction` or `turns.events.active_instruction` instead. A field containing instructions from the developer for the agent. |
| `events` | GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataEvents | A list of events. |
| `tools` | GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataTools | List of tools. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `toolsText` | string | A JSON string containing a list of tools available to an agent with info such as name, description, parameters and required parameters. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `turns` | `array<GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataConversationTurn>` | Optional. The chronological list of conversation turns. Each turn represents a logical execution cycle (e.g., User Input -> Agent Response). |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataAgentEvent` fields

| Field | Type | Description |
|---|---|---|
| `activeTools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. The list of tools that were active/available to the agent at the time of this event. This overrides the `AgentConfig.tools` if set. |
| `author` | string | Required. The ID of the agent or entity that generated this event. |
| `content` | GoogleCloudAiplatformV1beta1Content | Required. The content of the event (e.g., text response, tool call, tool response). |
| `eventTime` | string (google-datetime) | Optional. The timestamp when the event occurred. |
| `stateDelta` | `map<string, any>` | Optional. The change in the session state caused by this event. This is a key-value map of fields that were modified or added by the event. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataConversationTurn` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataAgentEvent>` | Optional. The list of events that occurred during this turn. |
| `turnId` | string | Optional. A unique identifier for the turn. Useful for referencing specific turns across systems. |
| `turnIndex` | integer (int32) | Required. The 0-based index of the turn in the conversation sequence. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataEvents` fields

| Field | Type | Description |
|---|---|---|
| `event` | `array<GoogleCloudAiplatformV1beta1Content>` | Optional. A list of events. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataTools` fields

| Field | Type | Description |
|---|---|---|
| `tool` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. List of tools: each tool can have multiple function declarations. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData` fields

| Field | Type | Description |
|---|---|---|
| `contents` | GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceDataContents | List of Gemini content data. |
| `text` | string | Text data. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceDataContents` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GoogleCloudAiplatformV1beta1Content>` | Optional. Repeated contents. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceInteractionsDataSource` fields

| Field | Type | Description |
|---|---|---|
| `geminiAgentConfig` | GoogleCloudAiplatformV1beta1GeminiAgentConfig | Optional. Gemini Agent (Vertex AI Agent resource). |
| `interaction` | string | Required. The interaction to evaluate. Format: `projects/{project}/locations/{location}/interactions/{interaction}`. |

### `GoogleCloudAiplatformV1beta1EvaluationInstanceMapInstance` fields

| Field | Type | Description |
|---|---|---|
| `mapInstance` | `map<string, GoogleCloudAiplatformV1beta1EvaluationInstanceInstanceData>` | Optional. Map of instance data. |

### `GoogleCloudAiplatformV1beta1EvaluationItem` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this item was created. |
| `displayName` | string | Required. The display name of the EvaluationItem. |
| `error` | GoogleRpcStatus | Output only. Error for the evaluation item. |
| `evaluationItemType` | string enum | Required. The type of the EvaluationItem. Values: `EVALUATION_ITEM_TYPE_UNSPECIFIED`, `REQUEST`, `RESULT`, `HARBOR_TASK`. |
| `evaluationRequest` | GoogleCloudAiplatformV1beta1EvaluationRequest | The request to evaluate. |
| `evaluationResponse` | GoogleCloudAiplatformV1beta1EvaluationResult | Output only. The response from evaluation. |
| `gcsUri` | string | The Cloud Storage object where the request or response is stored. |
| `harborTask` | GoogleCloudAiplatformV1beta1HarborTask | Output only. A Harbor task. Populated when evaluation_item_type == HARBOR_TASK. HARBOR_TASK items are created by ImportEvaluationSet and can't be created or updated directly. |
| `labels` | `map<string, string>` | Optional. Labels for the EvaluationItem. |
| `metadata` | any | Optional. Metadata for the EvaluationItem. |
| `name` | string | Identifier. The resource name of the EvaluationItem. Format: `projects/{project}/locations/{location}/evaluationItems/{evaluation_item}` |

### `GoogleCloudAiplatformV1beta1EvaluationItemRevision` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this revision was created. |
| `name` | string | Identifier. The resource name of the EvaluationItemRevision. Format: `projects/{project}/locations/{location}/evaluationItems/{evaluation_item}/revisions/{revision}` |
| `snapshot` | GoogleCloudAiplatformV1beta1EvaluationItem | Output only. A copy of the EvaluationItem at the time the revision was created, including its payload. `snapshot.name` is the name of the source EvaluationItem. |

### `GoogleCloudAiplatformV1beta1EvaluationMetric` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the EvaluationMetric was created. |
| `description` | string | Optional. A description of the EvaluationMetric. |
| `displayName` | string | Required. The user-friendly display name for the EvaluationMetric. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Customer-managed encryption key spec for this EvaluationMetric. If set, this EvaluationMetric will be secured by this key. |
| `gcsUri` | string | Optional. The Google Cloud Storage URI that stores the metric specification.. |
| `labels` | `map<string, string>` | Optional. Labels for the evaluation metric. |
| `metric` | GoogleCloudAiplatformV1beta1Metric | Optional. The metric configuration. Only LLMMetric and CustomCodeExecutionMetric are supported. |
| `name` | string | Identifier. The resource name of the EvaluationMetric. Format: `projects/{project}/locations/{location}/evaluationMetrics/{evaluation_metric}` |
| `updateTime` | string (google-datetime) | Output only. The time when the EvaluationMetric was last updated. |

### `GoogleCloudAiplatformV1beta1EvaluationParserConfig` fields

| Field | Type | Description |
|---|---|---|
| `customCodeParserConfig` | GoogleCloudAiplatformV1beta1EvaluationParserConfigCustomCodeParserConfig | Optional. Use custom code to parse the LLM response. |

### `GoogleCloudAiplatformV1beta1EvaluationParserConfigCustomCodeParserConfig` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionRegion` | string | Optional. The region to use for code execution. If set, the Code Execution Sandbox will be invoked in the specified region regardless of the request's originating region. Must be a region where the Code Execution Sandbox is available. For the current list of supported regions (https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/locations). If unset, the request's originating region is used. |
| `parsingFunction` | string | Required. Python function for parsing results. The function should be defined within this string. The function takes a list of strings (LLM responses) and should return either a list of dictionaries (for rubrics) or a single dictionary (for a metric result). Example function signature: def parse(responses: list\[str\]) -> list\[dict\[str, Any\]\] \| dict\[str, Any\]: When parsing rubrics, return a list of dictionaries, where each dictionary represents a Rubric. Example for rubrics: \[ { "content": {"property": {"description": "The response is factual."}}, "type": "FACTUALITY", "importance": "HIGH" }, { "content": {"property": {"description": "The response is fluent."}}, "type": "FLUENCY", "importance": "MEDIUM" } \] When parsing critique results, return a dictionary representing a MetricResult. Example for a metric result: { "score": 0.8, "explanation": "The model followed most instructions.", "rubric_verdicts": \[...\] } ... code for result extraction and aggregation |

### `GoogleCloudAiplatformV1beta1EvaluationPrompt` fields

| Field | Type | Description |
|---|---|---|
| `agentData` | GoogleCloudAiplatformV1beta1AgentData | Optional. Represents the complete execution trace of a multi-turn conversation, which can involve single or multiple agents. This serves as the input context for agent scraping. |
| `promptTemplateData` | GoogleCloudAiplatformV1beta1EvaluationPromptPromptTemplateData | Prompt template data. |
| `text` | string | Text prompt. |
| `userScenario` | GoogleCloudAiplatformV1beta1EvaluationPromptUserScenario | Optional. The generated user scenario used to drive multi-turn agent running results. |
| `value` | any | Fields and values that can be used to populate the prompt template. |

### `GoogleCloudAiplatformV1beta1EvaluationPromptPromptTemplateData` fields

| Field | Type | Description |
|---|---|---|
| `values` | `map<string, GoogleCloudAiplatformV1beta1Content>` | The values for fields in the prompt template. |

### `GoogleCloudAiplatformV1beta1EvaluationPromptUserScenario` fields

| Field | Type | Description |
|---|---|---|
| `conversationPlan` | string | Required. The plan for the conversation, used to drive the multi-turn agent run and generate the simulated agent evaluation dataset. |
| `startingPrompt` | string | Required. The prompt that starts the conversation between the simulated user and the agent under test. |

### `GoogleCloudAiplatformV1beta1EvaluationRequest` fields

| Field | Type | Description |
|---|---|---|
| `candidateResponses` | `array<GoogleCloudAiplatformV1beta1CandidateResponse>` | Optional. Responses from model under test and other baseline models for comparison. |
| `goldenResponse` | GoogleCloudAiplatformV1beta1CandidateResponse | Optional. The Ideal response or ground truth. |
| `prompt` | GoogleCloudAiplatformV1beta1EvaluationPrompt | Optional. The request/prompt to evaluate. |
| `rubrics` | `map<string, GoogleCloudAiplatformV1beta1RubricGroup>` | Optional. Named groups of rubrics associated with this prompt. The key is a user-defined name for the rubric group. |

### `GoogleCloudAiplatformV1beta1EvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `candidateResults` | `array<GoogleCloudAiplatformV1beta1CandidateResult>` | Optional. The results for the metric. |
| `evaluationRequest` | string | Required. The request item that was evaluated. Format: projects/{project}/locations/{location}/evaluationItems/{evaluation_item} |
| `evaluationRequestRevision` | string | Output only. The EvaluationItemRevision that was evaluated, set when the evaluation run's data source is an EvaluationSetRevision. Format: `projects/{project}/locations/{location}/evaluationItems/{evaluation_item}/revisions/{revision}`. |
| `evaluationRun` | string | Required. The evaluation run that was used to generate the result. Format: projects/{project}/locations/{location}/evaluationRuns/{evaluation_run} |
| `harborTask` | GoogleCloudAiplatformV1beta1HarborTask | Output only. The Harbor task that was run. Set for results of evaluation runs over HARBOR_TASK items. |
| `metadata` | any | Optional. Metadata about the evaluation result. |
| `metric` | string | Required. The metric that was evaluated. |
| `request` | GoogleCloudAiplatformV1beta1EvaluationRequest | Required. The request that was evaluated. |

### `GoogleCloudAiplatformV1beta1EvaluationResults` fields

| Field | Type | Description |
|---|---|---|
| `evaluationSet` | string | The evaluation set where item level results are stored. |
| `lossAnalysisResults` | `array<GoogleCloudAiplatformV1beta1LossAnalysisResult>` | Output only. The results of the auto-loss analysis performed on the eval set associated with the run. |
| `summaryMetrics` | GoogleCloudAiplatformV1beta1SummaryMetrics | Optional. The summary metrics for the evaluation run. |

### `GoogleCloudAiplatformV1beta1EvaluationRubricConfig` fields

| Field | Type | Description |
|---|---|---|
| `predefinedRubricGenerationSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricPredefinedMetricSpec | Dynamically generate rubrics using a predefined spec. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricGenerationSpec | Dynamically generate rubrics using this specification. |
| `rubricGroupKey` | string | Required. The key used to save the generated rubrics. If a generation spec is provided, this key will be used for the name of the generated rubric group. Otherwise, this key will be used to look up the existing rubric group on the evaluation item. Note that if a rubric group key is specified on both a rubric config and an evaluation metric, the key from the metric will be used to select the rubrics for evaluation. |

### `GoogleCloudAiplatformV1beta1EvaluationRun` fields

| Field | Type | Description |
|---|---|---|
| `completionTime` | string (google-datetime) | Output only. Time when the evaluation run was completed. |
| `createTime` | string (google-datetime) | Output only. Time when the evaluation run was created. |
| `dataSource` | GoogleCloudAiplatformV1beta1EvaluationRunDataSource | Required. The data source for the evaluation run. |
| `displayName` | string | Required. The display name of the Evaluation Run. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Customer-managed encryption key spec for this EvaluationRun. If set, this EvaluationRun will be secured by this key. |
| `error` | GoogleRpcStatus | Output only. Only populated when the evaluation run's state is FAILED or CANCELLED. |
| `evaluationConfig` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfig | Optional. The configuration used for the evaluation. Optional when analysis_configs is provided. |
| `evaluationExperiment` | string | Optional. The resource name of the evaluation experiment for the evaluation run. Setting the evaluation experiment will add the run to the experiment. Multiple runs can be added to the same experiment. Format: `projects/{project}/locations/{location}/evaluationExperiments/{evaluation_experiment}` |
| `evaluationResults` | GoogleCloudAiplatformV1beta1EvaluationResults | Output only. The results of the evaluation run. Only populated when the evaluation run's state is SUCCEEDED. |
| `evaluationSetSnapshot` | string | Output only. The specific evaluation set of the evaluation run. For runs with an evaluation set input, this will be that same set. For runs with BigQuery input, it's the sampled BigQuery dataset. |
| `inferenceConfigs` | `map<string, GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfig>` | Optional. The candidate to inference config map for the evaluation run. The candidate can be up to 128 characters long and can consist of any UTF-8 characters. |
| `labels` | `map<string, string>` | Optional. Labels for the evaluation run. |
| `metadata` | any | Optional. Metadata about the evaluation run, can be used by the caller to store additional tracking information about the evaluation run. |
| `name` | string | Identifier. The resource name of the EvaluationRun. This is a unique identifier. Format: `projects/{project}/locations/{location}/evaluationRuns/{evaluation_run}` |
| `serviceAccount` | string | Optional. The service account to run the evaluation run as. If set, the run uses this service account to access Google Cloud resources. Access is limited to the IAM permissions that you grant to the service account. Must be provided if an inference config sets `harbor_run_config`, `data_agent_config`. If no inference config requires this field, setting it returns an error. The caller must have the `iam.serviceAccounts.actAs` permission on this service account, and the project's Vertex AI Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) must have the `roles/iam.serviceAccountTokenCreator` role on it. |
| `state` | string enum | Output only. The state of the evaluation run. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `INFERENCE`, `GENERATING_RUBRICS`, `GENERATING_LOSS_CLUSTERS`. |

### `GoogleCloudAiplatformV1beta1EvaluationRunDataSource` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryRequestSet` | GoogleCloudAiplatformV1beta1BigQueryRequestSet | Evaluation data in bigquery. |
| `evaluationSet` | string | The EvaluationSet resource name. Format: `projects/{project}/locations/{location}/evaluationSets/{evaluation_set}` |
| `evaluationSetRevision` | string | The EvaluationSetRevision resource name. The run evaluates the item revisions frozen in the revision, so later changes to the EvaluationSet and its EvaluationItems do not affect it. Format: `projects/{project}/locations/{location}/evaluationSets/{evaluation_set}/revisions/{revision}` |

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowCrossRegionModel` | boolean | Optional. Allows judge models to be called outside the data residency jurisdiction of the run location (for example, on the `global` endpoint). A jurisdiction is the boundary ML processing is guaranteed to stay in, such as the US for `us-central1`. The service picks where to call each judge model as follows: 1. Fully-qualified model name (`projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}`): called in `{location}`. If `{location}` is outside the run location's jurisdiction, this flag must be true or the request fails. 2. Gemini model given by ID, or chosen by the service (for example, for predefined metrics): called in the run location. If the model isn't served there, it's called on the jurisdiction's multi-region endpoint (`us` for `us-*` regions). If it isn't served in the jurisdiction either, it's called on the `global` endpoint when this flag is true; otherwise the request fails. 3. Partner model given by ID: called in the model's default region. If that region is outside the run location's jurisdiction, this flag must be true or the request fails. |
| `autoraterConfig` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigAutoraterConfig | Optional. The autorater config for the evaluation run. |
| `cloudLoggingConfig` | GoogleCloudAiplatformV1beta1CloudLoggingConfig | Optional. Configuration for exporting evaluation results to Cloud Logging. |
| `datasetCustomMetrics` | `array<GoogleCloudAiplatformV1beta1DatasetCustomMetric>` | Optional. Specifications for custom dataset-level aggregations. |
| `lossAnalysisConfig` | `array<GoogleCloudAiplatformV1beta1LossAnalysisConfig>` | Optional. Specifications for loss analysis. Each config can be specified for one metric. |
| `metrics` | `array<GoogleCloudAiplatformV1beta1EvaluationRunMetric>` | Optional. The metrics to be calculated in the evaluation run. Required when analysis_configs is not set. |
| `outputConfig` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigOutputConfig | Optional. The output config for the evaluation run. |
| `promptTemplate` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigPromptTemplate | The prompt template used for inference. The values for variables in the prompt template are defined in EvaluationItem.EvaluationPrompt.PromptTemplateData.values. |
| `rubricConfigs` | `array<GoogleCloudAiplatformV1beta1EvaluationRubricConfig>` | Optional. The rubric configs for the evaluation run. They are used to generate rubrics which can be used by rubric-based metrics. Multiple rubric configs can be specified for rubric generation but only one rubric config can be used for a rubric-based metric. If more than one rubric config is provided, the evaluation metric must specify a rubric group key. Note that if a generation spec is specified on both a rubric config and an evaluation metric, the rubrics generated for the metric will be used for evaluation. |

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigAutoraterConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoraterModel` | string | Optional. The fully qualified name of the publisher model or tuned autorater endpoint to use. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Tuned model endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `generationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Optional. Configuration options for model generation and outputs. |
| `sampleCount` | integer (int32) | Optional. Number of samples for each instance in the dataset. If not specified, the default is 4. Minimum value is 1, maximum value is 32. |

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1beta1BigQueryDestination | BigQuery destination for evaluation output. |
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Cloud Storage destination for evaluation output. |

### `GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigPromptTemplate` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Prompt template stored in Cloud Storage. Format: "gs://my-bucket/file-name.txt". |
| `promptTemplate` | string | Inline prompt template. Template variables should be in the format "{var_name}". Example: "Translate the following from {source_lang} to {target_lang}: {text}" |

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentConfig` | GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigInferenceAgentConfig | Optional. Deprecated: Use `agents` instead. Agent config used to generate responses. |
| `agentRunConfig` | GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigAgentRunConfig | Optional. Agent run config. |
| `agents` | `map<string, GoogleCloudAiplatformV1beta1AgentConfig>` | Optional. Contains the static configurations for each agent in the system. Key: agent_id (matches the `author` field in events). Value: The static configuration of the agent. |
| `generationConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | Optional. Generation config. |
| `harborRunConfig` | GoogleCloudAiplatformV1beta1HarborRunConfig | Optional. Config for running an agent on tasks in Harbor format in a sandboxed batch environment. Its presence routes the run to the Harbor batch inference path; which datasets and tasks run is carried by the `harbor_task` of each evaluation item. If this field is set, the evaluation run must set `service_account`. The Harbor task run in sandbox will use the service account. |
| `model` | string | Optional. The fully qualified name of the publisher model or endpoint to use. Anthropic and Llama third-party models are also supported through Model Garden. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Third-party model formats: `projects/{project}/locations/{location}/publishers/anthropic/models/{model}` or `projects/{project}/locations/{location}/publishers/llama/models/{model}` Endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `parallelism` | integer (int32) | Optional. The parallelism of the evaluation run for the inference step. If not specified, the default parallelism will be used. |
| `promptTemplate` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigPromptTemplate | Optional. The prompt template used for inference. The values for variables in the prompt template are defined in EvaluationItem.EvaluationPrompt.PromptTemplateData.values. If not specified, the prompt template in the EvaluationConfig will be used. |
| `rawAgentTrajectoryDestination` | GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigRawAgentTrajectoryDestination | Optional. The destination for the raw, unconverted agent trajectory data the run produces. |

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigAgentRunConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentEngine` | string | Optional. The resource name of the Agent Engine. Format: projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine} For example: projects/123/locations/us-central1/reasoningEngines/456 |
| `dataAgentConfig` | GoogleCloudAiplatformV1beta1DataAgentConfig | Optional. Config for scraping a Gemini Data Analytics data agent. The scraping service runs the agent via the DataChatService Chat API and returns the resulting trajectory for evaluation. |
| `discoveryEngineAssistantConfig` | GoogleCloudAiplatformV1beta1DiscoveryEngineAssistantConfig | Optional. Config for scraping a Discovery Engine Assistant. The scraping service runs the assistant via the Discovery Engine AssistantService and returns the resulting trajectory for evaluation. |
| `geminiAgentConfig` | GoogleCloudAiplatformV1beta1GeminiAgentConfig | Optional. Config for scraping a Gemini Agent via the Interactions API. The scraping service creates interactions against the agent and returns the resulting interaction traces for evaluation. |
| `runtimeRevision` | string | Optional. The resource name of an Agent Engine runtime revision to run the agent on. All session and query calls go to this revision and bypass the traffic configuration of its Agent Engine. Format: projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/runtimeRevisions/{runtime_revision} For example: projects/123/locations/us-central1/reasoningEngines/456/runtimeRevisions/7 |
| `sessionInput` | GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigSessionInput | Optional. The session input to get agent running results. |
| `userSimulatorConfig` | GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigAgentRunConfigUserSimulatorConfig | The configuration for a user simulator that uses an LLM to generate messages on behalf of the user. |

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigAgentRunConfigUserSimulatorConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxTurn` | integer (int32) | Maximum number of invocations allowed by the multi-turn agent scraping. This property allows us to stop a run-off conversation, where the agent and the user simulator get into a never ending loop. The initial fixed prompt is also counted as an invocation. |
| `modelConfig` | GoogleCloudAiplatformV1beta1GenerationConfig | The configuration for the model. |
| `modelName` | string | The model name to use for multi-turn agent scraping to get next user message, e.g. "gemini-3-flash-preview". |

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigInferenceAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `developerInstruction` | GoogleCloudAiplatformV1beta1Content | Optional. The developer instruction for the agent. |
| `tools` | `array<GoogleCloudAiplatformV1beta1Tool>` | Optional. The tools available to the agent. |

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigRawAgentTrajectoryDestination` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1beta1BigQueryDestination | BigQuery destination for the raw agent trace data. |
| `gcsDestination` | GoogleCloudAiplatformV1beta1GcsDestination | Cloud Storage destination for the raw agent trace data. |

### `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfigSessionInput` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `map<string, string>` | Optional. Additional parameters for the session, like app_name, etc. For example, {"app_name": "my-app"}. |
| `sessionState` | `map<string, any>` | Optional. Session specific memory which stores key conversation points. |
| `userId` | string | Optional. The user id for the agent session. The ID can be up to 128 characters long. |

### `GoogleCloudAiplatformV1beta1EvaluationRunMetric` fields

| Field | Type | Description |
|---|---|---|
| `computationBasedMetricSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricComputationBasedMetricSpec | Spec for a computation based metric. |
| `llmBasedMetricSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricLLMBasedMetricSpec | Spec for an LLM based metric. |
| `metric` | string | Required. The name of the metric. |
| `metricConfig` | GoogleCloudAiplatformV1beta1Metric | The metric config. |
| `metricResourceName` | string | Optional. The resource name of the metric definition. |
| `predefinedMetricSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricPredefinedMetricSpec | Spec for a pre-defined metric. |
| `rubricBasedMetricSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricBasedMetricSpec | Spec for rubric based metric. |

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricComputationBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `map<string, any>` | Optional. A map of parameters for the metric, e.g. {"rouge_type": "rougeL"}. |
| `type` | string enum | Required. The type of the computation based metric. Values: `COMPUTATION_BASED_METRIC_TYPE_UNSPECIFIED`, `EXACT_MATCH`, `BLEU`, `ROUGE`. |

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricLLMBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `additionalConfig` | `map<string, any>` | Optional. Optional additional configuration for the metric. |
| `judgeAutoraterConfig` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigAutoraterConfig | Optional. Optional configuration for the judge LLM (Autorater). |
| `metricPromptTemplate` | string | Required. Template for the prompt sent to the judge model. |
| `predefinedRubricGenerationSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricPredefinedMetricSpec | Dynamically generate rubrics using a predefined spec. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricGenerationSpec | Dynamically generate rubrics using this specification. |
| `rubricGroupKey` | string | Use a pre-defined group of rubrics associated with the input. Refers to a key in the rubric_groups map of EvaluationInstance. |
| `systemInstruction` | string | Optional. System instructions for the judge model. |

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricPredefinedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricSpecName` | string | Required. The name of a pre-defined metric, such as "instruction_following_v1" or "text_quality_v1". |
| `parameters` | `map<string, any>` | Optional. The parameters needed to run the pre-defined metric. |
| `stepAutoraterConfigs` | `map<string, GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigAutoraterConfig>` | Optional. Per-step autorater overrides for this predefined metric. Keys are evaluation stage names: "intent_extraction", "rubric_generation", "rubric_validation". |

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricBasedMetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `inlineRubrics` | GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricBasedMetricSpecRepeatedRubrics | Use rubrics provided directly in the spec. |
| `judgeAutoraterConfig` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigAutoraterConfig | Optional. Optional configuration for the judge LLM (Autorater). The definition of AutoraterConfig needs to be provided. |
| `metricPromptTemplate` | string | Optional. Template for the prompt used by the judge model to evaluate against rubrics. |
| `rubricGenerationSpec` | GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricGenerationSpec | Dynamically generate rubrics for evaluation using this specification. |
| `rubricGroupKey` | string | Use a pre-defined group of rubrics associated with the input content. This refers to a key in the `rubric_groups` map of `RubricEnhancedContents`. |

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricBasedMetricSpecRepeatedRubrics` fields

| Field | Type | Description |
|---|---|---|
| `rubrics` | `array<GoogleCloudAiplatformV1beta1Rubric>` | The list of rubrics. |

### `GoogleCloudAiplatformV1beta1EvaluationRunMetricRubricGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `metricResourceName` | string | Optional. Resource name of the metric definition. |
| `modelConfig` | GoogleCloudAiplatformV1beta1EvaluationRunEvaluationConfigAutoraterConfig | Optional. Configuration for the model used in rubric generation. Configs including sampling count and base model can be specified here. Flipping is not supported for rubric generation. |
| `promptTemplate` | string | Optional. Template for the prompt used to generate rubrics. The details should be updated based on the most-recent recipe requirements. |
| `rubricContentType` | string enum | Optional. The type of rubric content to be generated. Values: `RUBRIC_CONTENT_TYPE_UNSPECIFIED`, `PROPERTY`, `NL_QUESTION_ANSWER`, `PYTHON_CODE_ASSERTION`. |
| `rubricTypeOntology` | `array<string>` | Optional. An optional, pre-defined list of allowed types for generated rubrics. If this field is provided, it implies `include_rubric_type` should be true, and the generated rubric types should be chosen from this ontology. |

### `GoogleCloudAiplatformV1beta1EvaluationSet` fields

| Field | Type | Description |
|---|---|---|
| `agentConfigs` | `map<string, GoogleCloudAiplatformV1beta1AgentConfig>` | Optional. Static configurations for each agent associated with the items in this set. Key: `agent_id` (matches the `author` field in `events`). Value: The static configuration of the agent. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this item was created. |
| `displayName` | string | Required. The display name of the EvaluationSet. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Optional. Customer-managed encryption key spec for this EvaluationSet. If set, this EvaluationSet and its sub-resources will be secured by this key. |
| `evaluationItems` | `array<string>` | Required. The EvaluationItems that are part of this dataset. |
| `harborDataset` | GoogleCloudAiplatformV1beta1HarborDataset | Output only. Set when the items were imported from a Harbor dataset. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize your EvaluationSets. An EvaluationSet can have at most 64 labels. Label keys must be 1 to 63 characters (Unicode code points) long and must start with a lowercase letter. Label values can be empty and can be at most 63 characters long. Keys and values can each be at most 128 bytes when encoded in UTF-8, and can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. |
| `metadata` | any | Optional. Metadata for the EvaluationSet. |
| `name` | string | Identifier. The resource name of the EvaluationSet. Format: `projects/{project}/locations/{location}/evaluationSets/{evaluation_set}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this item was last updated. |

### `GoogleCloudAiplatformV1beta1EvaluationSetRevision` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this revision was created. |
| `name` | string | Identifier. The resource name of the EvaluationSetRevision. Format: `projects/{project}/locations/{location}/evaluationSets/{evaluation_set}/revisions/{revision}` |
| `snapshot` | GoogleCloudAiplatformV1beta1EvaluationSet | Output only. A copy of the EvaluationSet at the time the revision was created. Only `display_name`, `metadata` and `labels` are copied from the source set; `agent_configs` is not. `snapshot.name` is the name of the source EvaluationSet, and `snapshot.evaluation_items` contains EvaluationItemRevision resource names instead of EvaluationItem resource names. |

### `GoogleCloudAiplatformV1beta1Event` fields

| Field | Type | Description |
|---|---|---|
| `artifact` | string | Required. The relative resource name of the Artifact in the Event. |
| `eventTime` | string (google-datetime) | Output only. Time the Event occurred. |
| `execution` | string | Output only. The relative resource name of the Execution in the Event. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to annotate Events. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Event (System labels are excluded). See https://goo.gl/xmQnxf for more information and examples of labels. System reserved label keys are prefixed with "aiplatform.googleapis.com/" and are immutable. |
| `type` | string enum | Required. The type of the Event. Values: `TYPE_UNSPECIFIED`, `INPUT`, `OUTPUT`. |

### `GoogleCloudAiplatformV1beta1EventActions` fields

| Field | Type | Description |
|---|---|---|
| `artifactDelta` | `map<string, integer (int32)>` | Optional. Indicates that the event is updating an artifact. key is the filename, value is the version. |
| `escalate` | boolean | Optional. The agent is escalating to a higher level agent. |
| `requestedAuthConfigs` | `map<string, any>` | Optional. Will only be set by a tool response indicating tool request euc. Struct key is the function call id since one function call response (from model) could correspond to multiple function calls. Struct value is the required auth config, which can be another struct. |
| `skipSummarization` | boolean | Optional. If true, it won't call model to summarize function response. Only used for function_response event. |
| `stateDelta` | `map<string, any>` | Optional. Indicates that the event is updating the state with the given delta. |
| `transferAgent` | string | Optional. If set, the event transfers to the specified agent. |

### `GoogleCloudAiplatformV1beta1EventMetadata` fields

| Field | Type | Description |
|---|---|---|
| `branch` | string | Optional. The branch of the event. The format is like agent_1.agent_2.agent_3, where agent_1 is the parent of agent_2, and agent_2 is the parent of agent_3. Branch is used when multiple child agents shouldn't see their siblings' conversation history. |
| `customMetadata` | `map<string, any>` | The custom metadata of the LlmResponse. |
| `groundingMetadata` | GoogleCloudAiplatformV1beta1GroundingMetadata | Optional. Metadata returned to client when grounding is enabled. |
| `inputTranscription` | GoogleCloudAiplatformV1beta1Transcription | Optional. Audio transcription of user input. |
| `interrupted` | boolean | Optional. Flag indicating that LLM was interrupted when generating the content. Usually it's due to user interruption during a bidi streaming. |
| `longRunningToolIds` | `array<string>` | Optional. Set of ids of the long running function calls. Agent client will know from this field about which function call is long running. Only valid for function call event. |
| `outputTranscription` | GoogleCloudAiplatformV1beta1Transcription | Optional. Audio transcription of model output. |
| `partial` | boolean | Optional. Indicates whether the text content is part of a unfinished text stream. Only used for streaming mode and when the content is plain text. |
| `turnComplete` | boolean | Optional. Indicates whether the response from the model is complete. Only used for streaming mode. |

### `GoogleCloudAiplatformV1beta1EventSchedule` fields

| Field | Type | Description |
|---|---|---|
| `eventSource` | string | Optional. Deprecated: the identifier of a legacy webhook subscription. Unused when `channel_monitors` is set. |

### `GoogleCloudAiplatformV1beta1ExactMatchInput` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<GoogleCloudAiplatformV1beta1ExactMatchInstance>` | Required. Repeated exact match instances. |
| `metricSpec` | GoogleCloudAiplatformV1beta1ExactMatchSpec | Required. Spec for exact match metric. |

### `GoogleCloudAiplatformV1beta1ExactMatchInstance` fields

| Field | Type | Description |
|---|---|---|
| `prediction` | string | Required. Output of the evaluated model. |
| `reference` | string | Required. Ground truth used to compare against the prediction. |

### `GoogleCloudAiplatformV1beta1ExactMatchMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. Exact match score. |

### `GoogleCloudAiplatformV1beta1ExactMatchResults` fields

| Field | Type | Description |
|---|---|---|
| `exactMatchMetricValues` | `array<GoogleCloudAiplatformV1beta1ExactMatchMetricValue>` | Output only. Exact match metric values. |

### `GoogleCloudAiplatformV1beta1Example` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Example was created. |
| `displayName` | string | Optional. The display name for Example. |
| `exampleId` | string | Optional. Immutable. Unique identifier of an example. If not specified when upserting new examples, the example_id will be generated. |
| `storedContentsExample` | GoogleCloudAiplatformV1beta1StoredContentsExample | An example of chat history and its expected outcome to be used with GenerateContent. |

### `GoogleCloudAiplatformV1beta1ExampleStore` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this ExampleStore was created. |
| `description` | string | Optional. Description of the ExampleStore. |
| `displayName` | string | Required. Display name of the ExampleStore. |
| `exampleStoreConfig` | GoogleCloudAiplatformV1beta1ExampleStoreConfig | Required. Example Store config. |
| `name` | string | Identifier. The resource name of the ExampleStore. This is a unique identifier. Format: projects/{project}/locations/{location}/exampleStores/{example_store} |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this ExampleStore was most recently updated. |

### `GoogleCloudAiplatformV1beta1ExampleStoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `vertexEmbeddingModel` | string | Required. The embedding model to be used for vector embedding. Immutable. Supported models: \* "text-embedding-005" \* "text-multilingual-embedding-002" |

### `GoogleCloudAiplatformV1beta1Examples` fields

| Field | Type | Description |
|---|---|---|
| `exampleGcsSource` | GoogleCloudAiplatformV1beta1ExamplesExampleGcsSource | The Cloud Storage input instances. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | The Cloud Storage locations that contain the instances to be indexed for approximate nearest neighbor search. |
| `nearestNeighborSearchConfig` | any | The full configuration for the generated index, the semantics are the same as metadata and should match NearestNeighborSearchConfig (https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `neighborCount` | integer (int32) | The number of neighbors to return when querying for examples. |
| `presets` | GoogleCloudAiplatformV1beta1Presets | Simplified preset configuration, which automatically sets configuration values based on the desired query speed-precision trade-off and modality. |

### `GoogleCloudAiplatformV1beta1ExamplesArrayFilter` fields

| Field | Type | Description |
|---|---|---|
| `arrayOperator` | string enum | Required. The operator logic to use for filtering. Values: `ARRAY_OPERATOR_UNSPECIFIED`, `CONTAINS_ANY`, `CONTAINS_ALL`. |
| `values` | `array<string>` | Required. The values by which to filter examples. |

### `GoogleCloudAiplatformV1beta1ExamplesExampleGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `dataFormat` | string enum | The format in which instances are given, if not specified, assume it's JSONL format. Currently only JSONL format is supported. Values: `DATA_FORMAT_UNSPECIFIED`, `JSONL`. |
| `gcsSource` | GoogleCloudAiplatformV1beta1GcsSource | The Cloud Storage location for the input instances. |

### `GoogleCloudAiplatformV1beta1ExamplesOverride` fields

| Field | Type | Description |
|---|---|---|
| `crowdingCount` | integer (int32) | The number of neighbors to return that have the same crowding tag. |
| `dataFormat` | string enum | The format of the data being provided with each call. Values: `DATA_FORMAT_UNSPECIFIED`, `INSTANCES`, `EMBEDDINGS`. |
| `neighborCount` | integer (int32) | The number of neighbors to return. |
| `restrictions` | `array<GoogleCloudAiplatformV1beta1ExamplesRestrictionsNamespace>` | Restrict the resulting nearest neighbors to respect these constraints. |
| `returnEmbeddings` | boolean | If true, return the embeddings instead of neighbors. |

### `GoogleCloudAiplatformV1beta1ExamplesRestrictionsNamespace` fields

| Field | Type | Description |
|---|---|---|
| `allow` | `array<string>` | The list of allowed tags. |
| `deny` | `array<string>` | The list of deny tags. |
| `namespaceName` | string | The namespace name. |

### `GoogleCloudAiplatformV1beta1ExecutableCode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Required. The code to be executed. |
| `id` | string | Optional. Unique identifier of the `ExecutableCode` part. The server returns the `CodeExecutionResult` with the matching `id`. |
| `language` | string enum | Required. Programming language of the `code`. Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`. |

### `GoogleCloudAiplatformV1beta1ExecuteCodeRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1beta1Chunk>` | Required. The inputs used for the stateless code execution. |

### `GoogleCloudAiplatformV1beta1ExecuteCodeResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1beta1Chunk>` | The outputs from the sandbox environment. |

### `GoogleCloudAiplatformV1beta1ExecuteExtensionRequest` fields

| Field | Type | Description |
|---|---|---|
| `operationId` | string | Required. The desired ID of the operation to be executed in this extension as defined in ExtensionOperation.operation_id. |
| `operationParams` | `map<string, any>` | Optional. Request parameters that will be used for executing this operation. The struct should be in a form of map with param name as the key and actual param value as the value. E.g. If this operation requires a param "name" to be set to "abc". you can set this to something like {"name": "abc"}. |
| `runtimeAuthConfig` | GoogleCloudAiplatformV1beta1AuthConfig | Optional. Auth config provided at runtime to override the default value in Extension.manifest.auth_config. The AuthConfig.auth_type should match the value in Extension.manifest.auth_config. |

### `GoogleCloudAiplatformV1beta1ExecuteExtensionResponse` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Response content from the extension. The content should be conformant to the response.content schema in the extension's manifest/OpenAPI spec. |

### `GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<GoogleCloudAiplatformV1beta1Chunk>` | Required. The inputs to the sandbox environment. |

### `GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<GoogleCloudAiplatformV1beta1Chunk>` | The outputs from the sandbox environment. |

### `GoogleCloudAiplatformV1beta1Execution` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this Execution was created. |
| `description` | string | Description of the Execution |
| `displayName` | string | User provided display name of the Execution. May be up to 128 Unicode characters. |
| `etag` | string | An eTag used to perform consistent read-modify-write updates. If not set, a blind "overwrite" update happens. |
| `labels` | `map<string, string>` | The labels with user-defined metadata to organize your Executions. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. No more than 64 user labels can be associated with one Execution (System labels are excluded). |
| `metadata` | `map<string, any>` | Properties of the Execution. Top level metadata keys' heading and trailing spaces will be trimmed. The size of this field should not exceed 200KB. |
| `name` | string | Output only. The resource name of the Execution. |
| `schemaTitle` | string | The title of the schema describing the metadata. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `schemaVersion` | string | The version of the schema in `schema_title` to use. Schema title and version is expected to be registered in earlier Create Schema calls. And both are used together as unique identifiers to identify schemas within the local metadata store. |
| `state` | string enum | The state of this Execution. This is a property of the Execution, and does not imply or capture any ongoing process. This property is managed by clients (such as Vertex AI Pipelines) and the system does not prescribe or check the validity of state transitions. Values: `STATE_UNSPECIFIED`, `NEW`, `RUNNING`, `COMPLETE`, `FAILED`, `CACHED`, `CANCELLED`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Execution was last updated. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1DeployRequestEndpointConfig.dedicatedEndpointEnabled`, `GoogleCloudAiplatformV1beta1EvaluateDatasetRun.operationName` and `GoogleCloudAiplatformV1beta1EvaluationInstance.agentData` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Corrected from the Discovery document: the link https://cloud.google.com//compute/docs/networks-and-firewalls#networks has a double slash after the host name; this page shows it as https://cloud.google.com/compute/docs/networks-and-firewalls#networks.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1DeployPublisherModelRequest` (the schema; `deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1DeployRequestCustomModel.modelId` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use ModelConfig.model_user_id instead."
- Deprecated: `GoogleCloudAiplatformV1beta1DeployRequestEndpointConfig.dedicatedEndpointEnabled` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use dedicated_endpoint_disabled instead." "The limitations will be removed soon." REST JSON field name of the replacement (a separate field with its own type; see its row): `dedicatedEndpointDisabled` (`dedicated_endpoint_disabled` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1DistillationSpec.pipelineRootDirectory` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1DistillationSpec.studentModel` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use base_model instead."
- Deprecated: `GoogleCloudAiplatformV1beta1DistillationSpec.trainingDatasetUri` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1EmbedContentRequest.autoTruncate` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.auto_truncate instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EmbedContentRequest.outputDimensionality` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.output_dimensionality instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EmbedContentRequest.taskType` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.task_type instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EmbedContentRequest.title` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please use EmbedContentConfig.title instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EnableModelRequest.service` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1Endpoint.enablePrivateServiceConnect` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluateDatasetRun.operationName` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: The updated architecture uses evaluation_run instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `evaluationRun` (`evaluation_run` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstance.agentData` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `agentEvalData` (`agent_eval_data` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentConfig` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use `google.cloud.aiplatform.master.AgentConfig` in `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData.agentConfig` (its Discovery description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData.developerInstruction` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `agents.developer_instruction` or `turns.events.active_instruction` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData.tools` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentData.toolsText` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataTools` (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use `agent_eval_data` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationInstanceDeprecatedAgentDataTools.tool` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1EvaluationRunInferenceConfig.agentConfig` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `agents` instead."
- Deprecated: `GoogleCloudAiplatformV1beta1EventSchedule.eventSource` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Unused when `channel_monitors` is set."
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
