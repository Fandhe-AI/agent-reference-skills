---
source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 3/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GenaiVertexV1beta1AudioContent`

- An audio content block.
- Version: v1beta1

### `GenaiVertexV1beta1AudioContentAudioMediaProcessing`

- Version: v1beta1

### `GenaiVertexV1beta1AudioContentAudioStaticMediaProcessing`

- Version: v1beta1

### `GenaiVertexV1beta1AudioData`

- Audio payload used for voice creation.
- Version: v1beta1

### `GenaiVertexV1beta1AudioDelta`

- Version: v1beta1

### `GenaiVertexV1beta1AudioResponseFormat`

- Configuration for audio output format.
- Version: v1beta1

### `GenaiVertexV1beta1CodeExecution`

- A tool that can be used by the model to execute code.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1CodeExecutionCallContentCodeExecutionCallArguments`

- The arguments to pass to the code execution.
- Version: v1beta1

### `GenaiVertexV1beta1CodeExecutionCallDelta`

- Version: v1beta1

### `GenaiVertexV1beta1CodeExecutionCallStep`

- Code execution call step.
- Version: v1beta1

### `GenaiVertexV1beta1CodeExecutionCallStepCodeExecutionCallStepArguments`

- The arguments to pass to the code execution.
- Version: v1beta1

### `GenaiVertexV1beta1CodeExecutionResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1CodeExecutionResultStep`

- Code execution result step.
- Version: v1beta1

### `GenaiVertexV1beta1CodeMenderAgentConfig`

- Configuration for the CodeMender agent.
- Version: v1beta1

### `GenaiVertexV1beta1CodeMenderAgentConfigFileContent`

- Content of a single file in the codebase.
- Version: v1beta1

### `GenaiVertexV1beta1CodeMenderAgentConfigFindRequest`

- Request parameters specific to FIND sessions, used for discovering vulnerabilities in a codebase.
- Version: v1beta1

### `GenaiVertexV1beta1CodeMenderAgentConfigFixRequest`

- Request parameters specific to FIX sessions, used for generating and validating security patches.
- Version: v1beta1

### `GenaiVertexV1beta1CodeMenderAgentConfigSessionConfig`

- The configuration of CodeMender sessions.
- Version: v1beta1

### `GenaiVertexV1beta1ComputerUse`

- A tool that can be used by the model to interact with the computer.
- Version: v1beta1

### `GenaiVertexV1beta1Content`

- The content of the response.
- Version: v1beta1

### `GenaiVertexV1beta1ContentList`

- A list of Content.
- Version: v1beta1

### `GenaiVertexV1beta1CreateInteractionHttpRequest`

- Request message for \[InteractionsService.CreateInteractionHttp\].
- Version: v1beta1

### `GenaiVertexV1beta1CreateInteractionRequest`

- Configuration parameters for creating an interaction.
- Version: v1beta1

### `GenaiVertexV1beta1DeepResearchAgentConfig`

- Configuration for the Deep Research agent.
- Version: v1beta1

### `GenaiVertexV1beta1DeleteInteractionResponse`

- Response for InteractionService.DeleteInteraction.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1DocumentContent`

- A document content block.
- Version: v1beta1

### `GenaiVertexV1beta1DocumentContentDocumentMediaProcessing`

- Version: v1beta1

### `GenaiVertexV1beta1DocumentContentDocumentStaticMediaProcessing`

- Version: v1beta1

### `GenaiVertexV1beta1DocumentContentPageProcessingOptions`

- Processing options for paginated documents, such as PDFs, Office documents, and presentations.
- Version: v1beta1

### `GenaiVertexV1beta1DocumentContentSpreadsheetProcessingOptions`

- Processing options for spreadsheets.
- Version: v1beta1

### `GenaiVertexV1beta1DocumentDelta`

- Version: v1beta1

### `GenaiVertexV1beta1DynamicAgentConfig`

- Configuration for dynamic agents.
- Version: v1beta1

### `GenaiVertexV1beta1EnvironmentConfig`

- Configuration for a custom environment.
- Version: v1beta1

### `GenaiVertexV1beta1EnvironmentConfigEgressRule`

- A single domain allowlist rule with optional header injection.
- Version: v1beta1

### `GenaiVertexV1beta1EnvironmentConfigEnvironmentNetworkEgressAllowlist`

- Network egress configuration for the environment.
- Version: v1beta1

### `GenaiVertexV1beta1EnvironmentConfigSource`

- A source to be mounted into the environment.
- Version: v1beta1

### `GenaiVertexV1beta1Error`

- Error message from an interaction.
- Version: v1beta1

### `GenaiVertexV1beta1ErrorEvent`

- Version: v1beta1

### `GenaiVertexV1beta1ExaAISearchConfig`

- Used to specify configuration for ExaAISearch.
- Version: v1beta1

### `GenaiVertexV1beta1Field`

- Represents a single field in a struct.
- Version: v1beta1

### `GenaiVertexV1beta1FileCitation`

- A file citation annotation.
- Version: v1beta1

### `GenaiVertexV1beta1FileSearch`

- A tool that can be used by the model to search files.
- Version: v1beta1

### `GenaiVertexV1beta1FileSearchCallDelta`

- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1FileSearchCallStep`

- File Search call step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1FileSearchResultContentFileSearchResult`

- The result of the File Search.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1FileSearchResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1FileSearchResultStep`

- File Search result step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1Function`

- A tool that can be used by the model.
- Version: v1beta1

### `GenaiVertexV1beta1FunctionCallStep`

- A function tool call step.
- Version: v1beta1

### `GenaiVertexV1beta1FunctionResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1FunctionResultStep`

- Result of a function tool call.
- Version: v1beta1

### `GenaiVertexV1beta1GenerationConfig`

- Configuration parameters for model interactions.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMaps`

- A tool that can be used by the model to call Google Maps.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsCallContentGoogleMapsCallArguments`

- The arguments to pass to the Google Maps tool.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsCallDelta`

- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsCallStep`

- Google Maps call step.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsCallStepGoogleMapsCallStepArguments`

- The arguments to pass to the Google Maps tool.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsResultContentGoogleMapsResult`

- The result of the Google Maps.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsResultContentGoogleMapsResultPlaces`

- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsResultStep`

- Google Maps result step.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsResultStepGoogleMapsResultItem`

- The result of the Google Maps.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleMapsResultStepGoogleMapsResultItemGoogleMapsResultPlaces`

- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearch`

- A tool that can be used by the model to search Google.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchCallContentGoogleSearchCallArguments`

- The arguments to pass to Google Search.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchCallDelta`

- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchCallStep`

- Google Search call step.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchCallStepGoogleSearchCallStepArguments`

- The arguments to pass to Google Search.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchResultContentGoogleSearchResult`

- The result of the Google Search.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchResultStep`

- Google Search result step.
- Version: v1beta1

### `GenaiVertexV1beta1GoogleSearchResultStepGoogleSearchResultItem`

- The result of the Google Search.
- Version: v1beta1

### `GenaiVertexV1beta1ImageConfig`

- The configuration for image interaction.
- Version: v1beta1

### `GenaiVertexV1beta1ImageContent`

- An image content block.
- Version: v1beta1

### `GenaiVertexV1beta1ImageDelta`

- Version: v1beta1

### `GenaiVertexV1beta1ImageResponseFormat`

- Configuration for image output format.
- Version: v1beta1

### `GenaiVertexV1beta1Interaction`

- Response for InteractionService.CreateInteraction.
- Version: v1beta1

### `GenaiVertexV1beta1InteractionCompletedSseEvent`

- Signals that the Interaction completed. Sent when the Interaction receives Complete/Cancel or naturally terminates. No more input can be sent to the Interaction after this.
- Version: v1beta1

### `GenaiVertexV1beta1InteractionCreatedSseEvent`

- Server response confirming that a new interaction was created.
- Version: v1beta1

### `GenaiVertexV1beta1InteractionStatusUpdate`

- Version: v1beta1

### `GenaiVertexV1beta1InteractionStreamingEvent`

- Version: v1beta1

### `GenaiVertexV1beta1InteractionUsage`

- Statistics on the interaction request's token usage.
- Version: v1beta1

### `GenaiVertexV1beta1InteractionUsageGroundingToolCount`

- The number of grounding tool counts.
- Version: v1beta1

### `GenaiVertexV1beta1InteractionUsageModalityTokens`

- The token count for a single response modality.
- Version: v1beta1

### `GenaiVertexV1beta1ListValue`

- `ListValue` is a wrapper around a repeated field of values.
- Version: v1beta1

### `GenaiVertexV1beta1LocalEnvironmentConfig`

- Configuration for an environment that lives on the client connection rather than in a server-managed sandbox. When set (via Interaction.local_environment), the agent's filesystem and shell are treated as living on the client: the agent's built-in environment operations (e.g. reading/listing/editing files and running commands) are suspended on the server and yielded back to the client to execute, with their results returned on a subsequent turn. This is mutually exclusive with a server-managed `EnvironmentConfig` (remote_environment), since the environment is either on the client or in a server sandbox, never both. This governs only the agent's built-in environment. Client-declared function tools are always executed on the client regardless of this field.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1McpServer`

- A MCPServer is a server that can be called by the model to perform actions.
- Version: v1beta1

### `GenaiVertexV1beta1McpServerToolCallDelta`

- Version: v1beta1

### `GenaiVertexV1beta1McpServerToolCallStep`

- MCPServer tool call step.
- Version: v1beta1

### `GenaiVertexV1beta1McpServerToolResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1McpServerToolResultStep`

- MCPServer tool result step.
- Version: v1beta1

### `GenaiVertexV1beta1ModelInteraction`

- Interaction for generating the completion using models.
- Version: v1beta1

### `GenaiVertexV1beta1ModelOutputStep`

- Output generated by the model.
- Version: v1beta1

### `GenaiVertexV1beta1ParallelAISearchConfig`

- Used to specify configuration for ParallelAISearch.
- Version: v1beta1

### `GenaiVertexV1beta1PlaceCitation`

- A place citation annotation.
- Version: v1beta1

### `GenaiVertexV1beta1ProcessingCallDelta`

- Streaming delta for a server-initiated media processing step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1ProcessingCallStep`

- A server-initiated processing step for media analysis (e.g. video understanding).
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1ProcessingResultDelta`

- Streaming delta for the result of a server-initiated media processing step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1ProcessingResultStep`

- The result of a server-initiated media processing step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1RagStoreConfig`

- Use to specify configuration for RAG Store.
- Version: v1beta1

### `GenaiVertexV1beta1RagStoreConfigRagResource`

