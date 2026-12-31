---
source: https://docs.slack.dev/reference/events/team_access_revoked
---

# team_access_revoked

Your org app lost access to a set of workspaces.

## Signature / Usage

Adapted (not in the official docs): the envelope nested inside `event` is merged into the outer one.

```json
{
    "token": "XXYYZZ",
    "team_id": null,
    "enterprise_id": "EXXXXX",
    "api_app_id": "AXXXX",
    "event": {
        "type": "team_access_revoked",
        "team_ids": [
            "T1XX3",
            "TXX34"
        ]
    },
    "type": "event_callback",
    "authorizations": [
        {
            "enterprise_id": "EXXXXX",
            "team_id": "T123ABC456",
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

- Delivered to organization-ready apps when the token can no longer reach a workspace in the organization, meaning the app was uninstalled from it.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.
- Corrected from the official docs: the sample puts a second envelope inside `event`; as with every Events API delivery, `type` and `team_ids` sit directly under `event`.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
