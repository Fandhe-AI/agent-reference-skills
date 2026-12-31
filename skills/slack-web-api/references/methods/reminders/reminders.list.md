---
source: https://docs.slack.dev/reference/methods/reminders.list
---

# reminders.list

Lists every reminder created by or for a user.

## Signature / Usage

```http
GET https://slack.com/api/reminders.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reminders.list` |
| JavaScript (Bolt) | `app.client.reminders.list` |
| Python (Bolt) | `app.client.reminders_list` |
| Java (Bolt) | `app.client().remindersList` |

Example success response:

```json
	{
		"ok": true,
		"reminders": [
			{
				"id": "Rm12345678",
				"creator": "U18888888",
				"user": "U18888888",
				"text": "eat a banana",
				"recurring": false,
				"time": 1458678068,
				"complete_ts": 0
			},
			{
				"id": "Rm23456789",
				"creator": "U18888888",
				"user": "U18888888",
				"text": "drink water",
				"recurring": true
			}
		]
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
| `team_id` | string | no | — | Encoded team ID, required when an org token is used. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_argument` | There is a missing argument. |

## Notes

- Deprecated since March 2023.
- Recurring reminders lack `time` and `complete_ts`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reminders methods](./README.md)
- [Scopes](../../scopes/README.md)
