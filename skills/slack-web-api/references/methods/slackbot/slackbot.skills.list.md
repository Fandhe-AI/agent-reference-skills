---
source: https://docs.slack.dev/reference/methods/slackbot.skills.list
---

# slackbot.skills.list

Lists the Slackbot skills as seen by the caller, without their instructions.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skills.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skills.list` |
| JavaScript (Bolt) | `app.client.slackbot.skills.list` |
| Python (Bolt) | `app.client.slackbot_skills_list` |
| Java (Bolt) | `app.client().slackbotSkillsList` |

Example success response:

```json
{
  "ok": true,
  "skills": [
    {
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
  ],
  "response_metadata": {
    "next_cursor": "dGVhbTpDMDYxRkE1UEI="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `skills:read` |
| User token scopes | `skills:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `filter` | string | no | `library` | `library` (enabled for the caller, including auto-enabled and skill set skills), `owned` (created by the caller) or `catalog` (the organization's official skills). Values: `library`, `owned`, `catalog`. |
| `category` | string | no | — | Restricts results to one built-in category (max 64 characters); not usable together with `custom_category_id`. |
| `cursor` | string | no | — | `next_cursor` from a prior response's `response_metadata` (max 255 characters); keep `filter` and `category` unchanged. |
| `limit` | integer | no | `100` | Maximum skills per page; fewer can come back even if more remain. |
| `custom_category_id` | string | no | — | Restricts results to one of the organization's custom categories (1 to 64 characters). The caller needs custom categories enabled; not combinable with `category`. |
| `app_id` | string | no | — | Encoded agent app ID: lists just the skills the caller enabled for that agent. Requires `filter` `library` (default). App tokens may pass only their own ID; seamless user tokens cannot pass `app_id`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_id_mismatch` | The token's app differs from `app_id`; agent skills can only be read or changed by their own app. |
| `app_not_agent` | The `app_id` app is not an agent app. |
| `app_not_found` | The `app_id` app is nonexistent, deleted, or not installed where the caller can use it. |
| `custom_category_not_found` | The custom category isn't in the caller's organization, or the caller doesn't have custom categories enabled. |
| `feature_not_enabled` | The Skills API is off for this organization, or `app_id` was sent but agent skills are not enabled for the caller. |
| `internal_error` | A failed lookup left the page incomplete; retry with the same cursor. |
| `invalid_arguments` | Arguments are invalid, e.g. `category` and `custom_category_id` were both sent. |
| `invalid_category` | The category is not a supported skill category. |
| `invalid_cursor` | The cursor is malformed, expired or issued for another filter or category. |
| `invalid_filter` | `app_id` can only be combined with `filter` set to `library`. |
| `restricted_action` | The caller is not permitted to use skills. |

## Notes

- Get instructions from `slackbot.skills.info`.
- With a bot token, `owned` means bot-created skills, `library` skills enabled for the bot, and `catalog` official skills the bot can access.
- A bot can access skills it owns, or that are shared with it, a channel it is in, or its workspace or organization. It does not inherit the installer's file access; org-installed bots also need workspace access.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
