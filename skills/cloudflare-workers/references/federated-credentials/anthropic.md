---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/anthropic/
---

# Anthropic federated credentials

Call the Claude API from a Worker without static API keys. The binding uses Anthropic Workload Identity Federation to exchange a short-lived OIDC token for an OAuth bearer token and attaches it outside your Worker.

## Signature / Usage

Prerequisites: an Anthropic organization with the Admin role, `<ACCOUNT_ID>`, and the deployed `<WORKER_ID>`. The `ant` CLI is optional.

### 1. Configure Workload Identity Federation

Unset API key variables (they take precedence over named profiles, and WIF endpoints reject API keys) and log in under a dedicated admin profile:

```sh
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN
ant auth login --profile admin --admin
```

```sh
ant profile get organization_id --profile admin
ant --profile admin organization:workspaces list --include-default
```

Create a service account. For a workspace other than the Default Workspace, add the service account to it, or token exchanges fail with an opaque `401`:

```sh
ant --profile admin organization:service-accounts create \
  --name claude-worker \
  --organization-role developer
```

```sh
# Required only for workspaces other than the Default Workspace
ant --profile admin organization:service-accounts:workspaces add \
  --service-account-id "<SERVICE_ACCOUNT_ID>" \
  --workspace-id "<WORKSPACE_ID>" \
  --workspace-role workspace_developer
```

Register Cloudflare's federated issuer:

```sh
ant --profile admin organization:federation:issuers create \
  --name cloudflare \
  --issuer-url "https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated" \
  --jwks '{type: discovery}'
```

Create the federation rule pinned to the exact Worker subject and the `deployed` execution claim. Use `--oauth-scope` `workspace:inference`, or `workspace:developer` if the Worker also uses Files, Skills, or Managed Agents (the binding rejects other scopes). Omit a trailing `*` on `--match.subject-prefix`, or Preview deployments also match:

```sh
ant --profile admin organization:federation:rules create \
  --name claude-worker-prod \
  --issuer-id "<ISSUER_ID>" \
  --target.type service_account \
  --target.service-account-id "<SERVICE_ACCOUNT_ID>" \
  --workspace-id "<WORKSPACE_ID>" \
  --oauth-scope "workspace:inference" \
  --match.subject-prefix "worker:<WORKER_ID>" \
  --match.condition 'claims.execution == "deployed"'
```

Switch away from the `admin` profile when finished:

```sh
ant profile activate default
# Or revoke the admin session if you have no other profile:
ant auth logout --profile admin
```

### 2. Configure the binding

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "claude-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "federated_credentials": [
    {
      "binding": "CLAUDE",
      "provider": "anthropic",
      "organization_id": "00000000-0000-0000-0000-000000000000",
      "federation_rule_id": "fdrl_01example",
      "workspace_id": "wrkspc_01example"
    }
  ]
}
```

### 3. Call Claude

To check the binding without running inference, call `GET /v1/models`. A `200` confirms access to the model list. The `workspace:inference` scope also permits inference; it is not a list-only scope.

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		return env.CLAUDE.fetch("https://api.anthropic.com/v1/models", {
			headers: { "anthropic-version": "2023-06-01" },
		});
	},
} satisfies ExportedHandler<Env>;
```

With the official SDK, pass a placeholder `apiKey` and delegate `fetch` to the binding, which strips the placeholder header:

```bash
npm i @anthropic-ai/sdk
```

```ts
import Anthropic from "@anthropic-ai/sdk";

export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const claude = new Anthropic({
			// Placeholder required by the SDK; stripped and replaced by the binding.
			apiKey: "binding",
			fetch: (url, init) => env.CLAUDE.fetch(url, init),
		});

		const message = await claude.messages.create({
			model: "claude-opus-5-6",
			max_tokens: 512,
			messages: [
				{
					role: "user",
					content: "Summarize Cloudflare Workers in one sentence.",
				},
			],
		});

		return Response.json(message);
	},
} satisfies ExportedHandler<Env>;
```

When the binding refuses a request, the SDK throws an `APIConnectionError` with the binding error on `error.cause` (read `error.cause.message`). The SDK retries connection errors twice by default, although only `anthropic_unavailable` can succeed on a retry. Errors from the Claude API itself surface as standard SDK errors.

## Options / Props

| Wrangler key | `cloudflare.config.ts` | Required | Description |
| --- | --- | --- | --- |
| `binding` | Property key under `worker.env` | Yes | Name of the binding on `env`. |
| `provider` | `provider` | Yes | Must be `"anthropic"`. |
| `organization_id` | `organizationId` | Yes | Lowercase UUID of your organization. |
| `federation_rule_id` | `federationRuleId` | Yes | Tagged federation rule ID (`fdrl_...`). |
| `workspace_id` | `workspaceId` | Optional (required for multi-workspace rules) | Tagged workspace ID (`wrkspc_...`). |
| `service_account_id` | `serviceAccountId` | No | Tagged service account ID (`svac_...`). Adds a check that the rule targets this service account. |
| `audience` | `audience` | No | Defaults to `https://api.anthropic.com`. Set only to match a custom Expected audience. |

### Host rules

- Allowed host: `https://api.anthropic.com` only.
- Blocked paths: `/v1/oauth` (token service) and `/v1/organizations` (Admin API).
- Caller-supplied `Authorization` and `X-Api-Key` headers are removed.
- For blocked endpoints or custom flows, use an `oidc_tokens` binding in a [custom provider gateway](./custom-provider-gateways.md) with a **separate** issuer and rule for the base account issuer. Keep any rule used by `federated_credentials` trusting only `/federated`.

### Error codes

| Error code | Cause and resolution |
| --- | --- |
| `anthropic_exchange_denied` | The exchange was rejected without a detailed message. Check the authentication history in the Claude Console. |
| `anthropic_config_invalid` | The request was rejected, for example because the organization or rule does not exist. |
| `anthropic_scope_not_allowed` | The rule grants a scope other than `workspace:inference` or `workspace:developer`. |
| `anthropic_path_not_allowed` | The path is under `/v1/oauth` or `/v1/organizations`, or cannot be decoded unambiguously. |
| `anthropic_host_not_allowed` | Not HTTPS, includes a port or userinfo, or not `api.anthropic.com`. |
| `anthropic_unavailable` | The exchange returned `5xx` or `429`, returned no usable token, or timed out after five seconds, or `api.anthropic.com` timed out after 60 minutes. |

## Notes

- Public beta.
- In the Claude Console (Workload identity > Connect workload): add a Custom OIDC issuer with the `/federated` URL and OIDC discovery, then a rule with subject `worker:<WORKER_ID>` (no `*`), the workspace (set `workspace_id` when several are selected), scope `workspace:inference` (remove the preselected `workspace:developer`), and optionally the condition `claims.execution == "deployed"`. Copy `organization_id`, `federation_rule_id`, and `workspace_id`.
- The official page also shows a raw `fetch()` call to `/v1/messages`; it is omitted here.
- The Claude API itself is covered by the anthropic-api-core skill.
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/anthropic/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26

## Related

- [overview.md](./overview.md)
- [oidc-identity.md](./oidc-identity.md)
- [custom-provider-gateways.md](./custom-provider-gateways.md)
