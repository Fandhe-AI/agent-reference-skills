---
source: https://docs.slack.dev/messaging/retrieving-messages
---

# Retrieving messages

Read history with `conversations.history` and threads with `conversations.replies`.

## Signature / Usage

Fetch one message by `ts`:

Adapted (not in the official docs): `latest` replaces `oldest`, and the returned `ts` is checked.

```py
    result = client.conversations_history(
        channel=conversation_id,
        inclusive=True,
        latest="1610144875.000600",
        limit=1
    )

    messages = result["messages"]
    if messages and messages[0]["ts"] == "1610144875.000600":
        message = messages[0]
```

Trimmed `conversations.replies` response showing a single reply (the full `messages` array starts with the parent, followed by replies):

```json
{
    "ok": true,
    "messages": [
        {
            "type": "message",
            "user": "U123ABC456",
            "text": "Let me recite what history teaches. History teaches.",
            "thread_ts": "1482960137.003543",
            "parent_user_id": "U123ABC456",
            "ts": "1483051909.018632"
        }
    ],
    "has_more": true,
    "response_metadata": {
        "next_cursor": "bmV4dF90czoxNDg0Njc4MjkwNTE3MDkx"
    }
}
```

## Options / Props

| Method | Scope noted in the guide | Purpose |
| --- | --- | --- |
| `conversations.list` | `channels:read` | Find a conversation `id` |
| `conversations.history` | `channels:history` | Messages and events of a conversation |
| `conversations.replies` | — | Parent and all replies, in any conversation type |

| Condition | Meaning |
| --- | --- |
| `thread_ts` present | Message belongs to a thread |
| `thread_ts` equals `ts` | Parent message |
| `thread_ts` differs from `ts` | Reply |

## Notes

- Corrected from the official docs: `conversations.history` returns the newest messages first, so `oldest` with `limit=1` yields the latest message of the channel; the [method page](https://docs.slack.dev/reference/methods/conversations.history) fetches one message with `latest`, `inclusive` and `limit=1`. If that message is gone, an older one comes back, hence the `ts` check.
- A `ts` looks like a Unix timestamp but is a message ID, unique within its conversation.
- Retrieved messages add fields such as `user` or `bot_id` to the publishing payload shape.
- A parent keeps `thread_ts` even after all replies are deleted.
- `conversations.history` returns 100 messages by default and is paginated.
- Messages also arrive in Events API payloads (e.g. `app_mention`), publish responses, slash command and action payloads, and interaction payloads.
- Without extra scopes an app sees only messages sent to it.
- See the [rate limit](https://docs.slack.dev/apis/web-api/rate-limits) rules for unlisted apps on history methods.

## Related

- [Messaging overview](./messaging-overview.md)
- [Sending messages](./sending-messages.md)
