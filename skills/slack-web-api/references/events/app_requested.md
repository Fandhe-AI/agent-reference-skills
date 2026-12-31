---
source: https://docs.slack.dev/reference/events/app_requested
---

# app_requested

Fires when a user requests to install an app.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "app_requested",
        "app_request": {
            "id": "1234",
            "app": {
                "id": "A5678",
                "name": "Brent's app",
                "description": "They're good apps, Bront.",
                "help_url": "brontsapp.com",
                "privacy_policy_url": "brontsapp.com",
                "app_homepage_url": "brontsapp.com",
                "app_directory_url": "https://slack.slack.com/apps/A102ARD7Y",
                "is_granular_bot_app": true,
                "is_app_directory_approved": true,
                "is_internal": false,
                "additional_info": "none"
            },
            "previous_resolution": {
                "status": "approved",
                "scopes": [
                    {
                        "name": "app_requested",
                        "description": "allows this app to listen for app install requests",
                        "is_sensitive": false,
                        "token_type": "user",
                        "is_optional": true,
                        "is_approved": false
                    }
                ]
            },
            "user": {
                "id": "U1234",
                "name": "Bront",
                "email": "bront@brent.com"
            },
            "team": {
                "id": "T1234",
                "name": "Brant App Team",
                "domain": "brantappteam"
            },
            "enterprise": null,
            "scopes": [
                {
                    "name": "app_requested",
                    "description": "allows this app to listen for app install requests",
                    "is_sensitive": false,
                    "token_type": "user",
                    "is_optional": true,
                    "is_approved": false
                }
            ],
            "message": "none",
            "manager_app_id": "A12345678"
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

- `app` describes the requested app; its `help_url`, `privacy_policy_url`, `app_homepage_url` and `app_directory_url` link to more details. `user` is an object describing the requester (ID in `user.id`); `scopes` are what the app asks for.
- `previous_resolution` shows an earlier approve or restrict decision in the org; it is absent if the install was never requested before.
- `team` is an object describing the team the approval would cover (ID in `team.id`), `null` meaning the whole enterprise. A non-null `enterprise` indicates enterprise-wide approval.
- `message` is an optional message from the app.
- `manager_app_id` is the manager app's ID when that app provisioned the requested one.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
