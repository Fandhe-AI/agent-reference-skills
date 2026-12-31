---
source: https://docs.slack.dev/reference/methods/admin.apps.approved.list
---

# admin.apps.approved.list

Lists approved apps for an organization or workspace.

## Signature / Usage

```http
GET https://slack.com/api/admin.apps.approved.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.approved.list` |
| JavaScript (Bolt) | `app.client.admin.apps.approved.list` |
| Python (Bolt) | `app.client.admin_apps_approved_list` |
| Java (Bolt) | `app.client().adminAppsApprovedList` |

Example success response:

```json
{
  "ok": true,
  "approved_apps": [
    {
      "app": {
        "id": "A0W7UKG8E",
        "name": "My Test App",
        "description": "test app",
        "help_url": "https://www.slack.com",
        "privacy_policy_url": "https://www.slack.com",
        "app_homepage_url": "https://www.slack.com",
        "app_directory_url": "https://myteam.enterprise.slack.com/apps/A0W7UKG8E-my-test-app",
        "is_app_directory_approved": false,
        "is_internal": false,
        "developer_type": "third_party",
        "socket_mode_enabled": false,
        "icons": {
          "image_32": "https://302674312496446w_2bd4ea1ad1f89a23c242_32.png",
          "image_36": "https://302674312496446w_2bd4ea1ad1f89a23c242_36.png",
          "image_48": "https://302674312496446w_2bd4ea1ad1f89a23c242_48.png",
          "image_64": "https://302674312496446w_2bd4ea1ad1f89a23c242_64.png",
          "image_72": "https://302674312496446w_2bd4ea1ad1f89a23c242_72.png",
          "image_96": "https://302674312496446w_2bd4ea1ad1f89a23c242_96.png",
          "image_128": "https://30267341249446w6_2bd4ea1ad1f89a23c242_128.png",
          "image_192": "https://30267431249446w6_2bd4ea1ad1f89a23c242_192.png",
          "image_512": "https://30267431249446w6_2bd4ea1ad1f89a23c242_512.png",
          "image_1024": "https://3026743124446w96_2bd4ea1ad1f89a23c242_1024.png",
          "image_original": "https://302674446w12496_2bd4ea1ad1f89a23c242_original.png"
        },
        "additional_info": ""
      },
      "scopes": [
        {
          "name": "bot",
          "description": "Add the ability for people to direct message or mention @my_test_app",
          "is_sensitive": true,
          "token_type": "bot"
        }
      ],
      "date_updated": 1574296707,
      "last_resolved_by": {
        "actor_id": "W0G82F4FD",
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
| `certified` | boolean | no | `false` | Restrict results to certified apps only; when false, certified apps are excluded. |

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

- `enterprise_id` returns org-wide approved apps, `team_id` returns those of one workspace; they cannot be combined.
- Needs an `admin.*` scope (see `admin.apps:read`), requested by an Enterprise org admin or owner and installed on the entire org, not a workspace.
- `developer_type` shows origin: `internal` (built in this org or workspace), `third_party` (e.g. Slack Marketplace apps) or `slack`.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
