---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/oidc-identity/
---

# OIDC identity reference and security model

Both `federated_credentials` and `oidc_tokens` sign short-lived OIDC JWTs representing the deployed Worker identity.

## Signature / Usage

### Find the account ID and Worker ID

Trust policies need the account ID (`<ACCOUNT_ID>`, in the issuer URL) and the Worker script ID (`<WORKER_ID>`, in the subject `worker:<WORKER_ID>`). Cloudflare assigns the Worker ID on first deploy; renaming keeps it, deleting and recreating with the same name generates a new one. Deploying a Worker with an `oidc_tokens` binding prints issuer and subject. Or:

```sh
cf workers get <WORKER_NAME>
```

```sh
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/workers/workers/<WORKER_NAME>" \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" |
	jq --raw-output '.result.id'
```

### Preview ID and Previews

Previews use subject `worker:<WORKER_ID>:preview:<PREVIEW_ID>`, `execution: "preview"`, and a `preview_id` claim. `cf previews deploy` prints `preview_id` in its JSON output, and `npx wrangler preview --json` prints `preview.id`. Previews do not inherit production bindings: declare them under `previews.federated_credentials` / `previews.oidc_tokens`, or branch on `isPreview` in `cloudflare.config.ts`:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "orders-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "federated_credentials": [
    {
      "binding": "ORDERS_AWS",
      "provider": "aws",
      "role_arn": "arn:aws:iam::123456789012:role/orders-worker",
      "region": "eu-west-1"
    }
  ],
  "oidc_tokens": [
    {
      "binding": "API_TOKEN",
      "audience": "https://api.example.com"
    }
  ],
  "previews": {
    "federated_credentials": [
      {
        "binding": "ORDERS_AWS",
        "provider": "aws",
        "role_arn": "arn:aws:iam::123456789012:role/orders-worker-staging",
        "region": "eu-west-1"
      }
    ],
    "oidc_tokens": [
      {
        "binding": "API_TOKEN",
        "audience": "https://api-staging.example.com"
      }
    ]
  }
}
```

A production policy pinned to `worker:<WORKER_ID>` does not accept Preview tokens, so configure a separate staging role, service account, federation rule, or verifier policy first.

### Handle errors

`fetch()` on a `federated_credentials` binding throws an `Error` whose message starts with a stable code, `authorization_error`, or `Internal error (reference: <id>)`. Uncaught errors fail the request with a 1101 error. `4xx` / `5xx` responses from the provider API are returned as a normal `Response`.

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		try {
			return await env.ORDERS_AWS.fetch(
				"https://orders-bucket.s3.eu-west-1.amazonaws.com/latest.json",
			);
		} catch (error) {
			const message = error instanceof Error ? error.message : String(error);
			const code = /^(\w+):/.exec(message)?.[1];
			// Binding errors contain codes and support references, never tokens.
			console.error("federated credential failed", code ?? message);
			return new Response("Upstream unavailable", { status: 502 });
		}
	},
} satisfies ExportedHandler<Env>;
```

With the Anthropic or OpenAI SDK, the binding error is on `error.cause`.

## Options / Props

### Issuers and discovery

| Binding | Issuer (`iss`) | Discovery document | JWKS endpoint |
| --- | --- | --- | --- |
| `federated_credentials` | `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated` | `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated/.well-known/openid-configuration` | `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/.well-known/jwks.json` |
| `oidc_tokens` | `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>` | `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/.well-known/openid-configuration` | `https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/.well-known/jwks.json` |

The JWKS is also at `.../accounts/<ACCOUNT_ID>/.well-known/jwks`. Discovery and JWKS endpoints answer `GET` and `HEAD` with `Cache-Control: public, max-age=300`; if signing keys are temporarily unavailable, the JWKS endpoint returns `503` with `Cache-Control: no-store`.

### JWT header and claims

Header: `alg` (`ES256` default, or `RS256` on `oidc_tokens` only), `kid` (RFC 7638 JWK SHA-256 thumbprint), `typ` (`JWT`).

