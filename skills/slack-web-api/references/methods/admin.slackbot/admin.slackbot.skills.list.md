---
source: https://docs.slack.dev/reference/methods/admin.slackbot.skills.list
---

# admin.slackbot.skills.list

Lists metadata for the Slackbot skills owned by an Enterprise organization or standalone workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.slackbot.skills.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.slackbot.skills.list` |
| JavaScript (Bolt) | `app.client.admin.slackbot.skills.list` |
| Python (Bolt) | `app.client.admin_slackbot_skills_list` |
| Java (Bolt) | `app.client().adminSlackbotSkillsList` |

Example success response:

```json
{
  "ok": true,
  "skills": [
    {
      "id": "F0123ABCD",
      "display_name": "Daily priorities",
      "description": "Reviews information from Slack and your calendar to suggest priorities for the day.",
      "category": "productivity",
      "creator_id": "U0123ABCD",
      "date_created": 1790000000,
      "date_updated": 1790100000,
      "visibility": "invite_only",
      "is_official": false,
      "usage_count": 1840,
      "library_count": 312,
      "auto_enabled": {
        "permission_type": "named_entities",
        "usergroup_ids": [
          "S0123ABCD"
        ]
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
| User token scopes | `admin.skills:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `category` | string | no | — | Restricts results to a built-in category. Not allowed together with `custom_category_id`. Values: `communication`, `customer_support`, `data_and_analytics`, `engineering`, `product_management`, `productivity`, `professional_development`, `project_management`, `sales`, `system`, `team_management`, `other`. |
| `cursor` | string | no | — | Cursor for the next page; keep filters and sorting the same. Empty pages can occur while more remain, so continue until `next_cursor` is empty. Not a snapshot: results may move during traversal. Max length `4096`. |
| `limit` | integer | no | `100` | Maximum skills per page; fewer can come back even if more remain. |
| `creator_ids` | array | no | — | Limits results to skills made by these users (`U` or `W` IDs); at most `100`. |
| `publish_status` | string | no | `all` | Filters on whether the skill is published to the org catalog. Values: `all`, `published`, `unpublished`. |
| `auto_enabled_status` | string | no | `all` | Filters on org deployment (auto-enable), which is independent of publication. Values: `all`, `enabled`, `disabled`. |
| `sort` | string | no | `name` | Sort field applied to the whole inventory. Name sorting ignores case; for `date_updated`, unedited skills use their creation date. Values: `name`, `usage_count`, `date_updated`. |
| `sort_dir` | string | no | `asc` | Direction of the sort, with ties broken by file ID. Values: `asc`, `desc`. |
| `custom_category_id` | string | no | — | Restricts results to one of the organization's custom categories (1 to 64 characters). The caller needs custom categories enabled; not combinable with `category`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `custom_category_not_found` | The custom category isn't in the caller's organization, or the caller doesn't have custom categories enabled. |
| `feature_not_enabled` | The Skills API is off for this organization or workspace. |
| `internal_error` | A failed lookup left the page incomplete; retry with the same cursor. |
| `invalid_arguments` | Arguments are invalid, e.g. `category` and `custom_category_id` were both sent. |
| `invalid_category` | The category is not a supported skill category. |
| `invalid_cursor` | The cursor is malformed or was made for different filters, sorting, user or organization. |
| `restricted_action` | Requires an org admin or owner who has permission to manage skills. |

## Notes

- Caller: an org or standalone workspace admin or owner, or an org-scoped Skill Manager. Use a user token with `admin.skills:read` from an app installed on that org or workspace.
- Fields: `id`, `display_name`, `description`, `category`, `creator_id`, `date_created`, `date_updated`, `visibility`, `is_official`, `usage_count`, `library_count`, `auto_enabled`. No instructions, example prompts, apps or `access`; built-in skills and skill sets are excluded.
- Invite-only skills appear (metadata only), and being listed gives no access to the skill canvas. An unpublished skill can still be auto-enabled.
- `auto_enabled.permission_type` is `everyone`, `named_entities` or `no_one`; `usergroup_ids` holds active named groups of the org or its workspaces (no deleted or foreign-org ones) and is empty for `everyone` and `no_one`.
- Filter with `category`, `creator_ids`, `publish_status`, `auto_enabled_status`; order by `sort` (`name`, `usage_count`, `date_updated`) and `sort_dir`. Unedited skills have null `date_updated`. Search indexing is asynchronous and counts are approximate.
- `limit` is 1-200 (default 100). Each request reads at most one search page and filters it server-side, so results can be short or empty; follow `response_metadata.next_cursor` until empty with unchanged settings. Cursors are bound to the user and org or workspace; results are not a snapshot.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
