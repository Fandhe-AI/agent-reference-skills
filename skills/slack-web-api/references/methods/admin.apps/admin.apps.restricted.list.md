---
source: https://docs.slack.dev/reference/methods/admin.apps.restricted.list
---

# admin.apps.restricted.list

Lists apps restricted from installation for an organization or workspace.

## Signature / Usage

```http
GET https://slack.com/api/admin.apps.restricted.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.restricted.list` |
| JavaScript (Bolt) | `app.client.admin.apps.restricted.list` |
| Python (Bolt) | `app.client.admin_apps_restricted_list` |
| Java (Bolt) | `app.client().adminAppsRestrictedList` |

Example success response:

```json
{
  "ok": true,
  "restricted_apps": [
    {
      "app": {
        "id": "A0FDLP8M2L",
        "name": "My Test App",
        "description": "A fun test app for Slack",
        "help_url": "https://example.com",
        "privacy_policy_url": "https://example.com",
        "app_homepage_url": "https://example.com",
        "app_directory_url": "https://myteam.enterprise.slack.com/apps/A0FDLP8M2L-my-test-app",
        "is_app_directory_approved": true,
        "is_internal": false,
        "developer_type": "third_party",
        "socket_mode_enabled": false,
        "icons": {
          "image_32": "https://143326534038rl8788_eb57dbc818daa4ba15d6_32.png",
          "image_36": "https://143326534038rl8788_eb57dbc818daa4ba15d6_36.png",
          "image_48": "https://143326534038rl8788_eb57dbc818daa4ba15d6_48.png",
          "image_64": "https://143326534038rl8788_eb57dbc818daa4ba15d6_64.png",
          "image_72": "https://143326534038rl8788_eb57dbc818daa4ba15d6_72.png",
          "image_96": "https://143326534038rl8788_eb57dbc818daa4ba15d6_96.png",
          "image_128": "https://4332653438rl87808_eb57dbc818daa4ba15d6_128.png",
          "image_192": "https://4332653438rl87808_eb57dbc818daa4ba15d6_192.png",
          "image_512": "https://4332653438rl87808_eb57dbc818daa4ba15d6_512.png",
          "image_1024": "https://1433265338rl878408_eb57dbc818daa4ba15d6_1024.png",
          "image_original": "https://143338rl8782653408_eb57dbc818daa4ba15d6_original.png"
        },
        "additional_info": ""
      },
      "scopes": [
        {
          "name": "files:write:user",
          "description": "Upload, edit, and delete files on the user‟s behalf",
          "is_sensitive": true,
          "token_type": "user"
        }
      ],
      "date_updated": 1574296721,
      "last_resolved_by": {
        "actor_id": "W0G82LMFD",
        "actor_type": "user"
      }
    }
  ],
  "response_metadata": {
    "next_cursor": ""
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `limit` | integer | no | `100` | Maximum items to return, from 1 to 1000 inclusive. Example: `100`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `5c3e53d5`. |
| `team_id` | — | no | — | The `team_id` value. Example: `T0HFE6EBT`. |
| `enterprise_id` | — | no | — | The `enterprise_id` value. Example: `E0AS553RN`. |
| `certified` | boolean | no | — | Restrict results to certified apps only; when false, certified apps are excluded. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_management_app_not_installed_on_org` | An org-level install of the app management app is required. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_actor` | The `actor_id` is neither a valid user nor application. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `not_allowed` | This user may not access the method. |
| `not_an_admin` | Limited to owners and admins of the org or workspace. |
| `restricted_action` | The user lacks permission for the method. |
| `team_not_found` | The team ID was not found. |
| `too_many_teams_provided` | Only one of `team_id` and `enterprise_id` is accepted. |

## Notes

- `enterprise_id` and `team_id` are mutually exclusive: the former returns the org-wide list, the latter the list for that workspace.
- Each app has a `developer_type`: `internal` (built within this org or workspace), `third_party` (for example Slack Marketplace apps) or `slack`.
- Needs an `admin.*` scope (see `admin.apps:read`), requested by an Enterprise org admin or owner and installed on the entire org, not a workspace.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- Corrected from the official docs: the usage text describes the results of `enterprise_id` and `team_id` as approved apps; this method lists restricted ones.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
