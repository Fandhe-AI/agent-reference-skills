---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.update
---

# slackbot.skillSets.update

Renames a Slackbot skill set or edits its description.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.update` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.update` |
| Python (Bolt) | `app.client.slackbot_skillSets_update` |
| Java (Bolt) | `app.client().slackbotSkillSetsUpdate` |

Example success response:

```json
{
  "ok": true,
  "skill_set": {
    "id": "F0789IJKL",
    "display_name": "Sales toolkit",
    "description": "Skills for preparing customer calls, writing proposals, and following up on deals.",
    "access": "write",
    "is_in_library": true,
    "skill_count": 2,
    "creator_id": "U0123ABCD",
    "date_created": 1790000000,
    "date_updated": 1790100000,
    "permalink": "https://example.slack.com/docs/T0123ABCD/F0789IJKL"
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
| `skill_set_id` | string | yes | — | ID of the skill set to edit (1 to 255 characters). |
| `display_name` | string | no | — | Readable label of 1 to 255 characters; need not be unique. |
| `description` | string | no | — | Purpose of the skill set, up to 2,000 characters; an empty string clears it. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `description_too_long` | `description` exceeds 2,000 characters. |
| `display_name_required` | `display_name` is blank or empty. |
| `display_name_too_long` | `display_name` exceeds 255 characters. |
| `internal_error` | A lookup or write failed; retry. |
| `restricted_action` | The caller cannot use skill sets, or cannot edit this one. |
| `skill_set_not_found` | The skill set does not exist or is not visible to the caller. |
| `skill_set_update_failed` | The change was not saved (for example due to a conflicting edit); read the current skill set before retrying. |

## Notes

- Needs edit access, not ownership; read-only access returns `restricted_action`.
- Only sent arguments change, an empty `description` clears it, and no-op updates succeed without writing.
- Change membership with `slackbot.skillSets.items.add` and `slackbot.skillSets.items.remove`.
- A conflicting edit of the same field may give `skill_set_update_failed`; re-read with `slackbot.skillSets.info` before retrying.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
