---
source: https://docs.slack.dev/reference/methods/slackbot.skills.update
---

# slackbot.skills.update

Edits the instructions or metadata of a Slackbot skill.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skills.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skills.update` |
| JavaScript (Bolt) | `app.client.slackbot.skills.update` |
| Python (Bolt) | `app.client.slackbot_skills_update` |
| Java (Bolt) | `app.client().slackbotSkillsUpdate` |

Example success response:

```json
{
  "ok": true,
  "skill": {
    "id": "F0123ABCD",
    "type": "canvas",
    "display_name": "Daily priorities",
    "name": null,
    "description": "Reviews information from Slack and your calendar to suggest priorities for the day.",
    "category": "productivity",
    "example_prompt": "Run {skill} for today",
    "instructions": null,
    "visibility": "anyone_can_view",
    "is_official": true,
    "access": "write",
    "mcp_servers": [
      {
        "service_type": "app",
        "app_id": "A0123ABCD",
        "server_id": "Amcp0456EFGH",
        "display_name": "Google Calendar",
        "is_available": true
      }
    ],
    "usage_count": 1840,
    "library_count": 312,
    "creator_id": "U0123ABCD",
    "date_created": 1790000000,
    "date_updated": 1790100000,
    "permalink": "https://example.slack.com/docs/T0123ABCD/F0123ABCD"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `skills:write` |
| User token scopes | `skills:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `skill_id` | string | yes | — | ID of the skill to edit (1 to 255 characters). |
| `display_name` | string | no | — | Readable label, 1 to 255 characters. |
| `instructions` | string | no | — | Markdown replacing the whole document (non-empty). |
| `description` | string | no | — | When Slackbot should use the skill, up to 400 characters; an empty string clears it. |
| `category` | string | no | — | One of the skill categories; an empty string clears it. Values: `communication`, `customer_support`, `data_and_analytics`, `engineering`, `product_management`, `productivity`, `professional_development`, `project_management`, `sales`, `system`, `team_management`, `other`. |
| `example_prompt` | string | no | — | Up to 200 characters, `{skill}` allowed; an empty string clears it. |
| `mcp_servers` | array | no | — | Apps required by the skill; overwrites the full list, and `[]` empties it. |
| `custom_category_id` | string | no | — | ID of an existing custom category in the caller's organization (1 to 64 characters), replacing the current category. Custom categories must be enabled for the caller. Not allowed with `category`; omit both to keep the category. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_editing_failed` | Saving the skill's display name or instructions failed. |
| `canvas_editing_locked` | The skill is being edited by another request; retry. |
| `category_inactive` | `category` names a built-in category disabled by org admins; choose an active one, resend the skill's current one, or leave `category` out. |
| `custom_category_not_found` | The custom category isn't in the caller's organization, custom categories are off for the caller, or the skill is another organization's. |
| `description_too_long` | `description` exceeds 400 characters. |
| `display_name_too_long` | `display_name` exceeds 255 characters. |
| `example_prompt_too_long` | `example_prompt` exceeds 200 characters. |
| `feature_not_enabled` | The Skills API is off for this organization. |
| `instructions_too_large` | `instructions` exceeds 500,000 bytes. |
| `internal_error` | Saving the skill's metadata failed; retry. |
| `invalid_arguments` | Arguments are invalid, e.g. `category` and `custom_category_id` were both sent. |
| `invalid_category` | `category` does not match any skill category. |
| `mcp_server_not_found` | Some declared apps don't exist or are unavailable to the caller; see `invalid_mcp_servers`. |
| `method_not_supported_for_skill_type` | Changes are limited to canvas skills. |
| `restricted_action` | The caller may not modify this skill. |
| `skill_not_found` | The skill does not exist or is not visible to the caller. |
| `too_many_mcp_servers` | The request declares a larger number of apps than the caller is able to enable at once. |

## Notes

- Only arguments that are sent change. `instructions` overwrites the entire document and `mcp_servers` the entire list.
- Comparable unchanged values are skipped, though markdown normalization may still rewrite the instructions.
- A failure midway can leave a partial update; retrying the identical request is safe.
- A bot token is permission-checked as the bot, without the installer's file access or admin rights.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
