---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/custom-provider-gateways/
---

# Custom provider gateways

When several Workers need a provider without a built-in `federated_credentials` adapter (Azure, Vault, a partner API), put `oidc_tokens` in one dedicated gateway Worker (`workers_dev = false`, no public routes) and call it over a Service binding. Application Workers never see OIDC JWTs or exchanged access tokens.

## Signature / Usage

Flow: the application Worker calls the gateway over a Service binding; the gateway calls `getToken()` and exchanges the JWT at the provider token endpoint on a cache miss, caches the short-lived access token, sends the authorized HTTPS request, and returns the response.

### Option 1: Workers RPC gateway

Use a named `WorkerEntrypoint` when callers should invoke specific domain operations. The example uses two sibling projects, `gateway/` and `team-app/`. Gateway configuration:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "custom-provider-gateway",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "workers_dev": false,
  "oidc_tokens": [
    {
      "binding": "PARTNER_TOKEN",
      "audience": "https://api.partner.example.com"
    }
  ]
}
```

```ts
import { WorkerEntrypoint } from "cloudflare:workers";

interface GatewayEnv {
	PARTNER_TOKEN: OidcTokenBinding;
}

interface CachedToken {
	token: string;
	fetchedAt: number;
	refreshAt: number;
}

let cached: CachedToken | undefined;

async function getAccessToken(env: GatewayEnv): Promise<string> {
	const now = Date.now();
	if (cached && now < cached.refreshAt) {
		return cached.token;
	}

	const assertion = await env.PARTNER_TOKEN.getToken();
	const response = await fetch("https://auth.partner.example.com/oauth/token", {
		method: "POST",
		headers: { "Content-Type": "application/x-www-form-urlencoded" },
		body: new URLSearchParams({
			grant_type: "urn:ietf:params:oauth:grant-type:token-exchange",
			subject_token_type: "urn:ietf:params:oauth:token-type:jwt",
			subject_token: assertion,
		}),
		redirect: "manual",
	});

	if (!response.ok) {
		cached = undefined;
		throw new Error(`Partner token exchange failed (${response.status})`);
	}

	const data = (await response.json()) as {
		access_token?: unknown;
		expires_in?: unknown;
	};
	if (
		typeof data.access_token !== "string" ||
		!data.access_token ||
		typeof data.expires_in !== "number" ||
		!Number.isFinite(data.expires_in) ||
		data.expires_in <= 0
	) {
		cached = undefined;
		throw new Error("Invalid token exchange response");
	}

	const lifetimeMs = data.expires_in * 1000;
	const refreshMarginMs = Math.min(5 * 60_000, lifetimeMs / 3);
	cached = {
		token: data.access_token,
		fetchedAt: now,
		refreshAt: now + lifetimeMs - refreshMarginMs,
	};
	return cached.token;
}

export class PartnerGateway extends WorkerEntrypoint<GatewayEnv> {
	async listRecords(prefix: string): Promise<{ records: string[] }> {
		if (!/^[a-z0-9/_-]{1,128}$/i.test(prefix)) {
			throw new Error("Invalid prefix");
		}

		const token = await getAccessToken(this.env);
		const url = new URL("https://api.partner.example.com/v1/records");
		url.searchParams.set("prefix", prefix);

		const response = await fetch(url, {
			headers: { Authorization: `Bearer ${token}` },
			redirect: "manual",
		});

		if (
			response.status === 401 &&
			cached &&
			Date.now() - cached.fetchedAt >= 60_000
		) {
			cached = undefined;
		}

		if (!response.ok) {
			throw new Error(`Partner API error (${response.status})`);
		}

		return (await response.json()) as { records: string[] };
	}
}

export default {
	fetch(): Response {
		return new Response("Use the PartnerGateway RPC entrypoint", {
			status: 400,
		});
	},
};
```

Caller configuration:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "team-app",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "services": [
    {
      "binding": "PARTNER_API",
      "service": "custom-provider-gateway",
      "entrypoint": "PartnerGateway"
    }
  ]
}
```

With Wrangler, generate types in `team-app/` passing the caller configuration first (the official example uses `wrangler.toml` in both projects; adjust the paths for `wrangler.jsonc`):

```bash
npx wrangler types -c wrangler.toml -c ../gateway/wrangler.toml
```

```ts
export default {
	async fetch(request: Request, env: Env): Promise<Response> {
		const prefix = new URL(request.url).searchParams.get("prefix") ?? "orders/";
		const result = await env.PARTNER_API.listRecords(prefix);
		return Response.json(result);
	},
} satisfies ExportedHandler<Env>;
```

With `cloudflare.config.ts`, import the gateway definition to infer its RPC methods; a Worker name alone gives a generic `Fetcher`. The Cloudflare CLI command is `cf workers types`.

### Option 2: Host-allowlisted `fetch()` gateway (Azure Blob Storage)

