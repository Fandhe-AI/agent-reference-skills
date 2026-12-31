---
source: https://docs.slack.dev/reference/methods/pins.add
---

# pins.add

Pins an item to a channel.

## Signature / Usage

```http
POST https://slack.com/api/pins.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api pins.add` |
| JavaScript (Bolt) | `app.client.pins.add` |
| Python (Bolt) | `app.client.pins_add` |
| Java (Bolt) | `app.client().pinsAdd` |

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
| `channel` | string | yes | — | Channel in which to pin the message; `timestamp` is needed too. |
| `timestamp` | string | no | — | Timestamp of the message being pinned; `channel` is needed too. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_pinned` | The item is already pinned in that channel. |
| `bad_timestamp` | The `timestamp` value is invalid. |
| `channel_not_found` | `channel` is missing or invalid. |
| `external_channel_migrating` | An active migration of the channel is in progress. |
| `file_not_found` | No such file was found. |
| `file_not_shared` | The `file` is neither public nor shared to the channel. |
| `message_not_found` | No message matches that `channel` and `timestamp`. |
| `no_item_specified` | Specify one of `file`, `file_comment`, or `timestamp`. |
| `not_in_channel` | The item is not in the channel. |
| `not_pinnable` | Messages of this type cannot be pinned. |
| `restricted_action` | The user may not pin items in the channel. |
| `too_many_pins` | The channel has too many pins. |

## Notes

- In practice both `channel` (public or private channel ID) and `timestamp` (the `ts` of a message there) are needed.
- Success broadcasts a `pin_added` event over the Events and RTM APIs.
- Channel join messages, files and file comments cannot be pinned (`not_pinnable`), although files and comments could be in the past.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [pins methods](./README.md)
- [Scopes](../../scopes/README.md)
