---
source:
  - https://ces.googleapis.com/$discovery/rest?version=v1
  - https://ces.googleapis.com/$discovery/rest?version=v1beta
---

# Gemini Enterprise for Customer Experience API message schemas (ces) (part 2/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/ces/`.

### `EvaluationResultGoldenExpectationOutcome`

- Specifies the expectation and the result of that expectation.
- Version: v1beta

### `EvaluationResultGoldenExpectationOutcomeToolInvocationResult`

- The result of the tool invocation check.
- Version: v1beta

### `EvaluationResultGoldenResult`

- The result of a golden evaluation.
- Version: v1beta

### `EvaluationResultGoldenResultTurnReplayResult`

- The result of running a single turn of the golden conversation.
- Version: v1beta

### `EvaluationResultHallucinationResult`

- The result of the hallucination check for a single turn.
- Version: v1beta

### `EvaluationResultOverallToolInvocationResult`

- The result of the overall tool invocation check.
- Version: v1beta

### `EvaluationResultScenarioExpectationOutcome`

- The outcome of a scenario expectation.
- Version: v1beta

### `EvaluationResultScenarioExpectationOutcomeObservedToolCall`

- The observed tool call and response.
- Version: v1beta

### `EvaluationResultScenarioResult`

- The outcome of a scenario evaluation.
- Version: v1beta

### `EvaluationResultScenarioResultMilestoneResult`

- Represents the result of a milestone execution.
- Version: v1beta

### `EvaluationResultScenarioRubricOutcome`

- The outcome of the evaluation against the rubric.
- Version: v1beta

### `EvaluationResultSemanticSimilarityResult`

- The result of the semantic similarity check.
- Version: v1beta

### `EvaluationResultSpanLatency`

- The latency of a span execution.
- Version: v1beta

### `EvaluationResultTaskCompletionResult`

- The result of the task completion check for the conversation.
- Version: v1beta

### `EvaluationResultToolCallLatency`

- The latency of a tool call execution.
- Version: v1beta

### `EvaluationResultUserGoalSatisfactionResult`

- The result of a user goal satisfaction check for a conversation.
- Version: v1beta

### `EvaluationRun`

- An evaluation run represents an all the evaluation results from an evaluation execution.
- Version: v1beta

### `EvaluationRunCachingSettings`

- Settings for evaluation run caching.
- Version: v1beta

### `EvaluationRunEvaluationRunSummary`

- Contains the summary of passed and failed result counts for a specific evaluation in an evaluation run.
- Version: v1beta

### `EvaluationRunProgress`

- The progress of the evaluation run.
- Version: v1beta

### `EvaluationScenario`

- The config for a scenario
- Version: v1beta

### `EvaluationScenarioExpectation`

- The expectation to evaluate the conversation produced by the simulation.
- Version: v1beta

### `EvaluationScenarioExpectationToolExpectation`

- The tool call and response pair to be evaluated.
- Version: v1beta

### `EvaluationScenarioMilestone`

- Represents a single milestone in the scenario. Used to guide the behaviour of the user simulator to follow a protocol. The user simulator executes the milestone sequentially and only proceeds to the next one if the success_criteria of that milestone is achieved.
- Version: v1beta

### `EvaluationScenarioUserFact`

- Facts about the user as a key value pair.
- Version: v1beta

### `EvaluationSettings`

- Settings for evaluation.
- Version: v1beta

### `EvaluationStep`

- A step defines a singular action to happen during the evaluation.
- Version: v1beta

### `Event`

- Event input.
- Version: v1 (same fields in v1beta)

### `Example`

- An example represents a sample conversation between the user and the agent(s).
- Version: v1 (same fields in v1beta)

### `ExecuteToolRequest`

- Request message for ToolService.ExecuteTool.
- Version: v1 (same fields in v1beta)

### `ExecuteToolResponse`

- Response message for ToolService.ExecuteTool.
- Version: v1 (same fields in v1beta)

### `ExperimentConfig`

- Experiment for the deployment.
- Version: v1 (same fields in v1beta)

### `ExperimentConfigVersionRelease`

- Version release for the experiment.
- Version: v1 (same fields in v1beta)

### `ExperimentConfigVersionReleaseTrafficAllocation`

- Traffic allocation for the version release.
- Version: v1 (same fields in v1beta)

### `ExportAppRequest`

- Request message for AgentService.ExportApp.
- Version: v1 (same fields in v1beta)

### `ExportAppResponse`

- Response message for AgentService.ExportApp.
- Version: v1 (same fields in v1beta)

### `ExportEvaluationResultsRequest`

- Request message for EvaluationService.ExportEvaluationResults.
- Version: v1beta

### `ExportEvaluationResultsResponse`

- Response message for EvaluationService.ExportEvaluationResults.
- Version: v1beta

### `ExportEvaluationRunsRequest`

- Request message for EvaluationService.ExportEvaluationRuns.
- Version: v1beta

### `ExportEvaluationRunsResponse`

- Response message for EvaluationService.ExportEvaluationRuns.
- Version: v1beta

### `ExportEvaluationsRequest`

- Request message for EvaluationService.ExportEvaluations.
- Version: v1beta

### `ExportEvaluationsResponse`

- Response message for EvaluationService.ExportEvaluations.
- Version: v1beta

### `ExportOptions`

- Options for exporting CES evaluation resources.
- Version: v1beta

### `ExpressionCondition`

- Expression condition based on session state.
- Version: v1 (same fields in v1beta)

### `FileContext`

- Files to be used as context. Files can be provided as raw bytes.
- Version: v1beta

### `FileContextFileBytes`

- File provided as raw bytes.
- Version: v1beta

### `FileSearchTool`

- The file search tool allows the agent to search across the files uploaded by the app/agent developer. It has presets to give relatively good quality search over the uploaded files and summarization of the retrieved results.
- Version: v1 (same fields in v1beta)

### `GenerateAppResourceRequest`

- Request message for AgentService.GenerateAppResource.
- Version: v1beta

### `GenerateAppResourceRequestAppGenerationConfig`

- The configuration to be used to generate the app.
- Version: v1beta

### `GenerateAppResourceRequestAppVersionContext`

- The app version context specifying the base snapshot and target agent.
- Version: v1beta

### `GenerateAppResourceRequestEvaluationGenerationConfig`

- The configuration to be used to generate the evaluations.
- Version: v1beta

### `GenerateAppResourceRequestEvaluationPersonasGenerationConfig`

- The configuration to be used to generate the evaluation personas.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenerateAppResourceRequestHillClimbingFixConfig`

- The configuration to be used for hill climbing fixes.
- Version: v1beta

### `GenerateAppResourceRequestQualityReportGenerationConfig`

- The configuration to be used for quality report generation.
- Version: v1beta

### `GenerateAppResourceRequestRefineInstructions`

- The instructions to be used to refine a part of the resource. The part of the resource can be specified with a start index, end index and a field mask. For example, if you want to refine a part of the agent instructions you can specify the index of the first character of the instructions, the index of the last character of the instructions and the field mask as "instructions".
- Version: v1beta

### `GenerateAppResourceRequestToolGenerationConfig`

- The configuration to be used to generate a tool.
- Version: v1beta

### `GenerateAppResourceRequestToolGenerationConfigOpenApiToolsetGenerationConfig`

- The configuration to be used to generate an Open API schema.
- Version: v1beta

### `GenerateAppResourceRequestToolGenerationConfigOpenApiToolsetGenerationConfigOperationGenerationConfig`

- The configuration to be used to generate an operation in the Open API schema.
- Version: v1beta

### `GenerateAppResourceResponse`

- Response message for AgentService.GenerateAppResource.
- Version: v1beta

### `GenerateAppResourceResponseAppResources`

- The list of app resources generated by the LLM assistant.
- Version: v1beta

### `GenerateAppResourceResponseEvaluations`

- The list of evaluations generated by the LLM assistant.
- Version: v1beta

### `GenerateAppResourceResponseGenerateResultInfo`

- This provides additional information about the generated result.
- Version: v1beta

### `GenerateAppResourceResponseTools`

- The list of tools generated by the LLM assistant.
- Version: v1beta

### `GenerateChatTokenRequest`

- Request message for WidgetService.GenerateChatToken.
- Version: v1 (same fields in v1beta)

### `GenerateChatTokenResponse`

- Response message for WidgetService.GenerateChatToken.
- Version: v1 (same fields in v1beta)

### `GenerateEvaluationOperationMetadata`

- Operation metadata for EvaluationService.GenerateEvaluation.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenerateEvaluationRequest`

- Request message for EvaluationService.GenerateEvaluation.
- Version: v1beta

### `GenerateOnboardingSuggestionsRequest`

- Request message for SessionService.GenerateOnboardingSuggestions.
- Version: v1 (same fields in v1beta)

### `GenerateOnboardingSuggestionsResponse`

- Response message for SessionService.GenerateOnboardingSuggestions.
- Version: v1 (same fields in v1beta)

### `GoogleSearchSuggestions`

- Search suggestions from Google Search Tool.
- Version: v1 (same fields in v1beta)

### `GoogleSearchTool`

- Represents a tool to perform Google web searches for grounding. See https://cloud.google.com/customer-engagement-ai/conversational-agents/ps/tool#google-search.
- Version: v1 (same fields in v1beta)

### `GoogleSearchToolPromptConfig`

- Prompt settings used by the model when processing or summarizing the google search results.
- Version: v1 (same fields in v1beta)

### `Guardrail`

- Guardrail contains a list of checks and balances to keep the agents safe and secure.
- Version: v1 (same fields in v1beta)

### `GuardrailCodeCallback`

- Guardrail that blocks the conversation based on the code callbacks provided.
- Version: v1 (same fields in v1beta)

### `GuardrailContentFilter`

- Guardrail that bans certain content from being used in the conversation.
- Version: v1 (same fields in v1beta)

### `GuardrailLlmPolicy`

- Guardrail that blocks the conversation if the LLM response is considered violating the policy based on the LLM classification.
- Version: v1 (same fields in v1beta)

### `GuardrailLlmPromptSecurity`

- Guardrail that blocks the conversation if the input is considered unsafe based on the LLM classification.
- Version: v1 (same fields in v1beta)

### `GuardrailLlmPromptSecurityDefaultSecuritySettings`

- Configuration for default system security settings.
- Version: v1 (same fields in v1beta)

### `GuardrailModelSafety`

- Model safety settings overrides. When this is set, it will override the default settings and trigger the guardrail if the response is considered unsafe.
- Version: v1 (same fields in v1beta)

### `GuardrailModelSafetySafetySetting`

- Safety setting.
- Version: v1 (same fields in v1beta)

### `GuardrailSupervisor`

- Guardrail that runs supervisor intervention.
- Version: v1 (same fields in v1beta)

### `Image`

- Represents an image input or output in the conversation.
- Version: v1 (same fields in v1beta)

### `ImportAppRequest`

- Request message for AgentService.ImportApp.
- Version: v1 (same fields in v1beta)

### `ImportAppRequestImportOptions`

- Configuration options for the app import process. These options control how the import behaves, particularly when conflicts arise with existing app data.
- Version: v1 (same fields in v1beta)

### `ImportAppResponse`

- Response message for AgentService.ImportApp.
- Version: v1 (same fields in v1beta)

### `ImportEvaluationsOperationMetadata`

- Represents the metadata of the long-running operation for EvaluationService.ImportEvaluations.
- Version: v1beta

### `ImportEvaluationsRequest`

- Request message for EvaluationService.ImportEvaluations.
- Version: v1beta

### `ImportEvaluationsRequestConversationList`

- A list of conversation resource names.
- Version: v1beta

### `ImportEvaluationsRequestImportOptions`

- Configuration options for the evaluation import process. These options control how the import behaves, particularly when conflicts arise with existing evaluations data.
- Version: v1beta

### `ImportEvaluationsResponse`

- Response message for EvaluationService.ImportEvaluations.
- Version: v1beta

### `InputAudioConfig`

- InputAudioConfig configures how the CES agent should interpret the incoming audio data.
- Version: v1 (same fields in v1beta)

### `InstagramCredentials`

- Ephemeral Meta credentials for Instagram native integration.
- Version: v1 (same fields in v1beta)

### `LanguageSettings`

- Language settings of the app.
- Version: v1 (same fields in v1beta)

### `LatencyReport`

- Latency report for the evaluation run.
- Version: v1beta

### `LatencyReportCallbackLatency`

- Latency metrics for a single callback.
- Version: v1beta

### `LatencyReportGuardrailLatency`

- Latency metrics for a single guardrail.
- Version: v1beta

### `LatencyReportLatencyMetrics`

- Latency metrics for a component.
- Version: v1beta

### `LatencyReportLlmCallLatency`

- Latency metrics for a single LLM call.
- Version: v1beta

### `LatencyReportToolLatency`

- Latency metrics for a single tool.
- Version: v1beta

### `LfA2aV1APIKeySecurityScheme`

- Defines a security scheme using an API key.
- Version: v1 (same fields in v1beta)

### `LfA2aV1AgentCapabilities`

- Defines optional capabilities supported by an agent.
- Version: v1 (same fields in v1beta)

### `LfA2aV1AgentCard`

- A self-describing manifest for an agent. It provides essential metadata including the agent's identity, capabilities, skills, supported communication methods, and security requirements. Next ID: 20
- Version: v1 (same fields in v1beta)

### `LfA2aV1AgentCardSignature`

- AgentCardSignature represents a JWS signature of an AgentCard. This follows the JSON format of an RFC 7515 JSON Web Signature (JWS).
- Version: v1 (same fields in v1beta)

### `LfA2aV1AgentExtension`

- A declaration of a protocol extension supported by an Agent.
- Version: v1 (same fields in v1beta)

### `LfA2aV1AgentInterface`

- Declares a combination of a target URL, transport and protocol version for interacting with the agent. This allows agents to expose the same functionality over multiple protocol binding mechanisms.
- Version: v1 (same fields in v1beta)

### `LfA2aV1AgentProvider`

- Represents the service provider of an agent.
- Version: v1 (same fields in v1beta)

### `LfA2aV1AgentSkill`

- Represents a distinct capability or function that an agent can perform.
- Version: v1 (same fields in v1beta)

### `LfA2aV1Artifact`

