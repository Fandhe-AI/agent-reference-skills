---
source: https://docs.slack.dev/reference/methods/reactions.remove
---

# reactions.remove

Removes an emoji reaction from an item.

## Signature / Usage

```http
POST https://slack.com/api/reactions.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reactions.remove` |
| JavaScript (Bolt) | `app.client.reactions.remove` |
| Python (Bolt) | `app.client.reactions_remove` |
| Java (Bolt) | `app.client().reactionsRemove` |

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
| Bot token scopes | `reactions:write` |
| User token scopes | `reactions:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `name` | string | yes | — | Name of the reaction emoji. Example: `thumbsup`. |
| `file` | string | no | — | File to remove the reaction from. |
| `file_comment` | string | no | — | File comment to remove the reaction from. |
| `channel` | string | no | — | Channel containing the message to remove the reaction from. |
| `timestamp` | string | no | — | Timestamp of the message to remove the reaction from. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_timestamp` | The `timestamp` value is invalid. |
| `channel_not_found` | No channel matching the specification was found. |
| `external_channel_migrating` | The channel containing the reaction is being migrated. |
| `file_comment_not_found` | The `file_comment` value matches no existing file comment. |
| `file_not_found` | The `file` value refers to no existing file. |
| `invalid_name` | An invalid `name` was supplied. |
| `message_not_found` | No message matches that `channel` and `timestamp`. |
| `no_access` | The requester lacks permission for this action on the item. |
| `no_item_specified` | Provide `file`, `file_comment`, or `channel` together with `timestamp`. |
| `no_reaction` | The reaction does not exist, or you are not the one who originally added it. |
| `thread_locked` | The message is in a locked thread, so reactions are disabled. |

## Notes

- Specify `file`, `file_comment`, or both `channel` and `timestamp`. Items may be files, file comments, or channel, group or direct messages.
- A `reaction_removed` event for the calling user is broadcast over the RTM API.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reactions methods](./README.md)
- [Scopes](../../scopes/README.md)
