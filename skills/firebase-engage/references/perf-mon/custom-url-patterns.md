---
source: https://firebase.google.com/docs/perf-mon/custom-url-patterns
---

# Custom URL patterns

Group network requests under your own URL patterns, and decide which response codes count as success.

## Signature / Usage

```text
example.com/foo/baz
example.com/*/baz
example.com/foo/*
example.com/foo/**
*.example.com/foo
```

## Options / Props

| Pattern | Matches | Does not match |
| --- | --- | --- |
| `example.com/foo/baz` | Exactly this URL | |
| `example.com/*/baz` | `example.com/foo/baz`, `example.com/bar/baz` | |
| `example.com/foo/*` | `example.com/foo/baz` | `example.com/foo` |
| `example.com/foo/**` | `example.com/foo`, `example.com/foo/baz/more/segments` | |
| `*.example.com/foo` | `bar.example.com/foo` | |

| Limit | Value |
| --- | --- |
| Patterns per app | 400 |
| Patterns per domain and app | 100 |

| Task | Where | Permission |
| --- | --- | --- |
| Create or remove a pattern | **Network requests** subtab | Owner or Editor |
| Success rate | Menu of the pattern row, **Configure success rate** | `firebaseperformance.config.update` |

## Notes

- If several patterns match, the most specific one wins, compared from left to right: plain text, then `*`, then `**`. `example.com/books/dog` goes to `example.com/books/*`, not to `example.com/*/dog`.
- File extension patterns such as `*.png` are not supported.
- It can take up to 12 hours until a new pattern collects data. Older data is not regrouped.
- After you remove a pattern, its data stays visible until the retention period ends. Future requests go to the next matching pattern.
- Counting an expected code such as 404 as success also applies only to new data. Configure it on custom patterns, because automatic patterns can change. Web apps do not have a success rate metric.
- Source: https://firebase.google.com/docs/perf-mon/custom-url-patterns (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Network request traces](./network-traces.md)
- [Alerts](./alerts.md)
