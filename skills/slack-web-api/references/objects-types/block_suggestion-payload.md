---
source: https://docs.slack.dev/reference/interaction-payloads/block_suggestion-payload
---

# block_suggestion payload

Delivered when a user uses an external data source select menu, so your app can return options.

## Signature / Usage

Enterprise org example, message source (verification token and message omitted):

```json
{
    "type": "block_suggestion",
    "user": {
        "id": "ABCDE6789",
        "username": "harry-potter",
        "name": "harry-potter",
        "team_id": "ENT4567"
    },
    "container": {
        "type": "message",
        "message_ts": "1628851405.000300",
        "channel_id": "CHAN56789",
        "is_ephemeral": false
    },
    "api_app_id": "APP876543",
    "action_id": "location_select-action",
    "block_id": "bK6",
    "value": "test",
    "team": {
        "id": "ENT4567",
        "domain": "my-workspace",
        "enterprise_id": "ENT123789",
        "enterprise_name": "my-enterprise"
    },
    "enterprise": {
        "id": "ENT123789",
        "name": "my-enterprise"
    },
    "is_enterprise_install": false,
    "channel": {
        "id": "CHAN56789",
        "name": "channel-team-01"
    }
}
```

## Options / Props

| Property | Sent to | Required | Description |
| --- | --- | --- | --- |
| `user` | Both | Required | Initiating user; on Enterprise orgs `user.team_id` is the `E` org ID, not a `T` team ID |
| `team` | Both | Required | Originating workspace; on Enterprise may include `enterprise_id`, `enterprise_name` |
| `api_app_id` | Both | Required | App ID, e.g. A123456 |
| `block_id` | Both | Required | Block holding the component |
| `action_id` | Both | Required | Component identifier |
| `value` | Both | Required | Text typed into the menu |
| `function_data` | Functions | Required | Function execution that generated the block |
| `bot_access_token` | Functions | Required | Just-in-time workflow token |
| `enterprise` | Both | Optional | Org, for org installs or workspace installs on an org |
| `channel` | Both | Optional | Originating channel |
| `message` | Both | Optional | Source message |
| `view` | Both | Optional | Source view |

## Notes

- "Sent to" refers to functions (Deno Slack SDK apps) versus other apps.
- Return at most 100 options or option groups.
- Which properties arrive can differ between modal, message and Home tab sources.

## Related

- [Interaction payloads overview](./interaction-payloads.md)
- [Select menu element](https://docs.slack.dev/reference/block-kit/block-elements/select-menu-element)
- [Handling user interaction](https://docs.slack.dev/interactivity/handling-user-interaction#payloads)
