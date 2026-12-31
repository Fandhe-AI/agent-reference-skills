---
source: https://docs.slack.dev/reference/methods/files.remote.list
---

# files.remote.list

Lists the remote files visible within Slack.

## Signature / Usage

```http
GET https://slack.com/api/files.remote.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.remote.list` |
| JavaScript (Bolt) | `app.client.files.remote.list` |
| Python (Bolt) | `app.client.files_remote_list` |
| Java (Bolt) | `app.client().filesRemoteList` |

Example success response:

```json
{
  "ok": true,
  "files": [],
  "response_metadata": {
    "next_cursor": ""
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `remote_files:read` |
| User token scopes | `remote_files:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | no | — | Channel ID; only files appearing in that channel are returned. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | — | Maximum number of items to return. Example: `20`. |
| `ts_from` | string | no | `0` | Only files created after this timestamp, inclusive. Example: `123456789`. |
| `ts_to` | string | no | `now` | Only files created before this timestamp, inclusive. Example: `123456789`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `no_bot_user_for_app` | Remote Files endpoints require the app to have an associated bot user. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
