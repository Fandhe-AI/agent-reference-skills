---
source: https://docs.slack.dev/tools/python-slack-sdk/socket-mode
---

# Socket Mode client

`SocketModeClient` receives events and interactions over a WebSocket instead of HTTP.

## Signature / Usage

(excerpt: event handling only; the source's branches for shortcuts and modal submissions are left out)

```python
import os
from slack_sdk.web import WebClient
from slack_sdk.socket_mode import SocketModeClient
from slack_sdk.socket_mode.response import SocketModeResponse
from slack_sdk.socket_mode.request import SocketModeRequest

client = SocketModeClient(
    app_token=os.environ.get("SLACK_APP_TOKEN"),
    web_client=WebClient(token=os.environ.get("SLACK_BOT_TOKEN"))
)

def process(client: SocketModeClient, req: SocketModeRequest):
    if req.type == "events_api":
        # Acknowledge the request anyway
        response = SocketModeResponse(envelope_id=req.envelope_id)
        client.send_socket_mode_response(response)

        if req.payload["event"]["type"] == "message" \
            and req.payload["event"].get("subtype") is None:
            client.web_client.reactions_add(
                name="eyes",
                channel=req.payload["event"]["channel"],
                timestamp=req.payload["event"]["ts"],
            )

client.socket_mode_request_listeners.append(process)
client.connect()
from threading import Event
Event().wait()
```

### asyncio

(excerpt: acknowledgement only, using asyncio; the reaction call is left out)

```python
import asyncio
import os
from slack_sdk.web.async_client import AsyncWebClient
from slack_sdk.socket_mode.aiohttp import SocketModeClient

async def main():
    from slack_sdk.socket_mode.response import SocketModeResponse
    from slack_sdk.socket_mode.request import SocketModeRequest

    client = SocketModeClient(
        app_token=os.environ.get("SLACK_APP_TOKEN"),
        web_client=AsyncWebClient(token=os.environ.get("SLACK_BOT_TOKEN"))
    )

    async def process(client: SocketModeClient, req: SocketModeRequest):
        if req.type == "events_api":
            response = SocketModeResponse(envelope_id=req.envelope_id)
            await client.send_socket_mode_response(response)

    client.socket_mode_request_listeners.append(process)
    await client.connect()
    await asyncio.sleep(float("inf"))

asyncio.run(main())
```

## Options / Props

| Import `SocketModeClient` from | Library | Model |
| --- | --- | --- |
| `slack_sdk.socket_mode` | Built-in | Threaded |
| `slack_sdk.socket_mode.websocket_client` | `websocket_client` | Threaded |
| `slack_sdk.socket_mode.aiohttp` | `aiohttp` | asyncio |
| `slack_sdk.socket_mode.websockets` | `websockets` | asyncio |

| App setting | Value used by the source example |
| --- | --- |
| App-level token (`xapp-`) | Scope `connections:write` |
| Socket Mode | Enabled |
| Bot event | `message.im` (needs Event Subscriptions on, plus the App Home Messages Tab enabled for user messages) |
| Bot scopes | `reactions:write` for the reaction, `im:history` to receive `message.im`; reinstall the app after adding scopes |

## Notes

- Corrected from the official docs: the setup steps name only `reactions:write`, but the [`message.im`](https://docs.slack.dev/reference/events/message.im) event needs `im:history`.
- The app-level token only opens the connection; Web API calls use the bot token through `web_client`.
- The excerpts answer only `events_api` requests. Before you enable shortcuts, slash commands or modals, add branches that acknowledge `interactive` and `slash_commands` requests, or those time out.
- Acknowledge every request by sending a `SocketModeResponse` with its `envelope_id`. `req.type` is for example `events_api` or `interactive`.
- asyncio variants require `AsyncWebClient` and async listeners.
- Module reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/socket_mode](https://docs.slack.dev/tools/python-slack-sdk/reference/socket_mode).

## Related

- [Modals](./web-client-modals.md)
- [Using Socket Mode](https://docs.slack.dev/apis/events-api/using-socket-mode)
