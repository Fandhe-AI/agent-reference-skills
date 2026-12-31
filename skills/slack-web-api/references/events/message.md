---
source: https://docs.slack.dev/reference/events/message
---

# message

A message sent to a conversation; also the object returned by `conversations.history`.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "channel": "C123ABC456",
        "user": "U123ABC456",
        "text": "Hello world",
        "ts": "1355517523.000005",
        "channel_type": "channel"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | `channels:history`, `groups:history`, `im:history`, `mpim:history` |
| Delivered by | Events, RTM |

## Notes

- Events API: subscribe to `message.channels` (public channels only), `message.groups` (private), `message.im` or `message.mpim`; the received type is still `message`. Not every subtype is deliverable there.
- `channel` is the conversation ID, `user` the author ID, `text` the content, `ts` a timestamp unique per channel; `attachments` may hold attachment objects. Edited messages gain `edited` (editor ID and time); the original text is unavailable.
- A `subtype` may be present (e.g. channel join); clients can handle each one specifically or just show the text. `reply_broadcast` is no longer served; `thread_broadcast` covers thread replies broadcast to a channel.
- Hidden subtypes (such as edit and delete records) belong to history but should not be shown; they never appear as `latest` on channel, group or im objects, nor in `conversations.history`.
- `is_starred` is present and true only if the caller starred it; `pinned_to` lists channels where it is pinned. In `reactions`, `count` is the true total while `users` may be truncated, though it always includes the authenticated user if they reacted.
- Apps subscribed to `app_context_changed` also receive `app_context`, describing what the user was viewing when sending the message.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
