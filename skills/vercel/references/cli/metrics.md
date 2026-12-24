# vercel metrics

Query observability metrics and inspect available metrics, dimensions, and aggregations. Most metrics require Observability Plus.

## Signature / Usage

```bash
# List queryable metrics for the current team context
vercel metrics schema

# Inspect a metric or metric prefix
vercel metrics schema <metric-or-prefix>

# Query a custom metric and filter by an attribute
vercel metrics database.duration_ms --query 'plan:pro'

# Query production data for a specific project
vercel metrics <metric_name> --since 7d --granularity 1d --project project-name --environment production

# Query grouped results
vercel metrics <metric_name> --group-by <dimension> --since 1d --limit 5 --project project-name --environment production

# Query across every project in the current team
vercel metrics <metric_name> --all --group-by projectId --since 24h --environment production

vercel metrics <metric_name> --group-by <dimension> --order-by value --order asc
vercel metrics <metric_name> --json
vercel metrics schema <metric-or-prefix> --json
vercel metrics vercel.function_invocation.count --since 24h
vercel metrics schema vercel.function_invocation
vercel metrics schema vercel.function_invocation.function_duration_ms
vercel metrics <metric_name> --query 'requestPath:(/docs* OR /guides*)'
vercel metrics <metric_name> -q 'country:US' -q 'deviceType != mobile'
vercel metrics <metric_name> --query 'requestPath:"/pricing enterprise"'

# Query multiple metrics and formulas (JSON from --data or stdin)
vercel metrics --since 24h --data '<JSON>'
cat query.json | vercel metrics --since 24h --data -
```

Error rate by route (top five routes as an hourly time series):

```bash
vercel metrics --since 24h --data '{
  "metrics": {
    "errors": {"metric": "vercel.function_invocation.count", "aggregation": "count", "filter": "httpStatus >= 500"},
    "total":  {"metric": "vercel.function_invocation.count", "aggregation": "count"}
  },
  "formulas": {"errorRate": "errors / total * 100"},
  "groupBy": ["route"],
  "bucketSeconds": 3600,
  "seriesSelection": {"limit": 5, "mode": "exact", "rankBy": [{"metric": "total", "direction": "desc"}]}
}'
```

Latency percentiles by route (10 routes with the highest p95 in the last hour):

```bash
vercel metrics --since 1h --data '{
  "metrics": {
    "invocations": {"metric": "vercel.function_invocation.count", "aggregation": "count"},
    "avgMs": {"metric": "vercel.function_invocation.function_duration_ms", "aggregation": "avg"},
    "p95Ms": {"metric": "vercel.function_invocation.function_duration_ms", "aggregation": "p95"},
    "p99Ms": {"metric": "vercel.function_invocation.function_duration_ms", "aggregation": "p99"}
  },
  "groupBy": ["route"],
  "orderBy": [{"metric": "p95Ms", "direction": "desc"}],
  "rowLimit": 10
}'
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--aggregation` | `-a` | Aggregation function (e.g. `sum`, `p95`); defaults based on the metric's unit |
| `--group-by` | | Dimension to group by (repeatable) |
| `--query` | `-q` | Filter using Vercel's KQL subset (e.g. `'environment:production'`, `'httpStatus >= 500'`); repeatable, combined with `AND` |
| `--environment` | `-e` | Limit to one environment such as `production` or `preview`; `--environment production` is equivalent to `--query 'environment:production'` |
| `--since` | `-s` | Start of time range: relative (`1h`, `24h`, `7d`), date, or ISO timestamp (default: last hour) |
| `--until` | `-u` | End of time range (default: now) |
| `--granularity` | `-g` | Time bucket size: `1m`, `5m`, `15m`, `1h`, `4h`, `1d`; CLI computes a default and raises too-small values to the smallest size the range supports |
| `--limit` | `-n` | Max grouped results per time bucket (default: 10) |
| `--order-by` | | `count` or `value`; only with `--group-by`. Default `count` when the metric supports counting data points, otherwise `value` |
| `--order` | | `asc` or `desc` (default `desc`) for grouped results |
| `--project` | `-p` | Project name or ID (default: linked project) |
| `--all` | | Query across all team projects; cannot combine with `--project` |
| `--data` | | JSON query with multiple metrics and formulas, or `-` to read it from stdin. Replaces the `<metric_name>` argument; see Query fields in Notes |
| `--json` | | Output JSON instead of text (also works with `schema`) |

## Notes

