---
source:
  - https://docs.slack.dev/interactivity/handling-user-interaction
  - https://docs.slack.dev/interactivity
---

# Handling user interaction

How apps are invoked, how interaction payloads arrive, and how to acknowledge and respond.

## Signature / Usage

Payloads arrive as `application/x-www-form-urlencoded` POSTs to the Request URL; parse the `payload` parameter as JSON and branch on `type`. Reply with HTTP 200 within 3 seconds. Later messages go to the `response_url` as a JSON body.

In-channel reply (the default is ephemeral):

```json
{
    "text": "Oh hey, this is a fun message in a channel!",
    "response_type": "in_channel"
}
```

Threaded reply without overwriting the source:

```json
{
    "text": "Oh hey, this is a marvelous message in a thread!",
    "response_type": "in_channel",
    "replace_original": "false",
    "thread_ts": "1234567890"
}
```

Update the source message:

```json
{
    "replace_original": "true",
    "text": "Thanks for your request, we'll process it and get back to you."
}
```

Delete the source message:

```json
{
    "delete_original": "true"
}
```

## Options / Props

| Invocation | Kind |
| --- | --- |
| Scheduled interactions, external services (incoming webhooks), Events API events | Automatic |
| [Shortcuts](./shortcuts.md), [slash commands](./slash-commands.md), Block Kit components | User |

| Payload `type` | Source |
| --- | --- |
| `block_actions` | Block Kit interactive component |
| `shortcut`, `message_action` | Global and message shortcuts |
| `view_submission`, `view_closed` | Modal submitted or cancelled |

| Response | Limit |
| --- | --- |
| Acknowledgment (required) | HTTP 200 within 3 seconds, or the user sees an error |
| `response_url` messages | Up to 5 times within 30 minutes |
| `trigger_id` (modal) | Expires in 3 seconds (`trigger_expired`), single use (`trigger_exchanged`) |
| Asynchronous work | Any API call, for example `reactions.add` or a Home tab update |

## Notes

- Corrected from the official docs: the overview pages write `message_actions`, while the [shortcuts payload reference](https://docs.slack.dev/reference/interaction-payloads/shortcuts-interaction-payload) and its sample give the `type` of a message shortcut as `message_action`.
- Set up under **Interactivity & Shortcuts**: enable Interactivity and give a **Request URL** (also used for modal submissions). Distributed apps need HTTPS without self-signed certificates; single-workspace apps may use HTTP. **Options Load URL** serves external select menu options. Slash commands have their own Request URLs.
- Global shortcut payloads have no `response_url`; use a modal with a conversation select to [obtain one](./modals.md).
- `response_url` bypasses channel posting permissions. Past 30 minutes, post with the normal messaging APIs. GovSlack apps must use the `slack-gov.com` domain.
- An ephemeral message cannot become `in_channel`. Non-ephemeral messages can also be changed with `chat.update` or `chat.delete`.
- `replace_original` cannot modify the user's slash command message, and `delete_original` is not supported for slash commands.
- The source says `delete_original` must be the sole attribute, then says sending it with a new payload deletes the source and posts the new message.

## Related

- [Shortcuts](./shortcuts.md)
- [Slash commands](./slash-commands.md)
- [Modals](./modals.md)
- [Interaction payloads](https://docs.slack.dev/reference/interaction-payloads)
