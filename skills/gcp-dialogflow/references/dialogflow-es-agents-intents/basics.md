---
source: https://docs.cloud.google.com/dialogflow/es/docs/basics
---

# Dialogflow ES basics

Introduction to Dialogflow ES: agents, intents, entities, contexts, follow-up intents, the Dialogflow Console, integrations, fulfillment and user interactions with the API. The page says to read it before any other Dialogflow ES document or quickstart.

## Signature / Usage

### User interactions with the API

If you do not use an integration, your code interacts directly with the end-user and calls the Dialogflow API for each conversational turn: it sends the end-user expression in a detect intent request and receives a detect intent response (matched intent, action, parameters, response defined for the intent). Detect intent endpoint for a custom environment, as shown in the versions and environments guide ("development" environment, unspecified user):

```text
"https://dialogflow.googleapis.com/v2/projects/my-project-id/agent/environments/development/users/-/sessions/123456789:detectIntent"
```

API processing flow:

1. The end-user types or speaks an expression.
2. Your service sends this end-user expression to Dialogflow in a detect intent request message.
3. Dialogflow sends a detect intent response message (matched intent, action, parameters, response defined for the intent).
4. Your service performs actions as needed, like database queries or external API calls.
5. Your service sends a response to the end-user.
6. The end-user sees or hears the response.

### Fulfillment flow (integrations)

1. The end-user types or speaks an expression.
2. Dialogflow matches the end-user expression to an intent and extracts parameters.
3. Dialogflow sends a webhook request message (matched intent, action, parameters, response defined for the intent) to your webhook service.
4. Your service performs actions as needed, like database queries or external API calls.
5. Your service sends a webhook response message to Dialogflow with the response for the end-user.
6. Dialogflow sends the response to the end-user.
7. The end-user sees or hears the response.

## Notes

- Agent: a virtual agent that handles concurrent conversations with your end-users; a natural language understanding module that translates end-user text or audio into structured data.
- Intent: categorizes an end-user's intention for one conversation turn; matching is also known as intent classification. A basic intent contains training phrases (Dialogflow's built-in machine learning expands on your list), an action (provided to your system when matched), parameters (extracted values, each with an entity type) and responses (text, speech or visual).
- Entities: system entities match common data such as dates, times, colors and email addresses; custom entities match custom data (for example a *vegetable* entity for a grocery store agent).
- Contexts: input and output contexts are identified by string names. When an intent is matched, its output contexts become active; while contexts are active, intents with input contexts that correspond to them are more likely to match.
- Follow-up intents: a child of a parent intent. Creating one adds an output context to the parent and an input context of the same name to the follow-up intent; it is matched only when the parent intent is matched in the previous turn. Multiple levels of nesting are possible, and predefined follow-up intents exist for replies such as "yes", "no" or "cancel".
- Each intent has a setting to enable fulfillment. If an intent without fulfillment is matched, Dialogflow uses the static response defined for the intent. When fulfillment is enabled, the static response is used only if the webhook service fails.
- The Dialogflow Console is different from the Google Cloud Platform (GCP) Console: the Dialogflow Console manages agents, the GCP Console manages GCP-specific Dialogflow settings (for example billing) and other GCP resources. In most cases build agents in the Dialogflow Console; the Dialogflow API is for advanced scenarios.
- For conversation platforms such as Slack and Facebook Messenger, use an integration; direct end-user interactions are handled for you. The source's list is "Google Assistant, Slack, and Facebook Messenger"; the Google Assistant integration has since been removed (see the Deprecated line below).
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/agents-versions
- This page covers Dialogflow ES. Dialogflow CX is covered by the CX categories of this skill.
- Deprecated: the Dialogflow ES Google Assistant integration page says "Google Assistant Conversational Actions was sunsetted on June 13, 2023. At that time, this Dialogflow Google Assistant integration was removed." Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/aog (retrieved 2026-11-28). The Google Assistant / Actions on Google mentions on this page describe that removed integration and are historical.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/basics (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [build-agent.md](./build-agent.md)
- [intents-overview.md](./intents-overview.md)
- [entities-overview.md](./entities-overview.md)
- [contexts-input-output.md](./contexts-input-output.md)
- [agents-versions.md](./agents-versions.md)
