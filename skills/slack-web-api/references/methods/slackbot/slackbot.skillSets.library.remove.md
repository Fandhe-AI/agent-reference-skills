---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.library.remove
---

# slackbot.skillSets.library.remove

Takes a Slackbot skill set out of the caller's library.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.library.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.library.remove` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.library.remove` |
| Python (Bolt) | `app.client.slackbot_skillSets_library_remove` |
| Java (Bolt) | `app.client().slackbotSkillSetsLibraryRemove` |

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
| `skill_set_id` | string | yes | — | ID of the skill set to remove (1 to 255 characters). |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cant_remove_org_skill_set` | An org admin auto-enabled the set for the caller, and it isn't in the caller's library. |
| `internal_error` | Updating the library did not succeed; retry. |
| `restricted_action` | The caller has no ability to use skill sets. |
| `skill_set_not_found` | The skill set does not exist or is not visible to the caller. |

## Notes

- The set must still be visible: after losing access you get `skill_set_not_found` and it stays in the library until access returns.
- Removing a set that is not in the library succeeds, except for one an org admin enabled for the caller, which gives `cant_remove_org_skill_set`.
- Separately added skills, other sets and org-enabled skills are kept; nothing is deleted or unshared. Use `slackbot.skillSets.delete` to delete a set.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
