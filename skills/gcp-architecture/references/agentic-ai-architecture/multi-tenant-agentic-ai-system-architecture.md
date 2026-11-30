---
source: https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system
---

# Multi-tenant agentic AI system on Google Cloud: architecture, flow, use case and design alternatives

Reference architecture for a multi-tenant agentic AI system built as a hub-and-spoke model: a routing hub, a central governance and security hub, and isolated tenant projects. This page covers the components, the agentic flow, products used, the use case, and design alternatives (private access, compute, local and shared MCP servers). Design considerations and deployment are in the sibling page.

## Signature / Usage

### Purpose and audience

- As organizations scale generative AI, different business units need specialized AI agents with unique tools, operational rules and sensitive data. Business units may build fragmented application silos, causing high operational overhead, governance gaps and data exposure risk. The architecture is a centralized system that empowers decentralized teams with autonomous AI capabilities while maintaining unified security and compliance.
- Audience: architects, developers and administrators of enterprise-grade multi-agent systems; assumes foundational understanding of AI, ML and LLM concepts and agentic AI.

### Architecture components

Hub-and-spoke model: a central hub connects to multiple isolated spokes.

- **VPC Service Controls**: a service perimeter at the organization level provides a strict security boundary and helps prevent data exfiltration.
- **Routing hub** (central ingress point):
  - External Application Load Balancer: central ingress for external or internal users; helps ensure only authenticated and safe traffic reaches the frontend portal.
  - Google Cloud Armor and Model Armor: integrated with the load balancer to inspect and scrub malicious prompts at the network edge; the routing hub uses Service Extensions on the external Application Load Balancer to integrate Model Armor directly into the request flow.
  - Identity-Aware Proxy (IAP): enforces a zero-trust model, verifying user identity and context before any request reaches the application.
  - Frontend portal: a serverless Cloud Run application acting as a routing engine that routes requests to the appropriate isolated tenant project.
- **Central governance and security hub** (a dedicated project providing centralized IAM, logging, monitoring and security):
  - Security Command Center: monitors the whole system for security risks.
  - IAM: manages identities and permissions across shared hubs and tenant projects; centralized governance for human and machine identities.
  - Cloud Logging: aggregates logs from the shared hubs and tenant projects into the hub.
- **Tenant projects** (one dedicated project per business unit, isolated environments):
  - Principal Access Boundary Policy (PAB Policy): internal hard isolation between business units; principals can only access resources within approved boundaries.
  - Agent Runtime on Gemini Enterprise Agent Platform: hosts the business unit agent and runs custom orchestration code built with Agent Development Kit (ADK).
  - Model Armor: inspects and filters malicious prompts and responses; protects the tenant's agent and compute from threats like prompt injection.
  - Model Context Protocol (MCP) servers: facilitate access between the tenant agent and the tenant datastore.
  - Tenant datastore: a dedicated repository such as BigQuery or AlloyDB for PostgreSQL storing business unit data; the agent performs RAG for more accurate responses; "To maintain strict data sovereignty, only the tenant agents can access this data."
  - Gemini models: the latest Gemini model on Gemini Enterprise Agent Platform for inference serving.

### Agentic flow

1. The request goes through the external Application Load Balancer. In the routing hub: Cloud Armor applies security policies to absorb initial Layer 4 DDoS attacks and filters malicious traffic (SQL injection, cross-site scripting, known bot signatures); Model Armor intercepts the payload to detect and reject prompt injection or malicious intent; if any layer detects a threat or unauthorized access the load balancer drops the request at the network edge; otherwise it routes to the backend service.
2. The frontend portal extracts the user's identity (such as business unit or tenant ID), uses IAP to verify corporate identity and device health, and uses a dynamically maintained registry to identify the target tenant.
3. The portal routes the request to the tenant. To help ensure the agent can't access other tenant projects or unauthorized Google Cloud services, Agent Runtime uses a PAB Policy to limit accessible resources.
4. Model Armor uses Sensitive Data Protection to inspect and dynamically mask PII or restricted content, and checks again for malicious prompt injection so the agent only processes safe data.
5. Gemini generates the response: an initial reasoning pass to understand intent; if it lacks facts it plans calls to the tenant's data tools (the agent verifies the user's identity and IAM role bindings to check data permission; executes a tool call through the MCP server to the tenant datastore; builds a grounded response combining internal logic with retrieved tenant-specific facts). If no extra facts are needed it generates a response and sends it to Model Armor.
6. Model Armor inspects and masks PII or restricted content and sends the sanitized response to the tenant agent, so no sensitive data leaks in the output.
7. The response returns from the tenant agent through the frontend platform and the load balancer to the user.

### Use case: enterprise-wide customer service

