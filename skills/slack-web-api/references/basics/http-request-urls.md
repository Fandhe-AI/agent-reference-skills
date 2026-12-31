---
source:
  - https://docs.slack.dev/apis/events-api/using-http-request-urls
  - https://docs.slack.dev/apis/events-api
---

# HTTP request URLs

One public URL per app receives all subscribed events by HTTP POST; it must pass a challenge and acknowledge each delivery quickly.

## Signature / Usage

Verification request sent when the URL is entered:

```json
{
    "token": "your-verification-token",
    "challenge": "your-challenge-string",
    "type": "url_verification"
}
```

Answer with HTTP 200 and the `challenge` value, as `text/plain`, `application/x-www-form-urlencoded` or `application/json`:

```http
HTTP 200 OK
Content-type: application/json

{"challenge":"your-challenge-string"}
```

Response header (on a non-200 reply) that stops retries of that event:

```http
x-slack-no-retry: 1
```

## Options / Props

| Delivery rule | Value |
| --- | --- |
| Response deadline | HTTP 2xx within 3 seconds |
| Redirects | `301` / `302` followed, at most 2 |
| Retries | 3: almost immediately, after 1 minute, after 5 minutes |
| Retry headers | `x-slack-retry-num` (`1` to `3`), `x-slack-retry-reason` |
| Delayed Events (opt-in) | Hourly retries for 24 hours after the 3 retries |
| Late events | Not delivered when more than 2 hours late, unless Delayed Events is on |
| Volume cap | 30,000 events per workspace per app per 60 minutes |

| `x-slack-retry-reason` | Cause |
| --- | --- |
| `http_timeout` | No response within 3 seconds |
| `too_many_redirects` | More than 2 redirects |
| `connection_failed` | Server unreachable (DNS, host) |
| `ssl_error` | SSL certificate could not be verified |
| `http_error` | Status outside the 2xx range |
| `unknown_error` | Anything else |

## Notes

- Enable **Event Subscriptions**, enter the URL (case-sensitive) and verify it before saving. **Retry** helps if a cold server timed out.
- The challenge needs no scope or subscription. For real events, verify requests with the [signing secret](https://docs.slack.dev/authentication/verifying-requests-from-slack).
- Acknowledge first and process from a queue.
- Subscriptions are temporarily disabled when more than 95% of delivery attempts in 60 minutes fail (SSL errors, over 3 seconds, more than 2 redirects, non-2xx). The app owner is emailed and can re-enable them in app settings (**Live App Settings** for Marketplace apps). Apps receiving under 1,000 events per hour are not disabled automatically.
- Retries count toward that failure limit.
- Beyond the volume cap, Slack sends `app_rate_limited` every minute the limit applies. Its fields are `token` (deprecated), `type`, `team_id`, `api_app_id` and `minute_rate_limited` (epoch time rounded to the minute).

## Related

- [Events API](./events-api.md)
- [Socket Mode](./socket-mode.md)
- [Rate limits](./rate-limits.md)
