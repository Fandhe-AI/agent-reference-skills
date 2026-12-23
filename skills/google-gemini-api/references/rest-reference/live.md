---
source: https://ai.google.dev/api/live
---

# Live API - WebSockets API reference

Reference for the stateful Live API over WebSockets (`BidiGenerateContent`): session setup, client and server messages, and ephemeral authentication tokens.

## Signature / Usage

```text
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent
```

Session configuration (first message, `setup`; `string`, `integer`, `number`, and `object` are type placeholders, as in the source):

```text
{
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
    "speechConfig": object,
    "mediaResolution": object,
    "translationConfig": object
  },
  "systemInstruction": string,
  "tools": [object]
}
```

Each client message is one JSON object with exactly one of:

```text
{
  "setup": BidiGenerateContentSetup,
  "clientContent": BidiGenerateContentClientContent,
  "realtimeInput": BidiGenerateContentRealtimeInput,
  "toolResponse": BidiGenerateContentToolResponse
}
```

Receiving (Python SDK):

```python
async with client.aio.live.connect(model='gemini-3.8-live', config=config) as session:
    await session.send_realtime_input(text='Hello world!')
    async for message in session.receive():
        print(message)
```

Create an ephemeral auth token:

```text
POST https://generativelanguage.googleapis.com/v1beta/auth_tokens
```

## Options / Props

Client messages:

| Message | Description |
|------|-------------|
| BidiGenerateContentSetup | Session configuration to be sent in the first message (and only the first). Wait for `BidiGenerateContentSetupComplete` before sending anything else. |
| BidiGenerateContentClientContent | Incremental content update of the current conversation (`turns[]`, `turnComplete`). Unconditionally appended to history and interrupts any current model generation. |
| BidiGenerateContentRealtimeInput | Real time audio, video, or text input (`audio`, `video`, `text`, `activityStart`, `activityEnd`, `mediaResolution`, `audioStreamEnd`; `mediaChunks[]` is deprecated). Streams are concurrent; ordering across them is not guaranteed; end of turn is derived from user activity. |
| BidiGenerateContentToolResponse | Response to a `ToolCall` (`functionResponses[]`, matched to function calls by `id`). |

`BidiGenerateContentSetup` fields: `model` (required, `models/{model}`), `generationConfig`, `systemInstruction`, `tools[]`, `realtimeInputConfig`, `sessionResumption`, `contextWindowCompression`, `inputAudioTranscription`, `outputAudioTranscription`, `proactivity`, `historyConfig`, `labels`. Not supported in `generationConfig`: `responseLogprobs`, `responseMimeType`, `logprobs`, `responseSchema`, `responseJsonSchema`, `stopSequence`, `skipResponseCache`, `routingConfig`, `audioTimestamp`.

Server messages (`BidiGenerateContentServerMessage`): `usageMetadata` may accompany exactly one of the other fields. The union `messageType` fields are `setupComplete`, `serverContent`, `toolCall`, `toolCallCancellation`, `goAway`, `sessionResumptionUpdate`; `voiceActivity` (`type`: `ACTIVITY_START` / `ACTIVITY_END`, `audioOffset`) is also listed.

`BidiGenerateContentServerContent` fields: `generationComplete`, `turnComplete`, `interrupted`, `groundingMetadata`, `inputTranscription`, `interimInputTranscription`, `outputTranscription`, `urlContextMetadata`, `waitingForInput`, `interactionStatus`, `modelTurn`. `interactionStatus` (`IN_PROGRESS` / `IDLE`) is always sent alongside `turnComplete`.

Configuration messages used in `setup`:

