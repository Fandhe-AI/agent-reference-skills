---
source: https://developers.cloudflare.com/ai-gateway/features/spend-limits/
---

# Spend limits

Deprecated: policies replace spend limits (see features-policies.md); existing rules keep working until migrated. Cost-based budgets per gateway over a time window, scoped by provider, model, or custom metadata. When a budget is reached, requests get `429` until spending falls within the budget.

## Signature / Usage

The official page has no code; rules are configured in the dashboard (gateway > **Settings** > **Limits** > **Spend**) or the API. Requests are scoped via metadata sent in a header:

Snippet taken from https://developers.cloudflare.com/ai-gateway/observability/custom-metadata/

The snippet names no gateway, so the request uses the `default` gateway. Rules configured on another gateway apply only when the request goes through that gateway (name it with the `cf-aig-gateway-id` header).

```bash
# Run `wrangler whoami` to get your account ID to replace $CLOUDFLARE_ACCOUNT_ID,
# and `wrangler auth token` to get an auth token to replace $CLOUDFLARE_API_TOKEN.
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/v1/chat/completions" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --header 'cf-aig-metadata: {"team": "AI", "user": 12345, "test":true}' \
  --data '{"model": "openai/gpt-6.2-sol", "messages": [{"role": "user", "content": "What should I eat for lunch?"}]}'
```

## Options / Props

### Dimensions

| Name | Type | Default | Description |
|------|------|---------|-------------|
| provider | dimension | not set | Limit by provider |
| model | dimension | not set | Limit by model |
| metadata key (e.g. `agent_id`, `cf.user_id`) | dimension | not set | Limit by a custom metadata key |

Each dimension is either **Split by value** (independent bucket per distinct value) or **Filter by value** (rule applies only when equal to a value). An unconfigured dimension shares one bucket across all values.

### Examples (request model `openai/gpt-6.3-astra`, `agent_id` = `agent_42`)

| Scenario | Dimensions | Bucket |
|----------|------------|--------|
| Global | None | One shared bucket |
| Per-agent | `agent_id` split | One per agent |
| Per-provider, per-agent | `agent_id` split, `provider` split | One per agent+provider |
| Specific model | `model` filter `openai/gpt-6.3-astra` | Only that model |
| Per-agent, per-model | `agent_id` split, `model` split | One per agent+model |

## Notes

- Applies to Unified Billing and BYOK requests for models with known pricing. Cost is computed from token usage and model pricing; it is best-effort, so check your provider dashboard for exact billing.
- All applicable rules are evaluated before the request goes to the provider; any rule over budget blocks it (`429`). Eventually consistent: cost is recorded after completion, so concurrent bursts can briefly exceed the limit. Maximum 20 rules per gateway.
- Per-user budgets: behind Cloudflare Access the reserved `cf.user_id` metadata key (Access JWT `sub`) is added automatically (only on Access-protected custom domains, not service tokens); add a metadata dimension `cf.user_id` set to Split by value. Without Access, pass your own `user_id` metadata and split by it. Only trust metadata identifiers you set server-side.
- In a rolling window, earlier spend stops counting as it leaves the window; there is no fixed daily reset.
- With the AI binding, `env.AI.run()` rejects with an `AiGatewayError`; a spend-limit rejection includes `2045: Spend limit exceeded` and the matching rule's budget and time window in its message. Other rate limits can also return `429`, so the status alone does not identify a spend limit.
- When exceeded: block (default; requests remain blocked until spending falls within the budget), or fall back to a cheaper model by creating a Dynamic Route with a primary model and fallback and setting the spend limit on the primary model.
- Track spend in the Analytics dashboard, filtered by provider, model, or a custom metadata key or value; for spend per value of one metadata key use the GraphQL example in observability-analytics.md.
- Source: https://developers.cloudflare.com/ai-gateway/features/spend-limits/ (pin 41582ade / fetched 2026-12-23); the page badge changed from Beta to Deprecated. Changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26.

## Related

- [features-policies.md](./features-policies.md)
- [features-rate-limiting.md](./features-rate-limiting.md)
- [observability-custom-metadata.md](./observability-custom-metadata.md)
- [features-dynamic-routing.md](./features-dynamic-routing.md)
- [configuration-cloudflare-access.md](./configuration-cloudflare-access.md)
- [observability-analytics.md](./observability-analytics.md)
