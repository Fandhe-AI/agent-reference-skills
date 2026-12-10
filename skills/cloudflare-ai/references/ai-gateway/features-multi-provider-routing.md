---
source: https://developers.cloudflare.com/ai-gateway/features/routing/multi-provider-routing/
---

# Multi-provider routing

Lets a gateway send a request for a model to any provider that serves it (for example Claude on Anthropic or Google Vertex AI), and use another provider when one fails or is unhealthy.

## Signature / Usage

Turn it on with the gateway update API (`PUT`), or in the dashboard under the gateway **Settings** > **Multi-Provider Routing**:

```json
{
	"multiprovider_enabled": true
}
```

Prefer a provider for one request (`anthropic/claude-haiku-5.5` tries Google Vertex AI first, then Anthropic):

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/v1/messages" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --header "cf-aig-provider-order: google-vertex-ai" \
  --data '{
    "model": "anthropic/claude-haiku-5.5",
    "messages": [{ "role": "user", "content": "Reply with a short greeting." }],
    "max_tokens": 128
  }'
```

If the client cannot set headers, use `/ai/run` and put them in `options.extraHeaders`:

```json
{
	"model": "anthropic/claude-haiku-5.5",
	"input": {
		"messages": [{ "role": "user", "content": "Reply with a short greeting." }],
		"max_tokens": 128
	},
	"options": {
		"extraHeaders": {
			"cf-aig-provider-order": "google-vertex-ai"
		}
	}
}
```

## Options / Props

| Header | Value | Effect |
|--------|-------|--------|
| `cf-aig-allowed-providers` | Comma-separated provider IDs, e.g. `groq,fireworks` | Use only these providers. If none serve the model, `400` |
| `cf-aig-provider-order` | Comma-separated provider IDs, e.g. `groq,workers-ai` | Try these first, in order. List each provider once |
| `cf-aig-provider-sort` | `price` | Order providers not listed in `cf-aig-provider-order` by input and output token price, lowest first; providers without a price keep default order |

## Notes

- Source: https://developers.cloudflare.com/ai-gateway/features/routing/multi-provider-routing/ (cloudflare-docs production e254aca, retrieved 2026-12-10).
- Each model has a primary provider (usually its builder). With the setting on, a request can use every provider serving the model; off, only the primary provider. It is on by default for gateways created on or after December 9, 2026; earlier gateways have it off until enabled.
- The setting does not apply to requests that set `cf-aig-allowed-providers` (they can use the named providers either way) or to model aliases (an alias can use every provider of its models).
- Provider order is a preference: unlisted providers remain in the pool for fallback, it cannot add providers the gateway disallows (use `cf-aig-allowed-providers` to reach a non-primary provider when the setting is off), and an unhealthy preferred provider can be skipped.
- Provider IDs and prices are in the **Providers** section of the model page in the AI model catalog (https://developers.cloudflare.com/ai/models/).
- The response does not name the provider; find it in the gateway log entry (`provider` field), located with the `cf-aig-log-id` response header.

## Related

- [features-model-aliases.md](./features-model-aliases.md)
- [features-auto-router.md](./features-auto-router.md)
- [features-dynamic-routing.md](./features-dynamic-routing.md)
- [header-glossary.md](./header-glossary.md)
