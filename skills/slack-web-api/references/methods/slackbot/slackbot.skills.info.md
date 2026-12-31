---
source: https://docs.slack.dev/reference/methods/slackbot.skills.info
---

# slackbot.skills.info

Fetches a single Slackbot skill with its markdown `instructions`.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skills.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skills.info` |
| JavaScript (Bolt) | `app.client.slackbot.skills.info` |
| Python (Bolt) | `app.client.slackbot_skills_info` |
| Java (Bolt) | `app.client().slackbotSkillsInfo` |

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
    "instructions": "# Purpose\nSuggest the three most important things to work on today.",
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
| Bot token scopes | `skills:read` |
| User token scopes | `skills:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `skill_id` | string | yes | — | Canvas file ID or `builtin:` reference of the skill to fetch (1 to 255 characters). |
| `purpose` | string | no | — | Reason for reading: `run` to execute the instructions now, `reference` to read only. Unknown if omitted. Values: `run`, `reference`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | The Skills API is off for this organization. |
| `internal_error` | Reading the skill's instructions failed; retry. |
| `restricted_action` | The caller is not permitted to use skills. |
| `skill_not_found` | The skill does not exist or is not visible to the caller. |

## Notes

- Canvas skills require read access to the canvas, which admin status does not bypass. A bot token is checked as the bot, without the installer's file access.
- Skills the caller cannot see return `skill_not_found`, which does not reveal whether they exist.
- `access` is the caller's effective canvas access (`read`, `comment`, `write` or `owner`); built-in skills are always `read`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
