---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/example
---

# Playbook examples

Each playbook should have one or more examples: sample conversations between an end-user and the playbook, including dialogue and agent actions. They are effectively few-shot prompt examples for the LLM. If the agent handles multiple languages, use each language in your examples.

## Signature / Usage

### Tool use action: OpenAPI tool input and output

`requestBody` JSON is required for `POST`, `PUT` and `PATCH` method types. Sample `requestBody` input for the createPet action:

```json
{
  "id": 1,
  "name": "Luna"
}
```

Sample output for the listPets action:

```json
{
  "pets": [
    {
      "id": 1,
      "name": "Luna"
    },
    {
      "id": 2,
      "name": "Charlie"
    }]
}
```

### Tool use action: data store tool input and output

The sample `requestBody` shows where `query` is required and other fields are optional.

Adapted (not in the official docs): removed the trailing comma after `"userCity": "San Francisco"` so the JSON is valid.

```json
{
  "query": "Where is my nearest store?",
  "filter": "country: ANY(\"United States\")",
  "userMetadata": {
    "userCity": "San Francisco"
  },
  "fallback": "We don't have any stores in your area."
}
```

Sample output for the query "Where is my nearest store?":

```json
{
  "answer": "Here's the address to your nearest store ...",
  "snippets": [
    {
      "title": "San Francisco Downtown",
      "uri": "https://www.example.com/San_Francisco_Downtown",
      "text": "Address for San Francisco Downtown .."
    }
  ]
}
```

## Notes

### Example state

- `OK`: the playbook successfully achieved its goal and control transfers to the parent playbook.
- `CANCELLED`: the user decides not to proceed with the goal assigned to the playbook and control transfers to the parent playbook. If the parent playbook is a CX flow, Dialogflow CX detects the user input intent before the flow runs.
- `FAILED`: the playbook can't proceed with the goal due to an error (for example, a tool returns a 500 error). The session ends with status fail and an `EndInteraction` message is added to the response.
- `ESCALATED`: the playbook decides that it can't achieve the goal and needs to escalate the situation to a human. The session ends with status escalated and an `EndInteraction` message is added to the response.
- `PENDING`: the conversation continues within the playbook.

### Selection strategy

- **Dynamically select**: the example is conditionally included based on how relevant it is for the current conversation context; it can be omitted if the prompt approaches the token limit.
- **Always select**: the example is always included, regardless of the conversation context; it can be omitted if the prompt approaches the token limit.
- **Never select**: the example isn't included in the prompt and has no effect on the playbook's performance; useful for temporarily excluding an example for testing.

### Action types

- **Playbook response**: the playbook response to the user query. **User input**: the user query.
- **Tool use**: **Tool** (name of the tool to invoke), **Action** (operation name for an OpenAPI tool; for data store tools and function tools the action name is the same as the tool name), **Tool input**, **Tool output**.
- **Playbook invocation** (invoke another task playbook): **Playbook**, **Playbook invocation input summary**, **Input parameters**, **Playbook invocation output summary**, **Output parameters**.
- **Playbook transition**: a terminal action (no other actions after it) indicating that the routine playbook exits and transitions to a target routine playbook; add the playbook's output parameters to the example's playbook output.
- **Flow invocation** (a task playbook invokes a flow): **Flow**, **Flow input parameters**, **Flow return parameters**.
- **Flow transition**: a terminal action indicating that the routine playbook exits and transitions to a target flow; add the playbook's output parameters to the example's playbook output.

### Other notes

- Playbooks support an **input summary** and **output summary** for exchanging abstract context with other playbooks; parameters pass structured fields. Parameters are the only way to exchange data between flows and playbooks.
- Examples for the default playbook may not define input parameters or an input summary, because it has no way to receive them.
- Denote the top-level example and its playbook invocations with a state that corresponds to the playbook they reference.
- Actions can be added manually (**+** / **Add action**) or generated from existing playbook instructions by entering user input; check generated actions, especially for playbooks with few or no examples. In the **Preview playbook** pane, **Save example** saves actions to an example.
- Tool output for an OpenAPI tool may be a string error (for example, "404 Not found"). For fail-safe behavior include examples of failed tool invocations; for data store tools use the `fallback` input for no summarized answer.
- To have a data store tool answer include a URI, add examples with that URI and make the tool output contain a matching URI. `fallback` can't be used in this scenario because it disables the playbook's ability to rephrase the answer to include URIs.
- Tool-use examples are verbose and consume input token limit; keep tool outputs concise and consider removing snippets from data store examples.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/example (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source sample `"userCity": "San Francisco",` (trailing comma before the closing brace) was changed to valid JSON.

## Related

- [playbook.md](./playbook.md)
- [playbook-tool.md](./playbook-tool.md)
- [data-store-handler.md](./data-store-handler.md)
