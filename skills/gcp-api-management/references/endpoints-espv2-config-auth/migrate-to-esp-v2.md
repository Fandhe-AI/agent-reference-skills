---
source: https://docs.cloud.google.com/endpoints/docs/openapi/migrate-to-esp-v2
---

# Migrate from ESP to ESPv2

ESPv2 is an Envoy-based proxy that enables Cloud Endpoints to provide API management features and replaces the NGINX-based Extensible Service Proxy (ESP). This page describes how to migrate an existing Endpoints API deployment from ESP to ESPv2: unsupported use cases, breaking changes, per-platform steps, flag changes, JWT locations, the `X-Endpoint-API-UserInfo` header and the error body format.

## Signature / Usage

### Non-serverless platforms: GKE, Compute Engine, Kubernetes

ESPv2 is a drop-in replacement for ESP. For most configurations you only update the docker image tag from `:1` to `:2`. Adjust startup flags if you configured ESP with more than one port via `--http_port`, `http2_port`, and/or `--ssl_port`, or with the `SSL`, `DNS`, `Client IP`, or another rarely-used flag.

GKE and Kubernetes: change the ESP image tag in the deployment `yaml` file.

Adapted (not in the official docs): `--http_port=8081` replaced by `--listener_port=8081`, because this same page lists `--http_port` as replaced by `--listener_port` in ESPv2.

```yaml
- name: esp
  image: gcr.io/endpoints-release/endpoints-runtime:2
  args: [
    "--listener_port=8081",
    "--backend=127.0.0.1:8080",
    "--service=SERVICE_NAME",
    "--rollout_strategy=managed",
  ]
```

Compute Engine: update the docker image tag from `:1` to `:2` in the `docker run` command.

Adapted (not in the official docs): the source prefixes the command with `sudo`; it is removed, so run it as a user that can use Docker (prefix `sudo` only if your environment requires it).

```bash
docker run \
    --detach \
    DOCKER_ARGUMENTS \
    gcr.io/endpoints-release/endpoints-runtime:2 \
    --service=SERVICE_NAME \
    --rollout_strategy=managed \
    --backend=YOUR_API_CONTAINER_NAME:8080
```

### Serverless platforms (Cloud Run, Cloud Functions, App Engine)

ESPv2 is deployed as a Cloud Run service to manage your application running on Cloud Run, Cloud Functions or App Engine. You must build your existing Endpoints service configuration into a new ESPv2 docker image, then deploy it to your ESPv2 Cloud Run service. Deployment steps for ESP and ESPv2 are identical except:

- The image tag changes from `:1` to `:2`.
- The `gcloud_build_image` script is downloaded from a different location and uses `gcr.io/endpoints-release/endpoints-runtime-serverless:2` as the base image.
- Startup flags use the environment variable `ESPv2_ARGS` (ESP: `ESP_ARGS`).

Adapted (not in the official docs): the source deploys the base image `gcr.io/endpoints-release/endpoints-runtime-serverless:2`; the image built by `gcloud_build_image` (with the service configuration built in) is deployed instead.

```bash
gcloud run deploy CLOUD_RUN_SERVICE_NAME \
--image="gcr.io/ESP_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-CLOUD_RUN_HOSTNAME-CONFIG_ID" \
--allow-unauthenticated \
--platform managed \
--project=ESP_PROJECT_ID
```

`gcloud_build_image -s CLOUD_RUN_HOSTNAME -c CONFIG_ID -p ESP_PROJECT_ID` uploads the image as `gcr.io/ESP_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-CLOUD_RUN_HOSTNAME-CONFIG_ID` (see the ESPv2 Cloud Run setup page, `set-up-cloud-run-espv2.md`).

### Default JWT locations

By default a JWT is passed in the `Authorization` header (prefixed by "Bearer "), the `X-Goog-Iap-Jwt-Assertion` header, or the `access_token` query parameter. These locations are supported by both ESP and ESPv2. Passing a JWT in the `Authorization` header with no prefix works with ESP but is not supported in ESPv2. To keep it after migrating, set `x-google-jwt-locations` in your OpenAPI file (HTTP backend users):

```yaml
x-google-jwt-locations:
- header: "Authorization"
```

or `Authentication.providers.jwt_locations` in your gRPC yaml file (gRPC backend users):

```yaml
jwt_locations:
- header: Authorization
```

### Handle JWTs in the backend service

With JWT authentication, both ESP and ESPv2 send the authentication result in the `X-Endpoint-API-UserInfo` header (a Base64Url-encoded JSON object) to the backend. Use it instead of the original `Authorization` header, which may be modified on serverless platforms. ESPv2: the header contains the original JWT payload, without any modification. ESP: the header contains the JWT payload plus `id`, `issuer`, `email` and `audiences` fields, with the original payload under `claims`.

