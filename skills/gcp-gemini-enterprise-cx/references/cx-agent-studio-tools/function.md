---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/function
---

# Client function tools

Client function tools expose functionality that is accessible by your client code but not by hosted tools such as OpenAPI or MCP tools. They are always executed on the client side, not by the agent.

## Signature / Usage

### How it works

1. Session block: the conversation session is blocked on the server side.
2. Client execution: your client application must identify the tool call and run the corresponding logic in your local environment.
3. Providing response: the client application returns the response to the agent using the `toolResponses` fields. The agent waits for it before continuing.

Not in the official docs: the `tool` and `args` in a tool call come from the model, so the client should resolve only known tool names through a fixed mapping to its own functions, and validate the `args` and the session user's permission for that operation before it runs anything.

### Session response that asks the client to call a function

Adapted (not in the official docs): the source's `"outputs": [...]` fragment is wrapped in an object (`outputs` is the field of `RunSessionResponse` in the `ces` v1 Discovery document) and the trailing comma after `"turnCompleted": true` is removed, so the example is valid JSON.

```json
{
  "outputs": [
    {
      "toolCalls": {
        "toolCalls": [
          {
            "id": "<execution id>",
            "tool": "<client function tool's resource name>",
            "args": {
              "zip_code": "92031"
            },
            "displayName": "get_nearest_store"
          }
        ]
      },
      "turnCompleted": true
    }
  ]
}
```

### Subsequent session run with the tool output

The client application must populate these fields and put the same `id` and `tool` values as in the previous message.

Not in the official docs: the example below is the `inputs` part of the request only, not a complete request body. `RunSessionRequest` in the `ces` v1 Discovery document has two fields, `config` ("Required. The configuration for the session.") and `inputs` ("Required. Inputs for the session."). Send it to the same session (`sessions/SESSION_ID:runSession`) in a body that keeps the `config` you use for that session and has this `inputs` array in place of the user's text input. For the layout of a full body, see the `runSession` request in `references/cx-agent-studio-deploy-evaluate-access/api-access.md` of this skill (`config` with `deployment`, then `inputs`).

Adapted (not in the official docs): the source also lists `display_name` in the sentence above and sends `"displayName": "get_nearest_store"` in the request; the `ces` v1 Discovery document marks `ToolResponse.displayName` "Output only. Display name of the tool.", so the field is removed and the response is matched by `id` and `tool`. The `"inputs": [...]` fragment is wrapped in an object and the trailing comma after the `response` object is removed, so the example is valid JSON. The object holds only the `inputs` field, as the source's fragment does; the source does not show the `config` that a full `RunSessionRequest` needs.

```json
{
  "inputs": [
    {
      "toolResponses": {
        "toolResponses": [
          {
            "id": "<execution id>",
            "tool": "<client function tool's resource name>",
            "response": {
              "name": "Alibaba",
              "address": "43 Alpha Road, Mountain View, CA 92039, USA"
            }
          }
        ]
      }
    }
  ]
}
```

## Notes

- Configuration: **Name** is a unique identifier for the tool (for example: `open_settings`); **Description** is a brief description of the tool's purpose that agent models use to decide when to call the function; **Input/Output Schema** is defined in OpenAPI format and determines the structure of the data the agent sends and expects to receive.
- Use cases: UI/UX actions (for example "Navigate to the support screen"), local device data only available within the app's context (for example "Get current battery level"), and private APIs only reachable from the client-side environment.
- In the `ces` v1 Discovery document the request carries `toolResponses` under a session input and the response carries `toolCalls` under a session output; `ToolCall` and `ToolResponse` fields are `id`, `tool` (format `projects/{project}/locations/{location}/apps/{app}/tools/{tool}`), `args` / `response`, and the output-only `displayName`. The source passes `display_name` in prose and `displayName` in JSON.
- Adapted from the official docs: the source says to "put the same id, tool, and display_name values as in the previous message" and includes `"displayName": "get_nearest_store"` in the `toolResponses` request; `ToolResponse.displayName` is "Output only. Display name of the tool." in the `ces` v1 Discovery document, so the page sends only `id`, `tool` and `response`.
- The `ToolResponse.response` description in Discovery: use the `output` key for the tool response and the `error` key for error details; if neither is specified the whole `response` is treated as the result.
- Corrected from the official docs: the source shows both examples as `"outputs": [...]` / `"inputs": [...]` fragments with trailing commas (after `"turnCompleted": true` and after the `response` object), so they are not valid JSON; the page wraps each in an object and removes the trailing commas, and keeps the placeholder values (`<execution id>`, `<client function tool's resource name>`) as strings. Both fences parse with Python 3 `json.loads`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/function (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://ces.googleapis.com/$discovery/rest?version=v1 (Discovery document `ces.v1`, revision 20261016)

## Related

- [tool.md](./tool.md)
- [open-api.md](./open-api.md)
