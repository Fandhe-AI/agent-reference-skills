---
source: https://docs.slack.dev/reference/methods/reactions.list
---

# reactions.list

Lists the items a user has reacted to.

## Signature / Usage

```http
GET https://slack.com/api/reactions.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reactions.list` |
| JavaScript (Bolt) | `app.client.reactions.list` |
| Python (Bolt) | `app.client.reactions_list` |
| Java (Bolt) | `app.client().reactionsList` |

Example success response:

```json
{
  "items": [
    {
      "type": "message",
      "channel": "C123ABC456",
      "message": {
        "bot_id": "B123ABC456",
        "reactions": [
          {
            "count": 1,
            "name": "robot_face",
            "users": [
              "U123ABC456"
            ]
          }
        ],
        "subtype": "bot_message",
        "text": "Hello from Python! :tada:",
        "ts": "1507849573.000090",
        "username": "Shipit Notifications"
      }
    },
    {
      "comment": {
        "type": "file_comment",
        "comment": "This is a file comment",
        "created": 1508286096,
        "id": "Fc123ABC456",
        "reactions": [
          {
            "count": 1,
            "name": "white_check_mark",
            "users": [
              "U123ABC456"
            ]
          }
        ],
        "timestamp": 1508286096,
        "user": "U123ABC456"
      },
      "file": {
        "channels": [
          "C123ABC456"
        ],
        "comments_count": 1,
        "created": 1507850315,
        "reactions": [
          {
            "count": 1,
            "name": "stuck_out_tongue_winking_eye",
            "users": [
              "U123ABC456"
            ]
          }
        ],
        "title": "computer.gif",
        "user": "U123ABC456",
        "username": ""
      }
    },
    {
      "file": {
        "channels": [
          "C123ABC456"
        ],
        "comments_count": 1,
        "created": 1507850315,
        "id": "F123ABC456",
        "name": "computer.gif",
        "reactions": [
          {
            "count": 1,
            "name": "stuck_out_tongue_winking_eye",
            "users": [
              "U123ABC456"
            ]
          }
        ],
        "size": 1639034,
        "title": "computer.gif",
        "user": "U123ABC456",
        "username": ""
      },
      "type": "file"
    }
  ],
  "ok": true,
  "response_metadata": {
    "next_cursor": "dGVhbTpDMUg5UkVTR0w="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `reactions:read` |
| User token scopes | `reactions:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user` | string | no | — | User whose reactions to list; defaults to the authed user. |
| `full` | boolean | no | — | `true` always returns the full list of reactions. |
| `count` | integer | no | `100` | Count value used for paging. |
| `page` | integer | no | `1` | Page number used for paging. |
| `cursor` | string | no | — | Pagination cursor taken from the previous `response_metadata.next_cursor`. Optional to send, but paging is mandatory: without it you only get the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | — | Maximum items to return. A response can hold fewer even when more remain. Example: `20`. |
| `team_id` | string | no | — | Encoded ID of the team to list reactions in. Required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `user_not_found` | The `user` value is invalid. |

## Notes

- Items include files, file comments, channel, group and direct messages. A message with several reactions from the user repeats as identical entries, one per reaction.
- Each item's `type` decides its fields: `message` (with `channel`), `file`, or `file_comment` (`file` and `comment`).
- `users` always contains the authenticated user but may be incomplete; `count` counts every user who made that reaction.
- The usage text describes paging data: `count` (up to 1000), `total` items reacted to, `page` (up to 100) and `pages`. The example response shows only `response_metadata.next_cursor`.
- `team_id` only applies to org-level tokens and is ignored with workspace tokens.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reactions methods](./README.md)
- [Scopes](../../scopes/README.md)
