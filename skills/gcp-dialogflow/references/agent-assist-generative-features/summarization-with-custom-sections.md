---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/summarization-with-custom-sections
---

# Summarization with custom sections

Summarization with custom sections uses an LLM to summarize customer service conversations. The model takes the conversation and custom sections (parts of text prompts that define the task) and generates the summary. You choose predefined sections and write your own task definitions as custom sections. Available regions: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/regionalization

## Signature / Usage

### Create a summarization generator (REST)

Call `CreateGenerator` on the Generator resource. Put the generator name in `description`, the output language in `output_language_code`, use the trigger event `MANUAL_CALL`, and select predefined sections plus custom sections (with optional few-shot examples) in `SummarizationContext`. The examples use the `global` host `dialogflow.googleapis.com`. For any other `LOCATION_ID`, use `LOCATION_ID-dialogflow.googleapis.com` as the host in every request on this page and keep the same `locations/LOCATION_ID` in every path ([regionalization.md](../agent-assist-overview-data/regionalization.md)). Request URL:

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/generators
```

Adapted (not in the official docs): removed the top-level `"parent"` field, because the request body of `projects.locations.generators.create` is a `Generator` resource, which has no `parent` field; the parent is in the URL.

```json
{
  "description": "test",
  "triggerEvent": "MANUAL_CALL",
  "summarizationContext": {
    "summarizationSections": [{
      "type": "SITUATION"
    }, {
      "type": "ENTITIES"
    }, {
      "key": "custom_section",
      "definition": "Describe what the customer needs help with or has questions about. If there is an order number mentioned in the conversation, INCLUDE the order number.",
      "type": "CUSTOMER_DEFINED"
    }],
    "version": "2.1",
    "outputLanguageCode": "en-US"
  }
}
```

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/generators"
```

### Configure a conversation profile (REST)

Call `create` on the conversation profile resource with a name, language code and the generator in `human_agent_suggestion_config`. Request URL:

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles
```

Adapted (not in the official docs): `generators` is a repeated field (array of strings) in the Discovery document, so the generator name is wrapped in an array.

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",
  "displayName": "conversation-profile-with-generator",
  "humanAgentAssistantConfig": {
    "humanAgentSuggestionConfig": {
      "generators": ["projects/PROJECT_ID/locations/LOCATION_ID/generators/GENERATOR_ID"]
    }
  },
  "languageCode": "en-US"
}
```

### Runtime: create a conversation

Request URL:

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations
```

Adapted (not in the official docs): removed the trailing comma after `conversationProfile` so the body is valid JSON.

```json
{
  "conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID"
}
```

Create a user-participant (`role` `END_USER`) and an agent-participant (`HUMAN_AGENT` or `AUTOMATED_AGENT`) with `create` on the `Participant` resource, then analyze messages with `analyzeContent` during the conversation, or ingest history afterwards.

### Generate a summary without a conversation (`generateStatelessSuggestion`)

Provide the `ConversationContext`, generator name and trigger event `MANUAL_CALL`; send the body with the same `curl` form as the generator request. Request URL:

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/statelessSuggestion:generate
```

Adapted (not in the official docs): added the missing colon after `"conversationContext"` so the body is valid JSON.

```json
{
  "parent": "projects/PROJECT_ID/locations/LOCATION_ID",
  "generatorName": "projects/PROJECT_ID/locations/LOCATION_ID/generators/GENERATOR_ID",
  "conversationContext": {
    "messageEntries": [{
      "role": "HUMAN_AGENT",
      "text": "Hi, this is ABC messaging, how can I help you today?",
      "languageCode": "en-US"
    }, {
      "role": "END_USER",
      "text": "I want to return my order, it is broken",
      "languageCode": "en-US"
    }]
  },
  "triggerEvents": [
    "MANUAL_CALL"
  ]
}
```

### Complete the conversation

