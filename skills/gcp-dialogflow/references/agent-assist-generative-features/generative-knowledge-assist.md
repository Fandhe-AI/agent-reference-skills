---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/generative-knowledge-assist
---

# Generative knowledge assist

Generative knowledge assist answers a human agent's questions from documents you provide. You specify a domain name or upload documents for a flow-based data store agent or a playbook-based data store agent. It synthesizes that information with the ongoing conversation and available customer metadata.

## Signature / Usage

### Create a conversation profile (API)

Create a `ConversationProfile` (v2beta1) with a `HumanAgentAssistantConfig`. Replace `PROJECT_ID`, `LOCATION_ID` and `AGENT_ID` (your flow-based or playbook-based data store agent ID). Creating a profile in the Agent Assist console enables Generative knowledge assist automatically.

Adapted (not in the official docs): removed the trailing comma after `"enableConversationAugmentedQuery": false` so the body is valid JSON.

```json
{
  "displayName": "my-conversation-profile-display-name",
  "humanAgentAssistantConfig": {
    "humanAgentSuggestionConfig": {
      "featureConfigs": [
        {
          "suggestionFeature": {
            "type": "KNOWLEDGE_SEARCH"
          },
          "queryConfig": {
            "dialogflowQuerySource": {
              "humanAgentSideConfig": {
                "agent": "projects/PROJECT_ID/locations/LOCATION_ID/agents/AGENT_ID"
              }
            }
          },
          "disableAgentQueryLogging": false,
          "enableConversationAugmentedQuery": false
        }
      ]
    }
  }
}
```

### Search knowledge (`SearchKnowledge`)

Optionally call `SearchKnowledge` to get answers from the data store agent. `conversation` and `latest_message` are required if you enable `enable_conversation_augmented_query`.

Adapted (not in the official docs): added the missing commas, closed the unterminated `sessionId` and `latestMessage` strings, quoted `AGENT_QUERY`, and made `filterSpecs` an array as in the v2beta1 Discovery document.

```json
{
  "parent": "projects/PROJECT_ID/locations/LOCATION_ID",
  "query": {
    "text": "What is the return policy?"
  },
  "conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",
  "sessionId": "SESSION_ID",
  "conversation": "projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID",
  "latestMessage": "projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/messages/MESSAGE_ID",
  "querySource": "AGENT_QUERY",
  "exactSearch": false,
  "searchConfig": {
    "filterSpecs": [{
      "filter": "category: ANY(\"persona_B\")"
    }]
  },
  "endUserMetadata": {
    "deviceOwned": "Google Pixel 7"
  }
}
```

### Attach or ingest end user metadata

Attach end user metadata in the `endUserMetadata` field of `SearchKnowledge` (shown in the request above), or ingest it into a conversation with `IngestContextReferences` (Example 2 in the source):

```json
{
  "conversation": "projects/PROJECT_ID/locations/global/conversations/CONVERSATION_ID",
  "contextReferences": {
   "gka_end_user_metadata": {
      "contextContents": [{
"content": "{\"Name\":\"Jack\",\"Age\":33,\"city\":\"Tokyo\"}",
        "contentFormat": "JSON"
      }],
      "updateMode": "OVERWRITE",
      "languageCode": "en-US"
    }
  }
}
```

### Send feedback (answer agent questions)

