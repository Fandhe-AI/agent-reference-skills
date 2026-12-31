---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.items.add
---

# slackbot.skillSets.items.add

Appends skills to the end of a Slackbot skill set.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.items.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.items.add` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.items.add` |
| Python (Bolt) | `app.client.slackbot_skillSets_items_add` |
| Java (Bolt) | `app.client().slackbotSkillSetsItemsAdd` |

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
| `skill_set_id` | string | yes | — | ID of the destination skill set (1 to 255 characters). |
| `skill_ids` | array | yes | — | 1 to 20 canvas skill IDs (each 1 to 255 characters). Duplicates are processed once, in first-appearance order; failures do not roll back successes. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_for_some_skills` | Partial failure: `failed_skills` pairs each distinct failed skill ID with `skill_not_found`, `method_not_supported_for_skill_type`, `restricted_action`, `skill_set_full` or `internal_error`, while successfully added skills remain in the set. |
| `internal_error` | A lookup or notification failed and some skills may already be added; retrying the same request is safe. |
| `restricted_action` | The caller cannot use skill sets, or cannot edit this one. |
| `skill_set_not_found` | The skill set does not exist or is not visible to the caller. |

## Notes

- Takes 1 to 20 canvas skills; needs edit access. Each skill must be visible to the caller and in the set's organization. Built-in skills fail with `method_not_supported_for_skill_type`.
- A set holds at most 25 skills, including ones the caller cannot see. Skills already present succeed without moving, even if the set is full.
- Added skills become available to anyone with the set in their library who can view them; for sets shared in channels, Slack also tries to give those channels view access.
- The order of `skill_ids` controls display order, not run order.
- Skills are processed independently: failures give `failed_for_some_skills` with `failed_skills` (`{ skill_id, error }`), successes remain, and retries add no duplicates.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
