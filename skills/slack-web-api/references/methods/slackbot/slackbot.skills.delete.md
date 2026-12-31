---
source: https://docs.slack.dev/reference/methods/slackbot.skills.delete
---

# slackbot.skills.delete

Deletes a Slackbot skill along with its canvas, removing it from all libraries, skill sets and the org catalog.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skills.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skills.delete` |
| JavaScript (Bolt) | `app.client.slackbot.skills.delete` |
| Python (Bolt) | `app.client.slackbot_skills_delete` |
| Java (Bolt) | `app.client().slackbotSkillsDelete` |

Example success response:

```json
{
  "ok": true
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
| `skill_id` | string | yes | — | ID of the skill to delete (1 to 255 characters). |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_deleting_disabled` | The caller's team has canvas deletion turned off. |
| `internal_error` | Deleting the skill failed; retry. |
| `method_not_supported_for_skill_type` | Deletion is limited to canvas skills. |
| `restricted_action` | The caller may not delete this skill. |
| `skill_not_found` | The skill does not exist or is not visible to the caller. |

## Notes

- A bot can delete skills it owns, published ones included. The installer's ownership and admin rights do not carry over, and the team's canvas deletion setting still applies.
- To only disable a skill for yourself, use `slackbot.skills.library.remove`.
- Built-in skills cannot be deleted (`method_not_supported_for_skill_type`).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
