---
source: https://docs.slack.dev/tools/python-slack-sdk/web
---

# Web client: AsyncWebClient, api_call and rate limits

Call the Web API with asyncio, invoke a method by name, and recover from HTTP 429.

## Signature / Usage

```python
import asyncio
import os
# requires: pip install aiohttp
from slack_sdk.web.async_client import AsyncWebClient
from slack_sdk.errors import SlackApiError

client = AsyncWebClient(token=os.environ['SLACK_API_TOKEN'])

async def post_message():
    try:
        response = await client.chat_postMessage(
            channel='#random',
            text="Hello world!"
        )
    except SlackApiError as e:
        print(f"Got an error: {e.response['error']}")

asyncio.run(post_message())
```

### Call a method by name

With the synchronous `WebClient`:

```python
import os
from slack_sdk import WebClient

client = WebClient(token=os.environ['SLACK_BOT_TOKEN'])
response = client.api_call(
    api_method='chat.postMessage',
    params={'channel': '#random','text': "Hello world!"}
)
```

### Wait for Retry-After

```python
import os
import time
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])

# Simple wrapper for sending a Slack message
def send_slack_message(channel, message):
    return client.chat_postMessage(
        channel=channel,
        text=message
    )

channel = "#random"
message = "Hello, from Python!"
try:
    response = send_slack_message(channel, message)
except SlackApiError as e:
    if e.response.status_code == 429:
        # The `Retry-After` header will tell you how long to wait before retrying
        delay = int(e.response.headers['Retry-After'])
        print(f"Rate limited. Retrying in {delay} seconds")
        time.sleep(delay)
        response = send_slack_message(channel, message)
    else:
        # other errors
        raise e
```

## Options / Props

| Name | Description |
| --- | --- |
| `AsyncWebClient` | Async client; needs the optional `aiohttp` package |
| `api_call(api_method=...)` | For methods the SDK does not wrap yet |
| `e.response["error"]` | Error code such as `invalid_auth` or `channel_not_found` |
| `e.response.headers['Retry-After']` | Seconds to wait after a 429 |

## Notes

- Message posting is limited to about one per second per channel; short bursts are tolerated, sustained excess is rate limited. Other methods have their own [limits](https://docs.slack.dev/apis/web-api/rate-limits).
- Since v3.9.0, `RateLimitErrorRetryHandler` handles the retry for you; see [Retry handlers](./retry-handlers.md).
- Class reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/web](https://docs.slack.dev/tools/python-slack-sdk/reference/web).

## Related

- [Retry handlers](./retry-handlers.md)
- [Messages and reactions](./web-client-messages.md)