| Message | Fields |
|------|-------------|
| RealtimeInputConfig | `automaticActivityDetection`, `activityHandling` (`START_OF_ACTIVITY_INTERRUPTS` default, `NO_INTERRUPTION`), `turnCoverage` (`TURN_INCLUDES_ONLY_ACTIVITY` default for Gemini 2.5, `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO` default for Gemini 3.1 and onwards, `TURN_INCLUDES_ALL_INPUT`), `interimTranscriptTimestampEnabled` |
| AutomaticActivityDetection | `disabled`, `startOfSpeechSensitivity`, `endOfSpeechSensitivity` (both default to high), `prefixPaddingMs`, `silenceDurationMs` |
| AudioTranscriptionConfig | `languageCodes[]`, `customVocabulary[]`, `wordTimestamp`, `diarization`, `sourceText`, `mode` (`VERBATIM` default, `SMART`; timestamps and diarization are incompatible with `SMART`) |
| ContextWindowCompressionConfig | `slidingWindow` (`targetTokens`, default `triggerTokens` / 2), `triggerTokens` (default 80% of the model's context window limit) |
| SessionResumptionConfig | `handle`; the server answers with `SessionResumptionUpdate` (`newHandle`, `resumable`) |
| ProactivityConfig | `proactiveAudio`, `proactiveVideo` (requires `proactiveAudio`) |
| HistoryConfig | `initialHistoryInClientContent` |
| TranslationConfig (in `generationConfig`) | `targetLanguageCode` (required), `echoTargetLanguage`; Live Translate models only |

Ephemeral authentication tokens (`AuthToken`):

| Name | Type | Description |
|------|------|-------------|
| name | string | Output only. The token itself. |
| expireTime | string | Optional. Input only. Immutable. After this time messages in BidiGenerateContent sessions are rejected. Defaults to 30 minutes in the future; if set, must be less than 20 hours in the future. |
| newSessionExpireTime | string | Optional. Input only. Immutable. After this time new Live API sessions using the token are rejected. Defaults to 60 seconds in the future; if set, must be less than 20 hours in the future. |
| fieldMask | string | Optional. Input only. Immutable. Empty and no `bidiGenerateContentSetup`: the setup comes from the connection. Empty with `bidiGenerateContentSetup`: the setup comes entirely from the token request. Not empty: the listed fields from the token request overwrite the connection's setup. |
| bidiGenerateContentSetup | BidiGenerateContentSetup | Optional (union `config`). Configuration specific to `BidiGenerateContent`. |
| uses | integer | Optional. Input only. Immutable. Number of times the token can be used; zero means no limit; default is 1. Resuming a Live API session does not count as a use. |

WebSocket close codes:

| Close code | Name | Mapped HTTP / gRPC statuses | Common causes |
|------|------|------|-------------|
| `1000` | Normal Closure | `200 OK`, `499 CANCELLED` | Normal client close or clean server finish. |
| `1006` | Abnormal Closure | Transport disconnect (no close frame) | Network interruption, proxy timeout, or abrupt TCP close. |
| `1007` | Invalid Frame Payload Data | `400 INVALID_ARGUMENT`, `400 FAILED_PRECONDITION` | Malformed JSON, unsupported setup parameter, invalid BCP-47 language code, unsupported voice ID, or text input on an audio-only model such as `gemini-4-live-translate`. |
| `1008` | Policy Violation | `401`, `403`, `404`, `409 ABORTED`, `409 ALREADY_EXISTS`, `412 Precondition Failed`, `501` | 120-second client inactivity timeout (no `GoAway`), unheeded `GoAway` past the drain deadline on models such as `gemini-4-live-translate` and `gemini-3.1-flash-live-preview`, invalid or expired credentials, unsupported model or region, or a duplicate session on the same resumption handle. |
| `1011` | Internal Error | `429 RESOURCE_EXHAUSTED`, `500 INTERNAL`, `503 UNAVAILABLE`, `504 DEADLINE_EXCEEDED` | Session exceeded maximum duration or unheeded `GoAway` past the drain deadline on models such as `gemini-4-live`, rate or quota limit exceeded, or transient server error. |

## Notes

- Availability: Live API, v1beta only. The source page warns "Preview: The Live API is in preview." and states the URL is for version `v1beta`.
- The session page says you cannot update the configuration while the connection is open; you can change parameters except the model when pausing and resuming via session resumption. The session management guide documents an exception for `gemini-live-1` and `gemini-4-live`: a `contextUpdate` message that changes `systemInstruction` and `tools` (see [Session management](../live-realtime/session-management.md)). This reference does not list `contextUpdate`.
- The session page gives general conversational sessions a ~10-minute connection lifetime; the session management guide gives around 60 minutes on `gemini-live-1` and `gemini-4-live`, and around 10 minutes on earlier conversational models. `gemini-4-live-translate` streams for up to 60 minutes.
- 120 seconds without post-setup client messages (or active model output after client input) closes the session with `1008` and no `GoAway`; Ping/Pong frames do not reset the timer.
- `session.receive()` in Python ends after each completed turn; wrap it in a `while True:` loop for multi-turn or continuous audio streams.
- `gemini-live-1` rejects `historyConfig` and `role: "model"` turns in `clientContent.turns`.
- Ephemeral tokens obtained via `AuthTokenService.CreateToken` are used with `GenerativeService.BidiGenerateContentConstrained`, either in an `access_token` query parameter or in an HTTP `Authorization` header with "`Token`" prefixed.
- Message types also documented in the source: `ActivityStart` / `ActivityEnd`, `ActivityHandling`, `AudioTranscriptionConfig`, `AutomaticActivityDetection`, `ContextWindowCompressionConfig` / `SlidingWindow`, `GoAway`, `HistoryConfig`, `ProactivityConfig`, `RealtimeInputConfig`, `SessionResumptionConfig` / `SessionResumptionUpdate`, `TranslationConfig`, `LiveUsageMetadata`, `BidiGenerateContentTranscription`, `UrlContextMetadata`, `VoiceActivity`.
- Function calling in the bidi API happens over dedicated tool messages, not `Content` parts as in unary / server-streaming `generateContent`.
- Distinct from openai-realtime-audio (OpenAI Realtime API over WebRTC / WebSocket / SIP).
- This page covers `BidiGenerateContent`. The Live Interactions API endpoints (`/v1beta/interactions`, `:webrtc`, `/v1beta/interactions/live`, interaction-scoped `auth_tokens`) are in [Live Interactions API](../live-realtime/live-interactions.md).
- Source: https://aistudio.google.com/api-reference/live (fetched 2026-12-23).
- Source for the session configuration, messages, and lifecycle: https://aistudio.google.com/api-reference/live/bidi-generate-content (fetched 2026-12-23).
- Source for the token fields: https://aistudio.google.com/api-reference/generate-content/create-token (fetched 2026-12-23).
- Source for the `gemini-live-1` history limits: https://aistudio.google.com/docs/models/gemini-live-1 (fetched 2026-12-23).

## Related

- [Live API overview](../live-realtime/overview.md)
- [Session management with Live API](../live-realtime/session-management.md)
- [Ephemeral tokens](../live-realtime/ephemeral-tokens.md)
- [Live Music API](./live-music.md)
- [Generating content](./generate-content.md)