- The definition of the Rag resource.
- Version: v1beta1

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfig`

- Specifies the context retrieval config.
- Version: v1beta1

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigFilter`

- Config for filters.
- Version: v1beta1

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigHybridSearch`

- Config for Hybrid Search.
- Version: v1beta1

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigRanking`

- Config for ranking and reranking.
- Version: v1beta1

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigRankingRankService`

- Config for Rank Service.
- Version: v1beta1

### `GenaiVertexV1beta1ResponseFormat`

- Version: v1beta1

### `GenaiVertexV1beta1ResponseFormatList`

- Version: v1beta1

### `GenaiVertexV1beta1Retrieval`

- A tool that can be used by the model to retrieve files.
- Version: v1beta1

### `GenaiVertexV1beta1RetrievalCallDelta`

- Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc. RetrievalType decides which tool is used.
- Version: v1beta1

### `GenaiVertexV1beta1RetrievalCallStep`

- Retrieval call step. Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc. RetrievalType decides which tool is used.
- Version: v1beta1

### `GenaiVertexV1beta1RetrievalCallStepRetrievalStepArguments`

- The arguments to pass to Retrieval tools.
- Version: v1beta1

### `GenaiVertexV1beta1RetrievalResultDelta`

- Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc. ToolResultDelta.type
- Version: v1beta1

### `GenaiVertexV1beta1RetrievalResultStep`

- Vertex Retrieval result step. Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc.
- Version: v1beta1

### `GenaiVertexV1beta1ReviewSnippet`

- Encapsulates a snippet of a user review that answers a question about the features of a specific place in Google Maps.
- Version: v1beta1

### `GenaiVertexV1beta1SafetySetting`

- A safety setting that affects the safety-blocking behavior. A SafetySetting consists of a harm category and a threshold for that category.
- Version: v1beta1

### `GenaiVertexV1beta1ServerToolCallDelta`

- Version: v1beta1

### `GenaiVertexV1beta1ServerToolResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1SmartTranscriptionMode`

- Configuration for smart transcription mode.
- Version: v1beta1

### `GenaiVertexV1beta1SpeakerConfig`

- Configuration for multi-speaker and speech generation.
- Version: v1beta1

### `GenaiVertexV1beta1SpeechAnnotation`

- Speech annotation for text content.
- Version: v1beta1

### `GenaiVertexV1beta1SpeechConfig`

- The configuration for speech interaction.
- Version: v1beta1

### `GenaiVertexV1beta1Step`

- A step in the interaction.
- Version: v1beta1

### `GenaiVertexV1beta1StepDelta`

- Version: v1beta1

### `GenaiVertexV1beta1StepDeltaData`

- Version: v1beta1

### `GenaiVertexV1beta1StepList`

- A list of Steps.
- Version: v1beta1

### `GenaiVertexV1beta1StepStart`

- Version: v1beta1

### `GenaiVertexV1beta1StepStop`

- Version: v1beta1

### `GenaiVertexV1beta1Struct`

- `Struct` represents a structured data value, consisting of fields which map to dynamically typed values.
- Version: v1beta1

### `GenaiVertexV1beta1TextAnnotationDelta`

- Version: v1beta1

### `GenaiVertexV1beta1TextContent`

- A text content block.
- Version: v1beta1

### `GenaiVertexV1beta1TextContentAnnotation`

- Citation information for model-generated content.
- Version: v1beta1

### `GenaiVertexV1beta1TextDelta`

- Version: v1beta1

### `GenaiVertexV1beta1TextResponseFormat`

- Configuration for text output format.
- Version: v1beta1

### `GenaiVertexV1beta1ThoughtSignatureDelta`

- Version: v1beta1

### `GenaiVertexV1beta1ThoughtStep`

- A thought step.
- Version: v1beta1

### `GenaiVertexV1beta1ThoughtSummaryDelta`

- Version: v1beta1

### `GenaiVertexV1beta1Tool`

- A tool that can be used by the model.
- Version: v1beta1

### `GenaiVertexV1beta1ToolCallStep`

- Tool call step.
- Version: v1beta1

### `GenaiVertexV1beta1ToolChoiceConfig`

- The tool choice configuration containing allowed tools.
- Version: v1beta1

### `GenaiVertexV1beta1ToolResultStep`

- Tool result step.
- Version: v1beta1

### `GenaiVertexV1beta1ToolSearch`

- A tool that allows the model to dynamically search for and load tools into the model’s context on demand. This allows clients to avoid loading all tool definitions up front and may help reduce overall token usage and cost.
- Version: v1beta1

### `GenaiVertexV1beta1ToolSearchCallDelta`

- Version: v1beta1

### `GenaiVertexV1beta1ToolSearchCallStep`

- Tool search call step.
- Version: v1beta1

### `GenaiVertexV1beta1ToolSearchCallStepToolSearchCallStepArguments`

- Version: v1beta1

### `GenaiVertexV1beta1ToolSearchResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1ToolSearchResultStep`

- Tool search result step.
- Version: v1beta1

### `GenaiVertexV1beta1TranscriptionConfig`

- Configuration for speech recognition (transcription).
- Version: v1beta1

### `GenaiVertexV1beta1TranscriptionMode`

- Configuration for transcription mode.
- Version: v1beta1

### `GenaiVertexV1beta1UrlCitation`

- A URL citation annotation.
- Version: v1beta1

### `GenaiVertexV1beta1UrlContext`

- A tool that can be used by the model to fetch URL context.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiVertexV1beta1UrlContextCallContentUrlContextCallArguments`

- The arguments to pass to the URL context.
- Version: v1beta1

### `GenaiVertexV1beta1UrlContextCallDelta`

- Version: v1beta1

### `GenaiVertexV1beta1UrlContextCallStep`

- URL context call step.
- Version: v1beta1

### `GenaiVertexV1beta1UrlContextCallStepUrlContextCallStepArguments`

- The arguments to pass to the URL context.
- Version: v1beta1

### `GenaiVertexV1beta1UrlContextResultContentUrlContextResult`

- The result of the URL context.
- Version: v1beta1

### `GenaiVertexV1beta1UrlContextResultDelta`

- Version: v1beta1

### `GenaiVertexV1beta1UrlContextResultStep`

- URL context result step.
- Version: v1beta1

### `GenaiVertexV1beta1UrlContextResultStepUrlContextResultItem`

- The result of the URL context.
- Version: v1beta1

### `GenaiVertexV1beta1UserInputStep`

- Input provided by the user.
- Version: v1beta1

### `GenaiVertexV1beta1Value`

- `Value` represents a dynamically typed value which can be either null, a number, a string, a boolean, a recursive struct value, or a list of values. A producer of value is expected to set one of these variants. Absence of any variant indicates an error.
- Version: v1beta1

### `GenaiVertexV1beta1VerbatimTranscriptionMode`

- Configuration for verbatim transcription mode.
- Version: v1beta1

### `GenaiVertexV1beta1VertexAISearchConfig`

- Used to specify configuration for VertexAISearch.
- Version: v1beta1

### `GenaiVertexV1beta1VideoConfig`

- Configuration options for video generation.
- Version: v1beta1

### `GenaiVertexV1beta1VideoContent`

- A video content block.
- Version: v1beta1

### `GenaiVertexV1beta1VideoContentMediaProcessing`

- Version: v1beta1

### `GenaiVertexV1beta1VideoContentStaticMediaProcessing`

- Version: v1beta1

### `GenaiVertexV1beta1VideoDelta`

- Version: v1beta1

### `GenaiVertexV1beta1VideoResponseFormat`

- Configuration for video output format.
- Version: v1beta1

### `GenaiVertexV1beta1Voice`

- A voice resource representing either a custom voice that you create or a prebuilt system voice (returned when listing voices).
- Version: v1beta1

### `GenaiVertexV1beta1VoicePromptedVoice`

- Parameters for prompted voice generation. Required when creating a voice with `type` `"prompted"`. Returned when creating, getting, or listing prompted voices.
- Version: v1beta1

### Shape of `GenaiVertexV1beta1AudioContent`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "channels": "integer (int32)",
  "data": "string (byte)",
  "mimeTypeString": "string",
  "processingConfig": "GenaiVertexV1beta1AudioContentAudioMediaProcessing",
  "processingType": "string enum",
  "sampleRate": "integer (int32)",
  "uri": "string"
}
```

### Example `GenaiVertexV1beta1AudioContent` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "channels": 0,
  "data": "",
  "mimeTypeString": "",
  "processingConfig": {},
  "processingType": "PROCESSING_UNSPECIFIED",
  "sampleRate": 0,
  "uri": ""
}
```

## Options / Props

### `GenaiVertexV1beta1AudioContent` fields

| Field | Type | Description |
|---|---|---|
| `channels` | integer (int32) | The number of audio channels. |
| `data` | string (byte) | The audio content. |
| `mimeTypeString` | string | Flexible MIME type string of the audio, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `processingConfig` | GenaiVertexV1beta1AudioContentAudioMediaProcessing | — |
| `processingType` | string enum | — Values: `PROCESSING_UNSPECIFIED`, `STATIC`. |
| `sampleRate` | integer (int32) | The sample rate of the audio. |
| `uri` | string | The URI of the audio. |

### `GenaiVertexV1beta1AudioContentAudioMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `static` | GenaiVertexV1beta1AudioContentAudioStaticMediaProcessing | — |

### `GenaiVertexV1beta1AudioContentAudioStaticMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | Optional. Segment end time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be positive and greater than `start_offset` if `start_offset` is set. |
| `startOffset` | string (google-duration) | Optional. Segment start time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |

### `GenaiVertexV1beta1AudioData` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. The raw audio bytes. |
| `mimeType` | string | Required. The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`). |

### `GenaiVertexV1beta1AudioDelta` fields

| Field | Type | Description |
|---|---|---|
| `channels` | integer (int32) | The number of audio channels. |
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_WAV`, `TYPE_MP3`, `TYPE_AIFF`, `TYPE_AAC`, `TYPE_OGG`, `TYPE_FLAC`, `TYPE_MPEG`, `TYPE_M4A`, `TYPE_L16`, `TYPE_OPUS`, `TYPE_ALAW`, `TYPE_MULAW`, `TYPE_WEBM`. |
| `rate` | integer (int32) | Deprecated. Use sample_rate instead. The value is ignored. REST JSON field name of the replacement (a separate field with its own type; see its row): `sampleRate` (`sample_rate` in the description). |
| `sampleRate` | integer (int32) | The sample rate of the audio. |
| `uri` | string | — |

