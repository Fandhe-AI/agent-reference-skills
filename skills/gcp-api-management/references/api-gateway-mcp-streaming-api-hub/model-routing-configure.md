---
source: https://docs.cloud.google.com/api-gateway/docs/model-routing-configure
---

# Configure model routing (API Gateway)

How to configure, deploy and test model routing in API Gateway with an OpenAPI 3.x specification (Public Preview; OpenAPI 2.0 is not supported). Routers are defined under `x-google-api-management.ai.models.routing.routers` and attached to `POST` operations with `x-google-model-router`.

## Signature / Usage

### OpenAPI 3.0.3 specification with two routers

Long backend address URLs use YAML double-quoted multi-line string continuation (a trailing backslash).

```yaml
openapi: 3.0.3

info:
  title: OpenAPI 3.x spec using Model Routing
  description: Using Model Routing in an OAS 3.x spec
  version: 1.0.0

x-google-api-management:
  backends:
    gemini-35-flashlite:
      address: "https://aiplatform.googleapis.com/v1/projects/\
        YOUR_PROJECT_ID/locations/global/publishers/google/\
        models/gemini-3.5-flash-lite:generateContent"
      deadline: 60.0
      pathTranslation: CONSTANT_ADDRESS

    anthropic-claude-opus-47:
      address: "https://aiplatform.googleapis.com/v1/projects/\
        YOUR_PROJECT_ID/locations/global/publishers/anthropic/\
        models/claude-opus-4-7:rawPredict"
      deadline: 60.0
      pathTranslation: CONSTANT_ADDRESS

    openai-gpt-oss-120b:
      address: "https://aiplatform.googleapis.com/v1/projects/\
        YOUR_PROJECT_ID/locations/global/endpoints/openapi/\
        chat/completions"
      deadline: 60.0
      pathTranslation: CONSTANT_ADDRESS

  ai:
    models:
      routing:
        routers:
          # Router 1: route between Gemini (default) and Claude.
          gemini-claude-router:
            defaultModel:
              backend: gemini-35-flashlite
              targetModel: google/gemini-3.5-flash-lite
            rules:
              - model: "claude-opus-4-7"
                backend: anthropic-claude-opus-47
                targetModel: anthropic/claude-opus-4-7

          # Router 2: route between OpenAI GPT (default) and Gemini.
          openai-gemini-router:
            defaultModel:
              backend: openai-gpt-oss-120b
              targetModel: openai/gpt-oss-120b-maas
            rules:
              - model: "gemini-3.5-flash-lite"
                backend: gemini-35-flashlite
                targetModel: google/gemini-3.5-flash-lite

servers:
  - url: "https://my-gateway-url.com"

paths:
  /v1/chat/gemini-claude:
    post:
      summary: "Endpoint:defaults to Gemini & Claude as an option."
      operationId: "chatGeminiClaude"
      x-google-model-router: gemini-claude-router
      responses:
        '200':
          description: "OK"

  /v1/chat/openai-gemini:
    post:
      summary: "Endpoint:defaults to OpenAI & Gemini as an option."
      operationId: "chatOpenAIGemini"
      x-google-model-router: openai-gemini-router
      responses:
        '200':
          description: "OK"
```

### Get the gateway URL and test routing

Wait for the gateway to reach the `ACTIVE` state, then retrieve its hostname:

```bash
gcloud api-gateway gateways describe GATEWAY_ID \
  --location=GATEWAY_LOCATION \
  --project=PROJECT_ID \
  --format='value(defaultHostname)'
```

Explicit rule routing: `"model": "claude-opus-4-7"` matches the rule in `gemini-claude-router` and goes to the `anthropic-claude-opus-47` backend. An unmatched model name (for example `unrecognized-model`) goes to the router's `defaultModel` backend, `gemini-35-flashlite`.

```bash
curl https://GATEWAY_URL/v1/chat/gemini-claude \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "model": "claude-opus-4-7",
    "messages": [
      {
        "role": "system",
        "content": "You are a helpful assistant."
      },
      {
        "role": "user",
        "content": "Explain the concept of recursion in one sentence."
      }
    ]
  }'
```

### Find requests in Cloud Logging

```text
(resource.type="apigateway.googleapis.com/Gateway" OR resource.type="api")
logName="projects/YOUR_PROJECT_ID/logs/apigateway.googleapis.com%2Frequests"
```

## Options / Props

### Endpoints for the example models

Paths vary by provider: Google Gemini uses `:generateContent`, Anthropic Claude uses `:rawPredict`, OpenAI uses `/endpoints/openapi/chat/completions`. Replace `YOUR_PROJECT_ID` with your project ID.

| Model | Endpoint URL |
|---|---|
| `google/gemini-3.5-flash-lite` | `https://aiplatform.googleapis.com/v1/projects/YOUR_PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash-lite:generateContent` |
| `anthropic/claude-opus-4-7` | `https://aiplatform.googleapis.com/v1/projects/YOUR_PROJECT_ID/locations/global/publishers/anthropic/models/claude-opus-4-7:rawPredict` |
| `openai/gpt-oss-120b-maas` | `https://aiplatform.googleapis.com/v1/projects/YOUR_PROJECT_ID/locations/global/endpoints/openapi/chat/completions` |

### Configuration properties

