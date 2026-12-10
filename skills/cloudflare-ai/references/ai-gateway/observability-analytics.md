---
source: https://developers.cloudflare.com/ai-gateway/observability/analytics/
---

# Analytics

Dashboard metrics for requests, token usage, costs, errors, and cached responses, filterable by time; also queryable through the Cloudflare GraphQL API.

## Signature / Usage

Save a Cloudflare API token with the Account Analytics Read permission in `CLOUDFLARE_API_TOKEN`:

```bash
curl https://api.cloudflare.com/client/v4/graphql \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
    "query": "query ($accountTag: string!, $limit: uint64!, $start: Time!, $end: Time!) { viewer { accounts(filter: { accountTag: $accountTag }) { requests: aiGatewayRequestsAdaptiveGroups(limit: $limit, filter: { datetimeHour_geq: $start, datetimeHour_leq: $end }, orderBy: [datetimeMinute_ASC]) { count dimensions { model provider gateway ts: datetimeMinute } } } } }",
    "variables": {
      "accountTag": "<ACCOUNT_ID>",
      "limit": 1000,
      "start": "2026-10-01T00:00:00Z",
      "end": "2026-10-07T00:00:00Z"
    }
  }'
```

Group requests and cost by one custom metadata key (here `team`) with `metadataValue(key: "<key>")` in `dimensions`:

```bash
curl https://api.cloudflare.com/client/v4/graphql \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
    "query": "query ($accountTag: string!, $start: Time!, $end: Time!) { viewer { accounts(filter: { accountTag: $accountTag }) { aiGatewayRequestsAdaptiveGroups(limit: 1000, filter: { datetime_geq: $start, datetime_leq: $end }, orderBy: [sum_cost_DESC]) { count sum { cost } dimensions { team: metadataValue(key: \"team\") } } } } }",
    "variables": {
      "accountTag": "<ACCOUNT_ID>",
      "start": "2026-10-01T00:00:00Z",
      "end": "2026-10-07T00:00:00Z"
    }
  }'
```

## Options / Props

### Dashboard metrics

| Metric | Description |
|--------|-------------|
| Requests | Total requests processed by AI Gateway |
| Token Usage | Token consumption across requests |
| Costs | Spend across AI providers |
| Errors | Number of errors across the gateway |
| Cached Responses | Percentage served from cache |

### GraphQL dataset fields used

| Name | Type | Default | Description |
|------|------|---------|-------------|
| aiGatewayRequestsAdaptiveGroups | dataset | — | Request counts grouped by dimensions |
| dimensions | model, provider, gateway, ts (`datetimeMinute`) | — | Grouping dimensions in the example |

## Notes

- Source: https://developers.cloudflare.com/ai-gateway/observability/analytics/ (pin e254aca / fetched 2026-12-10). The official example now declares its GraphQL variables and reads the token from `CLOUDFLARE_API_TOKEN`, so the earlier Adapted version was replaced.
- The dashboard can filter by time, provider, model, cost, token counts, and a custom metadata key or value. For the metadata grouping query: keys are up to 128 characters of letters, digits, and `_ . $ : / -`; add `gateway: "<GATEWAY_NAME>"` or `provider: "workers-ai"` to the filter to narrow; `start` / `end` span up to 32 days within the last 62 days; requests without the key group under an empty value; counts and cost are computed from sampled data and cost is an estimate.
- View in the dashboard: AI > AI Gateway > select a gateway. The query requires a Cloudflare API token and your account tag.

## Related

- [observability-costs.md](./observability-costs.md)
- [observability-logging.md](./observability-logging.md)
- [observability-user-insights.md](./observability-user-insights.md)
