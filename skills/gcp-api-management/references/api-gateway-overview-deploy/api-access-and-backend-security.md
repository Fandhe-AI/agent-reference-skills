---
source: https://docs.cloud.google.com/api-gateway/docs/api-access-overview
---

# API Gateway access control and securing backend services

API Gateway uses IAM at the project level and at the service consumer level to control who can use and manage APIs. Separately, the gateway's service account must be allowed to call each backend. This page merges the twins "API Gateway API access overview" and "Securing backend services".

## Signature / Usage

Neither source twin has code. The block below is the example from the gcloud 593.0.0 help for reading the IAM policy of an API.

```bash
gcloud api-gateway apis get-iam-policy my-api
```

## Options / Props

### Roles that control access to services and resources

| IAM role name | Role title | Description |
|---|---|---|
| `roles/servicemanagement.serviceConsumer` | **Service Consumer** | Permissions for a Google Account, Google group or service account to view and enable the API in their own project |
| `roles/apigateway.viewer` | **API Gateway Viewer** | Read-only access to an API gateway and related resources: get and list APIs, API configs, gateways and locations |
| `roles/apigateway.admin` | **API Gateway Admin** | Full access: get, create, update and delete APIs, API configs, gateways and locations |

### Permissions

| Role | Permissions |
|---|---|
| API Gateway Viewer | `apigateway.apiconfigs.get`, `apigateway.apiconfigs.getIamPolicy`, `apigateway.apiconfigs.list`, `apigateway.apis.get`, `apigateway.apis.getIamPolicy`, `apigateway.apis.list`, `apigateway.gateways.get`, `apigateway.gateways.getIamPolicy`, `apigateway.gateways.list`, `apigateway.locations.get`, `apigateway.locations.list`, `apigateway.operations.get`, `apigateway.operations.list`, `resourcemanager.projects.get`, `resourcemanager.projects.list` |
| API Gateway Admin | All Viewer permissions, plus `apigateway.apiconfigs.create`, `apigateway.apiconfigs.delete`, `apigateway.apiconfigs.setIamPolicy`, `apigateway.apiconfigs.update`, `apigateway.apis.create`, `apigateway.apis.delete`, `apigateway.apis.setIamPolicy`, `apigateway.apis.update`, `apigateway.gateways.create`, `apigateway.gateways.delete`, `apigateway.gateways.setIamPolicy`, `apigateway.gateways.update`, `apigateway.operations.cancel`, `apigateway.operations.delete` |

### Gateway service account requirements per backend

| Backend | Requirement |
|---|---|
| Cloud Run | `roles/run.invoker` or a role containing `run.routes.invoke` (service-level or project-level IAM) |
| Cloud Run functions | `roles/cloudfunctions.invoker` or a role containing `cloudfunctions.functions.invoke` |
| App Engine | Enable IAP for the project; grant the `IAP-secured Web App User` role, plus a role containing `appengine.applications.update`, `clientauthconfig.clients.create`, `clientauthconfig.clients.getWithSecret` |
| Other Google Cloud APIs (for example `aiplatform.googleapis.com`, `bigquery.googleapis.com`) | Require an access token and reject the ID token API Gateway sends to other backends; see the streaming-mode note below |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/api-access-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/api-gateway/docs/securing-backend-services (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/apis/get-iam-policy (gcloud 593.0.0 help)
- Roles can be granted in the Console permissions panel, with the API or with the Google Cloud CLI. Although other roles can be granted at the service level, the source recommends the roles above. Viewing pages in the Console requires the **API Gateway Viewer** role or higher at the project level. Custom roles are supported.
- `roles/apigateway.admin` gives full control of APIs, API configs and gateways; grant it narrowly.
- Cloud Run fully managed services are deployed privately by default. If a gateway's request to Cloud Run or Cloud Run functions is rejected, check that its service account has the invoker role and permission.
- HTTP functions require authentication by default; background functions can only be invoked by the event source they are subscribed to.
- Streaming mode and Google Cloud APIs: a gateway with `effectiveStreamingMode` of `EFFECTIVE_STREAMING_MODE_ENABLED` authenticates with an access token for the gateway's service account to each backend whose host ends in `.googleapis.com` or `.vertexai.goog`. The token has only the `https://www.googleapis.com/auth/cloud-platform` scope, so methods that need a different OAuth scope cannot be called. Other backends on that gateway still receive an ID token; a backend with `disable_auth` (OpenAPI 2.0) or `disableAuth` (OpenAPI 3.x) receives no token; `jwt_audience` / `jwtAudience` have no effect on these backends. Grant the service account the role the target API requires, such as `roles/aiplatform.user` for `aiplatform.googleapis.com`. A streaming gateway that does not yet send access tokens starts doing so at the next gateway update rollout; update it to a new API config to switch immediately.
- A gateway with `effectiveStreamingMode` of `EFFECTIVE_STREAMING_MODE_DISABLED` does not support calling Google Cloud APIs, and calls can fail with a `401` response code.
- IAM in general is covered by `gcp-foundation`; IAP and Cloud Armor by `gcp-security`; Cloud Run by `gcp-run`; `gcp-agent-platform` holds Agent Platform. The machine-generated IAM pages for `apigateway` are in this skill.

## Related

- [configure-dev-env.md](./configure-dev-env.md)
- [deployment-model.md](./deployment-model.md)
