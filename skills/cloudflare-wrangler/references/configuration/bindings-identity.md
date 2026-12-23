---
source: https://developers.cloudflare.com/workers/wrangler/configuration/#federated-credentials
---

# Identity Bindings (Federated credentials, OIDC tokens)

Federated credential bindings authenticate outbound requests to AWS, Google Cloud, Anthropic, and OpenAI using short-lived OpenID Connect (OIDC) federation without exposing tokens or provider credentials to Worker code. OIDC token bindings issue short-lived OpenID Connect JWTs (each with a unique `jti`) for your Worker identity through `env.<BINDING>.getToken()`; each binding is scoped to one fixed audience.

## Signature / Usage

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "federated_credentials": [
    {
      "binding": "ORDERS_AWS",
      "provider": "aws",
      "role_arn": "arn:aws:iam::123456789012:role/orders-worker",
      "region": "eu-west-1"
    },
    {
      "binding": "ANALYTICS_GCP",
      "provider": "gcp",
      "workload_identity_provider": "projects/123456789012/locations/global/workloadIdentityPools/workers/providers/cloudflare",
      "service_account": "analytics@my-project.iam.gserviceaccount.com"
    }
  ]
}
```

```toml
[[federated_credentials]]
binding = "ORDERS_AWS"
provider = "aws"
role_arn = "arn:aws:iam::123456789012:role/orders-worker"
region = "eu-west-1"

[[federated_credentials]]
binding = "ANALYTICS_GCP"
provider = "gcp"
workload_identity_provider = "projects/123456789012/locations/global/workloadIdentityPools/workers/providers/cloudflare"
service_account = "analytics@my-project.iam.gserviceaccount.com"
```

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "oidc_tokens": [
    {
      "binding": "API_TOKEN",
      "audience": "https://api.example.com"
    },
    {
      "binding": "AZURE_OIDC",
      "audience": "api://AzureADTokenExchange",
      "alg": "RS256"
    }
  ]
}
```

```toml
[[oidc_tokens]]
binding = "API_TOKEN"
audience = "https://api.example.com"

[[oidc_tokens]]
binding = "AZURE_OIDC"
audience = "api://AzureADTokenExchange"
alg = "RS256"
```

## Options / Props

### `federated_credentials`

Assign an array of provider objects to the `federated_credentials` key. Each entry requires `binding` and `provider`, plus provider-specific fields.

| Name | Type | Description |
| --- | --- | --- |
| `binding` | `string` required | The binding name exposed on `env`. |
| `provider` | `string` required | Target provider: `"aws"`, `"gcp"`, `"anthropic"`, or `"openai"`. |
| `audience` | `string` optional | Overrides the JWT `aud` claim (`1` to `2,048` printable ASCII characters, no whitespace). |
| `role_arn` | `string` required (`aws`) | IAM role ARN (`arn:aws:iam::<12-digit-account-id>:role/<role-name>`). |
| `region` | `string` required (`aws`) | AWS region for the STS exchange (for example, `"eu-west-1"`). |
| `workload_identity_provider` | `string` required (`gcp`) | Resource name using the numeric project number (`projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/<POOL_ID>/providers/<PROVIDER_ID>`). Pool and provider IDs must be 4 to 32 characters of `[a-z0-9-]` and cannot start with `gcp-`. |
| `service_account` | `string` optional (`gcp`) | Service account email for impersonation, domain-wide delegation, or Cloud Run. Required with `subject` or `target_url`. |
| `scopes` | `string[]` optional (`gcp`) | 1 to 20 OAuth scopes under `https://www.googleapis.com/auth/`. For access tokens, defaults to `["https://www.googleapis.com/auth/cloud-platform"]`. Required with `subject`. Omit with `target_url`. |
| `subject` | `string` optional (`gcp`) | Workspace user email for keyless domain-wide delegation (requires `service_account` and `scopes`). Omit with `target_url`. |
| `target_url` | `string` optional (`gcp`) | HTTPS origin of a private Cloud Run service (`targetUrl` in `cloudflare.config.ts`). Use the `run.app` service URL, not a tag URL or custom domain. Omit the port, path, trailing slash, query, and fragment. Requires `service_account` and cannot be combined with `scopes` or `subject`. The binding sends an ID token instead of an access token. |
| `organization_id` | `string` required (`anthropic`) | Lowercase Anthropic organization UUID. |
| `federation_rule_id` | `string` required (`anthropic`) | Federation rule ID (`fdrl_...`). |
| `workspace_id` | `string` optional (`anthropic`) | Workspace ID (`wrkspc_...`). Required when the rule applies to multiple workspaces or all workspaces. |
| `service_account_id` | `string` optional (`anthropic`) | Service account ID (`svac_...`). Optional check that the rule targets that exact service account. |
| `identity_provider_id` | `string` required (`openai`) | OpenAI Workload Identity Provider ID. Copy the exact value from OpenAI. |
| `service_account_id` | `string` required (`openai`) | OpenAI service account ID from the provider mapping. Copy the exact value without changing its prefix. |

### `oidc_tokens`

| Name | Type | Description |
| --- | --- | --- |
| `binding` | `string` required | The binding name exposed on `env`. |
| `audience` | `string` required | The `aud` claim of every issued JWT (`1` to `2,048` printable ASCII characters, no whitespace). |
| `alg` | `string` optional | Signing algorithm: `"ES256"` (default) or `"RS256"`. |

## Notes

- To configure these bindings for Previews, declare them under `previews.federated_credentials` or `previews.oidc_tokens`, pointed at a non-production role, service account, federation rule, or verifier audience that trusts the Preview subject (`worker:<WORKER_ID>:preview:<PREVIEW_ID>`). Source: https://developers.cloudflare.com/workers/previews/configuration/
- Both keys are non-inheritable; see [top-level-keys.md](./top-level-keys.md).
- wrangler 4.173.0 added `federated_credentials`; accounts must be enabled for that binding before they can deploy it. Source: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.173.0
- Local development: there is no local signer. From wrangler 4.174.0, `remote: true` is supported on both bindings: requests (or `getToken()`) go to a remote dev session of the deployed Worker, so the Worker must already be deployed. Source: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.174.0
- The subject used in `remote: true` development is `worker:<script tag>:dev`, never the deployed Worker's `worker:<script tag>`. Use a role, service account or federation rule that trusts the dev subject, separate from production. Source: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.174.0
- Docs vs release notes: the official local development page (and the bindings-per-mode footnote) still says wrangler 4.173.1 rejects `remote: true` for both bindings; that describes 4.173.1, and 4.174.0 added support. Source: https://developers.cloudflare.com/workers/local-development/
- From wrangler 4.174.0, `wrangler deploy` prints the federated issuer, the Worker's subject, and the trust setup values for each `federated_credentials` binding. Source: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.174.0
- Source: https://developers.cloudflare.com/workers/wrangler/configuration/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [bindings-misc.md](./bindings-misc.md)
- [secrets.md](./secrets.md)
- [bindings-per-env.md](../local-development/bindings-per-env.md)