### `GenaiVertexV1beta1AudioResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `bitRate` | integer (int32) | Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `delivery` | string enum | The delivery mode for the audio output. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `mimeType` | string enum | The MIME type of the audio output. Values: `TYPE_UNSPECIFIED`, `TYPE_MP3`, `TYPE_OGG_OPUS`, `TYPE_L16`, `TYPE_WAV`, `TYPE_ALAW`, `TYPE_MULAW`. |
| `sampleRate` | integer (int32) | Sample rate in Hz. |

### `GenaiVertexV1beta1CodeExecutionCallContentCodeExecutionCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | The code to be executed. |
| `language` | string enum | Programming language of the `code`. Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`, `BASH`. |

### `GenaiVertexV1beta1CodeExecutionCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1CodeExecutionCallContentCodeExecutionCallArguments | — |

### `GenaiVertexV1beta1CodeExecutionCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1CodeExecutionCallStepCodeExecutionCallStepArguments | Required. The arguments to pass to the code execution. |

### `GenaiVertexV1beta1CodeExecutionCallStepCodeExecutionCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | The code to be executed. |
| `language` | string enum | Programming language of the `code`. Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`, `BASH`. |

### `GenaiVertexV1beta1CodeExecutionResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | — |
| `result` | string | — |

### `GenaiVertexV1beta1CodeExecutionResultStep` fields

| Field | Type | Description |
|---|---|---|
| `content` | GenaiVertexV1beta1ContentList | Multimodal output of the code execution. |
| `isError` | boolean | Whether the code execution resulted in an error. |
| `result` | string | Required. The output of the code execution. |

### `GenaiVertexV1beta1CodeMenderAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `findRequest` | GenaiVertexV1beta1CodeMenderAgentConfigFindRequest | Parameters for finding vulnerabilities. |
| `fixRequest` | GenaiVertexV1beta1CodeMenderAgentConfigFixRequest | Parameters for fixing vulnerabilities. |
| `model` | string | The name of the model to use for the CodeMender agent. One CodeMender session will only use one model. |
| `sessionConfig` | GenaiVertexV1beta1CodeMenderAgentConfigSessionConfig | Optional session-specific configurations to override default agent behavior. |
| `sessionId` | string | Parameter for grouping multiple interactions that belong to the same CodeMender session. |

### `GenaiVertexV1beta1CodeMenderAgentConfigFileContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The UTF-8 encoded text content of the file. |
| `path` | string | The relative path of the file from the project root. |

### `GenaiVertexV1beta1CodeMenderAgentConfigFindRequest` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Additional context or custom instructions provided by the user to guide the vulnerability analysis. |
| `findingId` | string | The identifier of a specific finding to verify. This is primarily used in VERIFY mode to focus the agent's execution-based validation on a single vulnerability. |
| `mode` | string enum | The mode of the find session. Values: `MODE_UNSPECIFIED`, `MODE_SCAN`, `MODE_VERIFY`. |
| `sourceFiles` | `array<GenaiVertexV1beta1CodeMenderAgentConfigFileContent>` | A list of source files to provide as context for the scan. |

### `GenaiVertexV1beta1CodeMenderAgentConfigFixRequest` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Additional context or custom instructions provided by the user to guide the patch generation process. |
| `findingId` | string | The identifier of the specific security finding to be remediated. This ID maps to a previously discovered vulnerability. |
| `sourceFiles` | `array<GenaiVertexV1beta1CodeMenderAgentConfigFileContent>` | A list of source files providing context for the remediation. These files are typically the ones containing the identified vulnerability. |

### `GenaiVertexV1beta1CodeMenderAgentConfigSessionConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxRounds` | integer (int32) | The maximum number of interaction rounds the agent is allowed to perform before reaching a timeout. |

### `GenaiVertexV1beta1ComputerUse` fields

| Field | Type | Description |
|---|---|---|
| `disabledSafetyPolicies` | `array<string enum>` | Optional. Disabled safety policies for computer use. Values: `SAFETY_POLICY_UNSPECIFIED`, `FINANCIAL_TRANSACTIONS`, `SENSITIVE_DATA_MODIFICATION`, `COMMUNICATION_TOOL`, `ACCOUNT_CREATION`, `DATA_MODIFICATION`, `USER_CONSENT_MANAGEMENT`, `LEGAL_TERMS_AND_AGREEMENTS`. |
| `enablePromptInjectionDetection` | boolean | Whether enable the prompt injection detection check on computer-use request. |
| `environment` | string enum | The environment being operated. Values: `ENVIRONMENT_UNSPECIFIED`, `BROWSER`, `MOBILE`, `DESKTOP`. |
| `excludedPredefinedFunctions` | `array<string>` | The list of predefined functions that are excluded from the model call. |

### `GenaiVertexV1beta1Content` fields

| Field | Type | Description |
|---|---|---|
| `audio` | GenaiVertexV1beta1AudioContent | — |
| `document` | GenaiVertexV1beta1DocumentContent | — |
| `image` | GenaiVertexV1beta1ImageContent | — |
| `text` | GenaiVertexV1beta1TextContent | — |
| `video` | GenaiVertexV1beta1VideoContent | — |

### `GenaiVertexV1beta1ContentList` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GenaiVertexV1beta1Content>` | The contents of the list. |

### `GenaiVertexV1beta1CreateInteractionHttpRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApiHttpBody | Required. The interaction to create. |

### `GenaiVertexV1beta1CreateInteractionRequest` fields

| Field | Type | Description |
|---|---|---|
| `background` | boolean | Input only. Whether to run the model interaction in the background. |
| `interaction` | GenaiVertexV1beta1Interaction | The interaction to create. |
| `store` | boolean | Input only. Whether to store the response and request for later retrieval. |
| `stream` | boolean | Input only. Whether the interaction will be streamed. |

### `GenaiVertexV1beta1DeepResearchAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `collaborativePlanning` | boolean | Enables human-in-the-loop planning for the Deep Research agent. If set to true, the Deep Research agent will provide a research plan in its response. The agent will then proceed only if the user confirms the plan in the next turn. |
| `enableBigqueryTool` | boolean | Enables bigquery tool for the Deep Research agent. |
| `thinkingSummaries` | string enum | Whether to include thought summaries in the response. Values: `THINKING_SUMMARIES_UNSPECIFIED`, `THINKING_SUMMARIES_AUTO`, `THINKING_SUMMARIES_NONE`. |
| `visualization` | string enum | Whether to include visualizations in the response. Values: `UNSPECIFIED`, `OFF`, `AUTO`. `UNSPECIFIED` defaults to `AUTO`. |

### `GenaiVertexV1beta1DocumentContent` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The document content. |
| `mimeTypeString` | string | Flexible MIME type string of the document, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `processingConfig` | GenaiVertexV1beta1DocumentContentDocumentMediaProcessing | — |
| `processingType` | string enum | — Values: `PROCESSING_UNSPECIFIED`, `STATIC`. |
| `resolution` | string enum | The resolution of the media. Applicable when PAGE_IMAGE is selected in content_layers. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | The URI of the document. |

### `GenaiVertexV1beta1DocumentContentDocumentMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `static` | GenaiVertexV1beta1DocumentContentDocumentStaticMediaProcessing | — |

### `GenaiVertexV1beta1DocumentContentDocumentStaticMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `pageOptions` | GenaiVertexV1beta1DocumentContentPageProcessingOptions | Options for paginated documents. Only valid for paginated document MIME types (e.g. PDF, Office documents, and presentations). |
| `spreadsheetOptions` | GenaiVertexV1beta1DocumentContentSpreadsheetProcessingOptions | Options for spreadsheets. Only valid for spreadsheet MIME types (.xlsx, .xls, .ods). |

### `GenaiVertexV1beta1DocumentContentPageProcessingOptions` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to extract from a paginated document. Values: `CONTENT_LAYER_UNSPECIFIED`, `PAGE_IMAGE`, `PAGE_TEXT`. `CONTENT_LAYER_UNSPECIFIED` defaults to `PAGE_IMAGE` when page options are configured. |
| `endPage` | integer (int32) | Optional. 1-indexed end page, inclusive. Must be >= `start_page` if `start_page` is set. |
| `startPage` | integer (int32) | Optional. 1-indexed start page, inclusive. |

### `GenaiVertexV1beta1DocumentContentSpreadsheetProcessingOptions` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to extract from a spreadsheet. Values: `CONTENT_LAYER_UNSPECIFIED`, `VISUAL`, `DATA`, `FORMULAS`. |
| `sheetIndex` | integer (int32) | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `visibleCells` | string | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |

### `GenaiVertexV1beta1DocumentDelta` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_PDF`, `TYPE_CSV`, `TYPE_PPTX`, `TYPE_PPT`, `TYPE_ODP`, `TYPE_DOCX`, `TYPE_DOC`, `TYPE_DOTX`, `TYPE_ODT`, `TYPE_XLSX`, `TYPE_XLS`, `TYPE_ODS`. |
| `uri` | string | — |

### `GenaiVertexV1beta1DynamicAgentConfig` fields

| Field | Type | Description |
|---|---|---|
| `config` | GenaiVertexV1beta1Struct | For agents that are not supported statically in the API definition. |

### `GenaiVertexV1beta1EnvironmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `customConfig` | `map<string, any>` | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |
| `environmentId` | string | Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment. |
| `mode` | string enum | The compute lifecycle mode for this environment. Values: `ENVIRONMENT_MODE_UNSPECIFIED`, `ON_DEMAND`, `SELF_HOSTED`. |
| `networkAllowlist` | GenaiVertexV1beta1EnvironmentConfigEnvironmentNetworkEgressAllowlist | Allow only specific domains. |
| `networkMode` | string enum | Network egress mode. Values: `NETWORK_MODE_UNSPECIFIED`, `DISABLED`. |
| `sources` | `array<GenaiVertexV1beta1EnvironmentConfigSource>` | — |

### `GenaiVertexV1beta1EnvironmentConfigEgressRule` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Domain to allow outbound requests to. Supports wildcards (e.g. '\*.googleapis.com'). Use '\*' to allow all domains. |
| `mode` | string enum | Network egress mode. Set via the `"allowlist": "disabled"` short form; must be the only rule in the allowlist and cannot be combined with `domain`, `transform` or `credential`. Values: `NETWORK_MODE_UNSPECIFIED`, `DISABLED`. |
| `transform` | `map<string, string>` | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |

### `GenaiVertexV1beta1EnvironmentConfigEnvironmentNetworkEgressAllowlist` fields

| Field | Type | Description |
|---|---|---|
| `allowlist` | `array<GenaiVertexV1beta1EnvironmentConfigEgressRule>` | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. |

