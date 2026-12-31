---
source: https://docs.slack.dev/reference/methods/admin.slackbot.skills.publish
---

# admin.slackbot.skills.publish

Publishes Slackbot canvas skills to the official catalog of an organization or standalone workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.slackbot.skills.publish
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.slackbot.skills.publish` |
| JavaScript (Bolt) | `app.client.admin.slackbot.skills.publish` |
| Python (Bolt) | `app.client.admin_slackbot_skills_publish` |
| Java (Bolt) | `app.client().adminSlackbotSkillsPublish` |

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
| `restricted_action` | Requires an org admin or owner who can manage skills and can also edit and share any canvas needing org-wide access. |

## Notes

- Caller: org or standalone workspace admin or owner, or org-scoped Skill Manager, using a user token with `admin.skills:write` from an app installed there.
- Publishing an invite-only skill exposes its canvas and instructions org-wide. A canvas not yet shared with the whole org gets org-wide read access (existing levels stay); without edit and share permission that skill fails with `restricted_action`.
- Duplicate IDs count toward the 50 limit but run once, in first-seen order. Missing, deleted, non-skill and other-org files all return `skill_not_found`.
- Skills are handled independently and already-published ones succeed. Any failure yields `failed_for_some_skills` with `failed_skills` (`{ skill_id, error }`); successes stay published.
- If sharing works but publishing fails, the org-wide access stays in place and the request can be retried.
- Publishing does not auto-enable; use `admin.slackbot.skills.setAutoEnabled` for that.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
