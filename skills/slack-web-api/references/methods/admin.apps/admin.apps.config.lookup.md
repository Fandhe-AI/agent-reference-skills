---
source: https://docs.slack.dev/reference/methods/admin.apps.config.lookup
---

# admin.apps.config.lookup

Looks up app configurations for connectors by app ID.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.config.lookup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.config.lookup` |
| JavaScript (Bolt) | `app.client.admin.apps.config.lookup` |
| Python (Bolt) | `app.client.admin_apps_config_lookup` |
| Java (Bolt) | `app.client().adminAppsConfigLookup` |

Example success response:

```json
{
  "ok": true,
  "configs": [
    {
      "app_id": "A123",
      "workflow_auth_strategy": "end_user_only",
      "rich_link_preview_type": "limited_details",
      "domain_restrictions": {
        "emails": [
          "my-corp.com",
          "yourcorp.com"
        ],
        "urls": [
          "mycorp.company.com",
          "mycorp2.company.com"
        ]
      }
    },
    {
      "app_id": "A456",
      "workflow_auth_strategy": "builder_choice",
      "rich_link_preview_type": "no_preview",
      "domain_restrictions": {
        "emails": [],
        "urls": []
      }
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_ids` | array | no | — | Array of app IDs (max 100) whose configs to fetch. Example: `A0A2R51A5,A0A2R51A6`. |
| `rich_link_preview_types` | array | no | — | Return apps with these rich link preview layouts. Values: `all_details`, `limited_details`, `no_preview`, `default_to_global_setting`. Example: `limited_details, no_preview`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_args` | Supply `app_ids` or `rich_link_preview_types`. |

## Notes

- With domain restrictions (email and instance URL), users can connect only external accounts from those domains or URLs; with builder auth restrictions, a workflow builder cannot delegate their auth to end-user workflow runs.
- Response `configs` entries include `app_id`, `workflow_auth_strategy` (`builder_choice`, `end_user_only`) and `domain_restrictions` (if set).
- `rich_link_preview_type` is the app-level preview override (`all_details`, `limited_details`, `no_preview`, `default_to_global_setting`), null when unset.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
