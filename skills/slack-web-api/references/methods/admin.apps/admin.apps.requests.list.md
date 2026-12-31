---
source: https://docs.slack.dev/reference/methods/admin.apps.requests.list
---

# admin.apps.requests.list

Lists app requests for a team or workspace.

## Signature / Usage

```http
GET https://slack.com/api/admin.apps.requests.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.requests.list` |
| JavaScript (Bolt) | `app.client.admin.apps.requests.list` |
| Python (Bolt) | `app.client.admin_apps_requests_list` |
| Java (Bolt) | `app.client().adminAppsRequestsList` |

Example success response:

```json
{
  "ok": true,
  "app_requests": [
    {
      "id": "Ar0XJGFLMLS",
      "app": {
        "id": "A061BL8RQ0",
        "name": "Test App",
        "description": "",
        "help_url": "",
        "privacy_policy_url": "https://testapp.com/privacy",
        "app_homepage_url": "",
        "app_directory_url": "https://acmecorp.slack.com/apps/A061BL8RQ0-test-app",
        "is_app_directory_approved": true,
        "is_internal": true,
        "developer_type": "internal",
        "socket_mode_enabled": false,
        "icons": {
          "image_32": "/cdn/157658203/img/testapp/service_32.png",
          "image_36": "/cdn/157658203/img/testapp/service_36.png",
          "image_48": "/cdn/157658203/img/testapp/service_48.png",
          "image_64": "/cdn/157658203/img/testapp/service_64.png",
          "image_72": "/cdn/157658203/img/testapp/service_72.png",
          "image_96": "/cdn/157658203/img/testapp/service_96.png",
          "image_128": "/cdn/157258203/img/testapp/service_128.png",
          "image_192": "/cdn/157258203/img/testapp/service_192.png",
          "image_512": "/cdn/15758203/img/testapp/service_512.png",
          "image_1024": "/cdn/15258203/img/testapp/service_1024.png"
        },
        "additional_info": ""
      },
      "previous_resolution": null,
      "user": {
        "id": "W08RA9G5HR",
        "name": "Jane Doe",
        "email": "janedoe@example.com"
      },
      "team": {
        "id": "T0M94LNUCR",
        "name": "Acme Corp",
        "domain": "acmecorp"
      },
      "scopes": [
        {
          "name": "incoming-webhook",
          "description": "Post messages to specific channels in Slack",
          "is_sensitive": false,
          "token_type": "user",
          "is_optional": true,
          "is_approved": false
        }
      ],
      "message": "Could you please install this app for me, it does everything I need.",
      "is_user_app_collaborator": false,
      "date_created": 1578956327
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
| `team_id` | — | no | — | The `team_id` value. |
| `enterprise_id` | — | no | — | The `enterprise_id` value. |
| `certified` | boolean | no | `false` | Include requests for certified apps. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_management_app_not_installed_on_org` | An org-level install of the app management app is required. |
| `enterprise_not_found` | No match was found for the enterprise ID. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_auth` | The token is invalid or the actor lacks access. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `invalid_scopes` | At least one scope is not a known OAuth scope. |
| `no_team_or_enterprise_provided` | Supply either a team ID or an enterprise ID. |
| `not_allowed` | This user may not access the method. |
| `not_an_admin` | The method is reserved for org owners and admins. |
| `restricted_action` | This team restricts the action. |
| `team_not_found` | The team ID was not found. |
| `too_many_teams_provided` | Send either `team_id` or `enterprise_id`, not both. |
| `user_is_restricted` | Only org owners, admins and integration managers can use this method. |

## Notes

- Returns only pending install requests, i.e. ones not yet approved or restricted.
- Needs an `admin.*` scope (see `admin.apps:read`), requested by an Enterprise org admin or owner and installed on the entire org, not a workspace.
- `team_id` is required if the Enterprise org has more than one workspace.
- `is_user_app_collaborator` on each request indicates whether the installer also collaborates on the app.
- `developer_type` shows origin: `internal` (built in this org or workspace), `third_party` (e.g. Slack Marketplace apps) or `slack`.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
