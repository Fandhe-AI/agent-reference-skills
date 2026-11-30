---
source: https://docs.cloud.google.com/architecture/multiagent-ai-system
---

# Multi-agent AI system in Google Cloud: security, reliability, operations, cost and performance considerations

Design considerations for the multi-agent AI reference architecture. The guidance isn't exhaustive; additional factors and trade-offs may apply depending on workload requirements and the Google Cloud and third-party products used.

## Signature / Usage

### Security

#### Security considerations for agents

Google recommends an approach for securing AI combining deterministic security controls with dynamic, reasoning-based defenses, grounded in human oversight, carefully defined agent autonomy and observability.

- **Human oversight**: in business-critical agentic systems incorporate a human-in-the-loop flow so supervisors can monitor, override and pause agents (review outputs, approve or reject, give guidance).
- **Agent identity and least-privilege access**: give each agent a workload-bound, SPIFFE-based identity with Agent Identity (on Agent Runtime or Cloud Run); configure per-agent permissions with IAM access policies and Agent Platform access control with IAM, granting only the permissions needed; bind PAB policies to the agent identity to isolate each agent and limit breach impact; use the Agent Identity auth manager for external tools or third-party APIs to control OAuth tokens and API keys centrally instead of embedding credentials in code or prompts.
- **Ingress and egress traffic governance**: route agent traffic through Agent Gateway. Ingress (Client-to-Agent): deploy in front of the agent runtime to authenticate callers and inspect inbound prompts in real time using Model Armor. Egress (Agent-to-Anywhere): route A2A and MCP requests through Agent Gateway in egress mode; enforce default-deny access policies with IAM access policies and IAP; verify targets are registered in Agent Registry; inspect outbound tool invocations and responses with Model Armor to help prevent data exfiltration, indirect prompt injection and tool misuse.
- **Monitoring**: comprehensive tracing of every agent action, including reasoning, tool selection and execution paths.

#### Agent Platform security considerations

- Shared responsibility: "Agent Platform secures the underlying infrastructure and provides tools and security controls to help you protect your data, code, and models. You are responsible for properly configuring your services, managing access controls, and securing your applications."
- Security controls for data residency, CMEK, VPC Service Controls network security and Access Transparency.
- Safety: content filters as barriers to harmful inputs and responses; Model Armor to inspect and sanitize inference requests, prompts, tool calls and responses, for direct model API calls and requests routed through Agent Gateway.
- Model access: organization policies to limit the type and versions of AI models usable in a project.
- Data protection: Cloud Data Loss Prevention API to discover and de-identify sensitive data in prompts, responses and logs.

#### MCP security considerations

- **Tool registration and discovery**: register MCP servers and tools in Agent Registry so agents connect only to inventoried, administrator-approved endpoints.
- **Access control and traffic inspection**: route agent-to-MCP traffic through Agent Gateway in egress mode; protect MCP servers (such as on Cloud Run) with IAP and IAM access policies; configure Model Armor or semantic governance policies on Agent Gateway to inspect MCP tool inputs and outputs for sensitive data exposure and indirect prompt injection.
- **General**: ensure access to external data and tools is authorized, implement privacy controls like encryption, apply filters to protect sensitive data, and monitor agent interactions.

#### A2A security considerations

- **Transport security**: A2A "mandates HTTPS for all A2A communication in production environments" and recommends TLS 1.2 or higher.
- **Authentication**: delegated to standard web mechanisms like HTTP headers and standards like OAuth2 and OpenID Connect; each agent advertises its authentication requirements in its Agent Card.
- **Inter-agent governance**: register A2A agents in Agent Registry and route inter-agent requests through Agent Gateway. Combining Agent Gateway with Agent Identity, IAP and IAM access policies lets you cryptographically verify the calling agent's identity, enforce fine-grained authorization between coordinator agents and subagents, and inspect inter-agent payloads with Model Armor.

#### Cloud Run security considerations

- **Ingress security (frontend service)**: disable the default `run.app` URL of the frontend Cloud Run service and set up a regional external Application Load Balancer, which also handles SSL certificate management; for added protection use Cloud Armor security policies (request filtering, DDoS protection, rate limiting).
- **User authentication**: users inside your organization: use IAP. Users outside your organization: use Identity Platform or Firebase Authentication, with the application handling a sign-in flow and making authenticated API calls to the Cloud Run service.
- **Agent and MCP server security**: when hosting agents or MCP servers on Cloud Run, use Agent Platform features for Cloud Run to assign a managed agent identity, and use IAP with Agent Gateway to authenticate and authorize inbound agent and tool requests.
- **Container image security**: use Binary Authorization so only authorized images are deployed; use Artifact Analysis for automatic vulnerability scans.
- **Data residency**: Cloud Run services run within the selected region.

#### All products

- **Data encryption**: Google Cloud encrypts data at rest by default with Google-owned and Google-managed keys; to use keys you control, use CMEKs created and managed in Cloud KMS.
- **Mitigate data exfiltration risk**: create a VPC Service Controls perimeter around the infrastructure; it supports all Google Cloud services this architecture uses.
- **Access control**: follow the principle of least privilege.
- **Cloud environment security**: use Security Command Center to detect vulnerabilities, identify and mitigate threats, define and deploy a security posture, and export data.
- **Post-deployment optimization**: get recommendations from Active Assist.
- See Well-Architected Framework AI and ML perspective: Security.

### Reliability

