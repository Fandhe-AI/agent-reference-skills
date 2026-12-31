---
source: https://docs.slack.dev/messaging/modifying-messages
---

# Modifying messages

Update with `chat.update` and delete with `chat.delete`, or use `response_url` for interactive messages.

## Signature / Usage

```py
    result = client.chat_delete(
        channel=channel_id,
        ts=message_id
    )
```

## Options / Props

| Token used for `chat.delete` | What it can delete |
| --- | --- |
| Standard user token | Messages posted by that user or as the app |
| Workspace Admin user token | Most messages in the workspace |
| Bot token | Messages posted by that bot user or as the app |

## Notes

- `chat.update` applies only to messages posted by the token's authenticated user (including as the app); `channel` identifies the message and cannot move it. See [valid message types](https://docs.slack.dev/reference/methods/chat.update).
- Ephemeral messages can be neither updated nor deleted with these two methods; use the interaction's `response_url`, which also works for non-ephemeral ones.
- `chat.delete` follows the [same permissions](https://docs.slack.dev/messaging/sending-and-scheduling-messages) as sending.
- The `(edited)` label shows only on human edits; messages with a `bot_id` never show it.
- Deleting a parent keeps its replies, with a placeholder for the removed message.

## Related

- [Interactive messages](./interactive-messages.md)
- [Sending messages](./sending-messages.md)
