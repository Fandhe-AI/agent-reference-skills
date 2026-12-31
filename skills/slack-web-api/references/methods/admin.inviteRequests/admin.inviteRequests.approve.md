---
source: https://docs.slack.dev/reference/methods/admin.inviteRequests.approve
---

# admin.inviteRequests.approve

Approves a request to invite someone to a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.inviteRequests.approve
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.inviteRequests.approve` |
| JavaScript (Bolt) | `app.client.admin.inviteRequests.approve` |
| Python (Bolt) | `app.client.admin_inviteRequests_approve` |
| Java (Bolt) | `app.client().adminInviteRequestsApprove` |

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
| `invite_request_id` | string | yes | — | ID of the invite request to approve. Example: `Ir1234`. |
| `team_id` | string | no | — | ID of the workspace where the request was made. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_processed` | The given `invite_request_id` was approved or denied earlier. |
| `failed_to_send_invite` | Sending the invite itself (distinct from approving it) failed, possibly because the user is disabled, already on the team, or similar. |
| `feature_not_enabled` | This team does not have the Invite Request Admin APIs enabled. |
| `invalid_request` | The `invite_request_id` is not valid. |
| `missing_scope` | The token lacks the needed scope. |
| `not_an_admin` | The token has no admin privileges. |
| `team_not_found` | The specified `team_id` matched nothing. |

## Notes

- `team_id` is required when the Enterprise org has more than one workspace.
- Needs an `admin.*` scope (see `admin.invites:write`) via normal OAuth, requested by an Enterprise org admin or owner and installed on the whole org, not one workspace.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.inviteRequests methods](./README.md)
- [Scopes](../../scopes/README.md)
