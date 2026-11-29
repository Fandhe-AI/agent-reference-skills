---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/virtual-agent-console
---

# Virtual Agent Assist (console)

Limited access: contact your Google Cloud representative to access private GA features. The Virtual Agent Assist feature follows a conversation and uses a Dialogflow virtual agent to provide workflow support to human agents and detect intents for data analysis. It involves human-human interactions only: the assistant works in the background to detect intents, extract and save numbers and other information, look up customer information, and displays it to the human agent.

## Signature / Usage

### Before you begin

- Using the public conversation dataset: review the conversation data format documentation.
- Using your own data: for FAQ assist or article suggestion create a knowledge base with documents; for smart reply train a smart reply model and manage its allowlist. You can combine any datasets or smart reply models with Virtual Agent Assist.
- Create a conversation profile that includes one or more knowledge bases or models. Leave the **Virtual Agent Assist** field unchecked for now.

### Create a virtual agent and associate it with a profile

1. Open the Dialogflow ES console (https://dialogflow.cloud.google.com) or the Dialogflow CX console (https://dialogflow.cloud.google.com/cx); this tutorial uses a Dialogflow CX agent.
2. Choose the same project you use with your Agent Assist data and click **Create agent**; in the agent's three-dot menu click **Copy name**.
3. In the Agent Assist console open **Conversation profiles**, select the profile, check **Virtual Agent Assist**, paste the agent's name into the **Dialogflow agent** field, select **Inline suggestions** under **Retrieval method**, and click **Save**.
4. Test: on the **conversation profiles** page open the profile's three-dot menu and click **Use simulator**. You can test either voice or text data; this tutorial uses text data (contact your Google representative to use voice data). In the simulator, check the box next to each feature to include in the simulation.

The source has no code. The following conversation profile body is the example from the Pub/Sub notifications page (the source says you can also perform all of these actions by calling the API directly):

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

- Example scenario in the source: a customer typing "I'm traveling to Japan next Monday" gets a detected intent; the agent confirms the auto-filled **destination** and **arrival_date** fields and clicks **Next** for a suggested reply, which can be copied to the **Agent** reply box; later suggestions collect the phone number and return date and ask about an international phone plan (a **confirmation:yes** button appears).
- Be aware that all runtime operations must be carried out by calling the API directly.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pub-sub
- Distance: Dialogflow CX and ES agents are covered by the other `gcp-dialogflow` categories; CX Agent Studio is a different product (`gcp-gemini-enterprise-cx`).
- Deprecated: step 1 links the Dialogflow CX console, which the Dialogflow release notes say "will be deprecated on **October 31, 2025** . After that date all users will be automatically routed to the [Conversational Agents console](https://conversational-agents.cloud.google.com/projects)." Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (retrieved 2026-11-28)
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/virtual-agent-console (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [basics.md](./basics.md)
- [model-training.md](./model-training.md)
- [conversation-data-format.md](./conversation-data-format.md)