### `GenaiVertexV1beta1EnvironmentConfigSource` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The inline content if `type` is `INLINE`. |
| `encoding` | string | Optional encoding for inline content (e.g. `base64`). |
| `source` | string | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `target` | string | Where the source should appear in the environment. |
| `type` | string enum | — Values: `TYPE_UNSPECIFIED`, `GCS`, `INLINE`, `REPOSITORY`, `SKILL_REGISTRY`. |

### `GenaiVertexV1beta1Error` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | A URI that identifies the error type. |
| `message` | string | A human-readable error message. |

### `GenaiVertexV1beta1ErrorEvent` fields

| Field | Type | Description |
|---|---|---|
| `error` | GenaiVertexV1beta1Error | — |

### `GenaiVertexV1beta1ExaAISearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKey` | string | Required. The API key for ExaAiSearch. |
| `customConfig` | `map<string, any>` | Optional. This field can be used to pass any parameter from the Exa.ai Search API. |

### `GenaiVertexV1beta1Field` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `value` | GenaiVertexV1beta1Value | — |

### `GenaiVertexV1beta1FileCitation` fields

| Field | Type | Description |
|---|---|---|
| `customMetadata` | `map<string, any>` | User provided metadata about the retrieved context. |
| `documentUri` | string | The URI of the file. |
| `fileName` | string | The name of the file. |
| `mediaId` | string | Media ID in-case of image citations, if applicable. |
| `pageNumber` | integer (int32) | Page number of the cited document, if applicable. |
| `source` | string | Source attributed for a portion of the text. |

### `GenaiVertexV1beta1FileSearch` fields

| Field | Type | Description |
|---|---|---|
| `fileSearchStoreNames` | `array<string>` | The file search store names to search. |
| `metadataFilter` | string | Metadata filter to apply to the semantic retrieval documents and chunks. |
| `topK` | integer (int32) | The number of semantic retrieval chunks to retrieve. |

### `GenaiVertexV1beta1FileSearchResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiVertexV1beta1FileSearchResultContentFileSearchResult>` | — |

### `GenaiVertexV1beta1Function` fields

| Field | Type | Description |
|---|---|---|
| `deferLoading` | boolean | If true, the function's loading is deferred. |
| `description` | string | A description of the function. |
| `name` | string | The name of the function. |
| `parameters` | GenaiVertexV1beta1Value | The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced. |
| `shortDescription` | string | A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true. |

### `GenaiVertexV1beta1FunctionCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1Struct | Required. The arguments to pass to the function. |
| `name` | string | Required. The name of the tool to call. |

### `GenaiVertexV1beta1FunctionResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | — |
| `name` | string | — |
| `result` | GenaiVertexV1beta1Value | — |

### `GenaiVertexV1beta1FunctionResultStep` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the tool call resulted in an error. |
| `name` | string | The name of the tool that was called. |
| `result` | GenaiVertexV1beta1Value | Required. The result of the tool call. |

### `GenaiVertexV1beta1GenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `imageConfig` | GenaiVertexV1beta1ImageConfig | Configuration for image interaction. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `maxOutputTokens` | integer (int32) | The maximum number of tokens to include in the response. |
| `seed` | integer (int32) | Seed used in decoding for reproducibility. |
| `stopSequences` | `array<string>` | A list of character sequences that will stop output interaction. |
| `structuredSpeechConfig` | GenaiVertexV1beta1SpeakerConfig | Speech and multi-speaker configuration. |
| `temperature` | number (float) | Controls the randomness of the output. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `thinkingLevel` | string enum | The level of thought tokens that the model should generate. Values: `THINKING_LEVEL_UNSPECIFIED`, `THINKING_LEVEL_MINIMAL`, `THINKING_LEVEL_LOW`, `THINKING_LEVEL_MEDIUM`, `THINKING_LEVEL_HIGH`, `THINKING_LEVEL_XHIGH`. |
| `thinkingSummaries` | string enum | Whether to include thought summaries in the response. Values: `THINKING_SUMMARIES_UNSPECIFIED`, `THINKING_SUMMARIES_AUTO`, `THINKING_SUMMARIES_NONE`. |
| `toolChoiceConfig` | GenaiVertexV1beta1ToolChoiceConfig | The config for the tool choice. |
| `toolChoiceMode` | string enum | The mode of the tool choice. Values: `TOOL_CHOICE_TYPE_UNSPECIFIED`, `AUTO`, `ANY`, `NONE`, `VALIDATED`. |
| `topP` | number (float) | The maximum cumulative probability of tokens to consider when sampling. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `transcriptionConfig` | GenaiVertexV1beta1TranscriptionConfig | Optional. Configuration for speech recognition (transcription). If present, ASR is enabled. |
| `videoConfig` | GenaiVertexV1beta1VideoConfig | Configuration for video generation. |

### `GenaiVertexV1beta1GoogleMaps` fields

| Field | Type | Description |
|---|---|---|
| `enableWidget` | boolean | Whether to return a widget context token in the tool call result of the response. |
| `latitude` | number (double) | The latitude of the user's location. |
| `longitude` | number (double) | The longitude of the user's location. |

### `GenaiVertexV1beta1GoogleMapsCallContentGoogleMapsCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | The queries to be executed. |

### `GenaiVertexV1beta1GoogleMapsCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1GoogleMapsCallContentGoogleMapsCallArguments | The arguments to pass to the Google Maps tool. |

### `GenaiVertexV1beta1GoogleMapsCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1GoogleMapsCallStepGoogleMapsCallStepArguments | The arguments to pass to the Google Maps tool. |

### `GenaiVertexV1beta1GoogleMapsCallStepGoogleMapsCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | The queries to be executed. |

### `GenaiVertexV1beta1GoogleMapsResultContentGoogleMapsResult` fields

| Field | Type | Description |
|---|---|---|
| `places` | `array<GenaiVertexV1beta1GoogleMapsResultContentGoogleMapsResultPlaces>` | The places that were found. |
| `widgetContextToken` | string | Resource name of the Google Maps widget context token. |

### `GenaiVertexV1beta1GoogleMapsResultContentGoogleMapsResultPlaces` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Title of the place. |
| `placeId` | string | The ID of the place, in `places/{place_id}` format. |
| `reviewSnippets` | `array<GenaiVertexV1beta1ReviewSnippet>` | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `url` | string | URI reference of the place. |

### `GenaiVertexV1beta1GoogleMapsResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiVertexV1beta1GoogleMapsResultContentGoogleMapsResult>` | The results of the Google Maps. |

### `GenaiVertexV1beta1GoogleMapsResultStep` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiVertexV1beta1GoogleMapsResultStepGoogleMapsResultItem>` | — |

### `GenaiVertexV1beta1GoogleMapsResultStepGoogleMapsResultItem` fields

| Field | Type | Description |
|---|---|---|
| `places` | `array<GenaiVertexV1beta1GoogleMapsResultStepGoogleMapsResultItemGoogleMapsResultPlaces>` | — |
| `widgetContextToken` | string | — |

### `GenaiVertexV1beta1GoogleMapsResultStepGoogleMapsResultItemGoogleMapsResultPlaces` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `placeId` | string | — |
| `reviewSnippets` | `array<GenaiVertexV1beta1ReviewSnippet>` | — |
| `url` | string | — |

### `GenaiVertexV1beta1GoogleSearch` fields

| Field | Type | Description |
|---|---|---|
| `searchTypes` | `array<string enum>` | The types of search grounding to enable. Values: `SEARCH_TYPE_UNSPECIFIED`, `SEARCH_TYPE_WEB_SEARCH`, `SEARCH_TYPE_IMAGE_SEARCH`, `SEARCH_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GenaiVertexV1beta1GoogleSearchCallContentGoogleSearchCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | Web search queries for the following-up web search. |

### `GenaiVertexV1beta1GoogleSearchCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1GoogleSearchCallContentGoogleSearchCallArguments | — |

### `GenaiVertexV1beta1GoogleSearchCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1GoogleSearchCallStepGoogleSearchCallStepArguments | Required. The arguments to pass to Google Search. |
| `searchType` | string enum | The type of search grounding enabled. Values: `SEARCH_TYPE_UNSPECIFIED`, `SEARCH_TYPE_WEB_SEARCH`, `SEARCH_TYPE_IMAGE_SEARCH`, `SEARCH_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GenaiVertexV1beta1GoogleSearchCallStepGoogleSearchCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | Web search queries for the following-up web search. |

### `GenaiVertexV1beta1GoogleSearchResultContentGoogleSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `searchSuggestions` | string | Web content snippet that can be embedded in a web page or an app webview. |

### `GenaiVertexV1beta1GoogleSearchResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | — |
| `result` | `array<GenaiVertexV1beta1GoogleSearchResultContentGoogleSearchResult>` | — |

### `GenaiVertexV1beta1GoogleSearchResultStep` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the Google Search resulted in an error. |
| `result` | `array<GenaiVertexV1beta1GoogleSearchResultStepGoogleSearchResultItem>` | Required. The results of the Google Search. |

### `GenaiVertexV1beta1GoogleSearchResultStepGoogleSearchResultItem` fields

| Field | Type | Description |
|---|---|---|
| `searchSuggestions` | string | Web content snippet that can be embedded in a web page or an app webview. |

### `GenaiVertexV1beta1ImageConfig` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string | The aspect ratio of the image to generate. Supported aspect ratios: 1:1, 2:3, 3:2, 3:4, 4:3, 9:16, 16:9, 21:9. If not specified, the model will choose a default aspect ratio based on any reference images provided. |
| `imageSize` | string | Specifies the size of generated images. Supported values are `1K`, `2K`, `4K`. If not specified, the model will use default value `1K`. |

### `GenaiVertexV1beta1ImageContent` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The image content. |
| `mimeTypeString` | string | Flexible MIME type string of the image, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | The URI of the image. |

### `GenaiVertexV1beta1ImageDelta` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_PNG`, `TYPE_JPEG`, `TYPE_WEBP`, `TYPE_HEIC`, `TYPE_HEIF`, `TYPE_GIF`, `TYPE_BMP`, `TYPE_TIFF`. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | — |

