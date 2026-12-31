---
source: https://docs.slack.dev/reference/methods/slackbot.skills.library.remove
---

# slackbot.skills.library.remove

Disables a skill in the caller's Slackbot library.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skills.library.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skills.library.remove` |
| JavaScript (Bolt) | `app.client.slackbot.skills.library.remove` |
| Python (Bolt) | `app.client.slackbot_skills_library_remove` |
| Java (Bolt) | `app.client().slackbotSkillsLibraryRemove` |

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
| `skill_id` | string | yes | — | ID of the skill to disable for the caller (1 to 255 characters). |
| `app_id` | string | no | — | Encoded agent app ID: disables the skill for that agent only, leaving the caller's library as is. App tokens may pass only their own app ID; seamless user tokens cannot pass `app_id`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_id_mismatch` | The token's app differs from `app_id`; agent skills can only be read or changed by their own app. |
| `app_not_agent` | The `app_id` app is not an agent app. |
| `app_not_found` | The `app_id` app is nonexistent, deleted, or not installed where the caller can use it. |
| `feature_not_enabled` | The Skills API is off for this organization, or `app_id` was sent but agent skills are not enabled for the caller. |
| `internal_error` | The library update failed; retry. |
| `restricted_action` | Skills in general, or this one in their library, are off limits to the caller. |
| `skill_not_found` | The skill does not exist or is not visible to the caller. |

## Notes

- Same as the library toggle in Slackbot. Needs permission to use skills and read access to the skill, not authoring permission. A bot token changes the bot's library, not the installer's, without that user's file access.
- A directly added skill has its library entry removed. A skill from an org deployment or subscribed skill set is turned off for the caller while the source stays; it is excluded even with multiple sources.
- Readable skills from other organizations can be removed, and removing an already disabled skill succeeds.
- Does not delete or unpublish the skill, change access or affect others; deletion is `slackbot.skills.delete`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
