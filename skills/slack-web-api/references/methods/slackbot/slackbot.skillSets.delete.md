---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.delete
---

# slackbot.skillSets.delete

Removes a Slackbot skill set permanently while keeping its skills and their separate library entries.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.delete` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.delete` |
| Python (Bolt) | `app.client.slackbot_skillSets_delete` |
| Java (Bolt) | `app.client().slackbotSkillSetsDelete` |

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
| `skill_set_id` | string | yes | — | ID of the skill set to delete (1 to 255 characters). |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | A lookup or write failed; retry. |
| `restricted_action` | The caller cannot use skill sets, or may not delete this one. |
| `skill_set_delete_failed` | Deleting the skill set or cleaning up references failed; it may already be gone, so a retry can return `skill_set_not_found`. |
| `skill_set_not_found` | The skill set does not exist or is not visible to the caller. |

## Notes

- Allowed only for the owner or an admin with deletion permission; edit access is not sufficient.
- The set disappears from every library; skill sharing and separately added entries remain. The set's skill list and library entries cannot be restored.
- `skill_set_delete_failed` may mean the set was deleted anyway, so a retry can return `skill_set_not_found`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
