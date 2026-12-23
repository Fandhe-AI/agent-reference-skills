---
source:
  - https://ces.googleapis.com/$discovery/rest?version=v1
  - https://ces.googleapis.com/$discovery/rest?version=v1beta
---

# Gemini Enterprise for Customer Experience API message schemas (ces) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/ces/`.

### `ListEvaluationExpectationsResponse`

- Response message for EvaluationService.ListEvaluationExpectations.
- Version: v1beta

### `ListEvaluationResultsResponse`

- Response message for EvaluationService.ListEvaluationResults.
- Version: v1beta

### `ListEvaluationRunsResponse`

- Response message for EvaluationService.ListEvaluationRuns.
- Version: v1beta

### `ListEvaluationsResponse`

- Response message for EvaluationService.ListEvaluations.
- Version: v1beta

### `ListExamplesResponse`

- Response message for AgentService.ListExamples.
- Version: v1 (same fields in v1beta)

### `ListGuardrailsResponse`

- Response message for AgentService.ListGuardrails.
- Version: v1 (same fields in v1beta)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1beta)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta)

### `ListScheduledEvaluationRunsResponse`

- Response message for EvaluationService.ListScheduledEvaluationRuns.
- Version: v1beta

### `ListToolsResponse`

- Response message for AgentService.ListTools.
- Version: v1 (same fields in v1beta)

### `ListToolsetsResponse`

- Response message for AgentService.ListToolsets.
- Version: v1 (same fields in v1beta)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1beta)

### `LoggingSettings`

- Settings to describe the logging behaviors for the app.
- Version: v1 (same fields in v1beta)

### `McpTool`

- An MCP tool. See https://modelcontextprotocol.io/specification/2025-06-18/server/tools for more details.
- Version: v1 (same fields in v1beta)

### `McpToolDefinition`

- Container for a tool's core definition elements that are snapshot. Schemas in the snapshot are used as-is and cannot be overridden.
- Version: v1 (same fields in v1beta)

### `McpToolOverride`

- Overrides associated with a given tool in a Toolset. This enables "pinning" or "overriding" of tool definitions from the external dynamic server.
- Version: v1 (same fields in v1beta)

### `McpToolset`

- A toolset that contains a list of tools that are offered by the MCP server.
- Version: v1 (same fields in v1beta)

### `Message`

- A message within a conversation.
- Version: v1 (same fields in v1beta)

### `MetricAnalysisSettings`

- Settings to describe the conversation data collection behaviors for LLM analysis metrics pipeline.
- Version: v1 (same fields in v1beta)

### `MockConfig`

- Mock tool calls configuration for the session.
- Version: v1 (same fields in v1beta)

### `MockedToolCall`

- A mocked tool call. Expresses the target tool + a pattern to match against that tool's args / inputs. If the pattern matches, then the mock response will be returned.
- Version: v1 (same fields in v1beta)

### `ModelSettings`

- Model settings contains various configurations for the LLM model.
- Version: v1 (same fields in v1beta)

### `OAuthConfig`

- Configurations for authentication with OAuth.
- Version: v1 (same fields in v1beta)

### `OpenApiTool`

- A remote API tool defined by an OpenAPI schema.
- Version: v1 (same fields in v1beta)

### `OpenApiToolset`

- A toolset that contains a list of tools that are defined by an OpenAPI schema.
- Version: v1 (same fields in v1beta)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta)

### `OperationCompletedEvent`

- Event sent by the client or background worker to resume an assistant session after an asynchronous Long-Running Operation (LRO) completes.
- Version: v1 (same fields in v1beta)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1beta)

### `OptimizationConfig`

- Configuration for running the optimization step after the evaluation run.
- Version: v1beta

### `OptionQuestionsChunk`

- Structured clarification options the assistant asks the user to choose among, transduced server-side out of the model's turn (the option block is stripped from the streamed and persisted text). The console renders a keyboard-navigable option list docked above the composer.
- Version: v1 (same fields in v1beta)

### `OptionQuestionsChunkOption`

- A single selectable option.
- Version: v1 (same fields in v1beta)

### `OptionQuestionsChunkQuestion`

- One question with its options.
- Version: v1 (same fields in v1beta)

### `OutputAudioConfig`

- OutputAudioConfig configures how the CES agent should synthesize outgoing audio responses.
- Version: v1 (same fields in v1beta)

### `PersonaRunConfig`

- Configuration for running an evaluation for a specific persona.
- Version: v1beta

### `PythonCodeCondition`

- Python code block to evaluate the condition.
- Version: v1 (same fields in v1beta)

### `PythonFunction`

- A Python function tool.
- Version: v1 (same fields in v1beta)

### `QualityReport`

- The report describing any identified quality issues in the app.
- Version: v1beta

### `QualityReportAgentIssues`

- Issues identified for a single agent.
- Version: v1beta

### `QualityReportIssue`

- The issue identified.
- Version: v1beta

### `RedactionConfig`

- Configuration to instruct how sensitive data should be handled.
- Version: v1 (same fields in v1beta)

### `RemoteA2aConfig`

