---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/transcription-with-chirp3
---

# Voice transcription with Chirp 3

Chirp 3, the latest generation of Google's multilingual ASR-specific generative models offered by Speech-to-Text API v2, is available for Agent Assist voice transcription.

## Signature / Usage

### Console

When you create or update a conversation profile in the Agent Assist console:

1. Click **Conversation profiles**.
2. Click the name of your profile.
3. Navigate to the **Speech to Text Config** section.
4. Choose **Chirp 3** for the model.
5. (Optional) Select **Use Long Form Model for AA Telephony SipRec Integration** if the audio is transmitted through Telephony Integration.
6. (Optional) Configure **Language Code** and up to one **Alternative Language Codes** for language-restricted transcription.
7. (Optional) Configure **auto** as the language code for language-agnostic transcription.
8. (Optional) Configure **Phrases for speech adaptation** to improve accuracy with model adaptation.

### REST API

Enable STT V2 with the `ConversationProfile.sttConfig.useSttV2` field, as shown in the following example configuration.

Adapted (not in the official docs): removed the stray `f` after the `name` line and the trailing comma after `"useSttV2": true`, which made the JSON invalid.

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
  },
  "humanAgentSuggestionConfig": {
    "featureConfigs": [{
      "enableEventBasedSuggestion": true,
      "suggestionFeature": {
        "type": "ARTICLE_SUGGESTION"
      },
      "conversationModelConfig": {
      }
    }]
  },
  "messageAnalysisConfig": {
  }
},
"sttConfig": {
  "model": "chirp_3",
  "useSttV2": true
},
"languageCode": "en-US"
}
```

## Notes

- Corrected from the official docs: the source REST example reads `"name": "projects/PROJECT_ID/locations/global/conversationProfiles/CONVERSATION_PROFILE_ID",f` and `"useSttV2": true,` followed by `},`; both are invalid JSON and were corrected.
- `sttConfig.useSttV2` is not in the `SpeechToTextConfig` schema of the local Dialogflow `v2` or `v2beta1` Discovery documents (`sttConfig` and `model` are); the field is kept as the source writes it.
- Quota: transcription requests that use Chirp 3 consume the `SttV2StreamingRequestsPerMinutePerResourceTypePerRegion` quota on `dialogflow.googleapis.com` with `resource_type=chirp_3`. Default limits, multi-region quota buckets, quota estimation and fallback behavior are on the Agent Assist quotas page: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/quotas#transcription-with-chirp-models.
- Regional and language support: Chirp 3 is available for all Speech-to-Text languages with different launch readiness, and in all Agent Assist regions except `northamerica-northeast1`, `northamerica-northeast2`, and `asia-south1`.
- Audio streaming: to maximize Chirp 3 performance, send audio in near real time (X seconds of audio streamed in roughly X seconds), broken into small chunks with a frame size of 100 ms. See https://docs.cloud.google.com/speech-to-text/v2/docs/best-practices.
- Speech adaptation: use Chirp 3 speech adaptation only with inline phrases configured in the conversation profile. For `chirp_3` phrase limits and adaptation guidelines see https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3#improve_accuracy_with_model_adaptation.
- Avoid enabling extended streaming with Chirp 3: extended streaming requires a model that supports the single utterance configuration.
- To view quota usage or request an increase, see the Google Cloud quotas guide https://docs.cloud.google.com/docs/quotas/view-manage#managing_your_quota_console.
- Distance: Chirp 3 and Speech-to-Text v2 themselves are covered by `gcp-ai-apis`.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/transcription-with-chirp3 (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [transcription.md](./transcription.md)
- [extended-streaming.md](./extended-streaming.md)
- [regionalization.md](./regionalization.md)
