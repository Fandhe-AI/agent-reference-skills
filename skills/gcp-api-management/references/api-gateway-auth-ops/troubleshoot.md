---
source: https://docs.cloud.google.com/api-gateway/docs/troubleshoot
---

# Troubleshooting API Gateway

General troubleshooting for API Gateway: `gcloud api-gateway` command failures, service account errors, deciding whether an error response comes from the gateway or your backend, HTTP 401 / 403 / 500 errors, quota-enforced methods that return 500, cold-start latency and missing logs.

## Signature / Usage

### Service account does not exist when creating an API config

Error:

```text
ERROR: (gcloud.api-gateway.api-configs.create) FAILED_PRECONDITION:
Service Account "projects/-/serviceAccounts/service_account_email" does not exist
```

Rerun the command and specify the service account explicitly:

```bash
gcloud api-gateway api-configs create CONFIG_ID \
  --api=API_ID --openapi-spec=API_DEFINITION \
  --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

### Decide whether an error comes from the gateway or the backend

Log query in Logs Explorer (then inspect `jsonPayload.responseDetails`):

```text
resource.type="apigateway.googleapis.com/Gateway"
resource.labels.gateway_id="GATEWAY_ID"
resource.labels.location="GCP_REGION"
```

### HTTP 500 for a quota-enforced method

```text
HTTP/2 500
{"code":500,"message":"Failed to call Service Control Quota."}
```

Confirm the cause in your gateway logs:

```text
resource.type="apigateway.googleapis.com/Gateway"
resource.labels.gateway_id="GATEWAY_ID"
jsonPayload.responseDetails="service_control_quota_error"
httpRequest.status=500
```

Compare the deployed quota configurations. List gateways and the API config each serves:

```bash
gcloud api-gateway gateways list \
 --format="table(name.basename(),apiConfig)"
```

List the API configs of the affected API, most recently created first:

```bash
gcloud api-gateway api-configs list --api=API_ID \
 --format="table(name.basename(),createTime:sort=1:reverse)"
```

Display the API definition that an API config was created from:

```bash
gcloud api-gateway api-configs describe CONFIG_ID --api=API_ID \
 --view=FULL --format="value(openapiDocuments[0].document.contents)" \
 | tr '_-' '/+' | base64 --decode
```

### Enable the required services (missing logs)

```bash
gcloud services enable apigateway.googleapis.com
gcloud services enable servicemanagement.googleapis.com
gcloud services enable servicecontrol.googleapis.com
```

## Options / Props

### Symptoms and causes

| Symptom | Cause in the source |
|---|---|
| Cannot run `gcloud api-gateway ...` | Google Cloud CLI not updated or necessary Google services not enabled (see Configuring your development environment). |
| HTTP `403` | Service account used when creating the API config lacks permissions to access the backend service. If the API and backend are in the same project, ensure the service account has the `Editor` role or the role necessary to access the backend (for Cloud Run functions, the `Cloud Function Invoker` role). |
| HTTP `401` or `500` | Problem using the API config's service account to call the backend; the service account may have been deleted or disabled after deployment. 401 with `jsonPayload.responseDetails` set to `"via_upstream"` indicates that cause; `500` without a corresponding gateway log entry suggests the service account may no longer be active. |
| 401 when the backend is another Google Cloud API (such as `bigquery.googleapis.com`) | API Gateway authenticates to backends with an ID Token, while other Google Cloud APIs require an Access Token. |
| HTTP `500` `Failed to call Service Control Quota.` | The method has a quota configured but the quota metrics no longer exist for the API. On a gRPC gateway the failure is returned as the gRPC status code `Internal`. |
| High latency | Cold start: after 15 to 20 minutes without traffic, requests in the first 10 to 15 seconds of the cold start experience 3 to 5 seconds of latency. |
| No log data | Not all required Google services are enabled. |

### `jsonPayload.responseDetails` values

| Value | Meaning |
|---|---|
| `"via_upstream"` | The error response originates from your backend. |
| any other value | The error response originates from the Gateway. |
| `service_control_quota_error` | Quota rejection; with `httpRequest.status` 500 the quota configuration is invalid, with `429` the request legitimately exceeded its quota. |

### Required services

| Name | Service name |
|---|---|
| API Gateway API | `apigateway.googleapis.com` |
| Service Management API | `servicemanagement.googleapis.com` |
| Service Control API | `servicecontrol.googleapis.com` |

### Changes that break gateways still deployed with an earlier API config

| Change |
|---|
| Renaming or removing a metric. |
| Changing which metric a quota limit applies to. |
| Changing the metric named in the per-method quota costs (`x-google-quota` for OpenAPI documents, or `quota.metric_rules` for gRPC service configs). |

## Notes

- Quota behavior: quota metrics and limits are defined in an API config but applied to the entire API; each new API config's metrics and limits replace those of previous API configs, and only the most recently created API config's values are enforced. Metrics consumed by each method are defined in the API config the gateway serves, so a gateway running an older API config can ask Service Control to allocate quota against a metric that no longer exists. Changing only the value of a limit does not cause errors, but the new value is enforced on every gateway of that API, including gateways deployed with an earlier API config. Example: `config-v1` declares `quota-metric-v1` (deployed to `gateway-1`), `config-v2` declares `quota-metric-v2` (deployed to `gateway-2`); then `gateway-1`'s quota-enforced methods fail.
- Restoring: update every gateway of the API to the most recently created API config (Update a gateway), or create a new API config that declares every metric used by the API configs still deployed and keep existing gateways on their current API configs. Keep metric names consistent across the API configs of an API; to change a quota, change the value of the limit rather than the name of the metric.
- The query filters on the status code as well as `jsonPayload.responseDetails` because API Gateway uses the same `responseDetails` value for every quota rejection. Inspect `jsonPayload.apiConfig` and `jsonPayload.apiMethod` of matching entries to identify the API config and method.
- Compare step: run the describe command for the API config at the top of the list, and then for each other API config still deployed to a gateway; every metric that an older API config charges its methods against must also be defined in the most recently created API config. The `tr` command is required because the `contents` field is base64url encoded, which `base64 --decode` can't read directly. For a gRPC API, the quota configuration is in the service config: replace `openapiDocuments[0].document.contents` with `managedServiceConfigs[0].contents`.
- Source inconsistency: the source says `gcloud api-gateway api-configs list` "doesn't support the `--sort-by` flag" and doesn't return API configs in a predictable order, so sort with `--format`. The gcloud 593.0.0 help for that command lists `--sort-by=[FIELD,...]` among its flags. The source's command (sorting through `--format`) is kept.
- Permissive: the source suggests granting the `Editor` role to the service account when the API and backend are in the same project, or the role necessary to access the backend; use the narrower role where possible.
- The last `gcloud services enable` block is a plain indented block in the source and is shown as `bash` here. The source's log queries are tagged `ebnf`; they are shown as `text`.
- The source also shows the Console steps for enabling services.
- Distance line: `gcloud services enable`, service accounts and IAM roles in general are covered by `gcp-foundation`; Logs Explorer queries by `gcp-observability`; Cloud Run functions backends by `gcp-run`.
- Source: https://docs.cloud.google.com/api-gateway/docs/troubleshoot (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [platform-logging.md](./platform-logging.md)
- [monitoring.md](./monitoring.md)
- [authenticate-service-account.md](./authenticate-service-account.md)
