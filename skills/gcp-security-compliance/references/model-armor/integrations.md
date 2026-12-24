---
source: https://docs.cloud.google.com/model-armor/integrations
---

# Overview

Model Armor integrates with Google Cloud services to secure AI and LLM interactions, reporting policy violations and optionally blocking actions. This page lists supported services, setup (enable the API, endpoint override), quota and enforcement.

## Signature / Usage

### Enable the API

Required permission `serviceusage.services.enable` (Owner `roles/owner`, or Service Usage Admin `roles/serviceusage.serviceUsageAdmin`).

```bash
gcloud services enable modelarmor.googleapis.com
```

### Set the API endpoint override (gcloud)

Only required when you use the gcloud CLI. Replace `LOCATION` with the region or multi-region where you want to use Model Armor.

```bash
gcloud config set api_endpoint_overrides/modelarmor "https://modelarmor.LOCATION.rep.googleapis.com/"
```

## Options / Props

### Integration options

| Integration option | Configure detections | Supported modalities | Inspect only | Inspect and block | Coverage |
|---|---|---|---|---|---|
| Agent Gateway | Only using templates | Text | Yes | Yes | All models and all clouds |
| Apigee | Only using templates | Text | Yes | Yes | All models and all clouds (includes other public clouds like AWS and Azure) |
| Gemini Enterprise | Only using templates | Text, documents, images | Yes | Yes | All models and all clouds (includes AWS and Azure) |
| Google and Google Cloud MCP servers | Only using floor settings | Text | Yes | Yes | Google and Google Cloud MCP servers |
| Service Extensions | Only using templates | Text | Yes | Yes | OpenAI format models, agents, and MCP servers on all clouds (includes AWS and Azure) |
| Gemini platform (Gemini Enterprise Agent Platform) | Both floor settings and templates | Text | Yes | Yes | Gemini models (non-streaming) |

### Quota

| Item | Value |
|---|---|
| `API requests per minute` (default) | 1,200 QPM per project; every call to the Model Armor API that sanitizes content counts |
| `Number of requests to ExternalProcessor per minute` (default) | 3,000 QPM per project (600 before December 17, 2026); metric `modelarmor.googleapis.com/ExternalProcessorQuotaTokens`. Also consumed by integrations that route traffic through the `ExternalProcessor` interface, such as Agent Gateway and Service Extensions |
| Raise a quota above its default | Contact Cloud Customer Care |
| Lower a quota | Google Cloud console |
| Value range you can apply | The quotas page: "You can apply a value between 0 to 1,200 QPM per project." |
| Quota exceeded | HTTP `429 RESOURCE_EXHAUSTED` |

## Notes

- Integration options: OpenAI format models include several popular models (Anthropic Claude, Mistral AI, Grok) that support OpenAI specifications, typically deployed with inference engines such as vLLM.
- Modalities: the direct REST API supports text, documents and images. Among integrations only Gemini Enterprise supports documents and images, including images inside uploaded documents; all others scan text only.
- Gemini Enterprise integration does not support de-identification or masking; if content triggers any Sensitive Data Protection infoType detector, Gemini Enterprise blocks the response.
- Agent Gateway: inline inspection on supported protocols, ingress and egress, without application code changes. Agent-to-Agent (A2A) v1 payloads (JSON-RPC and HTTP+JSON/REST bindings): ingress (Client-to-Agent) sanitizes `SendMessage` and `SendStreamingMessage` (since December 9, 2026); egress (Agent-to-Anywhere) sanitizes Send Message, Agent Card and Get Extended Agent Card operations. `SendStreamingMessage` on egress, `GetTask`, `ListTasks`, `CancelTask`, `SubscribeToTask`, CRUD methods on `TaskPushNotificationConfig` and A2A error payloads pass without sanitization, as do egress payloads that use the gRPC binding or a version earlier than v1. Apigee: configure Model Armor policies in API proxies. Service Extensions: configure on application load balancers and GKE inference gateways. Google and Google Cloud MCP servers: sanitize MCP tool calls and responses using floor settings. Gemini Enterprise Agent Platform: screens `generateContent` of Gemini API in Vertex AI; documents and images are not supported and Cloud Logging must be enabled to see results.
- Integrations with Gemini Enterprise, Agent Runtime and Apigee sanitize the initial prompt, the final response and intermediate steps (grounding data, web search tool responses); a violating request is blocked and logged with a `SANITIZE_USER_PROMPT` operation type.
- REST API integration: Model Armor acts only as a detector; your application decides to block or allow from the response.
- Cross-project quota: if the template is in a different project from the calling service or gateway, keep enough `Number of requests to ExternalProcessor per minute` quota in the calling project and enough `API requests per minute` quota in the template project.
- Gemini Enterprise centrally manages the `API requests per minute` quota for its direct Model Armor requests and supported Agent Gateway egress traffic. Its egress traffic through Agent Gateway (MCP servers, A2A agents, external LLMs) still counts against the `ExternalProcessor` quota of the project that hosts the gateway.
- Estimating quota: peak requests per minute, number of Model Armor calls per interaction (for example prompt plus response), concurrent users, plus a 20-30% buffer. Example: 500 users per minute with two calls each needs at least 1,000 QPM; request 1,200-1,300 QPM. Model Armor quota is separate from quotas of integrating services; use client-side retries with exponential backoff.
- Violations of a floor setting block the prompt or response and send a finding to Security Command Center (see the Security Command Center findings pages of this skill).
- Console steps are omitted; see the source page.
- Source inconsistency: the quotas page states the range "0 to 1,200 QPM per project" without naming a quota, directly below a table that gives 3,000 QPM for `ExternalProcessor`. For a value above a default quota, contact Cloud Customer Care.
- On 2026-12-24 the Markdown twin of the source still showed 600 QPM for the `ExternalProcessor` quota; the rendered page, the quotas page and the release notes show 3,000 QPM.
- Source: https://docs.cloud.google.com/model-armor/integrations (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/model-armor/quotas (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/model-armor/model-armor-agent-gateway-integration (supported and unsupported payloads; retrieved 2026-12-24)

## Related

- [overview.md](./overview.md)
- [model-armor-vertex-integration.md](./model-armor-vertex-integration.md)
- [configure-logging.md](./configure-logging.md)
- [best-practices.md](./best-practices.md)