Skip this step with `generateStatelessSuggestion` (no conversation is created). Otherwise send an empty body (`-d ""` in the source's `curl`) to:

Adapted (not in the official docs): added `locations/LOCATION_ID/` after `projects/PROJECT_ID/` so the request addresses the conversation created under `locations/LOCATION_ID`.

```text
POST https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID:complete
```

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/summarization-with-custom-sections (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the conversation profile body had `"generators": "projects/PROJECT_ID/locations/LOCATION_ID/generators/GENERATOR_ID"` (a string); the v2 Discovery document types `HumanAgentAssistantConfig.SuggestionConfig.generators` as an array of strings.
- Corrected from the official docs: the create-conversation body had `"conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",` (trailing comma).
- Corrected from the official docs: the stateless body had `"conversationContext" {` without a colon.
- Corrected from the official docs: the generator body starts with `"parent": "projects/PROJECT_ID/locations/LOCATION_ID",`. In the `dialogflow` v2 Discovery document the request body of `projects.locations.generators.create` is `GoogleCloudDialogflowV2Generator`, which has no `parent` property (`parent` is the path parameter), so the field is removed above.
- The stateless body also has a top-level `"parent"` field. Its request body is `GenerateStatelessSuggestionRequest` (the whole request message), where `parent` is the path parameter of `projects.locations.statelessSuggestion.generate` and is not listed in the Discovery schema; that body is kept as the source writes it.
- Corrected from the official docs: the source creates the generator, profile and conversation under `https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/...` but completes the conversation at `https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/conversations/CONVERSATION_ID:complete`, without the location. The v2 Discovery document has `dialogflow.projects.locations.conversations.complete` (`v2/projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}:complete`), so the URL above keeps `locations/LOCATION_ID`. The host rule for regions other than `global` is from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/regionalization (retrieved 2026-11-28).
- Predefined sections (six): **Situation**: what the customer needs help with or has questions about (an option to customize a concise summary is provided and recommended). **Action**: what the agent does to help the customer (concise-summary option provided and recommended). **Resolution**: `Y` (all customer issues and queries resolved), `P` (only some of multiple issues and queries resolved), `N` (none resolved), `N/A` (no specific issues or queries raised). **Customer satisfaction**: derived from the conversation text transcript only, based on customer statements by the end of the conversation: `D` (the customer explicitly expresses dissatisfaction, frustration, or negative feedback) or `N` (neutral or satisfied, or no explicit dissatisfaction; default). **Reason for cancellation**: the reason if the customer requests a cancellation, `N/A` otherwise. **Entities**: key-value pairs of important entities extracted from the conversation.
- Analyze messages during a conversation with `analyzeContent` on the `Participant` resource (conversation ID plus agent- or user-participant ID); don't make duplicate `analyzeContent` calls if it was called for other Dialogflow features. After a conversation, use the `batchCreate` method on the `messages` resource to ingest historical messages.
- Get a summary at any time for the latest message from either participant: `suggestConversationSummary` on `conversations.suggestions` (linked to the v2beta1 reference) with the conversation ID and the latest message ID, or `generateStatelessSuggestion` with the `ConversationContext`, generator name and trigger event `MANUAL_CALL`.
- The source's stateless response has `generatorSuggestion.summarySuggestion.summarySections` entries such as `situation` (`customer wants to return an order.`) and `resolution` (`N`); it is not reproduced.
- Console: Summarization page, select Generator, enter name, version, output language, predefined sections and custom sections (optionally with few-shot examples), then Save. Test in the Test generator section by entering utterances or uploading a JSON transcript. Create a conversation profile with the "Conversation summarization (generator)" suggestion type.
- The source also shows PowerShell, the user- and agent-participant requests, and response bodies for profile and conversation creation (omitted; the profile response `name` lacks `locations/`).
- Verify with the Agent Assist simulator: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/simulator

## Related

- [generative-knowledge-assist.md](./generative-knowledge-assist.md)
- [pgka.md](./pgka.md)
