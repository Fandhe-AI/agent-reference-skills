---
source: https://docs.slack.dev/reference/events/app_home_opened
---

# app_home_opened

Fires when a user enters your app's App Home.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "app_home_opened",
        "user": "U123ABC456",
        "channel": "D123ABC456",
        "event_ts": "1515449522000016",
        "tab": "home",
        "view": {
            "id": "V123ABC456",
            "team_id": "T123ABC456",
            "type": "home",
            "blocks": [
                "..."
            ],
            "private_metadata": "",
            "callback_id": "",
            "hash": "1231232323.12321312",
            "clear_on_close": false,
            "notify_on_close": false,
            "root_view_id": "V123ABC456",
            "app_id": "A123ABC456",
            "external_id": "",
            "app_installed_team_id": "T123ABC456",
            "bot_id": "B123ABC456"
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
| Delivered by | Events |

## Notes

- The app needs a configured and installed bot user. The event is sent on every visit, so check it is a first interaction before starting onboarding.
- `tab` names the opened tab, such as `messages` or `home`.
- For a Home tab that has had a view published at least once, `view` holds its current state, including `blocks` and metadata.
- Apps also subscribed to `app_context_changed` receive a `context` property describing what the user is viewing when they send a message.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
