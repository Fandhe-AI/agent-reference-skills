---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/generators
---

# Generators

Generators use Google's generative LLMs (provided by Vertex AI) and prompts you provide to generate agent behavior and responses at runtime, so Dialogflow CX can call an LLM natively without an external webhook. They suit summarization, parameter extraction and data transformations. The Generators feature is excluded from the Dialogflow CX SLA.

## Signature / Usage

### Define a generator

1. Open the Dialogflow CX console, select the project and agent, click the **Manage** tab, then **Generators** > **Create new**.
2. Enter a display name, text prompt, model and controls, then **Save**.

Mark placeholders with a `$` before the word. Associate placeholders with session parameters in fulfillment; they are replaced by session parameter values at runtime.

### Use a generator in fulfillment

In the **Generators** section of the **Fulfillment** pane, click **Add generator**, select or define a generator, and name an **Output parameters** entry (for example `things-to-do`), written to a session parameter. Reference it later, for example in the agent response `I'd recommend doing $session.params.things-to-do`.

### Example: summarizing content

```text
Your goal is to summarize a given text.

Text:
$text

A concise summary of the text in 1 or 2 sentences is:
```

### Example: summarizing a conversation

```text
You are an expert at summarizing conversations between a User and an Agent.
When providing the summary, always start with "Dear $email_address, the conversation summary is as follows:"
Provide a summary in a few bullet points.
Try to be as brief as possible with each bullet point,
only noting the key points of the conversation.
Output the summary in markdown format.

Conversation:
$conversation

Summary:
```

### Example: question answering with provided information

```text
# Instructions

Your goal is to politely answer questions about the restaurant menu.
If you cannot answer the question because it's not related to the restaurant
menu or because relevant information is missing from the menu, you politely
decline to answer.

# Restaurant menu:

## Starters
Salat 5$

## Main dishes
Pizza 10$

## Desserts
Ice cream 2$

# Examples

Question: How much is the pizza?
Answer: The pizza is 10$.

Question: I want to order the ice cream.
Answer: We do have ice cream! However, I can only answer questions about the menu.

Question: Do you have spaghetti?
Answer: I'm sorry, we do not have spaghetti on the menu.

# Your current task

Question: $last-user-utterance
Answer:
```

### Example: question answering with dynamic provided information

Connect the generator to a database or search engine, save its output to a parameter and map it to the placeholder.

```text
# Instructions

Your goal is to politely answer questions based on the provided information.
If you can't answer the question given the provided information, you politely
decline to answer.

# Provided information:
$information

Question: $last-user-utterance
Answer:
```

## Options / Props

### Built-in generator prompt placeholders

| X | Item |
|---|---|
| `$conversation` | The conversation between the agent and the user, excluding the very last user utterance and the agent's utterances thereafter. |
| `$last-user-utterance` | The last user utterance. |

## Notes

- Available for agents in any Dialogflow CX language, although the available models might have more restrictive language limitations (see Vertex AI Gemini models).
- Concepts from Vertex AI documentation that matter here: models (Google foundation models, model versions and lifecycle), prompts, and controls (called "parameter values" in Vertex AI). Gemini models are covered by gcp-agent-platform.
- Banned phrases entered for generative fallback also affect all generators.
- Several generators in one fulfillment are executed in parallel. Generators can be used in **Routes**, **Event-handlers**, **Parameters** and more. They can be tested directly in the simulator.
- Example results are best-effort and may differ from the documented output. Model answers based on training data are not guaranteed true or up to date; code generation fits a model trained for code.
- The source also gives prompts for formatting text in Markdown, question answering with self-knowledge, generating code, escalating to a human agent, generating a search query, retrieving customer information and updating a JSON object, and a resolved prompt for the conversation summary; they are omitted here (same pattern as above).
- Troubleshooting: in the simulator click **original response** and read the **"Generators LLM Inputs"** field as plain text; check any phrase containing `$` for unintended placeholders (for example, `price is $10` is likely intentional, `visit $city` likely not). If the field is missing, contact Support.
- Deprecated: the Dialogflow CX console "will be deprecated on **October 31, 2025** . After that date all users will be automatically routed to the [Conversational Agents console](https://conversational-agents.cloud.google.com/projects)." (https://docs.cloud.google.com/dialogflow/docs/release-notes, retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/generators (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [playbook.md](./playbook.md)
- [data-store-handler.md](./data-store-handler.md)
