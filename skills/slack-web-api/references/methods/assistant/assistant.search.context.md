---
source: https://docs.slack.dev/reference/methods/assistant.search.context
---

# assistant.search.context

Searches messages, files, channels and users across a Slack organization.

## Signature / Usage

```http
POST https://slack.com/api/assistant.search.context
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api assistant.search.context` |
| JavaScript (Bolt) | `app.client.assistant.search.context` |
| Python (Bolt) | `app.client.assistant_search_context` |
| Java (Bolt) | `app.client().assistantSearchContext` |

Example success response:

```json
{
  "ok": true,
  "results": {
    "messages": [
      {
        "author_user_id": "U0123456",
        "team_id": "T0123456",
        "channel_id": "C0123456",
        "message_ts": "123456.7890",
        "content": "Hey team, we'll be kicking off our mobile UX revamp for the Gizmo App...",
        "is_author_bot": false,
        "permalink": "https://mycompany.slack.com/archives/C012345ABC/p123456789"
      }
    ]
  },
  "response_metadata": {
    "next_cursor": "Q1VSUkVOVF9QQUdFOjI="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `search:read.public`, `search:read.files`, `search:read.users` |
| User token scopes | `search:read.public`, `search:read.private`, `search:read.im`, `search:read.mpim`, `search:read.files`, `search:read.users` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `query` | string | yes | — | User prompt or search query. Example: `What is project gizmo?`. |
| `action_token` | string | no | — | The `action_token` received in a message event, passed back unchanged. Example: `12345.98765.abcd2358fdea`. |
| `channel_types` | array | no | `public_channel` | Comma-separated mix of `public_channel`, `private_channel`, `mpim`, `im`. Values: `public_channel`, `private_channel`, `mpim`, `im`. Example: `public_channel,private_channel`. |
| `content_types` | array | no | `messages` | Comma-separated mix of `messages`, `files`, `channels`, `users`. Values: `messages`, `files`, `enterprise`, `channels`, `users`. Example: `messages,files`. |
| `include_bots` | boolean | no | — | Whether to include bots in results. Example: `true`. |
| `include_deleted_users` | boolean | no | — | Include deleted users in user results; default false. Example: `false`. |
| `before` | integer | no | — | UNIX timestamp; only results before it. Example: `1754670081`. |
| `after` | integer | no | — | UNIX timestamp; only results after it. Example: `1754670081`. |
| `include_context_messages` | boolean | no | — | Include messages surrounding each main result; default false. Example: `true`. |
| `context_channel_id` | — | no | — | Channel ID used as context to scope the search where applicable. |
| `cursor` | string | no | — | Pagination cursor from a previous response; leave blank on the first request. Example: `asf91j9jfd`. |
| `limit` | integer | no | — | Number of results, default and maximum 20. Example: `20`. |
| `sort` | string | no | `score` | Sort field: `score` (default) or `timestamp`. Values: `score`, `timestamp`. |
| `sort_dir` | string | no | `desc` | Sort direction, default `desc`. Values: `asc`, `desc`. |
| `include_message_blocks` | boolean | no | — | Whether to return message blocks. |
| `highlight` | boolean | no | — | Highlight the search query in results; default false. |
| `term_clauses` | array | no | — | 1 to 5 term strings (1 to 500 characters each); results must match every clause (conjunctive normal form). |
| `modifiers` | string | no | — | Modifiers only, as `modifier:value` (1 to 500 characters); results must match them. Currently affects only term clauses. Example: `has:pin before:yesterday`. |
| `include_archived_channels` | boolean | no | — | Include archived channels in results. |
| `disable_semantic_search` | boolean | no | — | `true` restricts to keyword search; default false. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `assistant_search_context_disabled` | There is a problem returning search results; wait, then retry. |
| `context_channel_not_found` | `context_channel_id` is invalid or the user may not view it. |
| `feature_not_enabled` | The current workspace cannot use this feature. |
| `internal_error` | An internal error occurred. |
| `invalid_action_token` | The `action_token` is invalid, expired, or was not issued to the app whose token is sent with it. |
| `invalid_cursor` | The given `cursormark` is not valid. |
| `missing_query` | The query is missing. |
| `missing_scope` | The token's scopes do not allow the requested channel types. |
| `query_too_long` | The query is too long. |
| `rate_limited` | A rate limit was hit. |
| `restricted_action` | The caller is a guest or not an active workspace member. |

### Warnings

| Code | Meaning |
| --- | --- |
| `content_type_search_failed` | Some requested content types couldn't be searched, so their results are missing, not empty; see `failed_content_types`. |
| `search_page_limit_reached` | This is the last retrievable page although more results exist; narrow the query. |

## Notes

- For apps using AI features. Bot token calls require an `action_token`; user token calls do not. `is_author_bot` marks bot messages and `permalink` can be cited as a source.
- At most 20 results per page; follow `next_cursor`. Page depth is capped: the last fetchable page with more matches has `page_limit_reached: true`, a `search_page_limit_reached` warning and an empty `next_cursor`, so narrow the query.
- Top results carry `context_messages` (before and after, possibly empty; kept within the thread for threaded messages). Semantic retrieval works only with `sort` = `score`; `timestamp` uses keyword search and can return a different set of matches.
- Search-bar filters go in `query`, or in `modifiers` with `term_clauses` (each clause: space-separated terms, at least one must match per clause). Wrap channel and user IDs as `<#...>` and `<@...>`; `before:`, `after:`, `on:`, `during:` take `YYYY-MM-DD`. Include channels in `content_types` to search names.
- Extra filters: `type:pdf` for a single filetype (the docs name a `types` filter for several, yet its example reads `type:pdf,pptx,png`), `threads:all` or `threads:replies`, `has:pin`, `has:reaction`, `has:file`, `has:` a link or emoji, `hasmy:` your emoji reaction.
- Also `is:saved`, `is:thread`, `is:dm`; `with:<@U12345>` (DMs, MPDMs or threads with that user); `creator:<@U12345>` (canvases and lists they created).
- Rate limits: most teams get 10+ requests per minute (larger teams up to 400+), and each user is also held to 10 per minute with bursts. Cursor pages count too, so aim for fewer than 10 calls per user question.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [assistant methods](./README.md)
- [Scopes](../../scopes/README.md)