### `GenaiVertexV1beta1ImageResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string enum | The aspect ratio for the image output. Values: `ASPECT_RATIO_UNSPECIFIED`, `ASPECT_RATIO_ONE_BY_ONE`, `ASPECT_RATIO_TWO_BY_THREE`, `ASPECT_RATIO_THREE_BY_TWO`, `ASPECT_RATIO_THREE_BY_FOUR`, `ASPECT_RATIO_FOUR_BY_THREE`, `ASPECT_RATIO_FOUR_BY_FIVE`, `ASPECT_RATIO_FIVE_BY_FOUR`, `ASPECT_RATIO_NINE_BY_SIXTEEN`, `ASPECT_RATIO_SIXTEEN_BY_NINE`, `ASPECT_RATIO_TWENTY_ONE_BY_NINE`, `ASPECT_RATIO_ONE_BY_EIGHT`, `ASPECT_RATIO_EIGHT_BY_ONE`, `ASPECT_RATIO_ONE_BY_FOUR`, `ASPECT_RATIO_FOUR_BY_ONE`. |
| `delivery` | string enum | The delivery mode for the image output. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `imageSize` | string enum | The size of the image output. Values: `IMAGE_SIZE_UNSPECIFIED`, `IMAGE_SIZE_FIVE_TWELVE`, `IMAGE_SIZE_ONE_K`, `IMAGE_SIZE_TWO_K`, `IMAGE_SIZE_FOUR_K`. |
| `mimeType` | string enum | The MIME type of the image output. Values: `TYPE_UNSPECIFIED`, `TYPE_JPEG`. |

### `GenaiVertexV1beta1Interaction` fields

| Field | Type | Description |
|---|---|---|
| `agentInteraction` | GenaiVertexV1beta1AgentInteraction | Interaction for generating the completion using agents. |
| `content` | GenaiVertexV1beta1Content | The content for the interaction. |
| `continuationToken` | string (byte) | Opaque token to resume a long decode. Output: set when status is REQUIRES_CONTINUATION and decoding can be resumed. Input: pass the latest token back unchanged when creating the next interaction to continue decoding. |
| `created` | string | Required. Output only. The time at which the response was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `envId` | string | The environment ID for the interaction. Can be 'remote' for default environment. |
| `environmentId` | string | Output only. The environment ID for the interaction. Only populated if environment config is set in the request. |
| `errors` | `array<GenaiVertexV1beta1Error>` | Output only. Diagnostic faults / platform errors recorded on the interaction. |
| `id` | string | Required. Output only. A unique identifier for the interaction completion. |
| `labels` | `map<string, string>` | The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `localEnvironment` | GenaiVertexV1beta1LocalEnvironmentConfig | The agent's environment lives on the client connection: its built-in environment operations (filesystem ops and running commands) are yielded to the client to execute, instead of running in a server-managed sandbox. Mutually exclusive with `remote_environment`. (Independent of any client-declared function tools, which are always executed on the client regardless of this field.) |
| `modelInteraction` | GenaiVertexV1beta1ModelInteraction | Interaction for generating the completion using models. |
| `previousInteractionId` | string | The ID of the previous interaction, if any. |
| `remoteEnvironment` | GenaiVertexV1beta1EnvironmentConfig | — |
| `responseFormatList` | GenaiVertexV1beta1ResponseFormatList | — |
| `responseFormatSingleton` | GenaiVertexV1beta1ResponseFormat | — |
| `responseMimeType` | string | The mime type of the response. This is required if response_format is set. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `responseModalities` | `array<string enum>` | The requested modalities of the response (TEXT, IMAGE, AUDIO). Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `RESPONSE_MODALITY_UNSPECIFIED`, `TEXT`, `IMAGE`, `AUDIO`, `VIDEO`, `DOCUMENT`. |
| `safetySettings` | `array<GenaiVertexV1beta1SafetySetting>` | Safety settings for the interaction. |
| `serviceTier` | string enum | The service tier for the interaction. Values: `SERVICE_TIER_UNSPECIFIED`, `SERVICE_TIER_FLEX`, `SERVICE_TIER_STANDARD`, `SERVICE_TIER_PRIORITY`, `SERVICE_TIER_DEFERRED`. |
| `status` | string enum | Required. Output only. The status of the interaction. Values: `UNSPECIFIED`, `IN_PROGRESS`, `REQUIRES_ACTION`, `COMPLETED`, `FAILED`, `CANCELLED`, `INCOMPLETE`, `BUDGET_EXCEEDED` (deprecated, see Notes), `QUEUED`, `REQUIRES_CONTINUATION`. |
| `stepList` | GenaiVertexV1beta1StepList | Input only. The steps for the interaction. |
| `steps` | `array<GenaiVertexV1beta1Step>` | Required. Output only. The steps that make up the interaction, when included in the response. |
| `stringContent` | string | A string input for the interaction, it will be processed as a single text input. |
| `systemInstruction` | string | System instruction for the interaction. |
| `tools` | `array<GenaiVertexV1beta1Tool>` | A list of tool declarations the model may call during interaction. |
| `updated` | string | Required. Output only. The time at which the response was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ). |
| `usage` | GenaiVertexV1beta1InteractionUsage | Output only. Statistics on the interaction request's token usage. |

### `GenaiVertexV1beta1InteractionCompletedSseEvent` fields

| Field | Type | Description |
|---|---|---|
| `interaction` | GenaiVertexV1beta1Interaction | Required. Partial completed interaction resource emitted at the end of the stream. |

### `GenaiVertexV1beta1InteractionCreatedSseEvent` fields

| Field | Type | Description |
|---|---|---|
| `interaction` | GenaiVertexV1beta1Interaction | Required. Partial interaction resource emitted when the stream is created. |

### `GenaiVertexV1beta1InteractionStatusUpdate` fields

| Field | Type | Description |
|---|---|---|
| `continuationToken` | string (byte) | An optional opaque continuation token used to resume decoding from the latest checkpoint after a disconnected stream. |
| `interactionId` | string | — |
| `status` | string enum | — Values: `UNSPECIFIED`, `IN_PROGRESS`, `REQUIRES_ACTION`, `COMPLETED`, `FAILED`, `CANCELLED`, `INCOMPLETE`, `BUDGET_EXCEEDED` (deprecated, see Notes), `QUEUED`, `REQUIRES_CONTINUATION`. |
| `usage` | GenaiVertexV1beta1InteractionUsage | Model usage statistics up to this checkpoint. |

### `GenaiVertexV1beta1InteractionStreamingEvent` fields

| Field | Type | Description |
|---|---|---|
| `errorEvent` | GenaiVertexV1beta1ErrorEvent | The error event data, used for error events. |
| `eventId` | string | The event_id token to be used to resume the interaction stream, from this event. |
| `interactionCompletedEvent` | GenaiVertexV1beta1InteractionCompletedSseEvent | The interaction data, used for interaction.completed events. Used when steps are enabled. |
| `interactionCreatedEvent` | GenaiVertexV1beta1InteractionCreatedSseEvent | The interaction data, used for interaction.created events. Used when steps are enabled. |
| `interactionStatusUpdate` | GenaiVertexV1beta1InteractionStatusUpdate | The interaction status data, used for interaction.status_update events. |
| `stepDelta` | GenaiVertexV1beta1StepDelta | The step delta data, used for step.delta events. Step-based streaming event, used when steps are enabled. |
| `stepStart` | GenaiVertexV1beta1StepStart | The step start data, used for step.start events. Step-based streaming event, used when steps are enabled. |
| `stepStop` | GenaiVertexV1beta1StepStop | The step stop data, used for step.stop events. Step-based streaming event, used when steps are enabled. |

### `GenaiVertexV1beta1InteractionUsage` fields

| Field | Type | Description |
|---|---|---|
| `cachedTokensByModality` | `array<GenaiVertexV1beta1InteractionUsageModalityTokens>` | A breakdown of cached token usage by modality. |
| `groundingToolCount` | `array<GenaiVertexV1beta1InteractionUsageGroundingToolCount>` | Grounding tool count. |
| `initialInputTokens` | integer (int32) | Number of input tokens used in the first turn of this interaction. |
| `inputTokensByModality` | `array<GenaiVertexV1beta1InteractionUsageModalityTokens>` | A breakdown of input token usage by modality. |
| `outputTokensByModality` | `array<GenaiVertexV1beta1InteractionUsageModalityTokens>` | A breakdown of output token usage by modality. |
| `toolUseTokensByModality` | `array<GenaiVertexV1beta1InteractionUsageModalityTokens>` | A breakdown of tool-use token usage by modality. |
| `totalCachedTokens` | integer (int32) | Number of tokens in the cached part of the prompt (the cached content). |
| `totalInputTokens` | integer (int32) | Number of tokens in the prompt (context). |
| `totalOutputTokens` | integer (int32) | Total number of tokens across all the generated responses. |
| `totalThoughtTokens` | integer (int32) | Number of tokens of thoughts for thinking models. |
| `totalTokens` | integer (int32) | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `totalToolUseTokens` | integer (int32) | Number of tokens present in tool-use prompt(s). |

### `GenaiVertexV1beta1InteractionUsageGroundingToolCount` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | The number of grounding tool counts. |
| `type` | string enum | The grounding tool type associated with the count. Values: `TYPE_UNSPECIFIED`, `GOOGLE_SEARCH`, `GOOGLE_MAPS`, `RETRIEVAL`. |

### `GenaiVertexV1beta1InteractionUsageModalityTokens` fields

| Field | Type | Description |
|---|---|---|
| `modality` | string enum | The modality associated with the token count. Values: `RESPONSE_MODALITY_UNSPECIFIED`, `TEXT`, `IMAGE`, `AUDIO`, `VIDEO`, `DOCUMENT`. |
| `tokens` | integer (int32) | Number of tokens for the modality. |

### `GenaiVertexV1beta1ListValue` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GenaiVertexV1beta1Value>` | Repeated field of dynamically typed values. |

### `GenaiVertexV1beta1McpServer` fields

| Field | Type | Description |
|---|---|---|
| `allowedTools` | `array<GenaiVertexV1beta1AllowedTools>` | The allowed tools. |
| `deferLoading` | boolean | If true, loading of tools on this MCP server is deferred. |
| `headers` | `map<string, string>` | Optional: Fields for authentication headers, timeouts, etc., if needed. |
| `name` | string | The name of the MCPServer. |
| `url` | string | The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp" |

### `GenaiVertexV1beta1McpServerToolCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1Struct | — |
| `name` | string | — |
| `serverName` | string | — |

### `GenaiVertexV1beta1McpServerToolCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1Struct | Required. The JSON object of arguments for the function. |
| `name` | string | Required. The name of the tool which was called. |
| `serverName` | string | Required. The name of the used MCP server. |

### `GenaiVertexV1beta1McpServerToolResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `result` | GenaiVertexV1beta1Value | — |
| `serverName` | string | — |

### `GenaiVertexV1beta1McpServerToolResultStep` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the tool which is called for this specific tool call. |
| `result` | GenaiVertexV1beta1Value | Required. The output from the MCP server call. Can be simple text or rich content. |
| `serverName` | string | The name of the used MCP server. |

