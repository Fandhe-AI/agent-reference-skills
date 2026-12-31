---
source: https://docs.slack.dev/tools/bolt-python/concepts/async
---

# Async (AsyncApp)

`AsyncApp` is the asyncio counterpart of `App`; listeners are `async def` and utilities are awaited.

## Signature / Usage

```python
from slack_bolt.async_app import AsyncApp
app = AsyncApp()

@app.event("app_mention")
async def handle_mentions(event, client, say):  # async function
    api_response = await client.reactions_add(
        channel=event["channel"],
        timestamp=event["ts"],
        name="eyes",
    )
    await say("What's up?")

if __name__ == "__main__":
    app.start(3000)
```

Behind another web framework (Sanic):

```python
from sanic import Sanic
from sanic.request import Request
from slack_bolt.adapter.sanic import AsyncSlackRequestHandler

app_handler = AsyncSlackRequestHandler(app)
api = Sanic(name="awesome-slack-app")

@api.post("/slack/events")
async def endpoint(req: Request):
    return await app_handler.handle(req)
```

```bash
pip install slack_bolt sanic uvicorn
uvicorn async_app:api --reload --port 3000 --log-level debug
```

## Notes

- Install `aiohttp`; `AsyncApp` uses it for API calls, and `AsyncApp.start()` runs an AIOHTTP server.
- Socket Mode with async apps uses `AsyncSocketModeHandler` ([Socket Mode](./socket-mode.md)).
- The saved reference has no `AsyncApp` constructor page; see [App class](./app-class.md) for the synchronous arguments.

## Related

- [Adapters](./adapters.md)
- [Socket Mode](./socket-mode.md)
