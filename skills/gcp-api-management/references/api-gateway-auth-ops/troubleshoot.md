---
source: https://docs.cloud.google.com/api-gateway/docs/troubleshoot
---

# Troubleshooting API Gateway

General troubleshooting for API Gateway: `gcloud api-gateway` command failures, service account errors, deciding whether an error response comes from the gateway or your backend, HTTP 401 / 403 / 500 errors, quota-enforced methods that return 500, TLS errors on the connection to a backend (503 / 504 / 401), cold-start latency and missing logs.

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

### API request to a backend fails with a TLS error (HTTP 503, 504, or 401)

API Gateway offers TLS 1.3 to backends, and can also offer the hybrid post-quantum key exchange group `X25519MLKEM768`. A backend that doesn't support them automatically uses TLS 1.2 or the classical group `P-256`, and needs no change. Google-hosted backends, such as Cloud Run and Cloud Run functions, already support both.

In rare cases, a backend or a device in front of it, such as a firewall or load balancer, doesn't handle the TLS 1.3 or post-quantum handshake correctly (for example, the post-quantum key share makes the TLS `ClientHello` message larger than one TCP packet, which some older devices don't handle). `jsonPayload.responseDetails` in the [request log](./platform-logging.md) then shows:

| Failure | HTTP status | `jsonPayload.responseDetails` contains |
|---|---|---|
| Backend handshake | `503` | `upstream_reset_before_response_started`, often with `SSLV3_ALERT_HANDSHAKE_FAILURE`, `TLSV1_ALERT_PROTOCOL_VERSION`, `Connection_reset_by_peer`, or `connection_timeout` |
| Backend handshake | `504` | `response_timeout` |
| JSON Web Key Set (JWKS) server of a JWT provider (requests with a JWT) | `401` | `Jwks_remote_fetch_is_failed` |

To confirm the cause, run the following commands with OpenSSL 3.5 or later, from a host that reaches the backend through the same firewall or load balancer. For a failing JWKS server, use the hostname and port of the JWKS URI.

TLS 1.3 with post-quantum key exchange:

```bash
openssl s_client -connect BACKEND_HOST:BACKEND_PORT \
 -servername BACKEND_HOST -groups X25519MLKEM768:P-256 </dev/null
```

TLS 1.3 with classical key exchange:

```bash
openssl s_client -connect BACKEND_HOST:BACKEND_PORT \
 -servername BACKEND_HOST -groups P-256 </dev/null
```

TLS 1.2:

```bash
openssl s_client -connect BACKEND_HOST:BACKEND_PORT \
 -servername BACKEND_HOST -tls1_2 </dev/null
```

`BACKEND_HOST` is the hostname of your backend address and `BACKEND_PORT` its port (default `443`). If the first command prints `Call to SSL_CONF_cmd(-groups, ...) failed`, your OpenSSL version is earlier than 3.5; this error doesn't mean that your backend failed. A command succeeds if it prints `New, TLSv1.3` or `New, TLSv1.2`. It fails if it prints an error or an alert, or if it doesn't finish within 10 seconds.

| Result | Meaning |
|---|---|
| Only the first command fails | The backend or a device in front of it doesn't handle post-quantum key exchange. |
| The first two commands fail and the third succeeds | The backend or a device in front of it rejects TLS 1.3. |
| All three commands fail | The cause isn't TLS 1.3 or post-quantum key exchange. Check the hostname, port, and certificate of the backend. |

To resolve the issue, update the TLS library of the backend, or the firmware or rules of the device, then run the first command again. If only the first command fails and you need more time to update the backend, contact [Cloud Customer Care](https://cloud.google.com/support-hub) with your project ID, the gateway ID and region, the backend hostname, the output of the commands, and the date when you plan to fix the backend. Customer Care can turn off post-quantum key exchange for the gateways in your project for a limited time; the change applies to the whole project and takes several hours. Customer Care can't turn off TLS 1.3.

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
| HTTP `503` / `504`, or `401` for JWT requests, caused by TLS | The backend, a device in front of it, or the JWKS server doesn't handle the TLS 1.3 or post-quantum handshake (see the section above). |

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

- Post-quantum key exchange is rolling out: new gateways offer it first, followed by existing gateways in phases. Backends that don't support it continue to use a classical key exchange, and no configuration is required.
- To diagnose and fix errors with an AI agent, the source points to the API Gateway troubleshooting agent skill (see [agent-skills-overview.md](../api-gateway-overview-deploy/agent-skills-overview.md)).
- Quota behavior: quota metrics and limits are defined in an API config but applied to the entire API; each new API config's metrics and limits replace those of previous API configs, and only the most recently created API config's values are enforced. Metrics consumed by each method are defined in the API config the gateway serves, so a gateway running an older API config can ask Service Control to allocate quota against a metric that no longer exists. Changing only the value of a limit does not cause errors, but the new value is enforced on every gateway of that API, including gateways deployed with an earlier API config. Example: `config-v1` declares `quota-metric-v1` (deployed to `gateway-1`), `config-v2` declares `quota-metric-v2` (deployed to `gateway-2`); then `gateway-1`'s quota-enforced methods fail.
- Restoring: update every gateway of the API to the most recently created API config (Update a gateway), or create a new API config that declares every metric used by the API configs still deployed and keep existing gateways on their current API configs. Keep metric names consistent across the API configs of an API; to change a quota, change the value of the limit rather than the name of the metric.
- The query filters on the status code as well as `jsonPayload.responseDetails` because API Gateway uses the same `responseDetails` value for every quota rejection. Inspect `jsonPayload.apiConfig` and `jsonPayload.apiMethod` of matching entries to identify the API config and method.
- Compare step: run the describe command for the API config at the top of the list, and then for each other API config still deployed to a gateway; every metric that an older API config charges its methods against must also be defined in the most recently created API config. The `tr` command is required because the `contents` field is base64url encoded, which `base64 --decode` can't read directly. For a gRPC API, the quota configuration is in the service config: replace `openapiDocuments[0].document.contents` with `managedServiceConfigs[0].contents`.
- Source inconsistency: the source says `gcloud api-gateway api-configs list` "doesn't support the `--sort-by` flag" and doesn't return API configs in a predictable order, so sort with `--format`. The gcloud 593.0.0 help for that command lists `--sort-by=[FIELD,...]` among its flags. The source's command (sorting through `--format`) is kept.
- Permissive: the source suggests granting the `Editor` role to the service account when the API and backend are in the same project, or the role necessary to access the backend; use the narrower role where possible.
- The last `gcloud services enable` block is a plain indented block in the source and is shown as `bash` here. The source's log queries are tagged `ebnf`; they are shown as `text`.
- The source also shows the Console steps for enabling services.
- Distance line: `gcloud services enable`, service accounts and IAM roles in general are covered by `gcp-foundation`; Logs Explorer queries by `gcp-observability`; Cloud Run functions backends by `gcp-run`.
- Source: https://docs.cloud.google.com/api-gateway/docs/troubleshoot (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/api-gateway/docs/release-notes (December 14, 2026: post-quantum key exchange for connections to backends; retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [platform-logging.md](./platform-logging.md)
- [monitoring.md](./monitoring.md)
- [authenticate-service-account.md](./authenticate-service-account.md)
