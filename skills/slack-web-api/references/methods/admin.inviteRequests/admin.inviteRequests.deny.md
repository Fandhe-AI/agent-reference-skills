---
source: https://docs.slack.dev/reference/methods/admin.inviteRequests.deny
---

# admin.inviteRequests.deny

Denies a request to invite someone to a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.inviteRequests.deny
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.inviteRequests.deny` |
| JavaScript (Bolt) | `app.client.admin.inviteRequests.deny` |
| Python (Bolt) | `app.client.admin_inviteRequests_deny` |
| Java (Bolt) | `app.client().adminInviteRequestsDeny` |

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
| Bot token scopes | — |
| User token scopes | `admin.invites:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `invite_request_id` | string | yes | — | ID of the invite request to deny. Example: `Ir1234`. |
| `team_id` | string | no | — | ID of the workspace where the request was made. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_processed` | The given `invite_request_id` was approved or denied earlier. |
| `feature_not_enabled` | The Invite Request Admin APIs feature is off. |
| `invalid_request` | The `invite_request_id` is not valid. |
| `missing_scope` | The token lacks the needed scope. |
| `not_an_admin` | The token has no admin privileges. |
| `team_not_found` | The specified `team_id` matched nothing. |

## Notes

- In a multi-workspace Enterprise org, `team_id` must be supplied.
- Needs an `admin.*` scope (see `admin.invites:write`), requested by an Enterprise org admin or owner with an org-wide (not workspace) install.
- Corrected from the official docs: the usage text says this method approves a request; it denies one.
- Corrected from the official docs: the description of `invite_request_id` says "approve", copied from the approving method.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.inviteRequests methods](./README.md)
- [Scopes](../../scopes/README.md)