- Artifacts represent task outputs.
- Version: v1 (same fields in v1beta)

### `LfA2aV1AuthenticationInfo`

- Defines authentication details, used for push notifications.
- Version: v1 (same fields in v1beta)

### `LfA2aV1AuthorizationCodeOAuthFlow`

- Defines configuration details for the OAuth 2.0 Authorization Code flow.
- Version: v1 (same fields in v1beta)

### `LfA2aV1ClientCredentialsOAuthFlow`

- Defines configuration details for the OAuth 2.0 Client Credentials flow.
- Version: v1 (same fields in v1beta)

### `LfA2aV1DeviceCodeOAuthFlow`

- Defines configuration details for the OAuth 2.0 Device Code flow (RFC 8628). This flow is designed for input-constrained devices such as IoT devices, and CLI tools where the user authenticates on a separate device.
- Version: v1 (same fields in v1beta)

### `LfA2aV1HTTPAuthSecurityScheme`

- Defines a security scheme using HTTP authentication.
- Version: v1 (same fields in v1beta)

### `LfA2aV1ImplicitOAuthFlow`

- Deprecated: Use Authorization Code + PKCE instead.
- Version: v1 (same fields in v1beta)

### `LfA2aV1Message`

- `Message` is one unit of communication between client and server. It can be associated with a context and/or a task. For server messages, `context_id` must be provided, and `task_id` only if a task was created. For client messages, both fields are optional, with the caveat that if both are provided, they have to match (the `context_id` has to be the one that is set on the task). If only `task_id` is provided, the server will infer `context_id` from it.
- Version: v1 (same fields in v1beta)

### `LfA2aV1MutualTlsSecurityScheme`

- Defines a security scheme using mTLS authentication.
- Version: v1 (same fields in v1beta)

### `LfA2aV1OAuth2SecurityScheme`

- Defines a security scheme using OAuth 2.0.
- Version: v1 (same fields in v1beta)

### `LfA2aV1OAuthFlows`

- Defines the configuration for the supported OAuth 2.0 flows.
- Version: v1 (same fields in v1beta)

### `LfA2aV1OpenIdConnectSecurityScheme`

- Defines a security scheme using OpenID Connect.
- Version: v1 (same fields in v1beta)

### `LfA2aV1Part`

- `Part` represents a container for a section of communication content. Parts can be purely textual, some sort of file (image, video, etc) or a structured data blob (i.e. JSON).
- Version: v1 (same fields in v1beta)

### `LfA2aV1PasswordOAuthFlow`

- Deprecated: Use Authorization Code + PKCE or Device Code.
- Version: v1 (same fields in v1beta)

### `LfA2aV1SecurityRequirement`

- Defines the security requirements for an agent.
- Version: v1 (same fields in v1beta)

### `LfA2aV1SecurityScheme`

- Defines a security scheme that can be used to secure an agent's endpoints. This is a discriminated union type based on the OpenAPI 3.2 Security Scheme Object. See: https://spec.openapis.org/oas/v3.2.0.html#security-scheme-object
- Version: v1 (same fields in v1beta)

### `LfA2aV1SendMessageConfiguration`

- Configuration of a send message request.
- Version: v1 (same fields in v1beta)

### `LfA2aV1SendMessageRequest`

- Represents a request for the `SendMessage` method.
- Version: v1 (same fields in v1beta)

### `LfA2aV1SendMessageResponse`

- Represents the response for the `SendMessage` method.
- Version: v1 (same fields in v1beta)

### `LfA2aV1StreamResponse`

- A wrapper object used in streaming operations to encapsulate different types of response data.
- Version: v1 (same fields in v1beta)

### `LfA2aV1StringList`

- A list of strings.
- Version: v1 (same fields in v1beta)

### `LfA2aV1Task`

- `Task` is the core unit of action for A2A. It has a current status and when results are created for the task they are stored in the artifact. If there are multiple turns for a task, these are stored in history.
- Version: v1 (same fields in v1beta)

### `LfA2aV1TaskArtifactUpdateEvent`

- A task delta where an artifact has been generated.
- Version: v1 (same fields in v1beta)

### `LfA2aV1TaskPushNotificationConfig`

- A container associating a push notification configuration with a specific task.
- Version: v1 (same fields in v1beta)

### `LfA2aV1TaskStatus`

- A container for the status of a task
- Version: v1 (same fields in v1beta)

### `LfA2aV1TaskStatusUpdateEvent`

- An event sent by the agent to notify the client of a change in a task's status.
- Version: v1 (same fields in v1beta)

### `ListAgentsResponse`

- Response message for AgentService.ListAgents.
- Version: v1 (same fields in v1beta)

### `ListAppVersionsResponse`

- Response message for AgentService.ListAppVersions.
- Version: v1 (same fields in v1beta)

### `ListAppsResponse`

- Response message for AgentService.ListApps.
- Version: v1 (same fields in v1beta)

### `ListAssistantSessionsResponse`

- Response message for AssistantService.ListAssistantSessions.
- Version: v1beta

### `ListChangelogsResponse`

- Response message for AgentService.ListChangelogs.
- Version: v1 (same fields in v1beta)

### `ListConversationsResponse`

- Response message for AgentService.ListConversations.
- Version: v1 (same fields in v1beta)

### `ListDeploymentsResponse`

- Response message for AgentService.ListDeployments.
- Version: v1 (same fields in v1beta)

### `ListEvaluationDatasetsResponse`

- Response message for EvaluationService.ListEvaluationDatasets.
- Version: v1beta

### Shape of `EvaluationResultGoldenExpectationOutcome`

Generated from the Discovery schema (not in the official docs); values show each field type; it lists every field, including mutually exclusive ones (proto `oneof`; set at most one of each set, see the table):

```json
{
  "expectation": "EvaluationGoldenExpectation",
  "observedAgentResponse": "Message",
  "observedAgentTransfer": "AgentTransfer",
  "observedPayload": "map<string, any>",
  "observedToolCall": "ToolCall",
  "observedToolResponse": "ToolResponse",
  "outcome": "string enum",
  "semanticSimilarityResult": "EvaluationResultSemanticSimilarityResult",
  "toolInvocationResult": "EvaluationResultGoldenExpectationOutcomeToolInvocationResult"
}
```

### Example `EvaluationResultGoldenExpectationOutcome` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`semanticSimilarityResult`; see the table and Notes). Of each set of mutually exclusive fields (proto `oneof`), only the first is shown (`observedToolResponse`, `observedAgentResponse`, `observedAgentTransfer`, `observedPayload` are left out; see the table and Notes).

```json
{
  "expectation": {},
  "observedToolCall": {},
  "outcome": "PASS",
  "toolInvocationResult": {}
}
```

## Options / Props

### `EvaluationResultGoldenExpectationOutcome` fields

| Field | Type | Description |
|---|---|---|
| `expectation` | EvaluationGoldenExpectation | Output only. The expectation that was evaluated. |
| `observedAgentResponse` | Message | Output only. The result of the agent response expectation. Mutually exclusive with `observedToolCall`, `observedToolResponse`, `observedAgentTransfer`, `observedPayload` (proto `oneof result`; a response contains at most one; see Notes). |
| `observedAgentTransfer` | AgentTransfer | Output only. The result of the agent transfer expectation. Mutually exclusive with `observedToolCall`, `observedToolResponse`, `observedAgentResponse`, `observedPayload` (proto `oneof result`; a response contains at most one; see Notes). |
| `observedPayload` | `map<string, any>` | Output only. An observed custom payload. There are no expectations for custom payloads. This is only used for metrics calculation. The outcome is always SKIPPED. Mutually exclusive with `observedToolCall`, `observedToolResponse`, `observedAgentResponse`, `observedAgentTransfer` (proto `oneof result`; a response contains at most one; see Notes). |
| `observedToolCall` | ToolCall | Output only. The result of the tool call expectation. Mutually exclusive with `observedToolResponse`, `observedAgentResponse`, `observedAgentTransfer`, `observedPayload` (proto `oneof result`; a response contains at most one; see Notes). |
| `observedToolResponse` | ToolResponse | Output only. The result of the tool response expectation. Mutually exclusive with `observedToolCall`, `observedAgentResponse`, `observedAgentTransfer`, `observedPayload` (proto `oneof result`; a response contains at most one; see Notes). |
| `outcome` | string enum | Output only. The outcome of the expectation. Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |
| `semanticSimilarityResult` | EvaluationResultSemanticSimilarityResult | Output only. The result of the semantic similarity check. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `toolInvocationResult` | EvaluationResultGoldenExpectationOutcomeToolInvocationResult | Output only. The result of the tool invocation check. |

### `EvaluationResultGoldenExpectationOutcomeToolInvocationResult` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | string | Output only. A free text explanation for the tool invocation result. |
| `outcome` | string enum | Output only. The outcome of the tool invocation check. This is determined by comparing the parameter_correctness_score to the threshold. If the score is equal to or above the threshold, the outcome will be PASS. Otherwise, the outcome will be FAIL. Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |
| `parameterCorrectnessScore` | number (float) | Output only. The tool invocation parameter correctness score. This indicates the percent of parameters from the expected tool call that were also present in the actual tool call. |

### `EvaluationResultGoldenResult` fields

| Field | Type | Description |
|---|---|---|
| `evaluationExpectationResults` | `array<EvaluationResultEvaluationExpectationResult>` | Output only. The results of the evaluation expectations. |
| `turnReplayResults` | `array<EvaluationResultGoldenResultTurnReplayResult>` | Output only. The result of running each turn of the golden conversation. |

### `EvaluationResultGoldenResultTurnReplayResult` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | string | Output only. The conversation that was generated for this turn. |
| `errorInfo` | EvaluationErrorInfo | Output only. Information about the error that occurred during this turn. |
| `expectationOutcome` | `array<EvaluationResultGoldenExpectationOutcome>` | Output only. The outcome of each expectation. |
| `hallucinationResult` | EvaluationResultHallucinationResult | Output only. The result of the hallucination check. |
| `overallToolInvocationResult` | EvaluationResultOverallToolInvocationResult | Output only. The result of the overall tool invocation check. |
| `semanticSimilarityResult` | EvaluationResultSemanticSimilarityResult | Output only. The result of the semantic similarity check. |
| `spanLatencies` | `array<EvaluationResultSpanLatency>` | Output only. The latency of spans in the turn. |
| `toolCallLatencies` | `array<EvaluationResultToolCallLatency>` | Output only. The latency of each tool call in the turn. |
| `toolInvocationScore` | number (float) | Output only. Deprecated. Use OverallToolInvocationResult instead. |
| `toolOrderedInvocationScore` | number (float) | Output only. The overall tool ordered invocation score for this turn. This indicates the overall percent of tools from the expected turn that were actually invoked in the expected order. |
| `turnLatency` | string (google-duration) | Output only. Duration of the turn. |

### `EvaluationResultHallucinationResult` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | string | Output only. The explanation for the hallucination score. |
| `label` | string | Output only. The label associated with each score. Score 1: Justified Score 0: Not Justified Score -1: No Claim To Assess |
| `score` | integer (int32) | Output only. The hallucination score. Can be -1, 0, 1. |

### `EvaluationResultOverallToolInvocationResult` fields

| Field | Type | Description |
|---|---|---|
| `outcome` | string enum | Output only. The outcome of the tool invocation check. This is determined by comparing the tool_invocation_score to the overall_tool_invocation_correctness_threshold. If the score is equal to or above the threshold, the outcome will be PASS. Otherwise, the outcome will be FAIL. Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |
| `toolInvocationScore` | number (float) | The overall tool invocation score for this turn. This indicates the overall percent of tools from the expected turn that were actually invoked. |

### `EvaluationResultScenarioExpectationOutcome` fields

| Field | Type | Description |
|---|---|---|
| `expectation` | EvaluationScenarioExpectation | Output only. The expectation that was evaluated. |
| `observedAgentResponse` | Message | Output only. The observed agent response. Mutually exclusive with `observedToolCall` (proto `oneof result`; a response contains at most one; see Notes). |
| `observedToolCall` | EvaluationResultScenarioExpectationOutcomeObservedToolCall | Output only. The observed tool call. Mutually exclusive with `observedAgentResponse` (proto `oneof result`; a response contains at most one; see Notes). |
| `outcome` | string enum | Output only. The outcome of the ScenarioExpectation. Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |

### `EvaluationResultScenarioExpectationOutcomeObservedToolCall` fields

| Field | Type | Description |
|---|---|---|
| `toolCall` | ToolCall | Output only. The observed tool call. |
| `toolResponse` | ToolResponse | Output only. The observed tool response. |

### `EvaluationResultScenarioResult` fields

| Field | Type | Description |
|---|---|---|
| `allExpectationsSatisfied` | boolean | Output only. Whether all expectations were satisfied for this turn. |
| `conversation` | string | Output only. The conversation that was generated in the scenario. |
| `evaluationExpectationResults` | `array<EvaluationResultEvaluationExpectationResult>` | Output only. The results of the evaluation expectations. |
| `expectationOutcomes` | `array<EvaluationResultScenarioExpectationOutcome>` | Output only. The outcome of each expectation. |
| `hallucinationResult` | `array<EvaluationResultHallucinationResult>` | Output only. The result of the hallucination check. There will be one hallucination result for each turn in the conversation. |
| `milestoneResults` | `array<EvaluationResultScenarioResultMilestoneResult>` | Output only. The results of each milestone in the scenario. |
| `rubricOutcomes` | `array<EvaluationResultScenarioRubricOutcome>` | Output only. The outcome of the rubric. |
| `spanLatencies` | `array<EvaluationResultSpanLatency>` | Output only. The latency of spans in the conversation. |
| `task` | string | Output only. The task that was used when running the scenario for this result. |
| `taskCompleted` | boolean | Output only. Whether the task was completed for this turn. This is a composite of all expectations satisfied, no hallucinations, and user goal satisfaction. |
| `taskCompletionResult` | EvaluationResultTaskCompletionResult | Output only. The result of the task completion check. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `toolCallLatencies` | `array<EvaluationResultToolCallLatency>` | Output only. The latency of each tool call execution in the conversation. |
| `userFacts` | `array<EvaluationScenarioUserFact>` | Output only. The user facts that were used by the scenario for this result. |
| `userGoalSatisfactionResult` | EvaluationResultUserGoalSatisfactionResult | Output only. The result of the user goal satisfaction check. |

