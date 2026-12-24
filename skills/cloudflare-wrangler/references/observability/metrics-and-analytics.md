---
source: https://developers.cloudflare.com/workers/observability/metrics-and-analytics/
---

# Metrics and analytics

Two graphical sources of Workers traffic information: per-Worker Workers metrics and zone-based Workers analytics. The per-Worker **Metrics** tab is a dashboard of panels grouped into sections; panels query the SQL API.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/workers/observability/logs/tail-workers/#use-analytics-engine-for-aggregated-metrics (writing custom analytics to Workers Analytics Engine, referenced by this page for custom metrics).

```js
export default {
	async tail(events, env) {
		for (const event of events) {
			env.ANALYTICS.writeDataPoint({
				blobs: [event.scriptName, event.outcome],
				doubles: [1],
				indexes: [event.event?.request?.cf?.colo ?? "unknown"],
			});
		}
	},
};
```

## Options / Props

**Metrics** tab sections (**Workers & Pages** > your Worker > **Metrics**):

| Section | Panels |
| --- | --- |
| Key metrics | Invocations, Error rate, Request duration P99, CPU time P99, Wall time P99, Startup time P99, each compared with the previous period of the same length |
| Traffic | Invocations by type, Invocations by version, Responses by status code |
| Cache (if the Worker has cache turned on) | Requests to the cache by cache status and the share served from cache |
| Errors | Error rate, Errors by outcome, Errors by version, Top errors (needs Workers Logs) |
| Latency | CPU time and Wall time (P50, P90, P99) |
| Runtime | Startup time, Cold starts, Garbage collection time, Memory usage, Full garbage collections |
| Subrequests | Subrequests by host, Subrequest time to response P99 |
| Locations | Requests by location, Location health |

Invocation statuses (**Errors by outcome** panel):

| Invocation status | Definition | Workers error code | GraphQL field |
| --- | --- | --- | --- |
| Success | Worker executed successfully |  | `success` |
| Client disconnected | The client disconnected or canceled the request before the Worker finished responding. The client can be any application or service, including another Worker or a Pages Function. |  | `clientDisconnected` |
| Worker threw exception | Worker threw an unhandled JavaScript exception | 1101 | `scriptThrewException` |
| Exceeded resources | Worker exceeded runtime limits | 1102, 1027 | `exceededResources` |
| Internal error | Workers runtime encountered an error |  | `internalError` |

## Notes

- Workers metrics aggregate request data for an individual Worker (across all its domains and `*.workers.dev`). Invocations blocked by WAF or other security features are not counted. Error rate excludes client disconnects.
- Use the time range picker and version picker; deployment markers on time series panels show when each version was deployed (turn off with **Show deployment markers** in **Chart settings**). Previews have their own **Metrics** tab with a fixed set of charts.
- Request traffic may drop off near the last few minutes for ranges under six hours because of aggregation delay.
- Filter with **Add filter** (for example `coloCode`, `status`, `httpResponseStatus`); panels that read Workers Logs ignore these filters. **Edit** moves, resizes, removes or adds panels (including SQL API panels); saved dashboards are Custom Dashboards. A **Request duration** panel can be added.
- Wall time is the elapsed time between the start of an invocation and when the runtime determines no more JavaScript needs to run, including I/O wait and `waitUntil()`; it is not the time to send the final byte. Higher CPU time quantiles may appear to exceed CPU limits without errors because of rollover CPU time.
- Memory usage is V8 isolate memory at the end of each invocation; isolates have a 128 MB limit shared across concurrent requests. An upward trend may indicate a leak; use DevTools memory profiling locally. Garbage collection time is part of CPU time.
- Exceeded resources is most commonly excessive CPU time, but also exceeding startup time or free tier limits. Internal error is a runtime failure not caused by Worker code or limits, not counted towards billing. The **Errors by outcome** panel shows Worker threw exception as `Uncaught exception` and Exceeded resources as `Exceeded CPU limit`.
- A Worker can return HTTP `200` headers and then have its response body canceled; check whether the body finished. When a client disconnects, the runtime may cancel pending subrequests; a Worker called by a subrequest may also report Client Disconnected. This status alone does not tell you which Worker canceled first.
- Investigate exceptions with `wrangler tail`.
- Metrics retention: on the **Metrics** tab you can select a time range within the last 32 days.
- Zone analytics aggregate request data for all Workers on routes defined for a zone (zone **Workers Analytics** page; last 30 days): Subrequests by cache status, Bandwidth by cache status, Status codes, Total requests.
- GraphQL: Workers metrics can also be queried with the GraphQL Analytics API (https://developers.cloudflare.com/analytics/graphql-api/tutorials/querying-workers-metrics/).
- Custom analytics: use Workers Analytics Engine (https://developers.cloudflare.com/analytics/analytics-engine/).
- Source: https://developers.cloudflare.com/workers/observability/metrics-and-analytics/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [errors.md](./errors.md)
- [devtools.md](./devtools.md)
- [memory-profiling.md](./memory-profiling.md)
- [tail-workers.md](./tail-workers.md)
