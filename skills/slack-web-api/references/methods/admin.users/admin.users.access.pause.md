---
source: https://docs.slack.dev/reference/methods/admin.users.access.pause
---

# admin.users.access.pause

Pauses organization-wide access for up to 1,000 frontline members. Success only means the request was queued, not completed.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.access.pause
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.access.pause` |
| JavaScript (Bolt) | `app.client.admin.users.access.pause` |
| Python (Bolt) | `app.client.admin_users_access_pause` |
| Java (Bolt) | `app.client().adminUsersAccessPause` |

Example success response:

```json
{
  "ok": true,
  "invalid_users": []
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.users:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user_ids` | array | yes | — | 1 to 1000 IDs of frontline members in the authenticated org. Valid ones are queued; rejected ones are returned in `invalid_users`. |
| `reason` | string | no | — | Optional reason for the access change, up to 300 characters. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_for_all_users` | Nothing was queued because no user was valid; `invalid_users` gives the rejected IDs with reasons. |
| `failed_for_some_users` | Valid users were queued and others rejected; `invalid_users` gives IDs and reasons, so fix and resend only those. |
| `failed_job_enqueue` | Queuing the access change failed; retry. |
| `feature_not_enabled` | This organization does not have frontline access management enabled. |
| `restricted_action` | The action is limited to organization admins and owners. |

## Notes

- Needs an org-level token of an org admin or owner with `admin.users:write`; targets must be frontline members of that organization.
- Mixed input: valid users are queued and the response is `ok: false`, `failed_for_some_users`, with `invalid_users` giving each `user_id` and `reason`. Retry only those after fixing them.
- All valid gives `ok: true` with `invalid_users: []`; none valid gives `failed_for_all_users` and nothing is queued. Authentication or queueing errors also queue nothing.
- Processing is asynchronous and job failures are not reported in the response.
- Sessions are not invalidated. Pausing an already-paused member keeps the original pause timestamp.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
