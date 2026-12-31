---
source: https://docs.slack.dev/reference/methods/rtm.connect
---

# rtm.connect

Starts a Real Time Messaging (RTM) session.

## Signature / Usage

```http
GET https://slack.com/api/rtm.connect
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api rtm.connect` |
| JavaScript (Bolt) | `app.client.rtm.connect` |
| Python (Bolt) | `app.client.rtm_connect` |
| Java (Bolt) | `app.client().rtmConnect` |

Example success response:

```json
{
  "ok": true,
  "self": {
    "id": "U4X318ZMZ",
    "name": "robotoverlord"
  },
  "team": {
    "domain": "slackdemo",
    "id": "T2U81E2FP",
    "name": "SlackDemo"
  },
  "url": "wss://..."
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `batch_presence_aware` | boolean | no | — | Deliver presence in batches via subscription. Turning it on changes the shape of `presence_change` events. Example: `1`. |
| `presence_sub` | boolean | no | — | Send presence events only for subscriptions you request. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `migration_in_progress` | The team is moving between servers; see the `team_migration_started` event. |

## Notes

- Returns a WebSocket `url` valid for only 30 seconds, so connect right away.
- Also returns brief `self` (`id`, `name`) and `team` (`id`, `name`, `domain`, plus `enterprise_id` for Enterprise organizations) data. Use `conversations.list`, `users.list` and `team.info` for the fuller picture.
- New Slack apps cannot use any RTM API method. Socket Mode is the better choice for most applications.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [rtm methods](./README.md)
- [Scopes](../../scopes/README.md)
