---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sentiment-analysis
---

# Agent Assist Sentiment Analysis

Sentiment analysis analyzes messages in a conversation between a human agent and an end user to determine the end user's emotional intent. It analyzes individual messages with the conversation context and can even analyze an audio stream to provide precise end user sentiment scores. Results are returned as `score` and `magnitude` values.

## Signature / Usage

Enable sentiment analysis during conversation profile creation or editing (including in the Agent Assist console). If you edit an existing conversation profile, you only see the effects in conversations after the profile updates.

1. Set `enableSentimentAnalysisV3` to `true` in `MessageAnalysisConfig` of the conversation profile.
2. Send a `createConversation` request using a `ConversationProfile` with this feature enabled.
3. View sentiment results in `AnalyzeContentResponse.message.sentimentAnalysis`.
4. If you enabled Pub/Sub integration in Agent Assist, you can also view sentiment results in the `NewMessagePayload`.

Where these settings live in a conversation profile: the Agent Assist Pub/Sub page's example profile has the `humanAgentAssistantConfig.messageAnalysisConfig` object (empty there; step 1 sets `enableSentimentAnalysisV3` inside it) and the `newMessageEventNotificationConfig` topic that carries new-message notifications:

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

## Notes

- Interpreting results: the `score` ranges between -1.0 (negative) and 1.0 (positive) and corresponds to the overall emotional leaning of the text or audio; the `magnitude` indicates the overall strength of emotion (both positive and negative) within the given text or audio and ranges between `0.0` and `1.0`.
- Example 1 in the source: *I'm not happy.* returns `score` -0.9 and `magnitude` 0.9, a very strong negative emotional leaning with low-to-moderate strength of emotion.
- Example 2: *Google Cloud is the cloud service from Google.* returns 0 for both `score` and `magnitude` (no emotion or strength of feelings).
- Example 3: a two-sentence text (*I'm extremely angry and disappointed for the result. On the other hand, I'm happy to see our team was working very hard and show professional attitude.*) returns document-level metrics plus per-sentence metrics. The document `score` is 0 and `magnitude` 1.0: the relatively high `magnitude` means mixed, not truly neutral, sentiment (one sentence strongly positive at 0.8, the other strongly negative at -0.8). Text with a truly neutral sentiment has a `magnitude` equal to or close to 0.
- Legacy model: enabled with `enableSentimentAnalysis` set to `true` in `MessageAnalysisConfig`; analyzes sentiment for both human agents and end users; uses only the conversation transcript from audio files; `Magnitude` scores range from 0.0 to +inf.
- Agent Assist manages `AnalyzeSentiment` quotas on a per-version basis. A quota increase for one version doesn't transfer to another version; if you switch versions, you must request a new quota increase.
- The Discovery documents for `dialogflow` `v2` and `v2beta1` list `enableSentimentAnalysis`, `enableSentimentAnalysisV3` and `enableEntityExtraction` on `HumanAgentAssistantConfig.MessageAnalysisConfig`.
- For how to interpret `score` and `magnitude`, the source points to the Natural Language sentiment analysis documentation. The Natural Language API itself is covered by `gcp-ai-apis`; Pub/Sub by `gcp-messaging-workflows`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pub-sub. It is that page's profile for all Pub/Sub notifications (with an `ARTICLE_SUGGESTION` feature config) and does not itself enable sentiment analysis.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sentiment-analysis (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tools.md](./tools.md)
- [ui-modules-events-documentation.md](./ui-modules-events-documentation.md)
