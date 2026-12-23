---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/google-cloud/
---

# Google Cloud federated credentials

Connect a Worker to Google Cloud or Google Workspace APIs without creating service account JSON keys. Cloudflare exchanges a short-lived OIDC token at Google Security Token Service (STS) and attaches `Authorization: Bearer <token>` outside your Worker.

## Signature / Usage

Prerequisites: `<ACCOUNT_ID>`, the deployed `<WORKER_ID>`, the project ID and numeric project number, and the required APIs:

```sh
gcloud projects describe <PROJECT_ID> --format='value(projectNumber)'
gcloud services enable iam.googleapis.com sts.googleapis.com iamcredentials.googleapis.com --project=<PROJECT_ID>
```

### 1. Configure Workload Identity Federation (direct access)

```sh
gcloud iam workload-identity-pools create "workers" \
  --project="<PROJECT_ID>" \
  --location="global" \
  --display-name="Cloudflare Workers"
```

Add the Cloudflare federated OIDC provider, keeping the default allowed audience:

```sh
gcloud iam workload-identity-pools providers create-oidc "cloudflare" \
  --project="<PROJECT_ID>" \
  --location="global" \
  --workload-identity-pool="workers" \
  --display-name="Cloudflare Workers Federated" \
  --issuer-uri="https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated" \
  --attribute-mapping="google.subject=assertion.sub" \
  --attribute-condition="assertion.sub == 'worker:<WORKER_ID>' && assertion.execution == 'deployed'"
```

Keep the `/federated` issuer URI so only `federated_credentials` bindings can exchange tokens against this pool. If several Workers share one provider, keep `--attribute-condition="assertion.execution == 'deployed'"` on the provider and grant per-Worker access through IAM bindings.

Grant IAM roles to the Worker's federated principal. For the BigQuery example below:

```sh
gcloud projects add-iam-policy-binding "<PROJECT_ID>" \
  --member="principal://iam.googleapis.com/projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/workers/subject/worker:<WORKER_ID>" \
  --role="roles/bigquery.jobUser"

bq add-iam-policy-binding \
  --member="principal://iam.googleapis.com/projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/workers/subject/worker:<WORKER_ID>" \
  --role="roles/bigquery.dataViewer" \
  "<PROJECT_ID>:orders.events"
```

### 2. Configure the binding

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "analytics-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "federated_credentials": [
    {
      "binding": "ANALYTICS_GCP",
      "provider": "gcp",
      "workload_identity_provider": "projects/123456789012/locations/global/workloadIdentityPools/workers/providers/cloudflare"
    }
  ]
}
```

### 3. Call Google Cloud APIs

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const response = await env.ANALYTICS_GCP.fetch(
			"https://bigquery.googleapis.com/bigquery/v2/projects/my-project/queries",
			{
				method: "POST",
				headers: { "Content-Type": "application/json" },
				body: JSON.stringify({
					query: "SELECT COUNT(*) AS total FROM `my-project.orders.events`",
					useLegacySql: false,
				}),
			},
		);

		return new Response(response.body, {
			status: response.status,
			headers: { "Content-Type": "application/json" },
		});
	},
} satisfies ExportedHandler<Env>;
```

### Service account impersonation

Direct access caches STS tokens for about three minutes. Add `service_account` (`serviceAccount`) for high-traffic Workers (one-hour tokens cached for 55 minutes) or APIs that require a service account principal. Grant `roles/iam.workloadIdentityUser` on the service account to the federated principal, and ensure the service account has the IAM roles required for its API calls:

```sh
gcloud iam service-accounts add-iam-policy-binding "<SERVICE_ACCOUNT_EMAIL>" \
  --project="<PROJECT_ID>" \
  --role="roles/iam.workloadIdentityUser" \
  --member="principal://iam.googleapis.com/projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/workers/subject/worker:<WORKER_ID>"
```

