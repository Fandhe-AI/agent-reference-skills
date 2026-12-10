<!-- source: https://platform.claude.com/docs/en/api/beta/organization/cost_report, https://platform.claude.com/docs/en/api/beta/organization/cost_report/retrieve / last verified: 2026-12-10 -->

# Cost Report Admin API

Retrieve time-bucketed cost data for an organization, optionally grouped by description or workspace.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/organizations/cost_report` | Get Cost Report |

```http
curl "https://api.anthropic.com/v1/organizations/cost_report?starting_at=2025-08-01T00:00:00Z" \
    -H 'anthropic-version: 2023-06-01' \
    -H "Authorization: Bearer $ANTHROPIC_OAUTH_TOKEN"
```

## Options / Props

### Query Parameters

| Name | Type | Description |
|------|------|-------------|
| starting_at | string | RFC 3339 timestamp; buckets starting on/after this are returned, snapped to minute/hour/day UTC |
| bucket_width | optional `"1d"` | Time granularity |
| ending_at | optional string | RFC 3339 timestamp; buckets ending before this are returned |
| group_by | optional array of `"description"` \| `"workspace_id"` | Grouping dimensions |
| limit | optional number | Max time buckets to return; default 7, 1 to 31 |
| page | optional string | `next_page` token from previous response |

### Returns (CostReport)

| Name | Type | Description |
|------|------|-------------|
| data | array of `{ ending_at, results, starting_at }` | Time buckets |
| data[].results | array of cost item | `amount` (decimal string, lowest currency units), `context_window` (`"0-200k"`\|`"200k-1M"`), `cost_type` (`"code_execution"`\|`"session_usage"`\|`"tokens"`\|`"web_search"`), `currency` (always `"USD"`), `description`, `inference_geo` (`"global"`\|`"not_available"`\|`"us"`), `model`, `service_tier` (`"batch"`\|`"standard"`), `token_type`, `workspace_id` |
| has_more | boolean | More results available |
| next_page | string | Token for next page |

## Notes

- Legacy: per the Usage and Cost API guide (retrieved 2026-11-14), `/v1/organizations/cost_report` is a legacy API that remains supported; for new integrations use the Usage and Cost Analytics API (`GET /v1/organizations/analytics/cost`). Endpoint reference fields below could not be re-verified (page not in the saved sources).
- Requires an Admin API key (`sk-ant-admin...`).
- Fields marked "`null` if not grouping by description/workspace" only populate when the corresponding `group_by` value is set.
- Errors (`error.details.error_code`, HTTP 400): `report_page_too_large` (the page has more usage than one page can hold; send a lower `limit` and page through the rest) and `too_many_report_groups` (a day has usage in more groups than the report can return; the error message names the endpoint to use instead).
- Source: https://platform.claude.com/docs/en/api/beta/organization/cost_report/retrieve (retrieved 2026-12-10)
- Source: https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api (retrieved 2026-11-14 (legacy-status note))

## Related

- [usage-report.md](./usage-report.md)
- [workspaces.md](./workspaces.md)
