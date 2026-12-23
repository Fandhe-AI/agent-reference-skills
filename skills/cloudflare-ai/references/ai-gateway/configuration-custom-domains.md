---
source: https://developers.cloudflare.com/ai-gateway/configuration/custom-domains/
---

# Custom domains

Send AI Gateway requests through a hostname you own (e.g. `ai.example.com`) instead of `gateway.ai.cloudflare.com`; account and gateway IDs drop out of the URL.

## Signature / Usage

REST API format on the custom domain (no account or gateway ID in the path):

```bash
curl -X POST "https://ai.example.com/v1/chat/completions" \
  --header "Authorization: Bearer $CF_AIG_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
    "model": "openai/gpt-6-luna",
    "messages": [
      {
        "role": "user",
        "content": "What is Cloudflare?"
      }
    ]
  }'
```

Using the OpenAI SDK:

```javascript
import OpenAI from "openai";

const openai = new OpenAI({
	apiKey: CF_AIG_TOKEN,
	baseURL: "https://ai.example.com/v1",
});

const response = await openai.chat.completions.create({
	model: "openai/gpt-6-luna",
	messages: [{ role: "user", content: "What is Cloudflare?" }],
});
```

Provider-native format:

```bash
curl -X POST "https://ai.example.com/openai/v1/chat/completions" \
  --header "cf-aig-authorization: Bearer $CF_AIG_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
    "model": "gpt-6-luna",
    "messages": [
      {
        "role": "user",
        "content": "What is Cloudflare?"
      }
    ]
  }'
```

When setting up through the API, the API does not create DNS; create a proxied CNAME to the returned `cname_target`.

Adapted (not in the official docs): the official command embeds a URL-encoded brace placeholder (`%7Bzone_id%7D`) that is never substituted; a shell variable is used instead.

```bash
curl "https://api.cloudflare.com/client/v4/zones/${ZONE_ID}/dns_records" \
	--request POST \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
	--json '{
		"type": "CNAME",
		"name": "ai",
		"content": "<cname-target>",
		"proxied": true
	}'
```

## Options / Props

### REST API endpoints on the custom domain

| REST API endpoint              | Custom domain endpoint                       | Format                  |
| ------------------------------ | -------------------------------------------- | ----------------------- |
| `POST /ai/run`                 | `https://ai.example.com/run`                 | Universal envelope      |
| `POST /ai/v1/chat/completions` | `https://ai.example.com/v1/chat/completions` | OpenAI Chat Completions |
| `POST /ai/v1/responses`        | `https://ai.example.com/v1/responses`        | OpenAI Responses API    |
| `POST /ai/v1/messages`         | `https://ai.example.com/v1/messages`         | Anthropic Messages API  |

### Management API (base `https://api.cloudflare.com/client/v4`)

| Operation | Method and path |
| --- | --- |
| Create | `POST /accounts/{account_id}/ai-gateway/gateways/{gateway_id}/custom-domains` |
| List | `GET /accounts/{account_id}/ai-gateway/gateways/{gateway_id}/custom-domains` |
| Get | `GET /accounts/{account_id}/ai-gateway/gateways/{gateway_id}/custom-domains/{hostname}` |
| Delete | `DELETE /accounts/{account_id}/ai-gateway/gateways/{gateway_id}/custom-domains/{hostname}` |

Create body:

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| domain | string | — | Required. Custom hostname that you own, such as `ai.example.com` |
| zone_id | string | — | Required. ID of the Cloudflare zone that contains the custom hostname |
| minTLS | string | — | `1.0`, `1.1`, `1.2`, or `1.3` |

The create response returns `hostname`, `gateway_id`, `status` (`initializing`, `pending_dcv`, `active`, `blocked`, or `error`), `cname_target`, `created_at`, and `modified_at` (epoch milliseconds).

## Notes

- Source: https://developers.cloudflare.com/ai-gateway/configuration/custom-domains/ and https://developers.cloudflare.com/changelog/post/2026-12-15-custom-domains-rest-api/ (pin 41582ade / fetched 2026-12-23).
- Request bodies and model names are the same as on the REST API. Because the hostname identifies the gateway, you do not need the `cf-aig-gateway-id` header. You can point the OpenAI or Anthropic SDKs at the custom domain by setting the base URL to `https://ai.example.com/v1`.
- Provider-native routes and OpenAI-compatible `compat` routes also work (e.g. `https://ai.example.com/compat/chat/completions`).
- If the gateway requires authentication, pass the AI Gateway token in the `Authorization` header or the `cf-aig-authorization` header. If the domain is protected by Cloudflare Access, the request must also include a valid Access token.
- Corrected from the official docs: `%7Bzone_id%7D` replaced with a shell variable (see Signature / Usage).
- Source of the management API tables: the `custom-domains` paths of https://github.com/cloudflare/api-schemas/blob/main/openapi.json (fetched 2026-12-24). Reference: https://developers.cloudflare.com/api/ai-gateway/custom-domains/
- Dashboard: AI > AI Gateway > gateway > **Domains** tab > **Add Domain**; the DNS record is created automatically.
- Status stays `pending_dcv` until domain control validation completes.

## Related

- [configuration-cloudflare-access.md](./configuration-cloudflare-access.md)
- [configuration-authentication.md](./configuration-authentication.md)
- [usage-chat-completion.md](./usage-chat-completion.md)
