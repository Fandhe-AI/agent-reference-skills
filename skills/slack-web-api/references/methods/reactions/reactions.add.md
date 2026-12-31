---
source: https://docs.slack.dev/reference/methods/reactions.add
---

# reactions.add

Adds an emoji reaction to an item.

## Signature / Usage

```http
POST https://slack.com/api/reactions.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api reactions.add` |
| JavaScript (Bolt) | `app.client.reactions.add` |
| Python (Bolt) | `app.client.reactions_add` |
| Java (Bolt) | `app.client().reactionsAdd` |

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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `channel` | string | yes | — | Channel containing the message to react to. |
| `name` | string | yes | — | Name of the reaction emoji. Example: `thumbsup`. |
| `timestamp` | string | yes | — | Timestamp of the message to react to. |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_reacted` | This user/reaction pair already exists on the item. |
| `bad_timestamp` | The `timestamp` value is invalid. |
| `channel_not_found` | The `channel` value is invalid. |
| `external_channel_migrating` | A migration of the channel is in progress. |
| `invalid_name` | An invalid `name` was supplied. |
| `is_archived` | The specified channel is archived. |
| `message_not_found` | No message matches that `channel` and `timestamp`. |
| `no_access` | The user is not allowed to react to this canvas. |
| `no_item_specified` | The `channel` plus `timestamp` pair was not given. |
| `not_reactable` | The target (such as a `file` or `file_comment`) no longer accepts reactions, though messages still do. |
| `thread_locked` | The message is in a locked thread, so reactions are disabled. |
| `too_many_emoji` | The item has hit the limit of distinct emoji reactions. |
| `too_many_reactions` | You have added the maximum number of reactions allowed per person on this item. |

## Notes

- The `file` and `file_comment` arguments are deprecated; pass only `channel` and `timestamp`. Trying to react to a file or file comment raises `not_reactable`.
- For emoji with skin tone support, append `::skin-tone-` and a number from 2 to 6 to `name`, e.g. `thumbsup::skin-tone-6`.
- A `reaction_added` event is broadcast over the Events and RTM APIs.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [reactions methods](./README.md)
- [Scopes](../../scopes/README.md)
