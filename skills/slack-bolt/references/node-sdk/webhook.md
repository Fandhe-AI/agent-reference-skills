---
source: https://docs.slack.dev/tools/node-slack-sdk/webhook
---

# @slack/webhook

`IncomingWebhook` posts notifications to a channel; `WebhookTrigger` starts a Workflow Builder workflow.

## Signature / Usage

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

```javascript
const { WebhookTrigger } = require('@slack/webhook');
const url = process.env.SLACK_WEBHOOK_TRIGGER_URL;

const trigger = new WebhookTrigger(url);

(async () => {
  // Keys should match the variables your workflow expects
  await trigger.send({
    customer_name: 'Ada Lovelace',
    order_id: '1024',
  });
})();
```

Retries (opt-in):

```javascript
const { IncomingWebhook, retryPolicies } = require('@slack/webhook');
const url = process.env.SLACK_WEBHOOK_URL;

const webhook = new IncomingWebhook(url, {
  retryConfig: retryPolicies.fiveRetriesInFiveMinutes,
});
```

Proxy through a custom `fetch`:

```javascript
import { IncomingWebhook } from '@slack/webhook';
import { ProxyAgent } from 'undici';

const url = process.env.SLACK_WEBHOOK_URL;
const dispatcher = new ProxyAgent('http://corporate.proxy:8080');

const webhook = new IncomingWebhook(url, {
  fetch: (input, init) => globalThis.fetch(input, { ...init, dispatcher }),
});
```

## Options / Props

| Item | Description |
| --- | --- |
| Constructor 2nd argument | Default message arguments reused by every `send()` |
| `send(options)` | Returns a promise resolved once sent |
| `WebhookTrigger#send(payload)` | Optional flat, stringified JSON payload |
| `retryConfig` | Off by default; named `retryPolicies` or custom `retry` options |
| `fetch` | Custom transport |

## Notes

- The webhook URL is shown in the app configuration, or returned by [`oauth.v2.access`](https://docs.slack.dev/reference/methods/oauth.v2.access) on installs to other workspaces that request the `incoming-webhook` scope. Keep it secret.
- Only `5xx` and no-response network errors are retried. `4xx`, including `429`, fail at once.
- `NODE_USE_ENV_PROXY` needs Node.js v22.21.0, v24.0.0 or later; `http.setGlobalProxyFromEnv()` needs v24.14.0 or later.
- Error classes and the v8 change from `agent` to `fetch` are in [Migration](./migration.md).
- Corrected from the official docs: the source sets a default `icon_emoji`, but [app incoming webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks) cannot override the channel, username or icon.

## Related

- [Migration](./migration.md)
- [Incoming webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks)
