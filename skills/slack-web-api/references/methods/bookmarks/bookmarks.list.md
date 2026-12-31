---
source: https://docs.slack.dev/reference/methods/bookmarks.list
---

# bookmarks.list

Lists a channel's bookmarks.

## Signature / Usage

```http
POST https://slack.com/api/bookmarks.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api bookmarks.list` |
| JavaScript (Bolt) | `app.client.bookmarks.list` |
| Python (Bolt) | `app.client.bookmarks_list` |
| Java (Bolt) | `app.client().bookmarksList` |

Example success response:

```json
{
  "ok": true,
  "bookmarks": [
    {
      "id": "Bk123ABC4DEG",
      "parent_id": "Bk123ABC4DEF",
      "channel_id": "C1RQ000",
      "title": "Incident runbook",
      "link": "https://example.com/runbooks/incidents",
      "emoji": null,
      "icon_url": "https://example.com/favicon.ico",
      "type": "link",
      "entity_id": null,
      "rank": "U",
      "date_created": 1644956624,
      "date_updated": 0,
      "last_updated_by_user_id": "U0123A1B1C1",
      "last_updated_by_team_id": "T012AB34CDE",
      "shortcut_id": "",
      "app_id": "",
      "app_action_id": ""
    },
    {
      "id": "Bk123ABC4DEF",
      "parent_id": null,
      "channel_id": "C1RQ000",
      "title": "Runbooks",
      "link": "",
      "emoji": null,
      "icon_url": null,
      "type": "local_folder",
      "entity_id": null,
      "rank": "U",
      "date_created": 1644956055,
      "date_updated": 0,
      "last_updated_by_user_id": "U0123A1B1C1",
      "last_updated_by_team_id": "T012AB34CDE",
      "shortcut_id": "",
      "app_id": "",
      "app_action_id": ""
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `bookmarks:read` |
| User token scopes | `bookmarks:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | no | — | Channel whose bookmarks are listed; required for public channels. |
| `include_folders` | boolean | no | — | `true` includes folders in the results. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | The actor has no access to what was requested. |
| `channel_not_found` | Finding the channel was not possible. |

## Notes

- Folders are excluded unless `include_folders` is `true`. Each bookmark has `parent_id`: its folder's ID, or `null`.
- A conversation can have at most 100 bookmarks.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [bookmarks methods](./README.md)
- [Scopes](../../scopes/README.md)
