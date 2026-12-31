---
source: https://docs.slack.dev/reference/events/entity_comments_requested
---

# entity_comments_requested

Asks your app for comments when a user opens, refreshes or pages through the comments tab of a Work Object flexpane.

## Signature / Usage

```jsonc
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "entity_comments_requested",
        "user": "U0123456",
        "external_ref": {
            "id": "123",
            "type": "my-type"
        },
        "entity_url": "https://example.com/document/123",
        "link": {
            "url": "https://example.com/document/123",
            "domain": "example.com"
        },
        "cursor": "your_app_sourced_pagination_cursor",
        "limit": 100,
        "thread_root_id": "comment-unique-id-001", // present when the replies for a specific comment thread are being requested
        "event_ts": "123456789.1234566",
        "trigger_id": "1234567890123.1234567890123.abcdef01234567890abcdef012345689"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Answer by calling `entity.presentComments` with the requested comments.
- With `thread_root_id` present, return that thread's replies; without it, return only top-level comments.
- `cursor`, when present, is the pagination cursor your app returned earlier; use it to serve the next page.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed. It contains a comment, so it is not strict JSON.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
