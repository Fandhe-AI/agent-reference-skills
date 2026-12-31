---
source: https://docs.slack.dev/messaging/sending-and-scheduling-messages
---

# Scheduling messages

Queue a message with `post_at`, then list or delete pending ones.

## Signature / Usage

```py
    result = client.chat_scheduleMessage(
        channel=channel_id,
        text="Looking towards the future",
        post_at=schedule_timestamp
    )
```

Delete a pending one:

```py
    result = client.chat_deleteScheduledMessage(
        channel=channel_id,
        scheduled_message_id=message_id
    )
```

List response:

```json
{
    "ok": true,
    "scheduled_messages": [
        {
            "id": "YOUR_SCHEDULED_MESSAGE_ID",
            "channel_id": "YOUR_CHANNEL_ID",
            "post_at": 1551991428,
            "date_created": 1551891734
        }
    ],
    "response_metadata": {
        "next_cursor": ""
    }
}
```

## Options / Props

| Method | Parameters |
| --- | --- |
| `chat.scheduleMessage` | `channel`, `text`, `post_at` (Unix timestamp); returns `scheduled_message_id` |
| `chat.scheduledMessages.list` | Optional `channel`, `latest`, `oldest`; paginated |
| `chat.deleteScheduledMessage` | `channel`, `scheduled_message_id` |

## Notes

- Only the `chat:write` scope is needed (`channels:read` to look up channels).
- Schedule at most 120 days ahead.
- `oldest` must be less than `latest` when both are given.
- No update method exists for pending messages: delete and schedule again.
- Source inconsistency: the JavaScript and Python list samples pass a `latest` of `1551991429` with an `oldest` of `2661991427`, which violates that ordering.
- Source inconsistency: the Python schedule sample comments 9AM but builds 9:30, and the HTTP samples have trailing commas in their JSON bodies.

## Related

- [Sending messages](./sending-messages.md)
- [Modifying messages](./modifying-messages.md)
