---
source: https://docs.slack.dev/reference/methods/admin.users.unsupportedVersions.export
---

# admin.users.unsupportedVersions.export

Requests an export, as a zipped CSV file, of workspace members who use unsupported software.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.unsupportedVersions.export
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.unsupportedVersions.export` |
| JavaScript (Bolt) | `app.client.admin.users.unsupportedVersions.export` |
| Python (Bolt) | `app.client.admin_users_unsupportedVersions_export` |
| Java (Bolt) | `app.client().adminUsersUnsupportedVersionsExport` |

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
| User token scopes | `admin.users:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `date_sessions_started` | integer | no | — | Unix timestamp from which to search user sessions; defaults to six months ago. |
| `date_end_of_support` | integer | no | — | Unix timestamp of a past or upcoming end-of-support date. If omitted, every announced end-of-support cycle is included. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `could_not_export` | The export couldn't be started for some reason. |
| `invalid_auth` | The authentication token is invalid. |
| `invalid_team_id` | An invalid team ID was passed. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_an_admin` | Allowed only for org owners/admins, or workspace owners/admins on Enterprise+. |
| `not_an_enterprise` | Only enterprise organizations are supported. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- Generation can take a while, so the file is produced offline and delivered through Slack rather than in the API response.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
