---
source: https://developers.cloudflare.com/ai-gateway/configuration/bring-your-own-keys/
---

# BYOK (Store Keys)

Store provider API keys with Cloudflare (Secrets Store) once and reference them from the gateway, so requests need no provider key.

## Signature / Usage

```bash
curl https://gateway.ai.cloudflare.com/v1/{account_id}/{gateway_id}/openai/chat/completions \
  -H 'cf-aig-authorization: Bearer {CF_AIG_TOKEN}' \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-6.2-sol", "messages": [...]}'
```

Select a non-default stored key with an alias:

```bash
# Uses the key with alias "production"
curl https://gateway.ai.cloudflare.com/v1/{account_id}/{gateway_id}/openai/chat/completions \
  -H 'cf-aig-authorization: Bearer {CF_AIG_TOKEN}' \
  -H 'cf-aig-byok-alias: production' \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-6.2-sol", "messages": [...]}'
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| cf-aig-byok-alias | request header | `default` | Alias of the stored key to use (direct provider-passthrough requests) |
| Secrets Store secret name (API setup) | string | — | Must be `{gateway_id}_{provider_slug}_{alias}`, e.g. `my-gateway_anthropic_default` |

## Notes

- Source: https://developers.cloudflare.com/ai-gateway/configuration/bring-your-own-keys/; changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26.
- Key activity (2026-11-06 changelog, https://developers.cloudflare.com/changelog/post/2026-11-06-provider-key-security/; pin 34d908a / fetched 2026-11-14): **Provider Keys** groups keys by provider with masked previews, aliases, and last-used and last-updated dates. A **Key security** section highlights keys whose recorded activity is older than 90 days, for review and deletion after checking dependencies. Usage tracking starts November 2026.
- Prerequisites: the gateway is authenticated; you have permission to create and deploy secrets in Secrets Store.
- Dashboard: AI > AI Gateway > gateway > **Provider Keys** > **Add API Key** (provider, key, optional description). AI Gateway creates and names the secret automatically.
- API setup: create the Secrets Store secret first using the naming format above, then create the provider configuration with the same `provider_slug` and `alias`. The returned `secret_id` is not used for runtime lookup, so the naming convention is required.
- Remove provider authorization headers from requests: the stored key is substituted only when the provider authorization header is absent. A header you send is forwarded as-is, and placeholder values cause a provider authentication error. `cf-aig-authorization` is still required.
- Multiple keys per provider with aliases; unspecified requests use alias `default`. On Unified Billing endpoints (e.g. `env.AI.run()` or `/ai/v1/chat/completions`) only the `default` alias is consulted; if missing, the request falls through to Unified Billing.
- Rotation: edit the key entry in the dashboard; applications switch immediately. Deleting a key immediately stops requests that depend on it.
- Stored keys enable rate/budget limits via dynamic routes. An account-wide token with `AI Gateway Run` can consume the stored keys of every gateway in the account; a gateway-scoped token (**Individual AI Gateway Run**) only works on the gateways it names (https://developers.cloudflare.com/ai-gateway/configuration/authentication/, fetched 2026-12-23).
- The "traditional" approach of sending `Authorization: Bearer <provider key>` per request still works; keep that key in a secret binding or environment variable, not in code.

## Related

- [configuration-authentication.md](./configuration-authentication.md)
- [features-unified-billing.md](./features-unified-billing.md)
- [features-dynamic-routing.md](./features-dynamic-routing.md)
- [usage-providers-overview.md](./usage-providers-overview.md)
