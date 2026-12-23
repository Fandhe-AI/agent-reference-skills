---
source: https://firebase.google.com/docs/database/usage/monitor-usage
---

# Monitor usage and performance

Use the profiler, the Firebase console and Cloud Monitoring, from the quickest view to the most detailed one.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/database/usage/profile

```bash
firebase database:profile
```

### Cloud Monitoring

1. Open the Cloud Monitoring page and select or add a workspace for the project.
2. On **Dashboards**, create a dashboard and add a chart with the resource type **Firebase Realtime Database** and a metric.
3. On **Alerting**, create a policy with a condition on one of the metrics and add a notification channel.

## Options / Props

| Tool | Best for |
| --- | --- |
| Profiler | Current operations, speed and unindexed queries; no history, no billing estimate |
| Console **Usage** tab | Connections, storage, downloads and load; current billing period, 30 days or 24 hours |
| Cloud Monitoring | Individual metrics over time, dashboards and alerts |

All metric names start with `firebasedatabase.googleapis.com/`.

| Metric | Meaning |
| --- | --- |
| `io/database_load` | Share of capacity in use, by operation type; can exceed 100% for operations longer than a minute |
| `network/sent_bytes_count` | Payload plus protocol and encryption overhead; closest to the billed bandwidth |
| `network/sent_payload_and_protocol_bytes_count` | Payload plus protocol overhead |
| `network/sent_payload_bytes_count` | Payload only |
| `network/https_requests_count` | SSL connection requests; filter `reused_ssl_session` to see ticket reuse |
| `network/disabled_for_overages` | Outages from exceeded bandwidth or network limits |
| `storage/total_bytes` / `storage/limit` | Stored data and its limit (no storage limit on the Blaze plan) |
| `storage/disabled_for_overages` | Outages from exceeded storage limits |
| `rules/evaluation_count` | Rule evaluations by result: `ALLOW`, `DENY` or `ERROR` |

| `io/database_load` type | Operations |
| --- | --- |
| `admin` | Setting rules, reading project metadata |
| `auth` | Verifying credentials |
| `client_management` | Adding and removing connections, including disconnect operations |
| `get_shallow` / `get` | REST `GET` with and without `shallow=true` |
| `listen` | Initial data for listeners and one-time reads |
| `on_disconnect` | Registering disconnect operations |
| `put` / `update` | `set` or REST `PUT` / `update` or REST `PATCH` |
| `transaction` | Transactions and conditional REST requests |

## Notes

- Firebase sends email alerts when a plan limit is reached. Alerts before the limit are opt-in under **Firebase alerts** > **Settings**, and you need the required permission to receive them.
- The console can differ slightly from the billing report, which is final.
- A large gap between payload and sent bytes points to connection overhead. Check for timeouts, frequent connections and missing TLS session reuse.
- The full metric list is in the [Cloud Monitoring reference](https://cloud.google.com/monitoring/api/metrics_gcp_d_h#gcp-firebasedatabase).
- Source: https://firebase.google.com/docs/database/usage/monitor-performance (metrics and load types, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/profile (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/monitor-usage (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Profile a database](./usage-profile.md)
- [Billing](./usage-billing.md)
- [Optimize performance](./usage-optimize.md)
