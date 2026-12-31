---
source: https://docs.slack.dev/reference/methods/files.comments.delete
---

# files.comments.delete

Deletes a comment on a file.

## Signature / Usage

```http
POST https://slack.com/api/files.comments.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.comments.delete` |
| JavaScript (Bolt) | `app.client.files.comments.delete` |
| Python (Bolt) | `app.client.files_comments_delete` |
| Java (Bolt) | `app.client().filesCommentsDelete` |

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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `file` | string | yes | — | File the comment is deleted from. Example: `F1234567890`. |
| `id` | string | yes | — | ID of the comment to delete. Example: `Fc1234567890`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cant_delete` | The comment couldn't be deleted. |
| `file_deleted` | The requested file had been deleted earlier. |
| `file_not_found` | The file requested was not found. |

## Notes

- Only the comment's original author or a Team Administrator can delete it.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
