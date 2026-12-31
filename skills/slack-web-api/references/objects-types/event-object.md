---
source: https://docs.slack.dev/reference/objects/event-object
---

# Event object

The common JSON wrapper around every event type delivered by the Events API.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "AXXXXXXXXX",
    "event": {
        "type": "name_of_event",
        "event_ts": "1234567890.123456",
        "user": "U123ABC456"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false,
        }
    ],
    "event_id": "Ev08MFMKH6",
    "event_time": 1234567890
}
```

## Notes

- The source example has a trailing comma after `is_enterprise_install`, so it is not strict JSON.

## Related

- [Event types](https://docs.slack.dev/reference/events)
- [Events API](https://docs.slack.dev/apis/events-api)
