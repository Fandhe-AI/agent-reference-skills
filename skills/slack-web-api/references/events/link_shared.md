---
source: https://docs.slack.dev/reference/events/link_shared
---

# link_shared

Fires when a link matching one of your app's registered URL domains is typed or posted.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "link_shared",
        "channel": "C123ABC456",
        "is_bot_user_member": true,
        "is_unfurl_refresh": true,
        "user": "U123ABC456",
        "message_ts": "123456789.9875",
        "unfurl_id": "C123456.123456789.987501.1b90fa1278528ce6e2f6c5c2bfa1abc9a41d57d02b29d173f40399c9ffdecf4b",
        "thread_ts": "123456621.1855",
        "source": "conversations_history",
        "links": [
            {
                "domain": "example.com",
                "url": "https://example.com/12345"
            },
            {
                "domain": "example.com",
                "url": "https://example.com/67890"
            },
            {
                "domain": "another-example.com",
                "url": "https://yet.another-example.com/v/abcde"
            }
        ],
        "user_locale": "en-US"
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
| Required scopes | `links:read` |
| Delivered by | Events |

## Notes

- Delivered both while the link sits in the composer and when it is posted; Enterprise organizations get no composer-preview events. Messages posted by classic apps and your app's own messages do not trigger it.
- `source` is `composer` or `conversations_history` (sent message). `unfurl_id` identifies the link; pass it with `source` to `chat.unfurl`. Neither field is present within an Enterprise organization.
- `message_ts` and `channel` always work with `chat.unfurl`. For composer events they are not ordinary timestamps or channel IDs, and other API methods fail with them.
- `thread_ts` appears only for links shared in a thread. `is_bot_user_member` says whether the app's bot user is in the conversation.
- `user_locale` is the user's Slack locale, usable when building blocks or metadata for `chat.unfurl`.
- `is_unfurl_refresh` set to `true` marks a new event raised because a user asked to refresh an existing Work Object unfurl, not to create the first one.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
