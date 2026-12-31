---
source: https://docs.slack.dev/reference/methods/pins.remove
---

# pins.remove

Unpins an item from a channel.

## Signature / Usage

```http
POST https://slack.com/api/pins.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api pins.remove` |
| JavaScript (Bolt) | `app.client.pins.remove` |
| Python (Bolt) | `app.client.pins_remove` |
| Java (Bolt) | `app.client().pinsRemove` |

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
| Bot token scopes | `pins:write` |
| User token scopes | `pins:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Channel that holds the pinned item. |
| `timestamp` | string | no | — | Timestamp of the message to unpin. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_timestamp` | The `timestamp` value is invalid. |
| `channel_not_found` | `channel` is missing or invalid. |
| `external_channel_migrating` | An active migration of the channel is in progress. |
| `file_comment_not_found` | The `file_comment` value matches no existing file comment. |
| `file_not_found` | The `file` value refers to no existing file. |
| `message_not_found` | No message matches that `channel` and `timestamp`. |
| `no_item_specified` | Specify one of `file`, `file_comment`, or `timestamp`. |
| `no_pin` | No such pin was found. |
| `not_pinned` | The item is not pinned in the channel. |
| `restricted_action` | The user may not unpin items from the channel. |

## Notes

- Handles files, file comments, channel messages and group messages. The usage text requires `channel` along with one of `file`, `file_comment` or `timestamp`, although only `channel` and `timestamp` appear among the listed arguments.
- The pin is deleted and a `pin_removed` event is broadcast over the RTM API.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [pins methods](./README.md)
- [Scopes](../../scopes/README.md)
