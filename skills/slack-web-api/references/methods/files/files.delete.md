---
source: https://docs.slack.dev/reference/methods/files.delete
---

# files.delete

Deletes a file from the team.

## Signature / Usage

```http
POST https://slack.com/api/files.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.delete` |
| JavaScript (Bolt) | `app.client.files.delete` |
| Python (Bolt) | `app.client.files_delete` |
| Java (Bolt) | `app.client().filesDelete` |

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
| Bot token scopes | `files:write` |
| User token scopes | `files:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `file` | string | yes | — | ID of the file to delete. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cant_delete_file` | The authenticated user may not delete this file. |
| `delete_not_allowed` | The file doesn't support deletion, e.g. a canvas template. |
| `file_deleted` | This file was already deleted. |
| `file_deleting_disabled` | This functionality is turned off. |
| `file_not_found` | The file is missing or not visible to the calling user. |
| `use_skills_api` | The file is a Slackbot skill; delete it with `slackbot.skills.delete`, passing `skill_id` with a user OAuth token that has `skills:write`. |

## Notes

- Also works on tombstoned files.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
