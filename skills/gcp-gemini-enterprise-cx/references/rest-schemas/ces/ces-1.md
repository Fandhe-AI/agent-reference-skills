---
source:
  - https://ces.googleapis.com/$discovery/rest?version=v1
  - https://ces.googleapis.com/$discovery/rest?version=v1beta
---

# Gemini Enterprise for Customer Experience API message schemas (ces) (part 1/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/ces/`.

### `Action`

- Configuration of an Action for the tool to use. Note: This can be either an Action or an Operation. See https://cloud.google.com/integration-connectors/docs/entities-operation-action for details.
- Version: v1 (same fields in v1beta)

### `ActionEntityOperation`

- Entity CRUD operation specification.
- Version: v1 (same fields in v1beta)

### `ActiveTurnInfo`

- Live-attachment info for a session turn that is currently running, disconnected from its client, or parked for pickup by another server task.
- Version: v1beta

### `Agent`

- An agent acts as the fundamental building block that provides instructions to the Large Language Model (LLM) for executing specific tasks.
- Version: v1 (same fields in v1beta)

### `AgentAgentToolset`

- A toolset with a selection of its tools.
- Version: v1 (same fields in v1beta)

### `AgentCard`

- AgentCard conveys key information about a remote agent. It is a trimmed version of the AgentCard defined in the A2A protocol https://a2a-protocol.org/dev/specification/#441-agentcard
- Version: v1 (same fields in v1beta)

### `AgentInterface`

- Declares a combination of a target URL, transport and protocol version for interacting with the agent. This allows agents to expose the same functionality over multiple protocol binding mechanisms.
- Version: v1 (same fields in v1beta)

### `AgentLlmAgent`

- Default agent type. The agent uses instructions and callbacks specified in the agent to perform the task using a large language model.
- Version: v1 (same fields in v1beta)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AgentRegistryDeployment`

- Configuration and status for Agent Registry deployment.
- Version: v1 (same fields in v1beta)

### `AgentRemoteA2aAgent`

- The agent which will transfer execution to a remote A2A (https://github.com/a2aproject/A2A) agent.
- Version: v1 (same fields in v1beta)

### `AgentRemoteDialogflowAgent`

- The agent which will transfer execution to a remote Dialogflow CX (https://docs.cloud.google.com/dialogflow/cx/docs/concept/agent) agent. The Dialogflow agent will process subsequent user queries until the session ends or flow ends, and the control is transferred back to the parent CES agent.
- Version: v1 (same fields in v1beta)

### `AgentSkill`

- Represents a distinct capability or function that an agent can perform.
- Version: v1 (same fields in v1beta)

### `AgentTool`

- Represents a tool that allows the agent to call another agent.
- Version: v1 (same fields in v1beta)

### `AgentTransfer`

- Represents an event indicating the transfer of a conversation to a different agent.
- Version: v1 (same fields in v1beta)

### `AggregatedMetrics`

- Aggregated metrics for an evaluation or evaluation dataset.
- Version: v1beta

### `AggregatedMetricsHallucinationMetrics`

- Metrics for hallucination results.
- Version: v1beta

### `AggregatedMetricsMetricsByAppVersion`

- Metrics aggregated per app version.
- Version: v1beta

### `AggregatedMetricsMetricsByTurn`

- Metrics aggregated per turn.
- Version: v1beta

### `AggregatedMetricsSemanticSimilarityMetrics`

- Metrics for semantic similarity results.
- Version: v1beta

### `AggregatedMetricsToolCallLatencyMetrics`

- Metrics for tool call latency.
- Version: v1beta

### `AggregatedMetricsToolMetrics`

- Metrics for a single tool.
- Version: v1beta

### `AggregatedMetricsTurnLatencyMetrics`

- Metrics for turn latency.
- Version: v1beta

### `AmbientSoundConfig`

- Configuration for the ambient sound to be played with the synthesized agent response, to enhance the naturalness of the conversation.
- Version: v1 (same fields in v1beta)

### `ApiAuthentication`

- Authentication information required for API calls.
- Version: v1 (same fields in v1beta)

### `ApiKeyConfig`

- Configurations for authentication with API key.
- Version: v1 (same fields in v1beta)

### `App`

- An app serves as a top-level container for a group of agents, including the root agent and its sub-agents, along with their associated configurations. These agents work together to achieve specific goals within the app's context.
- Version: v1

### `App` (v1beta)

- An app serves as a top-level container for a group of agents, including the root agent and its sub-agents, along with their associated configurations. These agents work together to achieve specific goals within the app's context.
- Version: v1beta

### `AppSnapshot`

- A snapshot of the app.
- Version: v1 (same fields in v1beta)

### `AppVariableDeclaration`

- Defines the structure and metadata for a variable.
- Version: v1 (same fields in v1beta)

### `AppVersion`

- In Customer Engagement Suite (CES), an app version is a snapshot of the app at a specific point in time. It is immutable and cannot be modified once created. (Source inconsistency: `apps.versions.patch` updates `displayName` and `description`, and `snapshot` is output-only; see Notes.)
- Version: v1 (same fields in v1beta)

### `ArtifactChunk`

- A streamed fragment of a document artifact (e.g. a markdown TDD) that the assistant is generating. Content deltas stream while the document is being written so clients can render a live preview; the FINALIZED chunk carries the Cloud Storage URI once the file has been persisted.
- Version: v1 (same fields in v1beta)

### `AssistantChunk`

- A chunk of data in an assistant message.
- Version: v1beta

### `AssistantConfirmationRequest`

- A blocking question or confirmation the assistant needs answered before an agent action can proceed. The requesting agent is paused and resumes only when the answer arrives on a later StreamChatAiAssistantRequest.confirmation_response.
- Version: v1 (same fields in v1beta)

### `AssistantConfirmationRequestTarget`

- One resource the confirmed action will change.
- Version: v1 (same fields in v1beta)

### `AssistantConfirmationResponse`

- The user's answer to an AssistantConfirmationRequest, sent on the next SessionService.StreamChatAiAssistant call to resume the paused agent.
- Version: v1 (same fields in v1beta)

### `AssistantMessage`

- A message in an assistant session.
- Version: v1beta

### `AssistantOutput`

- The output from the assistant agent.
- Version: v1beta

### `AssistantSession`

- An assistant session represents a conversation between a user and the assistant agent.
- Version: v1beta

### `AssistantSessionArtifact`

- A document artifact generated by the assistant within a session, stored as a file in the customer's Cloud Storage bucket.
- Version: v1beta

### `AssistantSuggestion`

- A single personalized onboarding suggestion chip for Arc's zero state.
- Version: v1 (same fields in v1beta)

### `AssistantSuggestionLoadSession`

- Parameters for the load_session action.
- Version: v1 (same fields in v1beta)

### `AudioProcessingConfig`

- Configuration for how the input and output audio should be processed and delivered.
- Version: v1 (same fields in v1beta)

### `AudioRecordingConfig`

- Configuration for how the audio interactions should be recorded.
- Version: v1 (same fields in v1beta)

### `BargeInConfig`

- Configuration for how the user barge-in activities should be handled.
- Version: v1 (same fields in v1beta)

### `BatchDeleteConversationsRequest`

- Request message for AgentService.BatchDeleteConversations.
- Version: v1 (same fields in v1beta)

### `BatchDeleteConversationsResponse`

- Response message for AgentService.BatchDeleteConversations.
- Version: v1beta

### `BearerTokenConfig`

- Configurations for authentication with a bearer token.
- Version: v1 (same fields in v1beta)

### `BigQueryExportSettings`

- Settings to describe the BigQuery export behaviors for the app.
- Version: v1 (same fields in v1beta)

### `Blob`

- Represents a blob input or output in the conversation.
- Version: v1 (same fields in v1beta)

### `Callback`

- A callback defines the custom logic to be executed at various stages of agent interaction.
- Version: v1 (same fields in v1beta)

### `CancelAssistantTurnRequest`

- Request to cancel an assistant session's in-flight turn.
- Version: v1 (same fields in v1beta)

### `CancelAssistantTurnResponse`

- Response for CancelAssistantTurn.
- Version: v1 (same fields in v1beta)

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1beta)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Changelog`

- Changelogs represent a change made to the app or to an resource within the app.
- Version: v1 (same fields in v1beta)

### `ChannelProfile`

- A ChannelProfile configures the agent's behavior for a specific communication channel, such as web UI or telephony.
- Version: v1 (same fields in v1beta)

### `ChannelProfileInstagramConfig`

- Configuration specific to Instagram deployments.
- Version: v1 (same fields in v1beta)

### `ChannelProfilePersonaProperty`

- Represents the persona property of a channel.
- Version: v1 (same fields in v1beta)

### `ChannelProfileWebWidgetConfig`

- Message for configuration for the web widget.
- Version: v1 (same fields in v1beta)

### `ChannelProfileWebWidgetConfigSecuritySettings`

- Security settings for the web widget.
- Version: v1 (same fields in v1beta)

### `ChannelProfileWhatsAppConfig`

- Configuration specific to WhatsApp deployments.
- Version: v1 (same fields in v1beta)

### `ChatAiAssistantRequest`

- Request message for AssistantService.ChatAiAssistant.
- Version: v1beta

### `ChatAiAssistantResponse`

- Response message for AssistantService.ChatAiAssistant.
- Version: v1beta

### `Chunk`

- A chunk of content within a message.
- Version: v1 (same fields in v1beta)

### `Citations`

- Citations associated with the agent response.
- Version: v1 (same fields in v1beta)

### `CitationsCitedChunk`

- Piece of cited information.
- Version: v1 (same fields in v1beta)

### `CitationsInlineCitation`

- An inline citation in the response text.
- Version: v1 (same fields in v1beta)

### `ClientCertificateSettings`

- Settings for custom client certificates.
- Version: v1 (same fields in v1beta)

### `ClientFunction`

- Represents a client-side function that the agent can invoke. When the tool is chosen by the agent, control is handed off to the client. The client is responsible for executing the function and returning the result as a ToolResponse to continue the interaction with the agent.
- Version: v1 (same fields in v1beta)

### `CloudLoggingSettings`

- Settings to describe the Cloud Logging behaviors for the app.
- Version: v1 (same fields in v1beta)

### `CodeBlock`

- A code block to be executed instead of a real tool call.
- Version: v1 (same fields in v1beta)

### `ConnectorTool`

- A ConnectorTool allows connections to different integrations. See: https://cloud.google.com/integration-connectors/docs/overview.
- Version: v1 (same fields in v1beta)

### `ConnectorToolset`

- A toolset that generates tools from an Integration Connectors Connection.
- Version: v1 (same fields in v1beta)

### `Conversation`

- A conversation represents an interaction between an end user and the CES app.
- Version: v1 (same fields in v1beta)

### `ConversationLoggingSettings`

- Settings to describe the conversation logging behaviors for the app.
- Version: v1 (same fields in v1beta)

### `ConversationTurn`

- All information about a single turn in the conversation.
- Version: v1 (same fields in v1beta)

### `CreateAssistantSessionRequest`

- Request message for AssistantService.CreateAssistantSession.
- Version: v1beta

### `CustomVoiceSample`

- Configuration for a custom voice sample used for voice cloning.
- Version: v1 (same fields in v1beta)

### `CustomVoiceSampleWarning`

- A warning message encountered during voice sample processing.
- Version: v1 (same fields in v1beta)

### `DashboardSettings`

- Settings for dashboards associated with the app, that show up in the Monitoring view.
- Version: v1 (same fields in v1beta)

### `DataStore`

- A DataStore resource in Vertex AI Search.
- Version: v1 (same fields in v1beta)

### `DataStoreConnectorConfig`

- The connector config for the data store connection.
- Version: v1 (same fields in v1beta)

### `DataStoreSettings`

- Data store related settings for the app.
- Version: v1 (same fields in v1beta)

### `DataStoreSettingsEngine`

- An engine to which the data stores are connected. See Vertex AI Search: https://cloud.google.com/generative-ai-app-builder/docs/enterprise-search-introduction.
- Version: v1 (same fields in v1beta)

### `DataStoreTool`

- Tool to retrieve from Vertex AI Search datastore or engine for grounding. Accepts either a datastore or an engine, but not both. See Vertex AI Search: https://cloud.google.com/generative-ai-app-builder/docs/enterprise-search-introduction.
- Version: v1 (same fields in v1beta)

### `DataStoreToolBoostSpec`

- Boost specification to boost certain documents.
- Version: v1 (same fields in v1beta)

### `DataStoreToolBoostSpecConditionBoostSpec`

- Boost specification for a condition.
- Version: v1 (same fields in v1beta)

### `DataStoreToolBoostSpecConditionBoostSpecBoostControlSpec`

- Specification for custom ranking based on customer specified attribute value. It provides more controls for customized ranking than the simple (condition, boost) combination above.
- Version: v1 (same fields in v1beta)

### `DataStoreToolBoostSpecConditionBoostSpecBoostControlSpecControlPoint`

- The control points used to define the curve. The curve defined through these control points can only be monotonically increasing or decreasing(constant values are acceptable).
- Version: v1 (same fields in v1beta)

### `DataStoreToolBoostSpecs`

- Boost specifications to boost certain documents. For more information, please refer to https://cloud.google.com/generative-ai-app-builder/docs/boosting.
- Version: v1 (same fields in v1beta)

### `DataStoreToolDataStoreSource`

- Configuration for searching within a specific DataStore.
- Version: v1 (same fields in v1beta)

### `DataStoreToolEngineSource`

- Configuration for searching within an Engine, potentially targeting specific DataStores.
- Version: v1 (same fields in v1beta)

### `DataStoreToolGroundingConfig`

- Grounding configuration.
- Version: v1 (same fields in v1beta)

### `DataStoreToolModalityConfig`

- If specified, will apply the given configuration for the specified modality.
- Version: v1 (same fields in v1beta)

### `DataStoreToolRewriterConfig`

- Rewriter configuration.
- Version: v1 (same fields in v1beta)

### `DataStoreToolSnippetsConfig`

- Snippets configuration.
- Version: v1 (same fields in v1beta)

### `DataStoreToolSummarizationConfig`

- Summarization configuration.
- Version: v1 (same fields in v1beta)

### `DeleteEvaluationRunOperationMetadata`

- Operation metadata for EvaluationService.DeleteEvaluationRun.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DeployChannelResponse`

- Response message for AgentService.DeployChannel.
- Version: v1 (same fields in v1beta)

### `Deployment`

- A deployment represents an immutable, queryable version of the app. It is used to deploy an app version with a specific channel profile.
- Version: v1 (same fields in v1beta)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EndSession`

