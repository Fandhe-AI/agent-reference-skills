---
source: https://docs.cloud.google.com/dialogflow/cx/docs/quick/build-agent
---

# Build a Shirt Ordering Agent with Flows

Quickstart that uses the Dialogflow CX console to build and test a shirt ordering agent with flows: ask for the store location, get store hours, or order a shirt.

## Signature / Usage

The quickstart builds the intents in the console. With the API, intents are created with the `create` method of the `Intent` type (request line and JSON body from the intent management guide):

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/how/intent-manage-api

```text
POST https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID/intents
```

```json
{
  "displayName": "My intent display name"
}
```

### Steps in the guide

1. Prerequisites: read flow basics and perform the setup steps.
2. Create an agent in the Dialogflow CX console: Create agent, Build your own, display name, location, time zone, default language, optionally enable Cloud Logging, Save.
3. Optionally skip the console steps by importing the downloaded agent zip (agent-shirts-1-flow.zip).
4. Test and edit the default welcome response. Use `hello` in the simulator; set the welcome response to `Hello, this is a shirt ordering virtual agent. How can I help you?`.
5. Store location: intent `store.location` with 10 training phrases (for example `Where is the store?`, `Directions`), page `Store Location` with entry fulfillment `Our store is located at 1007 Mountain Drive, Gotham City, NJ.`, and an intent route on the Start Page (intent `store.location`, transition page `Store Location`).
6. Store hours via inline creation: intent `store.hours` (`What are your store hours?`, `What time do you close?`) and page `Store Hours`.
7. Order item: custom entity type `size`, intent `order.new` annotated with `color` (`@sys.color`) and `size` (`@size`) parameters, page `New Order` (entry fulfillment `Ok, let's start a new order.`) with a form, and a route from the Default Start Flow (intent `order.new`, transition page `New Order`).
8. Confirmation: page `Order Confirmation` with entry fulfillment `You can pick up your order for a $session.params.size, $session.params.color shirt in 7 to 10 business days. Goodbye.`, plus the condition routes below.

### Condition routes

- `New Order` page, called when the form is filled: Condition `$page.params.status = "FINAL"`, Agent Says `You have selected a $session.params.size, $session.params.color shirt.`, Transition Page `Order Confirmation`.
- `New Order` page, evaluated on each turn while the page is active: Condition `true`, Agent Says `I'd like to collect a bit more information from you.` (not evaluated once the first route has been called and the page is inactive).
- `Order Confirmation` page, to end the session after its entry fulfillment: Condition `true`, Transition Target Page `End Session`.

## Options / Props

### Default flow and intents (created for a new agent)

| X | Item |
|---|---|
| Default Welcome Intent | Has training phrases like "Hi" or "Hello" that are meant to match initial end-user input. You can edit this intent as needed. |
| Default Negative Intent | Can be used to add training phrases to this intent that act as negative examples. |
| Default Start Flow | Can be used as your only flow; it is the only flow used in this guide. For more complex agents, you can add more flows. This flow has a default intent route with the Default Welcome Intent as an intent requirement. |

### Entity type `size`

| Entity | Synonyms |
|--------|----------|
| Small | small, tiny, little |
| Medium | medium, regular, average |
| Large | large, big, giant |

### Form parameters on the `New Order` page (both required)

| Required | Display name | Entity type | Is list | Prompt |
|---|---|---|---|---|
|   | color | @sys.color |   | What color would you like? |
|   | size | @size |   | What size do you want? |

## Notes

- Production agents must have at least 10 training phrases per intent.
- When an end-user supplies intent parameters for an intent match, they become session parameters; when a page becomes active, its form parameters are pre-filled with session parameters of the same name.
- Before running in production, implement the best practices for production (https://docs.cloud.google.com/dialogflow/cx/docs/concept/best-practices#prod).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/quick/build-agent (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The `Required` and `Is list` cells are empty in the source table (the source text says both form parameters are required).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/how/intent-manage-api (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/how/intent-manage-api

## Related

- [basics.md](./basics.md)
- [agent.md](./agent.md)
- [console-conversational-agents.md](./console-conversational-agents.md)
