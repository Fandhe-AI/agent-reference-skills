---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API rate limits

The Origin API uses a shared per-principal point budget that resets on a fixed one-minute window.

## Signature / Usage

A request over budget returns HTTP `429`:

```json
{
  "code": 8,
  "message": "Rate limit exceeded: 3000 points per minute for this installation. Retry after 60s.",
  "details": []
}
```

## Options / Props

Budgets:

| Principal | Default budget |
| --- | --- |
| Installation access token | 3,000 points/minute |
| App JWT | 6,000 points/minute |
| Grok Build user or service account | 600 points/minute |

Costs:

| Cost | Operations |
| --- | --- |
| 0 | Get Rate Limit. Status only; does not consume points. |
| 1 | Most read endpoints, plus Create Installation Access Token |
| 5 | Ordinary writes, plus these heavier reads: Get Commit, List Commit Files, List Comparison Files, List Pull Request Files, Get Repo Tarball, Grep Contents, and Search Pull Requests |
| 10 | Create App, Create Repo, Create Commit From Files, Merge Pull Request, Prepare Pull Request Merge Ref, Get Pull Request Mergeability, Replace Inbound IP Allowlist Entries, and Transition Repo Mirror |

Response headers (charged responses and Get Rate Limit):

| Header | Description |
| --- | --- |
| `X-RateLimit-Limit` | Points available in the current window for this principal |
| `X-RateLimit-Remaining` | Points left in the current window |
| `X-RateLimit-Used` | Points consumed in the current window |
| `X-RateLimit-Reset` | Unix timestamp (UTC seconds) when the window resets |
| `X-RateLimit-Resource` | Always `core` for the shared public API budget |

## Notes

- Every endpoint charges a fixed cost before the handler runs; authentication and authorization failures are not charged. Add/Set Pull Request Labels also charge 5 points per label that `createMissing` creates.
- `X-RateLimit-Reset` advertises a full 60-second window; the counter's window starts at the first charged request in a burst.
- On `429`, `Retry-After` is the seconds left in the window plus one, from `2` to `60` (`60` when Origin can't read the window). Use backoff with jitter when callers share one installation token.
- Git over HTTPS meters a separate budget with `X-RateLimit-Resource` set to `git`.
- Grok Build can raise per-app minute budgets for design partners.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-07)

## Related

- [API overview](./api-overview.md)
- [Conventions](./api-conventions.md)
