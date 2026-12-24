---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/oidc-tokens/
---

# OIDC tokens

`oidc_tokens` bindings let a Worker request short-lived OIDC JWTs through `env.<BINDING>.getToken()`, for your own APIs, Microsoft Azure, HashiCorp Vault, Kubernetes, or any service without a built-in `federated_credentials` adapter. For AWS, Google Cloud, Anthropic, and OpenAI, prefer [federated credentials](./overview.md) so tokens never enter Worker memory.

## Signature / Usage

### 1. Configure the binding

Declare one `oidc_tokens` entry per target audience; fixing the audience in configuration prevents Worker code from requesting tokens for an unapproved audience:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "my-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "oidc_tokens": [
    {
      "binding": "API_TOKEN",
      "audience": "https://api.example.com"
    }
  ]
}
```

On deploy, the issuer and subject for your verifier's trust policy are printed:

```bash
npx wrangler deploy
```

```txt
OIDC tokens for this Worker:
  Issuer:  https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>
  Subject: worker:<WORKER_ID>
```

### 2. Get a token with `getToken()`

Every call signs a fresh five-minute JWT (`exp = iat + 300`, `nbf = iat`) with a unique `jti`. Anyone holding the JWT can present it until `exp` unless the verifier tracks `jti`, so call `getToken()` only when you need a fresh assertion, never log tokens or return them in responses, and pass `redirect: "manual"` so redirects cannot forward tokens to another host:

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const token = await env.API_TOKEN.getToken();

		return fetch("https://api.example.com/v1/orders", {
			headers: { Authorization: `Bearer ${token}` },
			redirect: "manual",
		});
	},
} satisfies ExportedHandler<Env>;
```

Exchanging the JWT for a provider access token (OAuth 2.0 token exchange, RFC 8693):

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const assertion = await env.EXCHANGE_TOKEN.getToken();

		const exchangeResponse = await fetch(
			"https://auth.example.com/oauth/token",
			{
				method: "POST",
				headers: { "Content-Type": "application/x-www-form-urlencoded" },
				body: new URLSearchParams({
					grant_type: "urn:ietf:params:oauth:grant-type:token-exchange",
					subject_token: assertion,
					subject_token_type: "urn:ietf:params:oauth:token-type:jwt",
				}),
				redirect: "manual",
			},
		);

		if (!exchangeResponse.ok) {
			return new Response("Token exchange failed", { status: 502 });
		}

		const { access_token } = (await exchangeResponse.json()) as {
			access_token: string;
		};

		return fetch("https://api.example.com/v1/orders", {
			headers: { Authorization: `Bearer ${access_token}` },
			redirect: "manual",
		});
	},
} satisfies ExportedHandler<Env>;
```

Check your provider's documentation for the exact endpoint, grant type, and form parameters. To cache the exchanged token or share the provider across Workers, use a [custom provider gateway](./custom-provider-gateways.md).

For a private API behind Workers VPC, bind both the VPC Service and `oidc_tokens`:

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const token = await env.API_TOKEN.getToken();

		return env.INTERNAL_API.fetch("https://internal-api.example.com/v1/orders", {
			headers: { Authorization: `Bearer ${token}` },
			redirect: "manual",
		});
	},
} satisfies ExportedHandler<Env>;
```

### 3. Verify tokens in your own API

- Verify the signature against your account JWKS, pin the expected algorithm (`ES256`, or `RS256` if configured), and verify `iss`, `aud`, `sub`, `exp`, and `nbf`.
- Match `sub` exactly, never by prefix or wildcard: a prefix match also accepts Preview deployments. Check `payload.execution === "deployed"` to reject Previews.
- Refetch the JWKS on an unknown `kid`; never hardcode public keys. A private-network API needs HTTPS egress to the JWKS URL or an internal cache or proxy that refreshes.

```ts
import { createRemoteJWKSet, jwtVerify } from "jose";

const ISSUER = "https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>";
const JWKS = createRemoteJWKSet(new URL(`${ISSUER}/.well-known/jwks.json`));

export default {
	async fetch(request: Request): Promise<Response> {
		const authHeader = request.headers.get("Authorization");
		const token = authHeader?.startsWith("Bearer ")
			? authHeader.slice(7)
			: null;
		if (!token) {
			return new Response("Unauthorized", { status: 401 });
		}

		try {
			const { payload } = await jwtVerify(token, JWKS, {
				issuer: ISSUER,
				audience: "https://api.example.com",
				subject: "worker:<WORKER_ID>",
				algorithms: ["ES256"],
			});

			if (payload.execution !== "deployed") {
				return new Response("Forbidden", { status: 403 });
			}
		} catch {
			return new Response("Unauthorized", { status: 401 });
		}

		return Response.json({ ok: true });
	},
} satisfies ExportedHandler;
```

If the binding sets `alg = "RS256"`, update `algorithms` to `["RS256"]`.

## Options / Props

| Wrangler key | `cloudflare.config.ts` | Required | Description |
| --- | --- | --- | --- |
| `binding` | Property key under `worker.env` | Yes | Name of the binding exposed on `env`. |
| `audience` | `audience` | Yes | Exact `aud` claim of every issued JWT (1 to 2,048 printable ASCII characters, no whitespace). |
| `alg` | `alg` | No | `"ES256"` (default, ECDSA P-256) or `"RS256"` (RSA-3072, for verifiers such as Microsoft Entra ID). `federated_credentials` always uses `"ES256"`. |

### Errors

If `getToken()` cannot sign a token, it rejects with an `Error`. Uncaught errors fail the request with a 1101 error.

| Error message | Cause and resolution |
| --- | --- |
| `Internal error (reference: <id>)` | Token signing failed or exceeded its two-second deadline. The binding fails closed without falling back to another algorithm or key. Log the message and retry or return an unavailable response. |
| `authorization_error` | The binding metadata failed platform validation. |

Log only error messages or request metadata, never the JWT string:

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		let token: string;
		try {
			token = await env.API_TOKEN.getToken();
		} catch (error) {
			const message = error instanceof Error ? error.message : String(error);
			console.error("Failed to issue OIDC token:", message);
			return new Response("Upstream authentication unavailable", {
				status: 503,
			});
		}

		return fetch("https://api.example.com/v1/orders", {
			headers: { Authorization: `Bearer ${token}` },
			redirect: "manual",
		});
	},
} satisfies ExportedHandler<Env>;
```

## Notes

- Public beta.
- `getToken()` takes no arguments. Run `wrangler types` or `cf workers types` to generate the `OidcTokenBinding` type.
- Previews use `previews.oidc_tokens` (or `isPreview` in `cloudflare.config.ts`); Version URL restrictions are in [oidc-identity.md](./oidc-identity.md).
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/oidc-tokens/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [overview.md](./overview.md)
- [oidc-identity.md](./oidc-identity.md)
- [custom-provider-gateways.md](./custom-provider-gateways.md)
