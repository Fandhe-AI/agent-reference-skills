---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api
---

# Gemini Live API reference

Reference for the Gemini Live API WebSocket protocol on Agent Platform: session configuration, client and server messages, limitations, rate limits, and message and enum definitions. Gemini Live API enables low-latency bidirectional voice and video interactions; it can process text, audio and video input and provide text and audio output.

## Signature / Usage

### Session configuration (first message)

The session configuration is sent in the first message after connection and includes the model, generation parameters, system instructions and tools. See `BidiGenerateContentSetup` for the full field list.

Adapted (not in the official docs): the fields are wrapped in `setup`, and `systemInstruction` is shown as a `Content` with text `parts` (Notes).

```text
{
  "setup": {
    "model": string,
    "generationConfig": {
      "candidateCount": integer,
      "maxOutputTokens": integer,
      "temperature": number,
      "topP": number,
      "topK": integer,
      "presencePenalty": number,
      "frequencyPenalty": number,
      "responseModalities": [string],
      "speechConfig": object
    },

    "systemInstruction": { "parts": [ { "text": string } ] },
    "tools": [object]
  }
}
```

### Client messages

A client message is a JSON object over an open WebSocket connection with exactly one of these fields:

```text
{
  "setup": BidiGenerateContentSetup,
  "clientContent": BidiGenerateContentClientContent,
  "realtimeInput": BidiGenerateContentRealtimeInput,
  "toolResponse": BidiGenerateContentToolResponse,
  "contextUpdate": BidiGenerateContentContextUpdate
}
```

### Server messages

Agent Platform reference (as written): Listen for the WebSocket 'message' event and parse the result. Server messages have exactly one of these fields:

Compatibility recommendation (not in the official docs): accept a message with at most one listed field other than `usageMetadata`, with or without `usageMetadata`; the Gemini Developer API proto declares `usage_metadata` outside the oneof (Notes).

Adapted (not in the official docs): the top-level `inputTranscription` / `outputTranscription` lines are left out; transcriptions arrive in `serverContent` (Notes).

```text
{
  "setupComplete": BidiGenerateContentSetupComplete,
  "serverContent": BidiGenerateContentServerContent,
  "toolCall": BidiGenerateContentToolCall,
  "toolCallCancellation": BidiGenerateContentToolCallCancellation
  "usageMetadata": UsageMetadata
  "goAway": GoAway
  "sessionResumptionUpdate": SessionResumptionUpdate
}
```

Adapted (not in the official docs): every frame, text or binary, is parsed as a JSON server message; binary frames arrive as `ArrayBuffer` and are decoded synchronously, so messages are handled in the order received (Notes).

```javascript
ws.binaryType = "arraybuffer";
const decoder = new TextDecoder();
ws.addEventListener("message", (evt) => {
  const message = JSON.parse(typeof evt.data === "string" ? evt.data : decoder.decode(evt.data));
  // Process JSON response
});
```

Measured on google-genai 3.6.1: with `interaction_status` set, receive until `IDLE`; with none, until `turn_complete` (Notes).

### Incremental content updates

Use incremental updates to send text input, establish session context, or restore session context. For short contexts send turn-by-turn interactions; for longer contexts provide a single summary message to free up the context window.

```json
{
  "clientContent": {
    "turns": [
      {
          "parts":[
          {
            "text": ""
          }
        ],
        "role":"user"
      },
      {
          "parts":[
          {
            "text": ""
          }
        ],
        "role":"model"
      }
    ],
    "turnComplete": true
  }
}
```

### Voice

From the source: "To specify a voice, set the `voiceName` within the `speechConfig` object, as part of your session configuration." The object below is that `speechConfig` value, sent as `setup.generationConfig.speechConfig` (see the session configuration above).

```json
{
  "voiceConfig": {
    "prebuiltVoiceConfig": {
      "voiceName": "VOICE_NAME"
    }
  }
}
```

## Options / Props

### Supported client messages

| Message | Description |
|---|---|
| `BidiGenerateContentSetup` | Session configuration to be sent in the first message |
| `BidiGenerateContentClientContent` | Incremental content update of the current conversation delivered from the client |
| `BidiGenerateContentRealtimeInput` | Real time audio or video input |
| `BidiGenerateContentToolResponse` | Response to a `ToolCallMessage` received from the server |
| `BidiGenerateContentContextUpdate` | Update to the system instruction or tools of the current session (Gemini 3.8 Live) |

