---
source: https://docs.slack.dev/reference/methods/calls.update
---

# calls.update

Updates information about a Call.

## Signature / Usage

```http
POST https://slack.com/api/calls.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api calls.update` |
| JavaScript (Bolt) | `app.client.calls.update` |
| Python (Bolt) | `app.client.calls_update` |
| Java (Bolt) | `app.client().callsUpdate` |

Example success response:

```json
{
	"ok": true,
	"call": {
		"id": "R0E69JAIF",
		"date_start": 1562002086,
		"external_unique_id": "025169F6-E37A-4E62-BB54-7F93A0FC4C1F",
		"join_url": "https://callmebeepme.com/calls/0987654321",
		"desktop_app_join_url": "callapp://join/0987654321",
		"external_display_id": "705-292-868",
		"title": "Kimpossible sync up",
		"users": [
			{
				"slack_id": "U0MQG83FD"
			},
			{
				"external_id": "54321678",
				"display_name": "Kim Possible",
				"avatar_url": "https://callmebeepme.com/users/avatar1234.jpg"
			}
		]
	}
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `calls:write` |
| User token scopes | `calls:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `id` | string | yes | — | Call `id` returned by `calls.add`. Example: `R0E69JAIF`. |
| `title` | string | no | — | Name of the Call. Example: `Kimpossible sync up call`. |
| `join_url` | string | no | — | URL a client needs to join the Call. Example: `https://example.com/calls/0987654321`. |
| `desktop_app_join_url` | string | no | — | URL that available Slack clients use to try launching the third-party Call directly. Example: `callapp://join/0987654321`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | Updating the Call info raised an unexpected exception. |
| `invalid_call_id` | The Call's `id` is invalid. |
| `not_implemented` | The method is unavailable. |

## Notes

- Part of the Calls API. Only `title`, `join_url` and `desktop_app_join_url` can be changed.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [calls methods](./README.md)
- [Scopes](../../scopes/README.md)
