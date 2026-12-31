---
source: https://docs.slack.dev/tools/node-slack-sdk/legacy/interactive-messages
---

# @slack/interactive-messages (end of life)

Legacy adapter for actions, options requests, modals and shortcuts; EOL since May 31st, 2021.

## Signature / Usage

```javascript
const { createMessageAdapter } = require('@slack/interactive-messages');
const slackSigningSecret = process.env.SLACK_SIGNING_SECRET;
const slackInteractions = createMessageAdapter(slackSigningSecret);
```

```javascript
slackInteractions.action({ actionId: 'new_order' }, (payload, respond) => { /* ... */ });
```

```javascript
slackInteractions.options({ within: 'dialog', callbackId: 'model_name' }, (payload) => { /* ... */ });
```

## Options / Props

| Method | Handles |
| --- | --- |
| `action(constraints, handler)` | Block, message, dialog and attachment actions; handler gets `payload`, `respond` |
| `options(constraints, handler)` | Dynamic menu option requests (needs an **Options Load URL**) |
| `viewSubmission(constraints, handler)` | Modal submit; may return a `response_action` or errors |
| `viewClosed(constraints, handler)` | Modal close (view opened with `notify_on_close: true`); return nothing |
| `shortcut(constraints, handler)` | Global shortcuts (message shortcuts use `action`) |

| Constraint | Type | Applies to |
| --- | --- | --- |
| `callbackId` | `string` or `RegExp` | all methods |
| `blockId`, `actionId` | `string` or `RegExp` | `action`, `options` |
| `type` | block element type, `message_action`, `dialog_submission`, `button`, `select`, `shortcut` | `action`, `shortcut` |
| `within` | `block_actions`, `interactive_message`, `dialog` | `options` |
| `unfurl` | `boolean` | `action` |
| `viewId` | `string` | view methods |
| `externalId` | `string` or `RegExp` | view methods |

| Adapter option | Default | Description |
| --- | --- | --- |
| `syncResponseTimeout` | 2500 ms | Wait for a handler's promise (Slack allows 3 seconds) |
| `lateResponseFallbackEnabled` | enabled | Sends late values to `response_url`; `false` turns it off adapter-wide, affecting dialog submissions and options requests too; defer with `respond()` instead |

## Notes

- Removed from the project; migrate to Bolt for JavaScript (`@slack/bolt`).
- A plain string or `RegExp` constraint means `callbackId`.
- `respond()` can be used up to 5 times within 30 minutes.
- Return nothing for block and message actions.
- Default path is `/slack/actions`; with Express, mount before any body parser or requests fail with `500`.
- Debug with `DEBUG=@slack/interactive-messages:*`, not in production.
- Corrected from the official docs: the source table gives the `type` value `message_actions`; it is `message_action` (the source's own sample, and the [shortcuts payload reference](https://docs.slack.dev/reference/interaction-payloads/shortcuts-interaction-payload)).

## Related

- [Events API adapter](./events-api.md)
- [Migration](./migration.md)
