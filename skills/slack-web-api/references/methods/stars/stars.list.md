---
source: https://docs.slack.dev/reference/methods/stars.list
---

# stars.list

Lists the legacy stars of the authenticated user; items users save today are not included.

## Signature / Usage

```http
GET https://slack.com/api/stars.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api stars.list` |
| JavaScript (Bolt) | `app.client.stars.list` |
| Python (Bolt) | `app.client.stars_list` |
| Java (Bolt) | `app.client().starsList` |

Example success response:

```json
{
  "ok": true,
  "items": [
    {
      "type": "message",
      "channel": "C123ABC456",
      "message": {
        "type": "message",
        "subtype": "bot_message",
        "text": "",
        "ts": "1655762568.324229",
        "username": "username",
        "icons": {
          "emoji": ":test:"
        },
        "bot_id": "BSLACKBOT",
        "attachments": [
          {
            "color": "ecb438",
            "ts": 1655762568,
            "id": 1,
            "fallback": "some text",
            "text": "some text",
            "pretext": "*chat.postMessage*",
            "mrkdwn_in": [
              "pretext",
              "text"
            ]
          }
        ],
        "permalink": "https://your-workspace.slack.com/archives/C123ABC456/p123456789"
      },
      "date_create": 1656014995
    }
  ],
  "paging": {
    "per_page": 100,
    "spill": 0,
    "page": 1,
    "total": 1,
    "pages": 1
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `stars:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `count` | integer | no | `100` | Count value used for paging. |
| `cursor` | string | no | — | Pagination cursor taken from the previous `response_metadata.next_cursor`. Optional to send, but paging is mandatory: without it you only get the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | — | Maximum items to return. A response can hold fewer even when more remain. Example: `20`. |
| `page` | integer | no | `1` | Page number used for paging. |
| `team_id` | string | no | — | Encoded ID of the team whose stars to list; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_argument` | A required argument was omitted. |

## Notes

- Deprecated since March 2023. End users can no longer view or interact with stars, and nothing they save now appears here.
- For saved messages and files, call [`todos.list`](../todos/todos.list.md) with `status` set to `all` and filter on `source_type`.
- Each entry has a `type`: `message` (`message` object), `file` (`file` object), `file_comment` (`file` plus `comment`), `channel` or `im` (`channel` ID), or `group` (`group` ID).
- Cursor pagination: set `limit` below `1000` (no more than `200` recommended), then pass `response_metadata.next_cursor` as `cursor` along with `limit`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [stars methods](./README.md)
- [Scopes](../../scopes/README.md)
