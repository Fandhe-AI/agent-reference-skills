---
source: https://docs.cloud.google.com/dialogflow/es/docs/intents-overview
---

# Dialogflow ES intents overview

An intent categorizes an end-user's intention for one conversation turn. For each agent you define many intents that together handle a complete conversation; Dialogflow matches each end-user expression to the best intent in the agent (intent classification) and can extract useful information from it.

## Signature / Usage

Create an intent with a training phrase and a response (`gcloud alpha dialogflow intents create` help example):

```bash
gcloud alpha dialogflow intents create \
    --display-name="test-intent" --priority=1 \
    --training-phrases="example query" \
    --responses="example response"
```

For example, the forecast intent of a weather agent matches "What's the forecast?" and can extract a time or location so that your system can perform a weather query.

## Notes

- A basic intent contains: training phrases (example phrases for what end-users might say; when an expression resembles one, Dialogflow matches the intent; built-in machine learning expands the list with similar phrases); an action (defined per intent and provided to your system when the intent is matched); parameters (values extracted from the end-user expression, each with an entity type that dictates how the data is extracted; structured data for logic or responses); responses (text, speech or visual responses that answer, ask for more information, or terminate the conversation).
- A more complex intent may also contain contexts (needed to understand expressions such as "they are orange" and to match the correct intent) and events (invoke an intent based on something that has happened instead of what the end-user communicates).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/intents/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/dialogflow/es/docs/intents-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [intents-training-phrases.md](./intents-training-phrases.md)
- [intents-actions-parameters.md](./intents-actions-parameters.md)
- [intents-responses.md](./intents-responses.md)
- [contexts-input-output.md](./contexts-input-output.md)
- [entities-overview.md](./entities-overview.md)
