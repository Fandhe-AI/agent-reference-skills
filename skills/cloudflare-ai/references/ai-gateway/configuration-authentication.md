---
source: https://developers.cloudflare.com/ai-gateway/configuration/authentication/
---

# Authenticated Gateway

Require a valid Cloudflare API token on every request to a gateway, preventing unauthorized access and log-storage inflation from invalid requests. New gateways require authentication; existing gateways with it off can continue without it or turn it on, and once on it cannot be turned off.

## Signature / Usage

REST API (`api.cloudflare.com`) uses the standard `Authorization` header:

```bash
# Run `wrangler whoami` to get your account ID to replace $CLOUDFLARE_ACCOUNT_ID,
# and `wrangler auth token` to get an auth token to replace $CLOUDFLARE_API_TOKEN.
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/v1/chat/completions" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{"model": "openai/gpt-6-luna", "messages": [{"role": "user", "content": "What is Cloudflare?"}]}'
```

## Options / Props

### Token scope

| Token | Scope |
|-------|-------|
| `AI Gateway Run`, `Read`, or `Edit` | Every gateway in the account, including gateways with stored BYOK provider keys, which any such token can spend |
| `Individual AI Gateway Run` / `Read` / `Write` | Only the gateways the token names; available only on account-owned tokens (**Specified AI Gateways** scope) |

### Gateway-scoped permissions

| Permission                  | Grants                                                                                                                                                                               |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Individual AI Gateway Run   | Run inference through the selected gateways. Does not grant access to their settings or logs.                                                                                        |
| Individual AI Gateway Read  | View the selected gateways, including log request and response bodies and provider keys. Does not grant access to run inference.                                                     |
| Individual AI Gateway Write | View, edit, and delete the selected gateways, including log request and response bodies and provider keys. Does not grant access to run inference or to store keys in Secrets Store. |

The permissions do not overlap. A token that runs inference through a gateway and manages it needs both Run and Write.

### Endpoint to header

| Endpoint | Header |
|----------|--------|
| REST API (`/ai/run`, `/ai/v1/...`) | `Authorization: Bearer <Cloudflare API token>` |
| Provider-native `gateway.ai.cloudflare.com` | `cf-aig-authorization: Bearer <token>` |

### Behavior matrix

| Authentication setting | Header | Gateway state | Response |
|------------------------|--------|---------------|----------|
| On | present | Authenticated | Request succeeds |
| On | absent | Error | Fails (missing authorization) |
| Off | present | Unauthenticated | Succeeds |
| Off | absent | Unauthenticated | Succeeds |

### Configure through the API

| Operation | `authentication` field | Result |
|-----------|------------------------|--------|
| Create gateway | omitted | Defaults to `true` |
| Create gateway | `false` | HTTP `400` |
| Update gateway | omitted | Current setting preserved |
| Update gateway | `true` | Turned on permanently |
| Update gateway (authentication already on) | `false` | HTTP `400` with `Authentication cannot be disabled once enabled.` |
| Update gateway (existing unauthenticated gateway) | `false` | Accepted; does not allow turning authentication off after it is on |

## Notes

- Source: https://developers.cloudflare.com/ai-gateway/configuration/authentication/ and https://developers.cloudflare.com/changelog/post/2026-12-18-gateway-scoped-tokens/ (pin 41582ade / fetched 2026-12-23). The **Off** row of the behavior matrix applies only to existing gateways that have not enabled authentication. Before turning authentication on for an existing gateway, configure HTTP clients to send a valid Cloudflare API token. Changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26.
- Dashboard setup: **AI Gateway** page > select the gateway > **Settings** (new gateways already require authentication; an existing gateway with authentication off can turn on **Authenticated Gateway**, which cannot be turned off again) > **Create token for this gateway** (account API token builder with **Individual AI Gateway Run** and this gateway selected) or **Create account-wide token** (`AI Gateway Run` on every gateway in the account). The token is shown once; send it in `Authorization` (REST API) or `cf-aig-authorization` (provider-native).
- For several gateways, create an account-owned token, select the **Specified AI Gateways** scope, select the gateways, and add the permissions the token needs.
- `gateway.ai.cloudflare.com` endpoints continue to work; for new integrations the REST API at `api.cloudflare.com` is recommended.
- Requests made through a Workers binding are pre-authenticated within the account; `cf-aig-authorization` need not be added.
- OpenAI SDK usage: set `apiKey` to the Cloudflare API token (read it from an environment variable or secret, not source) and `baseURL` to `https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/ai/v1`. The same `baseURL`/`apiKey` pattern applies to `createOpenAI` from the Vercel AI SDK (see the vercel-ai-sdk skill).

### What a gateway-scoped token can access

A gateway-scoped token works on the following for the gateways it names:

- **Provider-native endpoints** at `gateway.ai.cloudflare.com`, with the token in the `cf-aig-authorization` header.
- **The REST API** at `/ai/run`, `/ai/run/{model}`, and `/ai/v1/*`. Name the gateway in the `cf-aig-gateway-id` header. A request without that header does not fall back to the `default` gateway and is refused.
- **The AI Gateway API** for a gateway's settings, logs, datasets, evaluations, provider keys, dynamic routes, custom domains, model aliases, and policies. Listing gateways returns only the gateways the token can read.

A gateway-scoped token can send requests to custom providers and manage their keys on its gateways. Custom providers themselves belong to the account, so the token cannot create, edit, or delete them.

A gateway-scoped token also cannot create gateways, view account-wide analytics, manage billing or credits, use `/ai/run/proxy`, or use web search. Use an account-wide token for these.

A gateway-scoped token does not include access to Secrets Store. To store provider keys with the API, the token also needs a Secrets Store permission, which applies to every secret in the account.

### Deleted gateways

A gateway-scoped token names each gateway by its `internal_id`, which is never reused. When you delete a gateway, the token stops working on it within about a minute, even if you create a new gateway with the same ID. The token is not deleted and keeps working on any other gateways it names. To cut off access at once, revoke the token.

## Related

- [configuration-bring-your-own-keys.md](./configuration-bring-your-own-keys.md)
- [usage-rest-api.md](./usage-rest-api.md)
- [integrations-workers-ai-binding.md](./integrations-workers-ai-binding.md)
- [configuration-cloudflare-access.md](./configuration-cloudflare-access.md)
