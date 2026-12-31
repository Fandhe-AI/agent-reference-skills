---
source:
  - https://docs.slack.dev/tools/node-slack-sdk/webhook
  - https://docs.slack.dev/tools/python-slack-sdk/webhook
  - https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
---

# Incoming webhook notifications

Post a notification to a channel with `@slack/webhook` in Node.js or `WebhookClient` in Python.

Node.js, from <https://docs.slack.dev/tools/node-slack-sdk/webhook>:

```shell
npm install @slack/webhook
```

```javascript
const { IncomingWebhook } = require('@slack/webhook');
const url = process.env.SLACK_WEBHOOK_URL;

const webhook = new IncomingWebhook(url);

// Send the notification
(async () => {
  await webhook.send({
    text: 'I\'ve got news for you...',
  });
})();
```

Python, from <https://docs.slack.dev/tools/python-slack-sdk/webhook>:

Adapted (not in the official docs): the webhook URL is a placeholder.

```python
from slack_sdk.webhook import WebhookClient
url = "https://hooks.slack.com/services/your-webhook-path"
webhook = WebhookClient(url)

response = webhook.send(text="Hello!")
assert response.status_code == 200
assert response.body == "ok"
```

## Notes

- To get the URL, turn on Incoming Webhooks in the app settings, choose Add New Webhook to Workspace and pick a channel; the app needs the `incoming-webhook` scope.
- Set the Node.js `SLACK_WEBHOOK_URL` variable to that URL, and replace the Python placeholder with it without committing the value.
- The webhook URL contains a secret. Do not share it online, including through public repositories.
- `IncomingWebhook` does not retry unless you pass `retryConfig`.
- By default, `WebhookClient` enables only `ConnectionErrorRetryHandler`. Add `RateLimitErrorRetryHandler` to retry on HTTP 429.
