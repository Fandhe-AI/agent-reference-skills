---
source: https://docs.slack.dev/reference/methods/admin.slackbot.skills.unpublish
---

# admin.slackbot.skills.unpublish

Removes Slackbot skills from the org catalog while leaving access, libraries and deployments intact.

## Signature / Usage

```http
POST https://slack.com/api/admin.slackbot.skills.unpublish
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.slackbot.skills.unpublish` |
| JavaScript (Bolt) | `app.client.admin.slackbot.skills.unpublish` |
| Python (Bolt) | `app.client.admin_slackbot_skills_unpublish` |
| Java (Bolt) | `app.client().adminSlackbotSkillsUnpublish` |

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
| Bot token scopes | — |
| User token scopes | `admin.skills:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `skill_ids` | array | yes | — | Between 1 and 50 skill IDs, each 1 to 255 characters. A failure on some does not roll back the successful ones. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_for_some_skills` | Partial failure: `failed_skills` pairs each distinct failed skill ID with `skill_not_found`, `method_not_supported_for_skill_type`, `restricted_action` or `internal_error`; files that are missing, deleted, not skills or from another org all give `skill_not_found`. |
| `internal_error` | The operation did not complete; retry. |
| `restricted_action` | Requires an org admin or owner who has permission to manage skills. |

## Notes

- Handles 1 to 50 skills. Caller: org or standalone workspace admin or owner, or org-scoped Skill Manager, using a user token with `admin.skills:write` from an app installed there.
- Skills, canvas access, people's libraries and auto-enable settings are untouched. Already-unpublished skills succeed, and org-wide canvas sharing is not required.
- Duplicates and partial failures behave as in `admin.slackbot.skills.publish`: `failed_for_some_skills` with `failed_skills`, while successful ones remain unpublished.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
