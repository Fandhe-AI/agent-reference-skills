---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pubsub-intermediate-transcription
---

# Intermediate transcription with Pub/Sub

An intermediate transcript is an interim result of speech recognition from the Cloud Speech-to-Text API; it can change upon further analysis of the audio. Configure intermediate transcription delivery with a Cloud Pub/Sub topic, or use gRPC for voice transcription delivery. Delivery of the final result is configured with `ConversationProfile.newMessageEventNotificationConfig` or with gRPC responses.

## Signature / Usage

### Create or update your conversation profile (REST)

Configure a Pub/Sub topic for receiving intermediate transcriptions with `ConversationProfile.newRecognitionResultNotificationConfig`. In the console: **Conversation profiles** > a profile or **+ Create** > **Pub/Sub notifications** > **Transcription intermediate result notifications**, enter the topic and message format, **Save**.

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
  "topic": "projects/PROJECT_ID/topics/NEW_MESSAGE_TOPIC_ID",
  "messageFormat": "JSON"
},
"newRecognitionResultNotificationConfig": {
  "topic": "projects/PROJECT_ID/topics/INTERMEDIATE_TRANSCRIPT_TOPIC_ID",
  "messageFormat": "JSON"
},
"languageCode": "en-US"
}
```

## Notes

- Agent Assist does not redact intermediate transcripts. You can configure the redaction of final transcripts with `use_redacted_data` at `newMessageEventNotificationConfig` (https://docs.cloud.google.com/dialogflow/es/docs/reference/rest/v2beta1/projects.conversationProfiles#notificationconfig).
- Optional message ordering: Conversation ID is the ordering key for published transcript messages. To receive the messages in order, set the message ordering property on the subscription you receive messages from.
- Dialogflow appends conversation IDs, message IDs, participant IDs, and participant roles to the Pub/Sub messages as attributes, with the attribute keys `participant_id`, `message_id`, `conversation_id` and `participant_role`. Access them with `PubsubMessage.attributes`, or fetch them together with the message data by subscribing with custom attributes. Example set of attributes: `{"conversation_id": "c_id", "participant_id": "p_id"}`.
- Optional subscription configurations: handle message failures with a subscription retry policy; replay previously-acked messages or purge messages; forward undelivered messages to a topic for unprocessed messages.
- The source labels the JSON example with a `bash` code tag; it is a JSON body.
- Distance: Pub/Sub subscriptions, ordering and replay are covered by `gcp-messaging-workflows`.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pubsub-intermediate-transcription (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pub-sub.md](./pub-sub.md)
- [transcription.md](./transcription.md)
- [data-redaction-retention.md](./data-redaction-retention.md)
