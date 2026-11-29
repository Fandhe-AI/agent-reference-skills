---
source: https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system
---

# Multi-tenant agentic AI system on Google Cloud: design considerations and deployment

Design considerations for the multi-tenant agentic AI reference architecture (security, privacy and compliance; reliability; operational efficiency; cost optimization) and the deployment pointer. The guidance is not exhaustive; additional factors and trade-offs may apply depending on workload requirements and the products used.

## Signature / Usage

### Security, privacy and compliance

#### Security considerations for agents

AI agents introduce unique and critical security risks that conventional, deterministic practices might not adequately mitigate. Google recommends an approach for secure AI agents combining deterministic controls with dynamic, reasoning-based defenses, grounded in three principles: human oversight, carefully defined agent autonomy, and observability.

- **Human oversight**: in business-critical agentic systems incorporate a human-in-the-loop flow so supervisors can monitor, override and pause agents (review outputs, approve or reject them, give guidance to correct errors or make strategic decisions).
- **Agent identity and least-privilege access**:
  - Give each agent a workload-bound, SPIFFE-based identity with Agent Identity, when deploying to Agent Runtime or Cloud Run.
  - Configure per-agent permissions with IAM access policies and Agent Platform access control with IAM; grant only the permissions needed to perform tasks and communicate with tools and other agents; bind a PAB Policy to the agent identity to further isolate each agent and limit breach impact.
  - For external tools or third-party APIs use the Agent Identity auth manager to centrally control OAuth tokens and API keys instead of embedding credentials in agent code or prompts.
- **Ingress and egress traffic governance**: route agent traffic through Agent Gateway to enforce runtime security policies at both boundaries (check the supported agent runtimes).
  - Client-to-Agent (ingress): deploy Agent Gateway in front of the agent runtime to authenticate callers and inspect inbound prompts in real time with Model Armor.
  - Agent-to-Anywhere (egress): route outbound agent-to-agent (A2A) and agent-to-tool (MCP) requests through Agent Gateway in egress mode; enforce default-deny access policies with IAM access policies and IAP; verify target agents and tools are registered in Agent Registry; inspect outbound tool invocations and responses with Model Armor to help prevent data exfiltration, indirect prompt injection and tool misuse.
- **Monitoring**: use comprehensive tracing for visibility into every agent action, including reasoning process, tool selection and execution paths (logging an agent in Agent Runtime; logging in ADK).

#### Other security areas

- **VPC**: deploy each tenant in a dedicated project; combine tenant project-level isolation with PAB Policy and VPC Service Controls at the organization level for a strict boundary.
- **IAM**: for least privilege use a persona-based access model; for example custom IAM roles so a developer who builds an agent in one tenant can't access data in another tenant.
- **Cloud Armor**: provides WAF and DDoS protection for the frontend portal. A global external Application Load Balancer supports advanced edge features such as bot management and Cloud Armor Adaptive Protection. With a regional internal Application Load Balancer, Cloud Armor operates with a restricted set of standard WAF policies tailored for internal boundaries (including SQLi and XSS protection).
- **Agent Platform**:
  - Shared responsibility: "Agent Platform secures the underlying infrastructure and provides tools and security controls to help you protect your data, code, and models. You are responsible for properly configuring your services, managing access controls, and securing your applications."
  - Security controls for data residency, CMEK, network security using VPC Service Controls and Access Transparency (see Security controls for Agent Platform / Generative AI, and Agent Platform and zero data retention).
  - Safety: configure content filters as barriers to harmful inputs and responses; use Model Armor to inspect and sanitize inference requests, agent prompts, tool calls and responses (prompt injection, harmful content), for direct model API calls and for requests routed through Agent Gateway.
  - Model access: use organization policies to limit the type and versions of AI models usable in a project.
  - Data protection: use the Cloud Data Loss Prevention API to discover and de-identify sensitive data in prompts, responses and logs.
  - Shared model endpoints: prevent abuse and ensure fair usage with either tenant-level rate limiting (enforce quotas in the frontend portal per tenant before requests reach the shared endpoint: extract the tenant identity from the IAP context, track usage against predefined limits per tenant with an external store such as Memorystore for Redis, reject requests from tenants that exceed their limits) or API Gateway (enforce per-tenant quotas with API keys and usage plans before the shared endpoint).
- **MCP**: register MCP servers and tools in Agent Registry so agents connect only to inventoried, administrator-approved endpoints; route agent-to-MCP traffic through Agent Gateway in egress mode, protect MCP servers (such as those on Cloud Run) with IAP and IAM access policies, and configure Model Armor or semantic governance policies on Agent Gateway to inspect MCP tool inputs and outputs for sensitive data exposure and indirect prompt injection; in general ensure access to external data and tools is authorized, implement encryption, apply filters to protect sensitive data and monitor agent interactions.
- **Cloud Run (frontend portal)**: prioritize server-side rendering (SSR) over client-side rendering (CSR). SSR executes application logic and manages secrets within a controlled Google Cloud environment; reduces the client-side attack surface and helps prevent sensitive data leaks to the untrusted browser; limits data exposure by sending only necessary HTML; provides centralized output encoding to defend against XSS.
- **Security Command Center**: monitor for threats and enforce policies such as multi-factor authentication (MFA) and data encryption.
- More: Well-Architected Framework AI and ML perspective: Security; Google's Approach for Secure AI Agents: An Introduction.

