---
source: https://developers.cloudflare.com/workers/previews/test-and-debug/
---

# Test and Debug Previews

Previews support the same Workers Observability features as production (logs, traces, metrics, Tail Workers), configured independently.

## Signature / Usage

Logs and traces in the `previews` block:

```jsonc
{
  "observability": {
    "enabled": true,
    "logs": { "enabled": true, "invocation_logs": true }
  },
  "previews": {
    "observability": {
      "enabled": true,
      "logs": {
        "enabled": true,
        "invocation_logs": true,
        "persist": true
      },
      "traces": {
        "enabled": true,
        "head_sampling_rate": 1,
        "persist": true
      }
    }
  }
}
```

```toml
[observability]
enabled = true

  [observability.logs]
  enabled = true
  invocation_logs = true

[previews.observability]
enabled = true

  [previews.observability.logs]
  enabled = true
  invocation_logs = true
  persist = true

  [previews.observability.traces]
  enabled = true
  head_sampling_rate = 1
  persist = true
```

Tail Workers:

```jsonc
{
  "tail_consumers": [
    { "service": "my-tail-sink" }
  ],
  "previews": {
    "tail_consumers": [
      { "service": "my-tail-sink" }
    ]
  }
}
```

```toml
[[tail_consumers]]
service = "my-tail-sink"

[[previews.tail_consumers]]
service = "my-tail-sink"
```

Metrics via GraphQL Analytics API (`workersInvocationsAdaptive` with `isPreview: 1`):

```graphql
query PreviewMetrics($accountTag: String!, $since: Time!) {
	viewer {
		accounts(filter: { accountTag: $accountTag }) {
			workersInvocationsAdaptive(
				limit: 100
				filter: { datetime_geq: $since, isPreview: 1 }
			) {
				dimensions {
					datetime
					scriptName
					previewSlug
					status
				}
				sum {
					requests
					errors
				}
			}
		}
	}
}
```

Browser evidence:

```sh
# Deploy the Preview
npx wrangler preview --name my-feature

# Capture a screenshot of the Preview URL
curl "https://YOUR_BROWSER_RUN_WORKER.workers.dev/screenshot?url=https://my-feature-my-worker.subdomain.workers.dev&debugId=review-123"
```

## Notes

- Preview logs and traces appear under the Preview's **Observability** tab; settings can also be set per Preview in **Settings > Observability**. Per-Preview metrics are on the **Metrics** tab. Useful fields: `scriptName`, `previewSlug`, `status`.
- `wrangler preview --json` output confirms whether Tail Worker destinations are attached.
- `wrangler tail` does not support Previews; use a Tail Worker or Logpush instead.
- Include a debug ID in the URL or request headers to correlate browser traffic with logs/traces. Browser Run is optional (curl, Playwright, integration tests also work).
- Export Preview telemetry with OpenTelemetry-compliant exports or Workers Logpush; configure in the `previews` block to keep exports separate from production.
- Profile a Preview: capture CPU and heap profiles from a Preview's Worker or a Durable Object instance running on it, the same way as profiling in production (see `../observability/profiling-in-production.md`). Enable source maps first and send traffic to the Preview URL before and during the capture. Dashboard: **Workers & Pages** > your Worker > **Previews** > your Preview > **Observability** > view dropdown _Flamegraph_ > choose **Profile type** (CPU or Heap), **Duration (ms)** (1000 to 50000, default 10000), and **Deployment**, then **Capture profile**. For a Durable Object instance, go to **Durable Objects**, select the Preview's namespace, and enter the 64-character object ID in **Instance ID**.
- API: send a `POST` to the Preview deployment's `profile` endpoint with an API token that has **Workers Scripts Read** or the **Content Read-Only** Workers role. Set `$DEPLOYMENT_ID` to `latest` for the newest deployment. The request body takes `duration_ms`, `profile_type`, and for a Durable Object `namespace_id` and `actor_id`.

```bash
curl --fail --silent --show-error --request POST \
  "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/workers/workers/$WORKER_ID/previews/$PREVIEW_ID/deployments/$DEPLOYMENT_ID/profile" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
    "duration_ms": 10000,
    "profile_type": "cpu"
  }' \
  --output preview-cpu.pprof.gz
```

- `cf` CLI: Source inconsistency: the official page writes `cf previews deployments profile "$DEPLOYMENT_ID" --worker my-worker --preview my-preview ...`, but the published `cf` 1.0.0 `dist/_meta/commands.json` lists `cf workers previews deployments profile <deployment-id>` with options `--worker`, `--preview-id`, `--actor-id`, `--duration-ms`, `--namespace-id`, `--profile-type`, `--text`, `--body`, `--dry-run` (no `--preview`; no top-level `cf previews deployments profile`). The example below uses the verified command; run `cf workers previews deployments profile --help` before using it.

Adapted (not in the official docs): the command path and `--preview-id` follow the published `cf` 1.0.0 command metadata, not the official page.

```sh
cf workers previews deployments profile "$DEPLOYMENT_ID" \
  --worker my-worker \
  --preview-id "$PREVIEW_ID" \
  --duration-ms 5000 \
  --profile-type cpu > preview-cpu.pprof
```
- Source: https://developers.cloudflare.com/workers/previews/test-and-debug/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [previews-configuration.md](./previews-configuration.md)
- [previews-examples.md](./previews-examples.md)
- [observability.md](../configuration/observability.md)
