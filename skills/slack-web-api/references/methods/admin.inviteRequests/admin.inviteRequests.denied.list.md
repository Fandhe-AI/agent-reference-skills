---
source: https://docs.slack.dev/reference/methods/admin.inviteRequests.denied.list
---

# admin.inviteRequests.denied.list

Lists workspace invite requests that have been denied.

## Signature / Usage

```http
POST https://slack.com/api/admin.inviteRequests.denied.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.inviteRequests.denied.list` |
| JavaScript (Bolt) | `app.client.admin.inviteRequests.denied.list` |
| Python (Bolt) | `app.client.admin_inviteRequests_denied_list` |
| Java (Bolt) | `app.client().adminInviteRequestsDeniedList` |

Example success response:

```json
{
    "ok": true,
    "denied_requests": [
        {
            "invite_request": {
                "id": "Ir0P0Z6SKD",
                "email": "example1@slack-corp.com",
                "date_created": 1569863763,
                "requester_ids": [
                    "W0GBAEJKD"
                ],
                "channel_ids": [
                    "C0GU730DQ",
                    "C0U9WES0Y"
                ],
                "is_restricted": false,
                "is_ultra_restricted": false,
                "real_name": "Example",
                "date_expire": null,
                "request_reason": null
            },
            "denied_by": {
                "actor_type": "app",
                "actor_id": "A00"
            }
        },
        {
            "invite_request": {
                "id": "Ir0GL738RY",
                "email": "example2@slack-corp.com",
                "date_created": 1564016487,
                "requester_ids": [
                    "W0GAAFJKD"
                ],
                "channel_ids": [
                    "G06LHQYCS",
                    "G0BMCEY2W",
                    "C0GLJ30DQ",
                    "C0U9RQS0Y"
                ],
                "is_restricted": false,
                "is_ultra_restricted": false,
                "real_name": "seesijkdswsss",
                "date_expire": null,
                "request_reason": null
            },
            "denied_by": {
                "actor_type": "user",
                "actor_id": "W0GAAUJKD"
            }
        }
    ],
    "response_metadata": {
        "next_cursor": "ZGF0ZV9jcmVhdGU6MTU2MTc0Nzc2Ng=="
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
| `team_id` | — | no | — | ID of the workspace where the requests were made. Example: `T0U9RERW4`. |
| `cursor` | string | no | — | Pass the `next_cursor` from the preceding response. Example: `5cweb43`. |
| `limit` | integer | no | `100` | Results per call, from 1 to 1000 inclusive. Example: `100`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | The Invite Request Admin APIs feature is off. |
| `missing_scope` | The token lacks the needed scope. |
| `not_an_admin` | The token has no admin privileges. |
| `team_not_found` | The specified `team_id` matched nothing. |

## Notes

- `team_id` is mandatory for Enterprise orgs that have several workspaces.
- Requires an `admin.*` scope (see `admin.invites:read`), granted through OAuth to an Enterprise org admin or owner installing on the entire org.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.inviteRequests methods](./README.md)
- [Scopes](../../scopes/README.md)