```jsonc
{
  "federated_credentials": [
    {
      "binding": "ANALYTICS_GCP",
      "provider": "gcp",
      "workload_identity_provider": "projects/123456789012/locations/global/workloadIdentityPools/workers/providers/cloudflare",
      "service_account": "analytics@my-project.iam.gserviceaccount.com",
      "scopes": [
        "https://www.googleapis.com/auth/bigquery"
      ]
    }
  ]
}
```

### Google Workspace (keyless domain-wide delegation)

Set `service_account`, `subject`, and explicit `scopes`. Cloudflare calls IAM Credentials `signJwt` and exchanges the signed assertion for a one-hour token (cached for 55 minutes). Grant `roles/iam.serviceAccountTokenCreator`:

```sh
gcloud iam service-accounts add-iam-policy-binding "<SERVICE_ACCOUNT_EMAIL>" \
  --project="<PROJECT_ID>" \
  --role="roles/iam.serviceAccountTokenCreator" \
  --member="principal://iam.googleapis.com/projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/workers/subject/worker:<WORKER_ID>"
```

Get the service account's OAuth 2 client ID and authorize it with the exact scopes under Workspace Admin Console domain-wide delegation:

```sh
gcloud iam service-accounts describe "<SERVICE_ACCOUNT_EMAIL>" \
  --project="<PROJECT_ID>" \
  --format='value(oauth2ClientId)'
```

```jsonc
{
  "federated_credentials": [
    {
      "binding": "WORKSPACE_ADMIN",
      "provider": "gcp",
      "workload_identity_provider": "projects/123456789012/locations/global/workloadIdentityPools/workers/providers/cloudflare",
      "service_account": "directory-bot@my-project.iam.gserviceaccount.com",
      "subject": "admin@example.com",
      "scopes": [
        "https://www.googleapis.com/auth/admin.directory.user.readonly"
      ]
    }
  ]
}
```

### Call a private Cloud Run service

A private Cloud Run service accepts only an ID token whose audience is the service URL. Set `target_url`, and the binding sends the service account's ID token for that service to that origin only. `target_url` cannot be combined with `scopes` or `subject`. Grant `roles/iam.workloadIdentityUser` as for impersonation, then allow invocation:

```sh
gcloud iam service-accounts add-iam-policy-binding "<SERVICE_ACCOUNT_EMAIL>" \
  --project="<PROJECT_ID>" \
  --role="roles/iam.workloadIdentityUser" \
  --member="principal://iam.googleapis.com/projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/workers/subject/worker:<WORKER_ID>"
```

```sh
gcloud run services add-iam-policy-binding "<SERVICE>" \
  --project="<PROJECT_ID>" \
  --region="<REGION>" \
  --role="roles/run.invoker" \
  --member="serviceAccount:<SERVICE_ACCOUNT_EMAIL>"
```

```jsonc
{
  "federated_credentials": [
    {
      "binding": "ORDERS_API",
      "provider": "gcp",
      "workload_identity_provider": "projects/123456789012/locations/global/workloadIdentityPools/workers/providers/cloudflare",
      "service_account": "orders-caller@my-project.iam.gserviceaccount.com",
      "target_url": "https://orders-123456789012.us-central1.run.app"
    }
  ]
}
```

```ts
const response = await env.ORDERS_API.fetch(
	"https://orders-123456789012.us-central1.run.app/orders/42",
);
```

- Use a service URL printed by `gcloud run services describe`, with no path, port, query, fragment, or trailing slash. The binding sends only to the form you configure.
- Not supported: tag URLs, custom domains, and custom audiences. Use an `oidc_tokens` binding in a [custom provider gateway](./custom-provider-gateways.md).
- The binding sends the ID token in `X-Serverless-Authorization` and drops any such header set by your code; `Authorization`, other headers, and query parameters reach the service unchanged.
- The token audience is that one service URL. Do not add this URL as a custom audience on another service.
- Without `roles/run.invoker`, Cloud Run responds `403`, returned as a `Response`. ID tokens last one hour and are cached for 55 minutes; on `401` the binding gets a new token for the next request, at most once a minute.

## Options / Props