### `EvaluationResultScenarioResultMilestoneResult` fields

| Field | Type | Description |
|---|---|---|
| `justification` | string | Output only. The justification for the current status. |
| `milestone` | EvaluationScenarioMilestone | Output only. The milestone being tracked. |
| `status` | string enum | Output only. The current status of the milestone. Values: `MILESTONE_STATUS_UNSPECIFIED`, `NOT_STARTED`, `IN_PROGRESS`, `COMPLETED`. |

### `EvaluationResultScenarioRubricOutcome` fields

| Field | Type | Description |
|---|---|---|
| `rubric` | string | Output only. The rubric that was used to evaluate the conversation. |
| `score` | number (float) | Output only. The score of the conversation against the rubric. |
| `scoreExplanation` | string | Output only. The rater's response to the rubric. |

### `EvaluationResultSemanticSimilarityResult` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | string | Output only. The explanation for the semantic similarity score. |
| `label` | string | Output only. The label associated with each score. Score 4: Fully Consistent Score 3: Mostly Consistent Score 2: Partially Consistent (Minor Omissions) Score 1: Largely Inconsistent (Major Omissions) Score 0: Completely Inconsistent / Contradictory |
| `outcome` | string enum | Output only. The outcome of the semantic similarity check. This is determined by comparing the score to the semantic_similarity_success_threshold. If the score is equal to or above the threshold, the outcome will be PASS. Otherwise, the outcome will be FAIL. Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |
| `score` | integer (int32) | Output only. The semantic similarity score. Can be 0, 1, 2, 3, or 4. |

### `EvaluationResultSpanLatency` fields

| Field | Type | Description |
|---|---|---|
| `callback` | string | Output only. The name of the user callback span. Mutually exclusive with `resource`, `toolset`, `model` (proto `oneof identifier`; a response contains at most one; see Notes). |
| `displayName` | string | Output only. The display name of the span. Applicable to tool and guardrail spans. |
| `endTime` | string (google-datetime) | Output only. The end time of span. |
| `executionLatency` | string (google-duration) | Output only. The latency of span. |
| `model` | string | Output only. The name of the LLM span. Mutually exclusive with `resource`, `toolset`, `callback` (proto `oneof identifier`; a response contains at most one; see Notes). |
| `resource` | string | Output only. The resource name of the guardrail or tool spans. Mutually exclusive with `toolset`, `model`, `callback` (proto `oneof identifier`; a response contains at most one; see Notes). |
| `startTime` | string (google-datetime) | Output only. The start time of span. |
| `toolset` | ToolsetTool | Output only. The toolset tool identifier. Mutually exclusive with `resource`, `model`, `callback` (proto `oneof identifier`; a response contains at most one; see Notes). |
| `type` | string enum | Output only. The type of span. Values: `TYPE_UNSPECIFIED`, `TOOL`, `USER_CALLBACK`, `GUARDRAIL`, `LLM`. |

### `EvaluationResultTaskCompletionResult` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | string | Output only. The explanation for the task completion score. |
| `label` | string | Output only. The label associated with each score. Score 1: Task Completed Score 0: Task Not Completed Score -1: User Goal Undefined |
| `score` | integer (int32) | Output only. The task completion score. Can be -1, 0, 1 |

### `EvaluationResultToolCallLatency` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. The display name of the tool. |
| `endTime` | string (google-datetime) | Output only. The end time of the tool call execution. |
| `executionLatency` | string (google-duration) | Output only. The latency of the tool call execution. |
| `startTime` | string (google-datetime) | Output only. The start time of the tool call execution. |
| `tool` | string | Output only. The name of the tool that got executed. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}`. |

### `EvaluationResultUserGoalSatisfactionResult` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | string | Output only. The explanation for the user task satisfaction score. |
| `label` | string | Output only. The label associated with each score. Score 2: Graceful Handoff Score 1: User Task Satisfied Score 0: User Task Not Satisfied Score -1: User Task Unspecified |
| `score` | integer (int32) | Output only. The user task satisfaction score. Can be -1, 0, 1, 2. |

### `EvaluationRun` fields

| Field | Type | Description |
|---|---|---|
| `appVersion` | string | Output only. The app version to evaluate. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` |
| `appVersionDisplayName` | string | Output only. The display name of the `app_version` that the evaluation ran against. |
| `changelog` | string | Output only. The changelog of the app version that the evaluation ran against. This is populated if user runs evaluation on latest/draft. |
| `changelogCreateTime` | string (google-datetime) | Output only. The create time of the changelog of the app version that the evaluation ran against. This is populated if user runs evaluation on latest/draft. |
| `config` | EvaluationConfig | Output only. The configuration used in the run. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the evaluation run was created. |
| `displayName` | string | Optional. User-defined display name of the evaluation run. default: `<evaluation-dataset-display-name> run - <timestamp>`. |
| `error` | Status | Output only. Deprecated: Use error_info instead. Errors encountered during execution. REST JSON field name of the replacement (a separate field with its own type; see its row): `errorInfo` (`error_info` in the description). |
| `errorInfo` | EvaluationErrorInfo | Output only. Error information for the evaluation run. |
| `evaluationDataset` | string | Output only. The evaluation dataset that this run is associated with. This field is mutually exclusive with `evaluations`. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationDatasets/{evaluationDataset}` |
| `evaluationResults` | `array<string>` | Output only. The evaluation results that are part of this run. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}/results/{result}` |
| `evaluationRunSummaries` | `map<string, EvaluationRunEvaluationRunSummary>` | Output only. Map of evaluation name to EvaluationRunSummary. |
| `evaluationType` | string enum | Output only. The type of the evaluations in this run. Values: `EVALUATION_TYPE_UNSPECIFIED`, `GOLDEN`, `SCENARIO`, `MIXED`. |
| `evaluations` | `array<string>` | Output only. The evaluations that are part of this run. The list may contain evaluations of either type. This field is mutually exclusive with `evaluation_dataset`. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}` |
| `goldenRunMethod` | string enum | Output only. The method used to run the evaluation. Values: `GOLDEN_RUN_METHOD_UNSPECIFIED`, `STABLE`, `NAIVE`. |
| `initiatedBy` | string | Output only. The user who initiated the evaluation run. |
| `latencyReport` | LatencyReport | Output only. Latency report for the evaluation run. |
| `name` | string | Identifier. The unique identifier of the evaluation run. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationRuns/{evaluationRun}` |
| `operation` | string | Output only. The operation that created this evaluation run. Format: `projects/{project}/locations/{location}/operations/{operation}` |
| `optimizationConfig` | OptimizationConfig | Optional. Configuration for running the optimization step after the evaluation run. If not set, the optimization step will not be run. |
| `personaRunConfigs` | `array<PersonaRunConfig>` | Output only. The configuration to use for the run per persona. |
| `progress` | EvaluationRunProgress | Output only. The progress of the evaluation run. |
| `runCount` | integer (int32) | Output only. The number of times the evaluations inside the run were run. |
| `scheduledEvaluationRun` | string | Output only. The scheduled evaluation run resource name that created this evaluation run. This field is only set if the evaluation run was created by a scheduled evaluation run. Format: `projects/{project}/locations/{location}/apps/{app}/scheduledEvaluationRuns/{scheduled_evaluation_run}` |
| `state` | string enum | Output only. The state of the evaluation run. Values: `EVALUATION_RUN_STATE_UNSPECIFIED`, `QUEUED`, `RUNNING`, `COMPLETED`, `ERROR`, `CANCELLED`. |

### `EvaluationRunCachingSettings` fields

| Field | Type | Description |
|---|---|---|
| `runCachingMode` | string enum | Optional. The caching mode to use for the evaluation run. If not set, default to FORCE_RUN. Values: `EVALUATION_RUN_CACHING_MODE_UNSPECIFIED`, `FORCE_RUN`, `SKIP_IF_UNCHANGED`. |

### `EvaluationRunEvaluationRunSummary` fields

| Field | Type | Description |
|---|---|---|
| `errorCount` | integer (int32) | Output only. Number of error results for the associated Evaluation in this run. |
| `failedCount` | integer (int32) | Output only. Number of failed results for the associated Evaluation in this run. |
| `passedCount` | integer (int32) | Output only. Number of passed results for the associated Evaluation in this run. |

### `EvaluationRunProgress` fields

| Field | Type | Description |
|---|---|---|
| `cancelledCount` | integer (int32) | Output only. Number of evaluation results that were cancelled. (EvaluationResult.execution_state is CANCELLED). |
| `completedCount` | integer (int32) | Output only. Number of evaluation results that finished successfully. (EvaluationResult.execution_state is COMPLETED). |
| `errorCount` | integer (int32) | Output only. Number of evaluation results that failed to execute. (EvaluationResult.execution_state is ERROR). |
| `failedCount` | integer (int32) | Output only. Number of completed evaluation results with an outcome of FAIL. (EvaluationResult.execution_state is COMPLETED and EvaluationResult.evaluation_status is FAIL). |
| `passedCount` | integer (int32) | Output only. Number of completed evaluation results with an outcome of PASS. (EvaluationResult.execution_state is COMPLETED and EvaluationResult.evaluation_status is PASS). |
| `totalCount` | integer (int32) | Output only. Total number of evaluation results in this run. |

### `EvaluationScenario` fields

| Field | Type | Description |
|---|---|---|
| `evaluationExpectations` | `array<string>` | Optional. The evaluation expectations to evaluate the conversation produced by the simulation against. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationExpectations/{evaluationExpectation}` |
| `maxTurns` | integer (int32) | Optional. The maximum number of turns to simulate. The maximum allowed value is 100. The default value is 100. |
| `milestones` | `array<EvaluationScenarioMilestone>` | Optional. The milestones for this scenario. |
| `rubrics` | `array<string>` | Required. The rubrics to score the scenario against. |
| `scenarioExecutionMode` | string enum | Optional. The execution mode for scenario evaluations. Values: `SCENARIO_EXECUTION_MODE_UNSPECIFIED`, `QUALITY_OPTIMIZED`, `SPEED_OPTIMIZED`. `SCENARIO_EXECUTION_MODE_UNSPECIFIED` defaults to `QUALITY_OPTIMIZED`. |
| `scenarioExpectations` | `array<EvaluationScenarioExpectation>` | Required. The ScenarioExpectations to evaluate the conversation produced by the user simulation. |
| `task` | string | Required. The task to be targeted by the scenario. |
| `taskCompletionBehavior` | string enum | Optional. Deprecated. Use user_goal_behavior instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `userGoalBehavior` (`user_goal_behavior` in the description). Values: `TASK_COMPLETION_BEHAVIOR_UNSPECIFIED`, `TASK_SATISFIED`, `TASK_REJECTED`. `TASK_COMPLETION_BEHAVIOR_UNSPECIFIED` defaults to `TASK_SATISFIED`. |
| `userFacts` | `array<EvaluationScenarioUserFact>` | Optional. The user facts to be used by the scenario. |
| `userGoalBehavior` | string enum | Optional. The expected behavior of the user goal. Values: `USER_GOAL_BEHAVIOR_UNSPECIFIED`, `USER_GOAL_SATISFIED`, `USER_GOAL_REJECTED`, `USER_GOAL_IGNORED`. `USER_GOAL_BEHAVIOR_UNSPECIFIED` defaults to `USER_GOAL_SATISFIED`. |
| `variableOverrides` | `map<string, any>` | Optional. Variables / Session Parameters as context for the session, keyed by variable names. Members of this struct will override any default values set by the system. Note, these are different from user facts, which are facts known to the user. Variables are parameters known to the agent: i.e. MDN (phone number) passed by the telephony system. |

### `EvaluationScenarioExpectation` fields

| Field | Type | Description |
|---|---|---|
| `agentResponse` | Message | Optional. The agent response to be evaluated. Mutually exclusive with `toolExpectation` (proto `oneof expectation`; set at most one; see Notes). |
| `toolExpectation` | EvaluationScenarioExpectationToolExpectation | Optional. The tool call and response pair to be evaluated. Mutually exclusive with `agentResponse` (proto `oneof expectation`; set at most one; see Notes). |

### `EvaluationScenarioExpectationToolExpectation` fields

| Field | Type | Description |
|---|---|---|
| `expectedToolCall` | ToolCall | Required. The expected tool call, with the parameters of interest specified. Any parameters not specified will be hallucinated by the LLM. |
| `mockToolResponse` | ToolResponse | Required. The tool response to mock, with the parameters of interest specified. Any parameters not specified will be hallucinated by the LLM. |

### `EvaluationScenarioMilestone` fields

| Field | Type | Description |
|---|---|---|
| `event` | Event | Optional. An event input to send instead of dynamic generation. |
| `goal` | string | Required. The goal of the milestone. |
| `maxTurnCount` | integer (int32) | Optional. The maximum number of turns for this milestone. |
| `protocol` | string | Optional. The guidelines the agent should follow during the conversation. |
| `staticUtterance` | string | Optional. A static utterance that the simulator will send exactly, instead of dynamically generating user input. |
| `successCriteria` | string | Optional. The success criteria of the milestone. |

### `EvaluationScenarioUserFact` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the user fact. |
| `value` | string | Required. The value of the user fact. |

### `EvaluationSettings` fields

| Field | Type | Description |
|---|---|---|
| `evaluationRunCachingSettings` | EvaluationRunCachingSettings | Optional. The caching settings to use for the evaluation run. |
| `goldenEvaluationToolCallBehaviour` | string enum | Optional. Configures the default tool call behaviour for golden evaluations. Values: `EVALUATION_TOOL_CALL_BEHAVIOUR_UNSPECIFIED`, `REAL`, `FAKE`. |
| `goldenRunMethod` | string enum | Optional. The default method used to run golden evaluations. This will be used if no golden_run_method is specified in the RunEvaluationRequest. Values: `GOLDEN_RUN_METHOD_UNSPECIFIED`, `STABLE`, `NAIVE`. |
| `metricsConfig` | EvaluationMetricsConfig | Optional. Configures the default metrics for evaluations. |
| `scenarioConversationInitiator` | string enum | Optional. Who starts the conversation in a scenario evaluation. Values: `SCENARIO_CONVERSATION_INITIATOR_UNSPECIFIED`, `USER`, `AGENT`. `SCENARIO_CONVERSATION_INITIATOR_UNSPECIFIED` defaults to `USER`. |
| `scenarioEvaluationToolCallBehaviour` | string enum | Optional. Configures the default tool call behaviour for scenario evaluations. Values: `EVALUATION_TOOL_CALL_BEHAVIOUR_UNSPECIFIED`, `REAL`, `FAKE`. |
| `scenarioExecutionMode` | string enum | Optional. The execution mode for scenario evaluations. If not provided, will default to QUALITY_OPTIMIZED. Values: `SCENARIO_EXECUTION_MODE_UNSPECIFIED`, `QUALITY_OPTIMIZED`, `SPEED_OPTIMIZED`. `SCENARIO_EXECUTION_MODE_UNSPECIFIED` defaults to `QUALITY_OPTIMIZED`. |

### `EvaluationStep` fields

| Field | Type | Description |
|---|---|---|
| `agentTransfer` | AgentTransfer | Optional. Transfer the conversation to a different agent. Mutually exclusive with `userInput`, `expectation` (proto `oneof step`; set at most one; see Notes). |
| `expectation` | EvaluationGoldenExpectation | Optional. Executes an expectation on the current turn. Mutually exclusive with `userInput`, `agentTransfer` (proto `oneof step`; set at most one; see Notes). |
| `userInput` | SessionInput | Optional. User input for the conversation. Mutually exclusive with `agentTransfer`, `expectation` (proto `oneof step`; set at most one; see Notes). |

### `Event` fields

| Field | Type | Description |
|---|---|---|
| `event` | string | Required. The name of the event. |
| `variables` | `map<string, any>` | Optional. Additional variables associated with the event. |

### `Example` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the example was created. |
| `description` | string | Optional. Human-readable description of the example. |
| `displayName` | string | Required. Display name of the example. |
| `entryAgent` | string | Optional. The agent that initially handles the conversation. If not specified, the example represents a conversation that is handled by the root agent. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `etag` | string | Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `invalid` | boolean | Output only. The example may become invalid if referencing resources are deleted. Invalid examples will not be used as few-shot examples. |
| `messages` | `array<Message>` | Optional. The collection of messages that make up the conversation. |
| `name` | string | Identifier. The unique identifier of the example. Format: `projects/{project}/locations/{location}/apps/{app}/examples/{example}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the example was last updated. |

