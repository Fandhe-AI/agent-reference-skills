---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.items.remove
---

# slackbot.skillSets.items.remove

Takes skills out of a Slackbot skill set.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.items.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.items.remove` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.items.remove` |
| Python (Bolt) | `app.client.slackbot_skillSets_items_remove` |
| Java (Bolt) | `app.client().slackbotSkillSetsItemsRemove` |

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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `skill_set_id` | string | yes | — | ID of the skill set to remove from (1 to 255 characters). |
| `skill_ids` | array | yes | — | 1 to 20 skill IDs (each 1 to 255 characters); duplicates are processed once and failures do not roll back successes. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_for_some_skills` | Some removals failed: `failed_skills` lists each distinct failed skill ID with `internal_error`; completed removals persist and retrying the same request is safe. |
| `internal_error` | A lookup or notification failed and some skills may already be removed; retrying the same request is safe. |
| `restricted_action` | The caller cannot use skill sets, or cannot edit this one. |
| `skill_set_not_found` | The skill set does not exist or is not visible to the caller. |

## Notes

- Removes 1 to 20 skills for everyone who has the set in their library; needs edit access. Editors may remove skills that are invisible to them or unavailable.
- Removing an absent skill succeeds. The skills, their sharing and separately added library entries are untouched.
- On partial failure you get `failed_for_some_skills` with `failed_skills` (`{ skill_id, error }`); completed removals stay, and retrying is safe.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