### `GenaiVertexV1beta1ModelInteraction` fields

| Field | Type | Description |
|---|---|---|
| `generationConfig` | GenaiVertexV1beta1GenerationConfig | Input only. Configuration parameters for the model interaction. |
| `model` | string | The name of the `Model` used for generating the completion. |

### `GenaiVertexV1beta1ModelOutputStep` fields

| Field | Type | Description |
|---|---|---|
| `content` | `array<GenaiVertexV1beta1Content>` | — |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GenaiVertexV1beta1ParallelAISearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `apiKey` | string | Optional. The API key for ParallelAiSearch. |
| `customConfig` | `map<string, any>` | Optional. Custom configs for ParallelAiSearch. |

### `GenaiVertexV1beta1PlaceCitation` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Title of the place. |
| `placeId` | string | The ID of the place, in `places/{place_id}` format. |
| `reviewSnippets` | `array<GenaiVertexV1beta1ReviewSnippet>` | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `url` | string | URI reference of the place. |

### `GenaiVertexV1beta1RagStoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `ragResources` | `array<GenaiVertexV1beta1RagStoreConfigRagResource>` | Optional. The representation of the rag source. |
| `ragRetrievalConfig` | GenaiVertexV1beta1RagStoreConfigRagRetrievalConfig | Optional. The retrieval config for the Rag query. |
| `similarityTopK` | integer (int32) | Optional. Number of top k results to return from the selected corpora. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `vectorDistanceThreshold` | number (double) | Optional. Only return results with vector distance smaller than the threshold. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GenaiVertexV1beta1RagStoreConfigRagResource` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpus` | string | Optional. RagCorpora resource name. |
| `ragFileIds` | `array<string>` | Optional. rag_file_id. The files should be in the same rag_corpus set in rag_corpus field. |

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfig` fields

| Field | Type | Description |
|---|---|---|
| `filter` | GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigFilter | Optional. Config for filters. |
| `hybridSearch` | GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigHybridSearch | Optional. Config for Hybrid Search. |
| `ranking` | GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigRanking | Optional. Config for ranking and reranking. |
| `topK` | integer (int32) | Optional. The number of contexts to retrieve. |

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigFilter` fields

| Field | Type | Description |
|---|---|---|
| `metadataFilter` | string | Optional. String for metadata filtering. |
| `vectorDistanceThreshold` | number (double) | Optional. Only returns contexts with vector distance smaller than the threshold. |
| `vectorSimilarityThreshold` | number (double) | Optional. Only returns contexts with vector similarity larger than the threshold. |

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigHybridSearch` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | Optional. Alpha value controls the weight between dense and sparse vector search results. |

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigRanking` fields

| Field | Type | Description |
|---|---|---|
| `rankService` | GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigRankingRankService | Config for Rank Service. |

### `GenaiVertexV1beta1RagStoreConfigRagRetrievalConfigRankingRankService` fields

| Field | Type | Description |
|---|---|---|
| `modelName` | string | Optional. The model name of the rank service. |

### `GenaiVertexV1beta1ResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `audio` | GenaiVertexV1beta1AudioResponseFormat | — |
| `image` | GenaiVertexV1beta1ImageResponseFormat | — |
| `structValue` | GenaiVertexV1beta1Struct | Multi-discriminator values is already enabled in GAOS |
| `text` | GenaiVertexV1beta1TextResponseFormat | — |
| `video` | GenaiVertexV1beta1VideoResponseFormat | — |

### `GenaiVertexV1beta1ResponseFormatList` fields

| Field | Type | Description |
|---|---|---|
| `responseFormats` | `array<GenaiVertexV1beta1ResponseFormat>` | — |

### `GenaiVertexV1beta1Retrieval` fields

| Field | Type | Description |
|---|---|---|
| `exaAiSearchConfig` | GenaiVertexV1beta1ExaAISearchConfig | Used to specify configuration for ExaAISearch. |
| `parallelAiSearchConfig` | GenaiVertexV1beta1ParallelAISearchConfig | Used to specify configuration for ParallelAISearch. |
| `ragStoreConfig` | GenaiVertexV1beta1RagStoreConfig | Used to specify configuration for RagStore. |
| `retrievalTypes` | `array<string enum>` | The types of file retrieval to enable. Values: `RETRIEVAL_TYPE_UNSPECIFIED`, `RETRIEVAL_TYPE_VERTEX_AI_SEARCH`, `RETRIEVAL_TYPE_RAG_STORE`, `RETRIEVAL_TYPE_EXA_AI_SEARCH`, `RETRIEVAL_TYPE_PARALLEL_AI_SEARCH`. |
| `vertexAiSearchConfig` | GenaiVertexV1beta1VertexAISearchConfig | Used to specify configuration for VertexAISearch. |

### `GenaiVertexV1beta1RetrievalCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1RetrievalCallStepRetrievalStepArguments | Required. The arguments to pass to the Retrieval tool. |
| `retrievalType` | string enum | The type of retrieval tools. Values: `RETRIEVAL_TYPE_UNSPECIFIED`, `RETRIEVAL_TYPE_VERTEX_AI_SEARCH`, `RETRIEVAL_TYPE_RAG_STORE`, `RETRIEVAL_TYPE_EXA_AI_SEARCH`, `RETRIEVAL_TYPE_PARALLEL_AI_SEARCH`. |

### `GenaiVertexV1beta1RetrievalCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1RetrievalCallStepRetrievalStepArguments | Required. The arguments to pass to the retrieval tool. |
| `retrievalType` | string enum | The type of retrieval tools. Values: `RETRIEVAL_TYPE_UNSPECIFIED`, `RETRIEVAL_TYPE_VERTEX_AI_SEARCH`, `RETRIEVAL_TYPE_RAG_STORE`, `RETRIEVAL_TYPE_EXA_AI_SEARCH`, `RETRIEVAL_TYPE_PARALLEL_AI_SEARCH`. |

### `GenaiVertexV1beta1RetrievalCallStepRetrievalStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | Queries for Retrieval information. |

### `GenaiVertexV1beta1RetrievalResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the retrieval resulted in an error. |

### `GenaiVertexV1beta1RetrievalResultStep` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the retrieval resulted in an error. |

### `GenaiVertexV1beta1ReviewSnippet` fields

| Field | Type | Description |
|---|---|---|
| `reviewId` | string | The ID of the review snippet. |
| `title` | string | Title of the review. |
| `url` | string | A link that corresponds to the user review on Google Maps. |

### `GenaiVertexV1beta1SafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `method` | string enum | Optional. The method for blocking content. If not specified, the default behavior is to use the probability score. Values: `HARM_BLOCK_METHOD_UNSPECIFIED`, `SEVERITY`, `PROBABILITY`. |
| `threshold` | string enum | Required. The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |
| `type` | string enum | Required. The type of harm category to be blocked. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY` (deprecated, see Notes), `HARM_CATEGORY_IMAGE_HATE`, `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT`, `HARM_CATEGORY_IMAGE_HARASSMENT`, `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_JAILBREAK`. |

### `GenaiVertexV1beta1ServerToolCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionCall` | GenaiVertexV1beta1CodeExecutionCallDelta | — |
| `fileSearchCall` | GenaiVertexV1beta1FileSearchCallDelta | — |
| `googleMapsCall` | GenaiVertexV1beta1GoogleMapsCallDelta | — |
| `googleSearchCall` | GenaiVertexV1beta1GoogleSearchCallDelta | — |
| `mcpServerToolCall` | GenaiVertexV1beta1McpServerToolCallDelta | — |
| `processingCall` | GenaiVertexV1beta1ProcessingCallDelta | — |
| `retrievalCall` | GenaiVertexV1beta1RetrievalCallDelta | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchCall` | GenaiVertexV1beta1ToolSearchCallDelta | — |
| `urlContextCall` | GenaiVertexV1beta1UrlContextCallDelta | — |

### `GenaiVertexV1beta1ServerToolResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionResult` | GenaiVertexV1beta1CodeExecutionResultDelta | — |
| `fileSearchResult` | GenaiVertexV1beta1FileSearchResultDelta | — |
| `googleMapsResult` | GenaiVertexV1beta1GoogleMapsResultDelta | — |
| `googleSearchResult` | GenaiVertexV1beta1GoogleSearchResultDelta | — |
| `mcpServerToolResult` | GenaiVertexV1beta1McpServerToolResultDelta | — |
| `processingResult` | GenaiVertexV1beta1ProcessingResultDelta | — |
| `retrievalResult` | GenaiVertexV1beta1RetrievalResultDelta | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchResult` | GenaiVertexV1beta1ToolSearchResultDelta | — |
| `urlContextResult` | GenaiVertexV1beta1UrlContextResultDelta | — |

### `GenaiVertexV1beta1SmartTranscriptionMode` fields

| Field | Type | Description |
|---|---|---|
| `sourceText` | string | The source text to be edited or rewritten via voice instructions. When provided, the model performs voice-driven editing and outputs the finalized replacement text. |

### `GenaiVertexV1beta1SpeakerConfig` fields

| Field | Type | Description |
|---|---|---|
| `speakers` | `array<GenaiVertexV1beta1SpeechConfig>` | Individual speaker configurations. |

### `GenaiVertexV1beta1SpeechAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `speaker` | string | The speaker to associate with this turn. |
| `style` | string | Style instruction for the speech synthesis. |

### `GenaiVertexV1beta1SpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `language` | string | The language of the speech. |
| `speaker` | string | The speaker's name, it should match the speaker name given in the prompt. |
| `voice` | string | The voice of the speaker. |

### `GenaiVertexV1beta1Step` fields

| Field | Type | Description |
|---|---|---|
| `modelOutput` | GenaiVertexV1beta1ModelOutputStep | — |
| `thought` | GenaiVertexV1beta1ThoughtStep | — |
| `toolCall` | GenaiVertexV1beta1ToolCallStep | — |
| `toolResult` | GenaiVertexV1beta1ToolResultStep | — |
| `userInput` | GenaiVertexV1beta1UserInputStep | DO NOT USE -- These are for 3P JSON only |

### `GenaiVertexV1beta1StepDelta` fields

| Field | Type | Description |
|---|---|---|
| `delta` | GenaiVertexV1beta1StepDeltaData | — |
| `index` | integer (int32) | — |

### `GenaiVertexV1beta1StepDeltaData` fields

