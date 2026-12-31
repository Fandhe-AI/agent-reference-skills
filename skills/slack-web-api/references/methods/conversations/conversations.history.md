---
source: https://docs.slack.dev/reference/methods/conversations.history
---

# conversations.history

Returns the message and event history of a conversation.

## Signature / Usage

```http
GET https://slack.com/api/conversations.history
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.history` |
| JavaScript (Bolt) | `app.client.conversations.history` |
| Python (Bolt) | `app.client.conversations_history` |
| Java (Bolt) | `app.client().conversationsHistory` |

Example success response:

```json
{
  "ok": true,
  "messages": [
    {
      "type": "message",
      "user": "U123ABC456",
      "text": "I find you punny and would like to smell your nose letter",
      "ts": "1512085950.000216"
    },
    {
      "type": "message",
      "user": "U222BBB222",
      "text": "What, you want to smell my shoes better?",
      "ts": "1512104434.000490"
    }
  ],
  "has_more": true,
  "pin_count": 0,
  "response_metadata": {
    "next_cursor": "bmV4dF90czoxNTEyMDg1ODYxMDAwNTQz"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `groups:history`, `im:history`, `mpim:history`, `channels:history` |
| User token scopes | `groups:history`, `im:history`, `mpim:history`, `channels:history` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the conversation whose history is fetched. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `include_all_metadata` | boolean | no | — | Returns all metadata associated with messages. Example: `true`. |
| `inclusive` | boolean | no | — | Includes messages stamped exactly `oldest` or `latest`. Has no effect unless one of those timestamps is given. Example: `true`. |
| `latest` | string | no | — | Upper time bound: only messages earlier than this Unix timestamp are returned. Defaults to now. |
| `limit` | number | no | `100` | Maximum number of items to return, up to 999. Fewer may come back even before the history is exhausted. Example: `20`. |
| `oldest` | string | no | `0` | Lower time bound: only messages later than this Unix timestamp are returned. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_is_limited_access` | The user can't access the channel; applies only to private Salesforce record channels. |
| `channel_not_found` | An invalid `channel` was passed. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `invalid_metadata_filter_keys` | `metadata_keys_to_include` must be a valid JSON array of strings. |
| `invalid_ts_latest` | The `latest` value is not valid. |
| `invalid_ts_oldest` | The `oldest` value is not valid. |
| `not_in_channel` | The token lacks access to the channel; only user tokens can access public channels they have not joined. |
| `restricted_action` | The user does not have rights to do this. |

## Notes

- Token access, each with the relevant `*:history` scope: app-level and bot tokens reach conversations the app or bot belongs to; user tokens reach all public ones and private ones the user is in. Legacy bot user tokens reach only DMs and multi-party DMs.
- Unlisted non-Marketplace apps (installed outside their own org) get Tier 1 (1 request per minute) and `limit` max and default 15. Applies to apps created after May 29, 2025 and new installs after that date; earlier installs, internal and Marketplace apps keep Tier 3 and max 999.
- Cursor pagination: set `limit` under `1000` (no more than `200` recommended) and pass `response_metadata.next_cursor` back as `cursor`. Omitting both `oldest` and `latest` reads the entire history.
- Time pagination (usable with cursors): up to 100 messages between `oldest` and `latest`, newest first. If `has_more` is `true`, repeat with the final message's `ts` as `latest`. Messages exactly at a boundary are excluded unless `inclusive` is `true`.
- To fetch one message, set `oldest` to its `ts`, `inclusive` to `true` and `limit` to `1`.
- For a message in a thread use `conversations.replies`; `chat.getPermalink` gives a permalink for any message.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