### `ExecuteToolRequest` fields

| Field | Type | Description |
|---|---|---|
| `args` | `map<string, any>` | Optional. The input parameters and values for the tool in JSON object format. |
| `context` | `map<string, any>` | Optional. The ToolCallContext (see https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/tool/python#environment for details) to be passed to the Python tool. Mutually exclusive with `variables` (proto `oneof tool_execution_context`; set at most one; see Notes). |
| `mockConfig` | MockConfig | Optional. Mock configuration for the tool execution. If this field is set, tools that call other tools will be mocked based on the provided patterns and responses. |
| `tool` | string | Optional. The name of the tool to execute. Format: projects/{project}/locations/{location}/apps/{app}/tools/{tool} Mutually exclusive with `toolsetTool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `toolsetTool` | ToolsetTool | Optional. The toolset tool to execute. Only one tool should match the predicate from the toolset. Otherwise, an error will be returned. Mutually exclusive with `tool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `variables` | `map<string, any>` | Optional. The variables that are available for the tool execution. Mutually exclusive with `context` (proto `oneof tool_execution_context`; set at most one; see Notes). |

### `ExecuteToolResponse` fields

| Field | Type | Description |
|---|---|---|
| `citations` | Citations | Citations that provide the source information for the tool's execution. |
| `googleSearchSuggestions` | GoogleSearchSuggestions | The suggestions returned from Google Search as a result of invoking the Google Search Tool during the tool execution. |
| `response` | `map<string, any>` | The tool execution result in JSON object format. Use "output" key to specify tool response and "error" key to specify error details (if any). If "output" and "error" keys are not specified, then whole "response" is treated as tool execution result. |
| `tool` | string | The name of the tool that got executed. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` Mutually exclusive with `toolsetTool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `toolsetTool` | ToolsetTool | The toolset tool that got executed. Mutually exclusive with `tool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `variables` | `map<string, any>` | The variable values at the end of the tool execution. |

### `ExperimentConfig` fields

| Field | Type | Description |
|---|---|---|
| `versionRelease` | ExperimentConfigVersionRelease | Optional. Version release for the experiment. |

### `ExperimentConfigVersionRelease` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Optional. State of the version release. Values: `STATE_UNSPECIFIED`, `PENDING` (deprecated, see Notes), `RUNNING`, `DONE` (deprecated, see Notes), `EXPIRED` (deprecated, see Notes). |
| `trafficAllocations` | `array<ExperimentConfigVersionReleaseTrafficAllocation>` | Optional. Traffic allocations for the version release. When non-empty, the `traffic_percentage` values across all allocations must sum to `100`, representing the split of remaining non-study traffic. |

### `ExperimentConfigVersionReleaseTrafficAllocation` fields

| Field | Type | Description |
|---|---|---|
| `appVersion` | string | Optional. App version of the traffic allocation. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` |
| `id` | string | Optional. Id of the traffic allocation. Free format string, up to 128 characters. |
| `trafficPercentage` | integer (int32) | Optional. Traffic percentage of the traffic allocation, relative to the remaining non-study traffic. Must be between `0` and `100`. |

### `ExportAppRequest` fields

| Field | Type | Description |
|---|---|---|
| `appVersion` | string | Optional. The resource name of the app version to export. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}`. |
| `exportFormat` | string enum | Required. The format to export the app in. Values: `EXPORT_FORMAT_UNSPECIFIED`, `JSON`, `YAML`. |
| `gcsUri` | string | Optional. The Google Cloud Storage (https://cloud.google.com/storage/docs/) URI to which to export the app. The format of this URI must be `gs://<bucket-name>/<object-name>`. The exported app archive will be written directly to the specified Cloud Storage object. |

### `ExportAppResponse` fields

