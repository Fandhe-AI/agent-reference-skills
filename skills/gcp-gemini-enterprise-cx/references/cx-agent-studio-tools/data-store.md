---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/data-store
---

# Data store tools

Data store tools provide AI-generated agent responses based on website content and uploaded data. The agent finds answers to end-user questions from your data stores.

## Signature / Usage

### Asynchronous execution context tag

The **Asynchronous execution** setting makes the agent continue the session while the tool runs in the background. When the response is available it is added to the agent context as a context tag:

```text
<context>function [<tool_name>] completed with response <response JSON></context>
```

## Options / Props

| Name | Options | Default | Description |
|---|---|---|---|
| **Name** | — | — | Tool name |
| **Description** | — | — | Tool description |
| **Data stores** | — | — | Select or create one or more data stores |
| **Asynchronous execution** (Advanced) | — | — | When enabled, the agent will continue the session while the tool runs in the background. |
| **Filter** (Advanced) | Never: Agent will never use the filter parameter; Always: LLM can decide or not to use a filter; Auto (legacy): Agent will use filter for connector data store, but not for other types of data stores | Never | Enable the LLM to filter only results that match the filter parameter. Not in the official docs: the filter narrows results only for the searches in which it is actually applied; with **Always**, the LLM decides whether to apply it. |
| **Modalities** (Advanced) | **Text**, **Voice**: **Rewriter model**, **Rewriter prompt**, **Summarization model**, **Summarization prompt**, **Grounding score** | **Text**, unless the agent application is deployed to a telephony channel or the request originated from a voice session with the simulator | The following settings are provided for optimizing the experience of **Text** or **Voice**. |

## Notes

- Only ingestion data stores are supported; federated data stores can't be used.
- You can use data stores from any region in a tool, regardless of the agent's region. Once you add a data store from a particular region, you can only add additional data stores from the same region to that same data store tool; create another data store tool for data stores in a different region.
- When creating a data store tool you can select existing data stores or create a new one. Website data stores and Cloud Storage data stores can be created directly within CX Agent Studio with a simplified interface; other data stores are created from AI Applications.
- The Text modality configuration is chosen unless the agent application is deployed to a telephony channel or the request originated from a voice session with the simulator.
- The rewriter model, summarization model and grounding settings are described on the Dialogflow CX data store settings page (`https://docs.cloud.google.com/dialogflow/cx/docs/concept/data-store/settings`), outside this scope.
- The source has no code example; the snippet is taken from the tools overview page for the asynchronous execution setting.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/data-store (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [tool.md](./tool.md)
