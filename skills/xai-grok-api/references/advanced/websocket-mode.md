---
source: https://docs.grok.com/developers/advanced-api-usage/websocket-mode
---

# WebSocket mode

Drive the Responses API over one long-lived WebSocket connection to `/v1/responses`; follow-up turns send only new input items with `previous_response_id`.

## Signature / Usage

Open a connection and send the first turn with a `response.create` message:

```python
import json
import os
from websocket import create_connection

ws = create_connection(
    "wss://api.x.ai/v1/responses",
    header=[
        f"Authorization: Bearer {os.environ['XAI_API_KEY']}",
    ],
)

ws.send(
    json.dumps(
        {
            "type": "response.create",
            "model": "grok-4.7",
            "store": False,
            "input": [
                {
                    "type": "message",
                    "role": "user",
                    "content": [{"type": "input_text", "text": "Find fizz_buzz()"}],
                }
            ],
            "tools": [],
        }
    )
)
```

```javascript
import WebSocket from "ws";

const ws = new WebSocket("wss://api.x.ai/v1/responses", {
  headers: {
    Authorization: `Bearer ${process.env.XAI_API_KEY}`,
  },
});

ws.on("open", () => {
  ws.send(
    JSON.stringify({
      type: "response.create",
      model: "grok-4.7",
      store: false,
      input: [
        {
          type: "message",
          role: "user",
          content: [{ type: "input_text", text: "Find fizz_buzz()" }],
        },
      ],
      tools: [],
    })
  );
});

ws.on("message", (data) => {
  console.log(JSON.parse(data.toString()));
});
```

### Continuing a run

Send a new `response.create` with `previous_response_id` (the last response ID on this chain) and `input` containing only the new items for this turn.

```python
ws.send(
    json.dumps(
        {
            "type": "response.create",
            "model": "grok-4.7",
            "store": False,
            "previous_response_id": "resp_123",
            "input": [
                {
                    "type": "function_call_output",
                    "call_id": "call_123",
                    "output": "tool result",
                },
                {
                    "type": "message",
                    "role": "user",
                    "content": [{"type": "input_text", "text": "Now optimize it."}],
                },
            ],
            "tools": [],
        }
    )
)
```

### Errors

`previous_response_not_found`: the requested `previous_response_id` is not in the connection cache and cannot be hydrated from storage (ZDR, `store=false`, or evicted by a prior failure).

```json
{
  "type": "error",
  "status": 400,
  "error": {
    "code": "previous_response_not_found",
    "message": "Previous response with id 'resp_abc' not found.",
    "param": "previous_response_id"
  }
}
```

`websocket_connection_limit_reached`: sent right before the server closes a connection that has been open for the maximum 59 minutes.

```json
{
  "type": "error",
  "status": 400,
  "error": {
    "type": "invalid_request_error",
    "code": "websocket_connection_limit_reached",
    "message": "Responses websocket connection limit reached (59 minutes). Create a new websocket connection to continue."
  }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `type` | string | `response.create` initiates every turn. |
| `previous_response_id` | string | ID of the last response on this chain; send only new `input` items with it. |
| `generate` | boolean | `false` primes the connection (warmup): the server prepares request state but does not run the model; no output is returned. A response ID is still emitted and can be chained from later. |
| `store` | boolean | Works with `false` and with ZDR; nothing about the continuation needs persistent storage. |

## Notes

- The body has the same shape as the Responses create body, minus transport-only fields such as `stream` and `background` (responses are always streamed back as events on the socket). Event types and ordering are identical to the Responses streaming format.
- Aimed at agentic workloads with many sequential tool calls. xAI's internal benchmarks measured up to ~20% lower end-to-end latency compared to repeated HTTP requests with `previous_response_id` chaining.
- Each open connection holds state for its most recent response in a per-connection cache, which avoids storage and makes it safe with `store=false` and ZDR. An older `previous_response_id` outside the cache may be rehydrated with `store=true` (losing the latency win); with `store=false` or ZDR the turn fails with `previous_response_not_found`. A failed turn (`4xx` / `5xx`) evicts its `previous_response_id` from the cache.
- One connection processes turns serially (a second `response.create` while one is in flight queues); open multiple connections for parallel turns. A connection can stay open up to 59 minutes.
- Reconnecting: with `store=true` and a valid response ID, continue with `previous_response_id` on the new socket; otherwise drop `previous_response_id` and send the full input context.
- Source: https://docs.grok.com/developers/advanced-api-usage/websocket-mode (retrieved 2026-12-07)

## Related

- [Troubleshooting reasoning](./troubleshooting-reasoning.md)
- [Asynchronous requests](./async-requests.md)