- Shared configuration for connecting to a remote A2A (https://github.com/a2aproject/A2A) agent.
- Version: v1 (same fields in v1beta)

### `RemoteAgentTool`

- Represents a tool that allows the agent to call another remote agent.
- Version: v1 (same fields in v1beta)

### `RestoreAppVersionRequest`

- Request message for AgentService.RestoreAppVersion
- Version: v1 (same fields in v1beta)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `RetrieveToolSchemaRequest`

- Request message for ToolService.RetrieveToolSchema.
- Version: v1 (same fields in v1beta)

### `RetrieveToolSchemaResponse`

- Response message for ToolService.RetrieveToolSchema.
- Version: v1 (same fields in v1beta)

### `RetrieveToolsRequest`

- Request message for ToolService.RetrieveTools.
- Version: v1 (same fields in v1beta)

### `RetrieveToolsResponse`

- Response message for ToolService.RetrieveTools.
- Version: v1 (same fields in v1beta)

### `RunAssistantRequest`

- Request message for AssistantService.RunAssistant.
- Version: v1beta

### `RunAssistantResponse`

- Response message for AssistantService.RunAssistant.
- Version: v1beta

### `RunEvaluationRequest`

- Request message for EvaluationService.RunEvaluation.
- Version: v1beta

### `RunEvaluationResultMetricsRequest`

- Request message for EvaluationService.RunEvaluationResultMetrics.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `RunEvaluationResultMetricsResponse`

- Response message for EvaluationService.RunEvaluationResultMetrics.
- Version: v1beta

### `RunSessionRequest`

- Request message for SessionService.RunSession.
- Version: v1 (same fields in v1beta)

### `RunSessionResponse`

- Response message for SessionService.RunSession.
- Version: v1 (same fields in v1beta)

### `ScheduledEvaluationRun`

- Represents a scheduled evaluation run configuration.
- Version: v1beta

### `ScheduledEvaluationRunSchedulingConfig`

- Eval scheduling configuration details
- Version: v1beta

### `Schema`

- Represents a select subset of an OpenAPI 3.0 schema object.
- Version: v1 (same fields in v1beta)

### `SecuritySettings`

- Project/Location level security settings for CES.
- Version: v1 (same fields in v1beta)

### `ServiceAccountAuthConfig`

- Configurations for authentication using a custom service account.
- Version: v1 (same fields in v1beta)

### `ServiceAgentIdTokenAuthConfig`

- Configurations for authentication with ID token (https://cloud.google.com/docs/authentication/token-types#id) generated from service agent.
- Version: v1 (same fields in v1beta)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ServiceDirectoryConfig`

- Configuration for tools using Service Directory.
- Version: v1 (same fields in v1beta)

### `SessionCheckpoint`

- Session checkpoint containing inferred user intent for session title and UI.
- Version: v1 (same fields in v1beta)

### `SessionConfig`

- The configuration for the session.
- Version: v1 (same fields in v1beta)

### `SessionConfigRemoteDialogflowQueryParameters`

- QueryParameters (https://cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#queryparameters) to send to the remote Dialogflow (https://cloud.google.com/dialogflow/cx/docs/concept/console-conversational-agents) agent when the session control is transferred to the remote agent.
- Version: v1 (same fields in v1beta)

### `SessionInput`

- Input for the session.
- Version: v1 (same fields in v1beta)

### `SessionOutput`

- Output for the session.
- Version: v1 (same fields in v1beta)

### `SessionOutputDiagnosticInfo`

- Contains execution details during the processing.
- Version: v1 (same fields in v1beta)

### `Span`

- A span is a unit of work or a single operation during the request processing.
- Version: v1 (same fields in v1beta)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta)

### `StreamChatAiAssistantRequest`

- Request message for SessionService.StreamChatAiAssistant.
- Version: v1 (same fields in v1beta)

### `StreamChatAiAssistantResponse`

- Response message for SessionService.StreamChatAiAssistant.
- Version: v1 (same fields in v1beta)

### `SynthesizeSpeechConfig`

- Configuration for how the agent response should be synthesized.
- Version: v1 (same fields in v1beta)

### `SystemTool`

- Pre-defined system tool.
- Version: v1 (same fields in v1beta)

### `TestPersonaVoiceRequest`

- Request message for EvaluationService.TestPersonaVoice.
- Version: v1beta

### `TestPersonaVoiceResponse`

- Response message for EvaluationService.TestPersonaVoice.
- Version: v1beta

### `TimeZoneSettings`

- TimeZone settings of the app.
- Version: v1 (same fields in v1beta)

### `TlsConfig`

- The TLS configuration.
- Version: v1 (same fields in v1beta)

### `TlsConfigCaCert`

- The CA certificate.
- Version: v1 (same fields in v1beta)

### `Tool`

- A tool represents an action that the CES agent can take to achieve certain goals.
- Version: v1 (same fields in v1beta)

### `ToolCall`

- Request for the client or the agent to execute the specified tool.
- Version: v1 (same fields in v1beta)

### `ToolCalls`

- Request for the client to execute the tools and return the execution results before continuing the session.
- Version: v1 (same fields in v1beta)

### `ToolFakeConfig`

- Configuration for tool behavior in fake mode.
- Version: v1 (same fields in v1beta)

### `ToolResponse`

- The execution result of a specific tool from the client or the agent.
- Version: v1 (same fields in v1beta)

### `ToolResponses`

- Execution results for the requested tool calls from the client.
- Version: v1 (same fields in v1beta)

### `Toolset`

- A toolset represents a group of dynamically managed tools that can be used by the agent.
- Version: v1 (same fields in v1beta)

### `ToolsetTool`

- A tool that is created from a toolset.
- Version: v1 (same fields in v1beta)

### `TransferRule`

- Rule for transferring to a specific agent.
- Version: v1 (same fields in v1beta)

### `TransferRuleDeterministicTransfer`

- Deterministic transfer rule. When the condition evaluates to true, the transfer occurs.
- Version: v1 (same fields in v1beta)

### `TransferRuleDisablePlannerTransfer`

- A rule that prevents the planner from transferring to the target agent.
- Version: v1 (same fields in v1beta)

### `TriggerAction`

- Action that is taken when a certain precondition is met.
- Version: v1 (same fields in v1beta)

### `TriggerActionGenerativeAnswer`

- The agent will immediately respond with a generative answer.
- Version: v1 (same fields in v1beta)

### `TriggerActionRespondImmediately`

- The agent will immediately respond with a preconfigured response.
- Version: v1 (same fields in v1beta)

### `TriggerActionResponse`

- Represents a response from the agent.
- Version: v1 (same fields in v1beta)

### `TriggerActionTransferAgent`

- The agent will transfer the conversation to a different agent.
- Version: v1 (same fields in v1beta)

### `TurnCompletedEvent`

- Terminal event of a turn (see StreamChatAiAssistantResponse.turn_completed).
- Version: v1 (same fields in v1beta)

### `TurnHandoffEvent`

- Emitted before this task stops serving the stream mid-turn (e.g. a server restart). The turn's state is persisted; a reconnect carrying resume_from_sequence_number continues it on another task.
- Version: v1 (same fields in v1beta)

### `TurnMetadata`

- Turn-level metadata and intent categorization.
- Version: v1 (same fields in v1beta)

### `TurnResumeSnapshot`

- A compacted replay of an in-flight turn: everything needed to render the turn's visible output so far, plus the position live events continue from.
- Version: v1 (same fields in v1beta)

### `TypedPayload`

- Payload with a type. Used by the assistant history (`AssistantChunk`) and by the streaming `typed_payload` event; lives here because both assistant_service.proto and session_service.proto need it.
- Version: v1beta

### `UiEvent`

- Represents a UI event payload.
- Version: v1 (same fields in v1beta)

### `UploadEvaluationAudioRequest`

- Request message for EvaluationService.UploadEvaluationAudio.
- Version: v1beta

### `UploadEvaluationAudioResponse`

- Response message for EvaluationService.UploadEvaluationAudio.
- Version: v1beta

### `UserResponseSuggestions`

- Suggested user responses from the assistant agent.
- Version: v1beta

### `VpcScSettings`

- VPC-SC settings for the app.
- Version: v1 (same fields in v1beta)

### `WebSearchQuery`

- Represents a single web search query and its associated search uri.
- Version: v1 (same fields in v1beta)

### `WhatsAppCredentials`

- Ephemeral Meta credentials for WhatsApp native integration.
- Version: v1 (same fields in v1beta)

### `WidgetTool`

- Represents a widget tool that the agent can invoke. When the tool is chosen by the agent, agent will return the widget to the client. The client is responsible for processing the widget and generating the next user query to continue the interaction with the agent.
- Version: v1 (same fields in v1beta)

### `WidgetToolDataMapping`

- Configuration for mapping data from a source tool to the widget's input parameters.
- Version: v1 (same fields in v1beta)

### `WidgetToolTextResponseConfig`

- Configuration for the text response returned with the widget.
- Version: v1 (same fields in v1beta)

### Shape of `ListEvaluationExpectationsResponse`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "evaluationExpectations": "array<EvaluationExpectation>",
  "nextPageToken": "string"
}
```

### Example `ListEvaluationExpectationsResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "evaluationExpectations": [],
  "nextPageToken": ""
}
```

## Options / Props

### `ListEvaluationExpectationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationExpectations` | `array<EvaluationExpectation>` | The list of evaluation expectations. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationExpectationsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListEvaluationResultsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationResults` | `array<EvaluationResult>` | The list of evaluation results. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationResultsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListEvaluationRunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationRuns` | `array<EvaluationRun>` | The list of evaluation runs. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationRunsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluations` | `array<Evaluation>` | The list of evaluations. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListExamplesResponse` fields

| Field | Type | Description |
|---|---|---|
| `examples` | `array<Example>` | The list of examples. |
| `nextPageToken` | string | A token that can be sent as ListExamplesRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListGuardrailsResponse` fields

| Field | Type | Description |
|---|---|---|
| `guardrails` | `array<Guardrail>` | The list of guardrails. |
| `nextPageToken` | string | A token that can be sent as ListGuardrailsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. The REST query parameter is `returnPartialSuccess` on `operations.list`; per its description, it is not supported by default and returns `UNIMPLEMENTED` unless the service documents support for it. For example, when attempting to list all resources across all supported locations. |

### `ListScheduledEvaluationRunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListScheduledEvaluationRunsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `scheduledEvaluationRuns` | `array<ScheduledEvaluationRun>` | The list of scheduled evaluation runs. |

### `ListToolsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListToolsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `tools` | `array<Tool>` | The list of tools. |

### `ListToolsetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListToolsetsRequest.page_token to retrieve the next page. Absence of this field indicates there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `toolsets` | `array<Toolset>` | The list of toolsets. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `LoggingSettings` fields

| Field | Type | Description |
|---|---|---|
| `audioRecordingConfig` | AudioRecordingConfig | Optional. Configuration for how audio interactions should be recorded. The audio is subject to redaction as configured in RedactionConfig. |
| `bigqueryExportSettings` | BigQueryExportSettings | Optional. Configures the BigQuery export behaviors for the app. The conversation data is subject to redaction as configured in RedactionConfig. |
| `cloudLoggingSettings` | CloudLoggingSettings | Optional. Settings to describe the Cloud Logging behaviors for the app. |
| `conversationLoggingSettings` | ConversationLoggingSettings | Optional. Settings to describe the conversation logging behaviors for the app. |
| `evaluationAudioRecordingConfig` | AudioRecordingConfig | Optional. Configuration for how audio interactions should be recorded for the evaluation. By default, audio recording is not enabled for evaluation sessions. |
| `metricAnalysisSettings` | MetricAnalysisSettings | Optional. Settings to describe the conversation data collection behaviors for the LLM analysis pipeline for the app. |
| `redactionConfig` | RedactionConfig | Optional. Configuration for how sensitive data should be redacted. |
| `requiredRecordingConsent` | boolean | Optional. Whether the app has to say what may be recorded before anything is kept. When true, a session starts with recording off and stays off until the client sends SessionInput.recording_control, which then decides every turn from that point on. This covers audio recording as well as conversation history, BigQuery export and Cloud Logging. When `false`, the default, the settings above decide on their own and the client does not have to send anything. (Source inconsistency: `SessionInput.recordingControl` says turns before its first value follow the app's logging settings. Which applies is not confirmed, so do not rely on this field alone to prevent storage before consent; see Notes.) |
| `unredactedAudioRecordingConfig` | AudioRecordingConfig | Optional. Configures an additional recording of unredacted audio. This can be used to maintain a raw audio copy when audio redaction is enabled, typically for auditing or monitoring purposes. |
| `unredactedBigqueryExportSettings` | BigQueryExportSettings | Optional. Configures the BigQuery export behaviors for the app. The unredacted conversation data will be exported to BigQuery tables if it is enabled. |

### `McpTool` fields

| Field | Type | Description |
|---|---|---|
| `apiAuthentication` | ApiAuthentication | Optional. Authentication information required to execute the tool against the MCP server. For bearer token authentication, the token applies only to tool execution, not to listing tools. This requires that tools can be listed without authentication. |
| `customHeaders` | `map<string, string>` | Optional. The custom headers to send in the request to the MCP server. The values must be in the format `$context.variables.<name_of_variable>` and can be set in the session variables. Use these variables only for values that are not secret, and use `apiAuthentication` for credentials; see Notes. See https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/tool/open-api#openapi-injection for more details. |
| `description` | string | Optional. The description of the MCP tool. |
| `inputSchema` | Schema | Optional. The schema of the input arguments of the MCP tool. |
| `name` | string | Required. The name of the MCP tool. |
| `nameOverride` | string | Optional. The name override of the MCP tool. This is populated if the name was overridden by a Toolset override. |
| `outputSchema` | Schema | Optional. The schema of the output arguments of the MCP tool. |
| `serverAddress` | string | Required. The server address of the MCP server, e.g., "https://example.com/mcp/". If the server is built with the MCP SDK, the url should be suffixed with "/mcp/". Only Streamable HTTP transport based servers are supported. This is the same as the server_address in the McpToolset. See https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#streamable-http for more details. |
| `serviceDirectoryConfig` | ServiceDirectoryConfig | Optional. Service Directory configuration for VPC-SC, used to resolve service names within a perimeter. |
| `state` | string enum | Output only. The dynamic availability state of the tool on the external server. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `STALE`. |
| `tlsConfig` | TlsConfig | Optional. The TLS configuration. Includes the custom server certificates that the client should trust. |

### `McpToolDefinition` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. The description of the MCP tool. This can be overridden by `description_override` in `McpToolOverride`. |
| `inputSchema` | Schema | Output only. The schema of the input arguments of the MCP tool. |
| `outputSchema` | Schema | Output only. The schema of the output arguments of the MCP tool. |

### `McpToolOverride` fields

| Field | Type | Description |
|---|---|---|
| `descriptionOverride` | string | Optional. If present, this tool uses this description instead of the original description from the server. |
| `nameOverride` | string | Optional. If present, this tool uses this name in the Agent instead of the original name. This is primarily used as an alias if the MCP server offers poorly named tools. |
| `snapshot` | McpToolDefinition | Output only. If present, this tool is "Pinned" and uses the snapshot values as fallbacks if the server becomes temporarily unavailable or if no Override is present. |
| `tool` | string | Required. The original name of the tool as it is emitted by the MCP server. |

### `McpToolset` fields

| Field | Type | Description |
|---|---|---|
| `apiAuthentication` | ApiAuthentication | Optional. Authentication information required to access tools and execute a tool against the MCP server. For bearer token authentication, the token applies only to tool execution, not to listing tools. This requires that tools can be listed without authentication. |
| `customHeaders` | `map<string, string>` | Optional. The custom headers to send in the request to the MCP server. The values must be in the format `$context.variables.<name_of_variable>` and can be set in the session variables. Use these variables only for values that are not secret, and use `apiAuthentication` for credentials; see Notes. See https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/tool/open-api#openapi-injection for more details. |
| `serverAddress` | string | Required. The address of the MCP server, for example, "https://example.com/mcp/". If the server is built with the MCP SDK, the url should be suffixed with "/mcp/". Only Streamable HTTP transport based servers are supported. See https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#streamable-http for more details. |
| `serviceDirectoryConfig` | ServiceDirectoryConfig | Optional. Service Directory configuration for VPC-SC, used to resolve service names within a perimeter. |
| `tlsConfig` | TlsConfig | Optional. The TLS configuration. Includes the custom server certificates that the client should trust. |
| `toolOverrides` | `array<McpToolOverride>` | Optional. Overrides for individual tools within this toolset. This allows overriding specific details like descriptions, names, or pinning the tools' states so they aren't fully dynamic. |

### `Message` fields

| Field | Type | Description |
|---|---|---|
| `chunks` | `array<Chunk>` | Optional. Content of the message as a series of chunks. |
| `eventTime` | string (google-datetime) | Optional. Timestamp when the message was sent or received. Should not be used if the message is part of an example. |
| `role` | string | Optional. The role within the conversation, e.g., user, agent. |

### `MetricAnalysisSettings` fields

| Field | Type | Description |
|---|---|---|
| `llmMetricsOptedOut` | boolean | Optional. Whether to collect conversation data for llm analysis metrics. If true, conversation data will not be collected for llm analysis metrics; otherwise, conversation data will be collected. |

### `MockConfig` fields

| Field | Type | Description |
|---|---|---|
| `mockedToolCalls` | `array<MockedToolCall>` | Optional. All tool calls to mock for the duration of the session. |
| `unmatchedToolCallBehavior` | string enum | Required. Beavhior for tool calls that don't match any args patterns in mocked_tool_calls. Values: `UNMATCHED_TOOL_CALL_BEHAVIOR_UNSPECIFIED`, `FAIL`, `PASS_THROUGH`. |

### `MockedToolCall` fields

| Field | Type | Description |
|---|---|---|
| `expectedArgsPattern` | `map<string, any>` | Required. A pattern to match against the args / inputs of all dispatched tool calls. If the tool call inputs match this pattern, then mock output will be returned. |
| `mockResponse` | `map<string, any>` | Optional. The mock response / output to return if the tool call args / inputs match the pattern. |
| `tool` | string | Optional. Deprecated. Use tool_identifier instead. In REST JSON, that is `toolId` for a standalone tool or `toolset` for a toolset tool (the members of proto `oneof tool_identifier`). |
| `toolId` | string | Optional. The name of the tool to mock. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` Mutually exclusive with `toolset` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `toolset` | ToolsetTool | Optional. The toolset to mock. Mutually exclusive with `toolId` (proto `oneof tool_identifier`; set at most one; see Notes). |

### `ModelSettings` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Optional. The LLM model that the agent should use. If not set, the agent will inherit the model from its parent agent. |
| `temperature` | number (double) | Optional. If set, this temperature will be used for the LLM model. Temperature controls the randomness of the model's responses. Lower temperatures produce responses that are more predictable. Higher temperatures produce responses that are more creative. |
| `thinkingLevel` | string enum | Optional. The thinking level of the model. Values: `THINKING_LEVEL_UNSPECIFIED`, `DEFAULT`, `LOW`, `MEDIUM`, `HIGH`. |

### `OAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Required. The client ID from the OAuth provider. |
| `clientSecretVersion` | string | Required. The name of the SecretManager secret version resource storing the client secret. Format: `projects/{project}/secrets/{secret}/versions/{version}` Note: You should grant `roles/secretmanager.secretAccessor` role to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. Grant it on the secret that holds this version, not on the project; see Notes. |
| `oauthGrantType` | string enum | Required. OAuth grant types. Values: `OAUTH_GRANT_TYPE_UNSPECIFIED`, `CLIENT_CREDENTIAL`. `OAUTH_GRANT_TYPE_UNSPECIFIED` defaults to `CLIENT_CREDENTIAL`. |
| `scopes` | `array<string>` | Optional. The OAuth scopes to grant. |
| `tokenEndpoint` | string | Required. The token endpoint in the OAuth provider to exchange for an access token. |

### `OpenApiTool` fields

| Field | Type | Description |
|---|---|---|
| `apiAuthentication` | ApiAuthentication | Optional. Authentication information required by the API. |
| `description` | string | Optional. The description of the tool. If not provided, the description of the tool will be derived from the OpenAPI schema, from `operation.description` or `operation.summary`. |
| `ignoreUnknownFields` | boolean | Optional. If true, the agent will ignore unknown fields in the API response. |
| `name` | string | Optional. The name of the tool. If not provided, the name of the tool will be derived from the OpenAPI schema, from `operation.operationId`. |
| `openApiSchema` | string | Required. The OpenAPI schema in JSON or YAML format. |
| `serviceDirectoryConfig` | ServiceDirectoryConfig | Optional. Service Directory configuration. |
| `tlsConfig` | TlsConfig | Optional. The TLS configuration. Includes the custom server certificates that the client will trust. |
| `url` | string | Optional. The server URL of the Open API schema. This field is only set in tools in the environment dependencies during the export process if the schema contains a server url. During the import process, if this url is present in the environment dependencies and the schema has the $env_var placeholder, it will replace the placeholder in the schema. |

### `OpenApiToolset` fields

| Field | Type | Description |
|---|---|---|
| `apiAuthentication` | ApiAuthentication | Optional. Authentication information required by the API. |
| `ignoreUnknownFields` | boolean | Optional. If true, the agent will ignore unknown fields in the API response for all operations defined in the OpenAPI schema. |
| `openApiSchema` | string | Required. The OpenAPI schema of the toolset. |
| `serviceDirectoryConfig` | ServiceDirectoryConfig | Optional. Service Directory configuration. |
| `tlsConfig` | TlsConfig | Optional. The TLS configuration. Includes the custom server certificates that the client will trust (completed from `OpenApiTool.tlsConfig`; see Notes) |
| `url` | string | Optional. The server URL of the Open API schema. This field is only set in toolsets in the environment dependencies during the export process if the schema contains a server url. During the import process, if this url is present in the environment dependencies and the schema has the $env_var placeholder, it will replace the placeholder in the schema. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationCompletedEvent` fields

| Field | Type | Description |
|---|---|---|
| `deduplicationToken` | string | Optional deduplication token (e.g. UUID) to prevent duplicate turn execution from concurrent browser tabs. |
| `error` | Status | Optional canonical error status if the operation failed. |
| `metadata` | `map<string, any>` | Optional structured result metadata (e.g. pass_rate, total_examples, export_uri). |
| `operationName` | string | The operation resource name (e.g. `operations/{op}`). |
| `operationType` | string | The operation type or tool name (e.g. "run_evaluation", "copy_app", "export_app"). |
| `status` | string | Status of the operation run (e.g. "SUCCEEDED", "FAILED", "CANCELLED"). |
| `targetResourceName` | string | The primary resource targeted or produced by the operation (e.g. evaluation run ID, app ID, dataset ID). |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |

### `OptimizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `assistantSession` | string | Output only. The assistant session to use for the optimization based on this evaluation run. Format: `projects/{project}/locations/{location}/apps/{app}/assistantSessions/{assistantSession}` |
| `errorMessage` | string | Output only. The error message if the optimization run failed. |
| `generateLossReport` | boolean | Optional. Whether to generate a loss report. |
| `lossReport` | `map<string, any>` | Output only. The generated loss report. |
| `reportSummary` | string | Output only. The summary of the loss report. |
| `shouldSuggestFix` | boolean | Output only. Whether to suggest a fix for the losses. |
| `status` | string enum | Output only. The status of the optimization run. Values: `OPTIMIZATION_STATUS_UNSPECIFIED`, `RUNNING`, `COMPLETED`, `ERROR`. |

### `OptionQuestionsChunk` fields

| Field | Type | Description |
|---|---|---|
| `questions` | `array<OptionQuestionsChunkQuestion>` | The questions asked this turn. More than one entry drives the console's "1 of N" pager. |

### `OptionQuestionsChunkOption` fields

| Field | Type | Description |
|---|---|---|
| `details` | string | Optional trade-off details shown as secondary text. |
| `submitText` | string | Optional message text to send when the option is chosen; defaults to `title` when empty. |
| `title` | string | Short plain-text option title (no markdown, no numbering). |

### `OptionQuestionsChunkQuestion` fields

| Field | Type | Description |
|---|---|---|
| `options` | `array<OptionQuestionsChunkOption>` | The selectable options, in presentation order. |
| `question` | string | The question header text. |

### `OutputAudioConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioEncoding` | string enum | Required. The encoding of the output audio data. Values: `AUDIO_ENCODING_UNSPECIFIED`, `LINEAR16`, `MULAW`, `ALAW`. |
| `sampleRateHertz` | integer (int32) | Required. The sample rate (in Hertz) of the output audio data. |

### `PersonaRunConfig` fields

| Field | Type | Description |
|---|---|---|
| `persona` | string | Optional. The persona to use for the evaluation. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationPersonas/{evaluationPersona}` |
| `taskCount` | integer (int32) | Optional. The number of tasks to run for the persona. |

### `PythonCodeCondition` fields

| Field | Type | Description |
|---|---|---|
| `pythonCode` | string | Required. The python code to execute. |

### `PythonFunction` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. The description of the Python function, parsed from the python code's docstring. |
| `name` | string | Optional. The name of the Python function to execute. Must match a Python function name defined in the python code. Case sensitive. If the name is not provided, the first function defined in the python code will be used. |
| `pythonCode` | string | Optional. The Python code to execute for the tool. |
| `serviceDirectoryConfig` | ServiceDirectoryConfig | Optional. Service Directory configuration for the tool. |

### `QualityReport` fields

| Field | Type | Description |
|---|---|---|
| `evaluationRuns` | `array<string>` | Optional. A list of evaluation runs used to generate the quality report. Format: `projects/{project}/locations/{location}/evaluationRuns/{evaluationRun}`. (Source inconsistency: `apps.evaluationRuns.get` uses `projects/{project}/locations/{location}/apps/{app}/evaluationRuns/{evaluationRun}`; see Notes.) |
| `generalIssues` | `array<QualityReportIssue>` | Optional. General issues not specific to any agent. |
| `issues` | `array<QualityReportAgentIssues>` | Optional. The issues grouped by agent. |

### `QualityReportAgentIssues` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Optional. The name of the agent to which the issues are related. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `issues` | `array<QualityReportIssue>` | Optional. List of issues found for this agent. |

### `QualityReportIssue` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the issue found. |
| `occurrenceCount` | integer (int32) | Optional. How many times this issue occurred. |
| `proposedSolution` | string | Optional. Proposed solution to fix the issue by modifying instructions or tools. |

### `RedactionConfig` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplate` | string | Optional. DLP (https://cloud.google.com/dlp/docs) deidentify template name to instruct on how to de-identify content. Format: `projects/{project}/locations/{location}/deidentifyTemplates/{deidentify_template}` |
| `enableRedaction` | boolean | Optional. If `true`, redaction will be applied in various logging scenarios, including conversation history, Cloud Logging and audio recording. |
| `inspectTemplate` | string | Optional. DLP (https://cloud.google.com/dlp/docs) inspect template name to configure detection of sensitive data types. Format: `projects/{project}/locations/{location}/inspectTemplates/{inspect_template}` |

### `RemoteA2aConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentCard` | AgentCard | Optional. The full agent card defined inline. In `v1beta`, mutually exclusive with `agentRegistry` (proto `oneof agent_spec`; set at most one; not confirmed for `v1`; see Notes). |
| `agentRegistry` | string | Optional. Reference to the agent in the Agent Registry. Format: `projects/{project}/locations/{location}/agents/{agent}` In `v1beta`, mutually exclusive with `agentCard` (proto `oneof agent_spec`; set at most one; not confirmed for `v1`; see Notes). |
| `apiAuthentication` | ApiAuthentication | Optional. Authentication configuration for calling the remote agent. Optional if the registry reference already handles authentication. |
| `contextId` | string | Optional. If not empty, interactions with the remote A2A agent will use this context ID. This context_id field can refer to a session variable like `$context.variables.order_agent_session_id`. |
| `inputVariableMapping` | `map<string, string>` | Optional. Mapping of input variable names of remote agent to GECX variable names. |
| `outputVariableMapping` | `map<string, string>` | Optional. Mapping of output variable names of remote agent to GECX variable names. |
| `streamingEnabled` | boolean | Optional. Whether streaming is enabled for the remote agent. |

### `RemoteAgentTool` fields

| Field | Type | Description |
|---|---|---|
| `agentCard` | AgentCard | Required. The agent card of the remote agent that this tool invokes. |
| `apiAuthentication` | ApiAuthentication | Optional. Authentication configuration for calling the remote agent. |
| `description` | string | Required. The description of the tool. |
| `inputVariableMapping` | `map<string, string>` | Optional. Mapping of input variable names of remote agent to GECX variable names. |
| `name` | string | Required. The name of the tool. |
| `outputVariableMapping` | `map<string, string>` | Optional. Mapping of output variable names of remote agent to GECX variable names. |
| `statefulAgent` | boolean | Optional. When enabled, the interaction between the CXAS app and the remote agent will share the same context. If the remote agent returns a context_id, it will be persisted for the entirety of the session for this remote agent tool. |

### `RetrieveToolSchemaRequest` fields

| Field | Type | Description |
|---|---|---|
| `tool` | string | Optional. The name of the tool to retrieve the schema for. Format: projects/{project}/locations/{location}/apps/{app}/tools/{tool} Mutually exclusive with `toolsetTool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `toolsetTool` | ToolsetTool | Optional. The toolset tool to retrieve the schema for. Only one tool should match the predicate from the toolset. Otherwise, an error will be returned. Mutually exclusive with `tool` (proto `oneof tool_identifier`; set at most one; see Notes). |

### `RetrieveToolSchemaResponse` fields

| Field | Type | Description |
|---|---|---|
| `inputSchema` | Schema | The schema of the tool input parameters. |
| `outputSchema` | Schema | The schema of the tool output parameters. |
| `tool` | string | The name of the tool that the schema is for. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` Mutually exclusive with `toolsetTool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `toolsetTool` | ToolsetTool | The toolset tool that the schema is for. Mutually exclusive with `tool` (proto `oneof tool_identifier`; set at most one; see Notes). |

### `RetrieveToolsRequest` fields

| Field | Type | Description |
|---|---|---|
| `bypassPersistenceConfig` | boolean | Optional. If true, the returned tools will contain raw descriptions and schemas directly from the server, bypassing any stored persistence configurations (overrides/snapshots). |
| `toolIds` | `array<string>` | Optional. The identifiers of the tools to retrieve from the toolset. If empty, all tools in the toolset will be returned. |

### `RetrieveToolsResponse` fields

| Field | Type | Description |
|---|---|---|
| `tools` | `array<Tool>` | The list of tools that are included in the specified toolset. |

### `RunAssistantRequest` fields

| Field | Type | Description |
|---|---|---|
| `assistantSession` | string | Required. The assistant session to be used to run the assistant. Format: `projects/{project}/locations/{location}/apps/{app}/assistantSessions/{assistant_session}` |
| `interactionType` | string enum | Optional. Different interaction types for the assistant message. Values: `INTERACTION_TYPE_UNSPECIFIED`, `NEW_MESSAGE`, `POLL`, `DISMISS`. |
| `message` | AssistantMessage | Required. The message to send to the assistant agent. |

### `RunAssistantResponse` fields

| Field | Type | Description |
|---|---|---|
| `output` | AssistantOutput | Required. The output from the assistant agent. |
| `state` | string enum | Output only. The status of the assistant session. Values: `ASSISTANT_SESSION_STATE_UNSPECIFIED`, `PROCESSING`, `IDLE`, `PENDING_REVIEW`. |

### `RunEvaluationRequest` fields

| Field | Type | Description |
|---|---|---|
| `app` | string | Required. The app to evaluate. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `appVersion` | string | Optional. The app version to evaluate. At most one of `app_version` or `deployment` can be set. (Source inconsistency: this schema has no `deployment` field; see Notes.) Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` |
| `config` | EvaluationConfig | Optional. The configuration to use for the run. |
| `displayName` | string | Optional. The display name of the evaluation run. |
| `evaluationDataset` | string | Optional. An evaluation dataset to run. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationDatasets/{evaluationDataset}` |
| `evaluationRunCachingSettings` | EvaluationRunCachingSettings | Optional. The caching settings to use for the evaluation run. |
| `evaluations` | `array<string>` | Optional. List of evaluations to run. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}` |
| `generateLatencyReport` | boolean | Optional. Whether to generate a latency report for the evaluation run. |
| `goldenRunMethod` | string enum | Optional. The method to run the evaluation if it is a golden evaluation. If not set, default to STABLE. Values: `GOLDEN_RUN_METHOD_UNSPECIFIED`, `STABLE`, `NAIVE`. |
| `optimizationConfig` | OptimizationConfig | Optional. Configuration for running the optimization step after the evaluation run. If not set, the optimization step will not be run. |
| `personaRunConfigs` | `array<PersonaRunConfig>` | Optional. The configuration to use for the run per persona. |
| `runCount` | integer (int32) | Optional. The number of times to run the evaluation. If not set, the default value is 1 per golden, and 5 per scenario. |
| `scheduledEvaluationRun` | string | Optional. The resource name of the `ScheduledEvaluationRun` that is triggering this evaluation run. If this field is set, the `scheduled_evaluation_run` field on the created `EvaluationRun` resource will be populated from this value. Format: `projects/{project}/locations/{location}/apps/{app}/scheduledEvaluationRuns/{scheduled_evaluation_run}` |

### `RunEvaluationResultMetricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `status` | string enum | Output only. The status of the evaluation result metrics calculation. Values: `OUTCOME_UNSPECIFIED`, `PASS`, `FAIL`, `SKIPPED`. |

### `RunSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `config` | SessionConfig | Required. The configuration for the session. |
| `inputs` | `array<SessionInput>` | Required. Inputs for the session. |

### `RunSessionResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputs` | `array<SessionOutput>` | Outputs for the session. |

### `ScheduledEvaluationRun` fields

| Field | Type | Description |
|---|---|---|
| `active` | boolean | Optional. Whether this config is active |
| `createTime` | string (google-datetime) | Output only. Timestamp when the scheduled evaluation run was created. |
| `createdBy` | string | Output only. The user who created the scheduled evaluation run. |
| `description` | string | Optional. User-defined description of the scheduled evaluation run. |
| `displayName` | string | Required. User-defined display name of the scheduled evaluation run config. |
| `etag` | string | Output only. Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `lastCompletedRun` | string | Output only. The last successful EvaluationRun of this scheduled execution. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationRuns/{evaluationRun}` |
| `lastUpdatedBy` | string | Output only. The user who last updated the evaluation. |
| `name` | string | Identifier. The unique identifier of the scheduled evaluation run config. Format: projects/{projectId}/locations/{locationId}/apps/{appId}/scheduledEvaluationRuns/{scheduledEvaluationRunId} |
| `nextScheduledExecutionTime` | string (google-datetime) | Output only. The next time this is scheduled to execute |
| `request` | RunEvaluationRequest | Required. The RunEvaluationRequest to schedule |
| `schedulingConfig` | ScheduledEvaluationRunSchedulingConfig | Required. Configuration for the timing and frequency with which to execute the evaluations. |
| `totalExecutions` | integer (int32) | Output only. The total number of times this run has been executed |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the evaluation was last updated. |

### `ScheduledEvaluationRunSchedulingConfig` fields

| Field | Type | Description |
|---|---|---|
| `daysOfWeek` | `array<integer (int32)>` | Optional. The days of the week to run the eval. Applicable only for Weekly and Biweekly frequencies. 1 is Monday, 2 is Tuesday, ..., 7 is Sunday. |
| `frequency` | string enum | Required. The frequency with which to run the eval Values: `FREQUENCY_UNSPECIFIED`, `NONE`, `DAILY`, `WEEKLY`, `BIWEEKLY`. |
| `startTime` | string (google-datetime) | Required. Timestamp when the eval should start. |

### `Schema` fields

| Field | Type | Description |
|---|---|---|
| `additionalProperties` | Schema | Optional. Can either be a boolean or an object, controls the presence of additional properties. (Source inconsistency: this field is typed `Schema`; see Notes.) |
| `anyOf` | `array<Schema>` | Optional. The value should be validated against any (one or more) of the subschemas in the list. |
| `default` | any | Optional. Default value of the data. |
| `defs` | `map<string, Schema>` | Optional. A map of definitions for use by `ref`. Only allowed at the root of the schema. |
| `description` | string | Optional. The description of the data. |
| `enum` | `array<string>` | Optional. Possible values of the element of primitive type with enum format. Examples: 1. We can define direction as : `{"type":"STRING","enum":["EAST","NORTH","SOUTH","WEST"]}` 2. We can define apartment number as : `{"type":"INTEGER","enum":["101","201","301"]}` |
| `items` | Schema | Optional. Schema of the elements of Type.ARRAY. |
| `maxItems` | string (int64) | Optional. Maximum number of the elements for Type.ARRAY. |
| `maximum` | number (double) | Optional. Maximum value for Type.INTEGER and Type.NUMBER. |
| `minItems` | string (int64) | Optional. Minimum number of the elements for Type.ARRAY. |
| `minimum` | number (double) | Optional. Minimum value for Type.INTEGER and Type.NUMBER. |
| `nullable` | boolean | Optional. Indicates if the value may be null. |
| `prefixItems` | `array<Schema>` | Optional. Schemas of initial elements of Type.ARRAY. |
| `properties` | `map<string, Schema>` | Optional. Properties of Type.OBJECT. |
| `ref` | string | Optional. Allows indirect references between schema nodes. The value should be a valid reference to a child of the root `defs`. For example, the following schema defines a reference to a schema node named "Pet": `{"type":"OBJECT","properties":{"pet":{"ref":"#/defs/Pet"}},"defs":{"Pet":{"type":"OBJECT","properties":{"name":{"type":"STRING"}}}}}` The value of the "pet" property is a reference to the schema node named "Pet". The `pet` node has no `type` although `Schema.type` is marked Required; see Notes. See details in https://json-schema.org/understanding-json-schema/structuring. |
| `required` | `array<string>` | Optional. Required properties of Type.OBJECT. |
| `title` | string | Optional. The title of the schema. |
| `type` | string enum | Required. The type of the data. Values: `TYPE_UNSPECIFIED`, `STRING`, `INTEGER`, `NUMBER`, `BOOLEAN`, `OBJECT`, `ARRAY`. |
| `uniqueItems` | boolean | Optional. Indicate the items in the array must be unique. Only applies to TYPE.ARRAY. |

### `SecuritySettings` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time of the security settings. |
| `endpointControlPolicy` | EndpointControlPolicy | Optional. Endpoint control related settings. |
| `etag` | string | Output only. Etag of the security settings. |
| `name` | string | Identifier. The unique identifier of the security settings. Format: `projects/{project}/locations/{location}/securitySettings` |
| `updateTime` | string (google-datetime) | Output only. Last update time of the security settings. |

### `ServiceAccountAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `scopes` | `array<string>` | Optional. The OAuth scopes to grant. If not specified, the default scope `https://www.googleapis.com/auth/cloud-platform` is used. |
| `serviceAccount` | string | Required. The email address of the service account used for authentication. CES uses this service account to exchange an access token and the access token is then sent in the `Authorization` header of the request. The service account must have the `roles/iam.serviceAccountTokenCreator` role granted to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. The CES service agent is the principal that receives this role, in the project that contains this service account. When this service account is in another project, the CES pages do not say which project `<PROJECT-NUMBER>` means. The project that holds the CES app is an inference, so before granting, confirm the email of the principal that has `roles/ces.serviceAgent` in the allow policy of that project. Use a service account dedicated to this tool; see Notes. |

### `ServiceDirectoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | Required. The name of Service Directory (https://cloud.google.com/service-directory) service. Format: `projects/{project}/locations/{location}/namespaces/{namespace}/services/{service}`. Location of the service directory must be the same as the location of the app. |

### `SessionCheckpoint` fields

| Field | Type | Description |
|---|---|---|
| `userIntent` | string | Inferred user goal or topic for the session (e.g. "Building E-Commerce Support Agent"). |

### `SessionConfig` fields

| Field | Type | Description |
|---|---|---|
| `deployment` | string | Optional. The deployment of the app to use for the session. Format: `projects/{project}/locations/{location}/apps/{app}/deployments/{deployment}` |
| `enableTextStreaming` | boolean | Optional. Whether to stream text output from the model to the client incrementally as it is generated. Defaults to `false`. \* When disabled, the model's text output is buffered, and each text output sent to the client is a complete sentence. Clients can render each text output on a new line. \* When enabled, each text output may contain only part of a sentence. Clients should concatenate consecutive text outputs to render the complete response. NOTE: This is only supported for text (non-voice) sessions using StreamRunSession or BidiRunSession. |
| `entryAgent` | string | Optional. The entry agent to handle the session. If not specified, the session will be handled by the root agent of the app. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `excludeDiagnosticInfo` | boolean | Optional. Whether to exclude diagnostic info from the session output. |
| `historicalContexts` | `array<Message>` | Optional. The historical context of the session, including user inputs, agent responses, and other messages. Typically, CES agent would manage session automatically so client doesn't need to explicitly populate this field. However, client can optionally override the historical contexts to force the session start from certain state. |
| `includeLlmThoughtSummary` | boolean | Optional. Whether to include LLM thought summaries in the session outputs. |
| `includeProgressUpdate` | boolean | Optional. Whether to include intermediate processing update to the client. If enabled, the update will be sent back in SessionOutput.progress. |
| `inputAudioConfig` | InputAudioConfig | Optional. Configuration for processing the input audio. |
| `outputAudioConfig` | OutputAudioConfig | Optional. Configuration for generating the output audio. |
| `remoteDialogflowQueryParameters` | SessionConfigRemoteDialogflowQueryParameters | Optional. QueryParameters (https://cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#queryparameters) to send to the remote Dialogflow (https://cloud.google.com/dialogflow/cx/docs/concept/console-conversational-agents) agent when the session control is transferred to the remote agent. |
| `timeZone` | string | Optional. The time zone of the user. If provided, the agent will use the time zone for date and time related variables. Otherwise, the agent will use the time zone specified in the App.time_zone_settings. The format is the IANA Time Zone Database time zone, e.g. "America/Los_Angeles". |
| `useToolFakes` | boolean | Optional. Whether to use tool fakes for the session. If this field is set, the agent will attempt use tool fakes instead of calling the real tools. |

### `SessionConfigRemoteDialogflowQueryParameters` fields

| Field | Type | Description |
|---|---|---|
| `endUserMetadata` | `map<string, any>` | Optional. The end user metadata to be sent in QueryParameters (https://cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#queryparameters). |
| `payload` | `map<string, any>` | Optional. The payload to be sent in QueryParameters (https://cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#queryparameters). |
| `webhookHeaders` | `map<string, string>` | Optional. The HTTP headers to be sent as webhook_headers in QueryParameters (https://cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#queryparameters). |

### `SessionInput` fields

| Field | Type | Description |
|---|---|---|
| `audio` | string (byte) | Optional. Audio data from the end user. Mutually exclusive with `text`, `dtmf`, `toolResponses`, `image`, `blob`, `variables`, `event` (proto `oneof input_type`; set at most one; see Notes). |
| `blob` | Blob | Optional. Blob data from the end user. Mutually exclusive with `text`, `dtmf`, `audio`, `toolResponses`, `image`, `variables`, `event` (proto `oneof input_type`; set at most one; see Notes). |
| `dtmf` | string | Optional. DTMF digits from the end user. Mutually exclusive with `text`, `audio`, `toolResponses`, `image`, `blob`, `variables`, `event` (proto `oneof input_type`; set at most one; see Notes). |
| `event` | Event | Optional. Event input. Mutually exclusive with `text`, `dtmf`, `audio`, `toolResponses`, `image`, `blob`, `variables` (proto `oneof input_type`; set at most one; see Notes). |
| `image` | Image | Optional. Image data from the end user. Mutually exclusive with `text`, `dtmf`, `audio`, `toolResponses`, `blob`, `variables`, `event` (proto `oneof input_type`; set at most one; see Notes). |
| `recordingControl` | string enum | Optional. Whether the conversation may be recorded and logged from here on. Use this when the app, rather than the agent, decides what may be kept: for example when the end user has to consent to being recorded before anything about the call can be stored. The value stays in effect until the client sends a different one, so it only needs to be sent when the answer changes. Whatever is in effect when a turn completes decides that turn, both whether its audio reaches the recording bucket and whether its transcript reaches conversation history, BigQuery and Cloud Logging. It covers the agent's side of the turn as well as the end user's. Turns that complete before the client first sends this are recorded according to the app's logging settings, as though the field did not exist. (Source inconsistency: when `LoggingSettings.requiredRecordingConsent` is `true`, that field says recording stays off until this field is first sent; see Notes.) If more than one input in the same request sets it, the last one wins. Values: `RECORDING_CONTROL_UNSPECIFIED`, `RECORDING_ENABLED`, `RECORDING_DISABLED`. |
| `text` | string | Optional. Text data from the end user. Mutually exclusive with `dtmf`, `audio`, `toolResponses`, `image`, `blob`, `variables`, `event` (proto `oneof input_type`; set at most one; see Notes). |
| `toolResponses` | ToolResponses | Optional. Execution results for the tool calls from the client. Mutually exclusive with `text`, `dtmf`, `audio`, `image`, `blob`, `variables`, `event` (proto `oneof input_type`; set at most one; see Notes). |
| `variables` | `map<string, any>` | Optional. Contextual variables for the session, keyed by name. Only variables declared in the app will be used by the CES agent. Unrecognized variables will still be sent to the Dialogflow agent as additional session parameters. Mutually exclusive with `text`, `dtmf`, `audio`, `toolResponses`, `image`, `blob`, `event` (proto `oneof input_type`; set at most one; see Notes). |
| `willContinue` | boolean | Optional. A flag to indicate if the current message is a fragment of a larger input in the bidi streaming session. When set to `true`, the agent defers processing until it receives a subsequent message where `will_continue` is `false`, or until the system detects an endpoint in the audio input. NOTE: This field does not apply to audio and DTMF inputs, as they are always processed automatically based on the endpointing signal. |

### `SessionOutput` fields

| Field | Type | Description |
|---|---|---|
| `audio` | string (byte) | Output audio from the CES agent. Mutually exclusive with `text`, `toolCalls`, `citations`, `googleSearchSuggestions`, `endSession`, `payload` (proto `oneof output_type`; set at most one; see Notes). In `v1beta` also with `image`, `progress`; not confirmed for `v1`. |
| `citations` | Citations | Citations that provide the source information for the agent's generated text. Mutually exclusive with `text`, `audio`, `toolCalls`, `googleSearchSuggestions`, `endSession`, `payload` (proto `oneof output_type`; set at most one; see Notes). In `v1beta` also with `image`, `progress`; not confirmed for `v1`. |
| `diagnosticInfo` | SessionOutputDiagnosticInfo | Optional. Diagnostic information contains execution details during the processing of the input. Only populated in the last SessionOutput (with `turn_completed=true`) for each turn. |
| `endSession` | EndSession | Indicates the session has ended. Mutually exclusive with `text`, `audio`, `toolCalls`, `citations`, `googleSearchSuggestions`, `payload` (proto `oneof output_type`; set at most one; see Notes). In `v1beta` also with `image`, `progress`; not confirmed for `v1`. |
| `googleSearchSuggestions` | GoogleSearchSuggestions | The suggestions returned from Google Search as a result of invoking the GoogleSearchTool. Mutually exclusive with `text`, `audio`, `toolCalls`, `citations`, `endSession`, `payload` (proto `oneof output_type`; set at most one; see Notes). In `v1beta` also with `image`, `progress`; not confirmed for `v1`. |
| `image` | Image | Output image from the CES agent. In `v1beta`, mutually exclusive with `text`, `audio`, `toolCalls`, `citations`, `googleSearchSuggestions`, `endSession`, `payload`, `progress` (proto `oneof output_type`; set at most one; not confirmed for `v1`; see Notes). |
| `payload` | `map<string, any>` | Custom payload with structured output from the CES agent. Mutually exclusive with `text`, `audio`, `toolCalls`, `citations`, `googleSearchSuggestions`, `endSession` (proto `oneof output_type`; set at most one; see Notes). In `v1beta` also with `image`, `progress`; not confirmed for `v1`. |
| `progress` | string | Intermediate progress update from the CES agent. In `v1beta`, mutually exclusive with `text`, `audio`, `toolCalls`, `citations`, `googleSearchSuggestions`, `endSession`, `payload`, `image` (proto `oneof output_type`; set at most one; not confirmed for `v1`; see Notes). |
| `text` | string | Output text from the CES agent. Mutually exclusive with `audio`, `toolCalls`, `citations`, `googleSearchSuggestions`, `endSession`, `payload` (proto `oneof output_type`; set at most one; see Notes). In `v1beta` also with `image`, `progress`; not confirmed for `v1`. |
| `toolCalls` | ToolCalls | Request for the client to execute the tools. Mutually exclusive with `text`, `audio`, `citations`, `googleSearchSuggestions`, `endSession`, `payload` (proto `oneof output_type`; set at most one; see Notes). In `v1beta` also with `image`, `progress`; not confirmed for `v1`. |
| `turnCompleted` | boolean | If true, the CES agent has detected the end of the current conversation turn and will provide no further output for this turn. |
| `turnIndex` | integer (int32) | Indicates the sequential order of conversation turn to which this output belongs to, starting from 1. |

### `SessionOutputDiagnosticInfo` fields

| Field | Type | Description |
|---|---|---|
| `messages` | `array<Message>` | List of the messages that happened during the processing. |
| `rootSpan` | Span | A trace of the entire request processing, represented as a root span. This span can contain nested child spans for specific operations. |

### `Span` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, any>` | Output only. Key-value attributes associated with the span. |
| `childSpans` | `array<Span>` | Output only. The child spans that are nested under this span. |
| `duration` | string (google-duration) | Output only. The duration of the span. |
| `endTime` | string (google-datetime) | Output only. The end time of the span. |
| `name` | string | Output only. The name of the span. |
| `startTime` | string (google-datetime) | Output only. The start time of the span. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StreamChatAiAssistantRequest` fields

| Field | Type | Description |
|---|---|---|
| `attachOnly` | boolean | Optional. Optional flag to attach to an existing in-flight turn without submitting a new message. |
| `attachedGcsUris` | `array<string>` | Optional. Cloud Storage URIs for files uploaded by the user during this turn. Example: "gs://cxas-transient-uploads/uuid/prd.pdf" |
| `clientCapabilities` | `array<string enum>` | Optional. Response features this client can render. The server only emits events that need a capability (e.g. `confirmation_request`) when the capability is declared, so older clients never receive events they would silently drop. Values: `CLIENT_CAPABILITY_UNSPECIFIED`, `CONFIRMATION_CARDS`, `CLIENT_MANAGED_LRO`, `PROJECT_SCOPE`. |
| `confirmationResponse` | AssistantConfirmationResponse | Optional. The user's answer to a pending AssistantConfirmationRequest. When set, the server resumes the paused agent with this answer instead of (or in addition to) starting a new prompt turn. |
| `contextToken` | string | Optional. Opaque onboarding context token returned by SessionService.GenerateOnboardingSuggestions. When set and still fresh, the server reuses the onboarding snapshot computed for the zero state instead of recomputing it for the first conversation turn. |
| `message` | string | Optional. The message to send to the assistant agent. May be empty when `confirmation_response` is set (answering a pending confirmation without adding a new message); at least one of the two must be provided. (Source inconsistency: `attachOnly`, `operationCompletedEvent` and `resumeFromSequenceNumber` describe requests that attach or resume instead of sending a new prompt; see Notes.) |
| `operationCompletedEvent` | OperationCompletedEvent | Optional. Resumes an assistant session paused waiting for a client-managed long-running operation to complete. |
| `resumeFromSequenceNumber` | string (int64) | Optional. Optional cursor to resume and replay events from an in-flight or completed turn. |

### `StreamChatAiAssistantResponse` fields

| Field | Type | Description |
|---|---|---|
| `artifactChunk` | ArtifactChunk | Generated-document artifact event (live preview deltas + final Cloud Storage pointer). In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `confirmationRequest` | AssistantConfirmationRequest | A blocking confirmation the agent paused on. The agent resumes when the answer arrives on a later request's `confirmation_response`. Only sent to clients that declared the CONFIRMATION_CARDS capability on the request. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `eventId` | string | Unique identifier for the event. |
| `eventTime` | string (google-datetime) | Timestamp when the event occurred. |
| `handoff` | TurnHandoffEvent | Tells the client to silently reconnect with resume_from_sequence_number: the task serving this stream is going away and the turn will continue elsewhere. Not an error; the stream completes normally after this event. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `optionQuestionsChunk` | OptionQuestionsChunk | Structured clarification options parsed out of the model turn. The console renders these as a selectable option list instead of raw text. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `resumeSnapshot` | TurnResumeSnapshot | A compacted replay of an in-flight turn, sent as the first event of every attach or resume before any live event. The client replaces any locally rendered state for this turn with the snapshot's contents. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `sequenceNumber` | string (int64) | Optional. Monotonically increasing sequence number for this session turn. |
| `sessionCheckpoint` | SessionCheckpoint | Session checkpoint/compaction recap event containing user intent and rolling summary. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `status` | Status | Simple status update. In `v1beta`, mutually exclusive with `textChunk`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `textChunk` | string | Text Token (for streaming Gemini responses word-by-word). In `v1beta`, mutually exclusive with `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `thoughtChunk` | string | Thought text chunk (agent's reasoning before generating response). In `v1beta`, mutually exclusive with `textChunk`, `status`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `toolCall` | ToolCall | Tool call execution event. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `toolResponse` | ToolResponse | Tool call response event. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `turnCompleted` | TurnCompletedEvent | The turn has ended. Sent as the last event of every turn, on the original stream and on every attached or resumed stream, so clients can end the turn on an explicit signal instead of inferring it from stream closure. In `v1beta`, mutually exclusive with `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff` (proto `oneof event`; set at most one; not confirmed for `v1`; see Notes). |
| `turnInProgress` | boolean | Optional. Indicates whether the turn is still actively running in the background. |
| `turnMetadata` | TurnMetadata | Optional. Turn-level metadata and intent categorization. |
| `uiEvent` | UiEvent | Optional. UI event payload. |

### `SynthesizeSpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `instruction` | string | Optional. The instruction used to synthesize speech when using a generative model. |
| `model` | string | Optional. The model used to synthesize audio. Currently supported values: - "gemini-3.1-flash-tts-preview" If empty, Chirp3-HD is used. |
| `speakingRate` | number (double) | Optional. The speaking rate/speed in the range \[0.25, 2.0\]. 1.0 is the normal native speed supported by the specific voice. 2.0 is twice as fast, and 0.5 is half as fast. Values outside of the range \[0.25, 2.0\] will return an error. |
| `voice` | string | Optional. The name of the voice. If not set, the service will choose a voice based on the other parameters such as language_code. For the list of available voices, please refer to Supported voices and languages (https://cloud.google.com/text-to-speech/docs/voices) from Cloud Text-to-Speech. |

### `SystemTool` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. The description of the system tool. |
| `name` | string | Required. The name of the system tool. |

### `TestPersonaVoiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `personaId` | string | Required. The persona ID to test the voice for. Also accepts "default". |
| `text` | string | Required. The text to test the voice for. |

### `TestPersonaVoiceResponse` fields

| Field | Type | Description |
|---|---|---|
| `audio` | string (byte) | The audio data bytes of the synthesized voice. |

### `TimeZoneSettings` fields

| Field | Type | Description |
|---|---|---|
| `timeZone` | string | Optional. The time zone of the app from the time zone database (https://www.iana.org/time-zones), e.g., America/Los_Angeles, Europe/Paris. |

### `TlsConfig` fields

| Field | Type | Description |
|---|---|---|
| `caCerts` | `array<TlsConfigCaCert>` | Required. Specifies a list of allowed custom CA certificates for HTTPS verification. |

### `TlsConfigCaCert` fields

| Field | Type | Description |
|---|---|---|
| `cert` | string (byte) | Required. The allowed custom CA certificates (in DER format) for HTTPS verification. This overrides the default SSL trust store. If this is empty or unspecified, CES will use Google's default trust store to verify certificates. N.B. Make sure the HTTPS server certificates are signed with "subject alt name". For instance a certificate can be self-signed using the following command: `openssl x509 -req -days 200 -in example.com.csr -signkey example.com.key -outform DER -out example.com.der -extfile <(printf "\nsubjectAltName='DNS:www.example.com'")` (corrected, and needs bash or zsh; see Notes for the base64 step). |
| `displayName` | string | Required. The name of the allowed custom CA certificates. This can be used to disambiguate the custom CA certificates. |

### `Tool` fields

| Field | Type | Description |
|---|---|---|
| `agentTool` | AgentTool | Optional. The agent tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `clientFunction` | ClientFunction | Optional. The client function. Mutually exclusive with `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `connectorTool` | ConnectorTool | Optional. The Integration Connector tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `createTime` | string (google-datetime) | Output only. Timestamp when the tool was created. |
| `dataStoreTool` | DataStoreTool | Optional. The data store tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `displayName` | string | Output only. The display name of the tool, derived based on the tool's type. For example, display name of a ClientFunction is derived from its `name` property. |
| `etag` | string | Etag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `executionType` | string enum | Optional. The execution type of the tool. Values: `EXECUTION_TYPE_UNSPECIFIED`, `SYNCHRONOUS`, `ASYNCHRONOUS`. `EXECUTION_TYPE_UNSPECIFIED` defaults to `SYNCHRONOUS`. |
| `fileSearchTool` | FileSearchTool | Optional. The file search tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `generatedSummary` | string | Output only. If the tool is generated by the LLM assistant, this field contains a descriptive summary of the generation. |
| `googleSearchTool` | GoogleSearchTool | Optional. The google search tool. Mutually exclusive with `clientFunction`, `openApiTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `mcpTool` | McpTool | Optional. The MCP tool. An MCP tool cannot be created or updated directly and is managed by the MCP toolset. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `name` | string | Identifier. The resource name of the tool. Format: \* `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` for standalone tools. \* `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}/tools/{tool}` for tools retrieved from a toolset. These tools are dynamic and output-only; they cannot be referenced directly where a tool is expected. |
| `openApiTool` | OpenApiTool | Optional. The open API tool. Mutually exclusive with `clientFunction`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `pythonFunction` | PythonFunction | Optional. The python function tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `readOnly` | boolean | Output only. Indicates whether the tool is read-only. If true, the tool cannot be modified by the user. |
| `remoteAgentTool` | RemoteAgentTool | Optional. The remote agent tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `systemTool` | SystemTool | Optional. The system tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `agentTool`, `widgetTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |
| `timeout` | string (google-duration) | Optional. The timeout for the tool execution. If not set, the default timeout is 30 seconds for `SYNCHRONOUS` tools and 60 seconds for `ASYNCHRONOUS` tools. |
| `toolFakeConfig` | ToolFakeConfig | Optional. Configuration for tool behavior in fake mode. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the tool was last updated. |
| `widgetTool` | WidgetTool | Optional. The widget tool. Mutually exclusive with `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `remoteAgentTool` (proto `oneof tool_type`; set at most one; see Notes). |

### `ToolCall` fields

| Field | Type | Description |
|---|---|---|
| `agentName` | string | Output only. Human-readable name of the agent that issued this call, e.g. "Contract Architect". Empty when the root agent issued it. |
| `args` | `map<string, any>` | Optional. The input parameters and values for the tool in JSON object format. |
| `displayName` | string | Output only. Display name of the tool. |
| `id` | string | Optional. The unique identifier of the tool call. If populated, the client should return the execution result with the matching ID in ToolResponse. |
| `parentToolCallId` | string | Output only. The id of the tool call that caused this one, when it was issued by a sub-agent working on behalf of a parent call. Empty for top-level calls. Lets a client group a sub-agent's work under the call that started it instead of rendering every step as a sibling. |
| `targetApp` | string | Output only. The app this call targets, derived by the assistant from the call's resource arguments: an app resource name, `PROJECT` for location-scoped tools, or empty for session-local tools. Set only in project-scoped assistant sessions. |
| `tool` | string | Optional. The name of the tool to execute. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` Mutually exclusive with `toolsetTool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `toolsetTool` | ToolsetTool | Optional. The toolset tool to execute. Mutually exclusive with `tool` (proto `oneof tool_identifier`; set at most one; see Notes). |

### `ToolCalls` fields

| Field | Type | Description |
|---|---|---|
| `toolCalls` | `array<ToolCall>` | Optional. The list of tool calls to execute. |

### `ToolFakeConfig` fields

| Field | Type | Description |
|---|---|---|
| `codeBlock` | CodeBlock | Optional. Code block which will be executed instead of a real tool call. |
| `enableFakeMode` | boolean | Optional. Whether the tool is using fake mode. |

### `ToolResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentName` | string | Output only. Human-readable name of the agent that issued this call, e.g. "Contract Architect". Empty when the root agent issued it. |
| `displayName` | string | Output only. Display name of the tool. |
| `id` | string | Optional. The matching ID of the tool call the response is for. |
| `parentToolCallId` | string | Output only. The id of the tool call that caused this one, when it was issued by a sub-agent working on behalf of a parent call. Empty for top-level calls. Lets a client group a sub-agent's work under the call that started it instead of rendering every step as a sibling. |
| `response` | `map<string, any>` | Required. The tool execution result in JSON object format. Use "output" key to specify tool response and "error" key to specify error details (if any). If "output" and "error" keys are not specified, then whole "response" is treated as tool execution result. |
| `targetApp` | string | Output only. The app the executed tool targeted; mirrors ToolCall.target_app. |
| `tool` | string | Optional. The name of the tool to execute. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` Mutually exclusive with `toolsetTool` (proto `oneof tool_identifier`; set at most one; see Notes). |
| `toolsetTool` | ToolsetTool | Optional. The toolset tool that got executed. Mutually exclusive with `tool` (proto `oneof tool_identifier`; set at most one; see Notes). |

### `ToolResponses` fields

| Field | Type | Description |
|---|---|---|
| `toolResponses` | `array<ToolResponse>` | Optional. The list of tool execution results. |

### `Toolset` fields

| Field | Type | Description |
|---|---|---|
| `connectorToolset` | ConnectorToolset | Optional. A toolset that generates tools from an Integration Connectors Connection. Mutually exclusive with `mcpToolset`, `openApiToolset` (proto `oneof toolset_type`; set at most one; see Notes). |
| `createTime` | string (google-datetime) | Output only. Timestamp when the toolset was created. |
| `description` | string | Optional. The description of the toolset. |
| `displayName` | string | Optional. The display name of the toolset. Must be unique within the same app. |
| `etag` | string | ETag used to ensure the object hasn't changed during a read-modify-write operation. If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.) |
| `executionType` | string enum | Optional. The execution type of the tools in the toolset. Values: `EXECUTION_TYPE_UNSPECIFIED`, `SYNCHRONOUS`, `ASYNCHRONOUS`. `EXECUTION_TYPE_UNSPECIFIED` defaults to `SYNCHRONOUS`. |
| `mcpToolset` | McpToolset | Optional. A toolset that contains a list of tools that are offered by the MCP server. Mutually exclusive with `openApiToolset`, `connectorToolset` (proto `oneof toolset_type`; set at most one; see Notes). |
| `name` | string | Identifier. The unique identifier of the toolset. Format: `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}` |
| `openApiToolset` | OpenApiToolset | Optional. A toolset that contains a list of tools that are defined by an OpenAPI schema. Mutually exclusive with `mcpToolset`, `connectorToolset` (proto `oneof toolset_type`; set at most one; see Notes). |
| `timeout` | string (google-duration) | Optional. The timeout for the toolset execution. If not set, the default timeout is 30 seconds for `SYNCHRONOUS` toolsets and 60 seconds for `ASYNCHRONOUS` toolsets. |
| `toolFakeConfig` | ToolFakeConfig | Optional. Configuration for tools behavior in fake mode. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the toolset was last updated. |

### `ToolsetTool` fields

| Field | Type | Description |
|---|---|---|
| `toolId` | string | Optional. The tool ID to filter the tools to retrieve the schema for. |
| `toolset` | string | Required. The resource name of the Toolset from which this tool is derived. Format: `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}` |

### `TransferRule` fields

| Field | Type | Description |
|---|---|---|
| `childAgent` | string | Required. The resource name of the child agent the rule applies to. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |
| `deterministicTransfer` | TransferRuleDeterministicTransfer | Optional. A rule that immediately transfers to the target agent when the condition is met. Mutually exclusive with `disablePlannerTransfer` (proto `oneof rule_type`; set at most one; see Notes). |
| `direction` | string enum | Required. The direction of the transfer. Values: `DIRECTION_UNSPECIFIED`, `PARENT_TO_CHILD`, `CHILD_TO_PARENT`. |
| `disablePlannerTransfer` | TransferRuleDisablePlannerTransfer | Optional. Rule that prevents the planner from transferring to the target agent. Mutually exclusive with `deterministicTransfer` (proto `oneof rule_type`; set at most one; see Notes). |

### `TransferRuleDeterministicTransfer` fields

| Field | Type | Description |
|---|---|---|
| `expressionCondition` | ExpressionCondition | Optional. A rule that evaluates a session state condition. If the condition evaluates to true, the transfer occurs. Mutually exclusive with `pythonCodeCondition` (proto `oneof condition_type`; set at most one; see Notes). |
| `pythonCodeCondition` | PythonCodeCondition | Optional. A rule that uses Python code block to evaluate the conditions. If the condition evaluates to true, the transfer occurs. Mutually exclusive with `expressionCondition` (proto `oneof condition_type`; set at most one; see Notes). |

### `TransferRuleDisablePlannerTransfer` fields

| Field | Type | Description |
|---|---|---|
| `expressionCondition` | ExpressionCondition | Required. If the condition evaluates to true, planner will not be allowed to transfer to the target agent. |

### `TriggerAction` fields

| Field | Type | Description |
|---|---|---|
| `generativeAnswer` | TriggerActionGenerativeAnswer | Optional. Respond with a generative answer. Mutually exclusive with `respondImmediately`, `transferAgent` (proto `oneof action`; set at most one; see Notes). |
| `respondImmediately` | TriggerActionRespondImmediately | Optional. Immediately respond with a preconfigured response. Mutually exclusive with `transferAgent`, `generativeAnswer` (proto `oneof action`; set at most one; see Notes). |
| `transferAgent` | TriggerActionTransferAgent | Optional. Transfer the conversation to a different agent. Mutually exclusive with `respondImmediately`, `generativeAnswer` (proto `oneof action`; set at most one; see Notes). |

### `TriggerActionGenerativeAnswer` fields

| Field | Type | Description |
|---|---|---|
| `prompt` | string | Required. The prompt to use for the generative answer. |

### `TriggerActionRespondImmediately` fields

| Field | Type | Description |
|---|---|---|
| `responses` | `array<TriggerActionResponse>` | Required. The canned responses for the agent to choose from. The response is chosen randomly. |

### `TriggerActionResponse` fields

| Field | Type | Description |
|---|---|---|
| `disabled` | boolean | Optional. Whether the response is disabled. Disabled responses are not used by the agent. |
| `text` | string | Required. Text for the agent to respond with. |

### `TriggerActionTransferAgent` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | Required. The name of the agent to transfer the conversation to. The agent must be in the same app as the current agent. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |

### `TurnCompletedEvent` fields

| Field | Type | Description |
|---|---|---|
| `finalSequenceNumber` | string (int64) | Sequence number of the last event the turn produced. A client whose cursor is lower missed content and should reload the session to see it. |
| `reason` | string enum | Why the turn ended. Values: `REASON_UNSPECIFIED`, `COMPLETED`, `ABANDONED`, `RESUME_UNAVAILABLE`. |
| `touchedApps` | `array<string>` | Apps this turn targeted or changed, so the console can refresh exactly those apps' stores. Project-scoped sessions only. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `turnId` | string | Identifier of the turn that ended; matches TurnResumeSnapshot.turn_id and ActiveTurnInfo.turn_id. |

### `TurnHandoffEvent` fields

| Field | Type | Description |
|---|---|---|
| `reason` | string enum | Why the stream is handing off. Values: `REASON_UNSPECIFIED`, `SERVER_RESTART`. |
| `turnId` | string | Identifies the turn to resume. |

### `TurnMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contractDraftComplete` | boolean | Set on the terminal event of a contract draft whose every placeholder is resolved (contract_progress is 100%), whether or not the draft was published. Clients complete and dismiss the contract progress display on it; publication is reported separately by contract_finalized. |
| `contractFinalized` | boolean | Set on the final artifact event of a turn whose contract draft was published (a revision was activated). Terminal for the clarification flow of this draft: contract_progress is authoritative and complete. |
| `contractRelated` | boolean | Indicates whether this assistant turn was contract-related (e.g. contract drafting, alignment, extraction, or revision). |
| `contractStreamingPhase` | string enum | Set only on in-flight progress estimates emitted while a contract artifact fence is streaming, and on the revision-turn-start event. Unset on authoritative payloads. Values: `CONTRACT_STREAMING_PHASE_UNSPECIFIED`, `DRAFTING`, `REVISING`. |

### `TurnResumeSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `events` | `array<StreamChatAiAssistantResponse>` | Compacted events reconstructing the turn's visible output, in render order, using the same event shapes as live streaming. |
| `orphanDeadlineTime` | string (google-datetime) | When the turn will be wound down if no client remains attached. |
| `resolvedSequenceNumber` | string (int64) | The position this snapshot represents. Live events follow with sequence_number strictly greater than this. When lower than the resume_from_sequence_number the client requested, flushed progress lags what the client already rendered: the client must discard its rendered content of this turn beyond this position before applying the snapshot. |
| `turnId` | string | Identifies the turn being attached to. |

### `TypedPayload` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. The display name of the payload. |
| `metadata` | `map<string, any>` | Optional. The metadata of the payload. |
| `type` | string | Required. The type of the payload. |
| `value` | `map<string, any>` | Required. The value of the payload. |

### `UiEvent` fields

| Field | Type | Description |
|---|---|---|
| `jsonPayload` | string | The JSON payload representing the A2UI surface. |
| `mimeType` | string | The media type (MIME type) indicating the format of the UI event payload (e.g., "application/json+a2ui"). |

### `UploadEvaluationAudioRequest` fields

| Field | Type | Description |
|---|---|---|
| `audioContent` | string (byte) | Required. The raw audio bytes. The format of the audio must be single-channel LINEAR16 with a sample rate of 16kHz (default InputAudioConfig). |
| `previousAudioGcsUri` | string | Optional. The Google Cloud Storage URI of the previously uploaded audio file to be deleted. Format: `gs://<bucket-name>/<object-name>` |

### `UploadEvaluationAudioResponse` fields

| Field | Type | Description |
|---|---|---|
| `audioGcsUri` | string | The Google Cloud Storage URI where the uploaded audio file is stored. Format: `gs://<bucket-name>/<object-name>` |
| `duration` | string (google-duration) | The duration of the audio. |
| `transcript` | string | The transcript of the audio, generated by Cloud Speech-to-Text. |

### `UserResponseSuggestions` fields

| Field | Type | Description |
|---|---|---|
| `suggestions` | `array<string>` | Required. The assistant suggested user responses. These are suggestions for the user on how to interact with the assistant. |

### `VpcScSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowedOrigins` | `array<string>` | Optional. The allowed HTTP(s) origins that OpenAPI tools in the App are able to directly call when VPC Service Controls are enabled. These strings must match the origin exactly, including the port if specified. For example, "https://example.com" or "https://example.com:443". This list does not yet apply to Python tools that may make direct HTTP calls. |

### `WebSearchQuery` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | The search query text. |
| `uri` | string | The URI to the Google Search results page for the query. |

### `WhatsAppCredentials` fields

| Field | Type | Description |
|---|---|---|
| `authCode` | string | Required. The Meta auth code provided by the embedded signup flow. |
| `businessAccountId` | string | Required. The Business Account ID to use for the phone number. |
| `conversationProfileId` | string | Optional. The Conversation Profile ID to use for the deployment. |
| `phoneNumber` | string | Required. The phone number to register with WhatsApp. |
| `pin` | string | Required. The 6-digit PIN created by the user for two-step verification. |
| `wabaId` | string | Required. The WhatsApp Business Account ID. |

### `WidgetTool` fields

| Field | Type | Description |
|---|---|---|
| `dataMapping` | WidgetToolDataMapping | Optional. The mapping that defines how data from a source tool is mapped to the widget's input parameters. |
| `description` | string | Optional. The description of the widget tool. |
| `name` | string | Required. The display name of the widget tool. |
| `parameters` | Schema | Optional. The input parameters of the widget tool. |
| `textResponseConfig` | WidgetToolTextResponseConfig | Optional. Configuration for always-included text responses. |
| `uiConfig` | `map<string, any>` | Optional. Configuration for rendering the widget. |
| `widgetType` | string enum | Optional. The type of the widget tool. If not specified, the default type will be CUSTOMIZED. (Source inconsistency: `CUSTOMIZED` is not an enum value; see Notes.) Values: `WIDGET_TYPE_UNSPECIFIED`, `CUSTOM`, `PRODUCT_CAROUSEL`, `PRODUCT_DETAILS`, `QUICK_ACTIONS`, `PRODUCT_COMPARISON`, `ADVANCED_PRODUCT_DETAILS`, `SHORT_FORM`, `OVERALL_SATISFACTION`, `ORDER_SUMMARY`, `APPOINTMENT_DETAILS`, `APPOINTMENT_SCHEDULER`, `CONTACT_FORM`. |

### `WidgetToolDataMapping` fields

| Field | Type | Description |
|---|---|---|
| `fieldMappings` | `map<string, string>` | Optional. A map of widget input parameter fields to the corresponding output fields of the source tool. |
| `mode` | string enum | Optional. The mode of the data mapping. Values: `MODE_UNSPECIFIED`, `FIELD_MAPPING`, `PYTHON_SCRIPT`. |
| `pythonFunction` | PythonFunction | Optional. Configuration for a Python function used to transform the source tool's output into the widget's input format. |
| `pythonScript` | string | Deprecated: Use `python_function` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `pythonFunction` (`python_function` in the description). |
| `sourceToolName` | string | Optional. The resource name of the tool that provides the data for the widget (e.g., a search tool or a custom function). Format: `projects/{project}/locations/{location}/agents/{agent}/tools/{tool}` (Source inconsistency: `Tool.name` uses `projects/{project}/locations/{location}/apps/{app}/tools/{tool}`; see Notes.) |

### `WidgetToolTextResponseConfig` fields

| Field | Type | Description |
|---|---|---|
| `staticText` | string | Optional. The static text response to return when type is STATIC. |
| `textResponseInstruction` | string | Optional. Instruction for the LLM on how to generate the text response. Used as the description for the text response parameter if type is LLM_GENERATED. |
| `type` | string enum | Optional. The strategy for providing the text response. Values: `TYPE_UNSPECIFIED`, `NONE`, `LLM_GENERATED`, `STATIC`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `ces` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/ces.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/ces.v1.json, v1beta (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/ces.v1beta.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Completed from the Discovery document: `OpenApiToolset.tlsConfig` stops at "Includes the custom server certificates" in the Discovery documents and the proto (`open_api_toolset.proto` at commit `2ebce05`). The ending is taken from `OpenApiTool.tlsConfig`, and `TlsConfig.caCerts` lists the custom CA certificates allowed for HTTPS verification..
- Corrected from the Discovery document: the `<name_of_variable>` placeholder of the context-variable format, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- Corrected from the Discovery document: the `<PROJECT-NUMBER>` placeholder of the CES service agent address, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- Corrected from the Discovery document: the `<bucket-name>` and `<object-name>` placeholders of the Cloud Storage URI format, which the Discovery text drops, are restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces).
- `etag` in updates: on `Agent`, `Example`, `Guardrail`, `Tool` and `Toolset` the field is not output-only, so send the value from your last read in the update body; an empty value overwrites concurrent changes. Source inconsistency: `App`, `AppVersion` and `Deployment` (and, in v1beta, `Evaluation`, `EvaluationDataset`, `EvaluationExpectation` and `ScheduledEvaluationRun`) mark `etag` as `Output only` but carry the same read-modify-write sentence, and no update method has an `etag` parameter, so the Discovery document and proto do not confirm that an update of these types checks a value; do not rely on it for conflict detection. Each `delete` method of these types has its own optional `etag` query parameter.
- Source inconsistency: `SessionInput.recordingControl` says turns before its first value "are recorded according to the app's logging settings", while `LoggingSettings.requiredRecordingConsent` says that, when true, "a session starts with recording off and stays off until the client sends SessionInput.recording_control". Which sentence applies before the first value with `requiredRecordingConsent: true` is not confirmed for audio recording, conversation history, BigQuery export or Cloud Logging, so do not rely on either as a guarantee that nothing is stored before consent.
- Corrected from the Discovery document: the `TlsConfigCaCert.cert` command is on one line because Discovery flattened the line continuations of the multi-line command in the proto (`google/cloud/ces/v1/common.proto` at commit `2ebce05`), and `-out example.com.crt` is now `-outform DER -out example.com.der` because this field takes DER and `openssl x509` writes PEM by default. Encode the file for this field with `base64 < example.com.der | tr -d '\n' | tr '+/' '-_'`, which gives the padded URL-safe form that both the Discovery format reference and the ProtoJSON format accept. Measured with OpenSSL 4.0.3 under bash and zsh, not against the live API.
- Source inconsistency: `WidgetToolDataMapping.sourceToolName` gives the format `projects/{project}/locations/{location}/agents/{agent}/tools/{tool}` in the Discovery documents and the proto (`widget_tool.proto` at commit `2ebce05`), but neither Discovery document (v1, v1beta) has a `tools` collection under `agents`, and `Tool.name` uses `projects/{project}/locations/{location}/apps/{app}/tools/{tool}`. Which form this field accepts is not confirmed.
- Source inconsistency: `QualityReport.evaluationRuns` gives the format `projects/{project}/locations/{location}/evaluationRuns/{evaluationRun}` (Discovery v1beta and `agent_service.proto` at commit `2ebce05`), without `apps/{app}`, while `apps.evaluationRuns.get` and `ScheduledEvaluationRun.lastCompletedRun` use `projects/{project}/locations/{location}/apps/{app}/evaluationRuns/{evaluationRun}`. To fetch a run, use the `apps.evaluationRuns.get` path. Whether returned values omit `apps/{app}` is not confirmed.
- Source inconsistency: `Schema.additionalProperties` says it "Can either be a boolean or an object", but its type in the Discovery documents and the proto (`schema.proto` at commit `2ebce05`) is the `Schema` message. Send a `Schema` object; no retrieved source confirms that a JSON boolean is accepted.
- Source inconsistency: `StreamChatAiAssistantRequest.message` says at least one of `message` and `confirmationResponse` must be provided, but `attachOnly` attaches "to an existing in-flight turn without submitting a new message", `operationCompletedEvent` "Resumes an assistant session paused waiting for a client-managed long-running operation to complete", and `resumeFromSequenceNumber` is a cursor "to resume and replay events". No retrieved source says whether the requirement applies to those requests, so do not reject them in client-side validation for having no message. Whether the server accepts them without one is not confirmed.
- Added to the Discovery description of `ListOperationsResponse.unreachable`: the REST name and conditions of `returnPartialSuccess`, from the `operations.list` parameter description.
- Added to the Discovery description of `MockedToolCall.tool`: `tool_identifier` is a proto `oneof` group (`mocks.proto` at commit `2ebce05`), so it has no REST JSON field of that name: use `toolId` or `toolset`.
- Source inconsistency: `RunEvaluationRequest.appVersion` says "At most one of `app_version` or `deployment` can be set", but neither the v1beta Discovery document nor `RunEvaluationRequest` in `evaluation.proto` at commit `2ebce05` has a `deployment` field, and `apps.runEvaluation` has no such parameter. Whether a deployment can be specified is not confirmed.
- Source inconsistency: `WidgetTool.widgetType` names `CUSTOMIZED` as the default, but the enum in the Discovery documents (v1, v1beta) and the proto (`widget_tool.proto` at commit `2ebce05`) has `CUSTOM` and no `CUSTOMIZED`. To get the default, omit the field and do not send `CUSTOMIZED`. Whether the default is `CUSTOM` is not confirmed.
- Clarified from the official OpenAPI tool page (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/open-api): the "Customer Engagement Suite" service agent is what "must have" `roles/iam.serviceAccountTokenCreator`, and across projects the permissions are granted in the project that contains the service account. The page does not say on which resource in that project to grant the role. A grant on the project applies to all service accounts in it, so prefer granting it on a service account used only for this tool (see `cx-agent-studio-tools/open-api.md` in this skill). Whether CX Agent Studio accepts the role on a single service account is not stated in the official docs. The IAM page on service account types (https://docs.cloud.google.com/iam/docs/service-account-types) says the email of a project-level service agent "contains the numeric ID for that project". The CES pages do not name that project for a cross-project setup, so reading it as the project that holds the CES app is an inference. The IAM service agents page (https://docs.cloud.google.com/iam/docs/service-agents) lists this agent with `roles/ces.serviceAgent`, "Granted on the project".
- Adapted from the Discovery document: its YAML example of `Schema.ref` lost its line breaks, so it is written as one line of REST JSON with the enum values `OBJECT` and `STRING`. The nesting follows the proto comment (`schema.proto` at commit `2ebce05`).
- Corrected from the Discovery document: the two `Schema.enum` examples are written as valid REST JSON (the source has no opening quote before `NORTH` and leaves keys and values unquoted), and `format:enum` is removed because `Schema` has no `format` field in the Discovery documents or the proto (`schema.proto` at commit `2ebce05`). The `enum` items stay strings, as the field type says.
- Added from the official Secret Manager authentication steps (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/open-api#secret-manager-auth): the service agent gets `roles/secretmanager.secretAccessor` "on the new secret". A grant on the project would also let it read the other secrets in that project.
- Source inconsistency: `Schema.type` is `Required` in the Discovery documents and the proto (`schema.proto` at commit `2ebce05`), but the `Schema.ref` example in the same proto gives the `pet` node only `ref`. No source says whether `type` may be omitted on a node that only has `ref`, so a client validator should not assume either.
- Added, not in the Discovery document: the official variables page (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/variable#dynamic) says of dynamic variables that "when they are updated, their new values are appended as `state update` events to the conversation history", and does not exclude a variable that holds a credential. So a token in a `customHeaders` variable can stay in that history.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `MockedToolCall.tool` (v1, v1beta) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use tool_identifier instead."
- Deprecated: `WidgetToolDataMapping.pythonScript` (v1, v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `python_function` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `pythonFunction` (`python_function` in the description).
- Mutually exclusive fields of `MockedToolCall`: `toolId`, `toolset` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1/mocks.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/mocks.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `RemoteA2aConfig`: `agentCard`, `agentRegistry` are the members of `oneof agent_spec` in the `v1beta` proto (`google/cloud/ces/v1beta/agent_card.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/agent_card.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit does not have this `oneof` or `agentCard`, `agentRegistry`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `RetrieveToolSchemaRequest`: `tool`, `toolsetTool` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1/tool_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/tool_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `RetrieveToolSchemaResponse`: `tool`, `toolsetTool` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1/tool_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/tool_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `SessionInput`: `text`, `dtmf`, `audio`, `toolResponses`, `image`, `blob`, `variables`, `event` are the members of `oneof input_type` in the proto (`google/cloud/ces/v1/session_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/session_service.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `SessionOutput`: `text`, `audio`, `toolCalls`, `citations`, `googleSearchSuggestions`, `endSession`, `payload`, `image`, `progress` are the members of `oneof output_type` in the `v1beta` proto (`google/cloud/ces/v1beta/session_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/session_service.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit has only `text`, `audio`, `toolCalls`, `citations`, `googleSearchSuggestions`, `endSession`, `payload` in this `oneof` and does not have `image`, `progress`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `StreamChatAiAssistantResponse`: `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted` are the members of `oneof event` in the `v1beta` proto (`google/cloud/ces/v1beta/session_service.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1beta/session_service.proto, commit `2ebce05`), so a `v1beta` message contains at most one of them (for output-only fields, the response contains at most one). For `v1`, the `v1` proto at this commit does not have this `oneof` or `textChunk`, `status`, `thoughtChunk`, `toolCall`, `toolResponse`, `artifactChunk`, `optionQuestionsChunk`, `confirmationRequest`, `sessionCheckpoint`, `resumeSnapshot`, `handoff`, `turnCompleted`, although the `v1` Discovery document lists them, so the constraint on them is not confirmed for `v1`. The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `Tool`: `clientFunction`, `openApiTool`, `googleSearchTool`, `connectorTool`, `dataStoreTool`, `pythonFunction`, `mcpTool`, `fileSearchTool`, `systemTool`, `agentTool`, `widgetTool`, `remoteAgentTool` are the members of `oneof tool_type` in the proto (`google/cloud/ces/v1/tool.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/tool.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ToolCall`: `tool`, `toolsetTool` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1/example.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/example.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `ToolResponse`: `tool`, `toolsetTool` are the members of `oneof tool_identifier` in the proto (`google/cloud/ces/v1/example.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/example.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `Toolset`: `mcpToolset`, `openApiToolset`, `connectorToolset` are the members of `oneof toolset_type` in the proto (`google/cloud/ces/v1/toolset.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/toolset.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `TransferRule`: `deterministicTransfer`, `disablePlannerTransfer` are the members of `oneof rule_type` in the proto (`google/cloud/ces/v1/agent_transfers.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/agent_transfers.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `TransferRuleDeterministicTransfer`: `expressionCondition`, `pythonCodeCondition` are the members of `oneof condition_type` in the proto (`google/cloud/ces/v1/agent_transfers.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/agent_transfers.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `TriggerAction`: `respondImmediately`, `transferAgent`, `generativeAnswer` are the members of `oneof action` in the proto (`google/cloud/ces/v1/common.proto`, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/common.proto, commit `2ebce05`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Source: https://ces.googleapis.com/$discovery/rest?version=v1, https://ces.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
