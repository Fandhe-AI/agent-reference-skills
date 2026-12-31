---
source: https://docs.slack.dev/messaging/sending-and-scheduling-messages
---

# Sending messages

Post, reply, send ephemeral and stream messages with the Web API.

## Signature / Usage

Reply in a thread:

```py
    result = client.chat_postMessage(
        channel=channel_id,
        thread_ts=message_ts,
        text="Hello again :wave:"
        # You could also use a blocks[] array to send richer content
    )
```

Ephemeral message:

```py
    result = client.chat_postEphemeral(
        channel="C12345",
        user="U12345",
        text="Got it! Working on your request now."
        # You could also use a blocks[] array to send richer content
    )
```

## Options / Props

| Method / parameter | Purpose |
| --- | --- |
| `chat.postMessage` | Post to a conversation; response holds `ok`, `channel`, `ts` |
| `thread_ts` | Parent `ts`; the parent must not itself be a reply |
| `reply_broadcast` | `true` also shows the reply in the parent conversation |
| `username` | Override the author name |
| `icon_url` / `icon_emoji` | Override the avatar |
| `chat.postEphemeral` | Needs `channel` and `user` |
| `chat.startStream` / `chat.appendStream` / `chat.stopStream` | Stream a response progressively |
| `task_display_mode` (`chat.startStream`) | Task cards between text, or grouped in a plan block |
| `chunks` (streaming methods) | Create and update plan and task content |

Where `channel` / `user` come from:

| Trigger | Fields |
| --- | --- |
| Event handler | `event.channel`, `event.user` |
| Slash command | `command.channel_id`, `command.user_id` |
| Action or shortcut | `body.channel.id`, `body.user.id` |

## Notes

- Scopes: `chat:write` to post (also for ephemeral); `channels:read` to list public channels with `conversations.list`.
- Authenticate with `Authorization: Bearer` and the token.
- Publishing as another user, or changing name or icon, needs `chat:write.customize`, only in response to a user action and clearly signposted. `username` and `icon_*` work with `chat.postMessage` and `files.completeUploadExternal`.
- A user ID (`U...`) as `channel` posts in that user's DM with `USLACK`; use the DM ID (`D...`) for the DM with the app.
- A stream times out 10 minutes after starting. Use `chat.postMessage` for fast responses and long-running tasks.

## Related

- [Scheduling messages](./scheduling-messages.md)
- [Messaging overview](./messaging-overview.md)
- [Retrieving messages](./retrieving-messages.md)