- `vercel metrics schema` lists queryable metrics for the current team context (including custom metrics); `schema <metric-or-prefix>` shows dimensions and aggregations
- Platform metric names start with `vercel.` and are grouped by prefix. Families listed on the docs page: CDN Requests (`vercel.cdn_request`), Vercel Functions (`vercel.function_invocation`), Routing Middleware, External API requests, AI Gateway, Web Analytics, Speed Insights, Firewall, AI traffic, BotID, Image Optimization, Incremental Static Regeneration, Drive, Vercel Sandbox, Vercel Queues, Workflows, and Custom metrics
- Custom metrics use the names passed to `metric()` in your application (e.g. `database.duration_ms`) and are filtered by attribute: `vercel metrics database.duration_ms --query 'plan:pro'`. There is no separate `database` subcommand in the docs; `database` is a custom-metric namespace used in the examples
- Web Analytics, Speed Insights, and Tracing metrics (`vercel.span` and `vercel.rpc`) work without Observability Plus; tracing metrics follow your plan's trace retention. All other metrics require Observability Plus
- MCP Observability metrics (prefix `vercel.rpc`): `vercel.rpc.duration_ms` (duration of MCP and RPC server spans, in milliseconds; filter with `protocol:"mcp"` and `method:"tools/call"` for MCP tool calls) and `vercel.rpc.mcp_event_delivery.duration_ms` (duration of MCP event delivery spans, in milliseconds)
- Release notes (vercel@68.7.0): `-p, --project <NAME_OR_ID>` was added to `vercel metrics schema` to filter metrics and custom metric dimensions by project
- By default `vercel metrics` prints a human-readable table or time series summary; `--json` outputs structured JSON for scripts, agents, and CI checks
- Filter KQL subset: `field:value` (also `=` / `==`), `field != value`, numeric comparisons, `field:(a OR b)`, `field:*` (exists), prefix/suffix/contains wildcards (string dimensions only, no infix), `field =~ "regex"`, `AND` / `OR` / `NOT`, grouping. Wrap the whole filter in single quotes. Limit: 8 nesting levels per filter (the 2,048-character and 50-node limits noted earlier are not on the current official page; not confirmed)
- Use `--json` for scripts, agents and CI checks
- Repeat `--query` to combine filters with `AND`, e.g. `-q 'country:US' -q 'deviceType != mobile'`. Wildcards and `=~` regex require string dimensions; bare quoted phrases and unfielded wildcard searches are unsupported. OData filter syntax is deprecated; use KQL
- Older docs (and this page before 2026-11-14) used `--filter` / `-f`, `--prod` and `--format json`; the current official page documents `--query` / `-q`, `--environment` / `-e` and `--json` instead, and does not mention the old names (whether they still work is not confirmed in official docs)
- `--data` details: `--project`, `--all`, or the linked project sets the query's `scope`, and `--since` and `--until` set its `timeRange`, when the query doesn't include those fields; setting the same field in both the query and an option is an error. A single query accepts up to 30 metrics, 10 formulas, and 40 outputs. Aliases use letters, numbers, and underscores; an output alias must not equal a `groupBy` dimension, `timestamp`, or `isRemainder`
- Release notes (vercel@69.7.0): CLI metrics help examples and firewall bot-management queries moved from `vercel.request.*` to `vercel.cdn_request.*`.
- Source: https://vercel.com/docs/cli/metrics (fetched 2026-12-10; CDN Requests section re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

### Query fields (`--data`)

| Field | Description |
|-------|-------------|
| `metrics.<alias>` | Required. A metric selection of the form `{ metric, aggregation, filter? }`, where `filter` is a KQL string. Also accepts `per`, `normalize`, and `dimensions` |
| `formulas.<alias>` | Arithmetic over metric aliases using `+`, `-`, `*`, `/`, parentheses, and numbers, such as `errors / total`. Division by zero yields `null` |
| `outputs` | The aliases to return. Defaults to all metrics, then all formulas |
| `groupBy` | Dimensions to split results by |
| `filter` | A KQL filter applied to every metric |
| `bucketSeconds` | Bucket width, in seconds, for a time series. Omit it to return totals only |
| `orderBy` | Order a totals-only query: `[{ metric, direction }]`, where `metric` is a metric or formula alias and `direction` is `asc` or `desc` |
| `rowLimit` | Limit the number of rows in a totals-only query |
| `seriesSelection` | Top-N groups: `{ limit, rankBy: [{ metric, direction }], mode?, remainder? }`, where `rankBy` references metric aliases. Requires `groupBy` and can't be combined with `orderBy` or `rowLimit`. A totals-only query must set `"remainder": "aggregate"`. A grouped time series on a busy project needs it, or the API returns `result_too_large` |
| `timeRange` | `{ start, end }` in RFC 3339. Defaults from `--since` and `--until` |
| `scope` | `{ ownerId, projectIds? }`. Defaults to the linked project, `--project`, or `--all`, in the `--scope` team |

## Related

- [logs.md](./logs.md)
- [traces.md](./traces.md)
