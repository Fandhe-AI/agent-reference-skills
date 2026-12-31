---
source: https://docs.slack.dev/reference/events/user_connection_status_requested
---

# user_connection_status_requested

Slack asks your app whether a given user is connected to it.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "user_connection_status_requested",
        "user": "U123ABC456",
        "event_ts": "1764264284.841251"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "enterprise_id": null,
            "team_id": "T123ABC456",
            "user_id": "U987ZYX654",
            "is_bot": true,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 1764264284,
    "is_ext_shared_channel": false
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Sent when Slack has no connection record and cannot decide whether to show **Connect**. Acknowledge it, then report with `apps.user.connection.update` or `apps.user.connection.bulkUpdate`.
- Acknowledging alone is not enough: no **Connect** button appears for the user until a status is reported.
- Asked at most once per hour per user, so a missed reply can hide the button for up to an hour.
- Required subscription for apps using standardized app authentication. Not user-initiated, so there is no `subtype` or `trigger_id`.
- `type` is `user_connection_status_requested`, `user` is the ID being asked about, `event_ts` is when it was sent.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
