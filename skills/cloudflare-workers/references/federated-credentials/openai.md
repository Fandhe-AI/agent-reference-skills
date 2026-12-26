---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/openai/
---

# OpenAI federated credentials

Call the OpenAI API from a Worker without static API keys. The binding uses OpenAI Workload Identity Federation to exchange a short-lived OIDC token at `https://auth.openai.com/oauth/token` for a bearer token and attaches it outside your Worker.

## Signature / Usage

Prerequisites: an OpenAI organization with permission to manage Workload Identity Providers and service account mappings, `<ACCOUNT_ID>`, and the deployed `<WORKER_ID>`.

### 1. Configure Workload Identity Federation

In the OpenAI Platform UI (Organization Settings > Security > Workload Identity Provider), create a provider with issuer `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated` and audience `https://api.openai.com/v1`, then a service account mapping matching the exact `sub` (`worker:<WORKER_ID>`) without a wildcard. Copy the Identity Provider ID and the ID in the mapping's read-only **Service account** field, exactly as displayed.

The same can be done with the Administration API. It requires a static admin key, so prefer the UI for one-time setup, or revoke the admin key once provisioning completes:

```sh
curl -X POST "https://api.openai.com/v1/organization/workload_identity_providers" \
  -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "cloudflare-workers",
    "type": "oidc",
    "issuer": "https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated",
    "audience": "https://api.openai.com/v1"
  }'
```

```sh
curl -X POST "https://api.openai.com/v1/organization/workload_identity_providers/<IDENTITY_PROVIDER_ID>/federation_rules" \
  -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "openai-worker-prod",
    "project_id": "<PROJECT_ID>",
    "service_account_id": "<SERVICE_ACCOUNT_ID>",
    "attribute_matchers": {
      "sub": "worker:<WORKER_ID>",
      "execution": "deployed"
    }
  }'
```

To narrow API access below the service account's default permissions, include `"permissions": { "type": "restricted", "scopes": [...] }` in the request body.

### 2. Configure the binding

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "openai-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "federated_credentials": [
    {
      "binding": "OPENAI",
      "provider": "openai",
      "identity_provider_id": "<IDENTITY_PROVIDER_ID>",
      "service_account_id": "<SERVICE_ACCOUNT_ID>"
    }
  ]
}
```

### 3. Call OpenAI

To test without a paid inference request, restrict the mapping to **List models** > **Read** and call `GET /v1/models`. This permission alone does not allow inference.

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		return env.OPENAI.fetch("https://api.openai.com/v1/models");
	},
} satisfies ExportedHandler<Env>;
```

To run inference, grant the mapping permission to create responses and use the official SDK with a placeholder `apiKey`:

```bash
npm i openai
```

```ts
import OpenAI from "openai";

export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const client = new OpenAI({
			// Placeholder required by the SDK; stripped and replaced by the binding.
			apiKey: "binding",
			fetch: (url, init) => env.OPENAI.fetch(url, init),
		});

		const response = await client.responses.create({
			model: "gpt-6-luna",
			input: "Summarize Cloudflare Workers in one sentence.",
		});

		return Response.json({ id: response.id, outputText: response.output_text });
	},
} satisfies ExportedHandler<Env>;
```

When the binding refuses a request, the SDK throws an `APIConnectionError` with the binding error on `error.cause` (read `error.cause.message`). The SDK retries connection errors twice by default, although only `openai_unavailable` can succeed on a retry. Errors from the OpenAI API itself surface as standard SDK errors.

## Options / Props

| Wrangler key | `cloudflare.config.ts` | Required | Description |
| --- | --- | --- | --- |
| `binding` | Property key under `worker.env` | Yes | Name of the binding on `env`. |
| `provider` | `provider` | Yes | Must be `"openai"`. |
| `identity_provider_id` | `identityProviderId` | Yes | Exact ID from the provider list or creation response. |
| `service_account_id` | `serviceAccountId` | Yes | Exact service account ID from the provider mapping, not the mapping ID. |
| `audience` | `audience` | No | Defaults to `https://api.openai.com/v1`. |

### Host rules

- Allowed host: `https://api.openai.com` only. `auth.openai.com` is never reachable through the binding.
- Blocked paths: the Admin API (`/v1/organization`) and `/v1/realtime/client_secrets`, `/v1/realtime/sessions`, `/v1/realtime/transcription_sessions`, `/v1/chatkit/sessions`.
- Caller-supplied `Authorization`, `OpenAI-Organization`, and `OpenAI-Project` headers are removed; the service account determines the organization and project.
- For blocked endpoints or custom flows, use an `oidc_tokens` binding in a [custom provider gateway](./custom-provider-gateways.md) with a **separate** provider and mapping for the base account issuer. Keep any provider used by `federated_credentials` trusting only `/federated`.

### Error codes

| Error code | Cause and resolution |
| --- | --- |
| `openai_exchange_denied` | The token was rejected. Verify the provider matches the issuer and audience, and that exactly one enabled mapping for the service account matches the subject. |
| `openai_config_invalid` | The request was rejected, for example because the identity provider or service account does not exist. |
| `openai_path_not_allowed` | The path is blocked or cannot be decoded unambiguously. |
| `openai_host_not_allowed` | Not HTTPS, includes a port or userinfo, or not `api.openai.com`. |
| `openai_unavailable` | The exchange returned `5xx` or `429`, returned no usable token, or timed out after five seconds, or `api.openai.com` timed out after 60 minutes. |

## Notes

- Public beta.
- The official page also shows a raw `fetch()` call to `/v1/responses`; it is omitted here.
- The OpenAI API itself is covered by the openai-api-core skill.
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/openai/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26

## Related

- [overview.md](./overview.md)
- [oidc-identity.md](./oidc-identity.md)
- [custom-provider-gateways.md](./custom-provider-gateways.md)
