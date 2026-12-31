---
source: https://docs.slack.dev/tools/python-slack-sdk/webhook
---

# Webhook client

`WebhookClient` posts to an incoming webhook URL or to a payload's `response_url`.

## Signature / Usage

Adapted (not in the official docs): the webhook URL is read from an environment variable.

```python
import os
from slack_sdk.webhook import WebhookClient

url = os.environ["SLACK_WEBHOOK_URL"]
webhook = WebhookClient(url)

response = webhook.send(text="Hello!")
assert response.status_code == 200
assert response.body == "ok"
```

### Reply through response_url

(excerpt: the body of a Flask request handler; `signature_verifier` is a `SignatureVerifier`, `request` and `make_response` come from Flask, and `WebhookClient` is imported as above)

```python
if not signature_verifier.is_valid(
    body=request.get_data(),
    timestamp=request.headers.get("X-Slack-Request-Timestamp"),
    signature=request.headers.get("X-Slack-Signature")):
    return make_response("invalid request", 403)

if "command" in request.form \
    and request.form["command"] == "/reply-this":
    response_url = request.form["response_url"]
    text = request.form["text"]
    webhook = WebhookClient(response_url)
    response = webhook.send(text=f"You said '{text}'")
    return make_response("", 200)
```

### Async

```python
# requires: pip install aiohttp
from slack_sdk.webhook.async_client import AsyncWebhookClient

async def send_message_via_webhook(url: str):
    webhook = AsyncWebhookClient(url)
    response = await webhook.send(text="Hello!")
```

## Options / Props

| Name | Description |
| --- | --- |
| `url` | Webhook URL or `response_url` |
| `send(text=...)` | Message text; fallback text when `blocks` are sent |
| `send(blocks=...)` | Block Kit layout |
| `response.status_code`, `response.body` | `200` and `ok` on success |

## Notes

- A webhook URL posts to the channel it is bound to. Treat it as a secret and load it from configuration.
- Verify the request signature before using anything from the incoming request.
- Retries work as in the other clients: [Retry handlers](./retry-handlers.md).
- Module reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/webhook](https://docs.slack.dev/tools/python-slack-sdk/reference/webhook).

## Related

- [Messages and reactions](./web-client-messages.md)
- [Sending with incoming webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks)
