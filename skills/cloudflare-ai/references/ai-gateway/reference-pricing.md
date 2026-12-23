---
source: https://developers.cloudflare.com/ai-gateway/reference/pricing/, https://developers.cloudflare.com/ai-gateway/reference/pricing/enterprise/
---

# Pricing

AI Gateway is available on all plans; core features (dashboard analytics, caching, rate limiting) are free. Logs, DLP, Guardrails, Unified Billing, and Logpush have the terms below. Prices are subject to change.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/ai-gateway/get-started/

Adapted (not in the official docs): the official example uses `@cf/moonshotai/kimi-k2.6`, retired on 2026-11-20 (requests fail with HTTP `410` / error `5028`); replaced with `@cf/zai-org/glm-5.3`.

```bash
# Run `wrangler auth token` to get an auth token to replace $CLOUDFLARE_API_TOKEN,
# and `wrangler whoami` to replace $CLOUDFLARE_ACCOUNT_ID.
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/v1/chat/completions" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "cf-aig-gateway-id: default" \
  --header "Content-Type: application/json" \
  --data '{
    "model": "@cf/zai-org/glm-5.3",
    "messages": [{"role": "user", "content": "What is Cloudflare?"}]
  }'
```

## Options / Props

| Item | Pricing / limit |
|------|-----------------|
| Logs, first gateway on or after September 24, 2026 | Workers Logs pricing and retention |
| Legacy Logs, Workers Free | 100,000 logs total across all gateways |
| Legacy Logs, Workers Paid | 10,000,000 logs per gateway |
| DLP scanning | Free on all plans; without a Zero Trust subscription, two predefined profiles (Financial Information; Social / Insurance / National Identifier Numbers) |
| DLP with Zero Trust DLP subscription | All predefined, custom, integration profiles, datasets, and OCR available |
| Guardrails | Billed as Workers AI token-based inference for `@cf/meta/llama-guard-3-8b`; scales with prompt/response length |
| Unified Billing | 5% fee on credits purchased ($100 purchase is charged $105); provider inference passed through with no markup; self-serve credits require a credit or debit card (no PayPal or other methods) |
| Logpush | Per Logpush pricing, by volume exported and transformed |

### Standard and Enterprise comparison

| Capability                 | Standard (self-serve)                   | Enterprise                                                   |
| -------------------------- | --------------------------------------- | ------------------------------------------------------------ |
| Inference rates            | Provider list price                     | Custom volume discounts on third-party models and Workers AI |
| Payment method             | Credit or debit card (prepaid credits)  | Invoiced billing (contract terms)                            |
| Purchase fee               | 5% on credit purchases                  | Waived                                                       |
| Unified Billing rate limit | 200 requests per 60 seconds per account | Custom higher limits                                         |

## Notes

- Enterprise customers can negotiate custom volume discounts, invoiced billing, and higher rate limits; contact your Cloudflare account team or Cloudflare Sales.
- Volume discounts apply to committed inference spend through Unified Billing and Workers AI, across supported third-party providers in the model catalog and Workers AI inference billed alongside third-party model spend; rates and terms are defined in the Enterprise agreement.
- Source: https://developers.cloudflare.com/ai-gateway/reference/pricing/ and https://developers.cloudflare.com/ai-gateway/reference/pricing/enterprise/ (pin 41582ade / fetched 2026-12-23).
- Legacy Logs storage behavior: see [observability-legacy-logs.md](./observability-legacy-logs.md).
- Adapted from the official docs: the retired `@cf/moonshotai/kimi-k2.6` was replaced with `@cf/zai-org/glm-5.3`, a recommended replacement in https://developers.cloudflare.com/changelog/post/2026-11-05-planned-model-deprecations/ (fetched 2026-12-23). `@cf/zai-org/glm-5.3` requires the Workers Paid plan or prepaid AI Gateway credits.

## Related

- [features-unified-billing.md](./features-unified-billing.md)
- [features-guardrails.md](./features-guardrails.md)
- [features-dlp.md](./features-dlp.md)
- [observability-logpush.md](./observability-logpush.md)
- [reference-limits.md](./reference-limits.md)
