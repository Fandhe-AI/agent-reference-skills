---
source: https://firebase.google.com/docs/perf-mon/network-traces
---

# Network request traces

Automatic traces of HTTP/S requests, grouped by URL pattern.

## Signature / Usage

The URL pattern:

```text
example.com/*/animals/**
```

It matches these requests:

```text
example.com/singapore/animals
example.com/australia/animals/spiders
example.com/australia/animals/marsupials/koala.png
```

## Options / Props

| Metric | Web | Apple, Android |
| --- | --- | --- |
| Response time | Yes | Yes |
| Response payload size | Yes | Yes |
| Request payload size | No | Yes |
| Success rate (codes 100 to 399) | No | Yes |

| Pattern | Origin |
| --- | --- |
| Custom URL pattern | You create it; always matched first |
| Automatic URL pattern | Derived from recent requests; changes over time |
| **Uncategorized** | Broad automatic pattern for everything else |

## Notes

- Each request counts for exactly one pattern. New patterns apply only to future requests.
- Web metrics come from the `PerformanceResourceTiming` browser API. The payload size can be `0` for cross-origin or cached responses, and failed requests are not reported.
- Custom network request traces exist only for Apple and Android apps, for libraries that the SDK does not cover. They have the same metrics and no custom metrics. On web, wrap the call in a [custom code trace](./custom-code-traces.md).
- Source: https://firebase.google.com/docs/perf-mon/network-traces (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/perf-mon/custom-network-traces (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Custom URL patterns](./custom-url-patterns.md)
