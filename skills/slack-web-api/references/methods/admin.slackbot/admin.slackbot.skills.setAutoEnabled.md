---
source: https://docs.slack.dev/reference/methods/admin.slackbot.skills.setAutoEnabled
---

# admin.slackbot.skills.setAutoEnabled

Controls which people get a Slackbot canvas skill turned on automatically.

## Signature / Usage

```http
POST https://slack.com/api/admin.slackbot.skills.setAutoEnabled
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.slackbot.skills.setAutoEnabled` |
| JavaScript (Bolt) | `app.client.admin.slackbot.skills.setAutoEnabled` |
| Python (Bolt) | `app.client.admin_slackbot_skills_setAutoEnabled` |
| Java (Bolt) | `app.client().adminSlackbotSkillsSetAutoEnabled` |

Example success response:

```json
{
  "ok": true,
  "skill_id": "F0123ABCD",
  "permission_type": "named_entities",
  "usergroup_ids": [
    "S0123ABCD"
  ]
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
| `skill_id` | string | yes | — | The canvas skill to deploy, 1 to 255 characters. |
| `permission_type` | string | yes | — | Audience the skill is deployed to. Values: `everyone`, `named_entities`, `no_one`. |
| `usergroup_ids` | array | no | — | Used only with `named_entities`: 1 to 100 user group IDs (max 32 characters each). Duplicates count toward the limit but are stored once. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `audience_too_large` | This audience would need over 1,000 member checks across the requested groups (overlapping members count per group); choose a smaller one, or share the canvas org-wide if intended, then retry. |
| `internal_error` | The operation did not complete; retry. |
| `invalid_permission_type` | Allowed values are `everyone`, `named_entities`, or `no_one`. |
| `method_not_supported_for_skill_type` | Deployment is limited to canvas skills. |
| `named_entities_cannot_be_empty` | `named_entities` requires at least one user group. |
| `restricted_action` | Requires an org admin or owner who has permission to manage skills. |
| `skill_not_found` | No usable skill found: it may be missing, deleted, no longer a skill, or belong to a different org or workspace. |
| `skill_not_visible_to_audience` | Share the skill first; `usergroup_ids` lists the groups that cannot view it. |
| `too_many_named_entities` | The maximum is 100 user groups. |
| `usergroup_ids_not_allowed` | `usergroup_ids` are accepted only in `named_entities`. |
| `usergroup_not_found` | Missing, deleted or foreign user groups are listed in `invalid_usergroup_ids`. |

## Notes

- Caller: org or standalone workspace admin or owner, or org-scoped Skill Manager, with a user token holding `admin.skills:write` from an app installed on that organization or standalone workspace. Independent of catalog publishing.
- `everyone` requires the canvas to be shared org-wide already; `named_entities` takes 1-100 user groups whose members must all be able to view it; `no_one` disables auto-enable.
- No access is granted by this call. Groups that cannot view the skill cause `skill_not_visible_to_audience`, listing them in `usergroup_ids`.
- Without org-wide sharing, at most 1,000 member checks are made across the groups (overlapping members count once per group); beyond that the error is `audience_too_large`.
- The response reports the new deployment state with sorted `usergroup_ids` (empty for `everyone` and `no_one`).
- Membership and canvas access may change later; Slackbot rechecks access on every run. Retrying the same request after `internal_error` is safe.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
