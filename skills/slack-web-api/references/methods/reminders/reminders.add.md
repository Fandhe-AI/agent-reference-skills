---
source: https://docs.slack.dev/reference/methods/reminders.add
---

# reminders.add

Creates a reminder.

## Signature / Usage

```http
POST https://slack.com/api/reminders.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reminders.add` |
| JavaScript (Bolt) | `app.client.reminders.add` |
| Python (Bolt) | `app.client.reminders_add` |
| Java (Bolt) | `app.client().remindersAdd` |

Example success response:

```json
{
  "ok": true,
  "reminder": {
    "id": "Rm12345678",
    "creator": "U123ABC456",
    "user": "U123ABC456",
    "text": "eat a banana",
    "recurring": false,
    "time": 1602288000,
    "complete_ts": 0
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `reminders:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `text` | string | yes | — | Reminder content. Minimum length `1`. Example: `eat a banana`. |
| `time` | string | yes | — | When to remind: a Unix timestamp (up to five years ahead), seconds from now (within 24 hours), or natural language such as "in 15 minutes" or "every Thursday". May also be an integer. Minimum length `1`. Example: `1602288000`. |
| `user` | string | no | — | No longer supported: reminders cannot be set for other users. It used to name the recipient. Example: `U18888888`. |
| `team_id` | string | no | — | Encoded team ID, required with an org token. |
| `recurrence` | object | no | — | Repeat rule: `daily`, `weekly`, `monthly` or `yearly`. With `weekly`, weekdays may also be specified. Example: `{ "frequency": "weekly", "weekdays": ["monday", "wednesday", "friday"] }`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_add_bot` | Bots can't receive reminders. |
| `cannot_add_others` | Guests aren't able to set reminders for teammates. |
| `cannot_add_others_recurring` | Recurring reminders for other members aren't allowed. |
| `cannot_add_profile_only_user` | Profile-only users can't receive reminders. |
| `cannot_add_slackbot` | Slackbot can't receive reminders. |
| `cannot_parse` | The reminder time is unclear; give a complete description such as `tomorrow`, `next week`, `on Tuesday`, `at 3:30pm`, `in 5 minutes`, `20` or `1458678068`. |
| `missing_argument` | There is a missing argument. |
| `user_not_found` | That user cannot be found. |

## Notes

- Deprecated since March 2023.
- The usage text says reminders for other users can now be set only with a bot token, whereas the `user` argument says setting them for others is no longer supported, and the page lists no bot token scope.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reminders methods](./README.md)
- [Scopes](../../scopes/README.md)
