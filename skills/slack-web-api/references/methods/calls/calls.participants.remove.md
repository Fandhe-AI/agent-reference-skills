---
source: https://docs.slack.dev/reference/methods/calls.participants.remove
---

# calls.participants.remove

Registers participants removed from a Call.

## Signature / Usage

```http
POST https://slack.com/api/calls.participants.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api calls.participants.remove` |
| JavaScript (Bolt) | `app.client.calls.participants.remove` |
| Python (Bolt) | `app.client.calls_participants_remove` |
| Java (Bolt) | `app.client().callsParticipantsRemove` |

Example success response:

```json
{
	"ok": true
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
| `users` | array | yes | — | Users to remove from the Call's participants. Example: `[{"slack_id": "U1H77"}, {"external_id": "54321678", "display_name": "External User", "avatar_url": "https://example.com/users/avatar1234.jpg"}]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_users` | At least one of the users isn't in the Call. |
| `inactive_call` | The Call has already ended. |
| `internal_error` | Removing Call participants raised an unexpected exception. |
| `invalid_call_id` | The given Call was not found. |
| `missing_argument` | A required argument was omitted. |
| `not_implemented` | The method is unavailable. |
| `user_not_found` | At least one of the given users was not found. |

## Notes

- Part of the Calls API.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [calls methods](./README.md)
- [Scopes](../../scopes/README.md)
