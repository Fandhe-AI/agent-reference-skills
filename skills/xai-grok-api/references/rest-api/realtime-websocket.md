---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# Realtime (WebSocket)

Real-time voice conversations with Grok models via WebSocket. The connection begins with an HTTP GET that is upgraded to WebSocket (status 101). Once connected, the client and server exchange JSON messages to configure the session, stream audio, and receive responses. For SIP calls, connect with the `call_id` from a `realtime.call.incoming` webhook.

## Signature / Usage

WebSocket endpoint:

```
wss://api.x.ai/v1/realtime
```

Message flow (Example Message Flow in the official page):

```
session.created
conversation.created
session.update
session.updated
conversation.item.create
conversation.item.added
response.create
response.created
response.output_item.added
response.content_part.added
response.output_audio.delta
response.output_audio_transcript.delta
response.output_audio.done
response.output_audio_transcript.done
response.content_part.done
response.output_item.done
response.done
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `call_id` | string | optional | SIP call identifier from a `realtime.call.incoming` webhook. When provided, the WebSocket connects to that inbound SIP call. Authenticate with a Grok API key; ephemeral client secrets are not supported for SIP `call_id` sessions. |
| `model` | string | optional, default: grok-voice-latest | Model to use for the session. Ignored when `call_id` is provided because the session is bound to the inbound SIP call. Use grok-voice-latest for the best experience on direct WebSocket sessions. |
| `reasoning.effort` | string | optional, default: high | Controls whether the model uses reasoning. Defaults to `high`. |

### Client Messages

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `session.update` | — | — | Update session configuration such as system prompt, voice, audio format, turn detection, and tools. |
| `input_audio_buffer.append` | — | — | Append chunks of base64-encoded audio data to the input buffer. The server does not send back a corresponding message. |
| `input_audio_buffer.commit` | — | — | Commit the audio buffer as a user message. Only available when `turn_detection` type is `null`. Confirmed by `input_audio_buffer.committed` from the server. |
| `conversation.item.create` | — | — | Create a new conversation item. Can be a user text message, an assistant text message for history seeding, a function call for seeding tool-use history, or a function call output. |
| `input_audio_buffer.clear` | — | — | Clear the input audio buffer. Use this to discard any pending audio data without committing it. |
| `conversation.item.delete` | — | — | Delete a conversation item by ID. The server confirms deletion with a `conversation.item.deleted` event. |
| `conversation.item.truncate` | — | — | Truncate a previous assistant audio message item. Removes audio and transcript content after the specified duration, keeping only the content up to that point. The server confirms with a `conversation.item.truncated` event. |
| `response.create` | — | — | Request the server to create a new assistant response. This is handled automatically when using server-side VAD. |
| `response.cancel` | — | — | Cancel an in-progress response. In VAD mode, interruptions are automatic — use this for manual cancel in non-VAD mode. |

### Server Messages

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `session.created` | — | — | Sent automatically on WebSocket connection. Contains the session configuration. |
| `conversation.created` | — | — | The first message on connection. Notifies the client that a conversation session has been created. |
| `session.updated` | — | — | Acknowledges the client's session.update message that the session has been configured. |
| `input_audio_buffer.speech_started` | — | — | Notifies that the server's VAD detected the start of speech. Only available with server_vad turn detection. |
| `input_audio_buffer.speech_stopped` | — | — | Notifies that the server's VAD detected the end of speech. Only available with server_vad turn detection. |
| `input_audio_buffer.committed` | — | — | Input audio buffer has been committed as a user message. |
| `input_audio_buffer.timeout_triggered` | — | — | The `turn_detection.idle_timeout_ms` idle timer fired: no user speech was detected for the configured duration after the assistant finished responding. The server commits a silent user turn and generates a proactive check-in. |
| `input_audio_buffer.cleared` | — | — | Confirms the input audio buffer has been cleared. |
| `conversation.item.deleted` | — | — | Confirms a conversation item has been deleted. |
| `conversation.item.added` | — | — | A new user or assistant message has been added to the conversation history. |
| `conversation.item.truncated` | — | — | Confirms that a conversation item has been truncated. Sent in response to a `conversation.item.truncate` client event. |
| `conversation.item.input_audio_transcription.completed` | — | — | Audio transcription for the user's input has been completed. |
| `conversation.item.input_audio_transcription.updated` | — | — | Streaming transcription update for the user's audio input. Emitted as the user speaks, providing the cumulative transcript so far before the final `completed` event. Note that this is the cumulative transcript which may have corrections to previous updated transcripts — this is different from a transcript delta. Only emitted when `audio.input.transcription.model` is set to `grok-transcribe` in the session configuration. Useful for displaying live captions. |
| `input_audio_buffer.dtmf_event_received` | — | — | A DTMF tone (phone keypress) was detected on a SIP session. SIP only — not emitted on direct WebSocket connections. Digits are buffered server-side and flushed as a text message to the model on `#` key, 2.5s idle, or when the user begins speaking. |
| `response.created` | — | — | A new assistant response turn is in progress. Audio deltas from this turn share the same response_id. |
| `response.output_item.added` | — | — | A new assistant response item is added to the message history. |
| `response.output_item.done` | — | — | An output item is complete. |
| `response.content_part.added` | — | — | A content part starts within an output item. |
| `response.content_part.done` | — | — | A content part finishes. |
| `response.output_audio_transcript.delta` | — | — | Streaming text transcript delta of the assistant's audio response. |
| `response.output_audio_transcript.done` | — | — | The audio transcript for this assistant turn has finished generating. |
| `response.output_audio.delta` | — | — | Streaming base64-encoded audio delta of the assistant's response. |
| `response.output_audio.done` | — | — | Audio generation for this assistant turn has finished. |
| `response.text.delta` | — | — | Text-mode output delta (when using text modality). |
| `response.output_text.delta` | — | — | Text-mode output delta using the OpenAI GA event name. Functionally identical to `response.text.delta`. Clients should handle both event names for maximum compatibility. |
| `response.function_call_arguments.delta` | — | — | Streaming function call arguments. |
| `response.function_call_arguments.done` | — | — | A function call has been triggered with complete arguments. Your code should execute the function and return results via `conversation.item.create` with type `function_call_output`. |
| `mcp_list_tools.in_progress` | — | — | MCP tool discovery has started. |
| `mcp_list_tools.completed` | — | — | MCP tool discovery succeeded. |
| `mcp_list_tools.failed` | — | — | MCP tool discovery failed. |
| `response.mcp_call_arguments.delta` | — | — | MCP call arguments streaming. |
| `response.mcp_call_arguments.done` | — | — | MCP call arguments finalized. |
| `response.mcp_call.in_progress` | — | — | MCP server HTTP call starting. |
| `response.mcp_call.completed` | — | — | MCP tool execution succeeded. |
| `response.mcp_call.failed` | — | — | MCP tool execution failed. |
| `response.done` | — | — | The assistant's response is completed. Sent after all audio and transcript deltas. Ready for the client to add a new conversation item. |
| `error` | — | — | Sent when an error occurs. Contains error code and message. Most errors are recoverable and the session stays open. |

## Notes

- Full schemas and examples are published as a separate document at `https://docs.grok.com/voice-realtime.ws.json` (linked from the official page as `/voice-realtime.ws.json`); it is not reproduced here.
- The message-flow block lists the official numbered steps without the `(client)` / `(server)` annotations and numbering; the client / server origin follows the Client Messages / Server Messages tables above.
- MCP in the `mcp_*` events is the Model Context Protocol as used by xAI's Realtime API; it is unrelated to MCP configuration in Claude Code, OpenAI Codex or OpenCode.
- Base URL `wss://api.x.ai/v1/realtime`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [realtime-client-secrets-create.md](./realtime-client-secrets-create.md)
- [realtime-calls-refer.md](./realtime-calls-refer.md)
- [realtime-calls-hangup.md](./realtime-calls-hangup.md)
