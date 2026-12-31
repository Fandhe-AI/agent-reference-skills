---
source: https://docs.slack.dev/apis/web-api/using-the-calls-api
---

# Calls API

Tell Slack about calls hosted by your own service so they appear natively; Slack does not place the call.

## Signature / Usage

Reply to the `response_url` when a user starts a call from the Call button:

```json
{
    "response_type":"call",
    "call_initiation_url":"https://join.call.com/123456",
    "desktop_protocol_call_initiation_url": "call://join&room_id=123456"
}
```

Share a registered call from a slash command with a `call` block:

```json
{
    "response_type": "in_channel",
    "text": "A new call was started by <name of call provider>",
    "blocks": [{
        "type": "call",
        "call_id": "R123"
    }]
}
```

A `users` entry identified by your own ID, for participant methods:

```json
[
    {
        "external_id": "54321678",
        "display_name": "Kim Possible",
        "avatar_url": "https://callmebeepme.com/users/avatar1234.jpg"
    }
]
```

## Options / Props

| Step | Method or event |
| --- | --- |
| Register (store the returned `id`) | `calls.add` |
| Post to a channel | `chat.postMessage` with a `call` block, or an `in_channel` slash command response |
| Unfurl a call link | `link_shared` event, then `calls.add` and `chat.unfurl` |
| Invitee rejects | `call_rejected` event (`call_id`, `user_id`, `channel_id`, `external_unique_id`) |
| Update `title`, `join_url`, `desktop_app_join_url` | `calls.update` |
| Participants | `calls.participants.add`, `calls.participants.remove` |
| Hang up | `calls.end` |

| Initiation response field | Description |
| --- | --- |
| `response_type` | `call`; the source's audio example uses `audio` |
| `call_initiation_url` | Required; opened for the initiating user |
| `desktop_protocol_call_initiation_url` | Optional desktop URL scheme; otherwise the browser is used |

## Notes

- Scopes: `calls:read` and `calls:write`.
- Non-partnered apps are started by a slash command. A slash command sends the usual command payload and needs no `response_url` reply.
- The Call button payload includes `response_url` and may include `type` (`audio` or `video`); respond within 3 seconds. Audio calls include a `phone_number`.
- Each `users` entry needs `slack_id`, `external_id` (your own unique ID), or both.
- Use the slash command response when the app cannot post to a private channel or DM.
- Subscribe to `link_shared` and `call_rejected`, then reinstall the app.
- The payload `token` is deprecated; verify requests with signing secrets.
- The source calls the initiation reply synchronous yet says to post it to `response_url`. Its two-element `users` sample has a trailing comma in the `slack_id` element (only the other element is shown here).

## Related

- [Web API basics](./web-api.md)
- [Events API](./events-api.md)
- [`calls.add`](https://docs.slack.dev/reference/methods/calls.add)