| Field | Type | Description |
|---|---|---|
| `argumentsDelta` | GenaiVertexV1beta1ArgumentsDelta | — |
| `audio` | GenaiVertexV1beta1AudioDelta | — |
| `document` | GenaiVertexV1beta1DocumentDelta | — |
| `functionResult` | GenaiVertexV1beta1FunctionResultDelta | — |
| `image` | GenaiVertexV1beta1ImageDelta | — |
| `serverToolCall` | GenaiVertexV1beta1ServerToolCallDelta | — |
| `serverToolResult` | GenaiVertexV1beta1ServerToolResultDelta | — |
| `text` | GenaiVertexV1beta1TextDelta | — |
| `textAnnotationDelta` | GenaiVertexV1beta1TextAnnotationDelta | — |
| `thoughtSignature` | GenaiVertexV1beta1ThoughtSignatureDelta | — |
| `thoughtSummary` | GenaiVertexV1beta1ThoughtSummaryDelta | — |
| `video` | GenaiVertexV1beta1VideoDelta | — |

### `GenaiVertexV1beta1StepList` fields

| Field | Type | Description |
|---|---|---|
| `steps` | `array<GenaiVertexV1beta1Step>` | The steps of the list. |

### `GenaiVertexV1beta1StepStart` fields

| Field | Type | Description |
|---|---|---|
| `index` | integer (int32) | — |
| `step` | GenaiVertexV1beta1Step | — |

### `GenaiVertexV1beta1StepStop` fields

| Field | Type | Description |
|---|---|---|
| `index` | integer (int32) | — |
| `stepUsage` | GenaiVertexV1beta1InteractionUsage | Model usage stats for this specific step. |
| `usage` | GenaiVertexV1beta1InteractionUsage | Cumulative model usage stats from the start of the session. |

### `GenaiVertexV1beta1Struct` fields

| Field | Type | Description |
|---|---|---|
| `fields` | `array<GenaiVertexV1beta1Field>` | Dynamically typed fields. List instead of map because LLMs are sensitive to ordering, and we want to give users full control. |

### `GenaiVertexV1beta1TextAnnotationDelta` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GenaiVertexV1beta1TextContentAnnotation>` | Citation information for model-generated content. |

### `GenaiVertexV1beta1TextContent` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GenaiVertexV1beta1TextContentAnnotation>` | Citation information for model-generated content. |
| `text` | string | Required. The text content. |

### `GenaiVertexV1beta1TextContentAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | End of the attributed segment, exclusive. |
| `fileCitation` | GenaiVertexV1beta1FileCitation | A file citation annotation. |
| `placeCitation` | GenaiVertexV1beta1PlaceCitation | A place citation annotation. |
| `speechMetadata` | GenaiVertexV1beta1SpeechAnnotation | Speech annotation for text content. |
| `startIndex` | integer (int32) | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `urlCitation` | GenaiVertexV1beta1UrlCitation | NOTE: We use these instead of the Citation message for historical reasons. A URL citation annotation. |
| `wordInfo` | GenaiVertexV1beta1WordInfo | Word-level ASR annotation with timing and speaker info. |

### `GenaiVertexV1beta1TextDelta` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | — |

### `GenaiVertexV1beta1TextResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string enum | The MIME type of the text output. Values: `TYPE_UNSPECIFIED`, `TYPE_APPLICATION_JSON`, `TYPE_TEXT_PLAIN`. |
| `schema` | GenaiVertexV1beta1Struct | The JSON schema that the output should conform to. Only applicable when mime_type is application/json. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced; validate these in your application. `minItems` and `maxItems` are enforced. Schemas that are too complex to enforce (for example, large `maxItems` on nested arrays) return a 400 INVALID_ARGUMENT error. |

### `GenaiVertexV1beta1ThoughtSignatureDelta` fields

| Field | Type | Description |
|---|---|---|
| `signature` | string (byte) | Signature to match the backend source to be part of the generation. |

### `GenaiVertexV1beta1ThoughtStep` fields

| Field | Type | Description |
|---|---|---|
| `signature` | string (byte) | A signature hash for backend validation. |
| `summary` | `array<GenaiVertexV1beta1Content>` | A summary of the thought. |

### `GenaiVertexV1beta1ThoughtSummaryDelta` fields

| Field | Type | Description |
|---|---|---|
| `content` | GenaiVertexV1beta1Content | A new summary item to be added to the thought. |

### `GenaiVertexV1beta1Tool` fields

| Field | Type | Description |
|---|---|---|
| `codeExecution` | GenaiVertexV1beta1CodeExecution | A tool that can be used by the model to execute code. |
| `computerUse` | GenaiVertexV1beta1ComputerUse | Tool to support the model interacting directly with the computer. |
| `fileSearch` | GenaiVertexV1beta1FileSearch | A tool that can be used by the model to search files. |
| `function` | GenaiVertexV1beta1Function | A function that can be used by the model. |
| `googleMaps` | GenaiVertexV1beta1GoogleMaps | A tool that can be used by the model to search Google Maps. |
| `googleSearch` | GenaiVertexV1beta1GoogleSearch | A tool that can be used by the model to search Google. |
| `mcpServer` | GenaiVertexV1beta1McpServer | A MCPServer is a server that can be called by the model to perform actions. |
| `retrieval` | GenaiVertexV1beta1Retrieval | A tool that can be used by the model to retrieve files. |
| `toolSearch` | GenaiVertexV1beta1ToolSearch | A tool that allows the model to dynamically search for and load tools into the model’s context on demand. |
| `urlContext` | GenaiVertexV1beta1UrlContext | A tool that can be used by the model to fetch URL context. |

### `GenaiVertexV1beta1ToolCallStep` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionCall` | GenaiVertexV1beta1CodeExecutionCallStep | — |
| `fileSearchCall` | GenaiVertexV1beta1FileSearchCallStep | — |
| `functionCall` | GenaiVertexV1beta1FunctionCallStep | — |
| `googleMapsCall` | GenaiVertexV1beta1GoogleMapsCallStep | — |
| `googleSearchCall` | GenaiVertexV1beta1GoogleSearchCallStep | — |
| `id` | string | Required. A unique ID for this specific tool call. |
| `mcpServerToolCall` | GenaiVertexV1beta1McpServerToolCallStep | — |
| `processingCall` | GenaiVertexV1beta1ProcessingCallStep | — |
| `retrievalCall` | GenaiVertexV1beta1RetrievalCallStep | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchCall` | GenaiVertexV1beta1ToolSearchCallStep | — |
| `urlContextCall` | GenaiVertexV1beta1UrlContextCallStep | — |

### `GenaiVertexV1beta1ToolChoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedTools` | GenaiVertexV1beta1AllowedTools | The allowed tools. |

### `GenaiVertexV1beta1ToolResultStep` fields

| Field | Type | Description |
|---|---|---|
| `callId` | string | Required. ID to match the ID from the function call block. |
| `codeExecutionResult` | GenaiVertexV1beta1CodeExecutionResultStep | — |
| `fileSearchResult` | GenaiVertexV1beta1FileSearchResultStep | — |
| `functionResult` | GenaiVertexV1beta1FunctionResultStep | — |
| `googleMapsResult` | GenaiVertexV1beta1GoogleMapsResultStep | — |
| `googleSearchResult` | GenaiVertexV1beta1GoogleSearchResultStep | — |
| `mcpServerToolResult` | GenaiVertexV1beta1McpServerToolResultStep | — |
| `processingResult` | GenaiVertexV1beta1ProcessingResultStep | — |
| `retrievalResult` | GenaiVertexV1beta1RetrievalResultStep | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchResult` | GenaiVertexV1beta1ToolSearchResultStep | — |
| `urlContextResult` | GenaiVertexV1beta1UrlContextResultStep | — |

### `GenaiVertexV1beta1ToolSearch` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A description of the function. To be set only for client-side execution. |
| `execution` | string enum | The execution mode of the tool search. Values: `EXECUTION_MODE_UNSPECIFIED`, `SERVER`, `CLIENT`. |
| `name` | string | The name of the function. To be set only for client-side execution. |
| `parameters` | GenaiVertexV1beta1Value | The JSON Schema for the function's parameters. To be set only for client-side execution. |

### `GenaiVertexV1beta1ToolSearchCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1ToolSearchCallStepToolSearchCallStepArguments | — |

### `GenaiVertexV1beta1ToolSearchCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1ToolSearchCallStepToolSearchCallStepArguments | Required. The arguments for tool search. |

### `GenaiVertexV1beta1ToolSearchCallStepToolSearchCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `functionNames` | `array<string>` | List of function names to load explicitly. |

### `GenaiVertexV1beta1ToolSearchResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiVertexV1beta1Function>` | — |

### `GenaiVertexV1beta1ToolSearchResultStep` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiVertexV1beta1Function>` | The retrieved function definitions. |

### `GenaiVertexV1beta1TranscriptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `adaptationPhrases` | `array<string>` | Optional. A list of phrases to bias the ASR model towards. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `customVocabulary` | `array<string>` | Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms. |
| `diarizationMode` | string | Optional. Configures speaker diarization. Supported values: "speaker". Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `languageCodes` | `array<string>` | Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `modeConfig` | GenaiVertexV1beta1TranscriptionMode | — |
| `modeEnum` | string enum | — Values: `MODE_UNSPECIFIED`, `VERBATIM`, `SMART`. |
| `timestampGranularities` | `array<string>` | Optional. The granularity of timestamps to include in the transcription output. Supported values: "word". If empty, no timestamps are generated. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GenaiVertexV1beta1TranscriptionMode` fields

| Field | Type | Description |
|---|---|---|
| `smart` | GenaiVertexV1beta1SmartTranscriptionMode | — |
| `verbatim` | GenaiVertexV1beta1VerbatimTranscriptionMode | — |

### `GenaiVertexV1beta1UrlCitation` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | The title of the URL. |
| `url` | string | The URL. |

### `GenaiVertexV1beta1UrlContextCallContentUrlContextCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `urls` | `array<string>` | The URLs to fetch. |

### `GenaiVertexV1beta1UrlContextCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1UrlContextCallContentUrlContextCallArguments | — |

### `GenaiVertexV1beta1UrlContextCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiVertexV1beta1UrlContextCallStepUrlContextCallStepArguments | Required. The arguments to pass to the URL context. |

### `GenaiVertexV1beta1UrlContextCallStepUrlContextCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `urls` | `array<string>` | The URLs to fetch. |

### `GenaiVertexV1beta1UrlContextResultContentUrlContextResult` fields

| Field | Type | Description |
|---|---|---|
| `status` | string enum | The status of the URL retrieval. Values: `STATUS_UNSPECIFIED`, `SUCCESS`, `ERROR`, `PAYWALL`, `UNSAFE`. |
| `url` | string | The URL that was fetched. |

