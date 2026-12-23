---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/
---

# Federated credentials (OIDC)

Connect a Worker to AWS, Google Cloud, Anthropic, OpenAI, or any service that supports OpenID Connect (OIDC) workload identity (including Microsoft Azure, HashiCorp Vault, Kubernetes, and your own APIs) without storing API keys. For built-in providers, Cloudflare proves your Worker's identity and attaches short-lived credentials outside your Worker, so your code never sees a secret.

## Signature / Usage

Declare the binding in `cloudflare.config.ts` or the Wrangler configuration file:

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "orders-worker",
		entrypoint,
		// Set this to today's date
		compatibilityDate: "2026-12-23",
		env: {
			ORDERS_AWS: bindings.federatedCredential({
				provider: "aws",
				roleArn: "arn:aws:iam::123456789012:role/orders-worker",
				region: "eu-west-1",
			}),
		},
	},
});
```

```jsonc
{
  "federated_credentials": [
    {
      "binding": "ORDERS_AWS",
      "provider": "aws",
      "role_arn": "arn:aws:iam::123456789012:role/orders-worker",
      "region": "eu-west-1"
    }
  ]
}
```

Then call `env.<BINDING>.fetch()`:

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const s3Response = await env.ORDERS_AWS.fetch(
			"https://orders-bucket.s3.eu-west-1.amazonaws.com/latest.json",
		);

		return Response.json({ s3Status: s3Response.status });
	},
} satisfies ExportedHandler<Env>;
```

### How it works

With `federated_credentials`, neither the OIDC JSON Web Token (JWT) nor the temporary provider credential enters your Worker's memory. When your Worker calls `env.<BINDING>.fetch(request)`, Cloudflare executes three steps outside your Worker:

1. **Prove your Worker's identity.** On a cache miss, Cloudflare signs a five-minute OIDC JWT bound to your account ID and Worker ID.
2. **Exchange and cache outside your Worker.** Cloudflare exchanges the JWT at the provider token endpoint and caches the temporary credential in isolated runtime memory, never at rest and never inside your Worker.
3. **Validate and authenticate the request.** Cloudflare checks the URL against the provider host allowlist, strips caller authentication headers, blocks redirects, attaches the provider credential (such as an AWS SigV4 signature or an OAuth bearer token), and streams the request and response.

Keeping credentials outside Worker memory reduces the risk of credential leakage through accidental logging, compromised dependencies, Server-Side Request Forgery (SSRF), or prompt-injected AI agents.

### Develop and test

Neither `federated_credentials` nor `oidc_tokens` has a local signer. To test a real provider trust policy, set up separate trust for a Preview (see [oidc-identity.md](./oidc-identity.md)), then deploy the Preview:

```bash
npx wrangler preview
```

With the Cloudflare CLI, the command is `cf previews deploy`. For offline tests, inject a fake binding with `fetch()`, `handle()`, or `getToken()` before calling your handler.

## Options / Props

| Binding | Use for | Token handling | Page |
| --- | --- | --- | --- |
| `federated_credentials` | AWS | STS exchange and SigV4 signing outside the Worker | [aws.md](./aws.md) |
| `federated_credentials` | Google Cloud and Google Workspace | Bearer or ID token attached outside the Worker | [google-cloud.md](./google-cloud.md) |
| `federated_credentials` | Anthropic (Claude API) | Bearer token attached outside the Worker | [anthropic.md](./anthropic.md) |
| `federated_credentials` | OpenAI | Bearer token attached outside the Worker | [openai.md](./openai.md) |
| `oidc_tokens` | Any other OIDC provider (Azure, Vault, Kubernetes, your own APIs) | Worker mints a short-lived JWT with `getToken()` | [oidc-tokens.md](./oidc-tokens.md) |

## Notes

- Public beta.
- For an API that does not support OIDC workload identity, store static keys in Workers secrets ([../bindings-rpc/secrets.md](../bindings-rpc/secrets.md)), or Secrets Store when shared across Workers.
- When several Workers need a provider without a built-in adapter, isolate `oidc_tokens` in a gateway Worker ([custom-provider-gateways.md](./custom-provider-gateways.md)).
- Configuration keys for each binding are listed on the provider pages and [oidc-tokens.md](./oidc-tokens.md). Wrangler and Vitest integration in general are covered by the cloudflare-wrangler skill, and `cloudflare.config.ts` in general by the cloudflare-cli skill; offline tests for these bindings are described at https://developers.cloudflare.com/workers/testing/vitest-integration/#test-federated-credentials-and-oidc-tokens-offline.
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [oidc-identity.md](./oidc-identity.md)
- [../bindings-rpc/bindings-overview.md](../bindings-rpc/bindings-overview.md)
