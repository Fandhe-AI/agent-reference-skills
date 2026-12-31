---
source: https://docs.slack.dev/reference/methods/team.billableInfo
---

# team.billableInfo

Returns billing status information for users of a team.

## Signature / Usage

```http
GET https://slack.com/api/team.billableInfo
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.billableInfo` |
| JavaScript (Bolt) | `app.client.team.billableInfo` |
| Python (Bolt) | `app.client.team_billableInfo` |
| Java (Bolt) | `app.client().teamBillableInfo` |

Example success response:

```json
{
  "ok": true,
  "billable_info": {
    "U0632EWRW": {
      "billing_active": false
    },
    "U02UCPE1R": {
      "billing_active": true
    },
    "U02UEBSD2": {
      "billing_active": true
    }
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
| `cursor` | string | no | — | The previous response's `next_cursor` to get the next page; by default the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | — | Maximum items to return, 1 to 1000. Example: `20`. |
| `user` | string | no | — | Limits the result to one user; all users by default. |
| `team_id` | string | no | — | Encoded ID of the team to query; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `fatal_error` | A catastrophic server error prevented completing the operation. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `user_not_found` | The requested user cannot be located. |

## Notes

- Currently reports only whether each user is billed under Slack's Fair Billing policy (`billing_active`).
- `billing_active` is computed periodically, so it is the latest computed value and not real-time.
- `team_id` only applies to org-level tokens; passing it gives `invalid_auth` if the org owner is not on that team.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
