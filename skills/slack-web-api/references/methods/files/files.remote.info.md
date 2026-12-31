---
source: https://docs.slack.dev/reference/methods/files.remote.info
---

# files.remote.info

Returns information about a remote file added to Slack.

## Signature / Usage

```http
GET https://slack.com/api/files.remote.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.remote.info` |
| JavaScript (Bolt) | `app.client.files.remote.info` |
| Python (Bolt) | `app.client.files_remote_info` |
| Java (Bolt) | `app.client().filesRemoteInfo` |

Example success response:

```json
{
  "ok": true,
  "file": {
    "id": "F0123ABC456",
    "created": 1740062388,
    "timestamp": 1740062388,
    "name": "Test",
    "title": "Test",
    "mimetype": "application/vnd.slack-remote",
    "filetype": "remote",
    "pretty_type": "Remote",
    "user": "U123A4BCDE5",
    "user_team": "T123A4BC5DE",
    "editable": false,
    "size": 0,
    "mode": "external",
    "is_external": true,
    "external_type": "app",
    "is_public": false,
    "public_url_shared": false,
    "display_as_bot": false,
    "username": "",
    "url_private": "https://docs.google.com/document/d/123/edit?tab=t.0",
    "media_display_type": "unknown",
    "permalink": "https://thetestenv.slack.com/files/U123A4BCDE5/F0123ABC456/test",
    "comments_count": 0,
    "is_starred": false,
    "shares": {},
    "channels": [],
    "groups": [],
    "ims": [],
    "has_more_shares": false,
    "external_id": "1234",
    "external_url": "https://docs.google.com/document/d/123/edit?tab=t.0",
    "has_rich_preview": false,
    "file_access": "visible"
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
| `external_id` | string | no | — | Unique GUID for the file, defined by its creator. Example: `123456`. |
| `file` | string | no | — | ID of the file to look up. Example: `F2147483862`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `file_not_found` | The `file` or `external_id` value is invalid. |
| `invalid_args` | The endpoint received invalid arguments. |
| `no_bot_user_for_app` | Remote Files endpoints require the app to have an associated bot user. |
| `too_many_ids` | Specify only one of `external_id` or a file, not both. |

## Notes

- Identify the file by the `external_id` set when it was added, or pass the `id` returned then as `file`.
- The response's `url_private` is the file's `external_url`, on any host; do not send Slack tokens or cookies there.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
