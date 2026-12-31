---
source: https://docs.slack.dev/reference/methods/admin.apps.permissions.list
---

# admin.apps.permissions.list

Returns an app's permission type and the entities granted access.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.permissions.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.permissions.list` |
| JavaScript (Bolt) | `app.client.admin.apps.permissions.list` |
| Python (Bolt) | `app.client.admin_apps_permissions_list` |
| Java (Bolt) | `app.client().adminAppsPermissionsList` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | Encoded app ID. Example: `A0000000001`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_not_found` | No such app exists. |
| `invalid_auth` | The authorization token is invalid. |
| `invalid_permission_type` | The permission type on the ACL is invalid. |
| `not_an_enterprise` | The feature requires an Enterprise Grid plan. |
| `restricted_action` | The user does not have rights to do this. |

## Notes

- Granted users and usergroups are included when the type is `named_entities`.
- Use `admin.apps.permissions.set` to change the type, `admin.apps.permissions.add` to grant and `admin.apps.permissions.remove` to revoke.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
