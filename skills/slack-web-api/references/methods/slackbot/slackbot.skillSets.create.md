---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.create
---

# slackbot.skillSets.create

Creates an empty private Slackbot skill set and tries to put it in the caller's library.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.create` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.create` |
| Python (Bolt) | `app.client.slackbot_skillSets_create` |
| Java (Bolt) | `app.client().slackbotSkillSetsCreate` |

Example success response:

```json
{
  "ok": true,
  "skill_set": {
    "id": "F0123ABC456",
    "display_name": "Sales toolkit",
    "description": "Skills for preparing customer calls and following up on deals.",
    "access": "owner",
    "is_in_library": true,
    "skill_count": 0,
    "creator_id": "U0123ABCD",
    "date_created": 1790000000,
    "date_updated": 1790000000,
    "permalink": "https://example.slack.com/docs/T0123ABCD/F0123ABC456"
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
| `display_name` | string | yes | — | Readable label of 1 to 255 characters; need not be unique. |
| `description` | string | no | — | Purpose of the skill set, up to 2,000 characters. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `description_too_long` | `description` exceeds 2,000 characters. |
| `display_name_required` | `display_name` is blank or empty. |
| `display_name_too_long` | `display_name` exceeds 255 characters. |
| `internal_error` | A lookup failed before the skill set was created; retry. |
| `restricted_action` | The caller may not create skill sets. |
| `skill_set_creation_failed` | Creating the skill set or granting the caller access failed; it may already exist, so a retry can create a duplicate. |

## Notes

- A skill set groups canvas skills that can be added to a library together. Fill it with `slackbot.skillSets.items.add`; creating it shares nothing.
- If the response has `is_in_library` `false`, call `slackbot.skillSets.library.add` with `skill_set.id` rather than creating another set.
- Not an upsert, and errors can occur after creation, so retrying may produce a duplicate. Keep `skill_set.id` for `slackbot.skillSets.update`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
