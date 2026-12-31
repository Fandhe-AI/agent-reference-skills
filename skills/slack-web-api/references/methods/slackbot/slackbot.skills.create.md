---
source: https://docs.slack.dev/reference/methods/slackbot.skills.create
---

# slackbot.skills.create

Makes a new Slackbot skill from markdown, or converts a canvas owned by the caller into one.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skills.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skills.create` |
| JavaScript (Bolt) | `app.client.slackbot.skills.create` |
| Python (Bolt) | `app.client.slackbot_skills_create` |
| Java (Bolt) | `app.client().slackbotSkillsCreate` |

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
    "visibility": "invite_only",
    "is_official": false,
    "access": "owner",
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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `display_name` | string | yes | — | Readable label, 1 to 255 characters; need not be unique. |
| `instructions` | string | no | — | Skill body in markdown (non-empty). Provide either this or `canvas_id`, never both. |
| `canvas_id` | — | no | — | A canvas owned by the caller to convert into a skill. Provide either this or `instructions`, never both. |
| `description` | string | no | — | Describes when Slackbot should use the skill; up to 400 characters. |
| `category` | string | no | — | One of the skill categories. Values: `communication`, `customer_support`, `data_and_analytics`, `engineering`, `product_management`, `productivity`, `professional_development`, `project_management`, `sales`, `system`, `team_management`, `other`. |
| `example_prompt` | string | no | — | Sample prompt of up to 200 characters; `{skill}` in it turns into the skill mention. |
| `mcp_servers` | array | no | — | Apps the skill depends on, limited by the caller's MCP server limit. Listing an app does not grant access to it. |
| `custom_category_id` | string | no | — | ID of an existing custom category in the caller's organization (1 to 64 characters). Custom categories must be enabled for the caller; not usable together with `category`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `ai_excluded_file` | The canvas is unusable by Slackbot because it's excluded from Slack AI or its sensitivity label disallows Slackbot. |
| `already_a_skill` | This canvas is a skill already; change it with `slackbot.skills.update`. |
| `canvas_creation_failed` | Creating the skill's canvas failed. |
| `canvas_disabled_user_team` | The caller's team has canvases turned off. |
| `canvas_editing_locked` | The canvas is locked by another in-progress edit; retry. |
| `canvas_not_found` | Either there's no such canvas or the caller can't view it. |
| `category_inactive` | `category` names a built-in category disabled by org admins; choose an active one or leave `category` out. |
| `custom_category_not_found` | The custom category isn't in the caller's organization, custom categories are off for the caller, or the canvas is another organization's. |
| `description_too_long` | `description` exceeds 400 characters. |
| `display_name_too_long` | `display_name` exceeds 255 characters. |
| `example_prompt_too_long` | `example_prompt` exceeds 200 characters. |
| `feature_not_enabled` | The Skills API is off for this organization. |
| `free_teams_cannot_create_standalone_canvases` | Creating standalone canvases is not possible on free teams. |
| `instructions_too_large` | `instructions` exceeds 500,000 bytes. |
| `internal_error` | Saving the skill failed; retry. |
| `invalid_arguments` | Arguments are invalid, e.g. both or neither of `instructions` and `canvas_id`, or both `category` and `custom_category_id`. |
| `invalid_category` | `category` does not match any skill category. |
| `is_a_template` | A canvas template cannot be converted into a skill. |
| `mcp_server_not_found` | Some declared apps don't exist or are unavailable to the caller; see `invalid_mcp_servers`. |
| `not_canvas_owner` | Turning a canvas into a skill is reserved for its owner. |
| `restricted_action` | The caller may not author skills. |
| `too_many_mcp_servers` | The request declares a larger number of apps than the caller is able to enable at once. |

### Warnings

| Code | Meaning |
| --- | --- |
| `agent_skill_limit_reached` | The skill was created but not enabled for the token's agent, since the caller already has 100 (the maximum) enabled for it. |
| `agent_skill_not_enabled` | Skill creation worked but enabling it for the token's agent failed; retry using `slackbot.skills.library.add` with `app_id`. |
| `skill_enabled_for_other_agent` | The skill was created but not enabled for the token's agent, since the caller already has it on for another agent and only one is allowed. |

## Notes

- Exactly one of `instructions` or `canvas_id` is required. Not an upsert: keep the returned `skill.id` for later `slackbot.skills.update` calls, e.g. when deploying from CI.
- The skill goes into the caller's own library when possible and is not enabled for others. Share it by sharing its canvas; org admins can publish it with `admin.slackbot.skills.publish` and `admin.slackbot.skills.setAutoEnabled`.
- With a bot token the bot owns the skill and it lands in the bot's library; converting a canvas requires the bot to own it. The installer's ownership, file access and admin rights do not carry over.
- Where Slackbot access is restricted to chosen people or groups, grant the bot access separately; org-installed bots need workspace access as well.
- In `example_prompt`, `{skill}` is replaced by Slackbot with a mention of the skill.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