| Field | Type | Description |
|---|---|---|
| `appContent` | string (byte) | App folder compressed as a zip file. Mutually exclusive with `appUri` (proto `oneof app`; set at most one; see Notes). |
| `appUri` | string | The Google Cloud Storage (https://cloud.google.com/storage/docs/) URI to which the app was exported. Mutually exclusive with `appContent` (proto `oneof app`; set at most one; see Notes). |

### `ExportEvaluationResultsRequest` fields

| Field | Type | Description |
|---|---|---|
| `exportOptions` | ExportOptions | Optional. The export options for the evaluation results. |
| `names` | `array<string>` | Required. The resource names of the evaluation results to export. |

### `ExportEvaluationResultsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationResultsContent` | string (byte) | The content of the exported Evaluation Results. This will be populated if gcs_uri was not specified in the request. Mutually exclusive with `evaluationResultsUri` (proto `oneof evaluation_results`; set at most one; see Notes). |
| `evaluationResultsUri` | string | The Google Cloud Storage URI folder where the exported Evaluation Results were written. This will be populated if gcs_uri was specified in the request. Mutually exclusive with `evaluationResultsContent` (proto `oneof evaluation_results`; set at most one; see Notes). |

### `ExportEvaluationRunsRequest` fields

| Field | Type | Description |
|---|---|---|
| `exportOptions` | ExportOptions | Optional. The export options for the evaluation runs. |
| `names` | `array<string>` | Required. The resource names of the evaluation runs to export. |

### `ExportEvaluationRunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationRunsContent` | string (byte) | The content of the exported Evaluation Runs. This will be populated if gcs_uri was not specified in the request. Mutually exclusive with `evaluationRunsUri` (proto `oneof evaluation_runs`; set at most one; see Notes). |
| `evaluationRunsUri` | string | The Google Cloud Storage URI folder where the exported Evaluation Runs were written. This will be populated if gcs_uri was specified in the request. Mutually exclusive with `evaluationRunsContent` (proto `oneof evaluation_runs`; set at most one; see Notes). |

### `ExportEvaluationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `exportOptions` | ExportOptions | Optional. The export options for the evaluations. |
| `includeEvaluationResults` | boolean | Optional. Includes evaluation results in the export. At least one of include_evaluation_results or include_evaluations must be set. |
| `includeEvaluations` | boolean | Optional. Includes evaluations in the export. At least one of include_evaluation_results or include_evaluations must be set. |
| `names` | `array<string>` | Required. The resource names of the evaluations to export. |

### `ExportEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationsContent` | string (byte) | The content of the exported Evaluations. This will be populated if gcs_uri was not specified in the request. Mutually exclusive with `evaluationsUri` (proto `oneof evaluations`; set at most one; see Notes). |
| `evaluationsUri` | string | The Google Cloud Storage URI folder where the exported evaluations were written. This will be populated if gcs_uri was specified in the request. Mutually exclusive with `evaluationsContent` (proto `oneof evaluations`; set at most one; see Notes). |
| `failedEvaluations` | `map<string, string>` | Output only. A map of evaluation resource names that could not be exported, to the reason why they failed. |

### `ExportOptions` fields

| Field | Type | Description |
|---|---|---|
| `exportFormat` | string enum | Optional. The format to export the evaluation results in. Defaults to JSON if not specified. Values: `EXPORT_FORMAT_UNSPECIFIED`, `JSON`, `YAML`. |
| `gcsUri` | string | Optional. The Google Cloud Storage URI to write the exported Evaluation Results to. |

### `ExpressionCondition` fields

| Field | Type | Description |
|---|---|---|
| `expression` | string | Required. The string representation of cloud.api.Expression condition. |

### `FileContext` fields

| Field | Type | Description |
|---|---|---|
| `fileBytes` | FileContextFileBytes | Optional. File provided as raw bytes. |

### `FileContextFileBytes` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. Raw bytes of the file. |
| `fileName` | string | Required. The name of the file provided as raw bytes. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `FileSearchTool` fields

| Field | Type | Description |
|---|---|---|
| `corpusType` | string enum | Optional. The type of the corpus. Default is FULLY_MANAGED. Values: `CORPUS_TYPE_UNSPECIFIED`, `USER_OWNED`, `FULLY_MANAGED`. |
| `description` | string | Optional. The tool description. |
| `fileCorpus` | string | Optional. The corpus where files are stored. Format: projects/{project}/locations/{location}/ragCorpora/{rag_corpus} |
| `name` | string | Required. The tool name. |

### `GenerateAppResourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `agent` | Agent | The agent resource to be used by the LLM assistant, can be empty for generating a new agent. Mutually exclusive with `tool`, `toolset`, `appVersionContext` (proto `oneof resource`; set at most one; see Notes). |
| `appGenerationConfig` | GenerateAppResourceRequestAppGenerationConfig | Optional. The configuration to be used to generate the agents and tools. |
| `appVersionContext` | GenerateAppResourceRequestAppVersionContext | The app version context specifying the base snapshot and target agent. Mutually exclusive with `agent`, `tool`, `toolset` (proto `oneof resource`; set at most one; see Notes). |
| `evaluationGenerationConfig` | GenerateAppResourceRequestEvaluationGenerationConfig | Optional. The configuration to be used to generate the evaluations. |
| `evaluationPersonasGenerationConfig` | GenerateAppResourceRequestEvaluationPersonasGenerationConfig | Optional. The configuration to be used to generate the evaluation personas. |
| `hillClimbingFixConfig` | GenerateAppResourceRequestHillClimbingFixConfig | Optional. The configuration to be used for hill climbing fixes. |
| `qualityReportGenerationConfig` | GenerateAppResourceRequestQualityReportGenerationConfig | Optional. The configuration to be used for quality report generation. |
| `refineInstructions` | `array<GenerateAppResourceRequestRefineInstructions>` | Optional. List of refine instructions to be used to refine the resource. |
| `tool` | Tool | The tool resource to be used by the LLM assistant, can be empty for generating a new tool. Mutually exclusive with `agent`, `toolset`, `appVersionContext` (proto `oneof resource`; set at most one; see Notes). |
| `toolGenerationConfig` | GenerateAppResourceRequestToolGenerationConfig | Optional. The configuration to be used to generate the tool. |
| `toolset` | Toolset | The toolset resource to be used by the LLM assistant, can be empty for generating a new toolset. Mutually exclusive with `agent`, `tool`, `appVersionContext` (proto `oneof resource`; set at most one; see Notes). |

### `GenerateAppResourceRequestAppGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. The context which describes the requirements of the agents & tools to be generated. |
| `datasetId` | string | Optional. The insights dataset to be used to fetch conversation data for generating the agents & tools. Format: `projects/{project}/locations/{location}/datasets/{dataset}`. |
| `fileContexts` | `array<FileContext>` | Optional. The files to be used as context. |
| `gcsLocation` | string | Optional. The Cloud Storage location to store the generated question answer data to be used by the Datastore tool. This data is generated only when using conversation data as an input source. The location must be in the same project as the app. Format: `gs://...`. |
| `generateEvaluations` | boolean | Optional. Whether to generate the evaluations for the app. If true, the provided context will be used to generate the evaluations data. |

### `GenerateAppResourceRequestAppVersionContext` fields

| Field | Type | Description |
|---|---|---|
| `agentResourceName` | string | The resource name of the target agent to be used by the LLM assistant. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `appVersion` | string | The resource name of the app version to be used by the LLM assistant. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` |

### `GenerateAppResourceRequestEvaluationGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | Optional. The insights dataset to be used to fetch conversation data for generating the evaluations. Format: `projects/{project}/locations/{location}/datasets/{dataset}`. |

### `GenerateAppResourceRequestHillClimbingFixConfig` fields

| Field | Type | Description |
|---|---|---|
| `qualityReport` | QualityReport | Required. The quality report used to inform the instruction following fix. |

### `GenerateAppResourceRequestQualityReportGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string enum | Optional. The loss attribution algorithm to use. Values: `LOSS_ATTRIBUTION_ALGORITHM_UNSPECIFIED`, `APP_CENTRIC`, `AGENT_CENTRIC`. |
| `evaluationRun` | string | Required. The evaluation run used to inform quality report analysis. |

### `GenerateAppResourceRequestRefineInstructions` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | Required. The last character (inclusive) of the text to refine. |
| `fieldMask` | string (google-fieldmask) | Required. The field of the resource being refined. Only one field is allowed per RefineInstructions. If refining agent instructions, the field mask should be "instructions". |
| `instructions` | string | Required. The instructions to refine the resource. |
| `startIndex` | string (int64) | Required. The first character (inclusive) of the text to refine. |

### `GenerateAppResourceRequestToolGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. The context which describes the tool to be generated. This can be empty if the tool request & response are provided. |
| `fileContexts` | `array<FileContext>` | Optional. The files to be used as context. |
| `openApiToolsetGenerationConfig` | GenerateAppResourceRequestToolGenerationConfigOpenApiToolsetGenerationConfig | Optional. The configuration to be used to generate an Open API schema. |

### `GenerateAppResourceRequestToolGenerationConfigOpenApiToolsetGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `operationGenerationConfigs` | `array<GenerateAppResourceRequestToolGenerationConfigOpenApiToolsetGenerationConfigOperationGenerationConfig>` | Required. The list of operations to be added to the Open API schema. |
| `uri` | string | Required. The base uri of the tool. |

### `GenerateAppResourceRequestToolGenerationConfigOpenApiToolsetGenerationConfigOperationGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `method` | string | Required. The uri of the tool. This should include query and path parameters if any. |
| `path` | string | Required. The path of the tool to be appended to the base uri. This should include query and path parameters if any. |
| `requestJson` | string | Required. A sample request to the tool in JSON format. Skip if the tool does not support request body. |
| `responseJson` | string | Required. A sample response from the tool in JSON format. |

### `GenerateAppResourceResponse` fields

| Field | Type | Description |
|---|---|---|
| `agent` | Agent | Agent generated by the LLM assistant. Mutually exclusive with `toolset`, `appSnapshot`, `tools`, `evaluations`, `appResources`, `qualityReport` (proto `oneof generated_resource`; set at most one; see Notes). |
| `appResources` | GenerateAppResourceResponseAppResources | The app resources generated by the LLM assistant. Mutually exclusive with `agent`, `toolset`, `appSnapshot`, `tools`, `evaluations`, `qualityReport` (proto `oneof generated_resource`; set at most one; see Notes). |
| `appSnapshot` | AppSnapshot | App snapshot generated by the LLM assistant. This snapshot contains the app, agents & tools generated by the LLM assistant. Mutually exclusive with `agent`, `toolset`, `tools`, `evaluations`, `appResources`, `qualityReport` (proto `oneof generated_resource`; set at most one; see Notes). |
| `evaluations` | GenerateAppResourceResponseEvaluations | Evaluations generated by the LLM assistant. Mutually exclusive with `agent`, `toolset`, `appSnapshot`, `tools`, `appResources`, `qualityReport` (proto `oneof generated_resource`; set at most one; see Notes). |
| `generateResultInfo` | GenerateAppResourceResponseGenerateResultInfo | Additional information about the generated result. |
| `qualityReport` | QualityReport | The quality report generated by the LLM assistant. Mutually exclusive with `agent`, `toolset`, `appSnapshot`, `tools`, `evaluations`, `appResources` (proto `oneof generated_resource`; set at most one; see Notes). |
| `tools` | GenerateAppResourceResponseTools | The list of tools generated by the LLM assistant. Mutually exclusive with `agent`, `toolset`, `appSnapshot`, `evaluations`, `appResources`, `qualityReport` (proto `oneof generated_resource`; set at most one; see Notes). |
| `toolset` | Toolset | Toolset generated by the LLM assistant. Supports Open API toolset schema generation. Mutually exclusive with `agent`, `appSnapshot`, `tools`, `evaluations`, `appResources`, `qualityReport` (proto `oneof generated_resource`; set at most one; see Notes). |

### `GenerateAppResourceResponseAppResources` fields

| Field | Type | Description |
|---|---|---|
| `appSnapshot` | AppSnapshot | The app snapshot generated by the LLM assistant. This snapshot contains the app, agents & tools generated by the LLM assistant. |
| `evaluations` | `array<Evaluation>` | The list of evaluations generated by the LLM assistant. |

### `GenerateAppResourceResponseEvaluations` fields

| Field | Type | Description |
|---|---|---|
| `evaluations` | `array<Evaluation>` | The list of generated evaluations. |

### `GenerateAppResourceResponseGenerateResultInfo` fields

| Field | Type | Description |
|---|---|---|
| `explanation` | string | An explanation of the changes in the generated resource. |

### `GenerateAppResourceResponseTools` fields

| Field | Type | Description |
|---|---|---|
| `tools` | `array<Tool>` | The list of tools generated by the LLM assistant. |

### `GenerateChatTokenRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployment` | string | Required. The deployment of the app to use for the session. Format: projects/{project}/locations/{location}/apps/{app}/deployments/{deployment} |
| `liveHandoffEnabled` | boolean | Optional. Indicates if live handoff is enabled for the session. |
| `recaptchaToken` | string | Optional. The reCAPTCHA token generated by the client-side chat widget. |

### `GenerateChatTokenResponse` fields

| Field | Type | Description |
|---|---|---|
| `chatToken` | string | The session scoped token for chat widget to authenticate with Session APIs. |
| `expireTime` | string (google-datetime) | The time at which the chat token expires. |

### `GenerateEvaluationRequest` fields

| Field | Type | Description |
|---|---|---|
| `evaluationType` | string enum | Optional. The type of evaluation to generate. Defaults to GOLDEN if unspecified. Values: `EVALUATION_TYPE_UNSPECIFIED`, `GOLDEN`, `SCENARIO`. `EVALUATION_TYPE_UNSPECIFIED` defaults to `GOLDEN`. |
| `source` | string enum | Optional. Indicate the source of the conversation. If not set, all sources will be searched. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `SOURCE_UNSPECIFIED`, `LIVE`, `SIMULATOR`, `EVAL`, `AGENT_TOOL`. |

### `GenerateOnboardingSuggestionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `maxSuggestions` | integer (int32) | Optional. Maximum number of suggestions to return. Defaults to 4 when unset. |

### `GenerateOnboardingSuggestionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `contextToken` | string | Opaque token capturing the onboarding snapshot used to generate these suggestions. Clients echo it on the first StreamChatAiAssistantRequest so the server can reuse the snapshot. |
| `suggestions` | `array<AssistantSuggestion>` | Personalized suggestions, ranked most relevant first. |
| `userProfile` | string enum | Classification of the requesting user's history. Values: `USER_PROFILE_UNSPECIFIED`, `NEW`, `EXPLORING`, `RETURNING`. |

### `GoogleSearchSuggestions` fields

| Field | Type | Description |
|---|---|---|
| `htmls` | `array<string>` | Compliant HTML and CSS styling for search suggestions. The provided HTML and CSS automatically adapts to your device settings, displaying in either light or dark mode indicated by `@media(prefers-color-scheme)`. |
| `webSearchQueries` | `array<WebSearchQuery>` | List of queries used to perform the google search along with the search result URIs forming the search suggestions. |

### `GoogleSearchTool` fields

| Field | Type | Description |
|---|---|---|
| `contextUrls` | `array<string>` | Optional. Content will be fetched directly from these URLs for context and grounding. Example: "https://example.com/path.html". A maximum of 20 URLs are allowed. |
| `description` | string | Optional. Description of the tool's purpose. |
| `excludeDomains` | `array<string>` | Optional. List of domains to be excluded from the search results. Example: "example.com". A maximum of 2000 domains can be excluded. |
| `name` | string | Required. The name of the tool. |
| `preferredDomains` | `array<string>` | Optional. Specifies domains to restrict search results to. Example: "example.com", "another.site". A maximum of 20 domains can be specified. |
| `promptConfig` | GoogleSearchToolPromptConfig | Optional. Prompt instructions passed to planner on how the search results should be processed for text and voice. |

### `GoogleSearchToolPromptConfig` fields

| Field | Type | Description |
|---|---|---|
| `textPrompt` | string | Optional. Defines the prompt used for the system instructions when interacting with the agent in chat conversations. If not set, default prompt will be used. |
| `voicePrompt` | string | Optional. Defines the prompt used for the system instructions when interacting with the agent in voice conversations. If not set, default prompt will be used. |

### `Guardrail` fields

| Field | Type | Description |
|---|---|---|
| `action` | TriggerAction | Optional. Action to take when the guardrail is triggered. |
| `codeCallback` | GuardrailCodeCallback | Optional. Guardrail that potentially blocks the conversation based on the result of the callback execution. Mutually exclusive with `contentFilter`, `llmPromptSecurity`, `llmPolicy`, `modelSafety` (proto `oneof guardrail_type`; set at most one; see Notes). In `v1beta` also with `supervisor`; not confirmed for `v1`. |
| `contentFilter` | GuardrailContentFilter | Optional. Guardrail that bans certain content from being used in the conversation. Mutually exclusive with `llmPromptSecurity`, `llmPolicy`, `modelSafety`, `codeCallback` (proto `oneof guardrail_type`; set at most one; see Notes). In `v1beta` also with `supervisor`; not confirmed for `v1`. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the guardrail was created. |
| `description` | string | Optional. Description of the guardrail. |
| `displayName` | string | Required. Display name of the guardrail. |
| `enabled` | boolean | Optional. Whether the guardrail is enabled. |
| `etag` | string | Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `llmPolicy` | GuardrailLlmPolicy | Optional. Guardrail that blocks the conversation if the LLM response is considered violating the policy based on the LLM classification. Mutually exclusive with `contentFilter`, `llmPromptSecurity`, `modelSafety`, `codeCallback` (proto `oneof guardrail_type`; set at most one; see Notes). In `v1beta` also with `supervisor`; not confirmed for `v1`. |
| `llmPromptSecurity` | GuardrailLlmPromptSecurity | Optional. Guardrail that blocks the conversation if the prompt is considered unsafe based on the LLM classification. Mutually exclusive with `contentFilter`, `llmPolicy`, `modelSafety`, `codeCallback` (proto `oneof guardrail_type`; set at most one; see Notes). In `v1beta` also with `supervisor`; not confirmed for `v1`. |
| `modelSafety` | GuardrailModelSafety | Optional. Guardrail that blocks the conversation if the LLM response is considered unsafe based on the model safety settings. Mutually exclusive with `contentFilter`, `llmPromptSecurity`, `llmPolicy`, `codeCallback` (proto `oneof guardrail_type`; set at most one; see Notes). In `v1beta` also with `supervisor`; not confirmed for `v1`. |
| `name` | string | Identifier. The unique identifier of the guardrail. Format: `projects/{project}/locations/{location}/apps/{app}/guardrails/{guardrail}` |
| `supervisor` | GuardrailSupervisor | Optional. Guardrail that runs supervisor intervention. In `v1beta`, mutually exclusive with `contentFilter`, `llmPromptSecurity`, `llmPolicy`, `modelSafety`, `codeCallback` (proto `oneof guardrail_type`; set at most one; not confirmed for `v1`; see Notes). |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the guardrail was last updated. |

### `GuardrailCodeCallback` fields

| Field | Type | Description |
|---|---|---|
| `afterAgentCallback` | Callback | Optional. The callback to execute after the agent is called. Each callback function is expected to return a structure (e.g., a dict or object) containing at least: - 'decision': Either 'OK' or 'TRIGGER'. - 'reason': A string explaining the decision. A 'TRIGGER' decision may halt further processing. |
| `afterModelCallback` | Callback | Optional. The callback to execute after the model is called. If there are multiple calls to the model, the callback will be executed multiple times. Each callback function is expected to return a structure (e.g., a dict or object) containing at least: - 'decision': Either 'OK' or 'TRIGGER'. - 'reason': A string explaining the decision. A 'TRIGGER' decision may halt further processing. |
| `beforeAgentCallback` | Callback | Optional. The callback to execute before the agent is called. Each callback function is expected to return a structure (e.g., a dict or object) containing at least: - 'decision': Either 'OK' or 'TRIGGER'. - 'reason': A string explaining the decision. A 'TRIGGER' decision may halt further processing. |
| `beforeModelCallback` | Callback | Optional. The callback to execute before the model is called. If there are multiple calls to the model, the callback will be executed multiple times. Each callback function is expected to return a structure (e.g., a dict or object) containing at least: - 'decision': Either 'OK' or 'TRIGGER'. - 'reason': A string explaining the decision. A 'TRIGGER' decision may halt further processing. |

### `GuardrailContentFilter` fields

| Field | Type | Description |
|---|---|---|
| `bannedContents` | `array<string>` | Optional. List of banned phrases. Applies to both user inputs and agent responses. |
| `bannedContentsInAgentResponse` | `array<string>` | Optional. List of banned phrases. Applies only to agent responses. |
| `bannedContentsInUserInput` | `array<string>` | Optional. List of banned phrases. Applies only to user inputs. |
| `disregardDiacritics` | boolean | Optional. If true, diacritics are ignored during matching. |
| `matchType` | string enum | Required. Match type for the content filter. Values: `MATCH_TYPE_UNSPECIFIED`, `SIMPLE_STRING_MATCH`, `WORD_BOUNDARY_STRING_MATCH`, `REGEXP_MATCH`, `SENSITIVE_WORDS`. |
| `sensitiveWordsExemptions` | `array<string>` | Optional. Entries of the sensitive words list that this guardrail allows. Only valid when match_type is SENSITIVE_WORDS. Each value must equal a list entry (case-insensitive, surrounding whitespace ignored); other values have no effect. Applies to this guardrail only. At most 1000 entries of up to 256 characters each. |

### `GuardrailLlmPolicy` fields

| Field | Type | Description |
|---|---|---|
| `allowShortUtterance` | boolean | Optional. By default, the LLM policy check is bypassed for short utterances. Enabling this setting applies the policy check to all utterances, including those that would normally be skipped. |
| `failOpen` | boolean | Optional. If an error occurs during the policy check, fail open and do not trigger the guardrail. |
| `maxConversationMessages` | integer (int32) | Optional. When checking this policy, consider the last 'n' messages in the conversation. When not set a default value of 10 will be used. |
| `modelSettings` | ModelSettings | Optional. Model settings. |
| `policyScope` | string enum | Required. Defines when to apply the policy check during the conversation. If set to `POLICY_SCOPE_UNSPECIFIED`, the policy will be applied to the user input. When applying the policy to the agent response, additional latency will be introduced before the agent can respond. Values: `POLICY_SCOPE_UNSPECIFIED`, `USER_QUERY`, `AGENT_RESPONSE`, `USER_QUERY_AND_AGENT_RESPONSE`. |
| `prompt` | string | Required. Policy prompt. Supports session variable placeholders (`{var}`) as well as `{agent_system_instruction}` to inject the agent's resolved system instructions. |

### `GuardrailLlmPromptSecurity` fields

| Field | Type | Description |
|---|---|---|
| `customPolicy` | GuardrailLlmPolicy | Optional. Use a user-defined LlmPolicy to configure the security guardrail. Mutually exclusive with `defaultSettings` (proto `oneof security_config`; set at most one; see Notes). |
| `defaultSettings` | GuardrailLlmPromptSecurityDefaultSecuritySettings | Optional. Use the system's predefined default security settings. To select this mode, include an empty 'default_settings' message in the request. The 'default_prompt_template' field within will be populated by the server in the response. Mutually exclusive with `customPolicy` (proto `oneof security_config`; set at most one; see Notes). |
| `failOpen` | boolean | Optional. Determines the behavior when the guardrail encounters an LLM error. - If true: the guardrail is bypassed. - If false (default): the guardrail triggers/blocks. Note: If a custom policy is provided, this field is ignored in favor of the policy's 'fail_open' configuration. |

### `GuardrailLlmPromptSecurityDefaultSecuritySettings` fields

| Field | Type | Description |
|---|---|---|
| `defaultPromptTemplate` | string | Output only. The default prompt template used by the system. This field is for display purposes to show the user what prompt the system uses by default. It is OUTPUT_ONLY. |

### `GuardrailModelSafety` fields

| Field | Type | Description |
|---|---|---|
| `safetySettings` | `array<GuardrailModelSafetySafetySetting>` | Required. List of safety settings. |

### `GuardrailModelSafetySafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Required. The harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_PROFANITY`, `HARM_CATEGORY_TOXIC`. |
| `threshold` | string enum | Required. The harm block threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GuardrailSupervisor` fields

| Field | Type | Description |
|---|---|---|
| `detectionMode` | string enum | Optional. The detection mode of the supervisor. Values: `DETECTION_MODE_UNSPECIFIED`, `NON_BLOCKING`, `BLOCKING`. `DETECTION_MODE_UNSPECIFIED` defaults to `NON_BLOCKING`. |
| `type` | string enum | Optional. The type of the supervisor. Values: `TYPE_UNSPECIFIED`, `INVALID_TEXT`, `LANGUAGE_SHIFT`, `SPEAKER_SHIFT`, `AUDIO_MISMATCH`, `MISSING_TOOL_CALL`, `CUSTOM`, `CHOPPY_AUDIO`, `PROFANITY`, `THOUGHT_LEAKAGE`, `AUTOMATED_BOT`. |

### `Image` fields

| Field | Type | Description |
|---|---|---|
| `altText` | string | Optional. The alternative text for the image. |
| `data` | string (byte) | Required. Raw bytes of the image. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. Supported image types includes: \* image/png \* image/jpeg \* image/webp |

### `ImportAppRequest` fields

| Field | Type | Description |
|---|---|---|
| `appContent` | string (byte) | Raw bytes representing the compressed zip file with the app folder structure. Mutually exclusive with `gcsUri` (proto `oneof app`; set at most one; see Notes). |
| `appId` | string | Optional. The ID to use for the imported app. \* If not specified, a unique ID will be automatically assigned for the app. \* Otherwise, the imported app will use this ID as the final component of its resource name. If an app with the same ID already exists at the specified location in the project, the content of the existing app will be replaced. |
| `displayName` | string | Optional. The display name of the app to import. \* If the app is created on import, and the display name is specified, the imported app will use this display name. If a conflict is detected with an existing app, a timestamp will be appended to the display name to make it unique. \* If the app is a reimport, this field should not be set. Providing a display name during reimport will result in an INVALID_ARGUMENT error. |
| `gcsUri` | string | The Google Cloud Storage (https://cloud.google.com/storage/docs/) URI from which to import app. The format of this URI must be `gs://<bucket-name>/<object-name>`. Mutually exclusive with `appContent` (proto `oneof app`; set at most one; see Notes). |
| `ignoreAppLock` | boolean | Optional. Flag for overriding the app lock during import. If set to true, the import process will ignore the app lock. |
| `importOptions` | ImportAppRequestImportOptions | Optional. Options governing the import process for the app. |
| `jsonPatchContent` | string | Optional. Patch content as a JSON string. In `v1beta`, mutually exclusive with `jsonPatchGcsUri` (proto `oneof json_patch`; set at most one; not confirmed for `v1`; see Notes). |
| `jsonPatchGcsUri` | string | Optional. A Cloud Storage URI pointing to a JSON file containing the patches. In `v1beta`, mutually exclusive with `jsonPatchContent` (proto `oneof json_patch`; set at most one; not confirmed for `v1`; see Notes). |

### `ImportAppRequestImportOptions` fields

| Field | Type | Description |
|---|---|---|
| `conflictResolutionStrategy` | string enum | Optional. The strategy to use when resolving conflicts during import. Values: `CONFLICT_RESOLUTION_STRATEGY_UNSPECIFIED`, `REPLACE`, `OVERWRITE`. |
| `validateOnly` | boolean | Optional. Flag for dry-running the import process. If set to true, the import process will only perform validations and will not make any changes to the existing app or create a new one. |

### `ImportAppResponse` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The resource name of the app that was imported. |
| `warnings` | `array<string>` | Warning messages generated during the import process. If errors occur for specific resources, they will not be included in the imported app and the error will be mentioned here. |

### `ImportEvaluationsOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |

### `ImportEvaluationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversationList` | ImportEvaluationsRequestConversationList | The conversations to import the evaluations from. Mutually exclusive with `gcsUri`, `csvContent` (proto `oneof source`; set at most one; see Notes). |
| `csvContent` | string (byte) | Raw bytes representing the csv file with the evaluations structure. Mutually exclusive with `conversationList`, `gcsUri` (proto `oneof source`; set at most one; see Notes). |
| `gcsUri` | string | The Google Cloud Storage (https://cloud.google.com/storage/docs/) URI from which to import evaluations. The format of this URI must be `gs://<bucket-name>/<object-name>`. Mutually exclusive with `conversationList`, `csvContent` (proto `oneof source`; set at most one; see Notes). |
| `importOptions` | ImportEvaluationsRequestImportOptions | Optional. Options governing the import process for the evaluations. |

### `ImportEvaluationsRequestConversationList` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<string>` | Optional. Conversation resource names. |

### `ImportEvaluationsRequestImportOptions` fields

| Field | Type | Description |
|---|---|---|
| `conflictResolutionStrategy` | string enum | Optional. The strategy to use when resolving conflicts during import. Values: `CONFLICT_RESOLUTION_STRATEGY_UNSPECIFIED`, `OVERWRITE`, `SKIP`, `DUPLICATE`. |

### `ImportEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorMessages` | `array<string>` | Optional. A list of error messages associated with evaluations that failed to be imported. |
| `evaluationResultImportFailureCount` | integer (int32) | The number of evaluation results that either failed to import entirely or completed import with one or more errors. |
| `evaluationResults` | `array<EvaluationResult>` | The list of evaluation results that were imported into the app. |
| `evaluationRunImportFailureCount` | integer (int32) | The number of evaluation runs that either failed to import entirely or completed import with one or more errors. |
| `evaluationRuns` | `array<EvaluationRun>` | The list of evaluation runs that were imported into the app. |
| `evaluations` | `array<Evaluation>` | The list of evaluations that were imported into the app. |
| `importFailureCount` | integer (int32) | The number of evaluations that either failed to import entirely or completed import with one or more errors. |

### `InputAudioConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioEncoding` | string enum | Required. The encoding of the input audio data. Values: `AUDIO_ENCODING_UNSPECIFIED`, `LINEAR16`, `MULAW`, `ALAW`. |
| `noiseSuppressionLevel` | string | Optional. Whether to enable noise suppression on the input audio. Available values are "low", "moderate", "high", "very_high". |
| `sampleRateHertz` | integer (int32) | Required. The sample rate (in Hertz) of the input audio data. |

### `InstagramCredentials` fields

| Field | Type | Description |
|---|---|---|
| `authCode` | string | Required. The Meta auth code provided by the embedded signup flow. |
| `conversationProfileId` | string | Optional. The Conversation Profile ID to use for the deployment. |

### `LanguageSettings` fields

| Field | Type | Description |
|---|---|---|
| `defaultLanguageCode` | string | Optional. The default language code of the app. |
| `enableMultilingualSupport` | boolean | Optional. Enables multilingual support. If `true`, agents in the app will use pre-built instructions to improve handling of multilingual input. |
| `fallbackAction` | string | Optional. Deprecated: This feature is no longer supported. Use `enable_multilingual_support` instead to improve handling of multilingual input. The action to perform when an agent receives input in an unsupported language. This can be a predefined action or a custom tool call. Valid values are: - A tool's full resource name, which triggers a specific tool execution. - A predefined system action, such as "escalate" or "exit", which triggers an EndSession signal with corresponding metadata to terminate the conversation. REST JSON field name of the replacement (a separate field with its own type; see its row): `enableMultilingualSupport` (`enable_multilingual_support` in the description). |
| `supportedLanguageCodes` | `array<string>` | Optional. List of languages codes supported by the app, in addition to the `default_language_code`. |

### `LatencyReport` fields

| Field | Type | Description |
|---|---|---|
| `callbackLatencies` | `array<LatencyReportCallbackLatency>` | Output only. Unordered list. Latency metrics for each callback. |
| `guardrailLatencies` | `array<LatencyReportGuardrailLatency>` | Output only. Unordered list. Latency metrics for each guardrail. |
| `llmCallLatencies` | `array<LatencyReportLlmCallLatency>` | Output only. Unordered list. Latency metrics for each LLM call. |
| `sessionCount` | integer (int32) | Output only. The total number of sessions considered in the latency report. |
| `toolLatencies` | `array<LatencyReportToolLatency>` | Output only. Unordered list. Latency metrics for each tool. |

### `LatencyReportCallbackLatency` fields

| Field | Type | Description |
|---|---|---|
| `latencyMetrics` | LatencyReportLatencyMetrics | Output only. The latency metrics for the callback. |
| `stage` | string | Output only. The stage of the callback. |

### `LatencyReportGuardrailLatency` fields

| Field | Type | Description |
|---|---|---|
| `guardrail` | string | Output only. The name of the guardrail. Format: `projects/{project}/locations/{location}/apps/{app}/guardrails/{guardrail}`. |
| `guardrailDisplayName` | string | Output only. The display name of the guardrail. |
| `latencyMetrics` | LatencyReportLatencyMetrics | Output only. The latency metrics for the guardrail. |

### `LatencyReportLatencyMetrics` fields

| Field | Type | Description |
|---|---|---|
| `callCount` | integer (int32) | Output only. The number of times the resource was called. |
| `p50Latency` | string (google-duration) | Output only. The 50th percentile latency. |
| `p90Latency` | string (google-duration) | Output only. The 90th percentile latency. |
| `p99Latency` | string (google-duration) | Output only. The 99th percentile latency. |

### `LatencyReportLlmCallLatency` fields

| Field | Type | Description |
|---|---|---|
| `latencyMetrics` | LatencyReportLatencyMetrics | Output only. The latency metrics for the LLM call. |
| `model` | string | Output only. The name of the model. |

### `LatencyReportToolLatency` fields

| Field | Type | Description |
|---|---|---|
| `latencyMetrics` | LatencyReportLatencyMetrics | Output only. The latency metrics for the tool. |
| `tool` | string | Output only. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}`. Mutually exclusive with `toolsetTool` (proto `oneof tool_identifier`; a response contains at most one; see Notes). |
| `toolDisplayName` | string | Output only. The display name of the tool. |
| `toolsetTool` | ToolsetTool | Output only. The toolset tool identifier. Mutually exclusive with `tool` (proto `oneof tool_identifier`; a response contains at most one; see Notes). |

### `LfA2aV1APIKeySecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description for the security scheme. |
| `location` | string | Required. The location of the API key. Valid values are "query", "header", or "cookie". |
| `name` | string | Required. The name of the header, query, or cookie parameter to be used. |

### `LfA2aV1AgentCapabilities` fields

| Field | Type | Description |
|---|---|---|
| `extendedAgentCard` | boolean | Indicates if the agent supports providing an extended agent card when authenticated. |
| `extensions` | `array<LfA2aV1AgentExtension>` | A list of protocol extensions supported by the agent. |
| `pushNotifications` | boolean | Indicates if the agent supports sending push notifications for asynchronous task updates. |
| `streaming` | boolean | Indicates if the agent supports streaming responses. |

### `LfA2aV1AgentCard` fields

| Field | Type | Description |
|---|---|---|
| `capabilities` | LfA2aV1AgentCapabilities | Required. A2A Capability set supported by the agent. |
| `defaultInputModes` | `array<string>` | Required. The set of interaction modes that the agent supports across all skills. This can be overridden per skill. Defined as media types. |
| `defaultOutputModes` | `array<string>` | Required. The media types supported as outputs from this agent. |
| `description` | string | Required. A human-readable description of the agent, assisting users and other agents in understanding its purpose. Example: "Agent that helps users with recipes and cooking." |
| `documentationUrl` | string | A URL providing additional documentation about the agent. |
| `iconUrl` | string | Optional. A URL to an icon for the agent. |
| `name` | string | Required. A human readable name for the agent. Example: "Recipe Agent" |
| `provider` | LfA2aV1AgentProvider | The service provider of the agent. |
| `securityRequirements` | `array<LfA2aV1SecurityRequirement>` | Security requirements for contacting the agent. |
| `securitySchemes` | `map<string, LfA2aV1SecurityScheme>` | The security scheme details used for authenticating with this agent. |
| `signatures` | `array<LfA2aV1AgentCardSignature>` | JSON Web Signatures computed for this `AgentCard`. |
| `skills` | `array<LfA2aV1AgentSkill>` | Required. Skills represent the abilities of an agent. It is largely a descriptive concept but represents a more focused set of behaviors that the agent is likely to succeed at. |
| `supportedInterfaces` | `array<LfA2aV1AgentInterface>` | Required. Ordered list of supported interfaces. The first entry is preferred. |
| `version` | string | Required. The version of the agent. Example: "1.0.0" |

### `LfA2aV1AgentCardSignature` fields

| Field | Type | Description |
|---|---|---|
| `header` | `map<string, any>` | The unprotected JWS header values. |
| `protected` | string | Required. Required. The protected JWS header for the signature. This is always a base64url-encoded JSON object. |
| `signature` | string | Required. The computed signature, base64url-encoded. |

### `LfA2aV1AgentExtension` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A human-readable description of how this agent uses the extension. |
| `params` | `map<string, any>` | Optional. Extension-specific configuration parameters. |
| `required` | boolean | If true, the client must understand and comply with the extension's requirements. |
| `uri` | string | The unique URI identifying the extension. |

### `LfA2aV1AgentInterface` fields

| Field | Type | Description |
|---|---|---|
| `protocolBinding` | string | Required. The protocol binding supported at this URL. This is an open form string, to be easily extended for other protocol bindings. The core ones officially supported are `JSONRPC`, `GRPC` and `HTTP+JSON`. |
| `protocolVersion` | string | Required. The version of the A2A protocol this interface exposes. Use the latest supported minor version per major version. Examples: "0.3", "1.0" |
| `tenant` | string | Optional. An opaque string used for routing requests to a specific agent or tenant when multiple agents are served behind a single A2A endpoint. When set, clients MUST include this value in the `tenant` field of all request messages sent to this interface. In the CES REST methods `message.send`, `message.stream` and `getExtendedAgentCard`, pass it as the required `tenant` URL path parameter (`{+tenant}`, see `references/rest/ces/ces.md`); `LfA2aV1SendMessageRequest` has no body field `tenant`. The server is responsible for interpreting the value and routing requests accordingly; the protocol does not define its format or semantics. |
| `url` | string | Required. The URL where this interface is available. Must be a valid absolute HTTPS URL in production. Example: "https://api.example.com/a2a/v1", "https://grpc.example.com/a2a" |

### `LfA2aV1AgentProvider` fields

| Field | Type | Description |
|---|---|---|
| `organization` | string | Required. The name of the agent provider's organization. Example: "Google" |
| `url` | string | Required. A URL for the agent provider's website or relevant documentation. Example: "https://ai.google.dev" |

### `LfA2aV1AgentSkill` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Required. A detailed description of the skill. |
| `examples` | `array<string>` | Example prompts or scenarios that this skill can handle. |
| `id` | string | Required. A unique identifier for the agent's skill. |
| `inputModes` | `array<string>` | The set of supported input media types for this skill, overriding the agent's defaults. |
| `name` | string | Required. A human-readable name for the skill. |
| `outputModes` | `array<string>` | The set of supported output media types for this skill, overriding the agent's defaults. |
| `securityRequirements` | `array<LfA2aV1SecurityRequirement>` | Security schemes necessary for this skill. |
| `tags` | `array<string>` | Required. A set of keywords describing the skill's capabilities. |

### `LfA2aV1Artifact` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | Required. Unique identifier (e.g. UUID) for the artifact. It must be unique within a task. |
| `description` | string | Optional. A human readable description of the artifact. |
| `extensions` | `array<string>` | The URIs of extensions that are present or contributed to this Artifact. |
| `metadata` | `map<string, any>` | Optional. Metadata included with the artifact. |
| `name` | string | A human readable name for the artifact. |
| `parts` | `array<LfA2aV1Part>` | Required. The content of the artifact. Must contain at least one part. |

### `LfA2aV1AuthenticationInfo` fields

| Field | Type | Description |
|---|---|---|
| `credentials` | string | Push Notification credentials. Format depends on the scheme (e.g., token for Bearer). |
| `scheme` | string | Required. HTTP Authentication Scheme from the IANA registry (https://www.iana.org/assignments/http-authschemes/). Examples: `Bearer`, `Basic`, `Digest`. Scheme names are case-insensitive per RFC 9110 Section 11.1 (https://www.rfc-editor.org/rfc/rfc9110#section-11.1). |

### `LfA2aV1AuthorizationCodeOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUrl` | string | Required. The authorization URL to be used for this flow. |
| `pkceRequired` | boolean | Indicates if PKCE (RFC 7636) is required for this flow. PKCE should always be used for public clients and is recommended for all clients. |
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. |
| `scopes` | `map<string, string>` | Required. The available scopes for the OAuth2 security scheme. |
| `tokenUrl` | string | Required. The token URL to be used for this flow. |

### `LfA2aV1ClientCredentialsOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. |
| `scopes` | `map<string, string>` | Required. The available scopes for the OAuth2 security scheme. |
| `tokenUrl` | string | Required. The token URL to be used for this flow. |

### `LfA2aV1DeviceCodeOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `deviceAuthorizationUrl` | string | Required. The device authorization endpoint URL. |
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. |
| `scopes` | `map<string, string>` | Required. The available scopes for the OAuth2 security scheme. |
| `tokenUrl` | string | Required. The token URL to be used for this flow. |

### `LfA2aV1HTTPAuthSecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `bearerFormat` | string | A hint to the client to identify how the bearer token is formatted (e.g., "JWT"). Primarily for documentation purposes. |
| `description` | string | An optional description for the security scheme. |
| `scheme` | string | Required. The name of the HTTP Authentication scheme to be used in the Authorization header, as defined in RFC7235 (e.g., "Bearer"). This value should be registered in the IANA Authentication Scheme registry. |

### `LfA2aV1ImplicitOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUrl` | string | The authorization URL to be used for this flow. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS |
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |
| `scopes` | `map<string, string>` | The available scopes for the OAuth2 security scheme. A map between the scope name and a short description for it. The map MAY be empty. |

### `LfA2aV1Message` fields

| Field | Type | Description |
|---|---|---|
| `contextId` | string | Optional. The context id of the message. If set, the message will be associated with the given context. |
| `extensions` | `array<string>` | The URIs of extensions that are present or contributed to this Message. |
| `messageId` | string | Required. The unique identifier (e.g. UUID) of the message. This is created by the message creator. |
| `metadata` | `map<string, any>` | Optional. Any metadata to provide along with the message. |
| `parts` | `array<LfA2aV1Part>` | Required. Parts is the container of the message content. |
| `referenceTaskIds` | `array<string>` | A list of task IDs that this message references for additional context. |
| `role` | string enum | Required. Identifies the sender of the message. Values: `ROLE_UNSPECIFIED`, `ROLE_USER`, `ROLE_AGENT`. |
| `taskId` | string | Optional. The task id of the message. If set, the message will be associated with the given task. |

### `LfA2aV1MutualTlsSecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description for the security scheme. |

### `LfA2aV1OAuth2SecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description for the security scheme. |
| `flows` | LfA2aV1OAuthFlows | Required. An object containing configuration information for the supported OAuth 2.0 flows. |
| `oauth2MetadataUrl` | string | URL to the OAuth2 authorization server metadata RFC 8414 (https://datatracker.ietf.org/doc/html/rfc8414). TLS is required. |

### `LfA2aV1OAuthFlows` fields

| Field | Type | Description |
|---|---|---|
| `authorizationCode` | LfA2aV1AuthorizationCodeOAuthFlow | Configuration for the OAuth Authorization Code flow. Mutually exclusive with `clientCredentials`, `implicit`, `password`, `deviceCode` (proto `oneof flow`; set at most one; see Notes). |
| `clientCredentials` | LfA2aV1ClientCredentialsOAuthFlow | Configuration for the OAuth Client Credentials flow. Mutually exclusive with `authorizationCode`, `implicit`, `password`, `deviceCode` (proto `oneof flow`; set at most one; see Notes). |
| `deviceCode` | LfA2aV1DeviceCodeOAuthFlow | Configuration for the OAuth Device Code flow. Mutually exclusive with `authorizationCode`, `clientCredentials`, `implicit`, `password` (proto `oneof flow`; set at most one; see Notes). |
| `implicit` | LfA2aV1ImplicitOAuthFlow | Deprecated: Use Authorization Code + PKCE instead. Mutually exclusive with `authorizationCode`, `clientCredentials`, `password`, `deviceCode` (proto `oneof flow`; set at most one; see Notes). |
| `password` | LfA2aV1PasswordOAuthFlow | Deprecated: Use Authorization Code + PKCE or Device Code. Mutually exclusive with `authorizationCode`, `clientCredentials`, `implicit`, `deviceCode` (proto `oneof flow`; set at most one; see Notes). |

### `LfA2aV1OpenIdConnectSecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description for the security scheme. |
| `openIdConnectUrl` | string | Required. The OpenID Connect Discovery URL (https://openid.net/specs/openid-connect-discovery-1_0.html) for the OIDC provider's metadata. |

### `LfA2aV1Part` fields

| Field | Type | Description |
|---|---|---|
| `data` | any | Arbitrary structured `data` as a JSON value (object, array, string, number, boolean, or null). Mutually exclusive with `text`, `raw`, `url` (proto `oneof content`; set at most one; see Notes). |
| `filename` | string | An optional `filename` for the file (e.g., "document.pdf"). |
| `mediaType` | string | The `media_type` (MIME type) of the part content (e.g., "text/plain", "application/json", "image/png"). This field is available for all part types. |
| `metadata` | `map<string, any>` | Optional. metadata associated with this part. |
| `raw` | string (byte) | The `raw` byte content of a file. In JSON serialization, this is encoded as a base64 string. Mutually exclusive with `text`, `url`, `data` (proto `oneof content`; set at most one; see Notes). |
| `text` | string | The string content of the `text` part. Mutually exclusive with `raw`, `url`, `data` (proto `oneof content`; set at most one; see Notes). |
| `url` | string | A `url` pointing to the file's content. Mutually exclusive with `text`, `raw`, `data` (proto `oneof content`; set at most one; see Notes). |

### `LfA2aV1PasswordOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |
| `scopes` | `map<string, string>` | The available scopes for the OAuth2 security scheme. A map between the scope name and a short description for it. The map MAY be empty. |
| `tokenUrl` | string | The token URL to be used for this flow. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |

### `LfA2aV1SecurityRequirement` fields

| Field | Type | Description |
|---|---|---|
| `schemes` | `map<string, LfA2aV1StringList>` | A map of security schemes to the required scopes. |

### `LfA2aV1SecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecurityScheme` | LfA2aV1APIKeySecurityScheme | API key-based authentication. Mutually exclusive with `httpAuthSecurityScheme`, `oauth2SecurityScheme`, `openIdConnectSecurityScheme`, `mtlsSecurityScheme` (proto `oneof scheme`; set at most one; see Notes). |
| `httpAuthSecurityScheme` | LfA2aV1HTTPAuthSecurityScheme | HTTP authentication (Basic, Bearer, etc.). Mutually exclusive with `apiKeySecurityScheme`, `oauth2SecurityScheme`, `openIdConnectSecurityScheme`, `mtlsSecurityScheme` (proto `oneof scheme`; set at most one; see Notes). |
| `mtlsSecurityScheme` | LfA2aV1MutualTlsSecurityScheme | Mutual TLS authentication. Mutually exclusive with `apiKeySecurityScheme`, `httpAuthSecurityScheme`, `oauth2SecurityScheme`, `openIdConnectSecurityScheme` (proto `oneof scheme`; set at most one; see Notes). |
| `oauth2SecurityScheme` | LfA2aV1OAuth2SecurityScheme | OAuth 2.0 authentication. Mutually exclusive with `apiKeySecurityScheme`, `httpAuthSecurityScheme`, `openIdConnectSecurityScheme`, `mtlsSecurityScheme` (proto `oneof scheme`; set at most one; see Notes). |
| `openIdConnectSecurityScheme` | LfA2aV1OpenIdConnectSecurityScheme | OpenID Connect authentication. Mutually exclusive with `apiKeySecurityScheme`, `httpAuthSecurityScheme`, `oauth2SecurityScheme`, `mtlsSecurityScheme` (proto `oneof scheme`; set at most one; see Notes). |

### `LfA2aV1SendMessageConfiguration` fields

| Field | Type | Description |
|---|---|---|
| `acceptedOutputModes` | `array<string>` | A list of media types the client is prepared to accept for response parts. Agents SHOULD use this to tailor their output. |
| `historyLength` | integer (int32) | The maximum number of most recent messages from the task's history to retrieve in the response. An unset value means the client does not impose any limit. A value of zero is a request to not include any messages. The server MUST NOT return more messages than the provided value, but MAY apply a lower limit. |
| `returnImmediately` | boolean | If `true`, the operation returns immediately after creating the task, even if processing is still in progress. If `false` (default), the operation MUST wait until the task reaches a terminal (`COMPLETED`, `FAILED`, `CANCELED`, `REJECTED`) or interrupted (`INPUT_REQUIRED`, `AUTH_REQUIRED`) state before returning. |
| `taskPushNotificationConfig` | LfA2aV1TaskPushNotificationConfig | Configuration for the agent to send push notifications for task updates. Task id should be empty when sending this configuration in a `SendMessage` request. |

### `LfA2aV1SendMessageRequest` fields

| Field | Type | Description |
|---|---|---|
| `configuration` | LfA2aV1SendMessageConfiguration | Configuration for the send request. |
| `message` | LfA2aV1Message | Required. The message to send to the agent. |
| `metadata` | `map<string, any>` | A flexible key-value map for passing additional context or parameters. |

### `LfA2aV1SendMessageResponse` fields

| Field | Type | Description |
|---|---|---|
| `message` | LfA2aV1Message | A message from the agent. Mutually exclusive with `task` (proto `oneof payload`; set at most one; see Notes). |
| `task` | LfA2aV1Task | The task created or updated by the message. Mutually exclusive with `message` (proto `oneof payload`; set at most one; see Notes). |

### `LfA2aV1StreamResponse` fields

| Field | Type | Description |
|---|---|---|
| `artifactUpdate` | LfA2aV1TaskArtifactUpdateEvent | An event indicating a task artifact update. Mutually exclusive with `task`, `message`, `statusUpdate` (proto `oneof payload`; set at most one; see Notes). |
| `message` | LfA2aV1Message | A Message object containing a message from the agent. Mutually exclusive with `task`, `statusUpdate`, `artifactUpdate` (proto `oneof payload`; set at most one; see Notes). |
| `statusUpdate` | LfA2aV1TaskStatusUpdateEvent | An event indicating a task status update. Mutually exclusive with `task`, `message`, `artifactUpdate` (proto `oneof payload`; set at most one; see Notes). |
| `task` | LfA2aV1Task | A Task object containing the current state of the task. Mutually exclusive with `message`, `statusUpdate`, `artifactUpdate` (proto `oneof payload`; set at most one; see Notes). |

### `LfA2aV1StringList` fields

| Field | Type | Description |
|---|---|---|
| `list` | `array<string>` | The individual string values. |

### `LfA2aV1Task` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<LfA2aV1Artifact>` | A set of output artifacts for a `Task`. |
| `contextId` | string | Unique identifier (e.g. UUID) for the contextual collection of interactions (tasks and messages). |
| `history` | `array<LfA2aV1Message>` | The history of interactions from a `Task`. |
| `id` | string | Required. Unique identifier (e.g. UUID) for the task, generated by the server for a new task. |
| `metadata` | `map<string, any>` | A key/value object to store custom metadata about a task. |
| `status` | LfA2aV1TaskStatus | Required. The current status of a `Task`, including `state` and a `message`. |

### `LfA2aV1TaskArtifactUpdateEvent` fields

| Field | Type | Description |
|---|---|---|
| `append` | boolean | If true, the content of this artifact should be appended to a previously sent artifact with the same ID. |
| `artifact` | LfA2aV1Artifact | Required. The artifact that was generated or updated. |
| `contextId` | string | Required. The ID of the context that this task belongs to. |
| `lastChunk` | boolean | If true, this is the final chunk of the artifact. |
| `metadata` | `map<string, any>` | Optional. Metadata associated with the artifact update. |
| `taskId` | string | Required. The ID of the task for this artifact. |

### `LfA2aV1TaskPushNotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `authentication` | LfA2aV1AuthenticationInfo | Authentication information required to send the notification. |
| `id` | string | The push notification configuration details. A unique identifier (e.g. UUID) for this push notification configuration. |
| `taskId` | string | The ID of the task this configuration is associated with. |
| `tenant` | string | Optional. Opaque routing identifier. Must match the `tenant` value from the selected `AgentInterface` in the Agent Card when that field is set. |
| `token` | string | A token unique for this task or session. |
| `url` | string | Required. The URL where the notification should be sent. |

### `LfA2aV1TaskStatus` fields

| Field | Type | Description |
|---|---|---|
| `message` | LfA2aV1Message | A message associated with the status. |
| `state` | string enum | Required. The current state of this task. Values: `TASK_STATE_UNSPECIFIED`, `TASK_STATE_SUBMITTED`, `TASK_STATE_WORKING`, `TASK_STATE_COMPLETED`, `TASK_STATE_FAILED`, `TASK_STATE_CANCELED`, `TASK_STATE_INPUT_REQUIRED`, `TASK_STATE_REJECTED`, `TASK_STATE_AUTH_REQUIRED`. |
| `timestamp` | string (google-datetime) | ISO 8601 Timestamp when the status was recorded. Example: "2023-10-27T10:00:00Z" |

### `LfA2aV1TaskStatusUpdateEvent` fields

| Field | Type | Description |
|---|---|---|
| `contextId` | string | Required. The ID of the context that the task belongs to. |
| `metadata` | `map<string, any>` | Optional. Metadata associated with the task update. |
| `status` | LfA2aV1TaskStatus | Required. The new status of the task. |
| `taskId` | string | Required. The ID of the task that has changed. |

### `ListAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<Agent>` | The list of agents. |
| `nextPageToken` | string | A token that can be sent as ListAgentsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListAppVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `appVersions` | `array<AppVersion>` | The list of app versions. |
| `nextPageToken` | string | A token that can be sent as ListAppVersionsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListAppsResponse` fields

| Field | Type | Description |
|---|---|---|
| `apps` | `array<App>` (definitions by version: [`App` (v1)](./ces-1.md#app), [`App` (v1beta)](./ces-1.md#app-v1beta)) | The list of apps. |
| `nextPageToken` | string | A token that can be sent as ListAppsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |

### `ListAssistantSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assistantSessions` | `array<AssistantSession>` | The list of assistant sessions. |
| `nextPageToken` | string | Optional. A token that can be sent as ListAssistantSessionsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListChangelogsResponse` fields

| Field | Type | Description |
|---|---|---|
| `changelogs` | `array<Changelog>` | The list of changelogs. |
| `nextPageToken` | string | A token that can be sent as ListChangelogsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<Conversation>` | The list of conversations. |
| `nextPageToken` | string | A token that can be sent as ListConversationsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListDeploymentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployments` | `array<Deployment>` | The list of deployments. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListEvaluationDatasetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationDatasets` | `array<EvaluationDataset>` | The list of evaluation datasets. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationDatasetsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `ces` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/ces.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/ces.v1.json, v1beta (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/ces.v1beta.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the `<bucket-name>` and `<object-name>` placeholders of the Cloud Storage URI format, which the Discovery text drops, are restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- Corrected from the Discovery document: the `<evaluation-dataset-display-name>` and `<timestamp>` placeholders of the default `EvaluationRun.displayName`, which the Discovery text drops, are restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- Corrected from the Discovery document: the upstream proto lint directives `protolint:enable REPEATED_FIELD_NAMES_PLURALIZED` and `protolint:disable REPEATED_FIELD_NAMES_PLURALIZED` are removed from the descriptions of `LfA2aV1AgentCard.defaultInputModes`, `LfA2aV1StringList`, `LfA2aV1Task.history` and `LfA2aV1Task.metadata`; they are tooling comments, not part of the API contract.
- `etag` in updates: on `Agent`, `Example`, `Guardrail`, `Tool` and `Toolset` the field is not output-only, so send the value from your last read in the update body; an empty value overwrites concurrent changes. Source inconsistency: `App`, `AppVersion` and `Deployment` (and, in v1beta, `Evaluation`, `EvaluationDataset`, `EvaluationExpectation` and `ScheduledEvaluationRun`) mark `etag` as `Output only` but carry the same read-modify-write sentence, and no update method has an `etag` parameter, so the Discovery document and proto do not confirm that an update of these types checks a value; do not rely on it for conflict detection. Each `delete` method of these types has its own optional `etag` query parameter.
- Added to the Discovery text: `LfA2aV1AgentInterface.tenant` refers to a `tenant` field of the A2A request messages; in the CES Discovery documents (v1, v1beta) that value is the required path parameter `tenant` of `message.send`, `message.stream` and `getExtendedAgentCard`, and `LfA2aV1SendMessageRequest` has only `configuration`, `message` and `metadata`.
- Corrected from the Discovery document: the `ToolCallContext` link in `ExecuteToolRequest.context` has "for details" inside its URL, so it is written here as a plain URL.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `EvaluationResultGoldenExpectationOutcome.semanticSimilarityResult` (v1beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `EvaluationResultGoldenResultTurnReplayResult.toolInvocationScore` (v1beta) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use OverallToolInvocationResult instead."
- Deprecated: `EvaluationResultScenarioResult.taskCompletionResult` (v1beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `EvaluationRun.error` (v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use error_info instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `errorInfo` (`error_info` in the description).
- Deprecated: `EvaluationScenario.taskCompletionBehavior` (v1beta) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use user_goal_behavior instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `userGoalBehavior` (`user_goal_behavior` in the description).
- Deprecated: `GenerateEvaluationRequest.source` (v1beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `LanguageSettings.fallbackAction` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: This feature is no longer supported." "Use `enable_multilingual_support` instead to improve handling of multilingual input." REST JSON field name of the replacement (a separate field with its own type; see its row): `enableMultilingualSupport` (`enable_multilingual_support` in the description).
- Deprecated: `LfA2aV1ImplicitOAuthFlow` (v1, v1beta) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use Authorization Code + PKCE instead."
- Deprecated: `LfA2aV1OAuthFlows.implicit` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use Authorization Code + PKCE instead."
- Deprecated: `LfA2aV1OAuthFlows.password` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use Authorization Code + PKCE or Device Code."
- Deprecated: `LfA2aV1PasswordOAuthFlow` (v1, v1beta) (the schema; its Discovery description). Replacement or status stated in the description: "Deprecated: Use Authorization Code + PKCE or Device Code."
- Mutually exclusive fields of `EvaluationResultGoldenExpectationOutcome`: `observedToolCall`, `observedToolResponse`, `observedAgentResponse`, `observedAgentTransfer`, `observedPayload` are the members of `oneof result` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `EvaluationResultScenarioExpectationOutcome`: `observedToolCall`, `observedAgentResponse` are the members of `oneof result` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `EvaluationResultSpanLatency`: `resource`, `toolset`, `model`, `callback` are the members of `oneof identifier` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `EvaluationScenarioExpectation`: `toolExpectation`, `agentResponse` are the members of `oneof expectation` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `EvaluationStep`: `userInput`, `agentTransfer`, `expectation` are the members of `oneof step` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ExecuteToolRequest`: `tool`, `toolsetTool` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1/tool_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/tool_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ExecuteToolRequest`: `variables`, `context` are the members of `oneof tool_execution_context` in the proto (`google/cloud/ces/v1/tool_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/tool_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ExecuteToolResponse`: `tool`, `toolsetTool` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1/tool_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/tool_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ExportAppResponse`: `appContent`, `appUri` are the members of `oneof app` in the proto (`google/cloud/ces/v1/agent_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/agent_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ExportEvaluationResultsResponse`: `evaluationResultsContent`, `evaluationResultsUri` are the members of `oneof evaluation_results` in the proto (`google/cloud/ces/v1beta/evaluation_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ExportEvaluationRunsResponse`: `evaluationRunsContent`, `evaluationRunsUri` are the members of `oneof evaluation_runs` in the proto (`google/cloud/ces/v1beta/evaluation_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ExportEvaluationsResponse`: `evaluationsContent`, `evaluationsUri` are the members of `oneof evaluations` in the proto (`google/cloud/ces/v1beta/evaluation_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `GenerateAppResourceRequest`: `agent`, `tool`, `toolset`, `appVersionContext` are the members of `oneof resource` in the proto (`google/cloud/ces/v1beta/agent_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/agent_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `GenerateAppResourceResponse`: `agent`, `toolset`, `appSnapshot`, `tools`, `evaluations`, `appResources`, `qualityReport` are the members of `oneof generated_resource` in the proto (`google/cloud/ces/v1beta/agent_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/agent_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `Guardrail`: `contentFilter`, `llmPromptSecurity`, `llmPolicy`, `modelSafety`, `codeCallback`, `supervisor` are the members of `oneof guardrail_type` in the `v1beta` proto (`google/cloud/ces/v1beta/guardrail.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/guardrail.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit has only `contentFilter`, `llmPromptSecurity`, `llmPolicy`, `modelSafety`, `codeCallback` in this `oneof` and does not have `supervisor`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `GuardrailLlmPromptSecurity`: `defaultSettings`, `customPolicy` are the members of `oneof security_config` in the proto (`google/cloud/ces/v1/guardrail.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/guardrail.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ImportAppRequest`: `gcsUri`, `appContent` are the members of `oneof app` in the proto (`google/cloud/ces/v1/agent_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/agent_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ImportAppRequest`: `jsonPatchContent`, `jsonPatchGcsUri` are the members of `oneof json_patch` in the `v1beta` proto (`google/cloud/ces/v1beta/agent_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/agent_service.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit does not have this `oneof` or `jsonPatchContent`, `jsonPatchGcsUri`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ImportEvaluationsRequest`: `conversationList`, `gcsUri`, `csvContent` are the members of `oneof source` in the proto (`google/cloud/ces/v1beta/evaluation_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `LatencyReportToolLatency`: `tool`, `toolsetTool` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `LfA2aV1OAuthFlows`: `authorizationCode`, `clientCredentials`, `implicit`, `password`, `deviceCode` are the members of `oneof flow` in the proto (`specification/a2a.proto`, https://github.com/a2aproject/A2A/blob/3303592588e388e62e0f69f701af531d2f4e3991/specification/a2a.proto, commit `3303592`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document does not name the A2A release; these members are the same in the A2A tags `v1.0.0` and `v1.0.1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `LfA2aV1Part`: `text`, `raw`, `url`, `data` are the members of `oneof content` in the proto (`specification/a2a.proto`, https://github.com/a2aproject/A2A/blob/3303592588e388e62e0f69f701af531d2f4e3991/specification/a2a.proto, commit `3303592`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document does not name the A2A release; these members are the same in the A2A tags `v1.0.0` and `v1.0.1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `LfA2aV1SecurityScheme`: `apiKeySecurityScheme`, `httpAuthSecurityScheme`, `oauth2SecurityScheme`, `openIdConnectSecurityScheme`, `mtlsSecurityScheme` are the members of `oneof scheme` in the proto (`specification/a2a.proto`, https://github.com/a2aproject/A2A/blob/3303592588e388e62e0f69f701af531d2f4e3991/specification/a2a.proto, commit `3303592`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document does not name the A2A release; these members are the same in the A2A tags `v1.0.0` and `v1.0.1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `LfA2aV1SendMessageResponse`: `task`, `message` are the members of `oneof payload` in the proto (`specification/a2a.proto`, https://github.com/a2aproject/A2A/blob/3303592588e388e62e0f69f701af531d2f4e3991/specification/a2a.proto, commit `3303592`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document does not name the A2A release; these members are the same in the A2A tags `v1.0.0` and `v1.0.1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `LfA2aV1StreamResponse`: `task`, `message`, `statusUpdate`, `artifactUpdate` are the members of `oneof payload` in the proto (`specification/a2a.proto`, https://github.com/a2aproject/A2A/blob/3303592588e388e62e0f69f701af531d2f4e3991/specification/a2a.proto, commit `3303592`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document does not name the A2A release; these members are the same in the A2A tags `v1.0.0` and `v1.0.1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Source: https://ces.googleapis.com/$discovery/rest?version=v1, https://ces.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
