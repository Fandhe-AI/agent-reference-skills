---
source: https://docs.slack.dev/reference/methods/bookmarks.edit
---

# bookmarks.edit

Edits an existing bookmark.

## Signature / Usage

```http
POST https://slack.com/api/bookmarks.edit
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api bookmarks.edit` |
| JavaScript (Bolt) | `app.client.bookmarks.edit` |
| Python (Bolt) | `app.client.bookmarks_edit` |
| Java (Bolt) | `app.client().bookmarksEdit` |

Example success response:

```json
{
  "ok": true,
  "bookmark": {
    "id": "Bk033XFJ9BTJ",
    "channel_id": "C1RQ000",
    "title": "bookmark-1",
    "link": "https://google.com",
    "emoji": ":clap:",
    "icon_url": "https://www.google.com/favicon.ico",
    "type": "link",
    "entity_id": null,
    "date_created": 1644956055,
    "date_updated": 0,
    "rank": "g",
    "last_updated_by_user_id": "U0334B6G6G5",
    "last_updated_by_team_id": "T018DF03GHY",
    "shortcut_id": null,
    "app_id": null
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `bookmarks:write` |
| User token scopes | `bookmarks:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | no | — | Channel of the bookmark; required for public channels. |
| `bookmark_id` | string | no | — | Bookmark to update; required for public channels. |
| `title` | string | no | — | Bookmark title, up to 256 characters. |
| `link` | string | no | — | URL to bookmark, up to 2048 characters. |
| `emoji` | string | no | — | Emoji tag for the link. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | The actor has no access to what was requested. |
| `channel_not_found` | Finding the channel was not possible. |
| `invalid_bookmark_type` | The bookmark type is invalid. |
| `invalid_emoji` | The value does not match the format of an emoji name. |
| `invalid_link` | Links must start with `http://` or `https://`. |
| `not_found` | The bookmark was not found. |
| `parent_with_link` | A parent bookmark must not have a link. |
| `permission_denied` | You lack permission for the operation. |
| `restricted_action` | External organization members cannot edit workflow bookmarks in this channel. |
| `slack_connect_blocked_file_type` | Certain file extensions cannot be uploaded in any Slack Connect communications. |
| `slack_connect_clip_sharing_blocked` | An admin disabled Clip sharing in Slack Connect channels. |
| `slack_connect_file_upload_sharing_blocked` | An admin disabled File uploads across Slack Connect communications. |

## Notes

- To rename a folder, pass its `bookmark_id` with a new `title`. Passing `link` for a folder returns `parent_with_link`.
- Renaming a folder also changes its channel tab, so it returns `permission_denied` when tab management is restricted in the channel.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [bookmarks methods](./README.md)
- [Scopes](../../scopes/README.md)
