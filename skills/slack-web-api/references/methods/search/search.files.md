---
source: https://docs.slack.dev/reference/methods/search.files
---

# search.files

Searches for files matching a query (legacy).

## Signature / Usage

```http
GET https://slack.com/api/search.files
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api search.files` |
| JavaScript (Bolt) | `app.client.search.files` |
| Python (Bolt) | `app.client.search_files` |
| Java (Bolt) | `app.client().searchFiles` |

Example success response:

```json
{
  "files": {
    "matches": [
      {
        "channels": [],
        "comments_count": 1,
        "created": 1507850315,
        "deanimate_gif": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_deanimate_gif.png",
        "display_as_bot": false,
        "editable": false,
        "external_type": "",
        "filetype": "gif",
        "groups": [],
        "id": "F7H0D7ZBB",
        "image_exif_rotation": 1,
        "ims": [],
        "is_external": false,
        "is_public": true,
        "mimetype": "image/gif",
        "mode": "hosted",
        "name": "computer.gif",
        "original_h": 313,
        "original_w": 500,
        "permalink": "https://eventsdemo.slack.com/files/U2U85N1RZ/F7H0D7ZBB/computer.gif",
        "permalink_public": "https://slack-files.com/T2U81E2BB-F7H0D7ZBB-85b7f5557e",
        "pretty_type": "GIF",
        "preview": null,
        "public_url_shared": false,
        "reactions": [
          {
            "count": 1,
            "name": "stuck_out_tongue_winking_eye",
            "users": [
              "U2U85N1RZ"
            ]
          }
        ],
        "score": "0.38899223746309",
        "size": 1639034,
        "thumb_160": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_160.png",
        "thumb_360": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_360.png",
        "thumb_360_gif": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_360.gif",
        "thumb_360_h": 225,
        "thumb_360_w": 360,
        "thumb_480": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_480.png",
        "thumb_480_gif": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_480.gif",
        "thumb_480_h": 300,
        "thumb_480_w": 480,
        "thumb_64": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_64.png",
        "thumb_80": "https://files.slack.com/files-tmb/T2U81E2BB-F7H0D7ZBB-21624821e6/computer_80.png",
        "timestamp": 1507850315,
        "title": "computer.gif",
        "top_file": false,
        "url_private": "https://files.slack.com/files-pri/T2U81E2BB-F7H0D7ZBB/computer.gif",
        "url_private_download": "https://files.slack.com/files-pri/T2U81E2BB-F7H0D7ZBB/download/computer.gif",
        "user": "U2U85N1RZ",
        "username": ""
      }
    ],
    "pagination": {
      "first": 1,
      "last": 3,
      "page": 1,
      "page_count": 1,
      "per_page": 20,
      "total_count": 3
    },
    "paging": {
      "count": 20,
      "page": 1,
      "pages": 1,
      "total": 3
    },
    "total": 3
  },
  "ok": true,
  "query": "computer.gif"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `search:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `query` | string | yes | — | Text to search for. Example: `pickleface`. |
| `count` | integer | no | `20` | Count value used for paging. |
| `highlight` | boolean | no | — | `true` adds highlight markers around matching query terms. Example: `true`. |
| `page` | integer | no | `1` | Page number used for paging. |
| `sort` | string | no | `score` | Sort matches by `score` or `timestamp`. Example: `timestamp`. |
| `sort_dir` | string | no | `desc` | Sort direction: `asc` or `desc`. Values: `asc`, `desc`. Example: `asc`. |
| `team_id` | string | no | — | Encoded ID of the team to search. Required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `no_query` | The query is missing. |

## Notes

- Legacy method; prefer the Real-time Search API (`assistant.search.context`).
- Returns paging information and matching file objects. Maximum `count` is `100` and maximum `page` is `100`.
- With `highlight`, matches are wrapped in private-use characters U+E000 (start) and U+E001 (end), which clients can swap for their own markup. All search methods support it.
- User-token searches are affected by the filters set in the Slack UI.
- `team_id` matters only for org-level tokens; workspace tokens ignore it.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [search methods](./README.md)
- [Scopes](../../scopes/README.md)
