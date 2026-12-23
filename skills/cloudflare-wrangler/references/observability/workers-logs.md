---
source: https://developers.cloudflare.com/workers/observability/logs/workers-logs/
---

# Workers Logs

Workers Logs automatically collects, stores, filters, and analyzes logging data emitted from Workers. Data is written to your Cloudflare account and queried in the dashboard. All newly created Workers come with the observability setting enabled by default.

## Signature / Usage

Minimum required Wrangler version: 3.78.6. Add the observability setting to the Worker's Wrangler file and redeploy.

```jsonc
{
  "observability": {
    "enabled": true,
    "head_sampling_rate": 1 // optional. default = 1.
  }
}
```

```toml
[observability]
enabled = true
head_sampling_rate = 1
```

Setting `observability.enabled` to `true` turns on logs only; set `observability.traces.enabled` to `true` for traces. Full observability configuration (logs, traces, Issues, query string removal):

```jsonc
{
	"observability": {
		"redact_query_string": true,
		"logs": {
			"enabled": true,
			"head_sampling_rate": 1,
			"invocation_logs": true,
			"persist": true,
			"destinations": ["logs-destination-name"]
		},
		"traces": {
			"enabled": false,
			"head_sampling_rate": 0.1,
			"persist": true,
			"destinations": ["tracing-destination-name"]
		},
		"issues": {
			"enabled": true
		}
	}
}
```

| Field | Description |
| --- | --- |
| `redact_query_string` | Removes query strings from request URLs in both logs and traces. Defaults to `false`. |
| `logs.enabled` | Turns on Workers Logs. `observability.enabled` is shorthand for `logs.enabled` and does not turn on traces. |
| `logs.head_sampling_rate` | Fraction of invocations to log, from `0` to `1`. Defaults to `1`. `observability.head_sampling_rate` is shorthand for this field. |
| `logs.invocation_logs` | Emits one invocation log per Worker invocation. Defaults to `true`. |
| `logs.persist` | Stores logs in Cloudflare. Defaults to `true`. Set to `false` to export logs only to `logs.destinations`. |
| `logs.destinations` | OpenTelemetry export destination names for logs. |
| `traces.enabled` | Turns on Workers Traces. Defaults to `false`. |
| `traces.head_sampling_rate` | Fraction of invocations to trace, from `0` to `1`. Defaults to `1` when traces are on. |
| `traces.persist` | Stores traces in Cloudflare. Defaults to `true`. Set to `false` to export traces only to `traces.destinations`. |
| `traces.destinations` | OpenTelemetry export destination names for traces. |
| `issues.enabled` | Turns on Workers Issues to detect and group recurring failures. Defaults to `false` (requires Wrangler `4.134.0` or later). |

Enabling with environments (e.g. `staging`), then deploy with `npx wrangler deploy -e staging` and repeat for each environment:

```jsonc
{
  "env": {
    "staging": {
      "observability": {
        "enabled": true,
        "head_sampling_rate": 1 // optional
      }
    }
  }
}
```

```toml
[env.staging.observability]
enabled = true
head_sampling_rate = 1
```

To turn off invocation logs, set `invocation_logs` to `false`:

```jsonc
{
	"observability": {
		"logs": {
			"enabled": true,
			"invocation_logs": false
		}
	}
}
```

```toml
[observability.logs]
enabled = true
invocation_logs = false
```

Custom logs: any `console.log` statement is visible in Workers Logs.

```js
export default {
	async fetch(request) {
		const { cf } = request;
		const { city, country } = cf;

		console.log(`Request came from city: ${city} in country: ${country}`);

		return new Response("Hello worker!", {
			headers: { "content-type": "text/plain" },
		});
	},
};
```

Head-based sampling (valid range 0 to 1; default 1):

```jsonc
{
	"observability": {
		"enabled": true,
		"head_sampling_rate": 0.01 // 1% sampling rate
	}
}
```

```toml
[observability]
enabled = true
head_sampling_rate = 0.01
```

## Options / Props

Invocation log messages by handler (invocation logs are identified by `$cloudflare.$metadata.type = "cf-worker-event"`):

| Invocation Handler | Invocation Message |
| --- | --- |
| Alarm | \<Scheduled Time> |
| Email | \<Email Recipient> |
| Fetch | \<Method> \<URL> |
| Queue | \<Queue Name> |
| Cron | \<UNIX-cron schedule> |
| Tail | tail |
| RPC | \<RPC method> |
| WebSocket | \<WebSocket Event Type> |

Limits:

| Description | Limit |
| --- | --- |
| Maximum log retention period | 7 days |
| Maximum log size | 256 KB |
| Daily Observability ingestion per account | Free: 0.5 GB (500 MB); Workers Paid and Enterprise: 5 TB (5,000 GB) |

