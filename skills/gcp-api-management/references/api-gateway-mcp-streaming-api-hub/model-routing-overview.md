---
source: https://docs.cloud.google.com/api-gateway/docs/model-routing-overview
---

# Overview of model routing (API Gateway)

Model routing for API Gateway is a managed traffic management layer that accepts OpenAI-compatible prompt requests, transcodes them in-flight, and routes them to specific Gemini Enterprise Agent Platform models in Model Garden. It is a managed alternative to client-side proxies such as LiteLLM and moves routing logic to the network edge, so no unmanaged proxy servers have to be hosted, scaled or maintained. It is described as Public Preview; during Public Preview routing is based exclusively on the model tag or name in the JSON payload.

## Signature / Usage

### Request flow

1. Request interception: the gateway intercepts the incoming `POST` request (for example `POST /chat/completions`).
2. Payload inspection: the model router inspects the `model` attribute of the JSON payload (for example `{"model": "claude-opus-4-7", "messages": [...]}`).
3. Rule evaluation: the router matches the `model` string against the routing rules in the OpenAPI specification; if no rule matches, it selects the configured default model.
4. In-flight transcoding: the OpenAI-compatible request is transcoded into the destination Agent Platform prediction schema.
5. Backend dispatch: the transcoded request goes to the designated Model Garden endpoint and the model response is returned to the client.

### Example request

```bash
curl https://GATEWAY_URL/v1/chat/openai-gemini \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "model": "gemini-3.5-flash-lite",
    "messages": [
      {
        "role": "user",
        "content": "List the three largest cities in the world."
      }
    ]
  }'
```

## Options / Props

### Core user journeys

| Journey | Description |
|---|---|
| Model selection | An AI developer uses open models from Model as a Service (MaaS) in Agent Platform Model Garden (Gemini, Anthropic Claude, or OpenAI GPT family models) |
| Specification authoring | Create or update a model router configuration in an OpenAPI 3.x specification that references the deployed models |
| Gateway deployment | Deploy an API config and an API Gateway instance from the authored specification |
| Prompt routing | Clients send OpenAI-compatible prompt requests; the gateway routes and translates payloads based on the model name in the JSON payload |

### Personas

| Persona | Need |
|---|---|
| Platform Engineers | A managed replacement for client-side routing logic across enterprise AI deployments |
| AI Developers | A standardized endpoint that routes between foundation models (such as Gemini Pro, Gemini Flash, or Anthropic Claude) based on payload parameters |
| Governance Admins | Centralized access policies (authentication, quotas) and monitoring of AI traffic volume |

### Constraints and limitations

| Area | Constraint |
|---|---|
| Hosts | Only pre-deployed MaaS models hosted on Agent Platform Model Garden; one router can use different endpoints such as the global `aiplatform.googleapis.com` and regional `us-central1-aiplatform.googleapis.com` |
| Specification | OpenAPI 3.x with the API Gateway OpenAPI 3.x extensions; OpenAPI 2.0 (Swagger) is not supported |
| Gateway updates | An existing gateway deployed without model routing cannot be updated to enable it, and a model routing gateway cannot be updated to disable or remove it; create a new API config and gateway instead |
| Mixed configurations | A specification cannot mix model routing and non-model routing operations |
| VPC Service Controls | Model routing gateways do not support VPC Service Controls |
| Streaming and protocols | Response streaming (server-sent events) is supported; request-side streaming, gRPC, WebSockets and Gemini Live are not |
| Modalities | Public Preview assumes text-based OpenAI-compatible JSON payloads, routed only on the `model` tag or name |
| Required payload field | The request payload must include `model`; during Public Preview a missing `model` is incorrectly processed instead of being rejected |
| Maximum timeout | 3,600 seconds (1 hour), which applies to long-running streaming requests |
| Cold start | If the gateway instance scales to zero, the first request might see cold-start latency |
| Reserved URL paths | Paths starting with `/_ah/` and certain paths ending in `z` cannot be used (avoid path names that end in `z`) |
| URL decoding | The gateway decodes certain encoded characters in request URLs before processing (for example `%41` becomes `A`) |

## Notes

- Public Preview; the source says future versions are planned to support additional user journeys.
- Benefits named by the source: centralized management of AI traffic, reduced operational overhead and infrastructure cost, edge-optimized performance through direct integration with Agent Platform Model Garden endpoints, and a uniform OpenAI-compatible REST interface to diverse foundation models.
- Model routing and MCP cannot be combined in the same API config (see the MCP pages in this category).
- Snippet taken from https://docs.cloud.google.com/api-gateway/docs/model-routing-configure (the alternative router path test request).
- Distance: Model Garden and Agent Platform models are covered by `gcp-agent-platform`; Cloud Run based AI traffic and Apigee AI gateway are in `gcp-run` and `gcp-apigee`.
- Source: https://docs.cloud.google.com/api-gateway/docs/model-routing-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [model-routing-configure.md](./model-routing-configure.md)
- [streaming-configure.md](./streaming-configure.md)
- [mcp-overview.md](./mcp-overview.md)
