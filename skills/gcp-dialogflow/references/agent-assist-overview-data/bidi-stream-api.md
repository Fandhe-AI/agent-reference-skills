---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/bidi-stream-api
---

# BiDiStreamingAnalyzeContent API

The `BiDiStreamingAnalyzeContent` API is the primary API for next-generation audio and multi-modal experiences in both Conversational Agents and Agent Assist. It streams audio data and returns either transcriptions or human agent suggestions. The simplified audio configuration is optimized for human-to-human conversations and has an extended deadline limit of 30 minutes; it supports all Agent Assist features that `StreamingAnalyzeContent` supports.

## Signature / Usage

### Streaming guide

1. Call `BiDiStreamingAnalyzeContent`. In the first request set `config.participant`; optionally set `config.voice_session_config.input_audio_sample_rate_hertz` (overrides `ConversationProfile.stt_config.sample_rate_hertz`) and `config.voice_session_config.input_audio_encoding` (overrides `ConversationProfile.stt_config.audio_encoding`).
2. Prepare the stream and set your audio configuration with the first request.
3. In subsequent requests, send audio bytes through `input.audio`.
4. After the second request with an audio payload you receive `BidiStreamingAnalyzeContentResponses`: intermediate and final transcription results in `BiDiStreamingAnalyzeContentResponse.recognition_result`; human agent suggestions and processed conversation messages in `BiDiStreamingAnalyzeContentResponse.analyze_content_response`.
5. You can half close the stream at any time; the server then sends the remaining recognition results and potential Agent Assist suggestions.
6. Start or restart a stream if it is broken (it stopped when it wasn't supposed to) or when the conversation approaches the request maximum of 30 minutes.
7. For best quality, when you start a stream send audio generated after the last `speech_end_offset` of the `BiDiStreamingAnalyzeContentResponse.recognition_result` with `is_final=true`.

The source's Python client library sample is on [bidi-stream-api-python.md](./bidi-stream-api-python.md).

### Enable for telephony SipRec integration (console)

1. Go to the Agent Assist console and select your project.
2. Click **Conversation Profiles** > the name of a profile.
3. Navigate to **Telephony settings**.
4. Click to enable **Use Bidirectional Streaming API** > **Save**.

### Enable for telephony SipRec integration (API)

Set `ConversationProfile.use_bidi_streaming` when creating or updating a conversation profile.

Adapted (not in the official docs): removed the stray `f` after the `name` line and the trailing comma after the `notificationConfig` object, which made the JSON invalid.

```json
{
"name": "projects/PROJECT_ID/locations/global/conversationProfiles/CONVERSATION_PROFILE_ID",
"displayName": "CONVERSATION_PROFILE_NAME",
"automatedAgentConfig": {
},
"humanAgentAssistantConfig": {
  "notificationConfig": {
    "topic": "projects/PROJECT_ID/topics/FEATURE_SUGGESTION_TOPIC_ID",
    "messageFormat": "JSON"
      }
  },
"useBidiStreaming": true,
"languageCode": "en-US"
}
```

## Notes

- Corrected from the official docs: the example configuration read `"name": "projects/PROJECT_ID/locations/global/conversationProfiles/CONVERSATION_PROFILE_ID",f` and closed `notificationConfig` with `},` directly before the `},` that closes `humanAgentAssistantConfig`; both are invalid JSON.
- Corrected from the official docs: the streaming guide names the fields `BiDiStreamingAnalyzeContentRequest.participant`, `BiDiStreamingAnalyzeContentRequest.voice_session_config.input_audio_sample_rate_hertz` / `.input_audio_encoding` and `BiDiStreamingAnalyzeContentRequest.audio`. The Python sample on the same page (bidi-stream-api-python.md) sends `participant` and `voice_session_config` inside `config` of the first `BidiStreamingAnalyzeContentRequest` and the audio chunks as `"audio"` inside `input` of the later requests, so steps 1 and 3 above use those paths. The RPC is not in the REST Discovery documents, so only the structure shown by the sample is stated here.
- In the local Dialogflow Discovery documents, `ConversationProfile.useBidiStreaming` is present in `v2beta1` and absent from `v2`; the Python sample uses `dialogflow_v2beta1`.
- Stream flow: start a stream by sending an audio configuration, then send audio; the server sends a transcript or suggestions for a human agent; this continues until you half close the stream.
- Quota: the number of concurrent `BidiStreamingAnalyzeContent` requests is limited by the quota `ConcurrentBidiStreamingSessionsPerProjectPerRegion`. For quotas, `BidiStreamingAnalyzeContent` requests to the global and US multi-region Dialogflow endpoints count in the `us-central1` region.
- Quota usage and increase requests: Google Cloud quotas guide https://cloud.google.com/docs/quotas/view-manage#managing_your_quota_console.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/bidi-stream-api (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Dialogflow CX virtual-agent sessions using `Participants.BidiStreamingAnalyzeContent` support connections of up to 30 minutes, increased from 15 minutes (release notes, December 14, 2026).
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 14, 2026; retrieved 2026-12-24)

## Related

- [bidi-stream-api-python.md](./bidi-stream-api-python.md)
- [transcription.md](./transcription.md)
- [extended-streaming.md](./extended-streaming.md)
