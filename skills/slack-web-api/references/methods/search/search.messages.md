---
source: https://docs.slack.dev/reference/methods/search.messages
---

# search.messages

Finds messages that match a search query.

## Signature / Usage

```http
GET https://slack.com/api/search.messages
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api search.messages` |
| JavaScript (Bolt) | `app.client.search.messages` |
| Python (Bolt) | `app.client.search_messages` |
| Java (Bolt) | `app.client().searchMessages` |

Example success response:

```json
{
  "messages": {
    "matches": [
      {
        "channel": {
          "id": "C12345678",
          "is_ext_shared": false,
          "is_mpim": false,
          "is_org_shared": false,
          "is_pending_ext_shared": false,
          "is_private": false,
          "is_shared": false,
          "name": "general",
          "pending_shared": []
        },
        "iid": "cb64bdaa-c1e8-4631-8a91-0f78080113e9",
        "permalink": "https://hitchhikers.slack.com/archives/C12345678/p1508284197000015",
        "team": "T12345678",
        "text": "The meaning of life the universe and everything is 42.",
        "ts": "1508284197.000015",
        "type": "message",
        "user": "U2U85N1RV",
        "username": "roach"
      },
      {
        "channel": {
          "id": "C12345678",
          "is_ext_shared": false,
          "is_mpim": false,
          "is_org_shared": false,
          "is_pending_ext_shared": false,
          "is_private": false,
          "is_shared": false,
          "name": "random",
          "pending_shared": []
        },
        "iid": "9a00d3c9-bd2d-45b0-988b-6cff99ae2a90",
        "permalink": "https://hitchhikers.slack.com/archives/C12345678/p1508795665000236",
        "team": "T12345678",
        "text": "The meaning of life the universe and everything is 101010",
        "ts": "1508795665.000236",
        "type": "message",
        "user": "",
        "username": "robot overlord"
      }
    ],
    "pagination": {
      "first": 1,
      "last": 2,
      "page": 1,
      "page_count": 1,
      "per_page": 20,
      "total_count": 2
    },
    "paging": {
      "count": 20,
      "page": 1,
      "pages": 1,
      "total": 2
    },
    "total": 2
  },
  "ok": true,
  "query": "The meaning of life the universe and everything"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `search:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `query` | string | yes | — | Text to search for. Example: `pickleface`. |
| `count` | integer | no | `20` | Results per page, at most `100`. |
| `highlight` | boolean | no | — | `true` adds highlight markers around matching query terms. Example: `true`. |
| `page` | integer | no | `1` | Page number used for paging. |
| `cursor` | string | no | — | Cursormark pagination: send `*` on the first call, then the `next_cursor` from the previous response. |
| `sort` | string | no | `score` | Sort matches by `score` or `timestamp`. Example: `timestamp`. |
| `sort_dir` | string | no | `desc` | Sort direction: `asc` or `desc`. Values: `asc`, `desc`. Example: `asc`. |
| `team_id` | string | no | — | Encoded ID of the team to search. Required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `no_query` | The query is missing. |

## Notes

- Legacy method: Slack recommends the Real-time Search API (`assistant.search.context`) instead. `team_id` matters only with org-level tokens and is ignored for workspace tokens.
- With a user token, the search filters chosen in the Slack UI affect results. Several matches close together yield just one; with `highlight=true` you can tell matching items from context items.
- Corrected from the official docs: the page's prose writes `highlights=true`, but the argument is `highlight`.
- `previous`, `previous_2`, `next` and `next_2` are deprecated and stopped being returned from December 3, 2020.
- Narrow by conversation with `in:channel_name`, `in:group_name` or `in:<@UserID>`, and by sender with `from:<@UserID>` or `from:botname`. With several terms, users and channels also match at lower priority.
- IM results have `type` `"im"` and put the other user's ID in `channel.name`; private group results use `"group"`.
- The `highlight` parameter marks matched terms with UTF-8 markers for clients to replace. `count` and `page` each max out at `100`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [search methods](./README.md)
- [Scopes](../../scopes/README.md)
