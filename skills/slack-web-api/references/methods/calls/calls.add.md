---
source: https://docs.slack.dev/reference/methods/calls.add
---

# calls.add

Registers a new Call.

## Signature / Usage

```http
POST https://slack.com/api/calls.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api calls.add` |
| JavaScript (Bolt) | `app.client.calls.add` |
| Python (Bolt) | `app.client.calls_add` |
| Java (Bolt) | `app.client().callsAdd` |

Example success response:

```json
{
	"ok": true,
	"call": {
		"id": "R0E69JAIF",
		"date_start": 1562002086,
		"external_unique_id": "025169F6-E37A-4E62-BB54-7F93A0FC4C1F",
		"join_url": "https://example.com/calls/1234567890",
		"desktop_app_join_url": "callapp://join/1234567890",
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
| `external_unique_id` | string | yes | — | ID from the third-party Call provider, unique across all Calls of that service. Example: `025169F6-E37A-4E62-BB54-7F93A0FC4C1F`. |
| `join_url` | string | yes | — | URL a client needs to join the Call. Example: `https://example.com/calls/1234567890`. |
| `external_display_id` | string | no | — | Optional human-readable provider ID, displayed in the Call object. Example: `705-292-868`. |
| `desktop_app_join_url` | string | no | — | URL that available Slack clients use to try launching the third-party Call directly. Example: `callapp://join/1234567890`. |
| `date_start` | integer | no | — | Call start time as a Unix timestamp. Example: `1562002086`. |
| `title` | string | no | — | Name of the Call. Example: `Kimpossible sync up`. |
| `created_by` | string | no | — | Slack user ID of the Call's creator. Optional with a user token (defaults to its authed user); required otherwise. Example: `U1H77`. |
| `users` | array | no | — | Users to register as Call participants. Example: `[{"slack_id": "U1H77"}, {"external_id": "54321678", "display_name": "External User", "avatar_url": "https://example.com/users/avatar1234.jpg"}]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | Registering the Call failed unexpectedly. |
| `invalid_created_by` | The `created_by` user ID is not valid. |
| `invalid_start_time` | The start time value is not valid. |
| `not_authorized` | The given user may not create a Call in the channel. |
| `not_implemented` | The method is unavailable. |
| `user_not_found` | One of the specified users does not exist. |

## Notes

- Part of the Calls API. The returned Call `id` can be used to post the Call to a channel through a `chat.postMessage` block.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [calls methods](./README.md)
- [Scopes](../../scopes/README.md)
