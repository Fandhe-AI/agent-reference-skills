---
source: https://docs.slack.dev/reference/methods/files.remote.remove
---

# files.remote.remove

Removes a remote file from Slack.

## Signature / Usage

```http
POST https://slack.com/api/files.remote.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.remote.remove` |
| JavaScript (Bolt) | `app.client.files.remote.remove` |
| Python (Bolt) | `app.client.files_remote_remove` |
| Java (Bolt) | `app.client().filesRemoteRemove` |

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
| Bot token scopes | `remote_files:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `external_id` | string | no | — | Unique GUID for the file, defined by its creator. Example: `123456`. |
| `file` | string | no | — | ID of the file to look up. Example: `F2147483862`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bot_user_required` | A bot user token is required. |
| `file_not_found` | The `file` or `external_id` value is invalid. |
| `file_under_review` | The file is tombstoned for DLP review. |
| `invalid_args` | The endpoint received invalid arguments. |
| `too_many_ids` | Specify only one of `external_id` or a file, not both. |

## Notes

- The original on the external host is left in place; only Slack's entry is removed.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
