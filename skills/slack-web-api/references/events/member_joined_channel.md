---
source: https://docs.slack.dev/reference/events/member_joined_channel
---

# member_joined_channel

Fires when a user joins a public channel, private channel or MPDM; two-person DMs are excluded.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "member_joined_channel",
        "user": "W123ABC456",
        "channel": "C123ABC456",
        "channel_type": "C",
        "team": "T123ABC456",
        "inviter": "U123456789",
        "enterprise": "E123456789"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "W123ABC456",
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
| Required scopes | `channels:read`, `groups:read`, `mpim:read` |
| Delivered by | Events, RTM |

## Notes

- Also triggered by creating a new channel. You must be a member of the conversation; bot users get it for channels they already belong to. Which channel types are delivered depends on the granted scopes (`channels:read` public, `groups:read` private).
- `user` is the joiner's ID, `channel` the public or private channel ID, `team` the joiner's workspace ID.
- `channel_type` is a single letter for the kind of channel. Private channels predating March 2021 have `G`-prefixed IDs, while newer public and private ones both start with `C`; use `conversations.info` to determine the type.
- `inviter` is blank or absent when the user joined manually, was added by default, or the channel was converted from public to private.
- `enterprise` is the joiner's org ID, blank if their team is not in an Enterprise organization.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