- Indicates the session has terminated, due to either successful completion (e.g. user says "Good bye!" ) or an agent escalation. The agent will not process any further inputs after session is terminated and the client should half-close and disconnect after receiving all remaining responses from the agent.
- Version: v1 (same fields in v1beta)

### `EndUserAuthConfig`

- End-user authentication configuration used for Connection calls. The field values must be the names of context variables in the format `$context.variables.<name_of_variable>`.
- Version: v1 (same fields in v1beta)

### `EndUserAuthConfigOauth2AuthCodeConfig`

- Oauth 2.0 Authorization Code authentication configuration.
- Version: v1 (same fields in v1beta)

### `EndUserAuthConfigOauth2JwtBearerConfig`

- JWT Profile Oauth 2.0 Authorization Grant authentication configuration.
- Version: v1 (same fields in v1beta)

### `EndpointControlPolicy`

- Defines project/location level endpoint control policy.
- Version: v1 (same fields in v1beta)

### `ErrorHandlingSettings`

- Settings to describe how errors should be handled in the app.
- Version: v1 (same fields in v1beta)

### `ErrorHandlingSettingsEndSessionConfig`

- Configuration for ending the session in case of system errors (e.g. LLM errors).
- Version: v1 (same fields in v1beta)

### `ErrorHandlingSettingsFallbackResponseConfig`

- Configuration for handling fallback responses.
- Version: v1 (same fields in v1beta)

### `Evaluation`

- An evaluation represents all of the information needed to simulate and evaluate an agent.
- Version: v1beta

### `EvaluationConfig`

- EvaluationConfig configures settings for running the evaluation.
- Version: v1beta

### `EvaluationDataset`

- An evaluation dataset represents a set of evaluations that are grouped together basaed on shared tags.
- Version: v1beta

### `EvaluationErrorInfo`

- Information about an error encountered during an evaluation execution.
- Version: v1beta

### `EvaluationExpectation`

- An evaluation expectation represents a specific criteria to evaluate against.
- Version: v1beta

### `EvaluationExpectationLlmCriteria`

- Configuration for LLM-based evaluation criteria.
- Version: v1beta

### `EvaluationGolden`

- The steps required to replay a golden conversation.
- Version: v1beta

### `EvaluationGoldenExpectation`

- Represents a single, checkable requirement.
- Version: v1beta

### `EvaluationGoldenTurn`

- A golden turn defines a single turn in a golden conversation.
- Version: v1beta

### `EvaluationMetricsConfig`

- Configures the metrics for an evaluation.
- Version: v1beta

### `EvaluationMetricsConfigExpectationsMetMetricsConfig`

- Configuration for the expectation level metrics for the evaluation. To disable the metric, set the message but do not set the `enable_expectations_met_metrics` field to true (or explicitly set it to false). To unset the configuration and fallback to the default behavior, omit the message entirely.
- Version: v1beta

### `EvaluationMetricsConfigGoldenMetricsConfig`

- Configuration for the golden metrics for the evaluation.
- Version: v1beta

### `EvaluationMetricsConfigHallucinationMetricsConfig`

- Configuration for the hallucination metrics for the evaluation. To disable the metric, set the message but do not set the `enable_hallucination_metrics` field to true (or explicitly set it to false). To unset the configuration and fallback to the default behavior, omit the message entirely.
- Version: v1beta

### `EvaluationMetricsConfigScenarioMetricsConfig`

- Configuration for the scenario metrics for the evaluation.
- Version: v1beta

### `EvaluationMetricsConfigSemanticSimilarityMetricsConfig`

- Configuration for similarity metrics for the evaluation. To disable the metric, set the message but do not set the `enable_semantic_similarity_metrics` field to true (or explicitly set it to false). To unset the configuration and fallback to the default behavior, omit the message entirely.
- Version: v1beta

### `EvaluationMetricsConfigToolCorrectnessMetricsConfig`

- Configuration for correctness metrics for the evaluation. To disable the metric, set the message but do not set the `enable_tool_correctness_metrics` field to true (or explicitly set it to false). To unset the configuration and fallback to the default behavior, omit the message entirely.
- Version: v1beta

### `EvaluationMetricsConfigUserGoalMetMetricsConfig`

- Configuration for the user goal met metrics for the evaluation. To disable the metric, set the message but do not set the `enable_user_goal_met_metrics` field to true (or explicitly set it to false). To unset the configuration and fallback to the default behavior, omit the message entirely.
- Version: v1beta

### `EvaluationMetricsThresholds`

- Threshold settings for metrics in an Evaluation.
- Version: v1 (same fields in v1beta)

### `EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholds`

- Settings for golden evaluations.
- Version: v1 (same fields in v1beta)

### `EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsExpectationLevelMetricsThresholds`

- Expectation level metrics thresholds.
- Version: v1 (same fields in v1beta)

### `EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsTurnLevelMetricsThresholds`

- Turn level metrics thresholds.
- Version: v1 (same fields in v1beta)

### `EvaluationMetricsThresholdsToolMatchingSettings`

- Settings for matching tool calls.
- Version: v1 (same fields in v1beta)

### `EvaluationPersona`

- A persona represents an end user in an evaluation.
- Version: v1beta

### `EvaluationPersonaSpeechConfig`

- Configuration for Text-to-Speech generation.
- Version: v1beta

### `EvaluationResult`

- An evaluation result represents the output of running an Evaluation.
- Version: v1beta

### `EvaluationResultEvaluationExpectationResult`

- The result of a single evaluation expectation.
- Version: v1beta

### Shape of `Action`

Generated from the Discovery schema (not in the official docs); values show each field type; it lists every field, including mutually exclusive ones (proto `oneof`; set at most one of each set, see the table):

```json
{
  "connectionActionId": "string",
  "entityOperation": "ActionEntityOperation",
  "inputFields": "array<string>",
  "outputFields": "array<string>"
}
```

### Example `Action` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Of each set of mutually exclusive fields (proto `oneof`), only the first is shown (`entityOperation` are left out; see the table and Notes).

```json
{
  "connectionActionId": "",
  "inputFields": [],
  "outputFields": []
}
```

## Options / Props

### `Action` fields

| Field | Type | Description |
|---|---|---|
| `connectionActionId` | string | ID of a Connection action for the tool to use. Mutually exclusive with `entityOperation` (proto `oneof action_spec`; set at most one; see Notes). |
| `entityOperation` | ActionEntityOperation | Entity operation configuration for the tool to use. Mutually exclusive with `connectionActionId` (proto `oneof action_spec`; set at most one; see Notes). |
| `inputFields` | `array<string>` | Optional. Entity fields to use as inputs for the operation. If no fields are specified, all fields of the Entity will be used. |
| `outputFields` | `array<string>` | Optional. Entity fields to return from the operation. If no fields are specified, all fields of the Entity will be returned. |

### `ActionEntityOperation` fields

| Field | Type | Description |
|---|---|---|
| `entityId` | string | Required. ID of the entity. |
| `operation` | string enum | Required. Operation to perform on the entity. Values: `OPERATION_TYPE_UNSPECIFIED`, `LIST`, `GET`, `CREATE`, `UPDATE`, `DELETE`. |

### `ActiveTurnInfo` fields

| Field | Type | Description |
|---|---|---|
| `lastProgressTime` | string (google-datetime) | Output only. When the turn last persisted progress. |
| `orphanDeadlineTime` | string (google-datetime) | Output only. When the turn will be wound down if no client attaches. |
| `startTime` | string (google-datetime) | Output only. When the turn started. |
| `status` | string enum | Current attachment status. Values: `STATUS_UNSPECIFIED`, `RUNNING`, `DISCONNECTED`, `RESUMING`, `ABANDONED`. |
| `turnId` | string | Identifies the turn; echoed by resume snapshots on the streaming API. |

### `Agent` fields

