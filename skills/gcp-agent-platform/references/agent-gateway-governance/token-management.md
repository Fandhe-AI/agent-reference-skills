---
source: https://docs.cloud.google.com/gemini/platform/govern/policies/token-management-overview
---

# Token management policies (Preview)

Token management policies monitor and attribute LLM token usage and enforce shared token budgets for agents whose model calls go through a self-managed Agent Gateway. A `TokenAggregationPolicy` sorts requests into token groups; an optional `TokenBudgetPolicy` sets budgets on pools of those groups.

## Signature / Usage

Create the aggregation policy first; a budget policy without one for the same gateway returns a failed precondition error. Snippets taken from https://docs.cloud.google.com/gemini/platform/govern/policies/configure-token-management.

### Token aggregation policy

`token_aggregation_policy.yaml`:

```yaml
target:
  resources:
    - "//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_ID"
rules:
  - tokenGroup: "Engineering"
    match:
      to:
        destination:
          headers:
            - headerField: "Team-Name"
              value: "Engineering"
  - tokenGroup: "Finance"
    match:
      to:
        destination:
          headers:
            - headerField: "Team-Name"
              value: "Finance"
  - tokenGroup: "Marketing"
    match:
      to:
        destination:
          headers:
            - headerField: "Team-Name"
              value: "Marketing"
  - tokenGroup: "Default"
```

```bash
gcloud alpha network-security token-aggregation-policies import \
    AGGREGATION_POLICY_ID \
    --location=LOCATION \
    --project=PROJECT_ID \
    --source=token_aggregation_policy.yaml
```

### Token budget policy

`token_budget_policy.yaml`:

```yaml
target:
  resources:
    - "//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_ID"
tokenPools:
  - id: "premium-pool"
    tokenGroupMemberships: ["Engineering", "Finance", "Marketing"]
    budget:
      maxTokens: 5000000
      resetPeriod: DAILY
      dryRun: true
      alertThreshold: 0.6
  - id: "Default"
    tokenGroupMemberships: ["Default"]
    budget:
      maxTokens: 100000
      resetPeriod: DAILY
      dryRun: true
      alertThreshold: 0.6
```

```bash
gcloud alpha network-security token-budget-policies import \
    BUDGET_POLICY_ID \
    --location=LOCATION \
    --project=PROJECT_ID \
    --source=token_budget_policy.yaml
```

## Options / Props

### Rules and pools

| Field | Description |
|---|---|
| `target.resources` | Required. One Agent Gateway in the same project and location. The same gateway in both policies. |
| `rules[].tokenGroup` | Required. Unique group name; the first matching rule applies. |
| `rules[].match.from.source.agents` | Calling agent IAM principals (OR). Exact strings: `serviceAccount:EMAIL` or an Agent Identity `principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/SERVICE/RESOURCE_PATH` (`proj-PROJECT_NUMBER` instead of `org-ORGANIZATION_ID` when the project isn't in an organization); an unsupported format is accepted but never matches. |
| `rules[].match.to.destination.headers` | HTTP request headers (AND): case-insensitive name, exact value. |
| `rules[].match.to.destination.modelEndpoints` | Model provider hosts (OR). Matching by model name isn't supported. |
| `tokenPools[].tokenGroupMemberships` | Required. Groups that share the pool; each group belongs to at most one pool. |
| `tokenPools[].budget.maxTokens` | Required. Tokens allowed in each reset period. |
| `tokenPools[].budget.resetPeriod` | Required. `DAILY` (midnight US/Pacific) or `HOURLY` (top of each UTC hour). |
| `tokenPools[].budget.alertThreshold` | Fraction greater than 0.0 and less than 1.0 that writes a warning log entry. |
| `tokenPools[].budget.dryRun` | `false` (default) rejects requests with HTTP `429` when the budget is used up; `true` only logs. |

## Notes

- Supported: agents on GKE and Cloud Run, with Secure Web Proxy as the self-managed Agent Gateway. Google-managed gateways (`googleManaged`) aren't supported. Models: Gemini, Anthropic, and OpenAI API-compatible models on the Gemini platform or compatible external providers.
- Not a hard cap: output tokens are counted only after a response completes, so concurrent requests can exceed `maxTokens` before later ones get `429`. Set an `alertThreshold` such as 0.6 or 0.8 and test with `dryRun: true` before enforcing.
- Don't rely on HTTP request headers for tenant isolation or enforcement unless a trusted proxy strips and overwrites them before traffic reaches the gateway.
- Traffic that matches no rule is recorded under the `unmatched` group. If a group is in no pool, the gateway allows the request and records the pool name `undefined`. A last rule without `match` catches the rest.
- You can't use token management policies with Model Armor on the same Secure Web Proxy resource; use separate ones (overview page). Source inconsistency: the configuration page says only "You can't use token management policies with Model Armor."
- Limits: one `TokenAggregationPolicy` and one `TokenBudgetPolicy` for each project, up to 10 rules and 10 pools. Unavailable in Google Cloud Dedicated universes.
- Metrics: `gen_ai.client.token.usage` and `ratelimiting.googleapis.com/gcp.token_management.token.estimated_cost`. The cost is an estimate from default list prices, not billing data.
- Roles: Network Security Admin (`roles/networksecurity.admin`), plus Network Services Admin (`roles/networkservices.admin`) or a custom role with the binding permissions to bind the aggregation policy to a gateway. APIs: `networksecurity.googleapis.com`, `ratelimiting.googleapis.com`, `networkservices.googleapis.com`, `monitoring.googleapis.com` and `logging.googleapis.com`.
- Delete in reverse order: the budget policy first, then the aggregation policy.
- Request-count rate limiting is a separate mechanism (`RateLimitPolicy`).
- Preview: subject to the "Pre-GA Offerings Terms". The gcloud commands are in the `alpha` track.
- Source: https://docs.cloud.google.com/gemini/platform/govern/policies/token-management-overview and https://docs.cloud.google.com/gemini/platform/govern/policies/configure-token-management (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [agent-gateway-overview.md](./agent-gateway-overview.md)
- [govern.md](./govern.md)
- [semantic-governance-overview.md](./semantic-governance-overview.md)
