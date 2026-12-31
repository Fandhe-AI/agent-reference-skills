---
source: https://docs.slack.dev/enterprise-search/connection-reporting
---

# Enterprise Search connection reporting

Lets a search connector report each user's connect or disconnect state so Slack renders the UI.

## Signature / Usage

```mermaid
sequenceDiagram
    participant User
    participant App
    participant Slack as Slack API server
    User->>Slack: Clicks connect button
    Note over Slack: user_connection event is triggered
    Slack->>App: Sends payload
    App->>Slack: views.open
    Slack->>User: Displays guide for auth/connection flow
    User->>App: Completes the auth/connection flow
    App->>Slack: apps.user.connection.update
    Slack->>User: Updates display on relevant surfaces
```

## Options / Props

| Item | Role |
| --- | --- |
| `user_connection` event | `subtype` says connect or disconnect; handle both |
| `trigger_id` | In the event; opens the connect modal |
| `apps.user.connection.update` | Report every status change |

## Notes

- Without the update call, Slack assumes the user's status is unchanged.
- Apps that are not search connectors should use [standardized app authentication](../auth/standardized-auth.md).

## Related

- [Enterprise Search apps](./enterprise-search.md)
