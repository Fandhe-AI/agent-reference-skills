---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pgka
---

# Proactive generative knowledge assist

Proactive generative knowledge assist follows an ongoing conversation and proactively provides search query suggestions and answers. It supports search context, multiple suggested queries, and customizable initiating events.

## Signature / Usage

### Step 1: Create a conversation profile (API)

Call `create` on the `ConversationProfile` resource of the `v2` API (`POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/conversationProfiles`; the source links `v2beta1`, which has no `conversationModelConfig`, see Notes) and update `baseline_model_version`. Replace `PROJECT_ID`, `LOCATION` (your location ID; the source's list of replacements calls it `LOCATION_ID`) and `AGENT_ID` (your flow-based or playbook-based data store agent ID). For a `LOCATION` other than `global`, use the `LOCATION-dialogflow.googleapis.com` host (see Step 2). The source recommends creating the profile in the Agent Assist console. This is its example for baseline model 2.0.

Adapted (not in the official docs): added the missing comma after the closing brace of `conversation_model_config` and removed the trailing comma after `"suggestion_trigger_event": "END_OF_UTTERANCE"` so the body is valid JSON.

```json
 {
  "name": "projects/PROJECT_ID/locations/LOCATION/conversationProfiles/PROFILE_ID",
  "human_agent_assistant_config": {
    "human_agent_suggestion_config": {
      "feature_configs": [
        {
          "suggestion_feature": {
            "type": "KNOWLEDGE_ASSIST"
          },
          "query_config": {
            "dialogflow_query_source": {
              "agent": "projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID"
            }
          },
          "conversation_model_config": {
            "baseline_model_version": "2.0"
          },
        "disable_query_search_context": false,
    "enableQuerySuggestionWhenNoAnswer": false,
    "suggestion_trigger_event": "END_OF_UTTERANCE"
        }
      ]
    }
  }
}
```

### Step 2: Handle conversations at runtime

Create a conversation (`POST` to the `conversations` URL in the `curl` command below) with this body:

Adapted (not in the official docs): removed the trailing comma after `conversationProfile` so the body is valid JSON.

```json
{
  "conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID"
}
```

Save the body as `request.json` and run. The examples use the `global` host `dialogflow.googleapis.com`. For any other `LOCATION_ID`, use `LOCATION_ID-dialogflow.googleapis.com` as the host in every request of the conversation and keep the same `locations/LOCATION_ID` in every path ([regionalization.md](../agent-assist-overview-data/regionalization.md)).

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations"
```

Create the user-participant (`END_USER`); the source creates the agent-participant the same way with `"role": "HUMAN_AGENT"`. Send the body with the same `curl` form as the conversation request, to this URL:

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/participants
```

Adapted (not in the official docs): removed the trailing comma after the `role` value so the body is valid JSON.

```json
{
  "role": "END_USER"
}
```

Add and analyze a user message (`analyzeContent`); the source sends it with the same `curl` form, without the `x-goog-user-project` header. Request URL:

Adapted (not in the official docs): added `locations/LOCATION_ID/` after `projects/PROJECT_ID/` so the request addresses the conversation created under `locations/LOCATION_ID`.

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/participants/PARTICIPANT_ID:analyzeContent
```

```json
{
  "textInput": {
    "text": "When can I get my return refund?",
    "languageCode": "en-US"
  }
}
```

Complete the conversation when it ends (the source's `curl` sends an empty body, `-d ""`):

Adapted (not in the official docs): added `locations/LOCATION_ID/` after `projects/PROJECT_ID/` so the request addresses the conversation created under `locations/LOCATION_ID`.

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID:complete
```

### Send feedback (proactively suggest Q&A)

Adapted (not in the official docs): added the missing commas after `"displayed": true`, `"clicked": true`, `"correctnessLevel": "FULLY_CORRECT"` and `"answerCopied": true`, and removed the trailing comma after `"url_3"`, so the body is valid JSON.

```json
{
 "name": "projects/PROJECT_ID/locations/LOCATION_ID/answerRecords/ANSWER_RECORD_ID",
 "answerFeedback": {
   "displayed": true,
   "clicked": true,
   "correctnessLevel": "FULLY_CORRECT",
   "agentAssistantDetailFeedback": {
     "knowledgeAssistFeedback": {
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

- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pgka (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: in the profile body the closing brace of `conversation_model_config` was followed directly by the line `"disable_query_search_context": false,` (no comma), and the feature config ended with `"suggestion_trigger_event": "END_OF_UTTERANCE",` (trailing comma).
- Corrected from the official docs: the create-conversation body had `"conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",` (trailing comma).
- Corrected from the official docs: the user-participant body had `"role": "END_USER",` (trailing comma).
- Corrected from the official docs: the proactive feedback body had `"displayed": true`, `"clicked": true`, `"correctnessLevel": "FULLY_CORRECT"` and `"answerCopied": true` without commas, and `"url_3",` with a trailing comma.
- Corrected from the official docs: the source says "call the create method on the [ConversationProfile](https://docs.cloud.google.com/dialogflow/es/docs/reference/rest/v2beta1/projects.conversationProfiles) resource" (v2beta1). In the `dialogflow` Discovery documents (`dialogflow.v2.json`, `dialogflow.v2beta1.json`), `disableQuerySearchContext`, `enableQuerySuggestionWhenNoAnswer` and `suggestionTriggerEvent` are fields of `HumanAgentAssistantConfigSuggestionFeatureConfig` (`featureConfigs[]`) in both versions, but `conversationModelConfig` is a field of it only in v2 (`GoogleCloudDialogflowV2HumanAgentAssistantConfigSuggestionFeatureConfig`), so Step 1 sends the body to `dialogflow.projects.locations.conversationProfiles.create` of v2 (`v2/projects/{projectsId}/locations/{locationsId}/conversationProfiles`). The body itself is unchanged apart from the JSON syntax fixes.
- `suggestion_trigger_event` values: by default a `CUSTOMER_MESSAGE` (message received from the end user) initiates suggestions; `AGENT_MESSAGE`: a message is sent by the human agent; `END_OF_UTTERANCE`: Proactive generative knowledge assist detects the end of a user utterance.
- `disable_query_search_context`: when `true`, search context is generated but not added to the search query sent to the knowledge base. Search context extracts key-value pairs from the conversation to improve answers. Multiple suggested queries: the primary query is used for automatic knowledge search, additional queries are returned for the agent to use if needed.
- Console options (the source recommends creating the profile in the Agent Assist console): enable the **Generative knowledge assist** suggestion type and link it to the flow-based or playbook-based data store agent; optional **Show all suggested queries for conversation** shows all queries even when no answer is found in your knowledge documents (intended for testing which queries can be pulled from the conversation); optional **Load proactive answers asynchronously** only gets query suggestions, and you submit a suggested query manually to the `SearchKnowledge` API (submitted automatically in the Agent Assist console simulator and UI modules).
- Corrected from the official docs: the source creates the conversation and participants under `https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/...` but sends `analyzeContent` to `https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/conversations/CONVERSATION_ID/participants/PARTICIPANT_ID:analyzeContent` and `complete` to `https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/conversations/CONVERSATION_ID:complete`, without the location. The v2 Discovery document has `dialogflow.projects.locations.conversations.participants.analyzeContent` and `dialogflow.projects.locations.conversations.complete` (`v2/projects/{projectsId}/locations/{locationsId}/conversations/...`), so both URLs above keep `locations/LOCATION_ID`. The host rule for regions other than `global` is from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/regionalization (retrieved 2026-11-28).
- The source's `analyzeContent` response (`humanAgentSuggestionResults[].suggestKnowledgeAssistResponse.knowledgeAssistAnswer` with `suggestedQuery.queryText`, `suggestedQueryAnswer.answerText`, `generativeSource.snippets` and `answerRecord`) is not reproduced; it also has trailing commas.
- Step 3 (Pub/Sub suggestion notifications): set `notificationConfig` when creating a conversation profile to receive suggestion notifications through Pub/Sub. When integrating through `AnalyzeContent`, enable `disable_high_latency_features_sync_delivery` in `ConversationProfile` so `AnalyzeContent` responds without waiting for Proactive generative knowledge assist suggestions and delivers them through Pub/Sub; you can also enable it from the Agent Assist console.
- Generated queries and answers are automatically populated to Customer Experience Insights (setup: https://docs.cloud.google.com/contact-center/insights/docs/enable-dialogflow-runtime-integration); that product is covered by `gcp-gemini-enterprise-cx`. Pub/Sub itself is `gcp-messaging-workflows`.
- End user metadata ingested with `IngestContextReferences` applies to both Generative knowledge assist and Proactive generative knowledge assist (see generative-knowledge-assist.md).
- The source also shows the agent-participant and agent-message calls, the answer-agent-questions feedback body (`knowledgeSearchFeedback`), PowerShell and Python samples. Not copied: `create_conversation` and `complete_conversation` use a `dialogflow` name that is not imported in the shown block, and `create_participant` uses an undefined `ROLES`.
- Completed conversations are purged from the database after 30 days (per the source's Python docstring).
- Test in the Agent Assist simulator: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/simulator

## Related

- [generative-knowledge-assist.md](./generative-knowledge-assist.md)
- [summarization-with-custom-sections.md](./summarization-with-custom-sections.md)
