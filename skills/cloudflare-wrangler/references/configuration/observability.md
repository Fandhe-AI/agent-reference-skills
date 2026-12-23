---
source: https://developers.cloudflare.com/workers/wrangler/configuration/#observability
---

# Observability

The observability setting automatically ingests, stores, filters, and analyzes logging and tracing data emitted from a Worker directly from the dashboard.

## Signature / Usage

```jsonc
{
	"observability": {
		"redact_query_string": true,
		"logs": {
			"enabled": true,
			"head_sampling_rate": 0.1, // 10% of requests are logged
			"invocation_logs": true,
			"persist": true,
			"destinations": ["logs-destination-name"],
		},
		"traces": {
			"enabled": true,
			"head_sampling_rate": 0.05, // 5% of requests are traced
			"persist": true,
			"destinations": ["tracing-destination-name"],
		},
	},
}
```

```toml
[observability]
redact_query_string = true

  [observability.logs]
  enabled = true
  head_sampling_rate = 0.1
  invocation_logs = true
  persist = true
  destinations = [ "logs-destination-name" ]

  [observability.traces]
  enabled = true
  head_sampling_rate = 0.05
  persist = true
  destinations = [ "tracing-destination-name" ]
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `enabled` | `boolean` optional | Shorthand for `logs.enabled`. Turns on logs only (`traces.enabled` defaults to `false`). Defaults to `true` for newly created Workers. |
| `head_sampling_rate` | `number` optional | Shorthand for `logs.head_sampling_rate`. A number between `0` and `1`, where `0` indicates zero out of one hundred requests are logged and `1` indicates every request is logged. Defaults to `1`. |
| `redact_query_string` | `boolean` optional | Whether to remove query strings from request URLs in both logs and traces. Defaults to `false`. |
| `logs.enabled` | `boolean` optional | Whether Workers Logs is enabled for the Worker. |
| `logs.head_sampling_rate` | `number` optional | A number between `0` and `1` controlling the fraction of invocations logged. Defaults to `1`. |
| `logs.invocation_logs` | `boolean` optional | Whether invocation logs are emitted for each Worker invocation. Defaults to `true`. |
| `logs.persist` | `boolean` optional | Whether logs are stored in Cloudflare. Defaults to `true`. Set to `false` to export logs only to external `destinations`. |
| `logs.destinations` | `string[]` optional | Array of OpenTelemetry export destination names to receive Worker logs. |
| `traces.enabled` | `boolean` optional | Whether Workers Traces is enabled for the Worker. Defaults to `false`. |
| `traces.head_sampling_rate` | `number` optional | A number between `0` and `1` controlling the fraction of invocations traced. Defaults to `1` when `traces.enabled` is `true`. |
| `traces.persist` | `boolean` optional | Whether traces are stored in Cloudflare. Defaults to `true`. Set to `false` to export traces only to external `destinations`. |
| `traces.destinations` | `string[]` optional | Array of OpenTelemetry export destination names to receive Worker traces. |
| `issues.enabled` | `boolean` optional | Requires Wrangler 4.134.0 or later. Set to `true` to detect and group production failures for a Worker. Set it to `false` and deploy the Worker to stop detecting new failures. |

### Issues

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "observability": {
    "issues": {
      "enabled": true
    }
  }
}
```

```toml
[observability.issues]
enabled = true
```

## Notes

- `redact_query_string` defaults to `false`, so query strings in request URLs are kept in both logs and traces. Turn it on when URLs can carry tokens or personal data.
- wrangler 4.175.0: when autoconfig supplies the observability settings for a new Worker, it enables logs, sampled traces (5% on average) and Issues; usage charges may apply. Assets-only sites and existing Worker configurations keep their settings. Source: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.175.0
- Source: https://developers.cloudflare.com/workers/wrangler/configuration/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)
- Workers Logs, head-based sampling and Workers Issues signals/retention are documented by the cloudflare-workers skill.
- A Container application can override this setting with its own `observability` key; see [containers.md](./containers.md).

## Related

- [top-level-keys.md](./top-level-keys.md)
- [containers.md](./containers.md)
