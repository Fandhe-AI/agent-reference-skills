---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.info
---

# slackbot.skillSets.info

Fetches one Slackbot skill set with its skills in display order.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.info` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.info` |
| Python (Bolt) | `app.client.slackbot_skillSets_info` |
| Java (Bolt) | `app.client().slackbotSkillSetsInfo` |

Example success response:

```json
{
  "ok": true,
  "skill_set": {
    "id": "F0789IJKL",
    "display_name": "Sales toolkit",
    "description": "Skills for preparing customer calls and following up on deals.",
    "access": "write",
    "is_in_library": true,
    "skill_count": 2,
    "creator_id": "U0123ABCD",
    "date_created": 1790000000,
    "date_updated": 1790100000,
    "permalink": "https://example.slack.com/docs/T0123ABCD/F0789IJKL"
  },
  "items": [
    {
      "skill_id": "F0123ABCD",
      "skill": {
        "id": "F0123ABCD",
        "type": "canvas",
        "display_name": "Call prep",
        "name": null,
        "description": "Summarizes recent conversations with a customer before a call.",
        "category": "sales",
        "example_prompt": "Use {skill} to prep for my call with Acme",
        "instructions": null,
        "visibility": "anyone_can_view",
        "is_official": true,
        "access": "read",
        "mcp_servers": [],
        "usage_count": 920,
        "library_count": 140,
        "creator_id": "U0123ABCD",
        "date_created": 1790000000,
        "date_updated": 1790100000,
        "permalink": "https://example.slack.com/docs/T0123ABCD/F0123ABCD"
      }
    },
    {
      "skill_id": "F0456EFGH",
      "skill": null
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `skills:read` |
| User token scopes | `skills:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `skill_set_id` | string | yes | — | ID of the skill set to fetch (1 to 255 characters). |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | A lookup failed; retry. |
| `restricted_action` | The caller is not permitted to use skill sets. |
| `skill_set_not_found` | The skill set does not exist or is not visible to the caller. |

## Notes

- Access to the set is required even for admins; otherwise `skill_set_not_found`.
- `items` is in display order, not execution order. Each has the stored `skill_id`, plus metadata in `skill` when visible to the caller; fetch instructions with `slackbot.skills.info`.
- `skill` is `null` for invisible or unavailable skills, which still count in `skill_count`. Since `slackbot.skills.delete` removes skills from all sets, these are usually just not viewable by the caller.
- Editors can clear leftover entries with `slackbot.skillSets.items.remove`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
