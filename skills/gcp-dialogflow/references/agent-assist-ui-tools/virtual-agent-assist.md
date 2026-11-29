---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/virtual-agent-assist
---

# Virtual Agent Assist

How to enable the Virtual Agent Assist feature by calling the API directly. The assistant follows the conversation and uses a Dialogflow virtual agent to give workflow support to human agents and to detect intents for data analysis. The feature has limited access, and all runtime operations must be carried out by calling the API directly.

## Signature / Usage

Implement one or more of Smart Reply, FAQ Assist, Article Suggestion and Smart Compose first; they can be used alone with Virtual Agent Assist or in any combination.

### Create a conversation

Call the `create` method on the `Conversation` resource. Request body:

Adapted (not in the official docs): removed the trailing comma after the only field, which made the JSON body invalid.

```json
{
  "conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID"
}
```

Save the request body in a file named `request.json` and run (replace `PROJECT_ID`, `LOCATION_ID` and `CONVERSATION_PROFILE_ID`; the profile ID is the one you received when creating the conversation profile):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations"
```

### Create the end-user and human agent participants

To see suggestions you must create both an end-user participant and a human agent participant and add them to the conversation. Call the `create` method on the `Participant` resource.

End-user request body:

Adapted (not in the official docs): removed the trailing comma after the only field, which made the JSON body invalid.

```json
{
  "role": "END_USER"
}
```

Human agent request body:

Adapted (not in the official docs): removed the trailing comma after the only field, which made the JSON body invalid.

```json
{
  "role": "HUMAN_AGENT"
}
```

Send either body (saved as `request.json`) to the participants URL (replace `PROJECT_ID`, `LOCATION_ID`, `CONVERSATION_ID`):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/participants"
```

### Add a message and select a suggestion

Call `analyzeContent` on the end-user `Participant`; the response includes a `dialogflowAssistAnswers` field with `fulfillmentText` (a suggested response to present to the human agent) and an `answer record` (a unique ID for the suggestion).

When the human agent accepts or edits a suggestion, call `analyzeContent` again using the human agent participant. Set `suggestionInput` to your selection, with the `answer record` you received earlier; `text override` contains the actual text sent to the end user:

```json
{
  "answerRecord": "answer-record",
  "textOverride": {
    "text" : "Yes, there will be ponies.",
    "languageCode": "en-US"
  }
}
```

### Complete the conversation

Call the `complete` method on the `conversations` resource (replace `PROJECT_ID`, `CONVERSATION_ID`):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://dialogflow.googleapis.com/v2/projects/PROJECT_ID/conversations/CONVERSATION_ID:complete"
```

## Notes

- Caution: This feature has limited access. Contact your Google Cloud representative to access private GA features.
- All runtime operations must be carried out by calling the API directly. The Agent Assist console can be used to train a model and test it with the simulator (see the Virtual Agent Assist console tutorial at https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/priv/virtual-agent-console).
- Corrected from the official docs: the conversation request body was shown as `"conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",` with a trailing comma before the closing brace.
- Corrected from the official docs: the end-user request body was shown as `"role": "END_USER",` with a trailing comma before the closing brace.
- Corrected from the official docs: the human agent request body was shown as `"role": "HUMAN_AGENT",` with a trailing comma before the closing brace.
- The REST URLs use the global host `https://dialogflow.googleapis.com/v2/...` with `locations/LOCATION_ID` in the path. Source inconsistency: the `:complete` URL (`projects/PROJECT_ID/conversations/CONVERSATION_ID:complete`) has no location segment although the conversation was created under `locations/LOCATION_ID`. Left as the source writes it.
- Completed conversations are purged from the database after 30 days (from the `complete_conversation` sample's docstring).
- The Python samples are not reproduced: `create_conversation` and `complete_conversation` use a `dialogflow` name that is not imported in the shown block, and `create_participant` references an undefined `ROLES`. The source also shows a PowerShell variant of each request and the JSON responses.
- The linked reference pages are the Dialogflow ES `v2beta1` REST resources, while the URLs above use `v2`.
- Participant roles used here: `END_USER` (the end user) and `HUMAN_AGENT` (the human agent who receives suggestions).
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Deprecated: "Smart compose is no longer in use and will be permanently removed in October 2025. Refer to Generative smart reply for an alternative." Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/release-notes (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/virtual-agent-assist (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tools.md](./tools.md)
- [ui-modules-events-documentation.md](./ui-modules-events-documentation.md)
