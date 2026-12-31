---
source: https://docs.slack.dev/reference/methods/reactions.get
---

# reactions.get

Returns the reactions on one item.

## Signature / Usage

```http
GET https://slack.com/api/reactions.get
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reactions.get` |
| JavaScript (Bolt) | `app.client.reactions.get` |
| Python (Bolt) | `app.client.reactions_get` |
| Java (Bolt) | `app.client().reactionsGet` |

Example success response:

```json
{
  "ok": true,
  "type": "message",
  "message": {
    "type": "message",
    "text": "Hi there!",
    "user": "W123456",
    "ts": "1648602352.215969",
    "team": "T123456",
    "reactions": [
      {
        "name": "grinning",
        "users": [
          "W222222"
        ],
        "count": 1
      },
      {
        "name": "question",
        "users": [
          "W333333"
        ],
        "count": 1
      }
    ],
    "permalink": "https://xxx.slack.com/archives/C123456/p1648602352215969"
  },
  "channel": "C123ABC456"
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | no | — | Channel containing the message whose reactions you want. Example: `C0NF841BK`. |
| `file` | string | no | — | File whose reactions you want. Example: `F1234567890`. |
| `file_comment` | string | no | — | File comment whose reactions you want. |
| `full` | boolean | no | — | `true` always returns the full list of reactions. |
| `timestamp` | string | no | — | Timestamp of the message whose reactions you want. Example: `1524523204.000192`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_timestamp` | The `timestamp` value is invalid. |
| `channel_not_found` | An invalid `channel` was passed. |
| `file_comment_not_found` | The `file_comment` value matches no existing file comment. |
| `file_not_found` | The `file` value refers to no existing file. |
| `message_not_found` | No message matches that `channel` and `timestamp`. |
| `no_item_specified` | Provide `file`, `file_comment`, or `channel` together with `timestamp`. |

## Notes

- The item can be a file, file comment, channel message, group message or direct message.
- Its `type` decides the other fields: `message` has `message` and `channel`; `file` has `file`; `file_comment` has `file` and `comment`.
- `users` always contains the authenticated user but may omit some reactors, while `count` covers everyone and can exceed `users.length`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reactions methods](./README.md)
- [Scopes](../../scopes/README.md)
