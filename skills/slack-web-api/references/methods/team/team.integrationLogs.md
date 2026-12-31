---
source: https://docs.slack.dev/reference/methods/team.integrationLogs
---

# team.integrationLogs

Returns a team's integration activity logs, such as additions, changes and removals.

## Signature / Usage

```http
GET https://slack.com/api/team.integrationLogs
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.integrationLogs` |
| JavaScript (Bolt) | `app.client.team.integrationLogs` |
| Python (Bolt) | `app.client.team_integrationLogs` |
| Java (Bolt) | `app.client().teamIntegrationLogs` |

Example success response:

```json
	{
		"ok": true,
		"logs": [
			{
				"service_id": 1234567890,
				"service_type": "Google Calendar",
				"user_id": "U1234ABCD",
				"user_name": "Johnny",
				"channel": "C1234567890",
				"date": "1392163200",
				"change_type": "enabled",
				"scope": "incoming-webhook"
			},
			{
				"app_id": "2345678901",
				"app_type": "Johnny App",
				"user_id": "U2345BCDE",
				"user_name": "Billy",
				"date": "1392163201",
				"change_type": "added",
				"scope": "chat:write:user,channels:read"
			},
			{
				"service_id": "3456789012",
				"service_type": "Airbrake",
				"user_id": "U3456CDEF",
				"user_name": "Joey",
				"channel": "C1234567890",
				"date": "1392163202",
				"change_type": "disabled",
				"reason": "user",
				"scope": "incoming-webhook"
			}
		],
		"paging": {
				"count": 3,
				"total": 3,
				"page": 1,
				"pages": 1
		}
	}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | no | — | Only logs for this Slack app; all by default. |
| `change_type` | string | no | — | Only logs of this change type: `added`, `removed`, `enabled`, `disabled` or `updated`; all by default. Values: `added`, `removed`, `enabled`, `disabled`, `updated`. Example: `added`. |
| `count` | string | no | `100` | Count value used for paging. |
| `page` | string | no | `1` | Page number used for paging. |
| `service_id` | string | no | — | Only logs for this service; all by default. |
| `team_id` | string | no | — | Encoded ID of the team whose logs to fetch; required with an org token. |
| `user` | string | no | — | Only logs from this user's actions; all by default. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | An internal error occurred. |
| `missing_argument` | A required argument was omitted. |

## Notes

- Admin-only. `team_id` only applies to org-level tokens; passing it gives `invalid_auth` if the org owner is not on that team.
- Service entries have `service_id` and `service_type`; API app entries have `app_id` and `app_type`.
- Change types: `added`, `removed`, `enabled`, `disabled`, `expanded`, `updated`. RSS entries also carry `rss_feed` `true`, `rss_feed_change_type`, `rss_feed_title` and `rss_feed_url`.
- `disabled` entries give a `reason`: `user`, `rate_limits`, `slack`, `errors`, `system` (e.g. channel archived), `admin` (e.g. user deleted), `api_decline` (API TOS declined) or `deauth`.
- Paging info reports `count`, `total`, `page` and `pages`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