### Supported server messages

| Message | Description |
|---|---|
| `BidiGenerateContentSetupComplete` | Sent by the server in response to the client's `BidiGenerateContentSetup` message, when setup is complete |
| `BidiGenerateContentServerContent` | Content generated by the model in response to a client message |
| `BidiGenerateContentToolCall` | Request for the client to run the function calls and return the responses with the matching IDs |
| `BidiGenerateContentToolCallCancellation` | Sent when a function call is canceled due to the user interrupting model output |
| `UsageMetadata` | A report of the number of tokens used by the session so far |
| `GoAway` | A signal that the current connection will soon be terminated |
| `SessionResumptionUpdate` | A session checkpoint, which can be resumed |
| `BidiGenerateContentTranscription` | A transcription of either the user's or model's speech. Received inside `serverContent` (`inputTranscription` / `outputTranscription`), not as a top-level message (Notes) |

### BidiGenerateContentClientContent

| Field | Description |
|---|---|
| `turns[]` | `Content` Optional. The content appended to the current conversation with the model. For single-turn queries, this is a single instance. For multi-turn queries, this is a repeated field that contains conversation history and latest request. In the WebSocket JSON, `turns` is an array, with one element for a single turn (Notes). |
| `turn_complete` | `bool` Optional. If true, indicates that the server content generation should start with the currently accumulated prompt. Otherwise, the server will await additional messages before starting generation. |

### BidiGenerateContentContextUpdate

| Field | Description |
|---|---|
| `tools` | `Tools` Optional. An updated list of tools the model may use to generate the subsequent responses. If set, this list replaces the previously provided tools. The tools are part of the model preamble, so updating them invalidates the prefix cache. Clients should only update this field when strictly necessary as it might have a performance impact on the model generation. |
| `system_instruction` | `Content` Optional. Updated system instruction for the model. If set, overrides `BidiGenerateContentSetup.system_instruction`. The system instructions are part of the model preamble, so updating them invalidates the prefix cache. Clients should only update this field when strictly necessary as it might have a performance impact on the model generation. |

### Tools

| Field | Description |
|---|---|
| `tools[]` | `Tool` Optional. The list of tools the model may use to generate the next response. |

### BidiGenerateContentRealtimeInput

| Field | Description |
|---|---|
| `media_chunks[]` | `Blob` Optional. Inlined bytes data for media input. |
| `audio` | `Blob` Optional. These form the realtime audio input stream. |
| `video` | `Blob` Optional. These form the realtime video input stream. |
| `activity_start` | `ActivityStart` Optional. Marks the start of user activity. This can only be sent if automatic (i.e. server-side) activity detection is disabled. |
| `activity_end` | `ActivityEnd` Optional. Marks the end of user activity. This can only be sent if automatic (i.e. server-side) activity detection is disabled. |
| `audio_stream_end` | `bool` Optional. Indicates that the audio stream has ended, e.g. because the microphone was turned off. This should only be sent when automatic activity detection is enabled (which is the default). The client can reopen the stream by sending an audio message. |
| `text` | `string` Optional. These form the realtime text input stream. |

### BidiGenerateContentServerContent

| Field | Description |
|---|---|
| `turn_complete` | `bool` Output only. If true, indicates that the model is done generating. Generation will only start in response to additional client messages. Can be set alongside `content`, indicating that the `content` is the last in the turn. |
| `interrupted` | `bool` Output only. If true, indicates that a client message has interrupted current model generation. If the client is playing out the content in realtime, this is a good signal to stop and empty the current queue. If the client is playing out the content in realtime, this is a good signal to stop and empty the current playback queue. |
| `generation_complete` | `bool` Output only. If true, indicates that the model is done generating. When model is interrupted while generating there will be no 'generation_complete' message in interrupted turn, it will go through 'interrupted \> turn_complete'. When model assumes realtime playback there will be delay between generation_complete and turn_complete that is caused by model waiting for playback to finish. |
| `grounding_metadata` | `GroundingMetadata` Output only. Metadata specifies sources used to ground generated content. |
| `input_transcription` | `Transcription` Optional. Input transcription. The transcription is independent of the model turn, which means it does not imply any ordering between transcription and model turn. |
| `output_transcription` | `Transcription` Optional. Output transcription. The transcription is independent of the model turn, which means it does not imply any ordering between transcription and model turn. |
| `turn_complete_reason` | `TurnCompleteReason` Output only. The reason why the turn is complete. |
| `speech_state` | `SpeechState` Output only. Indicates the current state of speech detection on `realtime_input.audio`. Not set or zero if the state is unchanged. |
| `interim_input_transcription` | `Transcription` Optional. Low-latency interim transcription updated while the user is speaking. |
| `interaction_status` | `InteractionStatus` Output only. The current activity status of the live session. Always sent alongside `turn_complete`. |
| `model_turn` | `Content` Output only. The content that the model has generated as part of the current conversation with the user. |

