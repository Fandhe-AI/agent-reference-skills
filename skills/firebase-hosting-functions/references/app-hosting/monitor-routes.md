---
source: https://firebase.google.com/docs/app-hosting/monitor-routes
---

# Route-based monitoring

Route-based monitoring aggregates Cloud Logging data into metrics for each route.

## Signature / Usage

In **App Hosting**, select the backend, open **Routes**, and click **Register routes**. A route to register is, for example, a handler such as this one:

Snippet taken from https://firebase.google.com/docs/app-hosting/logging
```javascript
export async function GET(request) {
  console.log("Handling GET request");
  return Response.json({ message: "Hello, world!" });
}
```

New patterns affect only future requests. Metrics: request count, 4xx and 5xx errors, p95 latency, and [CDN cache](./optimize-cache.md) hit rate, for the selected period.

## Options / Props

| Pattern syntax | Matches |
| --- | --- |
| plain text | An exact segment: `/foo/baz` |
| `*` | Any string in one segment: `/*/baz`, `/foo/*` (not `/foo`) |
| `**` | An arbitrary suffix: `/foo/**` also matches `/foo` |

## Notes

- Patterns start with `/` and have no empty segments. Extension globs such as `*.png` are not supported.
- Up to 20 routes can be registered.
- **Overlapping patterns**: the official page describes this in two ways that do not agree. "Register routes" says that each request is mapped to the most specific matching pattern; the edge-behavior note says that requests are counted for all matching patterns. No other App Hosting page settles it. Register patterns that do not overlap, or check the counts in your own project before you add up or compare routes.
- The same note says that `/foo/baz` counts for `/*`, although the page defines `*` as a single path segment.
- The feature needs Cloud Logging [log-based metrics](https://cloud.google.com/stackdriver/pricing#log-based-metrics), which may increase logging usage and cost.
- Source: https://firebase.google.com/docs/app-hosting/monitor-routes (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [View logs and metrics](./logging.md)
- [Cache app content](./optimize-cache.md)
