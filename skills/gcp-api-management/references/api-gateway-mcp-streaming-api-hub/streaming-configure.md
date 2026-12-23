---
source: https://docs.cloud.google.com/api-gateway/docs/streaming-configure
---

# Configure streaming for LLM responses and other traffic (API Gateway)

API Gateway streaming lets a gateway serve long-running connections and transmit data in chunks for request and response streaming, for example an LLM that sends its answer one token at a time. This feature is in Preview (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). Streaming is chosen at gateway creation with `--enable-streaming` and cannot be changed later. Both OpenAPI 3.x and OpenAPI 2.0 examples are shown.

## Signature / Usage

### Set the backend protocol (OpenAPI 3.x)

Set `protocol` in the named backend under `x-google-api-management.backends` and reference the backend with `x-google-backend` at root or operation level.

```yaml
x-google-api-management:
  backends:
    gemma:
      address: https://my-gemma-service.run.app
      protocol: h2 # Use 'http/1.1' for WebSockets
x-google-backend: gemma
```

### Set the backend protocol (OpenAPI 2.0)

```yaml
x-google-backend:
  address: https://my-gemma-service.run.app
  protocol: h2 # Use 'http/1.1' for WebSockets
```

### Set the stream deadline (OpenAPI 3.x)

```yaml
x-google-api-management:
  backends:
    gemma:
      address: https://my-gemma-service.run.app
      protocol: h2
      deadline: 3600.0
x-google-backend: gemma
```

### Set the stream deadline (OpenAPI 2.0)

```yaml
x-google-backend:
  address: https://my-gemma-service.run.app
  protocol: h2
  deadline: 3600.0
```

### Create a streaming gateway

```bash
gcloud api-gateway gateways create GATEWAY_ID \
    --api=API_ID \
    --api-config=CONFIG_ID \
    --location=GCP_REGION \
    --enable-streaming
```

With the REST API, specify streaming in the request body (the `projects/...` value is the source's own abbreviation):

```text
{
  "apiConfig": "projects/...",
  "streamingMode": "STREAMING_MODE_ENABLED"
}
```

### Verify streaming is enabled

```bash
gcloud api-gateway gateways describe GATEWAY_ID \
    --location=GCP_REGION
```

If streaming is enabled the output includes:

```text
effectiveStreamingMode: EFFECTIVE_STREAMING_MODE_ENABLED
```

### Example: stream responses from a Gemma model on Cloud Run (vLLM)

Prerequisites: complete the development-environment setup including the service account used to create API configs, and deploy Gemma 4 with the vLLM container as in the Cloud Run guide (note service name, URL, region and model name such as `google/gemma-4-E4B-it`). Grant the gateway's service account the Cloud Run Invoker role on the service:

```bash
gcloud run services add-iam-policy-binding SERVICE_NAME \
    --region=REGION \
    --member=serviceAccount:SERVICE_ACCOUNT_EMAIL \
    --role=roles/run.invoker
```

Save as `gemma-api.yaml`, replacing `https://my-gemma-service.run.app` with the service URL:

```yaml
openapi: 3.0.3
info:
  title: Gemma API
  version: 1.0.0
x-google-api-management:
  backends:
    gemma:
      address: https://my-gemma-service.run.app
      protocol: h2
      deadline: 570.0
x-google-backend: gemma
components:
  securitySchemes:
    google_id_token:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: ""
          scopes: {}
      x-google-auth:
        issuer: https://accounts.google.com
        jwksUri: https://www.googleapis.com/oauth2/v3/certs
        audiences:
          - gemma-api
security:
  - google_id_token: []
paths:
  /v1/chat/completions:
    post:
      operationId: createChatCompletion
      responses:
        '200':
          description: A chat completion, streamed as SSE when the request sets "stream" to true.
```

```bash
gcloud api-gateway api-configs create CONFIG_ID \
    --api=API_ID \
    --openapi-spec=gemma-api.yaml \
    --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

Create the streaming gateway with the `gateways create ... --enable-streaming` command above, then get its hostname:

```bash
gcloud api-gateway gateways describe GATEWAY_ID \
    --location=GCP_REGION \
    --format="value(defaultHostname)"
```

A user account cannot choose the audience of its ID token, so mint it for a service account you impersonate; grant yourself the Service Account Token Creator role on it:

```bash
gcloud iam service-accounts add-iam-policy-binding CALLER_SERVICE_ACCOUNT_EMAIL \
    --member=user:USER_EMAIL \
    --role=roles/iam.serviceAccountTokenCreator
```

Send a streaming chat completion (`-N` turns off `curl` output buffering):

```bash
curl -N https://DEFAULT_HOSTNAME/v1/chat/completions \
    -H "Authorization: Bearer $(gcloud auth print-identity-token \
        --impersonate-service-account=CALLER_SERVICE_ACCOUNT_EMAIL \
        --audiences=gemma-api)" \
    -H "Content-Type: application/json" \
    -d '{
      "model": "MODEL_NAME",
      "messages": [{"role": "user", "content": "Why is the sky blue?"}],
      "stream": true
    }'
