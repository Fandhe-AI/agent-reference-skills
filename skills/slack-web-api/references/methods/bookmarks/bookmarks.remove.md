---
source: https://docs.slack.dev/reference/methods/bookmarks.remove
---

# bookmarks.remove

Removes a bookmark from a channel.

## Signature / Usage

```http
POST https://slack.com/api/bookmarks.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api bookmarks.remove` |
| JavaScript (Bolt) | `app.client.bookmarks.remove` |
| Python (Bolt) | `app.client.bookmarks_remove` |
| Java (Bolt) | `app.client().bookmarksRemove` |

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
| Bot token scopes | `bookmarks:write` |
| User token scopes | `bookmarks:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | no | — | Channel to remove the bookmark from; required for public channels. |
| `bookmark_id` | string | no | — | Bookmark to remove; required for public channels. |
| `quip_section_id` | string | no | — | ID of the Quip section to unbookmark. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | The actor has no access to what was requested. |
| `channel_not_found` | Finding the channel was not possible. |
| `folder_not_empty` | This token cannot remove a folder that holds anything besides links. Slack file permalinks added as a `link` are stored as files, so `bookmarks.list` may show an empty folder that still fails. |
| `invalid_bookmark_type` | The bookmark type is invalid. |
| `not_found` | The bookmark was not found. |
| `permission_denied` | You lack permission for the operation. |
| `restricted_action` | External organization members cannot remove workflow bookmarks from this channel. |
| `user_not_found` | No such user can be found. |

## Notes

- Removing a folder deletes its links and channel tab too, so it returns `permission_denied` when tab management is restricted.
- `folder_not_empty` means the folder has items that are not links. Slack file permalinks added as a `link` count as files, so a folder that seems to hold links only can still trigger it.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [bookmarks methods](./README.md)
- [Scopes](../../scopes/README.md)
