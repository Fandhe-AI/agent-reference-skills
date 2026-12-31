---
source: https://docs.slack.dev/reference/methods/admin.audit.anomaly.allow.updateItem
---

# admin.audit.anomaly.allow.updateItem

Lets Enterprise org admins write or replace the configured allow list of IP blocks and ASNs.

## Signature / Usage

```http
POST https://slack.com/api/admin.audit.anomaly.allow.updateItem
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.audit.anomaly.allow.updateItem` |
| JavaScript (Bolt) | `app.client.admin.audit.anomaly.allow.updateItem` |
| Python (Bolt) | `app.client.admin_audit_anomaly_allow_updateItem` |
| Java (Bolt) | `app.client().adminAuditAnomalyAllowUpdateItem` |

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
| User token scopes | `admin` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `trusted_cidr` | array | no | — | Allow list of IPv4 addresses, in CIDR notation, for the Enterprise organization configuration. |
| `trusted_asns` | array | no | — | Allow list of Autonomous System Numbers (ASNs) for the Enterprise organization configuration. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `endpoint_unavailable` | The endpoint cannot be reached at the moment. |
| `insufficient_permissions` | Only org Owners and Admins can use this method. |
| `invalid_field_or_data` | An attempt was made to write an invalid field or data to the team config. |
| `not_an_admin` | Only workspace owners and Admins may use this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `team_is_restricted` | The token is for a workspace inside an Enterprise organization; use an org-level token instead. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |
| `unable_to_process_post_request` | The POST request was malformed. |
| `unsupported_action_describe` | The specified describe action is not supported. |
| `unsupported_action_put` | The specified put action is not supported. |

## Notes

- Each write overwrites earlier entries. When adding ranges or ASNs, resend all existing ones too, or they are lost.
- `token` is required and must be a session token (`xoxc-` or `xoxp-`). An `xoxp-` token must be created by an org admin with the `admin` user scope, and the app must be installed at org level.
- Optional `trusted_asns` is a list of integer ASNs; optional `trusted_cidr` is a list of IP strings in CIDR notation.
- Corrected from the official docs: the usage text writes `trusted_cidrs` (and its sample request `trusted_asn`), while the argument list defines `trusted_cidr` and `trusted_asns`.
- The JSON response has `ok`: `true` for a successful write, `false` for an unsuccessful write that is not an error.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.audit methods](./README.md)
- [Scopes](../../scopes/README.md)