### InteractionStatus

| Enum | Description |
|---|---|
| `INTERACTION_STATUS_UNSPECIFIED` | Unspecified interaction status. |
| `IN_PROGRESS` | The server is still actively processing user input or running background reasoning. More model output may follow. |
| `REQUIRES_ACTION` | Deprecated: Use IDLE instead. The server has completed all processing and background reasoning. This item is deprecated! |
| `IDLE` | The server has completed all processing and background reasoning. |

### SpeechState

| Enum | Description |
|---|---|
| `SPEECH_STATE_UNSPECIFIED` | Unspecified speech state. If the speech state is changing, one of the other values will be set. |
| `NON_SPEECH` | No speech detected. |
| `SPEECH` | Speech detected. |

### Transcription

| Field | Description |
|---|---|
| `text` | `string` Optional. The transcription text. |
| `finished` | `bool` Optional. Indicates whether the transcription is complete. |

### TurnCompleteReason

| Enum | Description |
|---|---|
| `TURN_COMPLETE_REASON_UNSPECIFIED` | Reason is unspecified. |
| `MALFORMED_FUNCTION_CALL` | The function call generated by the model is invalid. |
| `RESPONSE_REJECTED` | The response is rejected by the model. |
| `NEED_MORE_INPUT` | Needs more input from the user. |
| `PROHIBITED_INPUT_CONTENT` | Input safety related finish reasons. Replicated from learning/genai/beyond/recipe_runner/finish_reason.proto:FinishReason. Input content is prohibited. |
| `IMAGE_PROHIBITED_INPUT_CONTENT` | Input image contains prohibited content. |
| `INPUT_TEXT_CONTAIN_PROMINENT_PERSON_PROHIBITED` | Input text contains prominent person reference. |
| `INPUT_IMAGE_CELEBRITY` | Input image contains celebrity. |
| `INPUT_IMAGE_PHOTO_REALISTIC_CHILD_PROHIBITED` | Input image contains photo realistic child. |
| `INPUT_TEXT_NCII_PROHIBITED` | Input text contains NCII content. |
| `INPUT_OTHER` | Other input safety issue. |
| `INPUT_IP_PROHIBITED` | Input contains IP violation. |
| `BLOCKLIST` | Input matched blocklist. |
| `UNSAFE_PROMPT_FOR_IMAGE_GENERATION` | Input is unsafe for image generation. |
| `GENERATED_IMAGE_SAFETY` | Output safety related finish reasons. Replicated from learning/genai/beyond/recipe_runner/finish_reason.proto:FinishReason. Generated image failed safety check. |
| `GENERATED_CONTENT_SAFETY` | Generated content failed safety check. |
| `GENERATED_AUDIO_SAFETY` | Generated audio failed safety check. |
| `GENERATED_VIDEO_SAFETY` | Generated video failed safety check. |
| `GENERATED_CONTENT_PROHIBITED` | Generated content is prohibited. |
| `GENERATED_CONTENT_BLOCKLIST` | Generated content matched blocklist. |
| `GENERATED_IMAGE_PROHIBITED` | Generated image is prohibited. |
| `GENERATED_IMAGE_CELEBRITY` | Generated image contains celebrity. |
| `GENERATED_IMAGE_PROMINENT_PEOPLE_DETECTED_BY_REWRITER` | Generated image contains prominent people detected by rewriter. |
| `GENERATED_IMAGE_IDENTIFIABLE_PEOPLE` | Generated image contains identifiable people. |
| `GENERATED_IMAGE_MINORS` | Generated image contains minors. |
| `OUTPUT_IMAGE_IP_PROHIBITED` | Generated image contains IP violation. |
| `GENERATED_OTHER` | Other generated content issue. |
| `MAX_REGENERATION_REACHED` | Max regeneration attempts reached. |

