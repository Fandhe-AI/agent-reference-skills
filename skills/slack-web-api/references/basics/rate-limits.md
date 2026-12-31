---
source: https://docs.slack.dev/apis/web-api/rate-limits
---

# Rate limits

Limits generally apply per API method, per workspace and per app, with per-minute windows for the Web API.

## Signature / Usage

Over the limit, HTTP APIs (incoming webhooks included) answer with the wait in seconds:

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 30
```

## Options / Props

| Feature | Limit | Notes |
| --- | --- | --- |
| Web API Tier 1 | 1+ per minute | Call rarely; small bursts tolerated |
| Web API Tier 2 | 20+ per minute | Occasional bursts |
| Web API Tier 3 | 50+ per minute | Typically paginated conversation or user lists |
| Web API Tier 4 | 100+ per minute | Generous bursts |
| Web API Special | Varies | See the method page; `chat.postMessage` allows about 1 message per second per channel plus a workspace-wide limit |
| Posting messages | 1 per second per channel, across all posting methods | Short bursts allowed, but delivery and display are not guaranteed |
| Incoming webhooks | 1 per second | Short bursts allowed |
| Events API deliveries | 30,000 per workspace per app per 60 minutes | Larger bursts sometimes allowed |
| Workflow event triggers | 10,000 per hour | |
| Workflow webhook triggers | 10 per minute | |
| Workflow step: AI summary | Team: 150 requests per minute, burst 300; per workflow: 1 per hour, burst 10 | |
| AI Generate step | 100 per day per workflow; 10 per hour per workflow with a message trigger; 50 per day for prompt test runs | |
| `users.profile.set` | 10 updates per minute for one user; 30 user profiles per minute per token | Some bursting allowed |
| `rtm.start`, `rtm.connect` (legacy) | 1 per minute | Some bursting; no reconnect until the window passes |
| RTM writes (legacy) | 1 per second | |

## Notes

- A 429 for one method does not block other methods, or the same method in other workspaces. It applies to every token the app holds for that workspace.
- All Slack plans get the same tier per method; tier values can change.
- `conversations.history` and `conversations.replies` drop to Tier 1 with at most 15 messages per request for [unlisted apps](https://docs.slack.dev/app-management/distribution#app-types), i.e. apps used outside their own org without Marketplace approval. Internal and Marketplace-approved apps are unaffected; each method page says which installs are covered.
- Cursor-paginated methods get the listed tier only when paginated; unpaginated calls are limited more strictly.
- Burst limits (concurrent rate) are not published. Design for 1 request per second per API call, treating anything higher as temporary.
- Persistently exceeding the message limit leads to rate limiting; over RTM it can disconnect or permanently disable the app.
- RTM disconnects clients that send messages over 16 kilobytes (whole JSON); keep channel messages within 4000 characters. Inbound RTM delivery is not rate limited.
- Slack may also rate limit other behaviour to counter abuse, not always with a descriptive error.

## Related

- [Pagination](./pagination.md)
- [HTTP request URLs](./http-request-urls.md)
- [`app_rate_limited` event](https://docs.slack.dev/reference/events/app_rate_limited)
