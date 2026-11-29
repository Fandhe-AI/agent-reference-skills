---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pub-sub
---

# Agent Assist Pub/Sub notifications

Enabling Cloud Pub/Sub notifications lets you receive a notification each time an Agent Assist event completes. You can configure notifications for all events or only specified events, including Agent Assist suggestions, conversation lifecycle information, and live transcripts, in your conversation profile.

## Signature / Usage

### Enable Pub/Sub notifications with the API

The following `ConversationProfile` body enables all Cloud Pub/Sub notifications that match a designated `TOPIC_ID`. Prerequisites: enable the Dialogflow API and create a Cloud Pub/Sub topic.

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

### Configuration of the Pub/Sub message

| Notification | Trigger | Configuration in `ConversationProfile` |
|---|---|---|
| suggestion_event | When Agent Assist generates a suggestion | `ConversationProfile.humanAgentAssistantConfig.notificationConfig`; set `SuggestionFeatureConfig.enableEventBasedSuggestion` to true for selected features. Supported features: ARTICLE_SUGGESTION, FAQ AND DIALOGFLOW_ASSIST |
| life_cycle_event | When conversation open or close | `ConversationProfile.notificationConfig` |
| new_message_event | When a new message/utterance transcript appears | `ConversationProfile.newMessageEventNotificationConfig` |
| new_recognition_result_event | When an intermediate transcript is available | `ConversationProfile.newRecognitionResultNotificationConfig` |

### Content of the Pub/Sub message

| Notification | Message Data | Message Data Example |
|---|---|---|
| suggestion_event | `HumanAgentAssistantEvent` | `{ "conversation": "projects/PROJECT_ID/locations/LOCATION/conversations/CONVERSATION_ID", "participant": "projects/PROJECT_ID/locations/LOCATION/conversations/CONVERSATION_ID/participants/PARTICIPANT_ID", "suggestionResults": [SuggestionResult] }` |
| life_cycle_event | `ConversationEvent` | `{ "conversation": "projects/PROJECT_ID/locations/LOCATION/conversations/CONVERSATION_ID", "type": "CONVERSATION_STARTED" }` |
| new_message_event | `ConversationEvent` | `{ "conversation": "projects/PROJECT_ID/locations/LOCATION/conversations/CONVERSATION_ID", "type": "NEW_MESSAGE", "newMessagePayload": Message }` |
| new_recognition_result_event | `ConversationEvent` | `{ "conversation": "projects/PROJECT_ID/locations/LOCATION/conversations/CONVERSATION_ID", "type": "NEW_RECOGNITION_RESULT", "newRecognitionResultPayload": StreamingRecognitionResult }` |

## Notes

- You can configure each type of notification separately, using the topics you've created, either in the Agent Assist console (when creating a new conversation profile, select which notification types to receive) or by calling the API directly. Reference: https://docs.cloud.google.com/dialogflow/es/docs/reference/rest/v2/projects.conversationProfiles.
- If you create a conversation with the Agent Assist simulator, notifications for live transcripts and suggestions are published to Google internal Pub/Sub topics instead of the ones you configured in your conversation profiles.
- The source's example uses the topic placeholder spelling `CONVERSARION_LIFECYCLE_TOPIC_ID`; it is a placeholder for your own topic ID.
- Distance: Pub/Sub topics, subscriptions and ordering are covered by `gcp-messaging-workflows`.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pub-sub (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pubsub-intermediate-transcription.md](./pubsub-intermediate-transcription.md)
- [backend-basics.md](./backend-basics.md)
- [transcription.md](./transcription.md)
