---
source: https://docs.slack.dev/reference/methods/admin.inviteRequests.approved.list
---

# admin.inviteRequests.approved.list

Lists workspace invite requests that have been approved.

## Signature / Usage

```http
POST https://slack.com/api/admin.inviteRequests.approved.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.inviteRequests.approved.list` |
| JavaScript (Bolt) | `app.client.admin.inviteRequests.approved.list` |
| Python (Bolt) | `app.client.admin_inviteRequests_approved_list` |
| Java (Bolt) | `app.client().adminInviteRequestsApprovedList` |

Example success response:

```text
    {
        "ok": true,
        "approved_requests": [
            [
                "invite_request": [
                    "id": "IrNKPK5TK3",
                    "email": "foo@example.com",
                    "date_created": "1616127454"
                    "requester_ids": [
                        "UNKPK5TJM"
                    ],
                    "channel_ids": [
                        "CNKPK5TJW",
                        "CNKPK5TJH"
                    ],
                    "invite_type": "full_member",
                    "real_name": null,
                    "date_expire": null,
                    "request_reason" null
                ],
                "approved_by": [
                    "actor_id": "UNKPK5TJB",
                    "actor_type": "user"
                ],
                "invite": [
                    "id": "INKPK5TK4",
                    "inviter_id": "UNKPK5TJM",
                    "email": "foo@example.com",
                    "date_created": 1616127724,
                    "date_resent": null,
                    "is_bouncing": false,
                    "invite_preferences": [
                        "is_restricted": false,
                        "is_ultra_restricted": false,
                        "date_expire": null,
                        "channel_ids": [
                            "CNKPK5TJW",
                            "CNKPK5TJH"
                        ],
                        "is_domain_matched": false,
                        "real_name": null
                    ],
                ],
            ],  
            [
                "invite_request": [
                    "id": "IrNKPK5TG3",
                    "email": "foo2@example.com",
                    "date_created": "161612723454"
                    "requester_ids": [
                        "UNKPK5TJK"
                    ],
                    "channel_ids": [
                        "CNKEK5TJS",
                        "CNKPK5TJG"
                    ],
                    "invite_type": "full_member",
                    "real_name": null,
                    "date_expire": null,
                    "request_reason" null
                ],
                "approved_by": [
                    "actor_id": "UNKPK5TJK",
                    "actor_type": "user"
                ],
                "invite": [
                    "id": "INKPK5TK4",
                    "inviter_id": "UNKPK5TJM",
                    "email": "foo2@example.com",
                    "date_created": 1616127726,
                    "date_resent": null,
                    "is_bouncing": false,
                    "invite_preferences": [
                        "is_restricted": false,
                        "is_ultra_restricted": false,
                        "date_expire": null,
                        "channel_ids": [
                            "CNKPK5TJW",
                            "CNKPK5TJH"
                        ],
                        "is_domain_matched": false,
                        "real_name": null
                    ],
                ],
            ],  
        ],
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
| `feature_not_enabled` | The Invite Requests Admin APIs feature is off. |
| `missing_scope` | The token lacks the needed scope. |
| `not_an_admin` | The token has no admin privileges. |
| `team_not_found` | The specified `team_id` matched nothing. |

## Notes

- With multiple workspaces in the Enterprise org, you must pass `team_id`.
- Uses an `admin.*` scope (see `admin.invites:read`); an Enterprise org admin or owner must request it and install the app org-wide.
- The official example is not valid JSON; it is shown unchanged and only illustrates the fields.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.inviteRequests methods](./README.md)
- [Scopes](../../scopes/README.md)
