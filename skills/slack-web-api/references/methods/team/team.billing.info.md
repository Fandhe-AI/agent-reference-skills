---
source: https://docs.slack.dev/reference/methods/team.billing.info
---

# team.billing.info

Returns which billing plan a workspace is on.

## Signature / Usage

```http
POST https://slack.com/api/team.billing.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.billing.info` |
| JavaScript (Bolt) | `app.client.team.billing.info` |
| Python (Bolt) | `app.client.team_billing_info` |
| Java (Bolt) | `app.client().teamBillingInfo` |

Example success response:

```json
{
  "ok": true,
  "plan": "free"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `team.billing:read` |
| User token scopes | `team.billing:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_auth` | The supplied token is invalid. |
| `invalid_team` | No team is associated with the authed token. |

## Notes

- The `plan` key is one of `free`, `std` (Pro), `plus` (Business+), `enterprise` or `compliance` (Enterprise Compliance Select), useful for tailoring features by plan.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
