---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook
---

# Playbooks

A playbook is the basic building block of generative agents in Dialogflow CX. A generative agent typically has many playbooks, each defined to handle specific tasks. Playbook data is provided to the LLM; a playbook can provide information, send queries to external services, or defer conversation handling to a flow or another playbook. The Playbook feature is excluded from the Dialogflow CX SLA.

## Signature / Usage

### LLM prompt layout

For each conversational turn, Dialogflow CX builds an LLM prompt from design-time playbook data and runtime conversation data, within the agent's input token limits. The headers below are illustrative and not necessarily part of the prompt.

```text
# INTERNAL_SYSTEM_PROMPT
<you cannot see or edit this>

# INTERNAL_SYSTEM_EXAMPLES
<you cannot see or edit this>

# AVAILABLE_TOOLS_TO_CURRENT_PLAYBOOK
<tool names and schemas, for example...>

## Tool: my_datastore
   description: blah
   input: blah
   output: blah

## Tool: some_other_custom_tool
   description: blah
   input: blah
   output: blah

# PLAYBOOK
<verbatim Goal and Instructions that you provide in the console>

# PLAYBOOK_EXAMPLES
<as many Examples for the current Playbook as can fit in the prompt>

## Example 1

## Example 2
..
..
..
## Example N (up to the input token limit)

# CURRENT_CONVERSATION
<the conversation up to this point w/ some caveats...>

* Caveat 1: If there was a transition from Playbook A -> Playbook B, the
  Conversation that happened in Playbook A is summarized and provided as context
* Caveat 2: If there was a transition from Flow A -> Playbook A, the
  Conversation that happened prior to the entry of Playbook A is summarized and
  provided to the Playbook
```

### Create, export and import (Conversational Agents console)

1. Click the playbook icon in the navigation menu, click **Create**, select **Routine** or **Task**, then provide playbook data. A generative AI panel opens to generate playbook data.
2. Export: go to the playbooks list, select the playbook, **Export**, choose options, **Export**. Import works the same way with **Import**.

## Options / Props

### Supported models

| Model Name | Model Spec | Launch Stage |
|---|---|---|
| gemini-2.5-flash | [Gemini 2.5 flash](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash) | GA |
| gemini-2.5-flash-lite | [Gemini 2.5 flash lite](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/2-5-flash-lite) | GA |
| gemini-3.1-flash-lite | [Gemini 3.1 flash lite](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-1-flash-lite) | GA |
| gemini-3.5-flash-lite | [Gemini 3.5 flash lite](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-5-flash-lite) | GA |

### Task vs routine playbooks

| Category | Task Playbook | Routine Playbook |
|---|---|---|
| Latency | Each time a task playbook calls another task playbook, there is an LLM call. For a long chain of task playbooks in one conversational turn, this can increase latency. | Each routine playbook in a series of transitions occurs within a single conversational turn, so there is only a single LLM call and improved latency. |
| Parameter regeneration | When a task playbook calls another task playbook, parameter values need to be regenerated. If there is a long chain of task playbooks, this regeneration can lead to context loss. | Routine playbooks use session storage for parameters, which creates a more reliable context. |
| Session parameter integration | Task playbooks do not interface well with session parameters and instead require input and return parameters to be defined. | Routine playbooks interface well with session parameters. |
| Reusability | Because every task playbook has a fixed parent/child relationship, tasks are tightly coupled. | Routine playbooks can be defined independently from each other. |

## Notes

- Playbook data: **Playbook name** (a concise natural-language name that helps developers and the LLM understand what tasks the playbook handles), **Goals** (a high-level description of what the playbook should accomplish), **Instructions** (the process steps the agent must take to accomplish the goal), **Examples** (sample conversations that are effectively few-shot prompt examples for the LLM) and **Parameters** (variables that store information about a conversation, such as user input, user system information and action results).
- Model selection: at agent level in the Conversational Agents console (**Agent setting** > **Generative AI** > **Playbook**) or with the `GenerativeSettings.llm_model_settings.model` field when updating agent settings through the API; per request in the console simulator or with `DetectIntentRequest.query_params.llm_model_settings.model` when testing the agent through the API.
- Supported regions: `global`, `asia-south1`, `asia-southeast1`, `asia-southeast2`, `asia-northeast1`, `australia-southeast1`, `eu` (multi-region), `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `northamerica-northeast1`, `us` (multi-region), `us-central1`, `us-east1`, `us-west1`.
- Limitations: agents that use playbooks don't support sending a call companion SMS from the Default Welcome Intent route in the Default Start Flow (enable it in standard flows instead). Playbooks don't support DTMF input from telephone systems.
- Languages: see the **Playbooks** column of the Dialogflow CX language reference; marked languages were tested for quality with `gemini-2.5-flash` models. For non-English languages, usually write instructions in English, declare language support in the instructions (for example, "Always answer using the French language."), and define examples in the target language.
- Task playbooks model compositional stages with input/output parameters; any routine or task playbook can call a task playbook, but a task playbook can't call a routine playbook.
- Routine playbooks model sequential stages and can call task playbooks or transition to other routine playbooks or flows. On entry, input parameters take the values of same-named session parameters; on exit, output parameters are written to same-named session parameters. If a routine playbook doesn't transition, the session returns to the last active flow or ends if there isn't one.
- The Default Generative Playbook is created automatically with a generative agent made in the Conversational Agents console. It receives no summary of preceding turns and can't define or receive input parameters.
- Import (release notes, December 14, 2026): `Playbooks.ImportPlaybook` clears embedded raw authentication credentials from imported playbook tools (including playbooks exported before December 14, 2026), retaining only Secret Manager references and pure `$session.params.<path>` or `$request.payload.<path>` references for bearer tokens and connector end-user authentication. For imported OAuth tools, `client_id` is also cleared and must be re-entered, even when `client_secret` uses Secret Manager.
- CX Agent Studio is a different product (covered by gcp-gemini-enterprise-cx).
- Deprecated: the model table above lists `gemini-2.5-flash` and `gemini-2.5-flash-lite`; the Dialogflow release notes (September 30, 2026) say "`gemini-2.5-flash` and `gemini-2.5-flash-lite` models will be deprecated by Dec 23, 2026. Upgrade to newer Gemini models such as `gemini-3.1-flash-lite` before the deprecation date." Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 14, 2026; retrieved 2026-12-24)

## Related

- [playbook-example.md](./playbook-example.md)
- [playbook-tool.md](./playbook-tool.md)
- [playbook-code-block.md](./playbook-code-block.md)
