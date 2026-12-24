---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview
---

# Agent Gateway overview

Agent Gateway is the governance and security enforcement layer for Google Cloud agent governance: the software-defined network entry and exit point for agentic interactions across managed runtimes, container platforms, IaaS VMs and cross-cloud environments. Through the policies attached to it, it enforces least-privilege postures for human-to-agent, agent-to-MCP-tool and agent-to-agent interactions.

## Signature / Usage

### Governed access path in the gateway resource

The access path is set in `googleManaged.governedAccessPath` (`AGENT_TO_ANYWHERE` for egress, `CLIENT_TO_AGENT` for ingress). Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway:

```yaml
name: AGENT_GATEWAY_NAME
protocols:
  - MCP
googleManaged:
  governedAccessPath: AGENT_TO_ANYWHERE
registries:
  - AGENT_REGISTRY_PATH
```

## Options / Props

### Summary of deployment models

| Agent host environment | Supported deployment model | Proxy infrastructure | Documentation |
|---|---|---|---|
| [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#runtime-agw) | Agent Gateway on Google Cloud (Google-managed) | Not applicable (Google-managed); Client-to-Agent and Agent-to-Anywhere | [Overview](https://docs.cloud.google.com/gemini/platform/govern/gateways/agent-gateway-managed-overview) [Set up](https://docs.cloud.google.com/gemini/platform/govern/gateways/set-up-agent-gateway) [Route traffic](https://docs.cloud.google.com/gemini/platform/scale/runtime/agent-gateway-runtime-deploy) |
| [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#runtime-agw), client access only (Preview) | Agent Gateway on Google Cloud (Self-managed) | Client-to-Agent: regional Application Load Balancer in your VPC network | [Overview](https://docs.cloud.google.com/load-balancing/docs/agent-gateway) [Set up internet access](https://docs.cloud.google.com/load-balancing/docs/set-up-ext-alb-agent-gateway) [Set up private VPC access](https://docs.cloud.google.com/load-balancing/docs/set-up-int-alb-agent-gateway) |
| [Gemini Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#ge-agw) | Agent Gateway on Google Cloud (Google-managed) | Not applicable (Google-managed); Agent-to-Anywhere only | [Overview](https://docs.cloud.google.com/gemini/platform/govern/gateways/agent-gateway-managed-overview) [Set up](https://docs.cloud.google.com/gemini/platform/govern/gateways/set-up-agent-gateway) [Route traffic](https://docs.cloud.google.com/gemini/platform/govern/gateways/agent-gateway-ge-deploy) |
| [GKE](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#gke-agw) | Agent Gateway on Google Cloud (Self-managed) | Client-to-Agent: GKE Gateway API Agent-to-Anywhere for cross-cluster and external connectivity: Secure Web Proxy Agent-to-Anywhere for pod-to-pod connectivity: Ambient networking | [Overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview) [Set up ingress governance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress) [Set up egress governance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress) |
| [Cloud Run](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#cloud-run-agw) | Agent Gateway on Google Cloud (Self-managed) | Client-to-Agent (Preview): Application Load Balancer Agent-to-Anywhere (Limited Preview): Secure Web Proxy | [Overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/cloud-run-overview) [Set up](https://docs.cloud.google.com/run/docs/securing/agent-gateway-cloud-run) |
| [Cross-cloud environments](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#cross-cloud-agw) (non-Google Cloud) | Agent Gateway for cross-cloud | Self-managed Envoy proxy in your environment | [Overview](https://docs.cloud.google.com/gemini/platform/govern/gateways/cross-cloud/overview) [Set up](https://docs.cloud.google.com/gemini/platform/govern/gateways/cross-cloud/setup) |

## Notes

- Governed access paths:
  - Client-to-Agent (ingress): Secures communications between clients (web apps, developer CLIs, external systems) and hosted agents or MCP tools. Access control and content inspection are separate. Access control: on Cloud Run, "authorization of inbound client requests through IAP and IAM Unified Access Policies"; on a regional Application Load Balancer, "The gateway verifies client identity with IAP and IAM"; for Google-managed gateways and GKE the source lists IAP access policies or identity-based access control (below) but doesn't say how inbound callers are authenticated. Gemini Enterprise has no Client-to-Agent path: the set-up page supports "only Agent-to-Anywhere (egress) mode" for it ([set-up-agent-gateway.md](./set-up-agent-gateway.md)). Content controls differ: Model Armor screens requests and responses with templates on Client-to-Agent and on Agent-to-Anywhere traffic (on Client-to-Agent of Google-managed gateways only `reasoningEngines.streamQuery` of ADK agents; load balancer gateways differ, see below; https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor, retrieved 2026-11-26); semantic governance works only on Agent-to-Anywhere gateways ("Semantic governance policies aren't supported on Client-to-Agent gateways") and checks the tool calls that the model proposes in its responses, not the inbound request ([semantic-governance-overview.md](./semantic-governance-overview.md)). On Client-to-Agent of a Google-managed gateway nothing is inspected unless a `CONTENT_AUTHZ` authorization policy is attached, and a policy blocks only in enforcement mode, not audit (dry-run) mode ([set-up-agent-gateway.md](./set-up-agent-gateway.md)).
  - Agent-to-Anywhere (egress): Governs outbound requests from agents to external tools, remote MCP servers, SaaS APIs or downstream agents. Enforces workload-bound identity, destination registry compliance, IAM access policies and payload sanitization (as far as the attached policies do, in enforcement mode).
- Deployment model details:
  - Agent Runtime and Gemini Enterprise (Gemini Enterprise: Agent-to-Anywhere (egress) only, per the set-up page): architecture (Google-managed gateway): Google manages gateway management services and proxy infrastructure; no proxy setup or maintenance. Agent Runtime can use a self-managed regional Application Load Balancer for client access instead (below). Key capabilities: Built-in mTLS termination, IAP access policies, Model Armor prompt scanning and DLP, Semantic governance policies.
  - GKE: architecture: You run the proxy infrastructure in your own project. Client-to-Agent traffic enters through a GKE Gateway (a regional Application Load Balancer). Agent-to-Anywhere: GKE ambient networking redirects outbound traffic to Secure Web Proxy without sidecars; agent-to-agent traffic in the cluster is governed by Layer 7 ambient proxies that run per namespace. Key capabilities: Kubernetes-native policy configuration, identity-based access control using each agent's SPIFFE identity, Model Armor screening, TLS inspection of outbound traffic, custom policy engines through extension bindings.
  - Cloud Run: architecture: You run the proxy infrastructure in your own project. Client-to-Agent: regional Application Load Balancer (external or internal) with the gateway attached. Agent-to-Anywhere: Cloud Run ambient networking intercepts outbound traffic and forwards it over Direct VPC egress through an mTLS tunnel carrying the agent's identity to a Secure Web Proxy instance in your VPC network. Key capabilities: Identity-based access policies for outbound calls, authorization of inbound client requests through IAP and IAM Unified Access Policies, Model Armor screening in both directions, TLS inspection with a CA you control, one central policy set across many Cloud Run services, custom policy engines through extension bindings.
  - Cross-cloud: architecture: Google Cloud hosts the management plane; you deploy a lightweight Envoy-based Agent Gateway and supporting components into your Kubernetes cluster (for example Amazon EKS, Azure AKS, Red Hat OpenShift, own data centers) and route agent traffic to it. Only configured policy checks (such as Model Armor) call out to Google Cloud. Key capabilities: Agent-to-Anywhere governance, Kubernetes workload credentials exchanged for Agent Identity credentials through workload identity federation, centrally defined policies, Agent Registry and Agent Observability (access logs and traces) extended to outside agents.
- Supported protocols:
  - Model Context Protocol (MCP): Outbound and inbound MCP tool calls over Server-Sent Events (SSE) or HTTP POST requests.
  - Agent-to-Agent (A2A): Inter-agent delegation and task execution APIs.
  - REST and gRPC: HTTP/1.1 and HTTP/2 (gRPC) traffic across GKE, Cloud Run and cross-cloud deployments.
- Limits:
  - Resources governed per Agent Gateway instance: Up to 5,000 resources registered in Agent Registry
- Availability: Agent Gateway for GKE is in Preview. On Cloud Run, governed client access through a regional Application Load Balancer is in Preview, and governed outbound access is in Limited Preview. Agent Gateway for cross-cloud (Kubernetes clusters outside Google Cloud) is in Limited Preview.
- Regional Application Load Balancer as an Agent Gateway (Preview, `europe-west1` and `us-central1` only): a regional external or internal load balancer governs client access to Agent Runtime agents (regional Private Service Connect NEG to `REGION-aiplatform.googleapis.com`) and to Cloud Run agents and MCP servers (serverless NEG). IAP extension bindings are in Private Preview and need allowlisting. Use a dedicated URL map, and set `service` directly on each `routeRules` entry for Private Service Connect NEG backends (`weightedBackendServices` causes HTTP `401` errors from IAP).
- Model Armor on that load balancer inspects only `generateContent` / `streamGenerateContent` payloads, OpenAI-compatible `chat/completions` payloads and MCP JSON-RPC. Other schemas pass through uninspected, including raw ADK `:query` and `:streamQuery` payloads on Agent Runtime, and so do streamed LLM responses.
- Token management policies (Preview) enforce shared LLM token budgets on self-managed gateways for GKE and Cloud Run ([token-management.md](./token-management.md)).
- For MCP traffic, the gateway inspects JSON-RPC requests to extract tool names and method attributes, enabling tool-level access policies across all deployment models.
- Agent Gateway integrates with the Agent Identity Auth Manager to handle OAuth 2.0 handshakes and Workload Identity Federation (WIF) transparently, terminates mTLS handshakes, and routes via private VPC network attachments to enforce VPC Service Controls perimeter rules (only gateways created after September 8, 2026 with VPC connectivity; [set-up-agent-gateway.md](./set-up-agent-gateway.md)).
- Telemetry: Layer 7 and Layer 8 OpenTelemetry traces and access logs go to Cloud Logging and Cloud Trace.
- Reference: gcloud `gcloud network-services agent-gateways` (https://docs.cloud.google.com/sdk/gcloud/reference/network-services/agent-gateways); REST `agentGateways` (https://docs.cloud.google.com/service-mesh/docs/reference/network-services/rest/v1/projects.locations.agentGateways).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview (retrieved 2026-11-21; deployment table, access control, availability, load balancer and token management rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/load-balancing/docs/agent-gateway (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; Application Load Balancer as an Agent Gateway)
- Source: https://docs.cloud.google.com/gemini/platform/govern/gateways/set-up-agent-gateway (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; Gemini Enterprise access paths)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway (retrieved 2026-11-21)

## Related

- [govern.md](./govern.md)
- [set-up-agent-gateway.md](./set-up-agent-gateway.md)
- [manage-agent-gateways.md](./manage-agent-gateways.md)
- [iam-overview-uap.md](./iam-overview-uap.md)