Pricing: beginning December 1, 2026, Workers Logs uses Cloudflare Observability pricing (https://developers.cloudflare.com/observability/pricing/). Costs depend on the volume of data ingested and stored, rather than the number of log events; sampling can reduce billable usage. See the Observability pricing example (https://developers.cloudflare.com/observability/pricing/#pricing-example).

## Notes

- Logs include invocation logs, custom logs, errors, and uncaught exceptions. View them in the dashboard: **Workers & Pages** > your Worker > **Observability**.
- Log in JSON: `console.log({user_id: 123})` indexes the key `user_id` (filterable), whereas `console.log("user_id: " + 123)` yields only `{message: "user_id: 123"}` requiring text match. `console.log({user_id: 123, user_email: "a@example.com"})` indexes both keys.
- Workers Logs data counts toward the account-wide ingestion limit; for sampling and reset behavior see https://developers.cloudflare.com/observability/pricing/#daily-ingestion-limit. Logs that exceed the maximum size are truncated and `$cloudflare.truncated` is set to `true`.
- Newly generated logs typically appear in Workers Logs and Query Builder within 15 to 60 seconds. REST API: `POST /accounts/{account_id}/workers/observability/telemetry/query` (fields: `.../telemetry/keys`); see [query-builder.md](./query-builder.md).
- Requests served directly by Workers Static Assets do not invoke the Worker and do not generate Worker logs unless `assets.run_worker_first` matches the request.
- To send logs to a third party, use OpenTelemetry export (recommended), Workers Logpush, or Tail Workers. To group exceptions and failed invocations, use Workers Issues.
- Service Workers syntax is deprecated; use Module Workers.

### Data location

Cloudflare-stored Workers logs, including invocation logs, follow your account's Customer Metadata Boundary setting when one is configured. If no boundary is configured, they may be stored in Cloudflare's core data centers globally. Viewing availability is subject to the Customer Metadata Boundary limitations in Data Localization compatibility.
- The per-log-event pricing table (Free 200,000 per day / Paid 20 million per month + $0.60 per additional million) and the two worked examples were removed from the official page in the 2026-12-10 revision; the Free (3 days) and Paid (7 days) retention periods are no longer tabulated there.
- Stream logs with `cf observability tail --worker <WORKER_NAME>` after `observability.enabled = true` is deployed (see `real-time-logs.md`). Use the Query Builder (`query-builder.md`) for structured queries.
### Alert on application events

- Use Workers Issues (`issues.md`) for failure notifications: Issues detects uncaught exceptions, failed invocations, HTTP `5xx` responses, and error-level console logs or logs containing an `Error` object or stack trace; pass the caught error to `console.error()` to report a handled failure. An Issues automation (webhook, chat, incident tool) with occurrence threshold `1` notifies on first occurrence. Occurrence thresholds run once when crossed and do not count matching logs in a rolling window; a plain `console.warn()` message does not meet the Issues detection criteria.
- Use Monitors (threshold monitor over a SQL API query on `logs.workersLogs`, when the dataset is available to your account) for log-query alerts, for example `COUNT` greater than `0` over a `15m` window filtered on your Worker, warning level, and a structured `event` value. Head-based sampling can omit individual warnings, so choose a sampling rate appropriate for what you monitor.

```ts
console.warn({
	event: "budget_exhausted",
	budget: "vector_search",
	message: "Daily vector search budget exhausted",
});
```

### Invocation log fields

- Fields under `$workers` describe the invocation; fields under `$metadata` describe the log event. `$workers`: `scriptName`, `scriptVersion.id`, `eventType` (`fetch`, `scheduled`, `queue`, `alarm`), `entrypoint`, `executionModel` (`stateless` or `durableObject`), `outcome` (`ok`, `exception`, `exceededCpu`, `canceled`), `cpuTimeMs`, `wallTimeMs`, `event`. `$metadata`: `requestId` (shared by the invocation log and its console logs and exceptions), `traceId`, `rayId` (for `fetch`), `id`.
- Durations are rounded down to whole milliseconds (an invocation under 1 ms of CPU shows `cpuTimeMs` `0`); CPU time excludes I/O waits. To find all stored logs of one invocation, filter on `$metadata.requestId`.
- For `fetch` invocations, `$workers.event` holds `request.url` (after redaction), `request.method`, `request.headers`, `request.cf`, `path` and `search` (after redaction), and `response.status`. Request bodies, response headers, and response bodies are not recorded.
- Redaction: values are replaced with a placeholder such as `REDACTED` for header values when the name is `cookie` or `set-cookie` or contains `auth`, `jwt`, `key`, `secret`, or `token`; ID-like and card-number-like URL parts; query parameter values when the name contains `auth`, `jwt`, `key`, `pass`, `pwd`, `secret`, or `token`; and URL usernames and passwords. Caution: redaction is heuristic, client IPs can remain in headers such as `cf-connecting-ip`, and unmatched query values are retained, so do not put secrets in URLs.
- Source: https://developers.cloudflare.com/workers/observability/logs/workers-logs/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [real-time-logs.md](./real-time-logs.md)
- [opentelemetry-export.md](./opentelemetry-export.md)
- [logpush.md](./logpush.md)
- [tail-workers.md](./tail-workers.md)
- [source-maps.md](./source-maps.md)
- [issues.md](./issues.md)
- [query-builder.md](./query-builder.md)
- [../configuration/observability.md](../configuration/observability.md)
- [../configuration/environments.md](../configuration/environments.md)
