---
source: https://docs.slack.dev/reference/methods/files.remote.share
---

# files.remote.share

Shares a remote file into a Slack conversation.

## Signature / Usage

```http
GET https://slack.com/api/files.remote.share
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.remote.share` |
| JavaScript (Bolt) | `app.client.files.remote.share` |
| Python (Bolt) | `app.client.files_remote_share` |
| Java (Bolt) | `app.client().filesRemoteShare` |

Example success response:

```json
{
    "ok": true,
    "file": {
        "id": "F08EAQ813FW",
        "created": 1740066121,
        "timestamp": 1740066121,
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
        "is_public": true,
        "public_url_shared": false,
        "display_as_bot": false,
        "username": "",
        "url_private": "https://docs.google.com/document/d/1e8LtkvCSe_NH0UU0RyLgssmUQLT8G_3RMCGzyPWcx58/edit?tab=t.0",
        "media_display_type": "unknown",
        "permalink": "https://thetestenv.slack.com/files/U123A4BCDE5/F08EAQ813FW/test",
        "comments_count": 0,
        "is_starred": false,
        "shares": {
            "public": {
                "C03QJUTKS4C": [
                    {
                        "reply_users": [],
                        "reply_users_count": 0,
                        "reply_count": 0,
                        "ts": "1740066131.886799",
                        "channel_name": "the-test-channel",
                        "team_id": "T123A4BC5DE",
                        "share_user_id": "U123A4BCDE5",
                        "source": "UNKNOWN"
                    }
                ],
                "C04567YFDK6": [
                    {
                        "reply_users": [],
                        "reply_users_count": 0,
                        "reply_count": 0,
                        "ts": "1740066131.650279",
                        "channel_name": "dev-test",
                        "team_id": "T123A4BC5DE",
                        "share_user_id": "U123A4BCDE5",
                        "source": "UNKNOWN"
                    }
                ]
            }
        },
        "channels": ["C12ABCDEF3G", "C12345ABCD6"],
        "groups": [],
        "ims": [],
        "has_more_shares": false,
        "external_id": "1234",
        "external_url": "https://docs.google.com/document/d/1e8LtkvCSe_NH0UU0RyLgssmUQLT8G_3RMCGzyPWcx58/edit?tab=t.0",
        "has_rich_preview": false,
        "file_access": "visible"
    }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `remote_files:share` |
| User token scopes | `remote_files:share` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channels` | string | yes | — | IDs of the channels to share the file in, comma-separated. |
| `external_id` | string | no | — | GUID that the registering app assigned to the file. Provide this, `file`, or both. Example: `123456`. |
| `file` | string | no | — | Slack ID of the registered file. Provide this, `external_id`, or both. Example: `F2147483862`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | One or more `channels` values were invalid. |
| `file_not_found` | No file has the requested ID. |
| `invalid_args` | The endpoint received invalid arguments. |
| `no_bot_user_for_app` | Remote Files endpoints require the app to have an associated bot user. |
| `not_in_channel` | The authenticated user is missing from at least one of the supplied channels. |

## Notes

- A file added but never shared is an orphan: `files.remote.info` can read it, but it appears nowhere in Slack.
- `url_private` in the response equals the file's `external_url`, which may be on any host. Keep Slack tokens and cookies away from it.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