| Wrangler key | `cloudflare.config.ts` | Required | Description |
| --- | --- | --- | --- |
| `binding` | Property key under `worker.env` | Yes | Name of the binding on `env`. |
| `provider` | `provider` | Yes | Must be `"gcp"`. |
| `workload_identity_provider` | `workloadIdentityProvider` | Yes | `projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/<POOL_ID>/providers/<PROVIDER_ID>`. Pool and provider IDs are 4 to 32 characters of `[a-z0-9-]` and cannot start with `gcp-`. |
| `service_account` | `serviceAccount` | Optional (required with `subject` or `target_url`) | Service account email for impersonation or delegation. |
| `scopes` | `scopes` | Optional (required with `subject`) | 1 to 20 OAuth scopes under `https://www.googleapis.com/auth/`. For access tokens, defaults to `cloud-platform`. Omit with `target_url`. |
| `subject` | `subject` | No | Google Workspace user email for keyless domain-wide delegation. |
| `target_url` | `targetUrl` | No | HTTPS origin of a private Cloud Run service, not a tag URL. Requires `service_account`; cannot be combined with `scopes` or `subject`. |
| `audience` | `audience` | No | Overrides the JWT `aud` claim. Defaults to `https://iam.googleapis.com/<workload_identity_provider>`. |

### Host rules and caching

- Allowed hosts: HTTPS URLs matching `*.googleapis.com`, excluding hosts containing `sts`, `iamcredentials`, or `oauth2` labels (including regional prefixes). With `target_url`, only that Cloud Run service's host.
- Tokens refresh when one third of their lifetime remains, capped at five minutes (about 3 minutes 20 seconds for direct access; 55 minutes for impersonation, delegation, and Cloud Run).
- Before sending to a Google API, the binding strips caller-supplied `Authorization`, `X-Goog-Api-Key`, `X-Goog-Iam-Authority-Selector`, `X-Goog-Iam-Authorization-Token`, and credential query parameters (`access_token`, `key`, `oauth_token`, `signature`, `googleaccessid`, `x-goog-*`). Custom ports and userinfo are rejected. With `target_url`, only `X-Serverless-Authorization` is stripped.
- For hosts outside `*.googleapis.com` or signed URLs via `iamcredentials.googleapis.com`, use an `oidc_tokens` binding in a gateway with a **separate** pool provider and service account trusting the base account issuer. Keep any provider used by `federated_credentials` trusting only `/federated`.

### Error codes

| Error code | Cause and resolution |
| --- | --- |
| `gcp_identity_provider_invalid` | The configured `workload_identity_provider` does not exist or is disabled. |
| `gcp_exchange_denied` | Google STS rejected the exchange. Check the message for the `iss`, `aud`, and `sub` claims to match in the provider and attribute condition. |
| `gcp_impersonation_denied` | IAM Credentials rejected `generateAccessToken`, `generateIdToken`, or `signJwt`. Grant `roles/iam.workloadIdentityUser` or `roles/iam.serviceAccountTokenCreator` to the principal shown, and allow a few minutes for propagation. |
| `gcp_delegation_denied` | Google OAuth2 rejected the JWT-bearer grant. Confirm `subject` is an active user and the client ID is authorized for the `scopes`. |
| `gcp_unavailable` | STS, IAM Credentials, or OAuth2 returned `5xx` or `429`, returned no token, or timed out after five seconds, or the target API timed out after 60 minutes. A `5xx` or `429` from the target API is returned as a `Response`. |
| `gcp_host_not_allowed` | Not HTTPS, includes a port or userinfo, non-`googleapis.com` host, or a blocked credential service. With `target_url`, any other host. |

## Notes

- Public beta.
- The Workload Identity Pool can also be created in the console (IAM & Admin > Workload Identity Federation). In the Workspace Admin Console, delegation is under Security > Access and data control > API controls > Domain-wide delegation.
- Cloud Run and BigQuery themselves are covered by the gcp-run and gcp-bigquery skills.
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/google-cloud/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [overview.md](./overview.md)
- [oidc-identity.md](./oidc-identity.md)
- [custom-provider-gateways.md](./custom-provider-gateways.md)
