---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/languages
---

# Agent Assist supported languages

Agent Assist supports the following languages for Smart reply, Transcription, Summarization with custom sections, Generative knowledge assist, FAQ Assist, Sentiment analysis, Article suggestion, Build your own generative AI assist, Companion agent and AI coach; the table also has a Live chat translation column.

## Signature / Usage

The source has no code. The following conversation profile body from the Pub/Sub notifications page carries a `languageCode` value (`en-US`); the table lists the BCP-47 codes per feature.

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
  "notificationConfig": {
    "topic": "projects/PROJECT_ID/topics/CONVERSARION_LIFECYCLE_TOPIC_ID",
    "messageFormat": "JSON"
  },
  "newMessageEventNotificationConfig": {
    "topic": "projects/PROJECT_ID/topics/LIVE_TRANSCRIPT_TOPIC_ID",
    "messageFormat": "JSON"
  },
  "newRecognitionResultNotificationConfig": {
    "topic": "projects/PROJECT_ID/topics/NEW_RECOGNITION_RESULT_TOPIC_ID",
    "messageFormat": "JSON"
  },
  "languageCode": "en-US"
}
```

## Options / Props

| Language name | BCP-47 | Smart reply | Transcription | Summarization with custom sections | (Proactive) Generative knowledge assist | FAQ assist | Sentiment analysis | Article suggestion | Build your own assist | AI coach | Companion agent | Live chat translation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arabic | ar |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Bengali | bn |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Bulgarian | bg |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Chinese (Simplified) | zh-cn |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Chinese (Traditional) | zh-tw |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Croatian | hr |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Czech | cs |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Danish | da |   | Yes | Yes | Yes | Yes | Yes |   | Yes | Yes | Yes | Yes |
| Dutch | nl |   | Yes | Yes | Yes | Yes | Yes |   | Yes | Yes | Yes | Yes |
| English (Australia) | en-AU |   | Yes |   |   |   |   |   | Yes | Yes | Yes | Yes |
| English (Great Britain) | en-GB |   | Yes |   |   |   |   |   | Yes | Yes | Yes | Yes |
| English (United States) | en-US | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Estonian | et |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Finnish | fi |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| French (Canada) | fr-CA |   | Yes |   |   |   |   |   | Yes | Yes | Yes | Yes |
| French (France) | fr-FR | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| German | de | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Greek | el |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Hebrew | iw |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Hindi | hi |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hungarian | hu |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Indonesian | id |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Italian | it | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Japanese | ja |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Korean | ko |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Latvian | lv |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Lithuanian | lt |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Norwegian | no |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Polish | pl |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Portuguese (Brazil) | pt-BR |   | Yes |   | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Portuguese (Portugal) | pt-PT |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Romanian | ro |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Russian | ru |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Serbian | sr |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Slovak | sk |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Slovenian | sl |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Spanish (Spain) | es-ES | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Spanish (United States) | es-US |   | Yes |   |   |   |   |   | Yes | Yes | Yes | Yes |
| Swahili | sw |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Swedish | sv |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Thai | th |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Turkish | tr |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Ukrainian | uk |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |
| Vietnamese | vi |   |   | Yes | Yes |   |   |   | Yes | Yes | Yes | Yes |

## Notes

- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pub-sub
- Distance: Speech-to-Text and its languages are covered by `gcp-ai-apis`.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/languages (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [transcription.md](./transcription.md)
- [transcription-with-chirp3.md](./transcription-with-chirp3.md)
- [regionalization.md](./regionalization.md)
