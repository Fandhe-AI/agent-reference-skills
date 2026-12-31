---
source: https://docs.slack.dev/apis/web-api/pagination
---

# Pagination

Most list methods return results in portions, usually through cursors; each method's reference page states which scheme it uses.

## Signature / Usage

```http
GET https://slack.com/api/users.list?limit=2
Authorization: Bearer xoxb-your-token
```

Adapted (not in the official docs): the user objects in `members` are left out.

```json
{
    "ok": true,
    "members": [],
    "response_metadata": {
        "next_cursor": "dXNlcjpVMEc5V0ZYTlo="
    }
}
```

Next page, with the trailing `=` URL-encoded as `%3D`:

```http
GET https://slack.com/api/users.list?limit=2&cursor=dXNlcjpVMEc5V0ZYTlo%3D
Authorization: Bearer xoxb-your-token
```

## Options / Props

| Name | Where | Description |
| --- | --- | --- |
| `cursor` | request | Previous `next_cursor`; omit for the first page |
| `limit` | request | Maximum items per call; 100-200 recommended, maximum 1000 (may change and vary by method) |
| `response_metadata.next_cursor` | response | Empty, null or absent when nothing is left |

| Scheme | Methods |
| --- | --- |
| Cursor | `conversations.history`, `conversations.list`, `conversations.members`, `conversations.replies`, `files.info`, `reactions.list`, `stars.list`, `users.list`, and the deprecated `groups.list`, `im.list`, `mpim.list` |
| Timeline (`oldest`, `latest`, `inclusive`), all deprecated | `channels.history`, `groups.history`, `im.history`, `mpim.history` |
| Numbered pages (`page`, `count` and similar) | `files.list`, `search.all`, `search.files`, `search.messages` |

## Notes

- A page can hold fewer than `limit` items even when more exist. Decide completion from `next_cursor`, not from the result count.
- Cursors expire. Pausing for a rate limit window is fine; do not store them for hours or days.
- `invalid_cursor` is the only pagination-specific error (garbled, mis-encoded or too old cursor).
- Invalid `limit` values are silently adjusted.
- Cursor pagination is mandatory on some methods and gets better rate limit treatment.

## Related

- [Rate limits](./rate-limits.md)
- [Web API basics](./web-api.md)
