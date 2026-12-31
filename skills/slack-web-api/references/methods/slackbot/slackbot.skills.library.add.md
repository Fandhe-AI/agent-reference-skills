---
source: https://docs.slack.dev/reference/methods/slackbot.skills.library.add
---

# slackbot.skills.library.add

Enables a skill in the caller's Slackbot library.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skills.library.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skills.library.add` |
| JavaScript (Bolt) | `app.client.slackbot.skills.library.add` |
| Python (Bolt) | `app.client.slackbot_skills_library_add` |
| Java (Bolt) | `app.client().slackbotSkillsLibraryAdd` |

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
| `skill_id` | string | yes | — | ID of the skill to enable for the caller (1 to 255 characters). |
| `app_id` | string | no | — | Encoded agent app ID: enables the skill for that agent only, not in the caller's own library. App tokens may pass only their own app ID; seamless user tokens cannot pass `app_id`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `agent_skill_limit_reached` | The caller has already enabled the maximum of 100 skills for the `app_id` agent. |
| `app_id_mismatch` | The token's app differs from `app_id`; agent skills can only be read or changed by their own app. |
| `app_not_agent` | The `app_id` app is not an agent app. |
| `app_not_found` | The `app_id` app is nonexistent, deleted, or not installed where the caller can use it. |
| `feature_not_enabled` | The Skills API is off for this organization, or `app_id` was sent but agent skills are not enabled for the caller. |
| `internal_error` | The library update failed; retry. |
| `restricted_action` | Skills in general, or this one in their library, are off limits to the caller. |
| `skill_enabled_for_other_agent` | Another agent already has the skill on, and only one agent (Slackbot included) can have it at a time. Top-level `enabled_for` names the holder: `slackbot`, an encoded app ID, or `other_agent` when an app token asks about a different agent. Turn it off there first. Checked only while agent skills are enabled for the caller. |
| `skill_not_found` | The skill does not exist or is not visible to the caller. |

## Notes

- Same as the library toggle in Slackbot. Needs permission to use skills and read access to the skill, not authoring permission; canvas skills must be from the caller's organization.
- A bot token changes the bot's library, not the installer's, and the bot does not get that user's file access.
- If an org deployment or skill set already provides the skill, it is re-enabled without a separate library entry. Adding an enabled skill succeeds.
- Only the caller's library changes, not sharing, publication or others' libraries. Verify with `slackbot.skills.list` using `filter` `library`.
- After `internal_error`, a retry can complete a half-finished addition.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
