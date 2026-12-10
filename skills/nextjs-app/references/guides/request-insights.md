# Diagnosing slow development requests with Request Insights

Experimental: enable `experimental.requestInsights` to record a timeline (compilation, module loading, data fetching, rendering) for each completed App Router request in `next dev`, inspect it in the development overlay, or query it with the `next experimental-request-insights` CLI.

## Signature / Usage

```ts filename="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    requestInsights: true,
  },
}

export default nextConfig
```

```bash
next experimental-request-insights list --route /reports
next experimental-request-insights list --sort start
next experimental-request-insights get 4f83d912
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `experimental.requestInsights` | boolean | Enables both the **Request Insights** panel in the development overlay and the `next experimental-request-insights` CLI; restart a running dev server after changing it |
| `list --route <route>` | CLI | List requests for a route |
| `list --sort start` | CLI | Chronological order with relative start and end times, to inspect concurrency |
| `get <id>` | CLI | Inspect a request by full ID or an unambiguous prefix |
| `--json` | CLI flag | On `get`: complete request with span attributes; on `list`: machine-readable summaries |
| `--url <origin>` | CLI flag | Active dev server origin (e.g. `http://localhost:3000`) when automatic server discovery fails |

## Notes

- Source: https://nextjs.org/docs/app/guides/request-insights (v16.5.1)
- Experimental (guide front matter: `version: experimental`). Applies to development only; the dev server keeps up to 500 completed requests in memory (including the latest RSC and HTML page requests) until it restarts.
- Workflow: reproduce the slow request, find it in the overlay's **Request Insights** panel (route, duration, type, status), then open its overview, trace and recorded fetches. Spans can overlap or contain other spans, so use position and nesting to tell nested work from separate delays; each fetch shows URL, cache status and duration. In the guide's example a 3.53-second `/metadata` fetch inside `generateMetadata` explains a 3.65-second request, while compilation and rendering take milliseconds.
- `experimental.requestInsights` is typed `boolean` in `next@16.5.1` `NextConfig['experimental']` ("Show Request Insights in the dev tools indicator ... without requiring an external OTEL collector"). Only the flags above are documented in this guide; see `next-cli.md` under api-reference/config for the CLI option reference.

## Related

- [Debugging](./debugging.md)
- [Instant Navigation](./instant-navigation.md)
