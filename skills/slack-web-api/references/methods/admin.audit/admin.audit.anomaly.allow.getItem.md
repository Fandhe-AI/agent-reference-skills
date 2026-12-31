---
source: https://docs.slack.dev/reference/methods/admin.audit.anomaly.allow.getItem
---

# admin.audit.anomaly.allow.getItem

Lets Enterprise org admins read the configured allow list of IP blocks and ASNs.

## Signature / Usage

```http
POST https://slack.com/api/admin.audit.anomaly.allow.getItem
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.audit.anomaly.allow.getItem` |
| JavaScript (Bolt) | `app.client.admin.audit.anomaly.allow.getItem` |
| Python (Bolt) | `app.client.admin_audit_anomaly_allow_getItem` |
| Java (Bolt) | `app.client().adminAuditAnomalyAllowGetItem` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `endpoint_unavailable` | The endpoint cannot be reached at the moment. |
| `insufficient_permissions` | Only org Owners and Admins can use this method. |
| `not_an_admin` | Only workspace owners and Admins may use this method. |
| `not_an_enterprise` | The user is not an admin of the enterprise. |
| `not_authed` | The auth token is invalid. |
| `team_is_restricted` | The token is for a workspace inside an Enterprise organization; use an org-level token instead. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |
| `unsupported_action_describe` | The action you specified is not supported (describe). |
| `unsupported_action_put` | The action you specified is not supported (put). |

## Notes

- `token` is required and must be a session token (`xoxc-` or `xoxp-`).
- An `xoxp-` token has to be created by an org admin and carry the `admin` user scope.
- The app that uses the token must be installed at the org level.
- The usage text's sample response carries `trusted_cidr` (CIDR strings) and `trusted_asns` (integers).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.audit methods](./README.md)
- [Scopes](../../scopes/README.md)