### BidiGenerateContentSetup

| Field | Description |
|---|---|
| `model` | `string` Required. The fully qualified name of the publisher model. Publisher model format: `projects/{project}/locations/{location}/publishers/\*/models/\*` |
| `generation_config` | `GenerationConfig` Optional. Generation config. The following fields aren't supported: - `response_logprobs` - `response_mime_type` - `logprobs` - `response_schema` - `stop_sequence` - `routing_config` - `audio_timestamp` |
| `system_instruction` | `Content` Optional. The user provided system instructions for the model. Note: only text should be used in parts and content in each part will be in a separate paragraph. |
| `tools[]` | `Tool` Optional. A list of `Tools` the model may use to generate the next response. A `Tool` is a piece of code that enables the system to interact with external systems to perform an action, or set of actions, outside of knowledge and scope of the model. |
| `session_resumption` | `SessionResumptionConfig` Optional. Configures session resumption mechanism. If included, the server will send periodical `SessionResumptionUpdate` messages to the client. |
| `context_window_compression` | `ContextWindowCompressionConfig` Optional. Configures context window compression mechanism. If included, server will compress context window to fit into given length. |
| `realtime_input_config` | `RealtimeInputConfig` Optional. Configures the handling of realtime input. |
| `input_audio_transcription` | `AudioTranscriptionConfig` Optional. Configures transcription of the input audio, which aligns with the input audio language. |
| `output_audio_transcription` | `AudioTranscriptionConfig` Optional. Configures transcription of the output audio, which aligns with the language code specified for the output audio. |
| `explicit_vad_signal` | `bool` Optional. Indicates whether the server sends the built-in VAD signal to the user. |
| `proactivity` | `ProactivityConfig` Optional. Configures the proactivity of the model. This allows the model to respond proactively to the input and to ignore irrelevant input. |
| `avatar_config` | `AvatarConfig` Optional. Config for video generation. |
| `safety_settings[]` | `SafetySetting` Optional. List of safety settings to use for blocking unsafe content. |
| `history_config` | `HistoryConfig` Optional. Configuration for the conversation history. |
| `labels` | `map<string, string>` Optional. The labels with user-defined metadata for the request. It is used for billing and reporting only. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |

### AudioTranscriptionConfig

| Field | Description |
|---|---|
| `language_codes[]` | `string` Optional. BCP-47 language codes providing hints about the languages present in the audio. If omitted or empty, defaults to automatic language detection. |
| `adaptation_phrases[] (deprecated)` | `string` This item is deprecated! Optional. Deprecated: Use `custom_vocabulary` instead. A list of phrases used for speech adaptation, which biases the speech recognition model to improve recognition of these specific terms. |
| `custom_vocabulary[]` | `string` Optional. A list of custom vocabulary phrases to bias the speech recognition model toward recognizing specific terms. |
| `mode` | `Mode` Optional. Configures transcription mode. Supported values: `VERBATIM`, `SMART`. If unspecified, defaults to `VERBATIM` transcription. In `SMART` mode, the model performs disfluency removal (eliminating filler words, repetitions, and false starts), light grammatical cleanup, automatic formatting (paragraphs, bullet points, numbered lists), and minor user edits (inline self-corrections). Timestamps and diarization are incompatible with mode `SMART`. |
| Union field `language_config`. Deprecated: Use top-level `language_codes` instead. `language_config` can be only one of the following: | |
| `language_auto (deprecated)` | `LanguageAuto` This item is deprecated! Optional. Deprecated: Use top-level `language_codes` instead. The model will detect the language automatically. |
| `language_hints (deprecated)` | `LanguageHints` This item is deprecated! Optional. Deprecated: Use top-level `language_codes` instead. Specifies one or more languages in the audio. |

### LanguageHints

| Field | Description |
|---|---|
| `language_codes[] (deprecated)` | `string` This item is deprecated! Required. Deprecated: Use top-level `language_codes` instead. BCP-47 language codes. At least one must be specified. |

### Mode