### `GenaiVertexV1beta1UrlContextResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | — |
| `result` | `array<GenaiVertexV1beta1UrlContextResultContentUrlContextResult>` | — |

### `GenaiVertexV1beta1UrlContextResultStep` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the URL context resulted in an error. |
| `result` | `array<GenaiVertexV1beta1UrlContextResultStepUrlContextResultItem>` | Required. The results of the URL context. |

### `GenaiVertexV1beta1UrlContextResultStepUrlContextResultItem` fields

| Field | Type | Description |
|---|---|---|
| `status` | string enum | The status of the URL retrieval. Values: `STATUS_UNSPECIFIED`, `SUCCESS`, `ERROR`, `PAYWALL`, `UNSAFE`. |
| `url` | string | The URL that was fetched. |

### `GenaiVertexV1beta1UserInputStep` fields

| Field | Type | Description |
|---|---|---|
| `contentList` | GenaiVertexV1beta1ContentList | The content of the step. An array of Content objects. |
| `contentString` | string | The content of the step. A single string. |

### `GenaiVertexV1beta1Value` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Represents a boolean value. |
| `contentValue` | GenaiVertexV1beta1Content | Represents rich content (text, image, etc.). |
| `functionValue` | GenaiVertexV1beta1Function | Represents a function schema (for client-side tool search results). |
| `listValue` | GenaiVertexV1beta1ListValue | Represents a repeated `Value`. |
| `nullValue` | string enum | Represents a null value. Values: `NULL_VALUE`. |
| `numberValue` | number (double) | Represents a double value. |
| `stringValue` | string | Represents a string value. |
| `structValue` | GenaiVertexV1beta1Struct | Represents a structured value. |

### `GenaiVertexV1beta1VerbatimTranscriptionMode` fields

| Field | Type | Description |
|---|---|---|
| `diarizationMode` | string | Optional. Configures speaker diarization. Supported values: "speaker". |
| `timestampGranularities` | `array<string>` | Optional. The granularity of timestamps to include in the transcription output. Supported values: "word". If empty, no timestamps are generated. |

### `GenaiVertexV1beta1VertexAISearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `datastores` | `array<string>` | Optional. Used to specify Vertex AI Search datastores. |
| `engine` | string | Optional. Used to specify Vertex AI Search engine. |

### `GenaiVertexV1beta1VideoConfig` fields

| Field | Type | Description |
|---|---|---|
| `task` | string enum | Optional task mode for video generation. If not specified, the model automatically determines the appropriate mode based on the provided text prompt and input media. Values: `TASK_UNSPECIFIED`, `TEXT_TO_VIDEO`, `IMAGE_TO_VIDEO`, `REFERENCE_TO_VIDEO`, `EDIT`, `EXTEND`, `UPSCALE`. |

### `GenaiVertexV1beta1VideoContent` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The video content. |
| `mimeTypeString` | string | Flexible MIME type string of the video, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `name` | string | A user-defined name for this content block. Can be referenced by the model in the final response. |
| `processingConfig` | GenaiVertexV1beta1VideoContentMediaProcessing | — |
| `processingType` | string enum | — Values: `PROCESSING_UNSPECIFIED`, `STATIC`, `AGENTIC`. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | The URI of the video. |

### `GenaiVertexV1beta1VideoContentMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `static` | GenaiVertexV1beta1VideoContentStaticMediaProcessing | — |

### `GenaiVertexV1beta1VideoContentStaticMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to extract from the video. Values: `CONTENT_LAYER_UNSPECIFIED`, `FRAMES`, `AUDIO`, `TRANSCRIPT`. |
| `endOffset` | string (google-duration) | Optional. Segment end time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be non-negative and greater than `start_offset` if `start_offset` is set. |
| `fps` | number (double) | Optional. Video frame-rate sampling density. |
| `startOffset` | string (google-duration) | Optional. Segment start time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |

### `GenaiVertexV1beta1VideoDelta` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_MP4`, `TYPE_MPEG`, `TYPE_MPG`, `TYPE_MOV`, `TYPE_AVI`, `TYPE_X_FLV`, `TYPE_WEBM`, `TYPE_WMV`, `TYPE_3GPP`, `TYPE_JPEG2000`. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | — |

### `GenaiVertexV1beta1VideoResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string enum | The aspect ratio for the video output. Values: `ASPECT_RATIO_UNSPECIFIED`, `ASPECT_RATIO_SIXTEEN_BY_NINE`, `ASPECT_RATIO_NINE_BY_SIXTEEN`. |
| `delivery` | string enum | The delivery mode for the video output. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `duration` | string (google-duration) | The duration for the video output. |
| `gcsUri` | string | The Cloud Storage URI to store the video output. Required for Vertex if delivery mode is URI. |
| `resolution` | string enum | The video output resolution. Defaults to 720p. Values: `RESOLUTION_UNSPECIFIED`, `RESOLUTION_THREE_SIXTY_P`, `RESOLUTION_SEVEN_TWENTY_P`, `RESOLUTION_TEN_EIGHTY_P`, `RESOLUTION_FOUR_K`. |

### `GenaiVertexV1beta1Voice` fields

| Field | Type | Description |
|---|---|---|
| `accent` | string | Optional. Regional accent descriptor (e.g. "American", "British"). |
| `context` | string | Optional. Optimal usage context or domain (e.g. "Conversational", "Audiobook", "News"). |
| `description` | string | Optional. Descriptive summary of vocal timbre, personality, and tone. |
| `displayName` | string | Optional. User-provided display name for a stored voice (`store = true`), or the catalog name for a prebuilt voice. |
| `expireTime` | string (google-datetime) | Output only. The timestamp at which a custom stored voice (`store = true`) or replicated voice key (`store = false`) expires. For custom stored voices (`store = true`), this expiration time is extended when the voice is used for speech synthesis or as a `base_voice` when creating another voice. Unset for prebuilt catalog voices (`"prebuilt"`), which do not expire. |
| `gender` | string | Optional. Perceived voice gender presentation (e.g. "female", "male", "neutral"). |
| `id` | string | Output only. The unique identifier of the voice. \* For Google-managed custom voices (`store = true`), this is a generated ID with prefix `voice_` (for example, `voice_abc123def456`). Pass `voices/{id}` as the `name` when getting or deleting the voice, and pass `{id}` directly to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis. \* For prebuilt catalog voices (`"prebuilt"` returned when listing voices), this is the speaker name (for example, `Puck` or `Charon`). \* Unset when the voice is created with `store = false`. |
| `key` | string | Output only. The client-managed voice replication key (with prefix `voicekey_`). Returned only when creating a voice with `type` `"replicated"` and `store` `false`. Pass this key to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis. |
| `languageCode` | string | Optional. Primary BCP-47 language tag (e.g. "en-US", "fr-FR"). |
| `model` | string | Optional. The model used to design or replicate the voice. If omitted when creating a voice, defaults to the latest supported voice design model. Returned when creating, getting, or listing custom voices (`"prompted"` and `"replicated"`); unset for `"prebuilt"` voices. Created voices can be synthesized across any supported TTS synthesis model. |
| `persona` | string | Optional. Intended persona or character archetype (e.g. "Warm, Friendly", "Narrator"). |
| `pitch` | string enum | Optional. Voice pitch classification. Values: `PITCH_UNSPECIFIED`, `PITCH_LOW`, `PITCH_MEDIUM`, `PITCH_HIGH`. |
| `prompted` | GenaiVertexV1beta1VoicePromptedVoice | Parameters for prompted voice generation. Required when creating a voice with `type` `"prompted"`. Returned when creating, getting, or listing prompted voices. |
| `regionCode` | string | Optional. ISO 3166-1 alpha-2 or UN M.49 geographic region code (e.g. "US", "GB", "001"). |
| `replicated` | GenaiVertexV1beta1VoiceReplicatedVoice | Input only. Parameters for replicated voice generation. Required on input when `type` is `"replicated"`. Not returned in responses. |
| `sampleAudio` | GenaiVertexV1beta1AudioData | Output only. Sample audio (synthesizer prompt audio) generated for a prompted voice. Populated only when creating or getting a voice with `type` `"prompted"`; unset when listing voices and for `"replicated"` or `"prebuilt"` voices. |
| `type` | string enum | Required. The type of the voice. When creating a voice, must be `"replicated"` or `"prompted"`. When listing voices, may also be `"prebuilt"`. Values: `VOICE_TYPE_UNSPECIFIED`, `VOICE_TYPE_REPLICATED`, `VOICE_TYPE_PROMPTED`, `VOICE_TYPE_PREBUILT`. |
| `usage` | GenaiVertexV1beta1InteractionUsage | Output only. Token usage statistics for the voice creation request. Populated only in the response when creating a voice with `type` `"prompted"`; unset for `"replicated"` and when getting or listing voices. |

### `GenaiVertexV1beta1VoicePromptedVoice` fields

| Field | Type | Description |
|---|---|---|
| `baseVoice` | string | Optional. The name or ID of an existing base voice to edit or remix. Use the voice name for prebuilt voices (e.g., `Puck`) or the voice ID for previously created voices (e.g., `voice_abc123`). This can be any prompted or replicated voice that the user has access to. When present, `input` describes relative alterations to make to the base voice. |
| `input` | string | Required. The natural-language prompt describing the desired voice, e.g. "A deep, booming male voice of a massive evil ogre in his middle years." |

## Notes

- Generated from the Discovery document(s) v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `GenaiVertexV1beta1AudioDelta.rate` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GenaiVertexV1beta1AudioDelta.rate` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use sample_rate instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `sampleRate` (`sample_rate` in the description).
- Deprecated: `GenaiVertexV1beta1GenerationConfig.imageConfig` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1GenerationConfig.temperature` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1GenerationConfig.topP` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1ImageConfig` (the schema; `deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1Interaction.responseMimeType` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1Interaction.responseModalities` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1ModelOutputStep.error` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1RagStoreConfig.similarityTopK` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1RagStoreConfig.vectorDistanceThreshold` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1TranscriptionConfig.adaptationPhrases` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1TranscriptionConfig.diarizationMode` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GenaiVertexV1beta1TranscriptionConfig.timestampGranularities` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)
- Enum default in the table: the sentence about `CONTENT_LAYER_UNSPECIFIED` in the `GenaiVertexV1beta1DocumentContentPageProcessingOptions.contentLayers` row comes from the `enumDescriptions` entry of that value in the Discovery document ("Default to PAGE_IMAGE when page options are configured."), not from the field description.

## Related

- [README.md](./README.md)
