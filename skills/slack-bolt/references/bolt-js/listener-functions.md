---
source: https://docs.slack.dev/tools/bolt-js/configurations
---

# Listener functions

Each kind of incoming Slack request has its own `App` method, which takes an identifier (or constraint object) followed by listener functions.

## Signature / Usage

```javascript
import { matchMessage } from '@slack/bolt';
app.message(matchMessage('hello'), async ({ message, logger }) => {
  // this function will now only execute if "hello" is present in the message
});
```

## Options / Props

Methods:

| Method | Handles |
| --- | --- |
| `app.event(eventType, fn)` | Events API events; the event must be subscribed in app settings |
| `app.message([pattern ,] fn)` | `message` events, optionally filtered by substring or `RegExp` |
| `app.action(actionId, fn)` | Block Kit element interactions matched by `action_id` |
| `app.shortcut(callbackId, fn)` | Global and message shortcuts (`string` or `RegExp`) |
| `app.view(callbackId, fn)` | `view_submission` and `view_closed` |
| `app.command(commandName, fn)` | Slash commands; the name starts with `/` |
| `app.options(actionId, fn)` | Option loading for external-data select menus |
| `app.step(workflowStep)` | Steps from apps (removed in v5) |

Constraint objects, passed in place of the identifier:

| Method | Keys | Notes |
| --- | --- | --- |
| `app.action` | `block_id`, `action_id`, `callback_id`, `type` | `callback_id` applies inside modals; `type` is `block_actions` or `interactive_message` |
| `app.shortcut` | `type`, `callback_id` | `type` is `shortcut` (global) or `message_action` (message) |
| `app.view` | `type`, `callback_id` | `type` is `view_closed` or `view_submission` |
| `app.options` | `block_id`, `action_id`, `callback_id` | `callback_id` only for elements in modals |

Listener arguments:

| Argument | Available in | Description |
| --- | --- | --- |
| `payload` | All | Unwrapped event data, a subset of `body`; also aliased as `message`, `event`, `action`, `shortcut`, `view`, `command`, `options` |
| `say` | `message`, `event`, `action`, `command` | Posts to the event's channel (needs a channel ID); string or message object; resolves to the `chat.postMessage` response |
| `ack` | `action`, `shortcut`, `view`, `command`, `options` | Required acknowledgement |
| `client` | All | `WebClient` using the token for this event (constructor token or `authorize` result) |
| `respond` | `action`, `shortcut`, `view`, `command` | Uses `response_url` if present; see Notes |
| `context` | All | Data about the event and app such as `botId`; middleware can extend it |
| `body` | All | Whole request, including `trigger_id` and `authorizations` |
| `logger` | All | App logger |

## Notes

- `respond` works for message shortcuts but not global shortcuts. In views it needs `response_url_enabled: true` on a conversations or channels select in a modal input block.
- Action elements inside an `input` block do not emit events.
- Listener middleware receives the same arguments plus `next()`, which must be called to continue.
- TypeScript types show the payload shape. If you log while debugging, print only field names or IDs: payloads can carry `token`, `response_url` and `trigger_id`.

## Related

- [Listener argument types](./api-listener-args.md)
- [Middleware](./middleware.md)
- [Acknowledging requests](./acknowledge.md)