- **Agents**: tolerate or handle agent-level failures, using a decentralized approach where agents operate independently if feasible; before production, simulate a production environment to find and fix inter-agent coordination issues and unexpected behaviors; implement logging, exception handling and retry mechanisms for diagnosis.
- **Agent Platform**: capacity planning: if requests exceed allocated capacity error code 429 is returned; for business-critical workloads with consistently high throughput reserve it with Provisioned Throughput. Model endpoint availability: if data can be shared across regions or countries, use a global endpoint for the model.
- **Cloud Run**: a regional service storing data synchronously across multiple zones within a region and automatically load-balancing across zones. "If a zone outage occurs, Cloud Run continues to run and data isn't lost. If a region outage occurs, the service stops running until Google resolves the outage."
- **All products**: Active Assist recommendations; see AI and ML perspective: Reliability.

### Operations

- **Agent Platform**: by default agent logs written to `stdout` and `stderr` are routed to Cloud Logging; for advanced logging integrate the Python logger with Cloud Logging; for full control and structured logs use the Cloud Logging client. Continuous evaluation: regularly evaluate qualitatively both agent output and the trajectory (steps taken), using the Gen AI evaluation service or ADK's evaluation methods.
- **MCP**: MCP Toolbox for Databases to manage database tools (connection pooling and authentication; a central place to store and update tools, shareable across agents and updatable without redeploying agents; covers Google Cloud databases like AlloyDB for PostgreSQL and third-party databases like MongoDB); MCP servers for Google Cloud generative media APIs (Imagen and Veo); MCP servers for Google security products (Google Security Operations, Google Threat Intelligence, Security Command Center).
- **All products**: continuously gather and analyze trace data with Cloud Trace (Trace Explorer visualizations) to identify and diagnose errors in complex agent workflows. See AI and ML perspective: Operational excellence.

### Cost optimization

- **Agent Platform**:
  - Cost analysis and management: create baseline metrics for queries per second (QPS) and tokens per second (TPS) and monitor after deployment; the baseline helps capacity planning (for example when Provisioned Throughput might be necessary).
  - Model selection: affects cost and performance; test models iteratively, "start with the most cost-efficient model and progress gradually to more powerful options".
  - Cost-effective prompting: write short, direct prompts with sufficient context and design them to get concise responses (for example "summarize in 2 sentences" or "list 3 key points").
  - Context caching: reduces cost of requests with repeated content and high input token counts.
  - Batch requests: batch prediction when relevant; batched requests cost less than standard requests.
- **Cloud Run**: resource allocation: start with default CPU and memory, observe usage and cost over time, adjust as necessary. Rate optimization: if CPU and memory needs are predictable, save with committed use discounts (CUDs).
- **All products**: Active Assist recommendations; estimate with the Google Cloud Pricing Calculator. See AI and ML perspective: Cost optimization.

### Performance optimization

- **Agents**: model selection by capabilities required for the agents' tasks; prompt optimization: use the Agent Platform prompt optimizer to improve prompt performance at scale without manual rewriting and to adapt prompts across models.
- **Agent Platform**: model selection (test iteratively, start with the most cost-efficient model); prompt engineering (short, direct prompts, concise responses); context caching to reduce latency for requests with repeated content and high input token counts.
- **Cloud Run**: configure memory and CPU for the service per performance requirements (see General Cloud Run development tips).
- **All products**: Active Assist recommendations; see AI and ML perspective: Performance optimization.

## Options / Props

| Area | Product | Recommendation (as the source words it) |
|---|---|---|
| Security | Agent Identity, IAM access policies, PAB | Workload-bound SPIFFE-based identity; least privilege; bind PAB policies |
| Security | Agent Gateway, Model Armor, Agent Registry | Ingress and egress governance; default-deny; inspect tool traffic; approved endpoints only |
| Security | A2A | HTTPS mandatory in production; TLS 1.2 or higher recommended; OAuth2 and OpenID Connect via Agent Card requirements |
| Security | Cloud Run | Disable default `run.app` URL, regional external Application Load Balancer, Cloud Armor, IAP or Identity Platform / Firebase Authentication, Binary Authorization, Artifact Analysis |
| Reliability | Agent Platform | Provisioned Throughput for high consistent throughput; global endpoint if data can be shared across regions or countries |
| Reliability | Cloud Run | Regional; survives zone outage, stops during region outage |
| Operations | Agent Platform | Cloud Logging, Gen AI evaluation service or ADK evaluation, Cloud Trace |
| Cost | Agent Platform | QPS and TPS baselines, cost-efficient models first, concise prompts, context caching, batch prediction |
| Cost | Cloud Run | Start with default CPU and memory; CUDs for predictable usage |
| Performance | Agent Platform | Prompt optimizer, model testing, context caching |

## Notes

- Source: https://docs.cloud.google.com/architecture/multiagent-ai-system (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-agent-platform`, `gcp-security`, `gcp-security-compliance`, `gcp-run`, `gcp-observability` and `gcp-databases-relational` (AlloyDB).

## Related

- [multiagent-ai-system-architecture.md](./multiagent-ai-system-architecture.md)
- [multi-tenant-agentic-ai-system-design-considerations.md](./multi-tenant-agentic-ai-system-design-considerations.md)
- [choose-design-pattern-agentic-ai-system-multi-agent-patterns.md](./choose-design-pattern-agentic-ai-system-multi-agent-patterns.md)
