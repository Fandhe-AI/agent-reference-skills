---
source: https://docs.slack.dev/reference/methods/pins.list
---

# pins.list

Lists the items pinned in a channel.

## Signature / Usage

```http
GET https://slack.com/api/pins.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api pins.list` |
| JavaScript (Bolt) | `app.client.pins.list` |
| Python (Bolt) | `app.client.pins_list` |
| Java (Bolt) | `app.client().pinsList` |

Example success response:

```json
{
  "items": [
    {
      "channel": "C123ABC456",
      "created": 1508881078,
      "created_by": "U123ABC456",
      "message": {
        "permalink": "https://hitchhikers.slack.com/archives/C2U86NC6H/p1508197641000151",
        "pinned_to": [
          "C2U86NC6H"
        ],
        "text": "What is the meaning of life?",
        "ts": "1508197641.000151",
        "type": "message",
        "user": "U123ABC456"
      },
      "type": "message"
    },
    {
      "channel": "C123ABC456",
      "created": 1508880991,
      "created_by": "U123ABC456",
      "message": {
        "permalink": "https://hitchhikers.slack.com/archives/C2U86NC6H/p1508284197000015",
        "pinned_to": [
          "C123ABC456"
        ],
        "text": "The meaning of life, the universe, and everything is 42.",
        "ts": "1503289197.000015",
        "type": "message",
        "user": "U123ABC456"
      },
      "type": "message"
    }
  ],
  "ok": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `pins:read` |
| User token scopes | `pins:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Channel whose pinned items are returned. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `restricted_action` | The user may not view the channel. |

## Notes

- Each item's `type` decides its other fields: `message` has `message` and `channel`; `file` has `file`; `file_comment` has `file` and `comment`.
- Per item, `created` is the Unix time of pinning and `created_by` the encoded ID of the user who pinned it.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [pins methods](./README.md)
- [Scopes](../../scopes/README.md)