| Property | Meaning |
|---|---|
| `backends` | Under `x-google-api-management`; each backend name is a symbolic model name with a destination `address` (existing Google OpenAPI extension) |
| `ai.models.routing.routers` | Map of named routers; the key is the router name |
| `defaultModel` | Required fallback used when no rule matches; same structure as a rule without `model`. For OpenAI-compatible routes, `targetModel` is forwarded as the outgoing `model` in the body sent to Agent Platform |
| `rules` | Optional array mapping a client-payload model string to a backend and target model |
| `model` (rules only) | String matched against the payload `model`. For OpenAI-compatible routes (`/openapi/chat/completions`) it is forwarded as the outgoing `model`, so it must itself be a valid publisher model identifier (for example `openai/gpt-oss-120b-maas`); an alias such as `gpt-oss` gives `400 Malformed publisher model` from Agent Platform |
| `backend` | Symbolic backend name from `x-google-api-management.backends` |
| `targetModel` | `<provider>/<model-id>`; provider must be exactly `google`, `openai` or `anthropic`; model ID must be a valid Model Garden publisher model identifier; echoed back in the response `model` field. Examples: `google/gemini-3.5-flash-lite`, `google/gemini-2.5-pro`, `openai/gpt-oss-120b-maas`, `anthropic/claude-opus-4-7` |
| `x-google-model-router` | Operation-level attribute naming the router for that path |

### Validation rules at deployment

| Area | Rule |
|---|---|
| Structure | `x-google-api-management`, `backends`, `ai.models.routing.routers`, routers and `rules` must be well-formed (map / list / string); type mismatches give an `expected map/list/string` error; a valid `backends` block is required |
| Location | `x-google-model-router` only at operation level (rejected at path or root level); `ai.models.routing.routers` must exist when any operation references it |
| Conflicts | Not both `x-google-model-router` and `x-google-backend` on one operation; no mix of model routing and standard routing operations |
| HTTP method | `POST` only |
| Backends | Each backend needs a non-empty `address`, a valid `http` or `https` URL (use `https`), and `pathTranslation: CONSTANT_ADDRESS` (`APPEND_PATH_TO_ADDRESS` is rejected) |
| Host and scheme | Only Google API endpoints (hostnames ending in `.googleapis.com` or `.vertexai.goog`), all `https`; a router cannot mix Google API endpoints with other endpoints; one OAuth 2.0 access token authenticates all backends of a router; backends may be on different hosts and in different projects |
| References | The router named by an operation, and each `backend` in `defaultModel` and `rules`, must exist |
| Router contents | `defaultModel` with a valid `backend` and non-empty `targetModel`; each rule has non-empty `model` (`default` is reserved) and `targetModel`; `model` values are unique within a router |
| Target model | Invalid `<provider>/<model>` format or unsupported provider fails with `InvalidArgument: unsupported publisher` |
| Not supported | VPC Service Controls and Private Service Connect (PSC) endpoint configurations; backend `address` must be a public regional or global MaaS endpoint |

### IAM prerequisites

| Role | Who and where |
|---|---|
| `roles/apigateway.admin` (API Gateway Admin) | Principal creating API configs and gateways |
| `roles/aiplatform.user` (Agent Platform User) | Gateway service account (default Compute Engine service account or the user-managed one set on the API config), in each project that hosts a target model |

### Troubleshooting `responseDetails` values

| Value | Meaning | Typical fix |
|---|---|---|
| `model_router_application_error` | Request could not be routed: missing rule, `model` matching no rule without a `defaultModel`, or malformed payload | Customer side: match `rule.model` or define `defaultModel`; send valid OpenAI-compatible JSON with `model` |
| `model_router_timeout` | Exceeded the per-request timeout | Check request complexity and timeouts; contact Google Cloud Support if it persists |
| `model_router_upstream_error` | Upstream target model returned an HTTP error | Check status code and payload from the Agent Platform endpoint |
| `model_router_unavailable` | Router unreachable due to transport or connectivity failure | Platform side: open a support case |

## Notes

- Public Preview. Model routing gateways cannot be updated to enable or disable model routing; create a new API config and gateway. They do not support VPC Service Controls or PSC endpoints.
- Caution from the source: configuration validation does not enforce a domain allowlist, so check that every backend `address` points only to trusted Agent Platform endpoints (for example `aiplatform.googleapis.com`).
- Hostnames: at the start of Public Preview model routing gateways used a `run.app` hostname. Starting September 3, 2026 new model routing gateways might use `https://GATEWAY_ID-PROJECT_NUMBER.REGION.gateway.dev`. The default hostname is immutable and assigned at creation.
- Test requests need a valid token (`$TOKEN`) from one of the methods in the source's authentication-method page. The source also shows two more `curl` tests: a fallback test with an unmatched model and `"stream": true`, and an alternative-router test (the latter is shown in the overview page of this category).
- Observability: request log entries include `httpRequest.requestUrl`, `httpRequest.status`, `httpRequest.latency`, `api`, `apiConfig`, `apiMethod`, `backendRequest.hostname` and `responseDetails`. Per-request attribution of the target model is not available during Public Preview. The metric `apigateway.googleapis.com/proxy/request_count` (BETA) is broken down by `response_code_class` (`2xx`, `3xx`, `4xx`, `5xx`) and `api_config`; per-router metrics are planned for a future release.
- Model Garden and models are covered by `gcp-agent-platform`; IAM in general by `gcp-foundation`; Cloud Logging / Monitoring by `gcp-observability`.
- Source: https://docs.cloud.google.com/api-gateway/docs/model-routing-configure (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [model-routing-overview.md](./model-routing-overview.md)
- [streaming-configure.md](./streaming-configure.md)
- [mcp-configure.md](./mcp-configure.md)
