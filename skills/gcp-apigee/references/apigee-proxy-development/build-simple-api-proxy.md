---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/build-simple-api-proxy
---

# Building an API Proxy

An API proxy is a facade for a backend service: you give Apigee the backend network address and the details of the API to expose, and the proxy decouples your backend implementation from the API that developers consume. This page describes the proxy types the Create Proxy wizard offers, the proxy details, gRPC proxies, OpenAPI-generated proxies, revisions, bundles and no-target proxies. It applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### OpenAPI Specification fragment (mock target service)

The Create Proxy wizard can generate a reverse or no-target proxy from an OpenAPI Specification (JSON or YAML).

```text
openapi: 3.0.0
info:
  description: OpenAPI Specification for the Apigee mock target service endpoint.
  version: 1.0.0
  title: Mock Target API
paths:
  /:
    get:
      summary: View personalized greeting
      operationId: View a personalized greeting
      description: View a personalized greeting for the specified or guest user.
      parameters:
        - name: user
          in: query
          description: Your user name.
          required: false
          schema:
            type: string
      responses:
        "200":
          description: Success
  /help:
    get:
      summary: Get help
      operationId: Get help
      description: View help information about available resources in HTML format.
      responses:
        "200":
          description: Success
...
```

### gRPC proxy routing with the gcloud CLI (new load balancer)

Environment variables used by the commands below.

```bash
PROJECT_ID=YOUR_PROJECT_ID
MIG_NAME=YOUR_MIG_NAME
VPC_NAME=default
VPC_SUBNET=default
REGION=REGION_NAME
APIGEE_ENDPOINT=ENDPOINT
CERTIFICATE_NAME=CERTIFICATE_NAME
DOMAIN_HOSTNAME=DOMAIN_HOSTNAME
```

The backend service below uses the health check `hc-apigee-envoy-443` and the managed instance group `${MIG_NAME}` with the named port `https`. This page does not reproduce the source's commands for the instance template, the managed instance group and its named port, so create them first as the source describes. The source creates the health check with:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute health-checks create https hc-apigee-envoy-443 \
--project "${PROJECT_ID}" --port 443 --global \
--request-path /healthz/ingress
```

Create the HTTP/2 backend service (gRPC traffic) and attach the MIG.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services create YOUR_BACKEND_2 \
--project "${PROJECT_ID}" \
--protocol HTTP2 \
--health-checks hc-apigee-envoy-443 \
--port-name https \
--timeout 302s \
--connection-draining-timeout 300s \
--global
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud compute backend-services add-backend YOUR_BACKEND_2 \
--project "${PROJECT_ID}" --instance-group "${MIG_NAME}" \
--instance-group-region "${REGION}" \
--balancing-mode UTILIZATION --max-utilization 0.8 --global
```

## Options / Props

### Create Proxy wizard types

| Category | Type | Description |
|---|---|---|
| General template | Reverse proxy (most common) | Routes inbound requests to existing HTTP backend services (JSON or XML API). |
| General template | No target | An API proxy with no API backend; you do not specify an existing API in the proxy details. |
| General template | Upload proxy bundle | An existing API proxy bundle (for example one of the sample API proxies on GitHub). |
| General template | Proxy with Server-Sent Events (SSE) | Includes an `EventFlow` for streaming server-sent events. |
| LLM template | LLM | Fronts an LLM from a supported provider (Google, Anthropic, OpenAI); the wizard configures routing, authentication and model selection. |
| AI template | Prompt Token Limit | Similar to a spike arrest; controls the rate of token usage from user prompts. |
| AI template | LLM Token Quota | Manage and limit token consumption for LLM API calls. |
| AI template | Proxy with Model Armor | Sanitizes user prompts and model responses. |
| AI template | Proxy with Semantic Cache | Caches responses to similar requests to optimize response time and LLM calls. |
| OpenAPI spec template | Reverse proxy (most common) | Generates the proxy from a valid OpenAPI specification. |
| OpenAPI spec template | No target | An API proxy with no API backend, generated from an OpenAPI specification. |

### Proxy details (reverse proxy)

| Field | Description |
|---|---|
| Name | Alphanumeric characters, dash (-), or underscore (_). |
| Base path | URI fragment after the `http://[host]` or `https://[host]` address. Defaults to the Name converted to lower case. Full URL: `https://[host]/BASE_PATH/CONDITIONAL_FLOW_PATH`. Must be unique: two proxies with the same base path cannot be deployed. One or more `/*/` wildcards are allowed (for example `/team/*/members`); `/**/` is not supported. |
| Description | (Optional) Description of the API. |
| Target (Existing API) | URL of the backend service that this API proxy invokes. |

### gRPC API proxies (passthrough support only)

| Characteristic | Detail |
|---|---|
| Requests | Unary gRPC requests; payload is opaque to Apigee |
| Policies | Cannot use policies that affect the payload |
| API products | Can be used in API products not associated with GraphQL or REST proxies |
| Apigee hybrid | Not supported |
| Flow variables | `request.grpc.rpc.name`, `request.grpc.service.name` |
| Analytics dimensions | `x_apigee_grpc_rpc_name`, `x_apigee_grpc_service_name`, `x_apigee_grpc_status` |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Archive deployments: in environments enabled for archive deployments, you cannot build API proxies using the Apigee UI, API, or gcloud; use Apigee in VS Code instead (Developing API proxies with Apigee in VS Code).
- Importing a proxy bundle: you are responsible for configuring security and adding policies; the UI does not prompt for them.
- A deployed proxy whose base path is edited to match another proxy's base path is automatically undeployed on save until the base path is made unique.
- gRPC: define a gRPC target server first (see Creating TargetServers in the Apigee docs), then specify it when creating the proxy; configure your load balancer for gRPC. The source says the gcloud examples are not a comprehensive guide and might not suit all use cases. Load balancer, MIG and gRPC routing resources are billed: try them in a disposable project first. Load balancing details belong to `gcp-load-balancing` and `gcp-compute`.
- Security and CORS: add policies to the proxy (API keys, OAuth2); add the CORS policy to the request PreFlow of the ProxyEndpoint. Quotas are not available if Pass-through authorization is selected.
- A new revision is created in the Develop tab with Save > Save as New Revision. A proxy can be exported as an XML bundle (Download API proxies).
- No target proxies: useful for Apigee-managed data (KVM, cache), mock APIs, OAuthV2 token issuance and testing policy behavior.
- The OpenAPI fragment ends with `...` in the source (the fragment is truncated).
- Omitted from the source: Console steps, and these `gcloud compute` blocks: instance template, managed instance group, autoscaling, named port, managed SSL certificate (create and describe), first (HTTP/1) backend service and its add-backend, URL map validate and import, target HTTPS proxy, address and forwarding rule, firewall rule, and the existing-load-balancer variants. The source's URL map YAML (both copies) lost its indentation in the Markdown twin and is not valid YAML, so it was left out and not reconstructed.
- Source inconsistencies left as written in the source: the target HTTPS proxy command references the URL map `apigee-envoy-proxy-map` while the URL map import creates `apigee-http1-http2`; the existing-load-balancer variants use `-project` with a single dash. Flags checked against the gcloud 593.0.0 help for `gcloud compute backend-services create` and `gcloud compute backend-services add-backend` (`--project` is a gcloud-wide flag; see `gcp-compute`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/build-simple-api-proxy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [what-are-flows.md](./what-are-flows.md)
- [understanding-routes.md](./understanding-routes.md)
- [connecting-proxies-other-proxies.md](./connecting-proxies-other-proxies.md)
