---
source: https://docs.slack.dev/reference/events/entity_details_requested
---

# entity_details_requested

Fires when a user clicks a Work Object unfurl or refreshes its flexpane.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "entity_details_requested",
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
        "app_unfurl_url": "https://example.com/document/123?myquery=param",
        "event_ts": "123456789.1234566",
        "trigger_id": "1234567890123.1234567890123.abcdef01234567890abcdef012345689",
        "user_locale": "en-US",
        "channel": "C123ABC456",
        "message_ts": "1755035323.759739",
        "thread_ts": "1755035323.759739"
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

- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
