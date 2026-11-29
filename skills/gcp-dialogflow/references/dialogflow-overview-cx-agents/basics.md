---
source: https://docs.cloud.google.com/dialogflow/cx/docs/basics
---

# Dialogflow CX Basics (Flows) and Important Terms

Overview of the main concepts for building a Dialogflow CX agent with flows (agents, flows, pages, entity types, parameters, forms, intents, webhooks, fulfillment, state handlers, regions, console, integrations and interactions), plus the glossary of terms that are not tied to a specific resource.

## Signature / Usage

### Webhook request with session parameters

A webhook is either a standard webhook (request and response fields defined by Dialogflow CX) or a flexible webhook (you define the request and response fields). A flexible webhook request body references session parameters:

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/webhook

```json
{
  "fruitParameter": "$session.params.fruit",
  "sizeParameter": "$session.params.size"
}
```

### Concepts

- Agent: a virtual agent that handles concurrent conversations; a natural language understanding module that translates end-user text or audio into structured data.
- Flow: defines a conversation topic and its conversational paths. Every agent has one flow called the Default Start Flow.
- Page: a state of the session (state machine). Exactly one page is the current (active) page, and its flow is active; every flow has a start page.
- Entity type: controls how data from end-user input is extracted, with predefined system entities or custom entities.
- Parameter: captures and references values supplied by the end-user; each has a name and an entity type.
- Form: list of parameters to collect for a page (form filling), collected in the order defined on the page; required form parameters have prompts. Form parameters are also known as page parameters.
- Intent: categorizes an end-user's intention for one conversation turn.
- Fulfillment: may contain static response messages, webhook calls, and parameter presets. Multiple fulfillments in a turn add responses to a response queue, sent in order when the agent's turn is over.

### Interaction sequence (one conversational turn)

1. The end-user types or says something (end-user input).
2. Your user interface or integration system forwards it to the Dialogflow API in a detect intent request.
3. The API matches the input to an intent or form parameter, sets parameters, and updates session state. If a webhook-enabled fulfillment is needed it sends a webhook request to your webhook service; otherwise go to step 6.
4. Your webhook service takes any necessary actions (external APIs, database).
5. Your webhook service sends a webhook response back to Dialogflow CX.
6. Dialogflow CX creates a detect intent response (webhook response if called, otherwise the static response in the agent).
7. Your UI or integration forwards the text or audio response to the end-user.
8. The end-user sees or hears the response.

### Important terms

- Active: at any moment one and only one playbook is active, or one and only one page and its associated flow are active.
- Agent, human agent, live agent, virtual agent, bot, chat bot: without context, agent means the virtual agent. A contact center may have human agents (also called live agents) and virtual agents. Virtual agent, bot and chat bot are synonymous; chat bot may imply a text-only interface in some contexts.
- Audio input, speech recognition, speech-to-text: end-user input as an audio file or streamed audio sent at runtime to the agent API; speech is transcribed and the transcripts are processed.
- Audio output, speech synthesis, text-to-speech: agent output as an audio file or streamed audio sent at runtime to the agent's client; text responses are converted to audio.
- Back-end and front-end: back-end is the part of your system responsible for business logic; front-end provides a user interface.
- Contact center: software that automates communication between customers (end-users) and human or virtual agents. Contact center operator: a person operating a contact center with contact center software.
- Conversation and session: end-user interaction with a virtual or human agent; conversation is synonymous with session.
- Conversation turn, end-user input, user query: one interaction in which the end-user provides an input (user query) and the agent provides a response.
- Runtime and design-time: building an agent with the console or API is design-time; a conversation with an end-user is runtime.
- User, end-user, developer user: end-users have conversations with the agent; developer users build agents. Without context, user and end-user are equivalent.

## Options / Props

### Intent data

| Term | Definition |
|---|---|
| Display name | Name displayed on the console for the intent. |
| Labels | Labels that help categorize intents. For example: head intent. |
| Training phrases | Example phrases for what end-users might type or say (end-user input). When end-user input resembles one of these phrases, Dialogflow CX matches the intent; built-in machine learning expands on your list with other, similar phrases. |
| Parameters | You define your training phrases to use parameters to extract values from specific parts of the end-user input. |
| DTMF patterns | See DTMF for telephony integrations. |

### State handler data

| Term | Definition |
|---|---|
| Handler requirements | Requirements that must be satisfied for the handler to have any effect on the session. A handler is called when it satisfies its requirements and affects the session. |
| Handler fulfillment | If a handler is called, an optional fulfillment creates responses, defined in static agent data or retrieved from your webhook service. |
| Handler transition target | If a handler is called, an optional transition target changes the current page. The next page can only be a flow start page or a page within the currently active flow. |

### State handler types

| Term | Definition |
|---|---|
| Routes | Called when an end-user input matches an intent and/or some condition on the session status is met. A route with an intent requirement is an intent route; a route with only a condition requirement is a condition route. |
| Event handlers | Called when an event is invoked. Some built-in events are triggered by unexpected end-user input or a webhook error; you can also define custom events that you invoke when something happens outside the conversation. |

### State handler processing steps

| Term | Definition |
|---|---|
| 1. Scope | A handler must be in scope to have any effect. Scope depends on whether it is applied to a flow, a page, or a form parameter, and whether that flow or page is active or the form parameter is being filled. |
| 2. Evaluation | Each handler in scope is evaluated in order. If a handler's requirements are met, it passes evaluation. |
| 3. Call | If a handler is in scope and passes evaluation, it is called: any associated fulfillment is called and any associated transition target is applied. |

## Notes

- Region: when you create an agent you must specify a region as its location. Once created, the location cannot change; to change it, export and restore to a new agent with a different location. Location settings apply across the project; customer-managed encryption keys are configured there.
- Console: "The Conversational Agents console includes the features from both deprecated Dialogflow CX console and Vertex AI Agent Builder console."
- Interactions: with the API you build the agent, provide the UI, call the API per turn, and host a webhook service unless responses are purely static. With an integration you only build the agent and optionally a webhook service.
- Communications between your systems and integrations, and Dialogflow CX are encrypted in transit; Google internal component communications use ALTS.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/basics (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/important-terms (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/webhook (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/webhook

## Related

- [agent.md](./agent.md)
- [region.md](./region.md)
- [console-conversational-agents.md](./console-conversational-agents.md)
- [build-agent.md](./build-agent.md)