| Claim | Value | Description |
| --- | --- | --- |
| `iss` | `.../accounts/<ACCOUNT_ID>/federated` or `.../accounts/<ACCOUNT_ID>` | Account-scoped issuer. |
| `sub` | `worker:<WORKER_ID>` | Immutable Worker script ID. Previews use `worker:<WORKER_ID>:preview:<PREVIEW_ID>`. |
| `aud` | Provider default or configured `audience` | Intended verifier audience. |
| `iat` | Unix timestamp (seconds) | Issued at. |
| `nbf` | Unix timestamp (seconds) | Equal to `iat`. |
| `exp` | Unix timestamp (seconds) | `iat + 300`. |
| `jti` | Random UUID | Unique per signed JWT. |
| `execution` | `"deployed"` or `"preview"` | Production deployment or Preview. |
| `worker_id` | `<WORKER_ID>` | Worker script ID. |
| `version_id` | `<VERSION_ID>` | Changes on every deploy; do not pin trust policies to it. |
| `preview_id` | `<PREVIEW_ID>` | Previews only. |

AWS binding tokens also carry `https://aws.amazon.com/roles` (configured role ARN), `https://aws.amazon.com/role_session_name` (`worker-<WORKER_ID>`), and `https://aws.amazon.com/session_duration` (`900`).

### Security model

- `federated_credentials` and `oidc_tokens` use separate issuer URLs, although both publish keys from the same account JWKS and emit the same `sub`. Trust only the `/federated` issuer for cloud trust policies: if a role also trusts the base account issuer, a deployer can add an `oidc_tokens` binding and extract credentials directly.
- Match `sub` exactly, never by prefix or wildcard, and require `execution == "deployed"` when Previews must not assume production roles.
- Outside Worker memory, the binding rejects non-HTTPS URLs, custom ports, userinfo, credential-minting endpoints, and non-allowlisted hosts; signs five-minute `ES256` JWTs with Cloudflare-managed keys; caches credentials in isolated memory per Worker version and drops a cached credential on `401` when it is at least 60 seconds old; strips caller authentication headers and credential query parameters; enforces `redirect: "manual"`; and streams bodies without buffering.

### Common error codes

| Error | Cause |
| --- | --- |
| `<provider>_host_not_allowed` | Not HTTPS, port or userinfo, or outside the provider allowlist. |
| `<provider>_unavailable` | Token exchange `5xx` / `429`, no usable token, five-second timeout, or provider API timeout after 60 minutes. Retrying can succeed. |
| `authorization_error` | Binding configuration metadata failed platform validation. |
| `Internal error (reference: <id>)` | Token signing or binding execution failed unexpectedly. |

`<provider>` is `aws`, `gcp`, `anthropic`, or `openai`.

### Local development and platform limitations

- No local signer. In `@cloudflare/vitest-plugin`, pass a fake binding in the handler's `env`, or use `withEnv()` when code imports `env` from `cloudflare:workers`. Do not call `vi.spyOn()` on a missing binding.
- Remote bindings: Wrangler 4.173.1, the Cloudflare Vite plugin 2.0.3, and `@cloudflare/vitest-plugin` 1.11.3 do not support remote connections for these two bindings.
- `wrangler dev --remote` has no deployed Worker identity and rejects both bindings. For end-to-end tests use a Preview or a deployed staging Worker with its own trust policy.
- Version URLs: Workers with these bindings do not receive Version URLs.
- Workers for Platforms: not supported on user Workers inside dispatch namespaces.
- Both are non-inheritable bindings in Wrangler environments: declare them in each named environment. In `cloudflare.config.ts`, return the required bindings for each `mode`.

## Notes

- Public beta.
- Previews, environments, and Vitest setup in general are covered by the cloudflare-wrangler skill; offline tests for these bindings are described at https://developers.cloudflare.com/workers/testing/vitest-integration/#test-federated-credentials-and-oidc-tokens-offline.
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/oidc-identity/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [overview.md](./overview.md)
- [oidc-tokens.md](./oidc-tokens.md)
- [../bindings-rpc/version-metadata.md](../bindings-rpc/version-metadata.md)
