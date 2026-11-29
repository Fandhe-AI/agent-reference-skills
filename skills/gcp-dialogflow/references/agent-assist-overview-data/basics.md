---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/basics
---

# Agent Assist basics

Basic guide to Agent Assist resources: conversations, conversation profiles, participants, virtual agents, conversation stages and the agent desktop. Read it before the other Agent Assist pages.

## Signature / Usage

### Conversation profile (example)

A conversation profile is created with the Agent Assist console or by calling the API directly. The source has no code; the following `ConversationProfile` body is the example from the Pub/Sub notifications page.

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

- A `Conversation` represents an exchange between two or more participants. Every time a participant's utterance is passed to Agent Assist as part of a Conversation resource, a message is created and stored for the conversation.
- Each conversation is created using a conversation profile; its parameters control the suggestions provided to the human agent. A profile can also be configured for use with a virtual agent, which autogenerates a reply to the end user.
- Participants: `END_USER` (participant is an end-user; this is the person the agent is conversing with), `AUTOMATED_AGENT` (participant is an automated agent), `HUMAN_AGENT` (participant is a human agent).
- Virtual agents are Dialogflow agents that you can build and configure for conversations with your end-users; end-users can interact with a virtual agent before being escalated to a human agent. You can use either a Dialogflow ES or a Dialogflow CX agent.
- Conversation stages, in order:
  1. Connection stage: the end-user initiates a chat dialog.
  2. Virtual agent stage: the end-user is connected to a Dialogflow virtual agent, which attempts to resolve all issues and requests. You can set up your system to bypass the virtual agent and handoff stages.
  3. Handoff stage: if the virtual agent cannot resolve all end-user issues, the conversation is handed off to a human agent.
  4. Agent Assist stage: the end-user is connected to one or more human agents. Agent Assist supplies real-time document and response suggestions to the human agent that are relevant to the conversation.
  5. Termination stage: the end-user is disconnected from the text chat.
- To implement Agent Assist for text-based conversations you must integrate the Agent Assist API into your agent desktop.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pub-sub
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/basics (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pub-sub.md](./pub-sub.md)
- [transcription.md](./transcription.md)
- [backend-basics.md](./backend-basics.md)
