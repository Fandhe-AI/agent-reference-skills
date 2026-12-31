---
source: https://docs.slack.dev/reference/methods/slackbot.skillSets.list
---

# slackbot.skillSets.list

Lists skill sets as seen by the caller, without the skills inside them.

## Signature / Usage

```http
POST https://slack.com/api/slackbot.skillSets.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackbot.skillSets.list` |
| JavaScript (Bolt) | `app.client.slackbot.skillSets.list` |
| Python (Bolt) | `app.client.slackbot_skillSets_list` |
| Java (Bolt) | `app.client().slackbotSkillSetsList` |

Example success response:

```json
{
  "ok": true,
  "skill_sets": [
    {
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
    }
  ],
  "response_metadata": {
    "next_cursor": "dGVhbTpDMDYxRkE1UEI="
  }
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
| `filter` | string | no | `library` | One of `library` (sets in the caller's library), `owned` (created by the caller), `editable` (caller can edit) or `accessible` (caller can view). Values: `library`, `owned`, `editable`, `accessible`. |
| `cursor` | string | no | — | `next_cursor` from a prior response's `response_metadata` (max 2048 characters); keep `filter` unchanged. |
| `limit` | integer | no | `100` | Upper bound on skill sets returned; a page may hold fewer even when more exist. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | A lookup failed; retry with the same cursor. |
| `invalid_cursor` | Bad cursor format, or the cursor belongs to another caller, workspace, or filter. |
| `restricted_action` | The caller is not permitted to use skill sets. |

## Notes

- Get each set's skills with `slackbot.skillSets.info`. Admin roles do not override normal file access.
- `filter`: `library` (default; library sets still visible), `owned` (caller-created), `editable` (viewable and editable), `accessible` (viewable).
- `owned`, `editable` and `accessible` rely on search, so new sets and sharing changes may lag. Sort order is not guaranteed.
- Pages may hold fewer than `limit` items, even zero, yet have more. Follow `response_metadata.next_cursor` until empty with the same `filter`.
- Not a snapshot: items changing mid-traversal can shift pages. During degraded search, a successful response may omit sets and end pagination early.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackbot methods](./README.md)
- [Scopes](../../scopes/README.md)
