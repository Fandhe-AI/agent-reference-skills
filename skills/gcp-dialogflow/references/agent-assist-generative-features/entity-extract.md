---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/entity-extract
---

# Real-time entity extraction

Preview feature: it is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support. Real-time entity extraction automatically extracts data matching any Dialogflow system entity in end-user expressions during an Agent Assist conversation. For example, from "I want three tickets for Friday", "3" is extracted as `@sys.number` and "Friday" as `@sys.date`, which you can show on the human agent's UI, for example a button to schedule an event when a date is extracted.

## Signature / Usage

Enable it by setting `human_agent_assistant_config.message_analysis_config.enable_entity_extraction` to `true` when creating or updating a `ConversationProfile` (v2beta1). Read results from `message.message_annotations.parts` in the response of `analyzeContent` or `streamingAnalyzeContent` on the `Participant` resource (v2beta1).

The request body of the `analyzeContent` call, from the Proactive generative knowledge assist page (v2 URL there):

```json
{
  "textInput": {
    "text": "When can I get my return refund?",
    "languageCode": "en-US"
  }
}
```

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/entity-extract (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/pgka. The page itself has no code; the body shows the `analyzeContent` input only, not entity extraction output, and its URL there is v2 while this feature links the v2beta1 reference.
- Entity types follow the Dialogflow system entities: https://docs.cloud.google.com/dialogflow/docs/reference/system-entities

## Related

- [pgka.md](./pgka.md)
