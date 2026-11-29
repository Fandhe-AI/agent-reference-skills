---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool
---

# Playbook function tools and client-side execution

Function tools expose capabilities that your client code can reach but OpenAPI tools can't. The client side always executes function tools, not the agent: (1) your client code sends a detect intent request; (2) the agent detects that a function tool is required, and the detect intent response contains the tool name and input arguments, and the session is paused until another detect intent request is received with the tool result; (3) your client code calls the tool; (4) your client code sends another detect intent request that provides the tool result as output arguments.

## Signature / Usage

### Function tool input and output schema

```json
{
  "type": "object",
  "properties": {
    "location": {
      "type": "string",
      "description": "The city and state, for example, San Francisco, CA"
    }
  },
  "required": [
    "location"
  ]
}
```

```json
{
  "type": "object",
  "properties": {
    "temperature": {
      "type": "number",
      "description": "The temperature"
    }
  }
}
```

### Initial detect intent request and response (REST)

```text
POST https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/LOCATION_ID/agents/AGENT_ID/sessions/SESSION_ID:detectIntent
```

```json
{
  "queryInput": {
    "text": {
      "text": "what is the weather in Mountain View"
    },
    "languageCode": "en"
  }
}
```

Response:

```json
{
  "queryResult": {
    "text": "what is the weather in Mountain View",
    "languageCode": "en",
    "responseMessages": [
      {
        "source": "VIRTUAL_AGENT",
        "toolCall": {
          "tool": "<tool-resource-name>",
          "action": "get-weather-tool",
          "inputParameters": {
            "location": "Mountain View"
          }
        }
      }
    ]
  }
}
```

### Second detect intent request with the tool result

```json
{
  "queryInput": {
    "toolCallResult": {
      "tool": "<tool-resource-name>",
      "action": "get-weather-tool",
      "outputParameters": {
        "temperature": 28.0
      }
    },
    "languageCode": "en"
  }
}
```

### Client-side execution of OpenAPI and data store tools

Apply an API override when you interact with the session; the same four-step process as for function tools then applies (the client code sends a detect intent request that specifies client execution).

```text
DetectIntentRequest {
  ...
  query_params {
    playbook_state_override {
      playbook_execution_mode: ALWAYS_CLIENT_EXECUTION
    }
  }
  ...
}
```

## Notes

- The source writes the request line after the label `HTTP method and URL:` in the same block as the request body; the line and the body are shown as separate fences here.
- The client-side execution snippet is labeled `json` in the source but is not JSON; it is kept as written in a `text` fence. `<tool-resource-name>` in the JSON examples is a placeholder for the tool resource name.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [playbook-tool.md](./playbook-tool.md)
- [playbook-tool-openapi.md](./playbook-tool-openapi.md)
- [playbook-example.md](./playbook-example.md)
