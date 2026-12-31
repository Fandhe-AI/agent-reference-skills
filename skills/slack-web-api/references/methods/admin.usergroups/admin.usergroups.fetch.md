---
source: https://docs.slack.dev/reference/methods/admin.usergroups.fetch
---

# admin.usergroups.fetch

Retrieves an org usergroup.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.fetch
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.fetch` |
| JavaScript (Bolt) | `app.client.admin.usergroups.fetch` |
| Python (Bolt) | `app.client.admin_usergroups_fetch` |
| Java (Bolt) | `app.client().adminUsergroupsFetch` |

Example success response:

```json
{
  "ok": true,
  "subteam": {
    "id": "S0604QSJC",
    "team_id": "E060RNRCZ",
    "enterprise_id": "E060RNRCZ",
    "is_subteam": true,
    "is_usergroup": true,
    "name": "Marketing Team",
    "description": "Marketing gurus, PR experts and product advocates.",
    "handle": "marketing-team",
    "is_external": false,
    "date_create": 1446746793,
    "date_update": 1446746793,
    "date_delete": 0,
    "auto_type": null,
    "auto_provision": false,
    "enterprise_subteam_id": "",
    "created_by": "U060R4BJ4",
    "updated_by": "U060R4BJ4",
    "deleted_by": null,
    "is_section": false,
    "is_editing_restricted": true,
    "is_membership_locked": true,
    "is_idp_group": false,
    "is_visible": true,
    "is_org_level": true,
    "teams": [
      "T060RNRCZ"
    ],
    "user_count": 2,
    "channel_count": 1
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.usergroups:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `id` | string | yes | — | Usergroup to retrieve. Example: `S0604QSJC`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `invalid_auth` | The given workspace does not belong to this organization. |
| `invalid_usergroup` | No usergroup has the given ID. |
| `not_an_admin` | Restricted to admins and owners of an Enterprise+ workspace. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The caller may not view this usergroup. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- Limited to Enterprise Grid organizations and Enterprise+ workspaces that have Admin API access.
- The result is the group's `subteam` object.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
