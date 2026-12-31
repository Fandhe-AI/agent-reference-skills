---
source: https://docs.slack.dev/reference/methods/admin.inviteRequests.list
---

# admin.inviteRequests.list

Lists the pending requests to invite people to a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.inviteRequests.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.inviteRequests.list` |
| JavaScript (Bolt) | `app.client.admin.inviteRequests.list` |
| Python (Bolt) | `app.client.admin_inviteRequests_list` |
| Java (Bolt) | `app.client().adminInviteRequestsList` |

Example success response:

```json
    {
        "ok": true,
        "invite_requests": [
            {
                "id": "Ir558ULC1J",
                "email": "foobar@example.com",
                "date_created":1619700970,
                "requester_ids": [
                    "U558ULC10"
                ],
                "channel_ids": [
                    "C558ULC19",
                    "C558ULC0W"
                ],
                "invite_type": "full_member",
                "real_name":null,
                "date_expire":null,
                "request_reason":null
            }
        ],
        "response_metadata": {
            "next_cursor": "ZGF0ZV9jcmVhdGU6MTYxOTcwMDk3MA=="
        }
    }
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.invites:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | string | no | — | ID of the workspace where the requests were made. |
| `cursor` | string | no | — | The `next_cursor` value returned by the previous response. Example: `5cweb43`. |
| `limit` | integer | no | `100` | Results per call, from 1 to 1000 inclusive. Example: `100`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | The Invite Request Admin APIs feature is off. |
| `missing_scope` | The token lacks the needed scope. |
| `not_an_admin` | The token has no admin privileges. |
| `team_not_found` | The specified `team_id` matched nothing. |

## Notes

- Needs an `admin.*` scope (see `admin.invites:read`), requested by an Enterprise org admin or owner through OAuth, with the app installed org-wide rather than on one workspace.
- `team_id` is mandatory when the Enterprise organization has more than one workspace.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.inviteRequests methods](./README.md)
- [Scopes](../../scopes/README.md)
