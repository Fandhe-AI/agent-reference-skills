---
source: https://docs.slack.dev/reference/methods/calls.end
---

# calls.end

Ends a Call.

## Signature / Usage

```http
POST https://slack.com/api/calls.end
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api calls.end` |
| JavaScript (Bolt) | `app.client.calls.end` |
| Python (Bolt) | `app.client.calls_end` |
| Java (Bolt) | `app.client().callsEnd` |

Example success response:

```json
{
	"ok": true,
	"error": "inactive_call"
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
| `duration` | integer | no | — | Call length in seconds. Example: `1800`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `inactive_call` | The Call has already been stopped. |
| `internal_error` | Ending the Call failed unexpectedly. |
| `invalid_call_id` | The Call ID is invalid. |
| `not_implemented` | The method has not been made publicly available yet. |

## Notes

- Part of the Calls API.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [calls methods](./README.md)
- [Scopes](../../scopes/README.md)