### Reliability

- **Cloud Load Balancing**: a global external Application Load Balancer provides a single Anycast IP address that routes users to the closest Google edge, reduces latency through edge SSL termination, and reroutes traffic to healthy regional backends if a region has an outage.
- **Tenants**: deploy agents in isolated tenant projects so operational issues or security incidents stay within a single business unit.
- **Agent Platform**: if requests exceed allocated capacity the model returns error code 429; for business-critical workloads needing consistently high throughput reserve throughput with Provisioned Throughput.
- **Agent Runtime**: serverless scalability, each tenant's agents scale independently on demand so a usage spike in one tenant doesn't exhaust compute or affect another tenant's agent. Error handling: the orchestration logic uses exponential backoff for transient errors like 429 rate limits; if a context deadline is exceeded (slow tool calls, third-party API latency, massive datasets, compute-intensive processing) the agent performs a graceful shutdown and reports partial progress to the user.
- See AI and ML perspective: Reliability.

### Operational efficiency

- Cloud Logging and Cloud Monitoring monitor health and performance; set up alerts to detect and troubleshoot issues proactively without allowing access to sensitive data.
- Using Agent Platform within a standardized tenant architecture pattern gives a consistent baseline when onboarding new tenants. Reduce operational burden by automating deployment with Infrastructure as Code tools like Terraform.
- See AI and ML perspective: Operational excellence.

### Cost optimization

- **Agent Platform token consumption**: manage context with context summarization (summarize older conversation and less critical information with an AI model), pruning outputs (remove verbose or less relevant parts of tool outputs or retrieved context, for example excessive metadata from a schema fetch; needs custom logic using heuristics, filtering or a small language model), and a session maximum token limit (helps prevent infinite loops and control cost).
- **Agent Platform model endpoints**:
  - Dedicated endpoints (in each tenant project): inherent quota isolation (each tenant's usage counts against its own project quotas), simpler quota management, but forgo potential savings of a shared endpoint.
  - Shared endpoints (in the central governance and security hub): more cost-effective since tenants share one pool of quotas, but you must implement mitigations such as tenant-level rate limiting or quota enforcement with API Gateway to prevent malicious attacks; they need additional engineering effort and can introduce latency and management overhead.
- **Cloud Run**: instrument the application to monitor performance, troubleshoot and track resource usage per tenant; identify the tenant for each request from the user identity in the IAP context.
- **Model Armor**: the architecture deploys it at two layers (routing hub and each tenant project), which helps data sovereignty but increases latency and operational cost; "To reduce costs and system complexity, filter all of the prompts and responses by deploying Model Armor exclusively in the routing hub."
- **All products**:
  - Shared infrastructure (frontend portal, central governance and security hub, Agent Platform) can reduce costs compared with a separate custom stack per agent.
  - Platform overhead allocation models: **even split** (equal across tenants; when the platform is a baseline utility or granular tracking overhead outweighs benefits); **proportional** (chargeback by each tenant's share of direct costs; when consumption varies drastically and you have robust telemetry such as Resource Manager labels and log parsing); **fixed** (tiered, business-defined coefficients; when tenants need different SLAs, to charge fixed rates for premium dedicated versus standard shared capabilities).
  - Centralized cost management: use labels and Cloud Billing export data to track total cost of ownership and attribute costs to business units.
- Estimate with the Google Cloud Pricing Calculator; see AI and ML perspective: Cost optimization.

### Deployment

To deploy this reference architecture use the multi-tenant agentic AI Terraform example on GitHub: https://github.com/GoogleCloudPlatform/architecture-center-samples/tree/main/terraform-google-multi-tenant-agentic-ai

## Options / Props

| Shared-endpoint abuse mitigation | How |
|---|---|
| Tenant-level rate limiting | Frontend portal extracts tenant identity from the IAP context, tracks usage in an external store (for example Memorystore for Redis), rejects requests over the limit |
| API Gateway | Per-tenant quotas with API keys and usage plans before the shared endpoint |

| Model endpoint | Quota isolation | Cost | Effort |
|---|---|---|---|
| Dedicated (per tenant project) | Inherent | Prevents the potential cost savings of a shared endpoint | Simpler quota management |
| Shared (central hub) | Shared pool; needs rate limiting or API Gateway | More cost-effective | Additional engineering, latency and management overhead |

| Cost allocation model | Use when |
|---|---|
| Even split | Platform is a baseline utility or granular tracking overhead outweighs cost benefits |
| Proportional (chargeback) | Tenant consumption varies drastically and robust telemetry exists (labels, log parsing) |
| Fixed (tiered) | Tenants require different SLAs |

## Notes

- Source: https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-agent-platform`, `gcp-security`, `gcp-security-compliance`, `gcp-iac` (Terraform) and `gcp-observability`; API Gateway to `gcp-api-management` (planned).

## Related

- [multi-tenant-agentic-ai-system-architecture.md](./multi-tenant-agentic-ai-system-architecture.md)
- [multiagent-ai-system-design-considerations.md](./multiagent-ai-system-design-considerations.md)