- AI-powered customer service across business divisions, for example an electronics agent and a home goods agent in separate tenant projects, each handling division-specific inquiries (technical specifications, warranties, return policies); humans focus on complex escalations.
- Benefits: **strict data isolation** (PAB Policy guardrails so an agent identity in one tenant can't access another tenant's data); **specialized agent knowledge** (retrieves only from its division datastore, improving accuracy and avoiding confusing policies of different units); **reduced cross-domain risk** (even if an agent identity is compromised, the agent can't access unauthorized Google Cloud resources).
- Ideal for large retail organizations and enterprises managing multiple distinct brands or business units with strict data sovereignty requirements.

### Design alternatives

#### Private access deployment

By default users reach the system over the public internet through a centrally exposed external Application Load Balancer. If the system must be inaccessible from the public internet:

- **Block traffic with edge security policies**: configure Cloud Armor security policies to deny all traffic except from verified corporate IP addresses (a high-priority rule blocking unauthorized requests at the edge). For another layer, use IAP to require a valid corporate identity session and configure IAM permissions for all users. This offloads DDoS mitigation and WAF filtering (SQLi, XSS) with a zero-trust experience, but the external Application Load Balancer frontend IP "remains public and it might not meet the compliance requirements of some organizations".
- **Route traffic through an internal Application Load Balancer**: keeps traffic within the private Google network and supports IAP; a global external Application Load Balancer evaluates IAP policies at the edge while an internal one evaluates them at the internal network layer. Because traffic never traverses the public internet, it helps meet strict data sovereignty and zero-public-IP requirements. The external load balancer used in the main architecture offers robust Cloud Armor policies, more advanced security features and lower operational complexity than internal ones.
  - **Regional internal Application Load Balancer** in each primary region: low latency and regional data residency; route on-premises traffic over Cloud Interconnect or Cloud VPN directly to its internal IP address; supports regional Cloud Armor for internal WAF protection, but compared with external it supports a limited set of Cloud Armor policies, lacks advanced security features and increases operational complexity.
  - **Cross-region internal Application Load Balancer**: minimizes latency and gives high availability for disaster recovery; use Cloud DNS with geolocation routing policies to resolve the internal URL to the closest region's load balancer; "a cross-regional configuration doesn't support any Cloud Armor integration".

#### Compute infrastructure

The architecture is serverless-first (Cloud Run) for easier management and lower operational overhead. Containerized applications can also run on GKE clusters; GKE supports both internal and external Application Load Balancers.

#### Local and shared MCP servers

Choose by the trade-off between data isolation and operational efficiency:

- **Local (tenant-specific) MCP server** deployed in each tenant project, with agents' access to that unit's datastores and tools. Network: a project-level VPC Service Controls perimeter and PAB Policy give inherent isolation, no cross-tenant access. Management: tenant teams manage independently (autonomy). Security: fixed IAM boundaries minimize lateral risk and need no complex identity mappings. Maximum isolation for highly sensitive or regulated data access, but multiple local servers increase operational load. "We recommend local MCP servers for applications that require restrictive access to datastores that might contain sensitive information."
- **Shared (global) MCP server** deployed in a shared services project for tools common across tenants. Network: requires private connectivity such as Private Service Connect or VPC Network Peering so traffic doesn't traverse the public internet. Management: a centralized operations team manages it for the whole system, removing duplication. Security: you securely propagate the end-user identity from the tenant agent to the shared server, which uses it to enforce fine-grained access control on the backend system. Requires robust identity propagation and authorization logic. "We recommend shared MCP servers for interactions with common corporate systems and tools", such as expense reporting tools, HR systems, corporate-wide knowledge bases or attendance managers.
- MCP standardizes the connection between tenant agents and datastores here; depending on the workload other types of agent tools can connect agents with specific external APIs and systems.

## Options / Props

### Components by area

| Area | Components |
|---|---|
| Organization level | VPC Service Controls perimeter |
| Routing hub | External Application Load Balancer, Cloud Armor, Model Armor (via Service Extensions), IAP, Cloud Run frontend portal |
| Central governance and security hub | Security Command Center, IAM, Cloud Logging |
| Each tenant project | PAB Policy, Agent Runtime (ADK agent), Model Armor, MCP servers, tenant datastore (BigQuery or AlloyDB for PostgreSQL), Gemini models |

### Private access strategies

| Strategy | Pros | Cons |
|---|---|---|
| Cloud Armor edge policies allowing only corporate IPs (plus optional IAP) | Offloads DDoS and WAF filtering; zero-trust experience | Load balancer frontend IP remains public; may not meet some compliance requirements |
| Regional internal Application Load Balancer | Private network only; data residency; low latency; regional Cloud Armor internal WAF | Limited Cloud Armor policies; no advanced security features; more operational complexity |
| Cross-region internal Application Load Balancer | Minimizes latency; high availability for DR; Cloud DNS geolocation routing | No Cloud Armor integration |

### MCP server deployment

| Aspect | Local (tenant-specific) | Shared (global) |
|---|---|---|
| Deployed in | Each tenant project | Shared services project |
| Network | Project-level VPC Service Controls perimeter and PAB Policy | Private Service Connect or VPC Network Peering |
| Management | Tenant teams independently | Centralized operations team |
| Security | Fixed IAM boundaries, no identity mapping | Propagate end-user identity; fine-grained backend access control |
| Recommended for | Restrictive access to datastores with sensitive information | Common corporate systems (expenses, HR, knowledge bases, attendance) |

### Products used

| Product | Role |
|---|---|
| VPC Service Controls | Minimizes data exfiltration risk |
| Cloud Load Balancing | Global and regional load balancers |
| Google Cloud Armor | WAF rules, DDoS and application attack protection |
| Model Armor | Protection against prompt injection, sensitive data leaks, harmful content |
| Identity-Aware Proxy | Zero-trust access |
| IAM | Permissions for Google Cloud resources |
| Cloud Run | Serverless containers |
| Gemini Enterprise Agent Platform | Build, scale, govern and optimize enterprise agents |
| Gemini | Multimodal AI models |
| MCP | Open standard for connecting AI applications to external systems |
| Cloud Logging | Log management |

## Notes

- Source: https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product setup belongs to `gcp-security` (VPC Service Controls, IAP, Cloud Armor), `gcp-security-compliance` (Security Command Center), `gcp-agent-platform`, `gcp-run`, `gcp-load-balancing` and `gcp-foundation` (IAM, PAB policies).

## Related

- [multi-tenant-agentic-ai-system-design-considerations.md](./multi-tenant-agentic-ai-system-design-considerations.md)
- [multiagent-ai-system-architecture.md](./multiagent-ai-system-architecture.md)
- [choose-agentic-ai-architecture-components-frameworks-security-tools.md](./choose-agentic-ai-architecture-components-frameworks-security-tools.md)
