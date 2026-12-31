---
source: https://docs.slack.dev/reference/events/team_domain_change
---

# team_domain_change

The workspace's domain was changed.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "team_domain_change",
        "url": "https://my.slack.com",
        "domain": "my",
        "team_id": "T1234"
    },
    "type": "event_callback",
    "authorizations": [
        {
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
| Required scopes | `team:read` |
| Delivered by | Events, RTM |

## Notes

- Sent to all connections in the workspace.
- Clients need no special handling: the old domain redirects until another workspace claims it. The event exists for Slack's web client, which has to reload.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