```

## Options / Props

### Supported streaming methods

| Method | Notes |
|---|---|
| Incremental response delivery | HTTP/2 DATA frames or HTTP/1.1 chunked transfer encoding, depending on client negotiation |
| Server-Sent Events (SSE) | Unidirectional, server to client |
| WebSockets | Full-duplex over one TCP connection |
| gRPC bidirectional streaming | Full-duplex streaming using gRPC |

### Backend protocol per streaming type

| Type | Backend protocol |
|---|---|
| gRPC | HTTP/2 (`h2`) |
| WebSockets | `http/1.1` (requires the `Connection: Upgrade` handshake) |
| SSE and incremental response delivery | `http/1.1` or `h2`; `h2` recommended |

### Timeouts

| Method | Idle timeout (max gap between messages) | Request timeout (max total duration) |
|---|---|---|
| Non-streaming | N/A (idle timeout applies only to streams) | Default 15 seconds; `deadline` changes it, up to 3,600 seconds for streaming-enabled gateways |
| Streaming over HTTP (SSE, chunked transfer) | N/A (effectively infinite; only the request timeout ends the stream) | Default 15 seconds; `deadline` changes it, up to 3,600 seconds for streaming-enabled gateways |
| Streaming over gRPC or WebSockets | Default 300 seconds; `deadline` changes it, up to 3,600 seconds. On WebSockets a `deadline` below 300 seconds is ignored and a 300-second minimum applies | Always 3,600 seconds for streaming-enabled gateways, not configurable |

### Gateway streaming fields

| Field | Attributes | Values |
|---|---|---|
| `streamingMode` | String (IMMUTABLE, OPTIONAL) | `STREAMING_MODE_UNSPECIFIED` (default: the service selects the mode), `STREAMING_MODE_ENABLED` |
| `effectiveStreamingMode` | String (OUTPUT_ONLY) | `EFFECTIVE_STREAMING_MODE_DISABLED`, `EFFECTIVE_STREAMING_MODE_ENABLED` |

### Default hostname patterns

| Gateway kind | Pattern | Example |
|---|---|---|
| Non-streaming | `{gateway_id}-{base36_project_number}.{shard_hash}.gateway.dev` | `test-gateway-4jcaz8x.uc.gateway.dev` |
| Streaming | `{gateway_id}-{project_number}.{region}.gateway.dev` | `test-gateway-9876654321.us-central1.gateway.dev` |
| Streaming (legacy) | `{service}-{tenant_project_number}.{region}.run.app` | `test-gateway-834512064953.us-central1.run.app` |

## Notes

- Preview. The streaming mode is fixed at creation. There is no flag to disable streaming: if `--enable-streaming` is omitted, the mode is resolved from the API config and the platform default, and an API config with a Model Router always produces a streaming gateway (Model Router gateways enable streaming automatically). Read the output-only `effectiveStreamingMode` to see the mode. The `--enable-streaming` flag exists on `gcloud api-gateway gateways create` in the GA, beta and alpha tracks of gcloud 593.0.0.
- Caution from the source: outside gRPC streaming and WebSockets the default `deadline` is only 15 seconds, and a stream is cut once the request timeout elapses even while still sending data, so set `deadline` on every streaming endpoint. The backend enforces its own timeout, which `deadline` does not change (a Cloud Run service on its 300-second default closes a stream after five minutes; the Gemma guide uses `--timeout 600`; use `--timeout 3600` to use a 3,600-second `deadline`). The example `deadline` of 570 seconds is 30 seconds shorter than the guide's `--timeout 600`. A top-level `x-google-backend` defaults to `pathTranslation: APPEND_PATH_TO_ADDRESS`.
- Security in the Gemma example: the `security` requirement rejects requests without a Google-signed ID token with audience `gemma-api`. The source's Caution: an ID token identifies the caller but does not limit which Google identity that is, so any identity that can mint a token for that audience can send requests and you pay for the GPU instances their requests start; add an API key or quotas to limit it. Hugging Face rate limiting (`HTTP Error 429`) is avoided by setting `HF_TOKEN`. Cloud Run without minimum instances can take several minutes to start, which counts toward `deadline` (kept-running instances are billed).
- Streaming gateways can call Google Cloud APIs such as `aiplatform.googleapis.com` and authenticate with an access token instead of an ID token.
- Pricing: during the Public Preview of streaming, network egress on streaming-enabled gateways is not charged, but Service Control billing still applies at the API level.
- Limitations during Public Preview: an existing gateway cannot be updated to enable or disable streaming (a streaming gateway gets a different hostname shape, so update clients or DNS; the first label `{gateway_id}-{project_number}` must fit the 63-character DNS label limit, which the 49-character gateway ID limit guarantees for project numbers of up to 13 digits); Terraform cannot enable streaming (planned); gateways with `EFFECTIVE_STREAMING_MODE_ENABLED` are not compatible with HTTP(S) Load Balancing for API Gateway or Serverless NEGs, so custom domains are not supported; a truncated SSE or other streamed HTTP response can reach the client as a complete response (gRPC streams are not affected), so have the backend send a final end-of-stream event; `--enable-streaming` does not make an MCP endpoint stream (MCP responses stay one `application/json` body).
- The cleanup commands (`gateways delete`, `api-configs delete`, `apis delete`, `gcloud run services delete`) are omitted here; try this example in a disposable project and delete the resources afterwards, since the GPU-backed Cloud Run service is billed.
- Early stream closure: on a gateway with an `effectiveStreamingMode` of `EFFECTIVE_STREAMING_MODE_ENABLED`, a long-lived stream can occasionally end before it completes or reaches its timeout because of transient connection failures on the client, gateway, or backend side. Design your clients to handle streams that end unexpectedly and reconnect. For SSE and other streamed HTTP responses, an early end can look like a complete response (see the truncated-response limitation above).
- Recreating a gateway within 34 days (from the `gcloud api-gateway gateways create` reference; the API Gateway guide for this page doesn't mention it): a gateway created without `--enable-streaming` that reuses the ID, project, and location of a non-streaming gateway deleted in the last 34 days is created as a non-streaming gateway and keeps the hostname it had before. This does not apply when the API config configures a Model Router. Otherwise, within that 34-day window, a backend deadline over 600 seconds requires `--enable-streaming` or the create fails. With the flag, the gateway is created as a streaming gateway, which gets a different hostname. This override is one-way: later recreates without the flag follow the default mode and may not get the earlier hostname back.
- Distance: Cloud Run is covered by `gcp-run`; IAM and service accounts by `gcp-foundation`; VPC / load balancing by `gcp-load-balancing`.
- Source: https://docs.cloud.google.com/api-gateway/docs/streaming-configure (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/gateways/create (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [model-routing-configure.md](./model-routing-configure.md)
- [mcp-overview.md](./mcp-overview.md)