| Enum | Description |
|---|---|
| `MODE_UNSPECIFIED` | Unspecified transcription mode. |
| `VERBATIM` | Verbatim transcription mode. |
| `SMART` | Smart transcription mode. |

### BidiGenerateContentSetupComplete

| Field | Description |
|---|---|
| `session_id` | `string` Output only. The session id of the session. |

### BidiGenerateContentToolCall

| Field | Description |
|---|---|
| `function_calls[]` | `FunctionCall` Output only. The function call to be executed. |

### BidiGenerateContentToolCallCancellation

| Field | Description |
|---|---|
| `ids[]` | `string` Output only. The ids of the tool calls to be cancelled. |

### BidiGenerateContentToolResponse

| Field | Description |
|---|---|
| `function_responses[]` | `FunctionResponse` Optional. The response to the function calls. |

## Notes

- Supported models (from the source, retrieved 2026-12-24): Gemini Transcribe 1 (https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1), Gemini Robotics ER 2 Streaming, preview (https://docs.cloud.google.com/gemini/platform/models/gemini/robotics-er-2-streaming), Gemini 4 Live Translate (https://docs.cloud.google.com/gemini/platform/models/gemini/4-live-translate), Gemini 3.8 Live (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live), Gemini 3.5 Transcribe (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe), Gemini 3.5 Live Translate, preview (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate), Gemini 2.5 Flash with Gemini Live API native audio (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api).
- Limitations (from the source, which says they apply to "Gemini Live API and Gemini 2.0"): "The default maximum length of a conversation session is 10 minutes."; video "is processed at 1 frame per second (FPS)", which makes the API unsuitable for fast-changing video; "Manual endpointing isn't supported."; "Token count isn't supported."; rate limits "5,000 concurrent sessions per project" and "4M tokens per minute".
- `BidiGenerateContentSetup`: "Message to be sent in the first and only first client message. Contains configuration that will apply for the duration of the streaming session." Clients should wait for `BidiGenerateContentSetupComplete` before sending any additional messages.
- `BidiGenerateContentClientContent`: "All the content here is unconditionally appended to the conversation history and used as part of the prompt to the model to generate content. A message here will interrupt any current model generation."
- `BidiGenerateContentRealtimeInput` differs from `ClientContentUpdate`: it can be sent continuously without interruption to model generation; end of turn is derived from user activity (for example, end of speech); data is processed incrementally even before the end of turn; it "Is always assumed to be the user's input (cannot be used to populate conversation history)."
- `BidiGenerateContentContextUpdate`: "Only fields that are set will be updated. Updates are guaranteed to be processed *in order* with the rest of the inputs." `Tools` wraps the tool list: `tools` unset keeps the previously provided tools; `tools` set (even with an empty list) replaces them.
- `BidiGenerateContentToolCallCancellation`: previously issued tool calls with the specified IDs should be cancelled; "If there were side-effects to those tool calls, clients may attempt to undo the tool calls. This message occurs only in cases where the clients interrupt server turns." `ActivityStart`, `ActivityEnd` and `LanguageAuto` have no fields.
- Gemini Live API is designed for server-to-server communication and only provides server to server authentication; it is not recommended for direct client use. Route client input through an intermediate application server. For web and mobile apps the source recommends the Daily integration.
- Do not use `BidiGenerateContentClientContent` to answer function calls (even though content parts can be `functionResponse`); use `BidiGenerateContentToolResponse`. In bidi APIs function calling happens over dedicated messages, not `Content` parts.
- The source says "All functions must be declared at the start of the session by sending tool definitions as part of the `BidiGenerateContentSetup` message."; Gemini 3.8 Live can also add or replace function declarations later with `BidiGenerateContentContextUpdate` ("Function declarations aren't affected and can be added in any tools update.", start-manage-session.md). Functions are defined with a select subset of the OpenAPI schema format (`name`, `description`, `parameters` with `type`, `properties`, `required`). The source says "From a single prompt, the model can generate multiple function calls and the code necessary to chain their outputs. This code executes in a sandbox environment, generating subsequent `BidiGenerateContentToolCall` messages."; "This code" is that generated chaining code, not a function you declare. Execution pauses until each result is available.
- Not in the official docs: a function you declare is run by your application, with your application's permissions, and Google does not isolate it (the source: "Request for the client to execute the `function_calls`"). For an isolated environment, the server-side code execution tool page says "Code execution lets the model run code in the API backend in a fixed, isolated environment." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution).
- VAD: automatic VAD is on by default (configure with `RealtimeInputConfig.AutomaticActivityDetection`, v1beta1 field). When the audio stream pauses for more than a second (for example, the microphone is turned off), the client sends `audio_stream_end` (a `BidiGenerateContentRealtimeInput` field) to flush cached audio. With `disabled` set to `true`, the client sends `ActivityStart` and `ActivityEnd` instead and doesn't send `audio_stream_end`.
- Source inconsistency: the limitations say "Manual endpointing isn't supported.", while the VAD section says automatic VAD "can be turned off" and the client then sends `ActivityStart` and `ActivityEnd`, and `activity_start` "can only be sent if automatic (i.e. server-side) activity detection is disabled." The docs do not settle which models allow this.
- Audio inputs and outputs negatively impact the model's ability to use function calling. The rate limit above is as stated in this reference; the session guide states "For `gemini-live-2.5-flash-native-audio`, you can have up to 1,000 concurrent sessions per project by default." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session).
- Field-level links in the source point to the `google.cloud.aiplatform.v1beta1` protobuf definitions; the `google.cloud.aiplatform.v1` `LlmBidiService` is used by the WSS endpoint (see start-manage-session.md).
- Audio formats: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api#supported-audio-formats. Code execution: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution
- The source also shows several Colab notebook links.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api (retrieved 2026-11-21; supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the session configuration shows `"systemInstruction": string`, but `BidiGenerateContentSetup.system_instruction` is a `Content` ("only text should be used in parts"), so the example shows `{ "parts": [ { "text": string } ] }`; the source shows the configuration without the `setup` field that a client message needs (it "must have *exactly one* of the fields"), so the example wraps it. The server messages table describes `BidiGenerateContentSetupComplete` as "A `BidiGenerateContentSetup` message from the client, sent when setup is complete", while its definition says "Sent in response to a `BidiGenerateContentSetup` message from the client."; the table follows the definition.
- Corrected from the official docs: the server message list shows top-level `inputTranscription` and `outputTranscription`, but `BidiGenerateContentServerContent` defines `input_transcription` and `output_transcription` ("The transcription is independent of the model turn"), so transcriptions are read from `serverContent.inputTranscription` / `serverContent.outputTranscription`; the `BidiGenerateContentTranscription` row of the server messages table keeps the source's description and adds this location.
- Adapted from the official docs: the source's handler treats a `Blob` frame as media ("Process the received data (audio, video, etc.)"); server messages are JSON objects with one of the fields above (audio arrives as `inlineData` in `serverContent.modelTurn.parts`), and google-genai 3.6.1 `AsyncSession._receive` reads every frame with `recv(decode=False)` and parses it with `json.loads`, so the example parses both frame types as JSON. The handler sets `binaryType = "arraybuffer"` and decodes with `TextDecoder` instead of awaiting `Blob.text()`: an `async` listener that awaits lets a later frame be handled first (for example, an audio chunk queued after an interruption has cleared playback).
- Source inconsistency: the `turns[]` row says "For single-turn queries, this is a single instance.", but the field is repeated: the `clientContent` JSON example on this page sends an array, and google-genai 3.6.1 types it as `list[Content]` and serializes one `Content` as a one-element array. The row is kept as written.
- Source inconsistency (not settled): the Agent Platform list puts `usageMetadata` among the "*exactly one*" fields, but the Gemini Developer API proto (`google/ai/generativelanguage/v1beta/generative_service.proto`, googleapis commit `56eddd2`) declares `usage_metadata` outside the `message_type` oneof of `BidiGenerateContentServerMessage`. The list is copied as written.
- Source inconsistency: the official server-message block has no commas from `toolCallCancellation` onward. The lines shown are kept as written: read the block as a schema sketch of field names and types, not as parseable JSON or as one message carrying every field.
- Source inconsistency: `turn_complete` says the model "is done generating", but `IN_PROGRESS` with it says "More model output may follow."

## Related

- [live-api-overview.md](./live-api-overview.md)
- [start-manage-session.md](./start-manage-session.md)
- [configure-gemini-capabilities.md](./configure-gemini-capabilities.md)
