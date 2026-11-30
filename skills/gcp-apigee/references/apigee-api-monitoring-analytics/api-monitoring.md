---
source: https://docs.cloud.google.com/apigee/docs/api-monitoring
---

# API Monitoring

API Monitoring gives near real-time insight into API traffic and performance so you can diagnose issues quickly. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It also covers the three views: Timeline, Investigate and Recent.

## Signature / Usage

### Cloud Monitoring metric behind proxy response counts

API Monitoring can be supported by Cloud Monitoring tools. The metric below is the one used for response-count alerts (see [alerts-notifications.md](./alerts-notifications.md)).

```text
apigee.googleapis.com/proxy/response_count
```

### Accessing API Monitoring

In the Google Cloud console, go to **Apigee > Proxy Development > API monitoring** and pick a view in the **View** menu.

### Timeline view

Timelines of recent API traffic. Graphs (choose them in the **Graphs** menu): Proxy Total Traffic (requests per 1 minute interval), Proxy Error Rate (4xx and 5xx errors divided by total traffic in each interval), Proxy Latencies Percentile (50th, 90th, 95th, 99th), Target Total Traffic, Target Error Rate, Target Latencies Percentile.

### Investigate view

Pivot tables of metrics and attributes for all API traffic. Default tables: Fault Code by Time, Fault Code by Status Code, Fault Source by Proxy. Each cell is a response count; click a cell to see its distribution by fault code, status code and other attributes in the right-hand pane. Toggle **Show 2xx Status Code** off to show only non-2xx responses.

Suggested diagnosis flow after a 5xx error-rate alert: Fault Code by Time (last hour), then Fault Code by Status Code, then the fault code by proxy matrix, then set up an alert.

### Recent view

Three treemaps, one rectangle per proxy sized by traffic and colored by: Incidents by Proxy (incidents triggered by alerts), Proxy Error Rate by Proxy, Max Proxy Latency p50 (in ms) by Proxy. Hover a rectangle to see traffic and error rate; click a cell for the distribution of its data.

## Options / Props

### Roles required

| Role | Purpose |
|------|---------|
| `roles/apigee.readOnlyAdmin` | Access API Monitoring |
| `roles/monitoring.viewer` | Access API Monitoring |

### Graph options (all views)

| Option | Description |
|--------|-------------|
| ALERT | Set up alerts and notifications for events such as spikes in traffic or latencies |
| View | Timeline, Investigate or Recent |
| Graphs | Graphs to display; shown in the order selected, most recent first |
| Time range | Length of the time range; **Auto Refresh** refreshes once every minute |
| Environment | Environment for the API |
| Region | Timeline and Investigate views only |
| Proxy | Timeline and Investigate views only |

## Notes

- API Monitoring logs capture query parameter and user agent data, which may contain personally identifiable information (PII); it is retained for **6 weeks**, then deleted per the Google Privacy Policy.
- Apigee hybrid: do not disable metrics in your hybrid configuration if you want to view API Monitoring data; metrics must be enabled (enabled by default).
- The Investigate view displays raw fault codes; see [fault-codes.md](./fault-codes.md).
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-monitoring/alerts-notifications
- Distance: Cloud Logging / Monitoring themselves are covered by `gcp-observability`.
- The source also shows the Console steps and screenshots.
- Source: https://docs.cloud.google.com/apigee/docs/api-monitoring (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-monitoring/timeline (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-monitoring/investigate (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-monitoring/recent (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [alerts-notifications.md](./alerts-notifications.md)
- [fault-codes.md](./fault-codes.md)