```text
# ESPv1 X-Endpoint-API-UserInfo header value
{
  "id": "extracted from 'sub' field",
  "issuer": "extracted from 'iss' field",
  "email": "extracted from 'email' field",
  # The following "audiences" is extracted from 'aud' field.
  # The 'aud' field may have multiple audiences delimited by coma. e.g. "aud: aud1,aud2".
  # but the following "audiences" is always a JSON array.
  "audiences": ["aud1", "aud2"],
  "claims": {
     Original JWT payload
   }
}
```

### Error JSON response body format

When ESP or ESPv2 rejects an HTTP request, the response body contains a status code and an error message in JSON format. ESP:

```json
{
 "code": 5,
 "message": "Method does not exist.",
 "details": [
  {
   "@type": "type.googleapis.com/google.rpc.DebugInfo",
   "stackEntries": [],
   "detail": "service_control"
  }
 ]
}
```

ESPv2 (copied as the source writes it, including the trailing comma):

```text
{
 "code": 400,
 "message": "Method does not exist.",
}
```

## Options / Props

### Unsupported use cases and breaking changes

| Item | Detail |
|---|---|
| App Engine flexible environment | Not supported. Its built-in Endpoints support (`endpoints_api_service` in `app.yaml`) only supports ESP and can not be migrated. To use ESPv2, disable `endpoints_api_service` and deploy ESPv2 as a separate Cloud Run service. |
| Custom NGINX configuration | Not supported (ESPv2 is Envoy-based). ESP configurations using `-n` or `--nginx_config` may not migrate easily. |
| `X-Endpoint-API-UserInfo` format | Changed. Applications that use this header must be changed to the new format. |
| API key consumer headers | If an API key is required, ESP sends `X-Endpoint-API-Project-ID` (consumer project ID); ESPv2 uses `X-Endpoint-API-Consumer-Type` and `X-Endpoint-API-Consumer-Number`. |
| HTTP error response body | New format when ESPv2 rejects a request; client code that processes the error JSON must be updated. |
| Startup flags | New flags are available; some ESP flags are deprecated or replaced. |

### Replaced flags

| New flags (ESPv2) | Replaced flags (ESP) | Description |
|---|---|---|
| `--listener_port` | `--http_port`, `--http2_port`, `--ssl_port` | A single Envoy listener port supports http, http2 and ssl in ESPv2. |
| `--ssl_server_cert_path` | `--ssl_port` | Uses certs from `server.key` and `server.crt` files; server cert paths other than `/etc/nginx/ssl` can be specified. ESP's `--ssl_port` uses `/etc/nginx/ssl/nginx.key` and `/etc/nginx/ssl/nginx.crt`. |
| `--ssl_backend_client_cert_path` | `--tls_mutual_auth`, `--enable_grpc_backend_ssl`, `--grpc_backend_ssl_private_key_file`, `--grpc_backend_ssl_cert_chain_file` | Uses certs from `client.key` and `client.crt` files; paths other than `/etc/nginx/ssl` can be specified. ESP's `--tls_mutual_auth` uses `/etc/nginx/ssl/backend.key` and `/etc/nginx/ssl/backend.crt`. |
| `--ssl_backend_client_root_certs_file` | `--grpc_backend_ssl_root_certs_file` | Works for all backends in ESPv2; the ESP flag only works for gRPC backends. |
| `--ssl_minimum_protocol`, `--ssl_maximum_protocol` | `--ssl_protocols` | ESP requires listing all desired protocols; ESPv2 specifies a min and max protocol. |
| `--envoy_use_remote_address`, `--envoy_xff_num_trusted_hops` | `--xff_trusted_proxy_list`, `--client_ip_header`, `--client_ip_position` | Envoy requires `use_remote_address` and `xff_num_trusted_hops` to configure client ip extraction. |
| `--dns_resolver_addresses` | `--dns` | Same behavior, different default: ESP uses 8.8.8.8; ESPv2 uses the resolver configured in `/etc/resolv.conf`. |
| `--service_account_key` | `--non_gcp`, `--service_account_key` | In ESP, `--service_account_key` implicitly allows deployment to platforms other than GCP (prevents calling the Instance Metadata Server). In ESPv2 this is split into another flag: you may need to add `--non_gcp` when migrating, otherwise ESPv2 will fail to start on platforms other than GCP. |

### New flags

