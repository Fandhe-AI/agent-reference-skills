---
source: https://docs.cloud.google.com/load-balancing/docs/agent-gateway
---

# Application Load Balancer as an Agent Gateway (Preview)

A regional external or regional internal Application Load Balancer that you manage can be an Agent Gateway policy enforcement point for governed client access to AI agents and MCP servers, without modifying application or agent code. Preview, in `europe-west1` and `us-central1` only.

## Signature / Usage

Agent Gateway resource attached to regional forwarding rules. Snippet taken from https://docs.cloud.google.com/load-balancing/docs/set-up-ext-alb-agent-gateway:

```yaml
name: AGENT_GATEWAY_NAME
protocols:
  - MCP
selfManaged:
  resourceUris:
    - "projects/PROJECT_ID/regions/REGION/forwardingRules/FORWARDING_RULE_NAME"
registries:
  - "//agentregistry.googleapis.com/projects/PROJECT_ID/locations/REGION"
```

Snippet taken from https://docs.cloud.google.com/load-balancing/docs/set-up-ext-alb-agent-gateway:

```bash
gcloud beta network-services agent-gateways import AGENT_GATEWAY_NAME \
  --source="FILENAME.yaml" \
  --location=REGION \
  --project=PROJECT_ID
```

## Options / Props

### Supported configurations

| Load balancer | Agent runtime | Backend NEG | Target |
|---|---|---|---|
| Regional external or regional internal ALB | Cloud Run agents and MCP servers | Serverless NEG | Cloud Run service in the same project and region as the NEG |
| Regional external or regional internal ALB | Agent Runtime agents | Regional Private Service Connect NEG | `REGION-aiplatform.googleapis.com` in the load balancer's region |

### Resource requirements

| Item | Requirement |
|---|---|
| Same project and region | Proxy-only subnet, forwarding rule, URL map, Agent Gateway, regional Agent Registry instance, `ExtensionBinding`, project-level IAP settings and `iap.resources.ingressViaIAP` access policies |
| URL map | Dedicated to the forwarding rules of the gateway; no other target proxy or forwarding rule may use it |
| `ExtensionBinding` | Applies to the whole gateway (all routes and backends); per-route or per-backend bindings aren't supported |
| Components in other projects (agents, MCP servers, Model Armor templates) | Deploy in the same supported region |
| `selfManaged.resourceUris` | Start with `projects/` (no `//compute.googleapis.com/` prefix); `registries` paths need `//agentregistry.googleapis.com/` |

### Regional Private Service Connect NEG limitations

| Item | Behavior |
|---|---|
| `timeoutSec` | Not supported for regional backend services with a PSC NEG targeting Google APIs |
| Default route and per-try timeout | 3600 s for `REGION-aiplatform.googleapis.com`; 30 s for other Google API PSC backends |
| Overriding | Set both `timeout` and `retryPolicy.perTryTimeout` under `routeAction`; omitting one leaves that default |
| `routeRules` | Set `service` directly; `routeAction.weightedBackendServices` omits metadata IAP needs (HTTP `401`) and falls back to the 30 s cap |

### Model Armor inspection

| Inspected payload | Format |
|---|---|
| Gemini `generateContent` / `streamGenerateContent` | `contents[].parts[]` |
| OpenAI-compatible `chat/completions` | `messages[]` |
| MCP | JSON-RPC |

## Notes

- The whole feature is Preview ("Pre-GA Offerings Terms"). IAP (`iap.googleapis.com`) extension binding is Private Preview and requires allowlist access.
- Enable the Service Extensions API (`serviceextensions.googleapis.com`) in the forwarding rule project before attaching the gateway; otherwise every request fails with HTTP `500`.
- For governed outbound access from agents, the source points to Secure Web Proxy as an Agent Gateway.
- Agent Gateway concepts and governance are in the `gcp-agent-platform` skill; `gcloud` pages for `agent-gateways` and `extension-bindings` are in `gcp-networking`.
- Full set-up procedures (not copied): https://docs.cloud.google.com/load-balancing/docs/set-up-ext-alb-agent-gateway and https://docs.cloud.google.com/load-balancing/docs/set-up-int-alb-agent-gateway.
- A regional external ALB serves public internet clients. A regional internal ALB serves private VPC, hybrid and multi-cloud clients connected through a consumer Private Service Connect endpoint.
- Model Armor: schemas other than those in the Model Armor inspection table pass through uninspected, including custom JSON on Cloud Run and raw ADK `:query` / `:streamQuery` payloads on Agent Runtime.
- Model Armor: outbound inspection covers non-streaming LLM responses and MCP JSON-RPC SSE tool-call results and notifications. LLM SSE streams (`"stream": true`, `:streamGenerateContent`) pass through uninspected.
- With a Model Armor binding, `:streamQuery` responses are still buffered until complete.
- Source: https://docs.cloud.google.com/load-balancing/docs/agent-gateway (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/load-balancing/docs/set-up-ext-alb-agent-gateway (retrieved 2026-12-24)

## Related

- [application-load-balancer.md](./application-load-balancer.md)
- [proxy-only-subnets.md](./proxy-only-subnets.md)
- [auth-policy-overview.md](../lb-traffic-management/auth-policy-overview.md)
