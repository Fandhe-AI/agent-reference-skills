---
source: https://firebase.google.com/docs/database/usage/billing
---

# Billing

You pay for stored data and for all outbound traffic, including protocol and encryption overhead.

## Signature / Usage

Find expensive reads and unindexed queries with the profiler. It does not estimate the bill:

Snippet taken from https://firebase.google.com/docs/database/usage/profile

```bash
firebase database:profile
```

## Options / Props

| Plan | Included |
| --- | --- |
| Spark | 1 GB stored and 10 GB/month downloaded |
| Blaze | The same amount at no cost, then usage is billed; storage is $5 per GB/month, evaluated daily |

| Billed traffic | Detail |
| --- | --- |
| Downloaded data | Usually most of the cost |
| Protocol overhead | Realtime protocol, WebSocket and HTTP headers |
| SSL overhead | About 3.5 KB for the first handshake, tens of bytes per message |
| Console | Data read and written in the Firebase console |

| Optimization | How |
| --- | --- |
| Fewer connections | Use the SDKs instead of many REST requests; with REST, use keep-alive or server-sent events |
| Smaller reads | Add queries, attach listeners deep in the tree, use `onValue()` instead of repeated one-time reads |
| Indexes | Add `.indexOn` for every query |
| TLS session tickets | Cheaper reconnections |
| Security Rules | Stop unauthorized downloads |
| Storage | Delete unused and duplicate data |

## Notes

- Requests denied by Security Rules are billed too. The location does not change the price.
- **Budget alerts do not cap usage or charges.** They only notify you.
- The **Usage** tab in the console shows connections, storage, downloads and load. The billing report is the final number.
- Prices were read on 2026-12-23 and can change: see the [pricing page](https://firebase.google.com/pricing).
- Source: https://firebase.google.com/docs/database/usage/profile (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/monitor-usage (billing report, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/billing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Optimize performance](./usage-optimize.md)
- [Monitor usage and performance](./usage-monitor-usage.md)
