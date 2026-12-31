---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.library.add
---

# slackbot.skillSets.library.add

Puts a Slackbot skill set into the caller's library.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.library.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.library.add` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.library.add` |
| Python (Bolt) | `app.client.slackbot_skillSets_library_add` |
| Java (Bolt) | `app.client().slackbotSkillSetsLibraryAdd` |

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
| `skill_set_id` | string | yes | — | ID of the skill set to add (1 to 255 characters). |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | Updating the library did not succeed; retry. |
| `restricted_action` | The caller cannot use skill sets, or this set is owned by another organization. |
| `skill_set_not_found` | The skill set does not exist or is not visible to the caller. |

## Notes

- The caller receives the set's current and future skills. The set must be visible and in the caller's organization; neither edit access nor authoring permission is needed.
- A bot token changes the bot's library, not the installer's.
- No skills are copied and no access is granted: only skills the caller can already view are received.
- Skills disabled via `slackbot.skills.library.remove` remain off; re-adding a set succeeds.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
