---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/socket-mode
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/socket_mode
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/socket_mode/builtin
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/socket_mode/websocket_client
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/socket_mode/aiohttp
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/socket_mode/websockets
  - https://docs.slack.dev/tools/bolt-python/tutorial/custom-steps-workflow-builder-new
---

# Socket Mode

Receive events over a WebSocket instead of a public endpoint.

## Signature / Usage

```python
import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

app = App(token=os.environ["SLACK_BOT_TOKEN"])

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    handler.start()
```

Async variant (aiohttp based by default):

Adapted (not in the official docs): `import os` is added.

```python
import os
from slack_bolt.app.async_app import AsyncApp
from slack_bolt.adapter.socket_mode.async_handler import AsyncSocketModeHandler

app = AsyncApp(token=os.environ["SLACK_BOT_TOKEN"])

async def main():
    handler = AsyncSocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    await handler.start_async()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

## Options / Props

| Adapter module (`slack_bolt.adapter.socket_mode.`) | Library | Handler class |
| --- | --- | --- |
| `builtin` (recommended, default import) | `slack_sdk`, no extra dependency | `SocketModeHandler` |
| `websocket_client` | `websocket-client` | `SocketModeHandler` |
| `aiohttp` (asyncio) | `aiohttp` | `AsyncSocketModeHandler`, `SocketModeHandler` |
| `websockets` (asyncio) | `websockets` | `AsyncSocketModeHandler`, `SocketModeHandler` |

| Built-in `SocketModeHandler` argument | Default | Description |
| --- | --- | --- |
| `app` | required | Bolt `App` |
| `app_token` | `SLACK_APP_TOKEN` env | `xapp-` token |
| `logger` | app logger | Custom logger |
| `web_client` | `app.client` | Custom `WebClient` |
| `proxy` / `proxy_headers` | client proxy / `None` | HTTP proxy settings |
| `auto_reconnect_enabled` | `True` | Reconnect automatically |
| `trace_enabled` | `False` | Trace logging |
| `all_message_trace_enabled` | `False` | Trace every received message |
| `ping_pong_trace_enabled` | `False` | Trace ping-pong traffic |
| `ping_interval` | `10` | Ping-pong interval in seconds |
| `receive_buffer_size` | `1024` | Bytes per socket receive |
| `concurrency` | `10` | Thread pool size |

## Notes

- Corrected from the official docs: the async example calls `os.environ` without importing `os`.
- Introduced in Bolt for Python `1.2.0`; enable Socket Mode in app settings.
- Other variants differ: `websocket_client` adds `http_proxy_host`, `http_proxy_port`, `http_proxy_auth`, `proxy_type`; `aiohttp` `AsyncSocketModeHandler` takes `proxy`, `ping_interval`, `loop`.
- `AsyncSocketModeHandler` needs an `AsyncApp` with async middleware and listeners; the `aiohttp` and `websockets` modules also ship a `SocketModeHandler` that accepts a synchronous `App`.
- A custom-steps tutorial advises public HTTP Request URLs rather than Socket Mode in production.

## Related

- [Getting started](./getting-started.md)
- [Adapters](./adapters.md)
- [Async](./async.md)
