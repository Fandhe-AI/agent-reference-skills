---
source: https://docs.slack.dev/reference/events/app_rate_limited
---

# app_rate_limited

Warns that your app's event subscriptions are being rate limited.

## Signature / Usage

```json
{
    "token": "Jhj5dZrVaK7ZwHHjRyZWjbDl",
    "type": "app_rate_limited",
    "team_id": "T123456",
    "minute_rate_limited": 1518467820,
    "api_app_id": "A123456"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- The whole payload is the event; there is no inner event. It arrives automatically, with no subscription needed, when subscriptions are rate limited or disabled.
- Rate limiting currently starts above 30,000 events per hour from one workspace.
- Subscriptions may also be limited and disabled when the app fails to answer deliveries with HTTP 200 OK, at a 5% level over the past 60 minutes.
- `minute_rate_limited` is an epoch time rounded to the minute limiting began; `team_id` is the affected workspace and `api_app_id` your app.
- `type` is `app_rate_limited`. `token` is the old shared verification token, deprecated in favor of signing secrets.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