| Field | Type | Description |
|---|---|---|
| `afterAgentCallbacks` | `array<Callback>` | Optional. The callbacks to execute after the agent is called. The provided callbacks are executed sequentially in the exact order they are given in the list. If a callback returns an overridden response, execution stops and any remaining callbacks are skipped. |
| `afterModelCallbacks` | `array<Callback>` | Optional. The callbacks to execute after the model is called. If there are multiple calls to the model, the callback will be executed multiple times. The provided callbacks are executed sequentially in the exact order they are given in the list. If a callback returns an overridden response, execution stops and any remaining callbacks are skipped. |
| `afterToolCallbacks` | `array<Callback>` | Optional. The callbacks to execute after the tool is invoked. If there are multiple tool invocations, the callback will be executed multiple times. The provided callbacks are executed sequentially in the exact order they are given in the list. If a callback returns an overridden response, execution stops and any remaining callbacks are skipped. |
| `beforeAgentCallbacks` | `array<Callback>` | Optional. The callbacks to execute before the agent is called. The provided callbacks are executed sequentially in the exact order they are given in the list. If a callback returns an overridden response, execution stops and any remaining callbacks are skipped. |
| `beforeModelCallbacks` | `array<Callback>` | Optional. The callbacks to execute before the model is called. If there are multiple calls to the model, the callback will be executed multiple times. The provided callbacks are executed sequentially in the exact order they are given in the list. If a callback returns an overridden response, execution stops and any remaining callbacks are skipped. |
| `beforeToolCallbacks` | `array<Callback>` | Optional. The callbacks to execute before the tool is invoked. If there are multiple tool invocations, the callback will be executed multiple times. The provided callbacks are executed sequentially in the exact order they are given in the list. If a callback returns an overridden response, execution stops and any remaining callbacks are skipped. |
| `childAgents` | `array<string>` | Optional. List of child agents in the agent tree. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `createTime` | string (google-datetime) | Output only. Timestamp when the agent was created. |
| `description` | string | Optional. Human-readable description of the agent. |
| `displayName` | string | Required. Display name of the agent. |
| `etag` | string | Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `generatedSummary` | string | Output only. If the agent is generated by the LLM assistant, this field contains a descriptive summary of the generation. |
| `guardrails` | `array<string>` | Optional. List of guardrails for the agent. Format: `projects/{project}/locations/{location}/apps/{app}/guardrails/{guardrail}` |
| `instruction` | string | Optional. Instructions for the LLM model to guide the agent's behavior. |
| `llmAgent` | AgentLlmAgent | Optional. The default agent type. Mutually exclusive with `remoteDialogflowAgent` (proto `oneof agent_type`; set at most one; see Notes). In `v1beta` also with `remoteA2aAgent`; not confirmed for `v1`. |
| `modelSettings` | ModelSettings | Optional. Configurations for the LLM model. |
| `name` | string | Identifier. The unique identifier of the agent. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `remoteA2aAgent` | AgentRemoteA2aAgent | Optional. The remote A2A (https://github.com/a2aproject/A2A) agent to be used for the agent execution. In `v1beta`, mutually exclusive with `llmAgent`, `remoteDialogflowAgent` (proto `oneof agent_type`; set at most one; not confirmed for `v1`; see Notes). |
| `remoteDialogflowAgent` | AgentRemoteDialogflowAgent | Optional. The remote Dialogflow (https://cloud.google.com/dialogflow/cx/docs/concept/console-conversational-agents) agent to be used for the agent execution. If this field is set, all other agent level properties will be ignored. Note: If the Dialogflow agent is in a different project from the app, you should grant `roles/dialogflow.client` to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. Mutually exclusive with `llmAgent` (proto `oneof agent_type`; set at most one; see Notes). In `v1beta` also with `remoteA2aAgent`; not confirmed for `v1`. |
| `tools` | `array<string>` | Optional. List of available tools for the agent. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` |
| `toolsets` | `array<AgentAgentToolset>` | Optional. List of toolsets for the agent. |
| `transferRules` | `array<TransferRule>` | Optional. Agent transfer rules. If multiple rules match, the first one in the list will be used. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the agent was last updated. |
| `validationErrors` | `array<string>` | Output only. Misconfigurations or errors in the agent that may affect agent quality. |

### `AgentAgentToolset` fields

| Field | Type | Description |
|---|---|---|
| `toolIds` | `array<string>` | Optional. The tools IDs to filter the toolset. |
| `toolset` | string | Required. The resource name of the toolset. Format: `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}` |

### `AgentCard` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Required. A description of the agent's domain of action/solution space. |
| `name` | string | Required. A human-readable name for the agent. |
| `skills` | `array<AgentSkill>` | Required. Skills represent a unit of ability an agent can perform. This may somewhat abstract but represents a more focused set of actions that the agent is highly likely to succeed at. |
| `supportedInterfaces` | `array<AgentInterface>` | Required. Ordered list of supported interfaces. The first entry is preferred. |
| `version` | string | Required. The version of the agent. |

### `AgentInterface` fields

| Field | Type | Description |
|---|---|---|
| `protocolBinding` | string | Required. The protocol binding supported at this URL. This is an open form string, to be easily extended for other protocol bindings. The core ones officially supported are `JSONRPC`, `GRPC` and `HTTP+JSON`. |
| `protocolVersion` | string | Required. The version of the A2A protocol this interface exposes. Use the latest supported minor version per major version. Examples: "0.3", "1.0" |
| `tenant` | string | Tenant ID to be used in the request when calling the agent. |
| `url` | string | Required. The URL where this interface is available. Must be a valid absolute HTTPS URL in production. Example: "https://api.example.com/a2a/v1", "https://grpc.example.com/a2a" |

### `AgentRegistryDeployment` fields

| Field | Type | Description |
|---|---|---|
| `agentRegistryServiceName` | string | Optional. Output only. The resource name of the deployed Agent Registry service. Format: `projects/{project}/locations/{location}/services/{service}` |

### `AgentRemoteA2aAgent` fields

| Field | Type | Description |
|---|---|---|
| `a2aConfig` | RemoteA2aConfig | Required. The A2A connection configuration. |

### `AgentRemoteDialogflowAgent` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Required. The Dialogflow (https://docs.cloud.google.com/dialogflow/cx/docs/concept/agent) agent resource name. Format: `projects/{project}/locations/{location}/agents/{agent}` |
| `environmentId` | string | Optional. The environment ID of the Dialogflow agent to be used for the agent execution. If not specified, the draft environment will be used. |
| `flowId` | string | Optional. The flow ID of the flow in the Dialogflow agent. |
| `inputVariableMapping` | `map<string, string>` | Optional. The mapping of the app variables names to the Dialogflow session parameters names to be sent to the Dialogflow agent as input. |
| `languageCodeVariable` | string | Optional. The name of the variable that contains the language code to be used for the Dialogflow session. If unspecified, the default language code of the Dialogflow agent will be used. |
| `outputVariableMapping` | `map<string, string>` | Optional. The mapping of the Dialogflow session parameters names to the app variables names to be sent back to the CES agent after the Dialogflow agent execution ends. |
| `respectResponseInterruptionSettings` | boolean | Optional. Indicates whether to respect the message-level interruption settings configured in the Dialogflow agent. \* If false: all response messages from the Dialogflow agent follow the app-level barge-in settings. \* If true: response messages with `allow_playback_interruption` (https://docs.cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#text) set to false will not be interruptable regardless of the app-level barge-in settings, all other messages follow the app-level barge-in settings. |

### `AgentSkill` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Required. A detailed description of the skill. |
| `examples` | `array<string>` | Example prompts or scenarios that this skill can handle. |
| `id` | string | Required. A unique identifier for the agent's skill. |
| `inputModes` | `array<string>` | The set of supported input media types for this skill, overriding the agent's defaults. |
| `name` | string | Required. A human-readable name for the skill. |
| `outputModes` | `array<string>` | The set of supported output media types for this skill, overriding the agent's defaults. |
| `tags` | `array<string>` | Required. A set of keywords describing the skill's capabilities. |

### `AgentTool` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Optional. The resource name of the agent that is the entry point of the tool. Format: `projects/{project}/locations/{location}/agents/{agent}` |
| `description` | string | Optional. Description of the tool's purpose. |
| `name` | string | Required. The name of the agent tool. |

### `AgentTransfer` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. Display name of the agent. |
| `targetAgent` | string | Required. The agent to which the conversation is being transferred. The agent will handle the conversation from this point forward. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |

### `AggregatedMetrics` fields

| Field | Type | Description |
|---|---|---|
| `metricsByAppVersion` | `array<AggregatedMetricsMetricsByAppVersion>` | Output only. Aggregated metrics, grouped by app version ID. |

### `AggregatedMetricsHallucinationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. The average hallucination score (0 to 1). |

### `AggregatedMetricsMetricsByAppVersion` fields

| Field | Type | Description |
|---|---|---|
| `appVersionId` | string | Output only. The app version ID. |
| `failCount` | integer (int32) | Output only. The number of times the evaluation failed. |
| `hallucinationMetrics` | `array<AggregatedMetricsHallucinationMetrics>` | Output only. Metrics for hallucination within this app version. |
| `metricsByTurn` | `array<AggregatedMetricsMetricsByTurn>` | Output only. Metrics aggregated per turn within this app version. |
| `passCount` | integer (int32) | Output only. The number of times the evaluation passed. |
| `semanticSimilarityMetrics` | `array<AggregatedMetricsSemanticSimilarityMetrics>` | Output only. Metrics for semantic similarity within this app version. |
| `toolCallLatencyMetrics` | `array<AggregatedMetricsToolCallLatencyMetrics>` | Output only. Metrics for tool call latency within this app version. |
| `toolMetrics` | `array<AggregatedMetricsToolMetrics>` | Output only. Metrics for each tool within this app version. |
| `turnLatencyMetrics` | `array<AggregatedMetricsTurnLatencyMetrics>` | Output only. Metrics for turn latency within this app version. |

### `AggregatedMetricsMetricsByTurn` fields

| Field | Type | Description |
|---|---|---|
| `hallucinationMetrics` | `array<AggregatedMetricsHallucinationMetrics>` | Output only. Metrics for hallucination within this turn. |
| `semanticSimilarityMetrics` | `array<AggregatedMetricsSemanticSimilarityMetrics>` | Output only. Metrics for semantic similarity within this turn. |
| `toolCallLatencyMetrics` | `array<AggregatedMetricsToolCallLatencyMetrics>` | Output only. Metrics for tool call latency within this turn. |
| `toolMetrics` | `array<AggregatedMetricsToolMetrics>` | Output only. Metrics for each tool within this turn. |
| `turnIndex` | integer (int32) | Output only. The turn index (0-based). |
| `turnLatencyMetrics` | `array<AggregatedMetricsTurnLatencyMetrics>` | Output only. Metrics for turn latency within this turn. |

### `AggregatedMetricsSemanticSimilarityMetrics` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. The average semantic similarity score (0-4). |

### `AggregatedMetricsToolCallLatencyMetrics` fields

| Field | Type | Description |
|---|---|---|
| `averageLatency` | string (google-duration) | Output only. The average latency of the tool calls. |
| `tool` | string | Output only. The name of the tool. |

### `AggregatedMetricsToolMetrics` fields

| Field | Type | Description |
|---|---|---|
| `failCount` | integer (int32) | Output only. The number of times the tool failed. |
| `passCount` | integer (int32) | Output only. The number of times the tool passed. |
| `tool` | string | Output only. The name of the tool. |

### `AggregatedMetricsTurnLatencyMetrics` fields

| Field | Type | Description |
|---|---|---|
| `averageLatency` | string (google-duration) | Output only. The average latency of the turns. |

### `AmbientSoundConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Optional. Ambient noise as a mono-channel, 16kHz WAV file stored in Cloud Storage (https://cloud.google.com/storage). Note: Please make sure the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com` has `storage.objects.get` permission to the Cloud Storage object. Mutually exclusive with `prebuiltAmbientNoise`, `prebuiltAmbientSound` (proto `oneof source`; set at most one; see Notes). |
| `prebuiltAmbientNoise` | string enum | Optional. Deprecated: `prebuilt_ambient_noise` is deprecated in favor of `prebuilt_ambient_sound`. Mutually exclusive with `gcsUri`, `prebuiltAmbientSound` (proto `oneof source`; set at most one; see Notes). REST JSON field name of the replacement (a separate field with its own type; see its row): `prebuiltAmbientSound` (`prebuilt_ambient_sound` in the description). Values: `PREBUILT_AMBIENT_NOISE_UNSPECIFIED`, `RETAIL_STORE`, `CONVENTION_HALL`, `OUTDOOR`. |
| `prebuiltAmbientSound` | string | Optional. Name of the prebuilt ambient sound. Valid values are: - "coffee_shop" - "keyboard" - "keypad" - "hum" - "office_1" - "office_2" - "office_3" - "room_1" - "room_2" - "room_3" - "room_4" - "room_5" - "air_conditioner" Mutually exclusive with `prebuiltAmbientNoise`, `gcsUri` (proto `oneof source`; set at most one; see Notes). |
| `volumeGainDb` | number (double) | Optional. Volume gain (in dB) of the normal native volume supported by ambient noise, in the range \[-96.0, 16.0\]. If unset, or set to a value of 0.0 (dB), will play at normal native signal amplitude. A value of -6.0 (dB) will play at approximately half the amplitude of the normal native signal amplitude. A value of +6.0 (dB) will play at approximately twice the amplitude of the normal native signal amplitude. We strongly recommend not to exceed +10 (dB) as there's usually no effective increase in loudness for any value greater than that. |

### `ApiAuthentication` fields

| Field | Type | Description |
|---|---|---|
| `apiKeyConfig` | ApiKeyConfig | Optional. Config for API key auth. Mutually exclusive with `oauthConfig`, `serviceAgentIdTokenAuthConfig`, `serviceAccountAuthConfig`, `bearerTokenConfig` (proto `oneof auth_config`; set at most one; see Notes). |
| `bearerTokenConfig` | BearerTokenConfig | Optional. Config for bearer token auth. Mutually exclusive with `apiKeyConfig`, `oauthConfig`, `serviceAgentIdTokenAuthConfig`, `serviceAccountAuthConfig` (proto `oneof auth_config`; set at most one; see Notes). |
| `oauthConfig` | OAuthConfig | Optional. Config for OAuth. Mutually exclusive with `apiKeyConfig`, `serviceAgentIdTokenAuthConfig`, `serviceAccountAuthConfig`, `bearerTokenConfig` (proto `oneof auth_config`; set at most one; see Notes). |
| `serviceAccountAuthConfig` | ServiceAccountAuthConfig | Optional. Config for service account authentication. Mutually exclusive with `apiKeyConfig`, `oauthConfig`, `serviceAgentIdTokenAuthConfig`, `bearerTokenConfig` (proto `oneof auth_config`; set at most one; see Notes). |
| `serviceAgentIdTokenAuthConfig` | ServiceAgentIdTokenAuthConfig | Optional. Config for ID token auth generated from CES service agent. Mutually exclusive with `apiKeyConfig`, `oauthConfig`, `serviceAccountAuthConfig`, `bearerTokenConfig` (proto `oneof auth_config`; set at most one; see Notes). |

### `ApiKeyConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecretVersion` | string | Required. The name of the SecretManager secret version resource storing the API key. Format: `projects/{project}/secrets/{secret}/versions/{version}` Note: You should grant `roles/secretmanager.secretAccessor` role to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. Grant it on the secret that holds this version, not on the project; see Notes. |
| `keyName` | string | Required. The parameter name or the header name of the API key. E.g., If the API request is `https://example.com/act?X-Api-Key=<API KEY>`, "X-Api-Key" would be the parameter name. |
| `requestLocation` | string enum | Required. Key location in the request. Values: `REQUEST_LOCATION_UNSPECIFIED`, `HEADER`, `QUERY_STRING`. |

### `App` fields

| Field | Type | Description |
|---|---|---|
| `audioProcessingConfig` | AudioProcessingConfig | Optional. Audio processing configuration of the app. |
| `clientCertificateSettings` | ClientCertificateSettings | Optional. The default client certificate settings for the app. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the app was created. |
| `dashboardSettings` | DashboardSettings | Optional. App-specific dashboard settings for linking and configuring Contact Center Insights dashboards. |
| `dataStoreSettings` | DataStoreSettings | Optional. The data store settings for the app. |
| `defaultChannelProfile` | ChannelProfile | Optional. The default channel profile used by the app. |
| `deploymentCount` | integer (int32) | Output only. Number of deployments in the app. |
| `description` | string | Optional. Human-readable description of the app. |
| `displayName` | string | Required. Display name of the app. |
| `errorHandlingSettings` | ErrorHandlingSettings | Optional. Error handling settings of the app. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `evaluationMetricsThresholds` | EvaluationMetricsThresholds | Optional. The evaluation thresholds for the app. |
| `globalInstruction` | string | Optional. Instructions for all the agents in the app. You can use this instruction to set up a stable identity or personality across all the agents. |
| `guardrails` | `array<string>` | Optional. List of guardrails for the app. Format: `projects/{project}/locations/{location}/apps/{app}/guardrails/{guardrail}` |
| `languageSettings` | LanguageSettings | Optional. Language settings of the app. |
| `locked` | boolean | Optional. Indicates whether the app is locked for changes. If the app is locked, modifications to the app resources will be rejected. |
| `loggingSettings` | LoggingSettings | Optional. Logging settings of the app. |
| `metadata` | `map<string, string>` | Optional. Metadata about the app. This field can be used to store additional information relevant to the app's details or intended usages. |
| `modelSettings` | ModelSettings | Optional. The default LLM model settings for the app. Individual resources (e.g. agents, guardrails) can override these configurations as needed. |
| `name` | string | Identifier. The unique identifier of the app. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `pinned` | boolean | Optional. Whether the app is pinned in the app list. |
| `predefinedVariableDeclarations` | `array<AppVariableDeclaration>` | Output only. The declarations of predefined variables for the app. |
| `rootAgent` | string | Optional. The root agent is the entry point of the app. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `timeZoneSettings` | TimeZoneSettings | Optional. TimeZone settings of the app. |
| `toolExecutionMode` | string enum | Optional. The tool execution mode for the app. If not provided, will default to PARALLEL. Values: `TOOL_EXECUTION_MODE_UNSPECIFIED`, `PARALLEL`, `SEQUENTIAL`. `TOOL_EXECUTION_MODE_UNSPECIFIED` defaults to `PARALLEL`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the app was last updated. |
| `validationErrors` | `array<string>` | Output only. Misconfigurations or warnings in the app. |
| `variableDeclarations` | `array<AppVariableDeclaration>` | Optional. The declarations of the variables. |
| `vpcScSettings` | VpcScSettings | Optional. VPC-SC settings for the app. |

### `App` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `audioProcessingConfig` | AudioProcessingConfig | Optional. Audio processing configuration of the app. |
| `clientCertificateSettings` | ClientCertificateSettings | Optional. The default client certificate settings for the app. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the app was created. |
| `dashboardSettings` | DashboardSettings | Optional. App-specific dashboard settings for linking and configuring Contact Center Insights dashboards. |
| `dataStoreSettings` | DataStoreSettings | Optional. The data store settings for the app. |
| `defaultChannelProfile` | ChannelProfile | Optional. The default channel profile used by the app. |
| `deploymentCount` | integer (int32) | Output only. Number of deployments in the app. |
| `description` | string | Optional. Human-readable description of the app. |
| `displayName` | string | Required. Display name of the app. |
| `errorHandlingSettings` | ErrorHandlingSettings | Optional. Error handling settings of the app. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `evaluationMetricsThresholds` | EvaluationMetricsThresholds | Optional. The evaluation thresholds for the app. |
| `evaluationPersonas` | `array<EvaluationPersona>` | Optional. The evaluation personas for the app. This field is used to define the personas that can be used for evaluation. Maximum of 30 personas can be defined. |
| `evaluationSettings` | EvaluationSettings | Optional. The evaluation settings for the app. |
| `globalInstruction` | string | Optional. Instructions for all the agents in the app. You can use this instruction to set up a stable identity or personality across all the agents. |
| `guardrails` | `array<string>` | Optional. List of guardrails for the app. Format: `projects/{project}/locations/{location}/apps/{app}/guardrails/{guardrail}` |
| `languageSettings` | LanguageSettings | Optional. Language settings of the app. |
| `locked` | boolean | Optional. Indicates whether the app is locked for changes. If the app is locked, modifications to the app resources will be rejected. |
| `loggingSettings` | LoggingSettings | Optional. Logging settings of the app. |
| `metadata` | `map<string, string>` | Optional. Metadata about the app. This field can be used to store additional information relevant to the app's details or intended usages. |
| `modelSettings` | ModelSettings | Optional. The default LLM model settings for the app. Individual resources (e.g. agents, guardrails) can override these configurations as needed. |
| `name` | string | Identifier. The unique identifier of the app. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `pinned` | boolean | Optional. Whether the app is pinned in the app list. |
| `predefinedVariableDeclarations` | `array<AppVariableDeclaration>` | Output only. The declarations of predefined variables for the app. |
| `rootAgent` | string | Optional. The root agent is the entry point of the app. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `timeZoneSettings` | TimeZoneSettings | Optional. TimeZone settings of the app. |
| `toolExecutionMode` | string enum | Optional. The tool execution mode for the app. If not provided, will default to PARALLEL. Values: `TOOL_EXECUTION_MODE_UNSPECIFIED`, `PARALLEL`, `SEQUENTIAL`. `TOOL_EXECUTION_MODE_UNSPECIFIED` defaults to `PARALLEL`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the app was last updated. |
| `validationErrors` | `array<string>` | Output only. Misconfigurations or warnings in the app. |
| `variableDeclarations` | `array<AppVariableDeclaration>` | Optional. The declarations of the variables. |
| `vpcScSettings` | VpcScSettings | Optional. VPC-SC settings for the app. |

### `AppSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<Agent>` | Optional. List of agents in the app. |
| `app` | App (definitions by version: [`App` (v1)](#app), [`App` (v1beta)](#app-v1beta)) | Optional. The basic settings for the app. |
| `examples` | `array<Example>` | Optional. List of examples in the app. |
| `guardrails` | `array<Guardrail>` | Optional. List of guardrails in the app. |
| `tools` | `array<Tool>` | Optional. List of tools in the app. |
| `toolsets` | `array<Toolset>` | Optional. List of toolsets in the app. |

### `AppVariableDeclaration` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Required. The description of the variable. |
| `name` | string | Required. The name of the variable. The name must start with a letter or underscore and contain only letters, numbers, or underscores. |
| `schema` | Schema | Required. The schema of the variable. |

### `AppVersion` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the app version was created. |
| `creator` | string | Output only. Email of the user who created the app version. |
| `description` | string | Optional. The description of the app version. |
| `displayName` | string | Optional. The display name of the app version. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `name` | string | Identifier. The unique identifier of the app version. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` |
| `snapshot` | AppSnapshot | Output only. The snapshot of the app when the version is created. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the app version was last updated. |

### `ArtifactChunk` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | Identifier of the artifact, stable across all chunks of one artifact within the stream. |
| `contentDelta` | string | Incremental artifact content. Set on DELTA chunks. |
| `displayName` | string | The file name shown to the user, e.g. "hotel_booking_tdd.md". Set on STARTED (and repeated on FINALIZED). |
| `gcsUri` | string | The Cloud Storage object the artifact was persisted to. Set on FINALIZED chunks. |
| `mimeType` | string | The IANA media type of the artifact content, e.g. "text/markdown". |
| `state` | string enum | Lifecycle position of this chunk. Values: `STATE_UNSPECIFIED`, `STARTED`, `DELTA`, `FINALIZED`, `FAILED`, `CLOSED`. |
| `targetApp` | string | Output only. The app this artifact was produced for, when it was produced for one. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `AssistantChunk` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Optional. Timestamp when the chunk was created or emitted. |
| `payload` | `map<string, any>` | Optional. Payload which contains structured responses like the quality report, agent version name, suggested responses etc. Mutually exclusive with `text`, `thought`, `typedPayload` (proto `oneof data`; set at most one; see Notes). |
| `text` | string | Optional. Text data. Mutually exclusive with `thought`, `payload`, `typedPayload` (proto `oneof data`; set at most one; see Notes). |
| `thought` | string | Optional. Thought generated by the model. Mutually exclusive with `text`, `payload`, `typedPayload` (proto `oneof data`; set at most one; see Notes). |
| `typedPayload` | TypedPayload | Optional. Typed payload which contains structured responses. Mutually exclusive with `text`, `thought`, `payload` (proto `oneof data`; set at most one; see Notes). |

### `AssistantConfirmationRequest` fields

| Field | Type | Description |
|---|---|---|
| `agentName` | string | Display label of the agent that raised the confirmation (e.g. `"Contract Architect"`), for the card header. |
| `confirmationId` | string | Identifier correlating this request with its response. Opaque to clients; must be echoed verbatim on the answering request. |
| `context` | string | Context describing what is being confirmed (e.g. the action the agent wants to take, or the question it needs answered). Rendered as plain text, not Markdown. |
| `expireTime` | string (google-datetime) | Time after which this confirmation can no longer be answered. An expired card renders as inactive, and the server declines the confirmation on the next turn so the paused agent does not wait indefinitely. |
| `negativeLabel` | string | Label for the declining action of a binary confirmation (e.g. "Not yet"). Unset when `questions` is populated. |
| `positiveLabel` | string | Label for the approving action of a binary confirmation (e.g. "Publish"). Unset when `questions` is populated. |
| `questions` | `array<OptionQuestionsChunkQuestion>` | Multi-choice form of the confirmation. When populated, the card renders a selectable option list and the chosen option's submit_text (or free-form user text) is returned as AssistantConfirmationResponse.answer_text. |
| `targets` | `array<AssistantConfirmationRequestTarget>` | Everything the confirmed action will change, so the console can render "Update 2 apps" and one badge per app. Empty for legacy single-target cards. |
| `tool` | string | Name of the tool call the agent paused on (e.g. "update_app"), for the card header. Unset for pure questions. |

### `AssistantConfirmationRequestTarget` fields

| Field | Type | Description |
|---|---|---|
| `action` | string | The action, e.g. `CREATE`, `UPDATE`, `DELETE`, `COPY`, `LINK`. |
| `displayName` | string | Display name of the resource or app, for the card. |
| `resource` | string | The resource that will change, as a full resource name. |
| `targetApp` | string | The app the resource belongs to, or empty for a location-scoped action such as creating an app. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `AssistantConfirmationResponse` fields

| Field | Type | Description |
|---|---|---|
| `answerText` | string | The chosen option's submit_text, or free-form user text. The paused action is cancelled and the text is handed to the agent to act on. In `v1beta`, mutually exclusive with `confirmed` (proto `oneof response`; set at most one; not confirmed for `v1`; see Notes). |
| `confirmationId` | string | The AssistantConfirmationRequest.confirmation_id being answered. |
| `confirmed` | boolean | Binary answer: true approves the paused action, false declines it. In `v1beta`, mutually exclusive with `answerText` (proto `oneof response`; set at most one; not confirmed for `v1`; see Notes). |

### `AssistantMessage` fields

| Field | Type | Description |
|---|---|---|
| `attachedGcsUris` | `array<string>` | Optional. Cloud Storage URIs for files uploaded by the user during this turn. This allows attachments to be persisted and rendered in the session history UI. Example: "gs://cxas-transient-uploads/uuid/prd.pdf" |
| `chunks` | `array<AssistantChunk>` | Optional. Content of the message as chunks. |
| `eventTime` | string (google-datetime) | Required. Timestamp when the message was sent or received. |
| `role` | string | Required. Role within the conversation "user" or "model". |

### `AssistantOutput` fields

| Field | Type | Description |
|---|---|---|
| `message` | AssistantMessage | Required. The response from the assistant agent. |
| `userResponseSuggestions` | UserResponseSuggestions | Output only. Suggested user responses from the assistant agent. |

### `AssistantSession` fields

| Field | Type | Description |
|---|---|---|
| `activeTurn` | ActiveTurnInfo | Output only. Attachment info for this session's currently running turn. Unset when no turn is running. |
| `artifacts` | `array<AssistantSessionArtifact>` | Output only. Document artifacts (e.g. generated TDDs in markdown) produced by the assistant in this session. Pointers only; the file content lives in the customer's Cloud Storage bucket. |
| `createTime` | string (google-datetime) | Output only. The time the assistant session was created. |
| `displayName` | string | Optional. The display name of the assistant session. |
| `messages` | `array<AssistantMessage>` | Optional. History of messages in the session. |
| `name` | string | Required. Identifier. The unique identifier of the session. Format: `projects/{project}/locations/{location}/apps/{app}/assistantSessions/{session}` |
| `requestor` | string | Output only. The user who initiated the session. |
| `sessionCheckpoint` | SessionCheckpoint | Output only. Session checkpoint containing user intent and rolling history summary. |
| `state` | string enum | Output only. The status of the assistant session. Values: `ASSISTANT_SESSION_STATE_UNSPECIFIED`, `PROCESSING`, `IDLE`, `PENDING_REVIEW`. |
| `touchedApps` | `array<string>` | Output only. Apps this session has targeted or changed (project-scoped sessions only), for history tags. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `updateTime` | string (google-datetime) | Output only. The time the assistant session was last updated. |
| `userResponseSuggestions` | UserResponseSuggestions | Output only. Suggested user responses from the assistant agent. |

### `AssistantSessionArtifact` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. When the artifact was persisted. |
| `displayName` | string | Output only. The file name shown to the user, e.g. "hotel_booking_tdd.md". |
| `gcsUri` | string | Output only. The Cloud Storage object holding the artifact content. Example: "gs://{project}-agent-assist-artifacts/agent-assist-generated/1_tdd.md" |
| `id` | string | Output only. The unique identifier of the artifact within the session. |
| `mimeType` | string | Output only. The IANA media type of the artifact content, e.g. "text/markdown". |
| `turnIndex` | integer (int32) | Output only. Index of the message in \[AssistantSession.messages\] whose turn produced the artifact, for placing the artifact chip when history is restored. |

### `AssistantSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `candidateType` | string | Rule-table candidate type in kebab-case (e.g. "resume-pending-review"), for metrics. |
| `icon` | string enum | Icon hint for the chip. Values: `ICON_UNSPECIFIED`, `RESUME`, `BUILD`, `EVALUATE`, `DEPLOY`, `EXPLORE`, `FIX`. |
| `label` | string | Chip label shown to the user (at most 60 characters). |
| `loadSession` | AssistantSuggestionLoadSession | Open an existing assistant session. In `v1beta`, mutually exclusive with `seedPrompt`, `sendMessage` (proto `oneof action`; set at most one; not confirmed for `v1`; see Notes). |
| `rationale` | string | Optional short explanation of why this suggestion is shown (tooltip / rationale popover). |
| `seedPrompt` | string | Prefill the composer with this text; the user reviews and sends. In `v1beta`, mutually exclusive with `loadSession`, `sendMessage` (proto `oneof action`; set at most one; not confirmed for `v1`; see Notes). |
| `sendMessage` | string | Prefill the composer with this text and submit immediately. Only used for quick-reply chips inside an active onboarding conversation. In `v1beta`, mutually exclusive with `seedPrompt`, `loadSession` (proto `oneof action`; set at most one; not confirmed for `v1`; see Notes). |
| `source` | string enum | How this suggestion was produced. Values: `SOURCE_UNSPECIFIED`, `RULE`, `LLM_RANKED`. |
| `suggestionId` | string | Stable identifier for this suggestion, round-tripped by clients in interaction logging. |

### `AssistantSuggestionLoadSession` fields

| Field | Type | Description |
|---|---|---|
| `assistantSessionId` | string | Identifier of the assistant session to open (the final segment of the AssistantSession resource name). |

### `AudioProcessingConfig` fields

| Field | Type | Description |
|---|---|---|
| `ambientSoundConfig` | AmbientSoundConfig | Optional. Configuration for the ambient sound to be played with the synthesized agent response, to enhance the naturalness of the conversation. |
| `bargeInConfig` | BargeInConfig | Optional. Configures the agent behavior for the user barge-in activities. |
| `customVoiceSamples` | `array<CustomVoiceSample>` | Optional. Configures custom voice samples for voice cloning. |
| `inactivityTimeout` | string (google-duration) | Optional. The duration of user inactivity (no speech or interaction) before the agent prompts the user for reengagement. If not set, the agent will not prompt the user for reengagement. |
| `synthesizeSpeechConfigs` | `map<string, SynthesizeSpeechConfig>` | Optional. Configuration of how the agent response should be synthesized, mapping from the language code to SynthesizeSpeechConfig. If the configuration for the specified language code is not found, the configuration for the root language code will be used. For example, if the map contains "en-us" and "en", and the specified language code is "en-gb", then "en" configuration will be used. Note: Language code is case-insensitive. |

### `AudioRecordingConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsBucket` | string | Optional. The Cloud Storage (https://cloud.google.com/storage) bucket to store the session audio recordings. The URI must start with "gs://". Please choose a bucket location that meets your data residency requirements. Note: If the Cloud Storage bucket is in a different project from the app, you should grant `storage.objects.create` permission to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. |
| `gcsPathPrefix` | string | Optional. The Cloud Storage path prefix for audio recordings. This prefix can include the following placeholders, which will be dynamically substituted at serving time: - $project: project ID - $location: app location - $app: app ID - $date: session date in YYYY-MM-DD format - $session: session ID If the path prefix is not specified, the default prefix `$project/$location/$app/$date/$session/` will be used. |

### `BargeInConfig` fields

| Field | Type | Description |
|---|---|---|
| `bargeInAwareness` | boolean | Optional. If enabled, the agent will adapt its next response based on the assumption that the user hasn't heard the full preceding agent message. This should not be used in scenarios where agent responses are displayed visually. |
| `disableBargeIn` | boolean | Optional. Deprecated: `disable_barge_in` is deprecated in favor of `disable_barge_in_control` in ChannelProfile. Disables user barge-in while the agent is speaking. If true, user input during agent response playback will be ignored. |

### `BatchDeleteConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<string>` | Required. The resource names of the conversations to delete. |

### `BatchDeleteConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `deletedConversations` | `array<string>` | The list of conversations that were successfully deleted. |
| `errorMessages` | `array<string>` | Optional. A list of error messages associated with conversations that failed to be deleted. |
| `failedConversations` | `array<string>` | The list of conversations that failed to be deleted. |

### `BearerTokenConfig` fields

| Field | Type | Description |
|---|---|---|
| `token` | string | Required. The bearer token. Must be in the format `$context.variables.<name_of_variable>`. |

### `BigQueryExportSettings` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Optional. The BigQuery \*\*dataset ID\*\* to export the data to. |
| `enabled` | boolean | Optional. Indicates whether the BigQuery export is enabled. |
| `project` | string | Optional. The \*\*project ID\*\* of the BigQuery dataset to export the data to. Note: If the BigQuery dataset is in a different project from the app, you should grant `roles/bigquery.admin` role to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. |

### `Blob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. Raw bytes of the blob. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `Callback` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Human-readable description of the callback. |
| `disabled` | boolean | Optional. Whether the callback is disabled. Disabled callbacks are ignored by the agent. |
| `proactiveExecutionEnabled` | boolean | Optional. If enabled, the callback will also be executed on intermediate model outputs. This setting only affects after model callback. \*\*ENABLE WITH CAUTION\*\*. Typically after model callback only needs to be executed after receiving all model responses. Enabling proactive execution may have negative implication on the execution cost and latency, and should only be enabled in rare situations. |
| `pythonCode` | string | Required. The python code to execute for the callback. |

### `CancelAssistantTurnRequest` fields

| Field | Type | Description |
|---|---|---|
| `turnId` | string | Optional. The turn to cancel; empty cancels whichever turn is running. A cancel naming a turn that is no longer the running one is a no-op. |

### `CancelAssistantTurnResponse` fields

| Field | Type | Description |
|---|---|---|
| `cancelled` | boolean | Whether an in-flight turn was found and asked to stop (directly on this task, or through an epoch preemption for a turn hosted elsewhere). |

### `Changelog` fields

| Field | Type | Description |
|---|---|---|
| `action` | string | Output only. The action that was performed on the resource. |
| `author` | string | Output only. Email address of the change author. |
| `createTime` | string (google-datetime) | Output only. The time when the change was made. |
| `dependentResources` | `array<map<string, any>>` | Output only. The dependent resources that were changed. |
| `description` | string | Output only. Description of the change. which typically captures the changed fields in the resource. |
| `displayName` | string | Output only. Display name of the change. It typically should be the display name of the resource that was changed. |
| `name` | string | Identifier. The unique identifier of the changelog. Format: `projects/{project}/locations/{location}/apps/{app}/changelogs/{changelog}` |
| `newResource` | `map<string, any>` | Output only. The new resource after the change. |
| `originalResource` | `map<string, any>` | Output only. The original resource before the change. |
| `resource` | string | Output only. The resource that was changed. |
| `resourceType` | string | Output only. The type of the resource that was changed. |
| `sequenceNumber` | string (int64) | Output only. The monotonically increasing sequence number of the changelog. |

### `ChannelProfile` fields

| Field | Type | Description |
|---|---|---|
| `channelType` | string enum | Optional. The type of the channel profile. Values: `UNKNOWN`, `WEB_UI`, `API`, `TWILIO`, `GOOGLE_TELEPHONY_PLATFORM`, `CONTACT_CENTER_AS_A_SERVICE`, `CONTACT_CENTER_AS_A_SERVICE_CHAT`, `FIVE9`, `CONTACT_CENTER_INTEGRATION`, `WHATSAPP`, `INSTAGRAM`. |
| `disableBargeInControl` | boolean | Optional. Whether to disable user barge-in control in the conversation. - \*\*true\*\*: User interruptions are disabled while the agent is speaking. - \*\*false\*\*: The agent retains automatic control over when the user can interrupt. |
| `disableDtmf` | boolean | Optional. Whether to disable DTMF (dual-tone multi-frequency). |
| `instagramConfig` | ChannelProfileInstagramConfig | Optional. Configuration specific to Instagram deployments. |
| `noiseSuppressionLevel` | string | Optional. The noise suppression level of the channel profile. Available values are "low", "moderate", "high", "very_high". |
| `personaProperty` | ChannelProfilePersonaProperty | Optional. The persona property of the channel profile. |
| `profileId` | string | Optional. The unique identifier of the channel profile. |
| `webWidgetConfig` | ChannelProfileWebWidgetConfig | Optional. The configuration for the web widget. |
| `whatsappConfig` | ChannelProfileWhatsAppConfig | Optional. Configuration specific to WhatsApp deployments. |

### `ChannelProfileInstagramConfig` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. The description of the Meta business page or profile. |
| `displayName` | string | Output only. The fetched Meta business page name. |
| `instagramAccountId` | string | Required. The Instagram Account ID. |
| `thumbnailUrl` | string | Output only. The fetched Meta business profile thumbnail URL. |

### `ChannelProfilePersonaProperty` fields

| Field | Type | Description |
|---|---|---|
| `persona` | string enum | Optional. The persona of the channel. Values: `UNKNOWN`, `CONCISE`, `CHATTY`. |

### `ChannelProfileWebWidgetConfig` fields

| Field | Type | Description |
|---|---|---|
| `modality` | string enum | Optional. The modality of the web widget. Values: `MODALITY_UNSPECIFIED`, `CHAT_AND_VOICE`, `VOICE_ONLY`, `CHAT_ONLY`, `CHAT_VOICE_AND_VIDEO`. |
| `securitySettings` | ChannelProfileWebWidgetConfigSecuritySettings | Optional. The security settings of the web widget. |
| `theme` | string enum | Optional. The theme of the web widget. Values: `THEME_UNSPECIFIED`, `LIGHT`, `DARK`. |
| `webWidgetTitle` | string | Optional. The title of the web widget. |

### `ChannelProfileWebWidgetConfigSecuritySettings` fields

| Field | Type | Description |
|---|---|---|
| `allowedOrigins` | `array<string>` | Optional. The origins that are allowed to host the web widget. An origin is defined by RFC 6454. If empty, all origins are allowed. A maximum of 100 origins is allowed. Example: "https://example.com" |
| `enableOriginCheck` | boolean | Optional. Indicates whether origin check for the web widget is enabled. If `true`, the web widget will check the origin of the website that loads the web widget and only allow it to be loaded in the same origin or any of the allowed origins. |
| `enablePublicAccess` | boolean | Optional. Indicates whether public access to the web widget is enabled. If `true`, the web widget will be publicly accessible. If `false`, the web widget must be integrated with your own authentication and authorization system to return valid credentials for accessing the CES agent. |
| `enableRecaptcha` | boolean | Optional. Indicates whether reCAPTCHA verification for the web widget is enabled. |

### `ChannelProfileWhatsAppConfig` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. The description of the Meta business page or profile. |
| `displayName` | string | Output only. The fetched Meta business page name. |
| `phoneNumber` | string | Optional. The phone number in E.164 format. |
| `phoneNumberId` | string | Required. The Meta phone number ID. |
| `thumbnailUrl` | string | Output only. The fetched Meta business profile thumbnail URL. |
| `wabaId` | string | Required. The WhatsApp Business Account ID. |

### `ChatAiAssistantRequest` fields

| Field | Type | Description |
|---|---|---|
| `assistantSession` | string | Required. The assistant session to be used to run the assistant. Format: `projects/{project}/locations/{location}/apps/{app}/assistantSessions/{assistant_session}` |
| `attachedGcsUris` | `array<string>` | Optional. Cloud Storage URIs for files uploaded by the user during this turn. Example: "gs://cxas-transient-uploads/uuid/prd.pdf" |
| `contextToken` | string | Optional. Opaque onboarding context token returned by SessionService.GenerateOnboardingSuggestions. When set and still fresh, the server reuses the onboarding snapshot computed for the zero state instead of recomputing it for the first conversation turn. |
| `message` | string | Required. The message to send to the assistant agent. |

### `ChatAiAssistantResponse` fields

| Field | Type | Description |
|---|---|---|
| `eventId` | string | Unique identifier for the event. |
| `eventTime` | string (google-datetime) | Timestamp when the event occurred. |
| `sessionCheckpoint` | SessionCheckpoint | Session checkpoint/compaction recap event containing user intent and rolling summary. Mutually exclusive with `textChunk`, `statusMessage` (proto `oneof event`; set at most one; see Notes). |
| `statusMessage` | string | Simple status update Mutually exclusive with `textChunk`, `sessionCheckpoint` (proto `oneof event`; set at most one; see Notes). |
| `textChunk` | string | Text Token (for streaming Gemini responses word-by-word) Mutually exclusive with `statusMessage`, `sessionCheckpoint` (proto `oneof event`; set at most one; see Notes). |
| `uiEvent` | UiEvent | Optional. UI event payload. |

### `Chunk` fields

| Field | Type | Description |
|---|---|---|
| `agentTransfer` | AgentTransfer | Optional. Agent transfer event. Mutually exclusive with `text`, `transcript`, `blob`, `payload`, `image`, `toolCall`, `toolResponse`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `blob` | Blob | Optional. Blob data. Mutually exclusive with `text`, `transcript`, `payload`, `image`, `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `defaultVariables` | `map<string, any>` | A struct represents default variables at the start of the conversation, keyed by variable names. Mutually exclusive with `text`, `transcript`, `blob`, `payload`, `image`, `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables` (proto `oneof data`; set at most one; see Notes). |
| `image` | Image | Optional. Image data. Mutually exclusive with `text`, `transcript`, `blob`, `payload`, `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `payload` | `map<string, any>` | Optional. Custom payload data. Mutually exclusive with `text`, `transcript`, `blob`, `image`, `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `text` | string | Optional. Text data. Mutually exclusive with `transcript`, `blob`, `payload`, `image`, `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `toolCall` | ToolCall | Optional. Tool execution request. Mutually exclusive with `text`, `transcript`, `blob`, `payload`, `image`, `toolResponse`, `agentTransfer`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `toolResponse` | ToolResponse | Optional. Tool execution response. Mutually exclusive with `text`, `transcript`, `blob`, `payload`, `image`, `toolCall`, `agentTransfer`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `transcript` | string | Optional. Transcript associated with the audio. Mutually exclusive with `text`, `blob`, `payload`, `image`, `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |
| `updatedVariables` | `map<string, any>` | A struct represents variables that were updated in the conversation, keyed by variable names. Mutually exclusive with `text`, `transcript`, `blob`, `payload`, `image`, `toolCall`, `toolResponse`, `agentTransfer`, `defaultVariables` (proto `oneof data`; set at most one; see Notes). |

### `Citations` fields

| Field | Type | Description |
|---|---|---|
| `citedChunks` | `array<CitationsCitedChunk>` | List of cited pieces of information. |
| `inlineCitations` | `array<CitationsInlineCitation>` | Optional. List of inline citations in the agent response. |

### `CitationsCitedChunk` fields

| Field | Type | Description |
|---|---|---|
| `requiresAttribution` | boolean | Whether this citation requires attribution to be shown to the end users. |
| `text` | string | Text used for citation. |
| `title` | string | Title of the cited document. |
| `uri` | string | URI used for citation. |

### `CitationsInlineCitation` fields

| Field | Type | Description |
|---|---|---|
| `citedChunkIndices` | `array<integer (int32)>` | The indices of the cited chunks that back this text segment. Indices refer to the elements in `cited_chunks`. |
| `endIndex` | integer (int32) | The ending index (in bytes) of the text segment in the agent response. |
| `startIndex` | integer (int32) | The starting index (in bytes) of the text segment in the agent response. |

### `ClientCertificateSettings` fields

| Field | Type | Description |
|---|---|---|
| `passphrase` | string | Optional. The name of the SecretManager secret version resource storing the passphrase to decrypt the private key. Should be left unset if the private key is not encrypted. Format: `projects/{project}/secrets/{secret}/versions/{version}` |
| `privateKey` | string | Required. The name of the SecretManager secret version resource storing the private key encoded in PEM format. Format: `projects/{project}/secrets/{secret}/versions/{version}` |
| `tlsCertificate` | string | Required. The TLS certificate encoded in PEM format. This string must include the begin header and end footer lines. |

### `ClientFunction` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The function description. |
| `name` | string | Required. The function name. |
| `parameters` | Schema | Optional. The schema of the function parameters. |
| `response` | Schema | Optional. The schema of the function response. |

### `CloudLoggingSettings` fields

| Field | Type | Description |
|---|---|---|
| `enableCloudLogging` | boolean | Optional. Whether to enable Cloud Logging for the sessions. |

### `CodeBlock` fields

| Field | Type | Description |
|---|---|---|
| `pythonCode` | string | Required. Python code which will be invoked in tool fake mode. Expected Python function signature - To catch all tool calls: def fake_tool_call(tool: Tool, input: dict\[str, Any\], callback_context: CallbackContext) -> Optional\[dict\[str, Any\]\]: To catch a specific tool call: def fake\_{tool_id}(tool: Tool, input: dict\[str, Any\], callback_context: CallbackContext) -> Optional\[dict\[str, Any\]\]: If the function returns None, the real tool will be invoked instead. |

### `ConnectorTool` fields

| Field | Type | Description |
|---|---|---|
| `action` | Action | Required. Action for the tool to use. |
| `authConfig` | EndUserAuthConfig | Optional. Configures how authentication is handled in Integration Connectors. By default, an admin authentication is passed in the Integration Connectors API requests. You can override it with a different end-user authentication config. \*\*Note\*\*: The Connection must have authentication override enabled in order to specify an EUC configuration here - otherwise, the ConnectorTool creation will fail. See https://cloud.google.com/application-integration/docs/configure-connectors-task#configure-authentication-override for details. |
| `connection` | string | Required. The full resource name of the referenced Integration Connectors Connection. Format: `projects/{project}/locations/{location}/connections/{connection}` |
| `description` | string | Optional. The description of the tool that can be used by the Agent to decide whether to call this ConnectorTool. |
| `name` | string | Optional. The name of the tool that can be used by the Agent to decide whether to call this ConnectorTool. |

### `ConnectorToolset` fields

| Field | Type | Description |
|---|---|---|
| `authConfig` | EndUserAuthConfig | Optional. Configures how authentication is handled in Integration Connectors. By default, an admin authentication is passed in the Integration Connectors API requests. You can override it with a different end-user authentication config. \*\*Note\*\*: The Connection must have authentication override enabled in order to specify an EUC configuration here - otherwise, the Toolset creation will fail. See: https://cloud.google.com/application-integration/docs/configure-connectors-task#configure-authentication-override |
| `connection` | string | Required. The full resource name of the referenced Integration Connectors Connection. Format: `projects/{project}/locations/{location}/connections/{connection}` |
| `connectorActions` | `array<Action>` | Required. The list of connector actions/entity operations to generate tools for. |

### `Conversation` fields

| Field | Type | Description |
|---|---|---|
| `appVersion` | string | Output only. The version of the app used for processing the conversation. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` |
| `channelType` | string enum | DEPRECATED. Please use input_types instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `inputTypes` (`input_types` in the description). Values: `CHANNEL_TYPE_UNSPECIFIED`, `TEXT`, `AUDIO`, `MULTIMODAL`. |
| `deployment` | string | Output only. The deployment of the app used for processing the conversation. Format: `projects/{project}/locations/{location}/apps/{app}/deployments/{deployment}` |
| `endTime` | string (google-datetime) | Output only. Timestamp when the conversation was completed. |
| `entryAgent` | string | Output only. The agent that initially handles the conversation. If not specified, the conversation is handled by the root agent. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `inputTypes` | `array<string enum>` | Output only. The input types of the conversation. Values: `INPUT_TYPE_UNSPECIFIED`, `INPUT_TYPE_TEXT`, `INPUT_TYPE_EVENT`, `INPUT_TYPE_AUDIO`, `INPUT_TYPE_IMAGE`, `INPUT_TYPE_BLOB`, `INPUT_TYPE_TOOL_RESPONSE`, `INPUT_TYPE_VARIABLES`. |
| `languageCode` | string | Output only. The language code of the conversation. |
| `messages` | `array<Message>` | Deprecated. Use turns instead. |
| `name` | string | Identifier. The unique identifier of the conversation. Format: `projects/{project}/locations/{location}/apps/{app}/conversations/{conversation}` |
| `source` | string enum | Output only. Indicate the source of the conversation. Values: `SOURCE_UNSPECIFIED`, `LIVE`, `SIMULATOR`, `EVAL`, `AGENT_TOOL`. |
| `startTime` | string (google-datetime) | Output only. Timestamp when the conversation was created. |
| `turnCount` | integer (int32) | Output only. The number of turns in the conversation. |
| `turns` | `array<ConversationTurn>` | Required. The turns in the conversation. |

### `ConversationLoggingSettings` fields

| Field | Type | Description |
|---|---|---|
| `disableConversationLogging` | boolean | Optional. Whether to disable conversation logging for the sessions. |
| `retentionWindow` | string (google-duration) | Optional. Controls the retention window for the conversation. If not set, the conversation will be retained for 365 days. |

### `ConversationTurn` fields

| Field | Type | Description |
|---|---|---|
| `messages` | `array<Message>` | Optional. List of messages in the conversation turn, including user input, agent responses and intermediate events during the processing. |
| `rootSpan` | Span | Optional. The root span of the action processing. |
| `userIntendedText` | string | Optional. The intended ground-truth text from the Simulated Caller (Polysynth). Only populated when word error rate metrics are enabled. |

### `CreateAssistantSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `assistantSessionId` | string | Optional. The ID to use for the assistant session, which will become the final component of the assistant session's resource name. If not provided, a unique ID will be automatically assigned for the assistant session. |
| `assistantSessionMessages` | `array<AssistantMessage>` | Optional. The messages to seed the assistant session with. |

### `CustomVoiceSample` fields

| Field | Type | Description |
|---|---|---|
| `consentAudioGcsUri` | string | Optional. Consent audio for voice cloning. |
| `name` | string | Optional. The user-defined name for the custom voice sample. |
| `previewAudioContent` | string (byte) | Output only. Synthesized preview audio for custom voice, formatted as canonical WAV (LINEAR16, 24kHz, 16-bit, mono). |
| `previewText` | string | Optional. Text for synthesizing preview audio for custom voice. |
| `voiceInstruction` | string | Optional. Natural language instructions for voice style, tone, pacing, or pronunciation. |
| `voiceInstructionMode` | string enum | Optional. Instruction mode for the voice sample. If unspecified, defaults to NO_INSTRUCTION. Values: `VOICE_INSTRUCTION_MODE_UNSPECIFIED`, `NO_INSTRUCTION`, `GENERATE_INSTRUCTION`, `CUSTOM_INSTRUCTION`. `VOICE_INSTRUCTION_MODE_UNSPECIFIED` defaults to `NO_INSTRUCTION`. |
| `voiceSampleGcsUri` | string | Optional. The Cloud Storage URI to the audio sample for voice cloning. The audio sample should be a mono-channel, 24kHz WAV file. |
| `warnings` | `array<CustomVoiceSampleWarning>` | Output only. Warning messages encountered during voice clone processing (e.g. low audio level). |

### `CustomVoiceSampleWarning` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | Output only. A human-readable description of the warning. |
| `type` | string enum | Output only. The type of the warning. Values: `WARNING_TYPE_UNSPECIFIED`, `LOW_AUDIO_LEVEL`. |

### `DashboardSettings` fields

| Field | Type | Description |
|---|---|---|
| `defaultDashboard` | string | Optional. The resource name of the default Contact Center Insights dashboard associated with the app. This is the dashboard that will be displayed when users navigate to the Monitoring view for the app. Format: `projects/{project}/locations/{location}/dashboards/{dashboard}` |

### `DataStore` fields

| Field | Type | Description |
|---|---|---|
| `connectorConfig` | DataStoreConnectorConfig | Output only. The connector config for the data store connection. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the data store was created. |
| `displayName` | string | Output only. The display name of the data store. |
| `documentProcessingMode` | string enum | Output only. The document processing mode for the data store connection. Only set for PUBLIC_WEB and UNSTRUCTURED data stores. Values: `DOCUMENT_PROCESSING_MODE_UNSPECIFIED`, `DOCUMENTS`, `CHUNKS`. |
| `name` | string | Required. Full resource name of the DataStore. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `type` | string enum | Output only. The type of the data store. This field is readonly and populated by the server. Values: `DATA_STORE_TYPE_UNSPECIFIED`, `PUBLIC_WEB`, `UNSTRUCTURED`, `FAQ`, `CONNECTOR`. |

### `DataStoreConnectorConfig` fields

| Field | Type | Description |
|---|---|---|
| `collection` | string | Resource name of the collection the data store belongs to. |
| `collectionDisplayName` | string | Display name of the collection the data store belongs to. |
| `dataSource` | string | The name of the data source. Example: `salesforce`, `jira`, `confluence`, `bigquery`. |

### `DataStoreSettings` fields

| Field | Type | Description |
|---|---|---|
| `engines` | `array<DataStoreSettingsEngine>` | Output only. The engines for the app. |

### `DataStoreSettingsEngine` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Output only. The resource name of the engine. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `type` | string enum | Output only. The type of the engine. Values: `TYPE_UNSPECIFIED`, `ENGINE_TYPE_SEARCH`, `ENGINE_TYPE_CHAT`. |

### `DataStoreTool` fields

| Field | Type | Description |
|---|---|---|
| `boostSpecs` | `array<DataStoreToolBoostSpecs>` | Optional. Boost specification to boost certain documents. |
| `dataStoreSource` | DataStoreToolDataStoreSource | Optional. Search within a single specific DataStore. Mutually exclusive with `engineSource` (proto `oneof search_source`; set at most one; see Notes). |
| `description` | string | Optional. The tool description. |
| `engineSource` | DataStoreToolEngineSource | Optional. Search within an Engine (potentially across multiple DataStores). Mutually exclusive with `dataStoreSource` (proto `oneof search_source`; set at most one; see Notes). |
| `filterParameterBehavior` | string enum | Optional. The filter parameter behavior. Values: `FILTER_PARAMETER_BEHAVIOR_UNSPECIFIED`, `ALWAYS_INCLUDE`, `NEVER_INCLUDE`. |
| `modalityConfigs` | `array<DataStoreToolModalityConfig>` | Optional. The modality configs for the data store. |
| `name` | string | Required. The data store tool name. |

### `DataStoreToolBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<DataStoreToolBoostSpecConditionBoostSpec>` | Required. A list of boosting specifications. |

### `DataStoreToolBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Optional. Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the suggestions a big promotion. However, it does not necessarily mean that the top result will be a boosted suggestion. Setting to -1.0 gives the suggestions a big demotion. However, other suggestions that are relevant might still be shown. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `boostControlSpec` | DataStoreToolBoostSpecConditionBoostSpecBoostControlSpec | Optional. Complex specification for custom ranking based on customer defined attribute value. |
| `condition` | string | Required. An expression which specifies a boost condition. The syntax is the same as filter expression syntax. Currently, the only supported condition is a list of BCP-47 lang codes. Example: To boost suggestions in languages en or fr: (lang_code: ANY("en", "fr")) |

### `DataStoreToolBoostSpecConditionBoostSpecBoostControlSpec` fields

| Field | Type | Description |
|---|---|---|
| `attributeType` | string enum | Optional. The attribute type to be used to determine the boost amount. The attribute value can be derived from the field value of the specified field_name. In the case of numerical it is straightforward i.e. attribute_value = numerical_field_value. In the case of freshness however, attribute_value = (time.now() - datetime_field_value). Values: `ATTRIBUTE_TYPE_UNSPECIFIED`, `NUMERICAL`, `FRESHNESS`. |
| `controlPoints` | `array<DataStoreToolBoostSpecConditionBoostSpecBoostControlSpecControlPoint>` | Optional. The control points used to define the curve. The monotonic function (defined through the interpolation_type above) passes through the control points listed here. |
| `fieldName` | string | Optional. The name of the field whose value will be used to determine the boost amount. |
| `interpolationType` | string enum | Optional. The interpolation type to be applied to connect the control points listed below. Values: `INTERPOLATION_TYPE_UNSPECIFIED`, `LINEAR`. |

### `DataStoreToolBoostSpecConditionBoostSpecBoostControlSpecControlPoint` fields

| Field | Type | Description |
|---|---|---|
| `attributeValue` | string | Optional. Can be one of: 1. The numerical field value. 2. The duration spec for freshness: The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `5D`, `3DT12H30M` or `T24H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes). |
| `boostAmount` | number (float) | Optional. The value between -1 to 1 by which to boost the score if the attribute_value evaluates to the value specified above. |

### `DataStoreToolBoostSpecs` fields

| Field | Type | Description |
|---|---|---|
| `dataStores` | `array<string>` | Required. The Data Store where the boosting configuration is applied. Full resource name of DataStore, such as projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}. |
| `spec` | `array<DataStoreToolBoostSpec>` | Required. A list of boosting specifications. |

### `DataStoreToolDataStoreSource` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | DataStore | Optional. The data store. |
| `filter` | string | Optional. Filter specification for the DataStore. See: https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata |

### `DataStoreToolEngineSource` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreSources` | `array<DataStoreToolDataStoreSource>` | Optional. Use to target specific DataStores within the Engine. If empty, the search applies to all DataStores associated with the Engine. |
| `engine` | string | Required. Full resource name of the Engine. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `filter` | string | Optional. A filter applied to the search across the Engine. Not relevant and not used if 'data_store_sources' is provided. See: https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata |

### `DataStoreToolGroundingConfig` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Whether grounding is disabled. |
| `groundingLevel` | number (float) | Optional. The groundedness threshold of the answer based on the retrieved sources. The value has a configurable range of \[1, 5\]. The level is used to threshold the groundedness of the answer, meaning that all responses with a groundedness score below the threshold will fall back to returning relevant snippets only. For example, a level of 3 means that the groundedness score must be 3 or higher for the response to be returned. |

### `DataStoreToolModalityConfig` fields

| Field | Type | Description |
|---|---|---|
| `groundingConfig` | DataStoreToolGroundingConfig | Optional. The grounding configuration. |
| `modalityType` | string enum | Required. The modality type. Values: `MODALITY_TYPE_UNSPECIFIED`, `TEXT`, `AUDIO`. |
| `rewriterConfig` | DataStoreToolRewriterConfig | Optional. The rewriter config. |
| `snippetsConfig` | DataStoreToolSnippetsConfig | Optional. The snippets configuration. |
| `summarizationConfig` | DataStoreToolSummarizationConfig | Optional. The summarization config. |

### `DataStoreToolRewriterConfig` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Whether the rewriter is disabled. |
| `modelSettings` | ModelSettings | Required. Configurations for the LLM model. |
| `prompt` | string | Optional. The prompt definition. If not set, default prompt will be used. |

### `DataStoreToolSnippetsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableSnippets` | boolean | Optional. Whether snippets are enabled. |
| `maxSnippets` | integer (int32) | Optional. Number of snippets to return per query. If unset, returns all snippets from the service by default. |

### `DataStoreToolSummarizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Whether summarization is disabled. |
| `modelSettings` | ModelSettings | Optional. Configurations for the LLM model. |
| `prompt` | string | Optional. The prompt definition. If not set, default prompt will be used. |

### `DeployChannelResponse` fields

| Field | Type | Description |
|---|---|---|
| `deployment` | Deployment | The created deployment. |

### `Deployment` fields

| Field | Type | Description |
|---|---|---|
| `agentRegistryDeployment` | AgentRegistryDeployment | Optional. Configuration for deploying this deployment to Agent Registry. If present, this deployment will be published to Agent Registry. |
| `appVersion` | string | Optional. The resource name of the app version to deploy. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` Use `projects/{project}/locations/{location}/apps/{app}/versions/-` to use the draft app. |
| `channelProfile` | ChannelProfile | Required. The channel profile used in the deployment. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this deployment was created. |
| `displayName` | string | Required. Display name of the deployment. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `experimentConfig` | ExperimentConfig | Optional. Experiment configuration for the deployment. |
| `instagramCredentials` | InstagramCredentials | Optional. Input only. Ephemeral Instagram credentials required when configuring a Instagram channel profile. |
| `modality` | string enum | Optional. The modality of the deployment. Note: Deployment-level modality override is gated behind an allowlist. Contact the CXAS team to enable this field. Values: `MODALITY_UNSPECIFIED`, `MODALITY_TEXT`, `MODALITY_VOICE`, `MODALITY_VIDEO`. |
| `modelSettings` | ModelSettings | Optional. Model settings for the deployment. Overrides model settings configured at the app/agent levels. Note: Deployment-level model settings override is gated behind an allowlist. Contact the CXAS team to enable this field. |
| `name` | string | Identifier. The resource name of the deployment. Format: `projects/{project}/locations/{location}/apps/{app}/deployments/{deployment}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this deployment was last updated. |
| `whatsappCredentials` | WhatsAppCredentials | Optional. Input only. Ephemeral WhatsApp credentials required when configuring a WhatsApp channel profile. |

### `EndSession` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | `map<string, any>` | Optional. Provides additional information about the end session signal, such as the reason for ending the session. |

### `EndUserAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `oauth2AuthCodeConfig` | EndUserAuthConfigOauth2AuthCodeConfig | Oauth 2.0 Authorization Code authentication. Mutually exclusive with `oauth2JwtBearerConfig` (proto `oneof auth_config`; set at most one; see Notes). |
| `oauth2JwtBearerConfig` | EndUserAuthConfigOauth2JwtBearerConfig | JWT Profile Oauth 2.0 Authorization Grant authentication. Mutually exclusive with `oauth2AuthCodeConfig` (proto `oneof auth_config`; set at most one; see Notes). |

### `EndUserAuthConfigOauth2AuthCodeConfig` fields

| Field | Type | Description |
|---|---|---|
| `oauthToken` | string | Required. Oauth token parameter name to pass through. Must be in the format `$context.variables.<name_of_variable>`. |

### `EndUserAuthConfigOauth2JwtBearerConfig` fields

| Field | Type | Description |
|---|---|---|
| `clientKey` | string | Required. Client parameter name to pass through. Must be in the format `$context.variables.<name_of_variable>`. |
| `issuer` | string | Required. Issuer parameter name to pass through. Must be in the format `$context.variables.<name_of_variable>`. |
| `subject` | string | Required. Subject parameter name to pass through. Must be in the format `$context.variables.<name_of_variable>`. |

### `EndpointControlPolicy` fields

| Field | Type | Description |
|---|---|---|
| `allowedOrigins` | `array<string>` | Optional. The allowed HTTP(s) origins that tools in the App are able to directly call. The enforcement depends on the value of enforcement_scope and the VPC-SC status of the project. If a port number is not provided, all ports will be allowed. Otherwise, the port number must match exactly. For example, "https://example.com" will match "https://example.com:443" and any other port. "https://example.com:443" will only match "https://example.com:443". |
| `enforcementScope` | string enum | Optional. The scope in which this policy's allowed_origins list is enforced. Values: `ENFORCEMENT_SCOPE_UNSPECIFIED`, `VPCSC_ONLY`, `ALWAYS`. |

### `ErrorHandlingSettings` fields

| Field | Type | Description |
|---|---|---|
| `endSessionConfig` | ErrorHandlingSettingsEndSessionConfig | Optional. Configuration for ending the session in case of system errors (e.g. LLM errors). |
| `errorHandlingStrategy` | string enum | Optional. The strategy to use for error handling. Values: `ERROR_HANDLING_STRATEGY_UNSPECIFIED`, `NONE`, `FALLBACK_RESPONSE`, `END_SESSION`. |
| `fallbackResponseConfig` | ErrorHandlingSettingsFallbackResponseConfig | Optional. Configuration for handling fallback responses. |

### `ErrorHandlingSettingsEndSessionConfig` fields

| Field | Type | Description |
|---|---|---|
| `escalateSession` | boolean | Optional. Whether to escalate the session in EndSession. If session is escalated, metadata in EndSession will contain `session_escalated = true`. See https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/deploy/google-telephony-platform#transfer_a_call_to_a_human_agent for details. |

### `ErrorHandlingSettingsFallbackResponseConfig` fields

| Field | Type | Description |
|---|---|---|
| `customFallbackMessages` | `map<string, string>` | Optional. The fallback messages in case of system errors (e.g. LLM errors), mapped by supported language code (https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/reference/language). |
| `maxFallbackAttempts` | integer (int32) | Optional. The maximum number of fallback attempts to make before the agent emitting EndSession Signal. |

### `Evaluation` fields

| Field | Type | Description |
|---|---|---|
| `aggregatedMetrics` | AggregatedMetrics | Output only. The aggregated metrics for this evaluation across all runs. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the evaluation was created. |
| `createdBy` | string | Output only. The user who created the evaluation. |
| `description` | string | Optional. User-defined description of the evaluation. |
| `displayName` | string | Required. User-defined display name of the evaluation. Unique within an App. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `evaluationDatasets` | `array<string>` | Output only. List of evaluation datasets the evaluation belongs to. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationDatasets/{evaluationDataset}` |
| `evaluationMetricsConfigOverride` | EvaluationMetricsConfig | Optional. Overrides metrics config for this specific evaluation. |
| `evaluationMetricsThresholdOverride` | EvaluationMetricsThresholds | Optional. Overrides metrics thresholds for this specific evaluation. |
| `evaluationRuns` | `array<string>` | Output only. The EvaluationRuns that this Evaluation is associated with. |
| `golden` | EvaluationGolden | Optional. The golden steps to be evaluated. Mutually exclusive with `scenario` (proto `oneof inputs`; set at most one; see Notes). |
| `invalid` | boolean | Output only. Whether the evaluation is invalid. This can happen if an evaluation is referencing a tool, toolset, or agent that has since been deleted. |
| `lastCompletedResult` | EvaluationResult | Output only. The latest evaluation result for this evaluation. |
| `lastTenResults` | `array<EvaluationResult>` | Output only. The last 10 evaluation results for this evaluation. This is only populated if include_last_ten_results is set to true in the ListEvaluationsRequest or GetEvaluationRequest. |
| `lastUpdatedBy` | string | Output only. The user who last updated the evaluation. |
| `name` | string | Identifier. The unique identifier of this evaluation. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}` |
| `scenario` | EvaluationScenario | Optional. The config for a scenario. Mutually exclusive with `golden` (proto `oneof inputs`; set at most one; see Notes). |
| `tags` | `array<string>` | Optional. User defined tags to categorize the evaluation. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the evaluation was last updated. |

### `EvaluationConfig` fields

| Field | Type | Description |
|---|---|---|
| `evaluationChannel` | string enum | Optional. The channel to evaluate. Values: `EVALUATION_CHANNEL_UNSPECIFIED`, `TEXT`, `AUDIO`. |
| `inputAudioConfig` | InputAudioConfig | Optional. Configuration for processing the input audio. |
| `outputAudioConfig` | OutputAudioConfig | Optional. Configuration for generating the output audio. |
| `toolCallBehaviour` | string enum | Optional. Specifies whether the evaluation should use real tool calls or fake tools. Values: `EVALUATION_TOOL_CALL_BEHAVIOUR_UNSPECIFIED`, `REAL`, `FAKE`. |

### `EvaluationDataset` fields

| Field | Type | Description |
|---|---|---|
| `aggregatedMetrics` | AggregatedMetrics | Output only. The aggregated metrics for this evaluation dataset across all runs. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the evaluation dataset was created. |
| `createdBy` | string | Output only. The user who created the evaluation dataset. |
| `displayName` | string | Required. User-defined display name of the evaluation dataset. Unique within an App. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `evaluations` | `array<string>` | Optional. Evaluations that are included in this dataset. |
| `lastUpdatedBy` | string | Output only. The user who last updated the evaluation dataset. |
| `name` | string | Identifier. The unique identifier of this evaluation dataset. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationDatasets/{evaluationDataset}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the evaluation dataset was last updated. |

### `EvaluationErrorInfo` fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | Output only. The error message. |
| `errorType` | string enum | Output only. The type of error. Values: `ERROR_TYPE_UNSPECIFIED`, `RUNTIME_FAILURE`, `CONVERSATION_RETRIEVAL_FAILURE`, `METRIC_CALCULATION_FAILURE`, `EVALUATION_UPDATE_FAILURE`, `QUOTA_EXHAUSTED`, `USER_SIMULATION_FAILURE`. |
| `sessionId` | string | Output only. The session ID for the conversation that caused the error. |
| `userFacingErrorMessage` | string | Output only. The user facing error message. |

### `EvaluationExpectation` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the evaluation expectation was created. |
| `displayName` | string | Required. User-defined display name. Must be unique within the app. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `llmCriteria` | EvaluationExpectationLlmCriteria | Optional. Evaluation criteria based on an LLM prompt. |
| `name` | string | Identifier. The unique identifier of this evaluation expectation. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationExpectations/{evaluation_expectation}` |
| `tags` | `array<string>` | Optional. User-defined tags for expectations. Can be used to filter expectations. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the evaluation expectation was last updated. |

### `EvaluationExpectationLlmCriteria` fields

| Field | Type | Description |
|---|---|---|
| `prompt` | string | Required. The prompt/instructions provided to the LLM judge. |

### `EvaluationGolden` fields

| Field | Type | Description |
|---|---|---|
| `evaluationExpectations` | `array<string>` | Optional. The evaluation expectations to evaluate the replayed conversation against. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationExpectations/{evaluationExpectation}` |
| `turns` | `array<EvaluationGoldenTurn>` | Required. The golden turns required to replay a golden conversation. The maximum number of allowed turns is 100. |

### `EvaluationGoldenExpectation` fields

| Field | Type | Description |
|---|---|---|
| `agentResponse` | Message | Optional. Check that the agent responded with the correct response. The role "agent" is implied. Mutually exclusive with `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables`, `mockToolResponse`, `noToolCalls` (proto `oneof condition`; set at most one; see Notes). |
| `agentResponseHallucinationMetricsConfigOverride` | EvaluationMetricsConfigHallucinationMetricsConfig | Optional. Overrides for agent_response hallucination metrics. |
| `agentResponseSemanticSimilarityMetricsConfigOverride` | EvaluationMetricsConfigSemanticSimilarityMetricsConfig | Optional. Overrides for agent_response semantic similarity metrics. |
| `agentTransfer` | AgentTransfer | Optional. Check that the agent transferred the conversation to a different agent. Mutually exclusive with `toolCall`, `toolResponse`, `agentResponse`, `updatedVariables`, `mockToolResponse`, `noToolCalls` (proto `oneof condition`; set at most one; see Notes). |
| `comparisonType` | string enum | Optional. The comparison type to use for the expectation check. Values: `COMPARISON_TYPE_UNSPECIFIED`, `EQUALS`, `CONTAINS`, `SEMANTIC_SIMILARITY`. `COMPARISON_TYPE_UNSPECIFIED` defaults to `SEMANTIC_SIMILARITY`. |
| `expectationLevelMetricsThresholdsOverride` | EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsExpectationLevelMetricsThresholds | Optional. Overrides metrics at the step level. |
| `mockToolResponse` | ToolResponse | Optional. The tool response to mock, with the parameters of interest specified. Any parameters not specified will be hallucinated by the LLM. Mutually exclusive with `toolCall`, `toolResponse`, `agentResponse`, `agentTransfer`, `updatedVariables`, `noToolCalls` (proto `oneof condition`; set at most one; see Notes). |
| `noToolCalls` | boolean | Optional. Check that no tools were called during this turn. Mutually exclusive with `toolCall`, `toolResponse`, `agentResponse`, `agentTransfer`, `updatedVariables`, `mockToolResponse` (proto `oneof condition`; set at most one; see Notes). |
| `note` | string | Optional. A note for this requirement, useful in reporting when specific checks fail. E.g., "Check_Payment_Tool_Called". |
| `skipEvaluation` | boolean | Optional. If set to true, this specific expectation will not be evaluated. |
| `toolCall` | ToolCall | Optional. Check that a specific tool was called with the parameters. Mutually exclusive with `toolResponse`, `agentResponse`, `agentTransfer`, `updatedVariables`, `mockToolResponse`, `noToolCalls` (proto `oneof condition`; set at most one; see Notes). |
| `toolResponse` | ToolResponse | Optional. Check that a specific tool had the expected response. Mutually exclusive with `toolCall`, `agentResponse`, `agentTransfer`, `updatedVariables`, `mockToolResponse`, `noToolCalls` (proto `oneof condition`; set at most one; see Notes). |
| `updatedVariables` | `map<string, any>` | Optional. Check that the agent updated the session variables to the expected values. Used to also capture agent variable updates for golden evals. Mutually exclusive with `toolCall`, `toolResponse`, `agentResponse`, `agentTransfer`, `mockToolResponse`, `noToolCalls` (proto `oneof condition`; set at most one; see Notes). |

### `EvaluationGoldenTurn` fields

| Field | Type | Description |
|---|---|---|
| `hallucinationMetricBehaviorOverride` | string enum | Optional. Override for turn-level hallucination metric behavior. Values: `HALLUCINATION_METRIC_BEHAVIOR_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `rootSpan` | Span | Optional. The root span of the golden turn for processing and maintaining audio information. The uri for the audio must contain audio saved in 16Khz sample rate. |
| `steps` | `array<EvaluationStep>` | Required. The steps required to replay a golden conversation. |
| `turnLevelMetricsThresholdsOverride` | EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsTurnLevelMetricsThresholds | Optional. Overrides for turn-level metric thresholds. |

### `EvaluationMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `goldenMetricsConfig` | EvaluationMetricsConfigGoldenMetricsConfig | Optional. Configuration for the golden metrics for the evaluation. |
| `scenarioMetricsConfig` | EvaluationMetricsConfigScenarioMetricsConfig | Optional. Configuration for the scenario metrics for the evaluation. |

### `EvaluationMetricsConfigExpectationsMetMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableExpectationsMetMetrics` | boolean | Optional. Whether to calculate the expectation level metrics for the evaluation. |

### `EvaluationMetricsConfigGoldenMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `semanticSimilarityMetricsConfig` | EvaluationMetricsConfigSemanticSimilarityMetricsConfig | Optional. Global configuration for semantic similarity metrics. |
| `stepToolCorrectnessMetricsConfig` | EvaluationMetricsConfigToolCorrectnessMetricsConfig | Optional. Configuration for step level tool correctness metrics. |
| `toolCorrectnessMetricsConfig` | EvaluationMetricsConfigToolCorrectnessMetricsConfig | Optional. Configuration for turn level tool correctness metrics. |

### `EvaluationMetricsConfigHallucinationMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableHallucinationMetrics` | boolean | Optional. Whether to calculate hallucination metrics for the evaluation. |

### `EvaluationMetricsConfigScenarioMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `expectationsMetMetricsConfig` | EvaluationMetricsConfigExpectationsMetMetricsConfig | Optional. Configuration for expectation level metrics. |
| `userGoalMetMetricsConfig` | EvaluationMetricsConfigUserGoalMetMetricsConfig | Optional. Configuration for user goal met metrics. |

### `EvaluationMetricsConfigSemanticSimilarityMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableSemanticSimilarityMetrics` | boolean | Optional. Whether to calculate semantic similarity metrics for the evaluation. |

### `EvaluationMetricsConfigToolCorrectnessMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableToolCorrectnessMetrics` | boolean | Optional. Whether to calculate tool correctness metrics for the evaluation. |

### `EvaluationMetricsConfigUserGoalMetMetricsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableUserGoalMetMetrics` | boolean | Optional. Whether to calculate the user goal met metrics for the evaluation. |

### `EvaluationMetricsThresholds` fields

| Field | Type | Description |
|---|---|---|
| `goldenEvaluationMetricsThresholds` | EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholds | Optional. The golden evaluation metrics thresholds. |
| `goldenHallucinationMetricBehavior` | string enum | Optional. The hallucination metric behavior for golden evaluations. Values: `HALLUCINATION_METRIC_BEHAVIOR_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `hallucinationMetricBehavior` | string enum | Optional. Deprecated: Use `golden_hallucination_metric_behavior` instead. The hallucination metric behavior is currently used for golden evaluations. REST JSON field name of the replacement (a separate field with its own type; see its row): `goldenHallucinationMetricBehavior` (`golden_hallucination_metric_behavior` in the description). Values: `HALLUCINATION_METRIC_BEHAVIOR_UNSPECIFIED`, `DISABLED`, `ENABLED`. |
| `scenarioHallucinationMetricBehavior` | string enum | Optional. The hallucination metric behavior for scenario evaluations. Values: `HALLUCINATION_METRIC_BEHAVIOR_UNSPECIFIED`, `DISABLED`, `ENABLED`. |

### `EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholds` fields

| Field | Type | Description |
|---|---|---|
| `expectationLevelMetricsThresholds` | EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsExpectationLevelMetricsThresholds | Optional. The expectation level metrics thresholds. |
| `toolMatchingSettings` | EvaluationMetricsThresholdsToolMatchingSettings | Optional. The tool matching settings. An extra tool call is a tool call that is present in the execution but does not match any tool call in the golden expectation. |
| `turnLevelMetricsThresholds` | EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsTurnLevelMetricsThresholds | Optional. The turn level metrics thresholds. |

### `EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsExpectationLevelMetricsThresholds` fields

| Field | Type | Description |
|---|---|---|
| `toolInvocationParameterCorrectnessThreshold` | number (float) | Optional. The success threshold for individual tool invocation parameter correctness. Must be a float between 0 and 1. Default is 1.0. |

### `EvaluationMetricsThresholdsGoldenEvaluationMetricsThresholdsTurnLevelMetricsThresholds` fields

| Field | Type | Description |
|---|---|---|
| `overallToolInvocationCorrectnessThreshold` | number (float) | Optional. The success threshold for overall tool invocation correctness. Must be a float between 0 and 1. Default is 1.0. |
| `semanticSimilarityChannel` | string enum | Optional. The semantic similarity channel to use for evaluation. Values: `SEMANTIC_SIMILARITY_CHANNEL_UNSPECIFIED`, `TEXT`, `AUDIO`. `SEMANTIC_SIMILARITY_CHANNEL_UNSPECIFIED` defaults to `TEXT`. |
| `semanticSimilaritySuccessThreshold` | integer (int32) | Optional. The success threshold for semantic similarity. Must be an integer between 0 and 4. Default is >= 3. |

### `EvaluationMetricsThresholdsToolMatchingSettings` fields

| Field | Type | Description |
|---|---|---|
| `extraToolCallBehavior` | string enum | Optional. Behavior for extra tool calls. Defaults to FAIL. Values: `EXTRA_TOOL_CALL_BEHAVIOR_UNSPECIFIED`, `FAIL`, `ALLOW`. `EXTRA_TOOL_CALL_BEHAVIOR_UNSPECIFIED` defaults to `FAIL`. |

### `EvaluationPersona` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The description of the persona. |
| `displayName` | string | Required. The display name of the persona. Unique within an app. |
| `name` | string | Required. The unique identifier of the persona. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationPersonas/{evaluationPersona}` |
| `personality` | string | Required. An instruction for the agent on how to behave in the evaluation. |
| `speechConfig` | EvaluationPersonaSpeechConfig | Optional. Configuration for how the persona sounds (TTS settings). |

### `EvaluationPersonaSpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `environment` | string enum | Optional. The simulated audio environment. Values: `BACKGROUND_ENVIRONMENT_UNSPECIFIED`, `CALL_CENTER`, `TRAFFIC`, `KIDS_NOISE`, `CAFE`. |
| `speakingRate` | number (double) | Optional. The speaking rate. 1.0 is normal. Lower is slower (e.g., 0.8), higher is faster (e.g., 1.5). Useful for testing how the agent handles fast talkers. |
| `voiceId` | string | Optional. The specific voice identifier/accent to use. Example: "en-US-Wavenet-D" or "en-GB-Standard-A" |

### `EvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `appVersion` | string | Output only. The app version used to generate the conversation that resulted in this result. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` |
| `appVersionDisplayName` | string | Output only. The display name of the `app_version` that the evaluation ran against. |
| `changelog` | string | Output only. The changelog of the app version that the evaluation ran against. This is populated if user runs evaluation on latest/draft. |
| `changelogCreateTime` | string (google-datetime) | Output only. The create time of the changelog of the app version that the evaluation ran against. This is populated if user runs evaluation on latest/draft. |
| `config` | EvaluationConfig | Output only. The configuration used in the evaluation run that resulted in this result. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the evaluation result was created. |
| `displayName` | string | Required. Display name of the Evaluation Result. Unique within an Evaluation. By default, it has the following format: `<evaluation-display-name> result - <timestamp>`. |
| `error` | Status | Output only. Deprecated: Use `error_info` instead. Errors encountered during execution. REST JSON field name of the replacement (a separate field with its own type; see its row): `errorInfo` (`error_info` in the description). |
| `errorInfo` | EvaluationErrorInfo | Output only. Error information for the evaluation result. |
| `evaluationMetricsThresholds` | EvaluationMetricsThresholds | Output only. The evaluation thresholds for the result. |
| `evaluationRun` | string | Output only. The evaluation run that produced this result. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationRuns/{evaluationRun}` |
| `evaluationStatus` | string enum | Output only. The outcome of the evaluation. Only populated if `executionState` is `COMPLETED` (see Notes). Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |
| `executionState` | string enum | Output only. The state of the evaluation result execution. Values: `EXECUTION_STATE_UNSPECIFIED`, `QUEUED`, `RUNNING`, `COMPLETED`, `ERROR`, `CANCELLED`. |
| `goldenResult` | EvaluationResultGoldenResult | Output only. The outcome of a golden evaluation. Mutually exclusive with `scenarioResult` (proto `oneof result`; a response contains at most one; see Notes). |
| `goldenRunMethod` | string enum | Output only. The method used to run the golden evaluation. Values: `GOLDEN_RUN_METHOD_UNSPECIFIED`, `STABLE`, `NAIVE`. |
| `initiatedBy` | string | Output only. The user who initiated the evaluation run that resulted in this result. |
| `name` | string | Identifier. The unique identifier of the evaluation result. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}/results/{result}` |
| `outcomeMetadata` | string enum | Output only. The outcome metadata of the evaluation. Only populated if `executionState` is `COMPLETED` (see Notes). Values: `OUTCOME_METADATA_UNSPECIFIED`, `GRACEFUL_HANDOFF`. |
| `persona` | EvaluationPersona | Output only. The persona used to generate the conversation for the evaluation result. |
| `rootSpan` | Span | Output only. The root span of the evaluation execution, which includes information about each step of the evaluation. |
| `scenarioResult` | EvaluationResultScenarioResult | Output only. The outcome of a scenario evaluation. Mutually exclusive with `goldenResult` (proto `oneof result`; a response contains at most one; see Notes). |

### `EvaluationResultEvaluationExpectationResult` fields

| Field | Type | Description |
|---|---|---|
| `evaluationExpectation` | string | Output only. The evaluation expectation. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationExpectations/{evaluation_expectation}` |
| `explanation` | string | Output only. The explanation for the result. |
| `outcome` | string enum | Output only. The outcome of the evaluation expectation. Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |
| `prompt` | string | Output only. The prompt that was used for the evaluation. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `ces` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/ces.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/ces.v1.json, v1beta (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/ces.v1beta.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- REST JSON name of the replacement of `BargeInConfig.disableBargeIn`: `ChannelProfile.disableBargeInControl` (`disable_barge_in_control` in the description).
- Corrected from the Discovery document: the `<name_of_variable>` placeholder of the context-variable format, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- Corrected from the Discovery document: the `<PROJECT-NUMBER>` placeholder of the CES service agent address, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- Corrected from the Discovery document: the `<evaluation-display-name>` and `<timestamp>` placeholders of the default `EvaluationResult.displayName`, which the Discovery text drops, are restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- Corrected from the Discovery document: the `<API KEY>` placeholder of the `keyName` example, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- `etag` in updates: on `Agent`, `Example`, `Guardrail`, `Tool` and `Toolset` the field is not output-only, so send the value from your last read in the update body; an empty value overwrites concurrent changes. Source inconsistency: `App`, `AppVersion` and `Deployment` (and, in v1beta, `Evaluation`, `EvaluationDataset`, `EvaluationExpectation` and `ScheduledEvaluationRun`) mark `etag` as `Output only` but carry the same read-modify-write sentence, and no update method has an `etag` parameter, so the Discovery document and proto do not confirm that an update of these types checks a value; do not rely on it for conflict detection. Each `delete` method of these types has its own optional `etag` query parameter.
- Corrected from the Discovery document: the `evaluationStatus` and `outcomeMetadata` descriptions of `EvaluationResult` say "Only populated if execution_state is COMPLETE" (the proto has the same text); the `executionState` enum has `COMPLETED` and no `COMPLETE`, so the REST JSON field name and the enum value are used here.
- Source inconsistency: the `AppVersion` description says it "is immutable and cannot be modified once created", but the same Discovery documents (v1, v1beta) define `apps.versions.patch`, whose `updateMask` says "If empty, fields `display_name` and `description` will be updated", and mark `snapshot` as `Output only`. Read the immutability as applying to the stored `snapshot`; no retrieved source states this scope directly.
- Added from the official Secret Manager authentication steps (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/open-api#secret-manager-auth): the service agent gets `roles/secretmanager.secretAccessor` "on the new secret". A grant on the project would also let it read the other secrets in that project.
- Corrected from the Discovery document: the freshness `attributeValue` description drops the bracketed parts of its pattern; google/cloud/ces/v1/data_store_tool.proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/data_store_tool.proto, commit `2ebce05`) reads `[nD][T[nH][nM][nS]]` and its `FRESHNESS` comment gives the examples `5D`, `3DT12H30M` and `T24H`. Source inconsistency: the same text calls the value an XSD `dayTimeDuration`, whose lexical form (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern and the examples have none. This page follows the pattern and the examples; no source states whether a value with a leading `P` is also accepted.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `AmbientSoundConfig.prebuiltAmbientNoise` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: `prebuilt_ambient_noise` is deprecated in favor of `prebuilt_ambient_sound`." REST JSON field name of the replacement (a separate field with its own type; see its row): `prebuiltAmbientSound` (`prebuilt_ambient_sound` in the description).
- Deprecated: `BargeInConfig.disableBargeIn` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: `disable_barge_in` is deprecated in favor of `disable_barge_in_control` in ChannelProfile."
- Deprecated: `Conversation.channelType` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Please use input_types instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `inputTypes` (`input_types` in the description).
- Deprecated: `Conversation.messages` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use turns instead."
- Deprecated: `EvaluationMetricsThresholds.hallucinationMetricBehavior` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `golden_hallucination_metric_behavior` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `goldenHallucinationMetricBehavior` (`golden_hallucination_metric_behavior` in the description).
- Deprecated: `EvaluationResult.error` (v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `error_info` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `errorInfo` (`error_info` in the description).
- Mutually exclusive fields of `Action`: `connectionActionId`, `entityOperation` are the members of `oneof action_spec` in the proto (`google/cloud/ces/v1/connector_tool.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/connector_tool.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `Agent`: `llmAgent`, `remoteDialogflowAgent`, `remoteA2aAgent` are the members of `oneof agent_type` in the `v1beta` proto (`google/cloud/ces/v1beta/agent.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/agent.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit has only `llmAgent`, `remoteDialogflowAgent` in this `oneof` and does not have `remoteA2aAgent`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `AmbientSoundConfig`: `prebuiltAmbientNoise`, `gcsUri`, `prebuiltAmbientSound` are the members of `oneof source` in the proto (`google/cloud/ces/v1/app.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/app.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ApiAuthentication`: `apiKeyConfig`, `oauthConfig`, `serviceAgentIdTokenAuthConfig`, `serviceAccountAuthConfig`, `bearerTokenConfig` are the members of `oneof auth_config` in the proto (`google/cloud/ces/v1/auth.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/auth.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `AssistantChunk`: `text`, `thought`, `payload`, `typedPayload` are the members of `oneof data` in the proto (`google/cloud/ces/v1beta/assistant_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/assistant_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `AssistantConfirmationResponse`: `confirmed`, `answerText` are the members of `oneof response` in the `v1beta` proto (`google/cloud/ces/v1beta/session_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/session_service.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit does not have this `oneof` or `confirmed`, `answerText`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `AssistantSuggestion`: `seedPrompt`, `loadSession`, `sendMessage` are the members of `oneof action` in the `v1beta` proto (`google/cloud/ces/v1beta/session_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/session_service.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit does not have this `oneof` or `seedPrompt`, `loadSession`, `sendMessage`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ChatAiAssistantResponse`: `textChunk`, `statusMessage`, `sessionCheckpoint` are the members of `oneof event` in the proto (`google/cloud/ces/v1beta/assistant_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/assistant_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `Chunk`: `text`, `transcript`, `blob`, `payload`, `image`, `toolCall`, `toolResponse`, `agentTransfer`, `updatedVariables`, `defaultVariables` are the members of `oneof data` in the proto (`google/cloud/ces/v1/example.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/example.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `DataStoreTool`: `dataStoreSource`, `engineSource` are the members of `oneof search_source` in the proto (`google/cloud/ces/v1/data_store_tool.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/data_store_tool.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `EndUserAuthConfig`: `oauth2AuthCodeConfig`, `oauth2JwtBearerConfig` are the members of `oneof auth_config` in the proto (`google/cloud/ces/v1/auth.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/auth.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `Evaluation`: `golden`, `scenario` are the members of `oneof inputs` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `EvaluationGoldenExpectation`: `toolCall`, `toolResponse`, `agentResponse`, `agentTransfer`, `updatedVariables`, `mockToolResponse`, `noToolCalls` are the members of `oneof condition` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `EvaluationResult`: `goldenResult`, `scenarioResult` are the members of `oneof result` in the proto (`google/cloud/ces/v1beta/evaluation.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/evaluation.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Source: https://ces.googleapis.com/$discovery/rest?version=v1, https://ces.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
