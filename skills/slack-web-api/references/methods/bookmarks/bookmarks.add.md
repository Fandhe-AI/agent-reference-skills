---
source: https://docs.slack.dev/reference/methods/bookmarks.add
---

# bookmarks.add

Adds a bookmark to a channel.

## Signature / Usage

```http
POST https://slack.com/api/bookmarks.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api bookmarks.add` |
| JavaScript (Bolt) | `app.client.bookmarks.add` |
| Python (Bolt) | `app.client.bookmarks_add` |
| Java (Bolt) | `app.client().bookmarksAdd` |

Example success response:

```json
{
  "ok": true,
  "bookmark": {
    "id": "Bk033XFJ9BTJ",
    "parent_id": null,
    "channel_id": "C1RQ000",
    "title": "Runbooks",
    "link": "",
    "emoji": null,
    "icon_url": null,
    "type": "local_folder",
    "entity_id": null,
    "rank": "g",
    "date_created": 1644956055,
    "date_updated": 0,
    "last_updated_by_user_id": "U0334B6G6G5",
    "last_updated_by_team_id": "T018DF03GHY",
    "shortcut_id": "",
    "app_id": "",
    "app_action_id": ""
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
| `title` | string | yes | — | Bookmark title, up to 256 characters. |
| `type` | string | yes | — | `link`, or `local_folder` to create a folder. |
| `channel_id` | string | no | — | Channel receiving the bookmark; required for public channels. |
| `link` | string | no | — | URL to bookmark, up to 2048 characters. |
| `emoji` | string | no | — | Emoji tag for the link. |
| `entity_id` | string | no | — | ID of the bookmarked entity; applies only to message and file types. |
| `access_level` | string | no | — | File permission level to set, read or write. Values: `read`, `write`. |
| `parent_id` | string | no | — | ID of a `local_folder` bookmark to place the link in. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | The actor has no access to what was requested. |
| `cannot_bookmark_from_external_org` | An external file can't be bookmarked. |
| `cannot_bookmark_restricted_sharing_enabled` | Restricted sharing on the file prevents bookmarking it. |
| `channel_not_found` | Finding the channel was not possible. |
| `file_already_added` | The folder already contains the file. |
| `file_not_found` | The file cannot be located. |
| `invalid_app_action_type` | The app action type is invalid. |
| `invalid_bookmark_type` | The bookmark type is invalid. |
| `invalid_child_type` | The child type is invalid. |
| `invalid_emoji` | The value does not match the format of an emoji name. |
| `invalid_entity_id` | Bad `entity_id`; bookmarks of type file or message need the original file or message ID. |
| `invalid_link` | Links must start with `http://` or `https://`. |
| `invalid_parent_type` | The parent type is not valid. |
| `invalid_shortcut_type` | The shortcut type is not valid. |
| `parent_bookmark_disabled` | The parent bookmark feature flag is disabled. |
| `parent_with_link` | A parent bookmark must not have a link. |
| `permission_denied` | You lack permission for the operation. |
| `restricted_action` | External organization members cannot add workflow bookmarks in this channel. |
| `slack_connect_blocked_file_type` | Certain file extensions cannot be uploaded in any Slack Connect communications. |
| `slack_connect_clip_sharing_blocked` | An admin disabled Clip sharing in Slack Connect channels. |
| `slack_connect_file_upload_sharing_blocked` | An admin disabled File uploads across Slack Connect communications. |
| `too_many_bookmarks` | The channel's bookmark limit is reached. |
| `too_many_requests` | Too many requests are running concurrently; retry. |
| `too_many_tabs` | The channel is at its 15-tab limit (each folder counts as one). |

### Warnings

| Code | Meaning |
| --- | --- |
| `found_existing_app` | This channel already has a bookmark with that `app_action_id`. |
| `found_existing_shortcut` | This channel already has a bookmark with that `shortcut_id`. |

## Notes

- A conversation holds up to 100 bookmarks, shown in the channel header. Types are `link` and `local_folder`; links may point to external URLs or to Slack messages, files or channels.
- A `link` bookmark needs `channel_id`, `title`, `type` and `link`. A folder needs `channel_id`, `title` and `type=local_folder`, without `link`. Apps can put only links in folders, using the folder's `id` as `parent_id`.
- Every folder adds a channel tab (15 per channel; `too_many_tabs` and no folder if full). The app must be a channel member, and restricted tab management yields `permission_denied`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [bookmarks methods](./README.md)
- [Scopes](../../scopes/README.md)