| New flag | Description |
|---|---|
| `--http_request_timeout_s` | Timeout for all http/https remote calls except backend calls and Google Service Control calls, in seconds. |
| `--service_control_check_timeout_ms` | Timeout for Service Control Check calls, in milliseconds. |
| `--service_control_report_timeout_ms` | Timeout for Service Control Report calls. |
| `--service_control_quota_timeout_ms` | Timeout for Service Control Quota calls. |
| `--service_control_check_retries` | Retry number for Service Control Check calls. |
| `--service_control_report_retries` | Retry number for Service Control Report calls. |
| `--service_control_quota_retries` | Retry number for Service Control Quota calls. |
| `--backend_dns_lookup_family` | Envoy specific config: DNS lookup family for all backends. |
| `--disable_tracing` | Overall flag to disable all traces. |
| `--tracing_project_id` | Sets the id of the project that owns the trace data. |
| `--tracing_incoming_context` | Specifies the incoming trace context. |
| `--tracing_outgoing_context` | Specifies the outgoing trace context. |

### Deprecated flags

| Deprecated flag | Description |
|---|---|
| `--enable_websocket` | Websocket is enabled by default in Envoy. |
| `--experimental_proxy_backend_host_header` | Not supported. |
| `--allow_invalid_headers` | Not supported (NGINX `ignore_invalid_headers`). Requests with invalid header names are rejected by ESPv2. Valid names are composed of English letters, digits, hyphens, and possibly underscores; `--underscores_in_headers` determines whether underscores are allowed. |
| `--client_max_body_size` | NGINX config, not supported. |
| `--client_body_buffer_size` | NGINX config, not supported. |
| `--large_client_header_buffers` | NGINX config, not supported. |
| `--keepalive_timeout` | NGINX config, not supported. |
| `--client_body_timeout` | NGINX config, not supported. |
| `--rewrite` | Not supported. |
| `--experimental_enable_multiple_api_configs` | Not supported. |
| `--enable_backend_routing` | Not needed. Backend routing is automatically enabled for serverless platforms. |
| `--rollout_fetch_throttle_window_in_s` | Not needed. |
| `--nginx_config` | Not supported. |

### Error body differences

| Field | ESP | ESPv2 |
|---|---|---|
| `code` | RPC status code | HTTP status code |
| `details` | Present | Not present |

## Notes

- If you specify custom JWT locations, Endpoints then ignores all default locations; the custom JWT location feature is supported by ESPv2 only.
- The source's "Replaced Flags" table has a four-column separator and one row with an extra cell; the extra sentence of the `--service_account_key` row is kept in the description cell here.
- Omitted: the source's block showing the same JWT payload / ESPv2 header / ESP header as three JSON-like objects (its quotes are rendered as `&quot` entities in the Markdown twin, so it was left out).
- Corrected from the official docs: GKE example, original fragment `"--http_port=8081",`.
- Source inconsistency: the source's heading says "Serverless platforms (Cloud Run, Cloud Functions, App Engine)"; its introduction says "serverless platforms (Cloud Run, Cloud Run functions, App Engine)". Cloud Functions is now named Cloud Run functions (covered by `gcp-run`).
- `--platform managed` is not listed in the gcloud 593.0.0 help for `gcloud run deploy`. The published `gcp-run` page for `gcloud run deploy` says "`--platform`, `--cluster` and `--cluster-location` are not listed in this help's SYNOPSIS, but gcloud 593.0.0 accepts them."
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/migrate-to-esp-v2 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `docker` commands are written without the source's `sudo` prefix; run them as a user that can use Docker.
- Corrected from the official docs: the Cloud Run example deploys `--image="gcr.io/endpoints-release/endpoints-runtime-serverless:2"`, the base image, while the same section says you must build your existing service configuration into a new ESPv2 image and deploy that image, and that `gcloud_build_image` "uses `gcr.io/endpoints-release/endpoints-runtime-serverless:2` as the base image". Deploying the base image would replace the configured image. The example uses the image name that the ESPv2 Cloud Run setup page gives for the script's output (https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-run-espv2, retrieved 2026-11-30).
- Source inconsistency: the ESPv2 Cloud Run setup page gives the built image as `gcr.io/ESPv2_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-ESPv2_CLOUD_RUN_HOSTNAME-CONFIG_ID`, while the source's startup options page writes `gcr.io/ESP_PROJECT_ID/endpoints-runtime-serverless:CLOUD_RUN_HOSTNAME-CONFIG_ID` without the version (this skill's CORS page borrows that example); this page and this skill's startup options and CORS pages follow the setup page, which describes the script output. Use the name of the image that `gcloud_build_image` uploaded.

## Related

- [specify-esp-v2-startup-options.md](./specify-esp-v2-startup-options.md)
- [service-account-authentication.md](./service-account-authentication.md)
- [authenticating-users-custom.md](./authenticating-users-custom.md)