Adapted (not in the official docs): added the missing commas after `"displayed": true`, `"clicked": true`, `"correctnessLevel": "FULLY_CORRECT"` and `"answerCopied": true`, and removed the trailing comma after `"url_3"`, so the body is valid JSON.

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/answerRecords/ANSWER_RECORD_ID",
  "answerFeedback": {
    "displayed": true,
    "clicked": true,
    "correctnessLevel": "FULLY_CORRECT",
    "agentAssistantDetailFeedback": {
      "knowledgeSearchFeedback": {
        "answerCopied": true,
        "clickedUris": [
          "url_1",
          "url_2",
          "url_3"
        ]
      }
    }
  }
}
```

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/generative-knowledge-assist (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the profile body had `"enableConversationAugmentedQuery": false,` followed by `}` (trailing comma).
- Corrected from the official docs: the `SearchKnowledge` body had no commas after its members (for example `"parent": "projects/PROJECT_ID/locations/LOCATION_ID"`), the unterminated strings `"sessionId": "SESSION_ID` and `"latestMessage": "projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/messages/MESSAGE_ID`, the unquoted `"querySource": AGENT_QUERY`, and `"filterSpecs": {` as an object around `"filter": "category: ANY(\"persona_B\")"`; the v2beta1 Discovery document types `SearchConfig.filterSpecs` as an array.
- Corrected from the official docs: the feedback body had `"displayed": true`, `"clicked": true`, `"correctnessLevel": "FULLY_CORRECT"` and `"answerCopied": true` without commas and `"url_3",` with a trailing comma.
- Set the same language code in the conversation profile and the data store agent. Supported languages: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/languages
- Unless you're the project owner, creating a data store agent needs Dialogflow API Admin (`roles/dialogflow.admin`) and Discovery Engine Admin (`roles/discoveryengine.admin`). Both are administrative roles: the IAM role reference describes `roles/dialogflow.admin` as full access to Dialogflow-specific resources and `roles/discoveryengine.admin` as full access to all discoveryengine resources.
- Create the data store agent by activating the AI Applications API in the Vertex AI console, then follow https://docs.cloud.google.com/dialogflow/vertex/docs/concept/data-store-agent#create-agent (flow-based) or https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool#data-store (playbook-based, plus a data store tool). Data stores themselves are covered by `gcp-agent-search`.
- Console options on the conversation profile: you must enable the generative knowledge assist suggestion type and link it to the data store agent; optional **Disable agent search query logging** (`disableAgentQueryLogging` in the API body) indicates whether Google may collect and store redacted search queries for potential quality improvement; **Enable conversation augmented query** (`enableConversationAugmentedQuery`) indicates whether to take the conversation context between the human agent and the user into consideration when generating the answer.
- Optional `SearchKnowledge` fields: `querySource` (whether an agent typed the query or Generative knowledge assist automatically suggested it), `exactSearch` (search the exact input query without query rewrite), `endUserMetadata` (additional information about the end user that improves the generated answer), `searchConfig` (additional control to boost and filter knowledge documents). The search history of the same session can affect the result; you can use the conversation ID as the session ID.
- The `IngestContextReferences` body (Example 2) has a top-level `"conversation"` field. In the Discovery document for `dialogflow` v2beta1, `conversation` is the path parameter of `projects.locations.conversations.ingestContextReferences` and the request body schema lists only `contextReferences`. The body is kept as the source writes it.
- The source's Example 1 (a `SearchKnowledge` body whose `endUserMetadata` has the keys `Name`, `Age` and `City`) is not reproduced.
- Knowledge document metadata: if you configure metadata for a knowledge document, both Generative knowledge assist and Proactive generative knowledge assist return it with the response, and the Agent Assist simulator and UI modules display certain keys: `gka_source_label` is displayed in the suggestion card directly; `gka_source_tooltip`, when the value is `struct` type, is shown in a tooltip when holding the cursor over the source link. In the source's example metadata, `gka_source_label` is `External Doc` and `gka_source_tooltip` holds `doc_visibility` `public doc`, so the suggestion card lists the source as `External Doc` and the tooltip adds `doc_visibility: public doc`.
- Use the Agent Assist simulator to test; the source example answers "What is the refund processing time?" with a generated answer and the document title "Returns & refunds".
- The `ConversationProfile` and `SearchKnowledge` links in the source point to the v2beta1 REST reference.
- The source also shows a console screenshots flow and a Send feedback link: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/feedback#generative_knowledge_assist

## Related

- [pgka.md](./pgka.md)
- [smart-reply.md](./smart-reply.md)
- [summarization-with-custom-sections.md](./summarization-with-custom-sections.md)