Microsoft Entra ID federated identity credentials require `RS256` and the audience `api://AzureADTokenExchange`.

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "azure-storage-gateway",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "workers_dev": false,
  "oidc_tokens": [
    {
      "binding": "AZURE_OIDC",
      "audience": "api://AzureADTokenExchange",
      "alg": "RS256"
    }
  ],
  "vars": {
    "AZURE_TENANT_ID": "<AZURE_TENANT_ID>",
    "AZURE_CLIENT_ID": "<AZURE_CLIENT_ID>",
    "STORAGE_ACCOUNT": "<STORAGE_ACCOUNT>"
  }
}
```

Deploy the gateway, then add a federated identity credential on the Entra app registration with the printed issuer (`https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>`), subject (`worker:<WORKER_ID>`), and that audience.

The federated identity credential only lets the gateway get a token; it grants no access to blob data. Also assign the app's service principal the Azure RBAC role `Storage Blob Data Reader`, scoped to the container the gateway reads (`reports` in this example), or the read request fails with `403`. The container scope has this form:

```text
/subscriptions/<subscription-id>/resourceGroups/<resource-group-name>/providers/Microsoft.Storage/storageAccounts/<storage-account-name>/blobServices/default/containers/<container-name>
```

The handler allows only `GET` and `HEAD` requests under `/reports/` on the storage account host, replaces any caller `Authorization` header, and blocks redirects:

Adapted (not in the official docs): the official handler forwards any method and path on the storage account host; this one adds a `GET` / `HEAD` check and a `/reports/` path prefix check, and therefore forwards no request body.

```ts
interface CachedToken {
	token: string;
	fetchedAt: number;
	refreshAt: number;
}

let cached: CachedToken | undefined;

async function getAzureToken(env: Env): Promise<string> {
	const now = Date.now();
	if (cached && now < cached.refreshAt) {
		return cached.token;
	}

	const assertion = await env.AZURE_OIDC.getToken();
	const response = await fetch(
		`https://login.microsoftonline.com/${env.AZURE_TENANT_ID}/oauth2/v2.0/token`,
		{
			method: "POST",
			headers: { "Content-Type": "application/x-www-form-urlencoded" },
			body: new URLSearchParams({
				grant_type: "client_credentials",
				client_id: env.AZURE_CLIENT_ID,
				client_assertion_type:
					"urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
				client_assertion: assertion,
				scope: "https://storage.azure.com/.default",
			}),
			redirect: "manual",
		},
	);

	if (!response.ok) {
		cached = undefined;
		throw new Error(`Entra token exchange failed (${response.status})`);
	}

	const data = (await response.json()) as {
		access_token?: unknown;
		expires_in?: unknown;
	};
	if (
		typeof data.access_token !== "string" ||
		!data.access_token ||
		typeof data.expires_in !== "number" ||
		!Number.isFinite(data.expires_in) ||
		data.expires_in <= 0
	) {
		cached = undefined;
		throw new Error("Invalid Entra token response");
	}

	const lifetimeMs = data.expires_in * 1000;
	const refreshMarginMs = Math.min(5 * 60_000, lifetimeMs / 3);
	cached = {
		token: data.access_token,
		fetchedAt: now,
		refreshAt: now + lifetimeMs - refreshMarginMs,
	};
	return cached.token;
}

export default {
	async fetch(request: Request, env: Env): Promise<Response> {
		const url = new URL(request.url);
		const allowedHost = `${env.STORAGE_ACCOUNT}.blob.core.windows.net`;

		if (
			url.protocol !== "https:" ||
			url.hostname !== allowedHost ||
			url.port !== "" ||
			url.username !== "" ||
			url.password !== ""
		) {
			return new Response("Host not allowed", { status: 403 });
		}

		if (request.method !== "GET" && request.method !== "HEAD") {
			return new Response("Method not allowed", { status: 405 });
		}

		if (!url.pathname.startsWith("/reports/")) {
			return new Response("Path not allowed", { status: 403 });
		}

		const token = await getAzureToken(env);
		const headers = new Headers(request.headers);
		headers.set("Authorization", `Bearer ${token}`);
		if (!headers.has("x-ms-version")) {
			headers.set("x-ms-version", "2023-11-03");
		}

		const response = await fetch(url, {
			method: request.method,
			headers,
			redirect: "manual",
		});

		if (
			response.status === 401 &&
			cached &&
			Date.now() - cached.fetchedAt >= 60_000
		) {
			cached = undefined;
		}

		return response;
	},
} satisfies ExportedHandler<Env>;
```

Caller configuration and call:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "reports-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "services": [
    {
      "binding": "AZURE_STORAGE",
      "service": "azure-storage-gateway"
    }
  ]
}
```

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		return env.AZURE_STORAGE.fetch(
			"https://<STORAGE_ACCOUNT>.blob.core.windows.net/reports/latest.json",
		);
	},
} satisfies ExportedHandler<Env>;
```

## Options / Props

| Property | Practice |
| --- | --- |
| No token exposure | Callers never hold the OIDC JWT or provider access token |
| Least privilege | Expose only validated RPC methods or an explicit HTTPS host allowlist |
| No public surface | `workers_dev = false` (`workersDev: false`) and no public routes |
| Centralized auth | One team maintains the trust policy, token exchange, and error handling |

## Notes

- Public beta.
- Never return `env.<BINDING>` or a raw token string from an RPC method or HTTP response: the recipient could authenticate as the gateway Worker's subject.
- The application Worker examples do not authenticate their callers. Before exposing them publicly, authenticate the caller and restrict which data they can reach.
- Token caching in module scope is per isolate. The examples refresh with a margin and drop the cached token on `401` when it is at least 60 seconds old.
- A host allowlist alone is not enough for a `fetch()` gateway: any caller with the Service binding could use every method and path the access token permits. Restrict methods and paths in the gateway, and keep the role scope as narrow as those paths.
- The role assignment step is not on the Cloudflare page. It follows Microsoft Learn, which also states that role assignment changes can take up to 10 minutes to take effect: https://learn.microsoft.com/en-us/azure/storage/blobs/assign-azure-role-data-access (fetched 2026-12-24)
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/custom-provider-gateways/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [oidc-tokens.md](./oidc-tokens.md)
- [oidc-identity.md](./oidc-identity.md)
- [../bindings-rpc/service-bindings-rpc.md](../bindings-rpc/service-bindings-rpc.md)
