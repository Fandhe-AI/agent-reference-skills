---
source: https://docs.slack.dev/reference/events/bot_added
---

# bot_added

Reports that an integration bot user was added to the workspace.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "bot_added",
        "bot": {
            "id": "B024BE7LH",
            "app_id": "A4H1JB4AZ",
            "name": "hugbot",
            "icons": {
                "image_48": "https://slack.com/path/to/hugbot_48.png"
            }
        }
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
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Goes to every connection in the workspace so clients can update their bot list.
- `app_id` is included when the bot belongs to a Slack app, naming that parent app.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
