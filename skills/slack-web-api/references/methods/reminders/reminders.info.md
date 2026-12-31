---
source: https://docs.slack.dev/reference/methods/reminders.info
---

# reminders.info

Returns details about a reminder.

## Signature / Usage

```http
GET https://slack.com/api/reminders.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reminders.info` |
| JavaScript (Bolt) | `app.client.reminders.info` |
| Python (Bolt) | `app.client.reminders_info` |
| Java (Bolt) | `app.client().remindersInfo` |

Example success response:

```json
	{
		"ok": true,
		"reminder": {
			"id": "Rm12345678",
			"creator": "U18888888",
			"user": "U18888888",
			"text": "eat a banana",
			"recurring": false,
			"time": 1458678068,
			"complete_ts": 1458678200
		}
	}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `reminders:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `reminder` | string | yes | — | Reminder ID. Example: `Rm23456789`. |
| `team_id` | string | no | — | Encoded team ID, required when an org token is used. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_argument` | There is a missing argument. |
| `not_found` | The reminder was not found. |

## Notes

- Deprecated since March 2023.
- The `time` and `complete_ts` fields appear only on non-recurring reminders.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reminders methods](./README.md)
- [Scopes](../../scopes/README.md)
